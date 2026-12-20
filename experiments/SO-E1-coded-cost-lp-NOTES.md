# SO-E1: classical coded cost of two placed demands by linear programming — outcome

Registration: GO-P-2026-093, `prereg/GO-P-2026-093-so-e1-coded-cost-lp.md` (sealed, commit `d3cd5ac`,
retrospective: partial — the coarsest level was run before sealing and is disclosed there).
The sealed file is not edited; the outcome is recorded here.

Run: 2026-12-19, 21:53 to 23:10 UTC, one process, `python so_e1_lp.py --out so_e1_results.json`
(Python 3.12.3, NumPy 2.2.6, SciPy 1.17.1, HiGHS). Instrument
`experiments/spectral_observation/so_e1_lp.py`, sha256 `fa0eb060…5a471`, identical to the
hash recorded in the registration. Results
`experiments/spectral_observation/so_e1_results.json`, sha256 `ea3480e1…50d37`.

| Instance | Lattice spacing | Sites | Program value | Scalar scheme | Cut bound | Seconds |
|---|---|---|---|---|---|---|
| One bit to two receivers | 0.25 | 50 | 1.9318516526 | 1.9318516526 | 1.7071068 | 0.3 |
| | 0.125 | 170 | 1.9318516526 | | | 30.9 |
| | 1/12 | 362 | 1.9318516526 | | | 712.1 |
| XOR triad, source distance 2 | 0.25 | 71 | 5.1547005384 | 5.1547005384 | 4.8602223 | 9.2 |
| | 0.1875 | 108 | 5.1547005384 | | | 60.6 |
| | 0.125 | 229 | 5.1547005384 | | | 1580.9 |
| XOR triad, source distance 4 | 0.25 | 73 | 9.1547005384 | 9.1547005384 | 8.8222044 | 10.1 |
| | 0.1875 | 110 | 9.1547005384 | | | 100.9 |
| | 0.125 | 231 | 9.1547005384 | | | 2135.4 |

Every optimal support is acyclic; capacities are {1} for the multicast and {1, 2} for the
XOR triad.

## Scoring against the sealed rules

- **P1 (one bit to two receivers): PASS.** All three levels equal the Steiner length
  within 1e-6 (largest difference 0 to the printed precision).
- **P2 (XOR triad): PASS.** All six levels equal 2D + 2 sqrt3 / 3 within 1e-6 (largest
  difference 2e-15).

Scored by the session that wrote the registration and the instrument; no independent
grader has checked it.

## What this does and does not show

On every site set tested, the classical cost is above the hyperplane-cut bound: by 0.2247
for the multicast, 0.2945 and 0.3325 for the XOR triad. This supports, and does not prove,
the same for unrestricted relay placement in the plane. The limits in the registration
stand: floating-point LP, a square lattice, fixed boxes. That the program value is the
exact coded cost of the XOR triad rests on a proof sketch (note, Proposition "exact") that
has not been independently reviewed.

## Process fault, and its correction

The registration was sealed and committed under the identifier 092, which
`claims/REGISTRY-ACCOUNTING.md` had reserved on 2026-11-20 for the T1 worked result. No
registry row was added for SO-E1, and no fresh-session reread was done before sealing
(AGENTS.md section 4, steps 1 and 2). Found 2026-12-20 while recording this outcome.

Corrected 2026-12-20 on the author's instruction: the file is renamed to 093 with a dated
amendment appended after the sealed text (commit `a00f407`), the change is disclosed in
`prereg/SEAL-DISCLOSURES.json`, and the registry has a row for 093. The sealed text and
the instrument still read 092 and are left unchanged. The skipped reread cannot be made
up after the run; it stays on record as skipped.
