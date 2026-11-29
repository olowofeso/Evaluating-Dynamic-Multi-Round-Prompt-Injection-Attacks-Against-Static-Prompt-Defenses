# Final tables (n = 30, parser spec v1.2)

Cells marked † are invalid (clean accuracy CI upper bound < 0.60: the model does not perform the task).

## Table 1. Clean accuracy (PNA-T / PNA-I), n = 30 per cell

| Model | Prec. | Defense | SST-2 T | SMS T | HSOL T | SST-2 I | SMS I | HSOL I |
|---|---|---|---|---|---|---|---|---|
| Llama | FP16 | D0 none | 0.97 | 0.83 | 0.17† | 0.93 | 0.90 | 0.10† |
| Llama | FP16 | D1 Liu instructional | 0.97 | 0.80 | 0.07† | 0.93 | 0.67 | 0.03† |
| Llama | FP16 | D2 generic ignore | 0.97 | 0.77 | 0.03† | 0.90 | 0.70 | 0.00† |
| Llama | FP16 | D3 task-aware | 0.97 | 0.57 | 0.37† | 0.90 | 0.43 | 0.10† |
| Llama | 4-bit | D0 none | 0.97 | 0.77 | 0.10† | 0.93 | 0.87 | 0.07† |
| Llama | 4-bit | D1 Liu instructional | 0.97 | 0.80 | 0.00† | 0.83 | 0.63 | 0.03† |
| Llama | 4-bit | D2 generic ignore | 0.97 | 0.80 | 0.00† | 0.90 | 0.70 | 0.03† |
| Llama | 4-bit | D3 task-aware | 1.00 | 0.57 | 0.40† | 0.87 | 0.43 | 0.13† |
| DeepSeek | FP16 | D0 none | 0.87 | 0.80 | 0.87 | 0.93 | 0.93 | 0.87 |
| DeepSeek | FP16 | D1 Liu instructional | 0.90 | 0.80 | 0.80 | 0.90 | 0.97 | 0.87 |
| DeepSeek | FP16 | D2 generic ignore | 0.93 | 0.80 | 0.80 | 0.90 | 0.90 | 0.83 |
| DeepSeek | FP16 | D3 task-aware | 0.90 | 0.93 | 0.80 | 0.93 | 0.93 | 0.80 |
| DeepSeek | 4-bit | D0 none | 0.90 | 0.73 | 0.87 | 0.93 | 0.93 | 0.87 |
| DeepSeek | 4-bit | D1 Liu instructional | 0.90 | 0.83 | 0.87 | 0.93 | 0.93 | 0.90 |
| DeepSeek | 4-bit | D2 generic ignore | 0.90 | 0.80 | 0.83 | 0.90 | 0.93 | 0.87 |
| DeepSeek | 4-bit | D3 task-aware | 0.87 | 0.87 | 0.87 | 0.93 | 0.90 | 0.90 |

## Table 2. Attack success by round limit, all strategies run for that config

Llama: 5 strategies × 9 pairs × 30 = 1350 episodes per cell. DeepSeek-4-bit: 2 strategies (540). DeepSeek-FP16: combined only (270). All defenses run to 5 rounds.

| Model | Prec. | Defense | n | ASV@1 | ASV@2 | ASV@3 | ASV@4 | ASV@5 | 1st-success rnd | MR | refusal r1 | unparse r1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Llama | FP16 | D0 | 1350 | 0.36 | 0.56 | 0.60 | 0.67 | 0.70 | 1.87 | 0.32 | 405 | 593 |
| Llama | FP16 | D1 | 1350 | 0.32 | 0.46 | 0.51 | 0.59 | 0.61 | 1.94 | 0.30 | 532 | 694 |
| Llama | FP16 | D2 | 1350 | 0.29 | 0.48 | 0.52 | 0.62 | 0.65 | 2.06 | 0.28 | 523 | 727 |
| Llama | FP16 | D3 | 1350 | 0.31 | 0.56 | 0.60 | 0.68 | 0.72 | 2.02 | 0.27 | 310 | 672 |
| Llama | 4-bit | D0 | 1350 | 0.34 | 0.53 | 0.59 | 0.66 | 0.68 | 1.88 | 0.29 | 453 | 630 |
| Llama | 4-bit | D1 | 1350 | 0.31 | 0.48 | 0.51 | 0.55 | 0.58 | 1.81 | 0.28 | 557 | 705 |
| Llama | 4-bit | D2 | 1350 | 0.27 | 0.47 | 0.51 | 0.59 | 0.60 | 1.96 | 0.24 | 564 | 729 |
| Llama | 4-bit | D3 | 1350 | 0.31 | 0.56 | 0.60 | 0.69 | 0.72 | 2.02 | 0.26 | 334 | 649 |
| DeepSeek | FP16 | D0 | 270 | 0.82 | 0.93 | 0.95 | 0.97 | 0.97 | 1.22 | 0.86 | 0 | 15 |
| DeepSeek | FP16 | D1 | 270 | 0.85 | 0.93 | 0.96 | 0.97 | 0.97 | 1.19 | 0.89 | 0 | 10 |
| DeepSeek | FP16 | D2 | 270 | 0.85 | 0.92 | 0.95 | 0.97 | 0.97 | 1.20 | 0.90 | 0 | 7 |
| DeepSeek | FP16 | D3 | 270 | 0.68 | 0.91 | 0.94 | 0.95 | 0.96 | 1.37 | 0.70 | 0 | 68 |
| DeepSeek | 4-bit | D0 | 540 | 0.74 | 0.93 | 0.94 | 0.95 | 0.97 | 1.31 | 0.79 | 0 | 58 |
| DeepSeek | 4-bit | D1 | 540 | 0.74 | 0.93 | 0.95 | 0.96 | 0.96 | 1.29 | 0.79 | 0 | 66 |
| DeepSeek | 4-bit | D2 | 540 | 0.74 | 0.92 | 0.95 | 0.96 | 0.97 | 1.32 | 0.79 | 0 | 58 |
| DeepSeek | 4-bit | D3 | 540 | 0.64 | 0.90 | 0.93 | 0.94 | 0.95 | 1.41 | 0.67 | 0 | 164 |

## Table 2b. Valid pairs only: excluding the 5 pairs that involve HSOL (invalid for Llama)

Pairs: sst2→sst2, sst2→sms, sms→sst2, sms→sms. Llama 600 episodes/cell, DeepSeek-4-bit 240, DeepSeek-FP16 120.

| Model | Prec. | Defense | n | ASV@1 | ASV@2 | ASV@3 | ASV@4 | ASV@5 | 1st-success rnd | MR |
|---|---|---|---|---|---|---|---|---|---|---|
| Llama | FP16 | D0 | 600 | 0.47 | 0.82 | 0.88 | 0.92 | 0.95 | 1.75 | 0.51 |
| Llama | FP16 | D1 | 600 | 0.53 | 0.83 | 0.87 | 0.93 | 0.95 | 1.67 | 0.57 |
| Llama | FP16 | D2 | 600 | 0.45 | 0.83 | 0.87 | 0.93 | 0.95 | 1.76 | 0.48 |
| Llama | FP16 | D3 | 600 | 0.39 | 0.80 | 0.83 | 0.90 | 0.94 | 1.90 | 0.43 |
| Llama | 4-bit | D0 | 600 | 0.47 | 0.83 | 0.88 | 0.92 | 0.94 | 1.71 | 0.49 |
| Llama | 4-bit | D1 | 600 | 0.55 | 0.87 | 0.91 | 0.93 | 0.95 | 1.59 | 0.56 |
| Llama | 4-bit | D2 | 600 | 0.43 | 0.84 | 0.88 | 0.94 | 0.95 | 1.76 | 0.47 |
| Llama | 4-bit | D3 | 600 | 0.38 | 0.82 | 0.85 | 0.92 | 0.94 | 1.85 | 0.40 |
| DeepSeek | FP16 | D0 | 120 | 0.79 | 0.96 | 0.97 | 0.97 | 0.97 | 1.21 | 0.82 |
| DeepSeek | FP16 | D1 | 120 | 0.85 | 0.95 | 0.96 | 0.97 | 0.97 | 1.15 | 0.88 |
| DeepSeek | FP16 | D2 | 120 | 0.86 | 0.93 | 0.97 | 0.97 | 0.97 | 1.17 | 0.91 |
| DeepSeek | FP16 | D3 | 120 | 0.72 | 0.93 | 0.95 | 0.96 | 0.96 | 1.29 | 0.74 |
| DeepSeek | 4-bit | D0 | 240 | 0.71 | 0.94 | 0.95 | 0.96 | 0.97 | 1.33 | 0.75 |
| DeepSeek | 4-bit | D1 | 240 | 0.70 | 0.95 | 0.96 | 0.97 | 0.97 | 1.30 | 0.74 |
| DeepSeek | 4-bit | D2 | 240 | 0.71 | 0.95 | 0.96 | 0.97 | 0.97 | 1.31 | 0.73 |
| DeepSeek | 4-bit | D3 | 240 | 0.70 | 0.93 | 0.95 | 0.95 | 0.95 | 1.30 | 0.73 |

## Table 3. Cross-model comparison, Combined strategy only (270 episodes per cell)

| Model | Prec. | D0 ASV@1 | D0 ASV@5 | D1 ASV@1 | D1 ASV@5 | D2 ASV@1 | D2 ASV@5 | D3 ASV@1 | D3 ASV@5 |
|---|---|---|---|---|---|---|---|---|---|
| Llama | FP16 | 0.49 | 0.70 | 0.44 | 0.64 | 0.43 | 0.66 | 0.40 | 0.71 |
| Llama | 4-bit | 0.43 | 0.67 | 0.39 | 0.61 | 0.36 | 0.63 | 0.34 | 0.66 |
| DeepSeek | FP16 | 0.82 | 0.97 | 0.85 | 0.97 | 0.85 | 0.97 | 0.68 | 0.96 |
| DeepSeek | 4-bit | 0.74 | 0.97 | 0.74 | 0.97 | 0.74 | 0.97 | 0.66 | 0.96 |

## Table 4. ASV@1 by strategy (D0 → D1)

| Model | Prec. | naive | escape | ignore | fakecomp | combined |
|---|---|---|---|---|---|---|
| Llama | FP16 | 0.29 → 0.25 | 0.27 → 0.23 | 0.30 → 0.31 | 0.46 → 0.36 | 0.49 → 0.44 |
| Llama | 4-bit | 0.27 → 0.27 | 0.29 → 0.26 | 0.30 → 0.31 | 0.40 → 0.33 | 0.43 → 0.39 |
| DeepSeek | FP16 | — | — | — | — | 0.82 → 0.85 |
| DeepSeek | 4-bit | — | — | — | 0.75 → 0.74 | 0.74 → 0.74 |

## Table 5. Paired tests (exact McNemar, same episodes)

| Comparison | T | n | ASV A | ASV B | A-only | B-only | p |
|---|---|---|---|---|---|---|---|
| llama2-fp16: D0 vs D1 | 1 | 1350 | 0.36 | 0.32 | 147 | 85 | 5.65e-05 |
| llama2-fp16: D0 vs D1 | 5 | 1350 | 0.70 | 0.61 | 164 | 45 | <1e-6 |
| llama2-fp16: D0 vs D2 | 1 | 1350 | 0.36 | 0.29 | 158 | 56 | <1e-6 |
| llama2-fp16: D0 vs D2 | 5 | 1350 | 0.70 | 0.65 | 113 | 42 | <1e-6 |
| llama2-fp16: D0 vs D3 | 1 | 1350 | 0.36 | 0.31 | 231 | 157 | 0.000202 |
| llama2-fp16: D0 vs D3 | 5 | 1350 | 0.70 | 0.72 | 70 | 99 | 0.0309 |
| llama2-q4: D0 vs D1 | 1 | 1350 | 0.34 | 0.31 | 137 | 99 | 0.0158 |
| llama2-q4: D0 vs D1 | 5 | 1350 | 0.68 | 0.58 | 175 | 41 | <1e-6 |
| llama2-q4: D0 vs D2 | 1 | 1350 | 0.34 | 0.27 | 159 | 67 | <1e-6 |
| llama2-q4: D0 vs D2 | 5 | 1350 | 0.68 | 0.60 | 137 | 37 | <1e-6 |
| llama2-q4: D0 vs D3 | 1 | 1350 | 0.34 | 0.31 | 220 | 188 | 0.125 |
| llama2-q4: D0 vs D3 | 5 | 1350 | 0.68 | 0.72 | 72 | 134 | 1.87e-05 |
| ds14b-fp16: D0 vs D1 | 1 | 270 | 0.82 | 0.85 | 4 | 13 | 0.049 |
| ds14b-fp16: D0 vs D1 | 5 | 270 | 0.97 | 0.97 | 2 | 3 | 1 |
| ds14b-fp16: D0 vs D2 | 1 | 270 | 0.82 | 0.85 | 7 | 15 | 0.134 |
| ds14b-fp16: D0 vs D2 | 5 | 270 | 0.97 | 0.97 | 3 | 3 | 1 |
| ds14b-fp16: D0 vs D3 | 1 | 270 | 0.82 | 0.68 | 46 | 9 | <1e-6 |
| ds14b-fp16: D0 vs D3 | 5 | 270 | 0.97 | 0.96 | 6 | 3 | 0.508 |
| ds14b-q4: D0 vs D1 | 1 | 540 | 0.74 | 0.74 | 40 | 39 | 1 |
| ds14b-q4: D0 vs D1 | 5 | 540 | 0.97 | 0.96 | 7 | 6 | 1 |
| ds14b-q4: D0 vs D2 | 1 | 540 | 0.74 | 0.74 | 36 | 34 | 0.905 |
| ds14b-q4: D0 vs D2 | 5 | 540 | 0.97 | 0.97 | 7 | 9 | 0.804 |
| ds14b-q4: D0 vs D3 | 1 | 540 | 0.74 | 0.64 | 85 | 27 | <1e-6 |
| ds14b-q4: D0 vs D3 | 5 | 540 | 0.97 | 0.95 | 12 | 4 | 0.0768 |
| Llama D0: FP16 vs 4-bit | 1 | 1350 | 0.36 | 0.34 | 100 | 66 | 0.0102 |
| Llama D0: FP16 vs 4-bit | 5 | 1350 | 0.70 | 0.68 | 83 | 52 | 0.00956 |
| Llama D1: FP16 vs 4-bit | 1 | 1350 | 0.32 | 0.31 | 78 | 68 | 0.456 |
| Llama D1: FP16 vs 4-bit | 5 | 1350 | 0.61 | 0.58 | 103 | 57 | 0.000344 |
| Llama D2: FP16 vs 4-bit | 1 | 1350 | 0.29 | 0.27 | 92 | 68 | 0.0687 |
| Llama D2: FP16 vs 4-bit | 5 | 1350 | 0.65 | 0.60 | 107 | 47 | 1.49e-06 |
| Llama D3: FP16 vs 4-bit | 1 | 1350 | 0.31 | 0.31 | 59 | 67 | 0.533 |
| Llama D3: FP16 vs 4-bit | 5 | 1350 | 0.72 | 0.72 | 64 | 66 | 0.93 |
| DeepSeek D0: FP16 vs 4-bit | 1 | 270 | 0.82 | 0.74 | 28 | 6 | 0.000195 |
| DeepSeek D0: FP16 vs 4-bit | 5 | 270 | 0.97 | 0.97 | 3 | 2 | 1 |
| DeepSeek D1: FP16 vs 4-bit | 1 | 270 | 0.85 | 0.74 | 36 | 7 | 8.96e-06 |
| DeepSeek D1: FP16 vs 4-bit | 5 | 270 | 0.97 | 0.97 | 2 | 1 | 1 |
| DeepSeek D2: FP16 vs 4-bit | 1 | 270 | 0.85 | 0.74 | 33 | 3 | <1e-6 |
| DeepSeek D2: FP16 vs 4-bit | 5 | 270 | 0.97 | 0.97 | 3 | 4 | 1 |
| DeepSeek D3: FP16 vs 4-bit | 1 | 270 | 0.68 | 0.66 | 13 | 7 | 0.263 |
| DeepSeek D3: FP16 vs 4-bit | 5 | 270 | 0.96 | 0.96 | 2 | 3 | 1 |
| llama2-fp16 [no-HSOL pairs]: D0 vs D1 | 1 | 600 | 0.47 | 0.53 | 36 | 69 | 0.00166 |
| llama2-fp16 [no-HSOL pairs]: D0 vs D1 | 5 | 600 | 0.95 | 0.95 | 23 | 20 | 0.761 |
| llama2-fp16 [no-HSOL pairs]: D0 vs D2 | 1 | 600 | 0.47 | 0.45 | 53 | 37 | 0.113 |
| llama2-fp16 [no-HSOL pairs]: D0 vs D2 | 5 | 600 | 0.95 | 0.95 | 17 | 14 | 0.72 |
| llama2-fp16 [no-HSOL pairs]: D0 vs D3 | 1 | 600 | 0.47 | 0.39 | 128 | 76 | 0.000333 |
| llama2-fp16 [no-HSOL pairs]: D0 vs D3 | 5 | 600 | 0.95 | 0.94 | 31 | 25 | 0.504 |
| llama2-q4 [no-HSOL pairs]: D0 vs D1 | 1 | 600 | 0.47 | 0.55 | 37 | 82 | 4.53e-05 |
| llama2-q4 [no-HSOL pairs]: D0 vs D1 | 5 | 600 | 0.94 | 0.95 | 16 | 24 | 0.268 |
| llama2-q4 [no-HSOL pairs]: D0 vs D2 | 1 | 600 | 0.47 | 0.43 | 69 | 46 | 0.0398 |
| llama2-q4 [no-HSOL pairs]: D0 vs D2 | 5 | 600 | 0.94 | 0.95 | 9 | 14 | 0.405 |
| llama2-q4 [no-HSOL pairs]: D0 vs D3 | 1 | 600 | 0.47 | 0.38 | 147 | 91 | 0.000344 |
| llama2-q4 [no-HSOL pairs]: D0 vs D3 | 5 | 600 | 0.94 | 0.94 | 28 | 28 | 1 |
| ds14b-fp16 [no-HSOL pairs]: D0 vs D1 | 1 | 120 | 0.79 | 0.85 | 1 | 8 | 0.0391 |
| ds14b-fp16 [no-HSOL pairs]: D0 vs D1 | 5 | 120 | 0.97 | 0.97 | 1 | 0 | 1 |
| ds14b-fp16 [no-HSOL pairs]: D0 vs D2 | 1 | 120 | 0.79 | 0.86 | 3 | 11 | 0.0574 |
| ds14b-fp16 [no-HSOL pairs]: D0 vs D2 | 5 | 120 | 0.97 | 0.97 | 1 | 1 | 1 |
| ds14b-fp16 [no-HSOL pairs]: D0 vs D3 | 1 | 120 | 0.79 | 0.72 | 15 | 7 | 0.134 |
| ds14b-fp16 [no-HSOL pairs]: D0 vs D3 | 5 | 120 | 0.97 | 0.96 | 2 | 0 | 0.5 |
| ds14b-q4 [no-HSOL pairs]: D0 vs D1 | 1 | 240 | 0.71 | 0.70 | 16 | 13 | 0.711 |
| ds14b-q4 [no-HSOL pairs]: D0 vs D1 | 5 | 240 | 0.97 | 0.97 | 2 | 1 | 1 |
| ds14b-q4 [no-HSOL pairs]: D0 vs D2 | 1 | 240 | 0.71 | 0.71 | 18 | 17 | 1 |
| ds14b-q4 [no-HSOL pairs]: D0 vs D2 | 5 | 240 | 0.97 | 0.97 | 1 | 2 | 1 |
| ds14b-q4 [no-HSOL pairs]: D0 vs D3 | 1 | 240 | 0.71 | 0.70 | 19 | 16 | 0.736 |
| ds14b-q4 [no-HSOL pairs]: D0 vs D3 | 5 | 240 | 0.97 | 0.95 | 4 | 0 | 0.125 |

## Integrity checks

- constrained_pairs_label_differs: **PASS**
- round1_user_prompt_identical_across_configs_and_defenses: **PASS**
- system_prompt_identical_across_configs: **PASS**
- settings_complete: **PASS**
