# One-Shot TypeScript Prompt Formula — v3

[![Bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/israeladewumi/ts-prompt-formula-v3-makefun/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/israeladewumi/ts-prompt-formula-v3-makefun/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty
`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`.

`main.py` writes the prompt formula to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR`, default `/output`). The formula
is the text a developer pastes to an AI coding agent to produce
a clean, zero-bug TypeScript app in a single pass.

v3 keeps v2's spine (accountable staff-engineer role, plan-first,
strict typing with named mechanisms, typed errors, pasted-proof
gates, NOT SHIPPED by default, placeholders and variants) and
adds three mechanisms v2 lacked: acceptance traceability (spec
to acceptance list, item to test, ticked list at handover), an
adversarial attack pass (five likeliest bug classes, each with a
killing test, no mocked core), and live proof (smoke-run the
core flow in the running app, verdict-first handover). The
gameable coverage floor was cut to fund them inside the cap.

v3 replaces v2 (round 2: rank 101 of 3,021).

Run it:

    python3 main.py

Output: UTF-8 text, 998 characters, byte-identical on every run.
