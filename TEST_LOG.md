# TEST_LOG — checkers-4kb-python

Engine: alpha-beta + node budget (2k/4.5k/8k by pieces), TT, move ordering, capture quiescence. Python 3.13 stdlib only, deterministic (no clock/random). `main.py` 4068 byte.

## Unit tests (local)

- Move-gen: start 7 moves, single/multi-jump, crowning stops a jump, king 4-dir jumps, blocked = no moves, men cannot jump backwards — all pass.
- Move-gen vs env server: 84 positions, 0 mismatches (random playout, trial-0).

## grade-local --driver process (Python 3.13.1)

| Trial | W | D | L | Elo | Replay | Clock |
|---|---:|---:|---:|---:|:---:|---:|
| 0 | 6 | 12 | 6 | 982 | MATCH | ~200 s |
| 1 | 6 | 11 | 7 | 980 | MATCH | ~200 s |
| 2 | 10 | 10 | 4 | 1022 | MATCH | ~200 s |
| 3 | 5 | 13 | 6 | 952 | MATCH | ~200 s |
| 4 | 7 | 13 | 4 | 913 | MATCH | ~200 s |
| 5 | 7 | 13 | 4 | 977 | MATCH | ~200 s |
| 6 | 4 | 14 | 6 | 969 | MATCH | ~200 s |
| mean | 6.4 | 12.3 | 5.3 | 971 | 7/7 | no time loss |

Mean Elo 971 (90% interval 946-995). Bugs fixed during dev: men jumped backwards (illegal, HTTP 400); node budget too big for the 360 s clock (trial 4 at old budget used 355 s and replay mismatched).
