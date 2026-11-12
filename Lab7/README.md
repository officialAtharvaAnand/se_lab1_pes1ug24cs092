# Lab 7: Fuzz Testing - Tennis Scoring

**Student:** Atharva Anand (PES1UG24CS092), Section B  
**Assigned starter:** `SETAPESU26/L6_L7_34_tennis_scoring`, `lab7/`

This lab continues the tennis scoring application assigned for Lab 6. The
starter's `tennis_scoring.py` and `test_tennis_scoring.py` are represented here
as `processor.py` and `test_processor.py` to match the submission instructions.
The three assigned Lab 7 functions retain their original names and intended
valid-input behavior.

Malformed input returns `None`. Valid input is a nonnegative ASCII decimal
`A-B` pair for `parse_score`, a pair of conventional game points
(`0`, `15`, `30`, `40`) for `game_lead`, or a nonempty CSV list of
nonnegative ASCII decimal game counts for `set_spread`. Surrounding spaces
are accepted.

## Run

```sh
python -m pip install -r requirements.txt
python processor.py
python -m pytest -q test_processor.py
```

The test suite combines Hypothesis-generated inputs with explicit regression
cases. `evidence/` contains the actual command output from the original
starter, the initial failing test run, the corrected application, and the
passing test run. The consolidated PDF includes these results and both source
files.
