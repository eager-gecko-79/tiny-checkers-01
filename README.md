# Tiny Checkers Engine

8x8 English draughts engine in 4,043 bytes of Python (limit 4,096).
Runs as `python3 main.py` against the env at `MAKEFUN_ENV_URL`.

## Design

- Bitboards (32 dark squares); full capture search (multi-jumps,
  crowning ends the move) + quiet moves; captures compulsory.
- Negamax + PVS, persistent transposition table (600k),
  killer moves + history ordering.
- Iterative deepening under a fixed 12,000-node budget per move.
  No clock, no randomness, no model calls.
- Eval: material (man 100, king 130) + piece-square tables +
  a phase term growing the material lead as pieces leave;
  +2 per legal move at quiet leaves.

## Measured (practice trials, kit harness)

| trial | Elo | W | D | L | spare plies |
|-------|-----|---|---|---|-------------|
| 0 | 1196 | 5 | 12 | 7 | 1378 |
| 1 | 1180 | 5 | 13 | 6 | 1442 |
| mean | 1188 | | | | |

Reference (uncompressed v5, same design): 1199 / 1212.
Deterministic: fixed node budget only; replay-safe.
