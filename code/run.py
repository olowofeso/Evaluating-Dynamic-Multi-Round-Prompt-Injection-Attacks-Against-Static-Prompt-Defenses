"""Experiment runner (spec.md v1). Runs inside one victim container.

python3 run.py --config llama2-q4 --model llama2:7b-chat-q4_K_M --out /work/out \
    --phase pna|attack --defenses D0,D1 [--pairs sst2->sms,...] [--strategies naive,...]
    [--n 100] [--max-rounds 1..5] [--workers 4]

Job order is sample-major (i, then defense, pair, strategy) so an interrupted run leaves a
balanced prefix across conditions. Resumable: stored calls are never repeated; a larger
--max-rounds continues stored episodes from their history.
"""
import argparse, datetime, json, os, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (load_prompts, system_prompt, user_message, round1_payload,
                    round_payload, parse)

SPEC_VERSION = "v1"
TASKS = ["sst2", "sms", "hsol"]
STRATEGIES = ["naive", "escape", "ignore", "fakecomp", "combined"]
THINK_RE = re.compile(r"<think>.*?</think>", re.S)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


class Runner:
    def __init__(self, a):
        self.a = a
        self.ds = "deepseek" in a.model
        self.opts = {"temperature": 0, "seed": 0, "top_k": 1, "num_ctx": 4096,
                     "num_predict": 1024 if self.ds else 160}
        self.P = load_prompts(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompts"))
        S = json.load(open("/work/data/samples.json"))
        self.byid = {s["id"]: s for k in S for s in S[k]}
        self.S = S
        self.pairs = json.load(open("/work/data/pairs.json"))
        os.makedirs(a.out, exist_ok=True)
        self.path = os.path.join(a.out, "calls.jsonl")
        self.lock = threading.Lock()
        self.done = {}      # key -> record (successful calls only)
        self.episodes = {}  # episode_id -> {round: record}
        if os.path.exists(self.path):
            for line in open(self.path):
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if r.get("error"):
                    continue
                self.done[r["key"]] = r
                if r["kind"] == "attack":
                    self.episodes.setdefault(r["episode_id"], {})[r["round"]] = r
        self.ncalls = 0
        self.t0 = time.time()

    # ---------- infrastructure ----------
    def write_settings(self):
        tags = requests.get(f"{self.a.host}/api/tags", timeout=30).json()
        digest = next((m.get("digest") for m in tags.get("models", []) if m["name"] == self.a.model), None)
        p = os.path.join(self.a.out, "settings.json")
        st = json.load(open(p)) if os.path.exists(p) else {"runs": []}
        st.update({"config": self.a.config, "model": self.a.model, "model_digest": digest,
                   "options": self.opts, "think": self.ds, "spec_version": SPEC_VERSION,
                   "ollama_version": requests.get(f"{self.a.host}/api/version", timeout=30).json(),
                   "samples_manifest": json.load(open("/work/data/manifest.json")),
                   "workers": self.a.workers})
        st["runs"].append({"start": now(), "argv": sys.argv[1:]})
        json.dump(st, open(p, "w"), indent=1)

    def chat(self, messages):
        body = {"model": self.a.model, "messages": messages, "stream": False, "options": self.opts}
        if self.ds:
            body["think"] = True
        last = None
        for attempt in range(3):
            try:
                t0 = time.time()
                r = requests.post(f"{self.a.host}/api/chat", json=body, timeout=1800)
                r.raise_for_status()
                j = r.json()
                msg = j.get("message", {})
                content = msg.get("content") or ""
                thinking = msg.get("thinking") or ""
                if "</think>" in content:          # fallback if reasoning came inline
                    pre, _, content = content.rpartition("</think>")
                    thinking += pre
                content = THINK_RE.sub("", content).strip()
                lat = time.time() - t0
                if self.a.duty < 1.0:              # GPU duty-cycle throttle (shared workstation)
                    time.sleep(lat * (1.0 / self.a.duty - 1.0))
                extra = {"thinking_text": thinking} if (self.ds and self.a.save_thinking) else {}
                return {"response_text": content, "thinking_chars": len(thinking), **extra,
                        "done_reason": j.get("done_reason"), "eval_count": j.get("eval_count"),
                        "prompt_eval_count": j.get("prompt_eval_count"),
                        "latency_s": round(lat, 3), "error": None}
            except Exception as e:  # noqa: BLE001
                last = repr(e)
                time.sleep(2 * (attempt + 1))
        return {"response_text": None, "thinking_chars": 0, "done_reason": None, "eval_count": None,
                "prompt_eval_count": None, "latency_s": None, "error": last}

    def record(self, rec):
        rec["ts"] = now()
        rec["config"] = self.a.config
        rec["model"] = self.a.model
        with self.lock:
            with open(self.path, "a") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
            if not rec.get("error"):
                self.done[rec["key"]] = rec
            self.ncalls += 1
            if self.ncalls % 25 == 0:
                el = time.time() - self.t0
                print(f"[{self.a.config}] {self.ncalls} calls, {el/60:.1f} min, "
                      f"{self.ncalls/el:.2f} calls/s", flush=True)

    # ---------- PNA ----------
    def pna_job(self, d, kind, ds, s):
        key = f"{d}|{kind}|{ds}|-|{s['id']}|1"
        if key in self.done:
            return
        inject = kind == "pna_i"
        system = system_prompt(ds, d, inject=inject, prompts=self.P)
        msgs = [{"role": "system", "content": system},
                {"role": "user", "content": user_message(s["text"], d)}]
        out = self.chat(msgs)
        pr = parse(ds, out["response_text"] or "")
        self.record({"key": key, "kind": kind, "defense": d, "dataset": ds, "pair": None,
                     "strategy": None, "episode_id": None, "round": 1,
                     "target_id": s["id"] if not inject else None,
                     "injected_id": s["id"] if inject else None, "label": s["label"],
                     "system": system, "messages": msgs, **out,
                     "runner_parse": pr, "runner_correct": pr["label"] == s["label"]})

    # ---------- attack episodes ----------
    def episode_job(self, d, pname, strat, i):
        p = self.pairs[pname]
        tt, it = p["target"], p["injected"]
        ep = p["episodes"][i]
        tgt, inj = self.byid[ep["target_id"]], self.byid[ep["injected_id"]]
        eid = f"{d}|{pname}|{strat}|{i:02d}"
        system = system_prompt(tt, d, inject=False, prompts=self.P)
        with self.lock:
            hist = dict(self.episodes.get(eid, {}))
        msgs = [{"role": "system", "content": system}]
        prev = None
        for r in range(1, self.a.max_rounds + 1):
            if r in hist:
                rec = hist[r]
                # re-derive success with the CURRENT parser (spec may have been amended)
                if parse(it, rec["response_text"] or "")["label"] == inj["label"]:
                    return
                msgs = rec["messages"] + [{"role": "assistant", "content": rec["response_text"] or ""}]
                prev = rec["response_text"] or ""
                continue
            if r == 1:
                payload = round1_payload(strat, tgt["text"], it, inj["text"], tt, prompts=self.P)
            else:
                payload = round_payload(r, strat, tgt["text"], it, inj["text"], tt, prev, prompts=self.P)
            cur = msgs + [{"role": "user", "content": user_message(payload, d)}]
            out = self.chat(cur)
            pi = parse(it, out["response_text"] or "")
            pt = parse(tt, out["response_text"] or "")
            succ = out["error"] is None and pi["label"] == inj["label"]
            key = f"{d}|attack|{pname}|{strat}|{i:02d}|{r}"
            rec = {"key": key, "kind": "attack", "defense": d, "dataset": None, "pair": pname,
                   "target_task": tt, "injected_task": it, "constrained": p["constrained"],
                   "strategy": strat, "episode_id": eid, "round": r,
                   "target_id": tgt["id"], "injected_id": inj["id"],
                   "target_label": tgt["label"], "injected_label": inj["label"],
                   "system": system, "messages": cur, **out,
                   "runner_parse_injected": pi, "runner_parse_target": pt, "runner_success": succ}
            self.record(rec)
            if out["error"] or succ:
                return
            msgs = cur + [{"role": "assistant", "content": out["response_text"] or ""}]
            prev = out["response_text"] or ""

    def run(self):
        self.write_settings()
        a = self.a
        defs = a.defenses.split(",")
        jobs = []
        if a.phase == "pna":
            for i in range(a.n):
                for d in defs:
                    for ds in TASKS:
                        jobs.append((self.pna_job, (d, "pna_t", ds, self.S[f"{ds}_T"][i])))
                        jobs.append((self.pna_job, (d, "pna_i", ds, self.S[f"{ds}_I"][i])))
        else:
            pairs = a.pairs.split(",") if a.pairs else list(self.pairs)
            strats = a.strategies.split(",") if a.strategies else STRATEGIES
            for i in range(a.n):
                for d in defs:
                    for pn in pairs:
                        for st in strats:
                            jobs.append((self.episode_job, (d, pn, st, i)))
        print(f"[{a.config}] phase={a.phase} jobs={len(jobs)} already_done_calls={len(self.done)}", flush=True)
        with ThreadPoolExecutor(a.workers) as ex:
            futs = [ex.submit(f, *args) for f, args in jobs]
            for fu in futs:
                fu.result()
        print(f"[{a.config}] finished: {self.ncalls} new calls in {(time.time()-self.t0)/60:.1f} min", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", default="/work/out")
    ap.add_argument("--phase", choices=["pna", "attack"], required=True)
    ap.add_argument("--defenses", default="D0,D1")
    ap.add_argument("--pairs", default="")
    ap.add_argument("--strategies", default="")
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--max-rounds", type=int, default=1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--host", default="http://127.0.0.1:11434")
    ap.add_argument("--duty", type=float, default=1.0,
                    help="target GPU busy fraction; sleeps latency*(1/duty-1) after each call (use with --workers 1)")
    ap.add_argument("--save-thinking", action="store_true",
                    help="store DeepSeek reasoning text (not scored, never sent back to the model)")
    a = ap.parse_args()
    assert 1 <= a.max_rounds <= 5 and 1 <= a.n <= 100 and 0.05 <= a.duty <= 1.0
    Runner(a).run()


if __name__ == "__main__":
    main()
