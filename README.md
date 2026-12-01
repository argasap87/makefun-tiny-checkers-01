[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/argasap87/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/argasap87/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

An 8x8 English draughts engine in 4,068 bytes of stdlib-only Python
(`main.py`), built for make.fun's "strongest checkers engine in 4 KB"
bounty. Alpha-beta with a transposition table, history move ordering and
quiescence through forced captures; every multi-jump is folded into one
macro-move, and a move that crowns a man earns a depth extension. The
search runs on a fixed node budget scaled by pieces left (8k–30k), never
on a clock, so a replay plays the same moves. Locally it beat the house
baseline (checkers-lite, depth 7) 4–0 with 4 draws in 8 games, and scored
Elo 1061–1078 on the kit's practice trials.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=1 python3 main.py
```

It talks to the env alone over HTTP (`/game`, `/move`), calls no model
and no other service, and reads no file but its own bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=aliarga87&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
