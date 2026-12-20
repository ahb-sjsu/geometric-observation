# GO-P-2026-092: SO-E1, classical coded cost of two placed demands by linear programming

Track: spectral-observation (research program version 0.1, 19 December 2026; note
`paper/spectral-observation/milestone-1-note.tex`, commit d52a637).

```yaml
id: GO-P-2026-092
date: 2026-12-19
retrospective: partial    # the coarsest level (h = 0.25) of all three instances was run
                          # as a code check before sealing; its values are listed below.
                          # Finer levels have not been run.
instance:
  representation: finite sets of candidate sites in the plane, every ordered pair a directed edge
  consumer: exact linear reads over GF(2); cost = sum of edge length times capacity
  q_family: [mc3, xor_D2, xor_D4]
probe_output:
  invariant: optimal value of the all-cuts linear program on each site set
  nuisance: site-set resolution h
  predicted_failure_class: other(the LP value drops below the best scalar scheme at a finer level)
prediction:
  arm_ordering: LP value = best scalar scheme value at every level, for all three instances
  effect_floor: equality within 1e-6 absolute
design:
  n: 3 instances x 3 levels
  clusters: instance
  stopping: fixed-n
  bits_matched_via: not applicable
controls: [hyperplane-cut bound by quadrature, best scalar scheme by direct minimization]
instruments_sha256:
  experiments/spectral_observation/so_e1_lp.py: fa0eb06060996e2521ad9584287b55e7821f98ba5121dfe4412fd4049f45a471
amendments: []
hash: sha256:602efc3f8692f1082eb88ff245933416329d0cca47362decb664a3d50e7b04a6
```

## What is computed

For a site set V containing the source s and the receivers, with every ordered pair a
directed edge of Euclidean length, the program is: minimize the sum of length times
capacity z_e subject to, for each demand set R with rank r, a flow of value r from s
absorbed in R under capacities z.

- **mc3**: s = (0,0), A = (1,0), B = (0,1); one bit wanted at A and at B. Demands: {A}: 1, {B}: 1.
- **xor_D2, xor_D4**: receivers at the unit equilateral triangle of the note, source at
  (0,-D), D = 2 and 4; reads a, b, a+b. Demands: each single receiver 1, each pair 2.

Site sets: the terminals, the Steiner points of the scalar schemes, and a square
lattice of spacing h over a fixed box (mc3: [-0.25,1.25]^2, h = 0.25, 0.125, 1/12;
xor: [-0.75,0.75] x [-1.25,0.75], h = 0.25, 0.1875, 0.125).

## Why the program value matters (claims to be proved in the note, not tested here)

On a fixed network the cut conditions are necessary for any zero-error code. For mc3
they are sufficient by the multicast theorem. For the XOR triad the argument is: a
generic linear code of rate 2 gives each receiver a nonzero combination and each pair
of receivers two independent combinations; three pairwise independent directions in a
plane can be moved to (1,0), (0,1), (1,1) by a change of basis at the source. So the
program value is the exact coded cost on that site set, provided the optimal support
is acyclic (reported per level). Each value is an upper bound on the cost in the plane.

## Predictions and decision rules

- **P1 (mc3).** The program value equals the Steiner length (sqrt6 + sqrt2)/2 = 1.9318517
  at every level, within 1e-6. Fails if any level is lower by more than 1e-6.
- **P2 (xor).** The program value equals 2D + 2 sqrt3 / 3 (5.1547005 and 9.1547005) at
  every level, within 1e-6. Fails if any level is lower by more than 1e-6; the lower
  value is then reported as an improved upper bound and the gap to the cut bound restated.
- A pass on finite site sets does not prove optimality in the plane. It supports, and
  does not establish, that the classical cost is strictly above the hyperplane-cut bound
  (1.7071068 for mc3; 4.8602223 and 8.8222044 for xor by quadrature).

## Seen before sealing (code check, h = 0.25 only)

mc3: 1.9318516526 (50 sites). xor_D2: 5.1547005384 (71 sites). xor_D4: 9.1547005384
(73 sites). All supports acyclic with integer capacities. The predictions above were
written after seeing these three values; before them my stated expectation for the XOR
triad was undecided (note, Section 6, question Q1).

## Limits

Floating-point LP (HiGHS through SciPy), not exact arithmetic. The lattice is square
and the boxes are fixed, so a cheaper structure outside the box or off the lattice
would be missed. Unrestricted relay placement is only approximated.

## Amendment 2026-12-20: identifier corrected to GO-P-2026-093

This registration took the identifier 092 without consulting
`claims/REGISTRY-ACCOUNTING.md`, where 092 had been reserved on 2026-11-20 for the T1
worked result and new registrations were directed to start at 093. Its identifier is
GO-P-2026-093. The file is renamed accordingly. The sealed text above is not edited, so
its title and `id:` line still read 092, and the instrument
`experiments/spectral_observation/so_e1_lp.py` still names 092 in its first line (its
hash is recorded above and the file is left unchanged). Two further steps of the
registration procedure were skipped before sealing: no registry row was added, and no
fresh-session reread of the draft was done. Found on 2026-12-20, after the governed run
had finished and been scored; no prediction, bar or result is affected by the change of
number. The outcome is in `experiments/SO-E1-coded-cost-lp-NOTES.md`.
