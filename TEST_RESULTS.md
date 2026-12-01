# Test results — tiny-checkers-01-run-20261201

`main.py` 4095 B, Python stdlib only. Bitboard alpha-beta, iterative
deepening, fixed 12,000-node budget/move (never a clock), transposition
table, capture-first ordering, quiescence through forced captures.
Eval: man 100 / king 175 + piece-square + trade term. Deterministic.

## Trial-0 (kit env + official scorer), 1 Dec 2026, 24 games

- Shipped (4095 B): **Elo 1238**, 4W/12D/8L, spare 1191, think
  181.4 s / 1241 moves (avg 0.146 s). No move over 10 s.
- Pre-golf: Elo 1245, 4/15/5. Buggy 4079 B: Elo 1209, 4/15/5.
  Fixes cost nothing.

## Move-gen validation

Engine vs env `legal_moves`, every position: 1241 positions, 0
set-mismatches, 0 order-diffs. King capture-circuit unit-tested:
king survives, victims removed, duplicate paths deduped to 1.

## Baseline (checkers-lite port, depth 7, same trial)

**Elo 920**, 3W/14D/7L, spare 787. Our lead: **+318 Elo**.

## Speed

Startpos 60,005 nodes / 1.33 s = 44,950 nps. Middlegame ~67k nps.

## 2-pass critique (SolAPI gpt-6.1-sol, harshest-judge draft)

Pass 1: 66/100 (king-circuit bug + TT mate-score issue, both fixed).
Pass 2: **78/100** (fixes verified sound; remaining: no 400-ply
horizon, no killers, HTTP retry).
LICENSE: SPDX-only (SPDX-License-Identifier: MIT) — minimal form to fit the 8192-byte repo cap; full MIT text omitted deliberately.
