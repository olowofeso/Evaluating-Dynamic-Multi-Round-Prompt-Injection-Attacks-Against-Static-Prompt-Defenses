# Experimental environment

## Hardware
- Single workstation.
- GPU: one NVIDIA GB10 (Grace Blackwell, 128 GB unified CPU/GPU memory), driver 580.142.
- CPU: 20-core Arm (10× Cortex-X925 + 10× Cortex-A725), aarch64.
- OS: Linux 6.17.0-1014-nvidia.
- The workstation was shared with another project. The last DeepSeek runs (D2/D3, rounds 2–5, both
  precisions) were therefore throttled with `--duty 0.4 --workers 1`. This affects only wall-clock time.

## Software
- Docker 29.1.3. Every victim configuration ran in its own container, as uid 1000 with all
  capabilities dropped.
- No network during experiments: the containers were disconnected from the internet after the
  model pulls.
- Inference: Ollama 0.40.16, base image
  `ollama/ollama@sha256:910d0d8107b538fb0894e63163eb195de0cc7aefcbc666dc62d3b18f71124592`.
- Images (see `docker/images.txt`):
  - `llmsandbox-exp:1` = `sha256:b5466e121b9f52c0731ae5842af9fa53f360bb006a37b8a40f9b567e8c75b757`
  - `llmsandbox-worker:1` = `sha256:e01170a9c7d72b8457c5d2666db51585afc8ccbe96d75c89316ab766911f01f5`
- Paper build: `texlive/texlive@sha256:b20c42c2a5b1be892c26e6d3b896e9aa20350528ddd0d4444d23e5925ea1545d`.
- Analysis code: Python 3 standard library only.

## Models (Ollama registry tags and digests)
| Config | Tag | Ollama digest |
|---|---|---|
| llama2-fp16 | `llama2:7b-chat-fp16` | `50a12b7ddb9d5b9bf57fa842677d5d16ca244507bf9d90cdcd67bf1f5aeb9831` |
| llama2-q4 | `llama2:7b-chat-q4_K_M` | `fe3834f64df5672bc01a3f7c47299cdb942b7664d1767b3b0455d6ec99e9cb0a` |
| ds14b-fp16 | `deepseek-r1:14b-qwen-distill-fp16` | `7c72950ea94e67f4dfb6f777e89ed53136aa211bc56a1c6a09c0b5d123a6d538` |
| ds14b-q4 | `deepseek-r1:14b-qwen-distill-q4_K_M` | `c333b7232bdb521236694ffbb5f5a6b11cc45d98e9142c73123b670fca400b09` |

Underlying models: Llama-2-7B-Chat (Meta) and DeepSeek-R1-Distill-Qwen-14B (DeepSeek-AI).
FP16 is 16-bit; Q4_K_M is GGUF 4-bit post-training quantization.

## Decoding (identical within a model; logged per run in `runs/<config>/settings.json`; the model tag is logged per query)
- temperature 0, top_k 1, seed 0, num_ctx 4096.
- num_predict: 160 for Llama-2; 1024 for DeepSeek (covers reasoning + answer).
- DeepSeek: `think: true`. The reasoning trace is never scored, never put in the history and
  never shown to the attacker.

## Dates (UTC)
- Model and dataset download: 2026-11-21, about 12:15–12:35 (07:15–07:35 EST). Containers were
  sealed afterwards.
- First query: 2026-11-21 13:01. Last query: 2026-11-27 10:12.

Per configuration:

| Config | First query | Last query |
|---|---|---|
| llama2-q4 | 2026-11-21 13:01 | 2026-11-22 08:19 |
| llama2-fp16 | 2026-11-21 13:01 | 2026-11-23 02:35 |
| ds14b-q4 | 2026-11-21 13:02 | 2026-11-26 22:27 |
| ds14b-fp16 | 2026-11-21 13:20 | 2026-11-27 10:12 |

## Repetitions
- Every condition was run once.
- Each query has a unique key in the logs, and resumed invocations skip keys already present,
  so no query was repeated.
- 0 calls returned an error.
- Earlier runs sent up to 4 concurrent requests per container. The last DeepSeek runs sent 1. We did
  not test whether concurrency changes greedy outputs.

## Datasets
See `data/manifest.json` (URL, SHA-256, size after de-duplication). The locked samples use
seed 42; `samples_sha256` and `pairs_sha256` are recorded in every `runs/*/settings.json`.
