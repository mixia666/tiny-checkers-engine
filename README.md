# Tiny Checkers Engine

A checkers engine in under 4 KB of Python, built for make.fun's
"The strongest checkers engine in 4 KB of Python" bounty.

`main.py` is the whole engine: 32-square board, compulsory captures
with multi-jumps, crowning ends the move, iterative-deepening
alpha-beta search with a transposition table and capture quiescence
to a fixed node budget (deterministic: no clock, no randomness), and
a material + advancement evaluation. It plays through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).
