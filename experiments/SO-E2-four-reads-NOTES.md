# SO-E2: four one-dimensional reads of a two-dimensional source — outcome

Registration: GO-P-2026-094, `prereg/GO-P-2026-094-so-e2-four-reads.md` (sealed 2026-12-20,
commit `76c502b`, before any governed instance was solved). The sealed file is not edited;
the outcome is recorded here.

**Result in one line: the primary prediction P2 FAILS (the hub is not the cheapest
structure at 7 of 9 levels); the secondary prediction P1 PASSES over both fields (a scalar
code is found at 9 of 9 levels); by the sealed per-level rule the coded cost equals the
all-cuts program value at all 9 levels.**

Run: 2026-12-20 21:25 UTC to 2026-12-21 05:36 UTC, one process,
`python so_e2_four_reads.py --out so_e2_results.json` (Python 3.12.3, NumPy 2.2.6,
SciPy 1.17.1, HiGHS), on the SO-E1 host. All nine levels completed; none raised an error.
Instruments `experiments/spectral_observation/so_e2_four_reads.py`, sha256 `80004823…d954b`,
and `so_e1_lp.py`, sha256 `fa0eb060…5a471`: both equal the hashes sealed in the
registration, checked on the run host after the run and against the hashes the script wrote
into the results file. Results `experiments/spectral_observation/so_e2_results.json`,
sha256 `d99011c6…94421`.

Validity check required by the registration: the best hub values recomputed by the script
agree with the sealed table within 1e-6 (largest difference 4.5e-8), so the run is not void.

## Results

Cost is in source symbols times distance. "Hub" is the best of the six hub schemes.

| Instance | h | Sites | Program value | Best hub | Hub minus value | P2 | Code GF(3) | Code GF(5) | Seconds |
|---|---|---|---|---|---|---|---|---|---|
| sq_far | 0.25 | 69 | 5.9907047849 | 6.2309256077 | 0.2402208 | fails (lower) | found | found | 20.6 |
| sq_far | 0.1875 | 109 | 5.9962452091 | 6.2309256077 | 0.2346804 | fails (lower) | found | found | 246.8 |
| sq_far | 0.125 | 227 | 5.9907047849 | 6.2309256077 | 0.2402208 | fails (lower) | found | found | 17576.3 |
| sq_in | 0.25 | 49 | 2.9208096265 | 2.9208096265 | 0 | holds | found | found | 3.0 |
| sq_in | 0.1875 | 86 | 2.9208096265 | 2.9208096265 | 0 | holds | found | found | 50.1 |
| irregular | 0.25 | 97 | 5.8110524894 | 5.9653417715 | 0.1542893 | fails (lower) | found | found | 119.8 |
| irregular | 0.1875 | 152 | 5.8137628199 | 5.9653417715 | 0.1515790 | fails (lower) | found | found | 1425.2 |
| collinear | 0.25 | 126 | 7.5591044387 | 7.5760695447 | 0.0169651 | fails (lower) | found | found | 455.4 |
| collinear | 0.1875 | 200 | 7.5467209444 | 7.5760695447 | 0.0293486 | fails (lower) | found | found | 9565.9 |

At every level the returned support is acyclic, every capacity is 1, no arc was dropped as
noise, and the cost of the integer-capacity support recomputed from the coordinates differs
from the program value by at most 1.8e-15.

## Scoring against the sealed rules (scored by the script; summary line in the results file)

- **P2 (primary: the program value equals the best hub scheme at every level): FAIL.**
  It holds at 2 of 9 levels (both levels of sq_in, where the best "hub" is the source
  itself and all four reads go direct). At the other 7 levels the program value is lower
  than the hub value by more than 1e-6: by 0.240 and 0.235 for sq_far, 0.154 and 0.152 for
  irregular, 0.017 and 0.029 for collinear. No level was higher than the hub value, so no
  level is void. The registration put the chance that P2 holds everywhere at about 0.65
  and named the way it could fail: schemes built from two trees, one per source symbol.
  That is what the solver found.
- **P1 (secondary: a scalar code on the returned support, over GF(3) and over GF(5)):
  PASS for both fields.** `found` at 9 of 9 levels over GF(3) and at 9 of 9 over GF(5);
  no `none`, `fractional`, `cyclic` or `capped`. Each code was re-verified by the script's
  simulation with explicit local coefficients. The searches were small (17 to 230 visits).
- **Per-level conclusion (sealed rule):** a code is found at every level, so at all 9
  levels the coded cost on that site set equals the program value, to the solver's
  tolerance (`cost_equals_value`: 9 of 9).
- **Overall conclusion (sealed rule, the "P2 fails somewhere" branch):** on sq_far,
  irregular and collinear the cheapest structure on the tested site sets is not a hub, and
  the per-level rule applies there.

Scored by the script as run by the session that wrote the registration and the instrument;
no independent grader has checked it.

## What the cheaper structure is

Read from the supports in the results file. At each of the 7 levels the source sends the
two symbols on two separate unit-capacity paths. Each path serves one consumer on the way,
the two paths meet at a relay that then holds both symbols, and that relay sends the two
remaining reads.

- sq_far, h = 0.25 and 0.125: source to (-0.5,-0.5) carrying a and to (0.5,-0.5) carrying b
  (these two consumers read them and forward them); both to (0,0); from (0,0), a+b to
  (0.5,0.5) and a+2b to (-0.5,0.5). Cost 2 sqrt(2.5) + 4 sqrt(0.5) = 5.9907048. At
  h = 0.1875 the point (0,0) is not a site and the meeting point is (0,0.0625), which is
  why that level is 0.0055 higher: the levels are not nested and the value is not monotone
  in h.
- irregular: b goes straight to the consumer at (1,0); a goes to a relay at
  (0.40705,-0.145621) (a hub point of one of the six schemes, present as a site), which
  serves (0,0); both meet at a lattice point ((0.75,0.25) or (0.875,0.125)), which serves
  the other two consumers.
- collinear: the source sends a and a+2b to two relays near y = -0.5; they serve the outer
  consumers (0,0) and (3,0) and both feed a third relay, which sends b and a+b to the inner
  consumers.

## What this does and does not show

- **Hub structure.** On three of the four placements a hub that receives both symbols is
  not the cheapest structure on the tested site sets. The registered prediction that it
  would be is refuted there.
- **Cut conditions.** At all nine levels a scalar code attains the all-cuts program
  value, so on these site sets the four-read demand does not separate the classical coded
  cost from the all-cuts program. This is the same conclusion the registration attached to
  "P2 holds everywhere", reached through a structure that is not a hub.
- **Cross-ratio.** No effect was seen: GF(5) was `found` wherever GF(3) was. This is weak
  evidence. In every returned support the two reads that are not carried directly from the
  source are produced at a relay that holds both symbols, and such a relay can emit any
  direction over either field. So these supports could not have shown a cross-ratio
  obstruction, and the GF(5) arm's power to detect one remains argued, not demonstrated (as
  the registration's Limits say).
- **Distance to the hyperplane-cut bound.** The cost on the site sets is above the
  hyperplane-cut bound at every level: by 0.4458, 0.4514, 0.4458 (sq_far), 0.0462 (sq_in),
  0.4945, 0.4973 (irregular), 0.9976, 0.9852 (collinear). These are smaller than the
  differences in the sealed table (0.686, 0.046, 0.649, 1.015), which assumed the hub.
- **Limits, unchanged from the registration.** Floating-point LP; a square lattice in
  fixed boxes, so a cheaper structure off the lattice or outside the box is missed (the
  sq_far level at h = 0.1875 shows the lattice mattering); one optimal support per level;
  scalar codes only. A result on finite site sets proves nothing about unrestricted relay
  placement, and nothing here bears on fixed networks.
- No claim is entered in `claims/LEDGER.md`.

## Cost of the run

Level times sum to 29,463 seconds (8.2 hours) on one process; the last level (227 sites,
51,076 arcs) took 17,576 seconds, about 60 percent of the total, and returned the same
value and support as the 69-site level.

## Correction, 2026-12-21: the GF(5) arm had no power at all

The "Cross-ratio" item above says these supports could not have shown a cross-ratio
obstruction and that the GF(5) arm's power "remains argued, not demonstrated". That
understates it. For this demand a scalar code depends only on which edge directions are
equal and which equal a read, so a code over GF(3) is a code over GF(5) on any network,
and no scalar code can fail because of the cross-ratio. The GF(5) arm could not have
returned `none` where GF(3) returned `found`, on any support. The sentence in the sealed
registration that says it could is wrong; an amendment is appended there. No SO-E2
verdict, value or score changes. The argument and its check are in
`prereg/GO-P-2026-095-so-e3-fixed-networks.md` and `experiments/SO-E3-fixed-networks-NOTES.md`.
