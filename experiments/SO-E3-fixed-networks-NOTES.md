# SO-E3: four one-dimensional reads on small fixed networks — outcome

Registration: GO-P-2026-095, `prereg/GO-P-2026-095-so-e3-fixed-networks.md` (sealed
2026-12-21, commit `26778c1`, before any governed instance was run). The sealed file is
not edited; the outcome is recorded here.

**Result in one line: both predictions are CONFIRMED. Every one of the 2,662,252 governed
instances, each a fixed network that satisfies the single and pair cut conditions, has a
scalar code over GF(3), over GF(5) and over GF(7). No field-size effect was found. The
registration says in advance that this may be a known theorem, in which case the run
checked a fact on small cases and tested the instrument.**

Run: 2026-12-21 21:18:28 to 21:29:09 UTC, `python so_e3_fixed_networks.py --out
so_e3_results.json --workers 16` on the SO-E1 and SO-E2 host (Python 3.12.3, NumPy 2.2.6,
SciPy 1.17.1). All five levels completed; none raised an error. The three instrument
hashes written into the results file equal the sealed ones (`so_e3_fixed_networks.py`
`3f09910b…a850f`, `so_e2_four_reads.py` `80004823…d954b`, `so_e1_lp.py` `fa0eb060…5a471`),
checked on the run host before the run. Results
`experiments/spectral_observation/so_e3_results.json`, sha256 `39051a4f…ac521`.

## Results

A subset pair is a network with a set of four consumers in which every other node has an
outgoing edge; an instance is a subset pair with an order of the consumers.

| Level | Subset pairs | Cut-satisfying | Instances searched | found / found / found | Other |
|---|---|---|---|---|---|
| exhaustive, 5 internal nodes, all 24 orders | 63,000 | 39,480 | 947,520 | 947,520 | 0 |
| random, 8 nodes | (sampled) | 4,000 | 4,000 | 4,000 | 0 |
| random, 10 nodes | (sampled) | 4,000 | 4,000 | 4,000 | 0 |
| random, 12 nodes | (sampled) | 4,000 | 4,000 | 4,000 | 0 |
| exhaustive, 6 internal nodes, one order | 2,523,780 | 1,702,732 | 1,702,732 | 1,702,732 | 0 |
| **all governed** | | | **2,662,252** | **2,662,252** | **0** |

How the verdicts were reached, over the 7,986,756 (instance, field) verdicts: 5,324,504
by trying the code found over a smaller field, 2,657,341 by a randomized guess, 4,911 by
the exhaustive search `decide`. Every one is an explicit code that passed `check_code`.

## Scoring against the sealed rules (scored by the script; summary in the results file)

- **Void conditions: none triggered.** The six hand-built controls gave their expected
  results, including the network that needs a fifth direction (`none` over GF(3), `found`
  over GF(5) and GF(7)). The negative control, 2,000 instances that violate a pair
  condition, was `none` over all three fields in every case. No cross-check returned the
  opposite verdict, `decide` returned no invalid code, no instance was `found` over a
  smaller field and `none` over a larger one, and at 5 nodes no subset pair gave
  different verdicts under different orders.
- **P1 (primary: `found` over GF(5) and GF(7) for every governed instance): CONFIRMED.**
  No `none`, no `capped`. My registered confidence was about 0.9.
- **P2 (secondary: `found` over GF(3) for every governed instance): CONFIRMED.** No
  `none`, no `capped`. My registered confidence was about 0.8.
- **Levels:** 5 of 5 complete.

Scored by the script as run by the session that wrote the registration and the
instrument; no independent grader has checked the outcome. A fresh-context reviewer read
the first draft of the registration and the instrument before sealing (recorded in the
entry); the changes made after that review were not reread.

## Cross-checks, and what they do and do not cover

- 159,658 of the `found` verdicts (every 50th within a worker's chunk) were sent to the
  SO-E2 search `find_code` with a visit cap of 300,000. It agreed on 158,795 and was
  capped, so unconfirmed, on 863. It never returned `none`.
- In the negative control `decide` returned `none` 6,000 times; `find_code` agreed 5,992
  times and was capped 8 times.
- **`decide` never returned `none` on a governed instance,** so its `none` path was
  exercised only by the negative control and controls 3 and 5, as the registration said
  would happen if both predictions held. The confirmed verdicts do not depend on it:
  each is a code checked by arithmetic.

## What this does and does not show

- On every network with 5 or 6 internal nodes and in-degree at most 2, and on 12,000
  sampled networks with 8, 10 and 12 nodes, the single and pair cut conditions are
  sufficient for a scalar code for the four reads a, b, a+b, a+2b, over each of the three
  fields. Four directions were always enough.
- The question SO-E2 left open (note, question Q4, "for fixed networks") is answered yes
  on these classes and is not answered beyond them.
- It may be a theorem. The registration records my and the reviewer's suspicion that a
  cut-satisfying network with four consumers cannot need a fifth direction, and the
  reviewer's recollection of an alphabet bound in the literature (cited from memory, not
  looked up). If so, this run adds no new fact, only an instrument that agrees with it.
- **Power.** The hand-built control shows the instrument can report "no code over GF(3),
  a code over GF(5)" when it is true. Whether the classes tested could contain such a
  network at all is not known.
- **Limits, unchanged from the registration.** Scalar codes only; small networks;
  in-degree at most 2; labelled counting; the random levels sample one distribution;
  nothing here concerns cost in the plane.
- No claim is entered in `claims/LEDGER.md`.

## Found on the way: the SO-E2 search can give up on easy cases

While preparing this experiment the SO-E2 search `find_code` was seen to exhaust its
20,000,000-visit cap on a five-node network that has a code. It affects no SO-E2 result:
all 18 SO-E2 verdicts were `found`, each re-verified by simulation, and none was `capped`.
It is why this experiment uses its own search and keeps `find_code` only as a cross-check.
The same preparation showed that a sentence in the sealed SO-E2 registration about the
GF(5) arm is wrong; see the amendment appended to that registration.
