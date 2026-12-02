# Tiny Checkers — design notes

Search: bitboard PVS alpha-beta, transposition table,
killer/history ordering, LMR, capture-only quiescence.
Fixed node budget per move; larger with eight or fewer pieces.

Tablebase: retrograde solver for positions of three or fewer
pieces (406,248 states, 384,554 decisive); draws are
left to the search and its gradient.

Scoring: man 100, king 130, centrality, piece-square tables,
phase-scaled tempo, mobility term.

Layout: main.py loads the minified engine (LZMA + base85)
from p1.txt, p2.txt.

v7 repair — the first submission scored working=0 in the
server pod. Startup is now instant (tablebase builds in a
background thread), the server connection retries instead
of dying on a refused first poll, each move has an 8-second
wall-clock cap, and integer keys plus compact arrays cut
peak memory from 238 MB to 166 MB. Serve test: 20 moves
answered after a 10s dead server. Grades:
1280/1267/1316.
