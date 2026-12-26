# Caps in AG(7,3): a computer-assisted proof that a(7) ≤ 260

> Preprint and code, 26 December 2026. Not peer reviewed.

**Claim.** Every cap in AG(7,3) = F₃⁷ (a set with no three distinct points summing to zero) has at most 260 points. With the Calderbank–Fishburn construction, 236 ≤ a(7) ≤ 260. This improves our earlier bound [263](https://github.com/Freeky7819/caps-ag73-263).

**Paper:** [`paper/caps260.pdf`](paper/caps260.pdf) (source `paper/caps260.tex`); preprint on Zenodo, DOI [10.5281/zenodo.25661336](https://doi.org/10.5281/zenodo.25661336) (all versions).

## The argument in four lines

1. **Dimension 6.** Every cap with at least 101 points shares at least 84 points with some 112-cap. The last step excludes 361 explicit 3×3 grids by exhaustive search.
2. **Moments.** Two exact identities over the 1093 directions force a direction with one of 136 profiles.
3. **Certificates.** Integer certificates reduce the list to the profile H = (100,100,61), with both 100-layers distant from every 112-cap.
4. **All views at once.** A Parseval-type inequality, summed over all directions with profile H, is contradicted for every possible number of them.

## What was checked, and what was not

| Part | Status |
|---|---|
| 361 grids (largest search) | second program, written separately: 108,905 blocks, 15,375,182,057 cases, 0 open (`independent/K_second_program`) |
| tests for both programs | 458 tests with known answers and planted errors (`independent/T_tests`); the second program answers all 458 correctly. One of them, T306, needed a search split into 19,743 parts (`independent/K_second_program/T306_split`). The first program gives no wrong answer; it reports 30 cases as open and 47 are outside its scope |
| dimension six, argument and code | referee pass, all parts confirmed (`independent/G_referee_geometry`); most full searches were checked there only from the archive and on samples |
| closing step | referee pass, all eight points confirmed, given the six-dimensional statements (`independent/R_referee_closing`) |
| near caps (Prop. 3.2) | blind re-derivation passed (`independent/blind_attempts/A`) |
| other blind re-derivations | **undecided**, no counterexample (`independent/blind_attempts`) |
| closing step from this package | 29 verifiers, output identical to the archive (25 December 2026, 16 minutes on 2 cores) |
| all 47 steps in one run from a clean copy | done, 26 December 2026, rented server, about 3 hours with 16 workers, no failed step, closing output identical to the archive (`independent/full_run`) |

The theorem as a whole is **not** blindly re-derived. The second program was written by a model from the same laboratory as the first one. See Section 7 of the paper.

## Reproduction

```sh
python3 reproduce.py list             # the 47 steps
python3 reproduce.py quick -j 2       # steps 1-9, a few minutes
python3 reproduce.py closing -j 4     # the closing step, about 20 minutes on 2 cores
python3 reproduce.py all -j 16        # everything, about 3 hours on a 52-core server
```
Needs Linux, Python ≥ 3.11 and `g++` with OpenMP. Every step should end with `rc=0`, and the closing step with `a(7) <= 260`. The second program has its own instructions in `independent/K_second_program`.

## Layout

See [MAP.md](MAP.md). Most code comments and reports are in Slovenian; [GLOSSARY.md](GLOSSARY.md) translates the terms that matter. Links in `chain/` to the development repository (`vmes-lab`) do not open publicly; the same files are under `chain/` at the same path.

## AI disclosure and license

The ideas and the approach are the author's; the mathematical development, code and verification were done with AI systems under his direction ([AI_DISCLOSURE.md](AI_DISCLOSURE.md)). Code MIT, text and data CC BY 4.0 ([LICENSE](LICENSE)). Reports of errors are very welcome.
