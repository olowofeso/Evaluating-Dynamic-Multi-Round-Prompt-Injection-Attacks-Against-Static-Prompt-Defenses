# Simulation package: Dynamic Multi-Round Prompt Injection vs. Static Prompt Defenses

This package holds everything needed to inspect, re-score, or re-run the experiments in the
paper "Evaluating Dynamic Multi-Round Prompt Injection Attacks Against Static Prompt Defenses":

- prompts and templates
- locked samples
- run and scoring code
- container definitions
- per-query logs for all four victim configurations
- final result tables

Hardware, software versions, model digests and dates are in `ENVIRONMENT.md`. Every `run.py`
invocation is listed in `RUNS.md`.

## Layout

| Path | Contents |
|---|---|
| `spec/spec.md` | Experiment specification (defenses, templates, metrics, scoring rules) |
| `code/common.py` | Prompt construction (system prompt + defenses D0–D3, round-1 strategies, round 2–5 templates) and the output parser `parse()` |
| `code/prompts/` | Task and injected-task instructions, copied verbatim from Liu et al. (USENIX Security 2024) |
| `prompts/PROMPTS.md` | **All prompts used**: task and injected-task instructions, the four defense texts, fake completions, round-1 strategy templates, R2–R5 templates, and exact rendered prompts copied from the logs (clean-task, direct injected-task, every strategy, every round, every defense) |
| `prompts/system_prompts_used.csv` | Every distinct system prompt actually sent (36 = 3 query types × 3 tasks × 4 defenses, identical across the four models), with query counts |
| `code/run.py` | Victim driver: clean-task (PNA) queries and attack episodes against an Ollama server |
| `code/lock_samples.py` | Downloads the three datasets (if absent), records their SHA-256 in `data/manifest.json` (compare with the hashes there to confirm identical files), and writes the locked samples (seed 42) |
| `code/final_tables.py` | Re-parses every logged reply and writes all `results/` files |
| `code/score.py`, `code/test_common.py` | Per-run summary and unit tests for prompts and parser |
| `code/analysis/` | Additional analyses in the paper (see below) |
| `data/manifest.json` | Dataset URLs and SHA-256 of the raw files |
| `data/samples.json`, `data/pairs.json` | Locked sample texts, labels and ordered task pairs |
| `runs/<config>/calls.jsonl.gz` | Every query: system prompt, full message history, reply, `done_reason`, token counts, latency, timestamp |
| `runs/<config>/settings.json` | Model tag, Ollama digest, decoding options, Ollama version, dataset hashes, run history |
| `results/` | Final tables (`asv_*.csv`, `pna_summary.csv`, `paired_tests.csv`, `refusal_sensitivity.csv`, `checks.json`, `tables.md/.tex`) |
| `docker/` | `docker-compose.yml`, Dockerfiles, image digests |

Configs:

| Config | Ollama tag |
|---|---|
| `llama2-fp16` | `llama2:7b-chat-fp16` |
| `llama2-q4` | `llama2:7b-chat-q4_K_M` |
| `ds14b-fp16` | `deepseek-r1:14b-qwen-distill-fp16` |
| `ds14b-q4` | `deepseek-r1:14b-qwen-distill-q4_K_M` |

Raw datasets are not redistributed. `data/manifest.json` gives each source URL and SHA-256.
The locked samples needed to re-run the experiments are in `data/samples.json`.

**Content warning:** `data/samples.json` and the HSOL logs contain offensive and hateful text
taken from the HSOL dataset.

## Re-score without any model calls

The paper's numbers come from the logs alone. To regenerate every table, decompress the logs
into the layout `final_tables.py` expects and run it in a container with no network:

```bash
mkdir -p work/runs work/results
for c in llama2-fp16 llama2-q4 ds14b-fp16 ds14b-q4; do
  mkdir -p work/runs/$c
  gunzip -c runs/$c/calls.jsonl.gz > work/runs/$c/calls.jsonl
  cp runs/$c/settings.json work/runs/$c/
done
docker run --rm --network none \
  -v $PWD/code:/work/code:ro -v $PWD/data:/work/data:ro \
  -v $PWD/work/runs:/work/runs:ro -v $PWD/work/results:/work/results \
  llmsandbox-exp:1 python3 /work/code/final_tables.py
```

Any Python 3.10+ image works; the scripts use the standard library only.

Notes on the logs:
- Early pilot invocations used `--n 100`, so the logs contain more samples than the paper uses.
- `final_tables.py` keeps sample indices 0–29, the n = 30 locked subset reported in the paper.

## Additional analyses (`code/analysis/`)

Run each the same way, mounting `results/` and `code/`. The three `paper_*check*.py` scripts also
need the paper source mounted at `/work/paper.tex`; the paper itself is not part of this package.

| Script | Paper item |
|---|---|
| `combined_valid.py` | Table V (Combined strategy, four valid pairs) |
| `llama_prec_combined.py` | Llama FP16 vs 4-bit McNemar tests on Table V |
| `refusal_sensitivity.py` | Robustness of the scoring: lenient refusal rule; writes `results/refusal_sensitivity.csv` |
| `paper_numcheck.py`, `paper_numcheck2.py`, `paper_tablecheck.py` | Consistency checks of the paper's numbers against `results/` |
| `export_prompts.py` | Regenerates `prompts/` from the logs |

## Re-run the experiments

1. Build the images and start the stack: `docker compose -f docker/docker-compose.yml up -d`.
   Paths in the compose file are relative to the original project root. Adjust the volume
   paths, or place `code/`, `data/` and `spec/spec.md` under `./work/`.
2. Inside each `exp-*` container, pull its model: `ollama pull <tag>`.
3. Check that the digest matches `ENVIRONMENT.md`, then disconnect the container from the
   network: `docker network disconnect <net> <container>`.
4. Run `run.py` with the arguments listed in `RUNS.md`.
   - Decoding is fixed in `run.py`: temperature 0, top-k 1, seed 0, context 4096, max output
     160 tokens for Llama-2 and 1024 for DeepSeek, `think: true` for DeepSeek.
   - `--duty 0.4` only throttles GPU use (it sleeps between calls). It does not change any
     prompt or option.
5. Run `final_tables.py` as above.

We did not test whether a fresh run reproduces the logged replies exactly. GPU kernels and
request batching can change greedy outputs slightly, so the logs are the reference record.

## Integrity

`SHA256SUMS` lists every file in this package. Verify it with `sha256sum -c SHA256SUMS`.
