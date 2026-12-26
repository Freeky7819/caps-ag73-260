# Test T306, split search

`razrez.py` takes the search routine of the second program (`vogali.hpp`, unchanged) and adds an exit at a fixed depth. Every branch is then finished by the original `visit`. The wrapper `razdeljen.cpp` was written by Claude, not by the author of the second program.

Result (26 December 2026): `ne` (no such set exists), 19,743 of 19,743 parts, 1,844,841,472,719 nodes. This is the expected answer. Controls: tests T210 and T340 visit exactly the same number of nodes with and without splitting; T209 and T305 return valid witnesses. 26 parts were recomputed on another machine with identical node counts.
