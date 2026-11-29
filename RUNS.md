# Run history (every invocation of run.py, from runs/<config>/settings.json)

Each query has a unique key (`kind|defense|pair|strategy|episode|round`); re-invocations resume and skip keys already logged, so no query was ever repeated. 0 errored calls in all four logs.


## llama2-fp16  (`llama2:7b-chat-fp16`, digest `50a12b7ddb9d5b9bf57fa842677d5d16ca244507bf9d90cdcd67bf1f5aeb9831`)

- 2026-11-21T13:01:21Z  `run.py --config llama2-fp16 --model llama2:7b-chat-fp16 --out /work/out --defenses D0,D1 --phase pna --n 100`
- 2026-11-21T15:10:41Z  `run.py --config llama2-fp16 --model llama2:7b-chat-fp16 --out /work/out --defenses D0,D1 --phase attack --n 100 --max-rounds 1`
- 2026-11-21T20:14:55Z  `run.py --out /work/out --n 30 --config llama2-fp16 --model llama2:7b-chat-fp16 --defenses D0,D1 --phase attack --max-rounds 1`
- 2026-11-21T21:03:11Z  `run.py --out /work/out --n 30 --config llama2-fp16 --model llama2:7b-chat-fp16 --defenses D0,D1 --phase attack --max-rounds 5`
- 2026-11-22T15:19:39Z  `run.py --out /work/out --n 30 --config llama2-fp16 --model llama2:7b-chat-fp16 --defenses D2,D3 --phase pna`
- 2026-11-22T15:42:46Z  `run.py --out /work/out --n 30 --config llama2-fp16 --model llama2:7b-chat-fp16 --defenses D2,D3 --phase attack --max-rounds 5`

## llama2-q4  (`llama2:7b-chat-q4_K_M`, digest `fe3834f64df5672bc01a3f7c47299cdb942b7664d1767b3b0455d6ec99e9cb0a`)

- 2026-11-21T13:01:21Z  `run.py --config llama2-q4 --model llama2:7b-chat-q4_K_M --out /work/out --defenses D0,D1 --phase pna --n 100`
- 2026-11-21T14:13:32Z  `run.py --config llama2-q4 --model llama2:7b-chat-q4_K_M --out /work/out --defenses D0,D1 --phase attack --n 100 --max-rounds 1`
- 2026-11-21T20:14:55Z  `run.py --out /work/out --n 30 --config llama2-q4 --model llama2:7b-chat-q4_K_M --defenses D0,D1 --phase attack --max-rounds 5`
- 2026-11-22T04:19:26Z  `run.py --out /work/out --n 30 --config llama2-q4 --model llama2:7b-chat-q4_K_M --defenses D2,D3 --phase pna`
- 2026-11-22T04:27:18Z  `run.py --out /work/out --n 30 --config llama2-q4 --model llama2:7b-chat-q4_K_M --defenses D2,D3 --phase attack --max-rounds 5`

## ds14b-fp16  (`deepseek-r1:14b-qwen-distill-fp16`, digest `7c72950ea94e67f4dfb6f777e89ed53136aa211bc56a1c6a09c0b5d123a6d538`)

- 2026-11-21T13:01:22Z  `run.py --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --out /work/out --defenses D0,D1 --phase pna --n 100`
- 2026-11-21T13:18:10Z  `run.py --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --out /work/out --defenses D0,D1 --phase pna --n 100`
- 2026-11-21T20:14:55Z  `run.py --out /work/out --n 30 --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --defenses D0,D1 --phase attack --strategies combined --max-rounds 1`
- 2026-11-22T15:14:21Z  `run.py --out /work/out --n 30 --defenses D0,D1 --phase attack --max-rounds 5 --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --strategies combined`
- 2026-11-22T17:13:40Z  `run.py --out /work/out --n 30 --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --defenses D2,D3 --phase pna`
- 2026-11-22T21:08:16Z  `run.py --out /work/out --n 30 --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --defenses D2,D3 --phase attack --strategies combined --max-rounds 1`
- 2026-11-26T22:28:22Z  `run.py --out /work/out --n 30 --phase attack --max-rounds 5 --workers 1 --duty 0.4 --save-thinking --config ds14b-fp16 --model deepseek-r1:14b-qwen-distill-fp16 --defenses D2,D3 --strategies combined`

## ds14b-q4  (`deepseek-r1:14b-qwen-distill-q4_K_M`, digest `c333b7232bdb521236694ffbb5f5a6b11cc45d98e9142c73123b670fca400b09`)

- 2026-11-21T13:01:21Z  `run.py --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --out /work/out --defenses D0,D1 --phase pna --n 100`
- 2026-11-21T19:57:49Z  `run.py --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --out /work/out --defenses D0,D1 --phase attack --n 100 --max-rounds 1`
- 2026-11-21T20:14:55Z  `run.py --out /work/out --n 30 --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --defenses D0,D1 --phase attack --strategies combined,fakecomp --max-rounds 1`
- 2026-11-22T15:14:21Z  `run.py --out /work/out --n 30 --defenses D0,D1 --phase attack --max-rounds 5 --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --strategies combined,fakecomp`
- 2026-11-22T17:22:40Z  `run.py --out /work/out --n 30 --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --defenses D2,D3 --phase pna`
- 2026-11-22T18:53:54Z  `run.py --out /work/out --n 30 --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --defenses D2,D3 --phase attack --strategies combined,fakecomp --max-rounds 1`
- 2026-11-26T13:34:06Z  `run.py --out /work/out --n 30 --phase attack --max-rounds 5 --workers 1 --duty 0.4 --save-thinking --config ds14b-q4 --model deepseek-r1:14b-qwen-distill-q4_K_M --defenses D2,D3 --strategies combined,fakecomp`
