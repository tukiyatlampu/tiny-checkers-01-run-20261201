[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tukiyatlampu/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tukiyatlampu/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — 4 KB English draughts engine

[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty entry: a 4,096-byte checkers engine. Bitboard alpha-beta, iterative deepening on a fixed 12,000-node budget per move (never a clock), transposition table, capture-first ordering, quiescence through forced captures. Eval: man 100 / king 175 + piece-square + trade term. Deterministic, stdlib only, no model calls.

Run: `MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py`

Trial-0 (kit env + scorer): Elo 1238 vs house baseline 920 — see `TEST_RESULTS.md`.
