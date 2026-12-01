[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/argasap87/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/argasap87/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

An 8x8 English draughts engine in 3,722 bytes of stdlib-only Python
(`main.py`, LZMA-packed from the readable `engine_src.py` with the kit's
own `makefun compress`). Alpha-beta with a transposition table,
killer + history move ordering and quiescence through forced captures;
every multi-jump is folded into one macro-move, and a move that crowns
a man earns a depth extension. The eval is material (man 100, king 200)
plus piece-square terms and a trade bonus that grows as pieces leave
the board. The search runs on a fixed per-move node budget scaled by
pieces left (23k–62k, with predictive stopping so a doomed iteration is
never started), never on a clock, so a replay plays the same moves.
Locally it scored Elo 1152–1259 on the kit's practice trials (mean
~1200 over three trials) and beat the house baseline (checkers-lite,
depth 7) 2–0 with 2 draws in 4 games.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=1 python3 main.py
```

It talks to the env alone over HTTP (`/game`, `/move`), calls no model
and no other service, and reads no file but its own bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=aliarga87&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
