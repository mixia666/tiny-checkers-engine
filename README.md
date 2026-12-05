# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mixia666/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mixia666/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python, built for make.fun's
"The strongest checkers engine in 4 KB of Python" bounty —
see the bounty page at https://make.fun/bounty/tiny-checkers-01-run-20261201.

`main.py` is the whole engine: 32-square board, compulsory captures
with multi-jumps, crowning ends the move, iterative-deepening
alpha-beta search with a transposition table and capture quiescence
to a fixed node budget (deterministic: no clock, no randomness), and
a material + advancement evaluation. It plays through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).
