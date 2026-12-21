# GO-P-2026-094: SO-E2, four one-dimensional reads of a two-dimensional source over GF(3)

Track: spectral-observation (research program version 0.1, 19 December 2026; note
`paper/spectral-observation/milestone-1-note.tex`; predecessor GO-P-2026-093, SO-E1).
In the research program document (not in this repository) this is experiment E1, the
"optimum oracle": a cut program for the lower bound and an enumerated linear code class
for the upper bound. It is applied here to the demand the note names as the next
candidate for a separation.

```yaml
id: GO-P-2026-094
status: SEALED 2026-12-20
date: 2026-12-20
retrospective: false      # no governed instance has been solved; what was run before
                          # sealing is listed under "Run before sealing"
instance:
  representation: finite sets of candidate sites in the plane, every ordered pair a directed edge
  consumer: exact linear reads a, b, a+b, a+2b of a pair (a, b) over GF(3), and the same four read vectors over GF(5) as a second arm; cost = sum of edge length times capacity, in source symbols times distance
  q_family: [sq_far, sq_in, irregular, collinear]
probe_output:
  invariant: (1) optimal value of the all-cuts linear program on each site set; (2) whether a scalar linear code over GF(3), and over GF(5), exists on the optimal support the solver returns
  nuisance: site-set resolution h; which optimal solution the LP solver returns
  predicted_failure_class: other(the LP value is below the best hub scheme; or the returned support has non-integer capacities or a cycle, or admits no scalar code)
prediction:
  arm_ordering: P2 (primary) LP value = best hub scheme value at every level; P1 (secondary, about the returned support only) a scalar code is found over GF(3) and over GF(5) at every level
  effect_floor: P1 exact (found / not found); P2 equality within 1e-6 absolute
design:
  n: 4 instances, 9 levels in all (sq_far 3; sq_in, irregular, collinear 2 each)
  clusters: instance
  stopping: fixed-n
  bits_matched_via: not applicable
controls: [hyperplane-cut bound by quadrature, hub schemes by direct minimization, code-search controls on ten toy networks, regression against SO-E1]
software: Python 3.12.3, NumPy 2.2.6, SciPy 1.17.1 (HiGHS), on the host used for SO-E1; the script writes its versions and both instrument hashes into the results file
instruments_sha256:
  experiments/spectral_observation/so_e2_four_reads.py: 8000482334d22bff722ae8d56f8c5f5fcd44eeb84dae05d6ad9ce503e95d954b
  experiments/spectral_observation/so_e1_lp.py: fa0eb06060996e2521ad9584287b55e7821f98ba5121dfe4412fd4049f45a471
amendments: []
hash: sha256:02b6fc4d70d6c3a3f2d92e157e23d9c316faf3aa907977ac96ef0c94cf766ece
```

## Why this demand, and what the search can and cannot see

The note's Proposition on the XOR triad (a proof sketch with one fresh-context machine
review and no human review) says the cut conditions are sufficient there because three
pairwise complementary subspaces are equivalent under a change of basis. Four are not:
they carry an invariant, which for one-dimensional reads is the cross-ratio.

Over GF(3) the projective line has exactly four points and its projective group acts on
them as the full symmetric group, so the cross-ratio of four distinct points is constant.
A scalar GF(3) code that gives the four consumers four distinct directions serves the
demand after a change of basis at the source. **The scalar GF(3) search therefore cannot
detect a cross-ratio obstruction.** It asks only whether the returned support admits four
distinct directions. Over GF(3) the obstruction can appear only in block codes of length
two or more, which are not searched.

The GF(5) arm is added for that reason. The cut program does not depend on the field, so
the same support is searched over GF(5) with the same read vectors (1,0), (0,1), (1,1),
(1,2). There the projective line has six points and these four have a fixed cross-ratio,
so a scalar code can fail to exist because of it.

What the experiment mainly decides is prior to all this: whether, with relays placed
freely, the cheapest structure is a hub that receives both symbols. A hub can send any
four directions, over either field, and then the cut conditions are tight for the plain
reason that the geometry allows a hub.

## What is computed

Fixed coordinates. Consumers are listed in the order of the reads a, b, a+b, a+2b.

| Instance | Source | Consumers | Lattice box | Levels h | Sites |
|---|---|---|---|---|---|
| sq_far | (0, -2) | (-0.5,-0.5), (0.5,-0.5), (0.5,0.5), (-0.5,0.5) | [-0.75,0.75] x [-1.25,0.75] | 0.25, 0.1875, 0.125 | 69, 109, 227 |
| sq_in | (0, -0.25) | the same square | [-0.75,0.75] x [-0.75,0.75] | 0.25, 0.1875 | 49, 86 |
| irregular | (0.6, -1.5) | (0,0), (1,0), (0.3,0.9), (1.4,0.7) | [-0.25,1.75] x [-1,1.25] | 0.25, 0.1875 | 97, 152 |
| collinear | (1.5, -2) | (0,0), (1,0), (2,0), (3,0) | [-0.25,3.25] x [-1.25,0.5] | 0.25, 0.1875 | 126, 200 |

The site set is the source, the consumers, the hub points of the six hub schemes below,
and the lattice points at multiples of h from the lower-left corner of the box that lie
in the box. Every ordered pair of sites is an arc, except arcs into the source. The eight
levels with h above 0.15 run first, in the order of the table; sq_far at h = 0.125 runs
last.

**Step 1, the cut program.** Minimize the sum of length times capacity subject to: each
single consumer has max-flow at least 1 from the source, and each of the six pairs, taken
as one sink, has max-flow at least 2. These conditions are necessary for any code over
either field (a single read has one symbol of information and any two reads determine the
source), so the value is a lower bound on the coded cost on that site set. Larger subsets
add nothing: their requirement is also 2 and max-flow to a set is monotone in the set.

**Step 2, the code search.** Arcs of the returned support with capacity below 1e-5 are
dropped as solver noise. If any other capacity is further than 1e-5 from a positive
integer the status is `fractional`; if the support has a directed cycle, `cyclic`.
Otherwise each unit of capacity becomes one edge carrying one symbol, a linear functional
of (a, b) up to a nonzero scalar, in the span of the functionals entering its tail (the
source may send any). The search runs over all such assignments in topological order,
with failures memoized, and stops at the first assignment in which every consumer's read
lies in the span of what enters it (`found`); if there is none, `none`; if it exceeds
20,000,000 visits, `capped`. A code that is found is re-verified by simulating it with
explicit local coefficients on all messages.

**Reference values (computed before sealing; geometry only).** A hub scheme sends two
symbols to a point P and one symbol from P to each consumer it serves; a consumer may
instead be served directly from the source. The six schemes are: one hub for all four;
one consumer direct and a hub for the other three (four choices); all four direct. Each
is a scalar code over GF(3) and over GF(5), and each is feasible for the cut program
because its hub point is a site. The cut bound is the note's projected hyperplane-cut
bound with rank min(k, 2) for k consumers on the far side.

| Instance | Best hub scheme | Which | Hyperplane-cut bound | Difference |
|---|---|---|---|---|
| sq_far | 6.2309256 | one hub for four | 5.5448621 | 0.6860635 |
| sq_in | 2.9208096 | all direct (the hub minimizer is the source itself) | 2.8746184 | 0.0461912 |
| irregular | 5.9653418 | one hub for four | 5.3165036 | 0.6488382 |
| collinear | 7.5760695 | one hub for four | 6.5615528 | 1.0145167 |

## Predictions and decision rules

The script scores every rule below per level and prints a summary; nothing is read off by
eye.

- **P2 (primary: hub structure).** At each of the nine levels the program value equals
  the best hub scheme value, as recomputed by the script, within 1e-6. (The recomputed
  values must agree with the table within 1e-6, or the run is void.)
  - Lower by more than 1e-6 at any level: P2 fails. The lower value is reported as the
    program value. It is a lower bound on the coded cost; it is an upper bound only at a
    level where a code is also found.
  - Higher by more than 1e-6: an instrument fault; the level is void.
  - My confidence that P2 holds at all nine levels is about 0.65. Schemes built from two
    trees, one per source symbol, are outside the hub family and may be cheaper.
- **P1 (secondary: a code on the returned support).** At each of the nine levels the
  search returns `found` over GF(3) and over GF(5). P1 fails for a field if any level
  returns `none`, `fractional`, `cyclic` or `capped` for that field. P1 is a statement
  about the one optimal support the solver returns, on the registered software versions,
  and it is not independent of P2: if the solver returns the hub support, P1 holds
  trivially. Given P2, my confidence in P1 is about 0.9; overall about 0.8.
- **What is concluded at a level.**
  - The coded cost on that site set equals the program value, to the solver's tolerance,
    if P2 holds at that level or a code is found over the field in question. The script
    also reports the cost of the integer-capacity support computed from the site
    coordinates and its difference from the program value.
  - Otherwise the cost at that level is open, and the support is reported. A `none`
    over GF(3) says only that this support does not admit four distinct directions. A
    `none` over GF(5) with `found` over GF(3) would be a candidate cross-ratio effect on
    that support; it does not show a gap, because the optimum may not be unique and
    block codes are not searched.
- **What is concluded overall.**
  - If P2 holds everywhere: on the site sets tested the cheapest structure is a hub, the
    cut conditions are tight, the classical cost exceeds the hyperplane-cut bound by the
    differences in the table, and the four-read demand does not separate the classical
    cost from the cut program in the free-placement model on these placements. It would
    say nothing about fixed networks, where a hub may not be available.
  - If P2 fails somewhere: the structure there is not a hub and the per-level rule above
    applies.
- **Levels that do not complete.** A level that raises an error is reported as not run
  with the error, and the run continues. P1 and P2 are scored on completed levels and
  the outcome is marked incomplete.
- A result on finite site sets does not prove anything about unrestricted relay
  placement.

## Run before sealing (not governed)

`python so_e2_four_reads.py --smoke` on the SO-E1 host, 2026-12-20, with the instrument
whose hash is recorded above (it was rerun after the last change to the file). It solved
no instance of this registration. It printed the reference values and the site counts in
the tables above (geometry only), and:

- regression: the XOR triad at source distance 2, h = 0.25, re-solved through
  `so_e1_lp.run_xor`: 5.154700538379252, equal to SO-E1; the search (with p = 2) found a
  GF(2) code on its support;
- ten search controls on toy networks, all as expected: four direct edges, found; two
  consumers behind one shared unit edge, none; a relay receiving two independent symbols,
  found; a chain in which one consumer hears only another's symbol, none; a capacity of
  one half, fractional; a two-cycle, cyclic; a hub behind a capacity-2 trunk, found over
  both fields; a capacity-2 trunk with two consumers behind one unit edge, none over
  both fields; a noise arc of capacity 1e-6, dropped and found; twelve rank-2 relays in
  a row followed by a shared unit edge, none after 19,604 visits.

## Limits

Floating-point LP (HiGHS through SciPy). Square lattice, fixed boxes: a cheaper structure
off the lattice or outside the box is missed. The search covers scalar codes on the one
optimal support the solver returns; block codes are not searched. No control exercises a
`none` that is due to the cross-ratio over GF(5), so that arm's power to detect one is
argued, not demonstrated. The instrument has no governed mode that refuses to run
without a committed registration; it records its own hashes in the results file instead.
Scored by the script, as run by the session that wrote this entry.

## Cold reread (2026-12-20, before sealing)

A fresh-context reviewer (a separate agent session with no access to this session's
reasoning, read-only) reread the first draft and both instruments adversarially. It
reported 3 blockers, 8 should-fix items and 9 smaller ones, and this entry was rewritten.
What changed:

1. The first draft called a program value below the hub scheme "the new upper bound". It
   is a lower bound unless a code is found. Corrected.
2. A level where the hub value is attained but the search fails could be scored two
   ways. The hub scheme is itself a code, so the cost is settled there. A per-level rule
   was added, P2 was made primary, and the dependence of P1 on P2 is stated.
3. The first draft said a pass would show the cross-ratio does not obstruct this demand.
   Over GF(3) the cross-ratio of four distinct points is constant, so the scalar search
   cannot see it. The motivation was rewritten and the GF(5) arm was added.
4. Tolerances registered (1e-5 for noise arcs and integrality), with a control.
5. Rules added for levels that do not complete, for a value above the hub scheme, and
   for a search that does not finish; the search is now memoized and has a visit cap.
6. The script now computes the integer-capacity cost, scores P1 and P2 itself, records
   its versions and instrument hashes, and requires `--out`.
7. The re-verification now simulates the code with explicit local coefficients.
8. Two controls with capacity 2 were added; the site sets were built before sealing so
   that the six-decimal site check is known to pass; the expensive level runs last.
9. Wording: the status of the note's Proposition, the reference to the program
   document, the tie in sq_in, and the description of the lattice.

The reviewer found the LP encoding, the search logic, the node keys, the hub feasibility
and the table arithmetic correct. It did not check the cut-bound quadrature, the
irregular and collinear hub values, or run times. The changes to the script after the
review (items 4 to 8) were not themselves reread by a fresh session; they are covered
only by the smoke run above.

## Amendment 2026-12-21: the GF(5) arm could not detect a cross-ratio effect

Appended after the governed run was finished, scored and reported
(`experiments/SO-E2-four-reads-NOTES.md`). The sealed text above is not edited.

The section "Why this demand, and what the search can and cannot see" says of the GF(5)
arm: "There the projective line has six points and these four have a fixed cross-ratio,
so a scalar code can fail to exist because of it." **That sentence is wrong.** For this
demand a scalar code puts a direction on each edge. A node that holds two different
directions may send any direction, a node that holds one may only forward it, and a
consumer needs two different directions or its own read. Whether an assignment is a code
therefore depends only on which directions are equal to each other and which equal a
read. It follows that a code over GF(3) is, with the same labels, a code over GF(5), and
that no scalar code can fail because of the cross-ratio of the four reads, over any field
and on any support. A `none` over GF(5) with `found` over GF(3), which the decision rules
call "a candidate cross-ratio effect", could not have occurred.

Consequences. The GF(5) arm had no power; its nine `found` verdicts carry no information
beyond the GF(3) ones. The "Limits" section's "that arm's power to detect one is argued,
not demonstrated" should read: it has none. No prediction, bar, verdict, value or score
of this registration changes: P2 failed and P1 passed as reported. The motivation for the
experiment in the note (four subspaces carry a cross-ratio) is a statement about block
codes at most; no scalar search can test it for this demand.

How it was found and checked: while designing GO-P-2026-095 (SO-E3) on 2026-12-21. The
argument is in that registration; its cold reread by a fresh-context machine reviewer
agreed with it, and no human has reviewed it. For 272 random small networks with a GF(3)
code, the same labels were checked by direct arithmetic to be a code over GF(5) and
GF(7). Found on the same occasion: `find_code` can exhaust its visit cap on a five-node
network that has a code. No level of this registration was `capped`, and every `found`
here was re-verified by simulation, so no result is affected.
