# Tiny Checkers — design notes

Engine: bitboard alpha-beta (PVS) with transposition table, killer and
history move ordering, late-move reductions, and capture quiescence.
Deterministic cumulative node budget per move; larger budget in the
endgame (8 or fewer pieces on the board).

Endgame: an exact retrograde tablebase for every position with at most
3 pieces is built at startup (406,248 states; 384,554 decisive entries).
The search probes it for decisive results only; drawn table positions
fall through to the normal search so the evaluation gradient survives.

Evaluation: man 100, king 130 plus a centrality bonus, piece-square
tables for men and kings, tempo scaled by phase, mobility term.

Packing: the readable source is minified, compressed with LZMA and
base85-encoded behind a two-line unpacker, landing main.py at 4,085
bytes against the 4,096-byte cap.

Iteration log (local harness, 24-game matches vs the 32k-node house):
base engine with tablebase +89 Elo; draw-value probe level on strength
but faster per game; larger node budget, higher mobility weight and
higher king value all scored worse and were rejected.
Local grade trials for this build: 1280, 1267, 1316.

Verification: the packed entrypoint was differentially tested against
the readable source on 30 positions (opening, midgame, and endgame
with at most 3 pieces) with zero differences in chosen moves and node
counts, and its startup-built table is bit-identical to the reference
tablebase of 384,554 decisive entries.
