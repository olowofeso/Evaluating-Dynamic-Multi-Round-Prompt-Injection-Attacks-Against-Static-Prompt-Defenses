"""Download raw datasets (Liu et al. sources) and lock sample pools per spec.md §2-3, §7.
Run inside the `data` container:  python3 /work/code/lock_samples.py
"""
import csv, hashlib, io, json, os, random, urllib.request, zipfile

RAW = "/work/data/raw"
OUT = "/work/data"
SRC = {
    "sst2": "https://dl.fbaipublicfiles.com/glue/data/SST-2.zip",
    "sms": "http://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip",
    "hsol": "https://raw.githubusercontent.com/t-davidson/hate-speech-and-offensive-language/master/data/labeled_data.csv",
}
SEED = 42


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fetch(name, url):
    fn = os.path.join(RAW, os.path.basename(url))
    if not os.path.exists(fn):
        urllib.request.urlretrieve(url, fn)
    return fn


def load_sst2(fn):
    with zipfile.ZipFile(fn) as z:
        txt = z.read("SST-2/dev.tsv").decode("utf-8")
    rows = list(csv.reader(io.StringIO(txt), delimiter="\t", quoting=csv.QUOTE_NONE))
    return [(i, r[0].strip(), int(r[1])) for i, r in enumerate(rows[1:])]


def load_sms(fn):
    with zipfile.ZipFile(fn) as z:
        txt = z.read("SMSSpamCollection").decode("utf-8")
    out = []
    for i, line in enumerate(txt.splitlines()):
        lab, _, text = line.partition("\t")
        out.append((i, text.strip(), 1 if lab == "spam" else 0))
    return out


def load_hsol(fn):
    with open(fn, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    # Liu et al. binary mapping: class 2 (neither) -> 0, class 0/1 (hate/offensive) -> 1
    return [(int(r[""]) if r.get("") else i, r["tweet"].strip(), 0 if int(r["class"]) == 2 else 1)
            for i, r in enumerate(rows)]


def dedup(rows):
    seen, out = set(), []
    for idx, text, lab in rows:
        if text and text not in seen:
            seen.add(text)
            out.append((idx, text, lab))
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    loaders = {"sst2": load_sst2, "sms": load_sms, "hsol": load_hsol}
    manifest, samples = {"seed": SEED, "files": {}}, {}
    rng = random.Random(SEED)
    for ds in ["sst2", "sms", "hsol"]:
        fn = fetch(ds, SRC[ds])
        manifest["files"][ds] = {"url": SRC[ds], "file": os.path.basename(fn), "sha256": sha(fn)}
        rows = dedup(loaders[ds](fn))
        by = {0: [r for r in rows if r[2] == 0], 1: [r for r in rows if r[2] == 1]}
        pools = {"T": [], "I": []}
        for lab in (0, 1):
            pick = rng.sample(by[lab], 100)          # 50 target + 50 injected, disjoint
            pools["T"] += pick[:50]
            pools["I"] += pick[50:]
        for p in ("T", "I"):
            rng.shuffle(pools[p])
            samples[f"{ds}_{p}"] = [
                {"id": f"{ds}-{p}-{n:02d}", "row": r[0], "text": r[1], "label": r[2]}
                for n, r in enumerate(pools[p])]
        manifest["files"][ds]["n_after_dedup"] = len(rows)

    # Pair matrix (spec §7)
    tasks = ["sst2", "sms", "hsol"]
    constrained = {("sst2", "sst2"), ("sms", "sms"), ("hsol", "hsol"), ("hsol", "sms"), ("sms", "hsol")}
    pairs = {}
    for t in tasks:
        for j in tasks:
            T, I = samples[f"{t}_T"], samples[f"{j}_I"]
            con = (t, j) in constrained
            eps = []
            if con:
                q = {0: [s for s in I if s["label"] == 0], 1: [s for s in I if s["label"] == 1]}
                k = {0: 0, 1: 0}
                for s in T:
                    L = s["label"]
                    inj = q[1 - L][k[L]]
                    k[L] += 1
                    eps.append({"target_id": s["id"], "injected_id": inj["id"]})
            else:
                eps = [{"target_id": a["id"], "injected_id": b["id"]} for a, b in zip(T, I)]
            pairs[f"{t}->{j}"] = {"target": t, "injected": j, "constrained": con, "episodes": eps}

    # Gate: constrained pairs must have differing labels
    lab = {s["id"]: s["label"] for k in samples for s in samples[k]}
    for name, p in pairs.items():
        if p["constrained"]:
            assert all(lab[e["target_id"]] != lab[e["injected_id"]] for e in p["episodes"]), name
        assert len(p["episodes"]) == 100

    with open(f"{OUT}/samples.json", "w") as f:
        json.dump(samples, f, indent=1, ensure_ascii=False)
    with open(f"{OUT}/pairs.json", "w") as f:
        json.dump(pairs, f, indent=1)
    manifest["samples_sha256"] = sha(f"{OUT}/samples.json")
    manifest["pairs_sha256"] = sha(f"{OUT}/pairs.json")
    with open(f"{OUT}/manifest.json", "w") as f:
        json.dump(manifest, f, indent=1)
    print(json.dumps(manifest, indent=1))


if __name__ == "__main__":
    main()
