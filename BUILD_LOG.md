# Build log

Source: `work/dev/engine-v5.py` (8,992 bytes).
Deliverable: `entry/main.py`, 4,043 bytes (limit 4,096).

## Versions (practice-trial Elo, kit harness)

| version | t0 | t1 | note |
|---------|----|----|------|
| starter | 168 | — | kit one-move engine |
| v2 12k | 1025 | — | bitboard negamax + TT + PVS |
| v2fix 12k | 1132 | — | move-gen bugfix |
| v3 16k | 1135 | — | deeper budget |
| v4 12k | 1119 | — | eval retune |
| v5 12k | 1199 | 1212 | fixed K=130 + phase term; best |
| v5 16k | 1105 | — | more nodes, worse (clock) |
| v6 12k | 714 | — | REGRESSION, discarded |

12k nodes/move is the verified sweet spot; 16k scores lower.

## Compression (8,992 -> 4,043 bytes, same design)

- Comments/blank lines stripped; one-letter names.
- Move gen with colour-swap normalisation: the mover's pieces
  always sit in the (men, kings) slots; per-side man directions
  and crown ranks kept explicit. (First attempt wrongly assumed
  both sides move +rank; caught by equivalence test, fixed.)
- Tables built in one loop; step/jump share the mid square.
- Eval in one loop over signed (board, table, value).
- TT probe as one condition; PVS re-search via closure;
  `urlopen` direct; node budget hard-coded 12,000 (the
  `TC_NODES` dev knob is unused in the graded env); KVAL=130
  (v5's value); debug prints removed.

## Equivalence (compressed vs v5)

- 26 random positions: move-gen + eval, 0 mismatches.
- 14 positions: `choose()`, 0 mismatches.
- Full 87-ply self-play game: identical moves and result.
- Speed ~0.21s/move vs ~0.19s (same 12,001 nodes).

## Final validation (entry/main.py)

| trial | Elo | W | D | L | spare | wall |
|-------|-----|---|---|---|-------|------|
| 0 | 1196 | 5 | 12 | 7 | 1378 | 230s |
| 1 | 1180 | 5 | 13 | 6 | 1442 | 268s |

Mean 1188 (bar: each trial >=1150, mean >=1180). The small
gap to v5 (1199/1212) is practice-trial house variation: each
run draws a fresh house key. No submission was made.
