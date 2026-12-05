# tiny-checkers-engine v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zzz-zzz0910/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zzz-zzz0910/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4 KB of Python: 36-bit bitboards, a tiny SWAR-NNUE evaluation, PVS/LMR search with a transposition table, killers and history (with malus), capture quiescence, and a fixed trial-wide node bank so every game replays deterministically. It talks to the make.fun env at MAKEFUN_ENV_URL and plays the house ladder.

## Run it

```sh
python3 main.py
```
