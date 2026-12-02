# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Jov3c/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Jov3c/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine. `main.py` is a makefun-compress
packed build; its readable source is `main_v7.py`. Bitboards, negamax
PVS, transposition table, capture quiescence, fitted evaluation.
Deterministic: fixed node budget, never a clock; plays over HTTP.

```sh
MAKEFUN_ENV_URL=<contest-env-url> python3 main.py
```
