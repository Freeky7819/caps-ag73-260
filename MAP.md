# Map of the repository

| Folder | What |
|---|---|
| `paper/` | paper, PDF and LaTeX source |
| `chain/ros/testi/X-20261219-kape-kompas/astra` | main chain (snapshot A = 2194e81c); start with `VERIGA260.md` |
| `chain/ros/testi/X-20261219-kape-pogledi` | two-view lemmas (snapshot A) |
| `chain/ros/testi/X-20261219-kape-sence/znotraj` | lemma on 40-caps (snapshot S = b6aaba65) |
| `chain/ros/testi/X-20261220-kape-*` | geometric searches and closing certificates (snapshot S) |
| `independent/K_second_program` | second program for the 361 grids, its run record, database of blocks, recount |
| `independent/K_second_program/T306_split` | the one test that was too large for one core: wrapper, input, log of all 19,743 parts |
| `independent/full_run` | summary and logs of the complete rerun of the 47 steps |
| `independent/T_tests` | tests written from the definition only |
| `independent/G_referee_geometry` | referee reports on dimension six (first and final) |
| `independent/R_referee_closing` | referee reports on the closing step |
| `independent/blind_attempts` | blind windows A (near caps passed, fibres undecided), B (sections, distant 101-caps; undecided), C (closing step; undecided) |
| `independent/seeds` | the prompts given to the windows |
| `reproduce.py` | reruns the main chain |

## Changes to the snapshots

After the referee passes these files differ from snapshots A and S:

- `kape-zunaj/izbrisa.cpp`: array initialised to zero (it copied uninitialised values) and `sort` replaced by `stable_sort`; result unchanged, node count now unique.
- `kape-skupna-forma/isti_vektor.py`, `izbor518.py`, `nujni_stik.py`: default path corrected.
- `astra/stikpqr.py`: more blocks in the quick sample; the full run is unchanged.
- `OD98.md`, `STIKPQR.md`, `VERIGA260.md`, `rezultati/stikpqr_python.txt`: descriptions and counts brought up to date.
- `rezultati/ozki100_druga.txt`, `ponovi260.py`, `veriga260.py`, `rezultati/veriga260.txt`: added from later commits of the same branch.
