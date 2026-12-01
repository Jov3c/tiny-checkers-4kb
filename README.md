# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in a single `main.py` of at most
4,096 bytes, written for the make.fun "strongest checkers engine in 4 KB of
Python" bounty. Bitboard move generation, negamax alpha-beta search with a
transposition table, capture quiescence and piece-square evaluation. It
plays deterministically (fixed depth and node budget, never a clock) and
talks to the contest environment over HTTP.
