# GO-P-2026-095: SO-E3, four one-dimensional reads on small fixed networks: are the cut conditions sufficient for scalar codes?

Track: spectral-observation (note `paper/spectral-observation/milestone-1-note.tex`;
predecessors GO-P-2026-093, SO-E1, and GO-P-2026-094, SO-E2). SO-E2 placed the demand in
the plane with free relays and found a scalar code at the cut-program value on every site
set. This experiment takes away the freedom to place relays: the network is fixed.

```yaml
id: GO-P-2026-095
status: SEALED 2026-12-21
date: 2026-12-21
retrospective: false      # no governed result has been seen. The next smaller class was run
                          # in full, and some throwaway instances may belong to governed
                          # classes: see "Run before sealing"
instance:
  representation: fixed unit-capacity acyclic networks with a source, n other nodes, in-degree 1 or 2, four consumers
  consumer: exact linear reads a, b, a+b, a+2b of a pair (a, b), scalar linear codes over GF(3), GF(5), GF(7)
  q_family: [exhaustive n=5 all orders, exhaustive n=6 one order, random n=8, random n=10, random n=12]
probe_output:
  invariant: for every instance that satisfies the cut conditions, whether a scalar code exists over each field
  nuisance: labelling of nodes; order of the consumers; the random sample
  predicted_failure_class: other(a cut-satisfying instance with no scalar code over some field)
prediction:
  arm_ordering: P1 (primary) every cut-satisfying instance has a scalar code over GF(5) and over GF(7); P2 (secondary) every one has a scalar code over GF(3)
  effect_floor: exact (one instance with verdict none refutes)
design:
  n: 5 levels; exhaustive levels have no sampling; random levels 4000 cut-satisfying instances each
  clusters: instance
  stopping: fixed-n
  bits_matched_via: not applicable
controls: [six hand-built controls, 2000 cut-violating instances that must have no code, cross-check of both verdicts against the SO-E2 search, monotonicity in the field, agreement between consumer orders]
software: Python 3.12.3, NumPy 2.2.6, SciPy 1.17.1, on the host used for SO-E1 and SO-E2; exactly 16 worker processes (the script refuses any other number in a governed run, because the random samples depend on it); the script writes its versions, the worker count and the three instrument hashes into the results file
instruments_sha256:
  experiments/spectral_observation/so_e3_fixed_networks.py: 3f09910b478433d908e951815b36c293cec29c5481c323eaf46b28cb85ca850f
  experiments/spectral_observation/so_e2_four_reads.py: 8000482334d22bff722ae8d56f8c5f5fcd44eeb84dae05d6ad9ce503e95d954b
  experiments/spectral_observation/so_e1_lp.py: fa0eb06060996e2521ad9584287b55e7821f98ba5121dfe4412fd4049f45a471
amendments: []
hash: sha256:edc33f934e54875c0219d6cf8805a9f97cab2e3ebc5df3a31bf83c90b7480697
```

## Why this experiment, and a correction it rests on

For this demand a scalar code puts on every edge a direction: a nonzero vector of
GF(p)^2 up to scale, one of the p + 1 points of the projective line. A node that holds two
different directions can send any direction. A node that holds one can only forward it. A
consumer is served if it holds two different directions or its own read. So whether an
assignment is a code depends only on which edge directions are equal to each other and
which are equal to which read. It is a colouring condition with p + 1 colours, four of
them named.

Two consequences. The argument is mine; the cold reread below checked it and agreed. It
is probably the known reduction of two-symbol multicast to colouring (I believe Fragouli
and Soljanin, "Information flow decomposition for network coding", IEEE Trans. Inf.
Theory, 2006; cited from memory and not looked up, as is the reviewer's recollection
that it bounds the alphabet needed by about the square root of twice the number of
receivers).

1. **Monotonicity.** A code over GF(3) uses only the four named directions, and the same
   assignment is a code over any field in which the four reads are distinct. So `found`
   over GF(3) implies `found` over GF(5) and GF(7); likewise GF(5) implies GF(7).
2. **No cross-ratio effect for scalar codes.** The sealed SO-E2 registration says a scalar
   code over GF(5) "can fail to exist because of" the cross-ratio of the four reads. By
   the argument above it cannot. What can differ between fields is only the number of
   directions that are not reads: none over GF(3), two over GF(5), four over GF(7).

So the question with content is about field size: **is there a fixed network on which the
cut conditions hold and a scalar code needs a direction that is not one of the four
reads, or does not exist at all?** Control 3 below shows such a need can arise when extra
sinks are added; whether it can arise with only the four consumers is what is tested.

**A counterexample may not exist.** With four consumers there are at most four pinned
edges (a consumer behind a single edge pins it to its read) and few nodes that are
forced to hold two directions. Neither I nor the reviewer could build a cut-satisfying
network with four consumers that needs a fifth direction, and if the alphabet bound
recalled above applies, four directions always suffice and P2 is a theorem. The
experiment then checks a known fact on small cases and its value is as a test of the
instrument. I do not know which is the case.

## What is computed

**Networks.** Class C(n): nodes 0..n, node 0 the source. Each node v >= 1 has one or two
incoming unit edges, each from a node u < v; two edges from the same tail are allowed.
Four distinct nodes among 1..n are the consumers, and every other node among 1..n has at
least one outgoing edge. A subset pair is a network with a set of four consumers that
passes this rule. An instance is a subset pair with an order of its consumers, which take
the reads (1,0), (0,1), (1,1), (1,2) in that order. Networks are counted as labelled:
isomorphic networks with different node numbers are separate. C(5) has 25,200 networks
before the outgoing-edge rule and C(6) has 680,400. In the results file `subset_pairs`
counts subset pairs, `cut_satisfying` those that satisfy the cut conditions, and
`searched` instances.

**Cut conditions.** Every consumer is reachable from the source (always true in C(n)),
and for every pair of consumers no single edge separates the source from both. These are
the single (rate 1) and pair (rate 2) conditions of SO-E2 on a unit-capacity network; they
are necessary for any code. An instance that satisfies them is called cut-satisfying.

**Levels**, run in this order after the controls:

| Level | Instances |
|---|---|
| exhaustive n = 5 | every network of C(5), every 4-subset of consumers, all 24 orders |
| random n = 8, 10, 12 | 4,000 cut-satisfying instances each: every node takes one in-edge with probability 1/3 and two with probability 2/3, tails uniform among earlier nodes, four consumers uniform in a uniform order; instances that break the outgoing-edge rule or a cut condition are redrawn (a worker that needs more than 5,000,000 draws raises an error); fixed seed 20261221, 250 instances per worker, drawn by a generator that is used for nothing else. Every sampled instance and its verdicts are written to the results file with a sha256 of the list |
| exhaustive n = 6 | every network of C(6), every 4-subset, consumers in increasing node order only |

At n = 6 one order is used because a permutation of the four reads is a change of basis
at the source over GF(3) (the projective group of the line over GF(3) is the full
symmetric group on its four points) and, by the colouring argument, a relabelling of
colours over any field. The n = 5 level tests this: the script counts cut-satisfying
subset pairs whose 24 orders do not all give the same three verdicts, once per pair.

**Verdict for one instance and one field.** The fields are taken in the order GF(3),
GF(5), GF(7).

1. If a code was found over a smaller field, the same labels are tried over this field.
2. Otherwise up to 60 randomized guesses of a code.
3. Otherwise `decide`, an exhaustive search over direction patterns that uses the
   directions outside the reads only in order of first use (they are interchangeable by
   the colouring argument), with failed states memoized on the frontier. It returns
   `found` with a code; or `none`; or `capped` after 5,000,000 visits.

In all three cases `found` is given only if the labels pass `check_code` (explicit
arithmetic: every label nonzero and in the span of the labels entering its tail, every
read in the span of the labels entering its consumer). If `decide` returns a code that
`check_code` rejects, the verdict is `invalid` and the run is void.

Cross-checks against `find_code`, the search of SO-E2, unchanged, with its visit cap set
to 300,000: every 50th `found` (counted within a worker's chunk, across the three
fields) and every `none`. An opposite verdict voids the run. A cross-check that is capped
is counted as unconfirmed and reported.

So every `found` is backed by an explicit code checked by arithmetic that does not use
the colouring argument. A `none` rests on `decide`, hence on the colouring argument's
symmetry, and is independent of it only where `find_code` confirms it.

## Predictions and decision rules

The script scores every rule and prints a summary; nothing is read off by eye. The
governed instances are the cut-satisfying instances of the five levels.

- **P1 (primary).** Every governed instance has verdict `found` over GF(5) and over GF(7).
  - `refuted` if any governed instance has `none` over GF(5) or GF(7).
  - `undecided` if there is no such `none` but some verdict over GF(5) or GF(7) is
    `capped`.
  - `confirmed` otherwise.
  - My confidence that P1 is confirmed: about 0.9.
- **P2 (secondary).** Every governed instance has verdict `found` over GF(3). Scored the
  same way on the GF(3) verdicts. My confidence: about 0.8 (see "A counterexample may not
  exist" above; before the cold reread I had written 0.6).
- **The run is void** (both predictions scored `void`) if any of these happens:
  - a hand-built control fails, or the controls or the negative control raise an error
    (the governed levels are then not run);
  - any of the 2,000 cut-violating instances has a verdict other than `none` over all
    three fields;
  - any cross-check, in a governed level, the negative control or control 3, returns the
    opposite verdict;
  - `decide` returns a code that `check_code` rejects;
  - any governed instance is `found` over a smaller field and `none` over a larger one
    (the monotonicity argument would be false, or the instrument wrong). A `capped` over
    the larger field is not void; it makes P1 undecided;
  - at n = 5 the orders of one subset pair give different verdicts that are all `found`
    or `none` (order invariance is exact, so this is an instrument fault). If the
    difference involves a `capped`, it is counted separately and is not void.
- **Levels that do not complete.** A level that raises an error is reported as not run
  with the error, and the run continues. Predictions are scored on the completed levels
  and the verdict string says so, for example `confirmed (incomplete: 4 of 5 levels)`.
  If no governed instance was searched the verdict is `not run`.
- **What is concluded.**
  - P1 and P2 confirmed: on every instance tested (all of the two exhaustive classes,
    and 12,000 sampled instances of the larger ones), the single and pair cut conditions
    are sufficient for a scalar code over each of the three fields, and no field-size
    effect is seen. This says nothing about larger networks, nodes with three or more
    incoming edges, capacities above 1 other than through parallel edges, or block codes.
    In this case every governed verdict is a certified `found` and `decide` never returns
    `none` on a governed instance: its `none` is exercised only by the negative control
    and controls 3 and 5, whose counts are in the summary.
  - An instance with `none` over GF(3) and `found` over GF(5): a field-size effect on a
    fixed network. The cut conditions hold and a scalar GF(3) code does not exist there.
    The instance is written to the results file. It is not a cross-ratio effect, and it
    does not show that GF(3) coding fails, because block codes are not searched.
  - An instance with `none` over all three fields: the single and pair cut conditions are
    not sufficient for scalar codes over these fields on that network. Reported in full.
- The first 200 instances of each level (in a fixed order that does not depend on which
  worker finishes first) whose verdicts are not `found` over all three fields are written
  out in full; counts of every verdict pattern are complete.
- The run is started in any directory; the script hashes the three instrument files in
  its own folder.

## Controls (in the script; all must pass)

1. Four direct edges: `found` over the three fields (through `find_code`).
2. Two consumers behind one unit edge: `none` over the three fields (through `find_code`).
3. A fifth direction is needed: four relays each feed one consumer alone, so their source
   edges must carry the four reads; a fifth relay's edge is heard, together with relay
   j's, by an extra sink that wants a read other than read j, for j = 1..4. Expected
   `none` over GF(3), `found` over GF(5) and GF(7), with no opposite cross-check and no
   invalid code. Run through the governed path.
4. `check_code` accepts a correct code on the star and rejects a wrong one.
5. `decide` against a brute force with no symmetry breaking, on every network of C(4)
   with all four nodes consumers, over GF(3) and GF(5): 2,520 comparisons, all equal.
6. The cut test on two five-node networks: two consumers behind one edge fails; the same
   with the trunk doubled passes. (The script prints these as two rows.)

And one sampled control:

7. Negative control: 2,000 instances of C(5) drawn like the random levels, kept only if
   they violate a pair condition (seed distinct from every governed level). All must be
   `none` over the three fields.

## Run before sealing (not governed)

On the host named above, 2026-12-21, with the instrument whose hash is recorded above
(`--smoke --workers 8`, rerun after the last change to the file):

- controls 1 to 6: all as expected;
- **n = 4, exhaustive, all orders (not a governed level):** 1,260 subset pairs, 728
  cut-satisfying, 17,472 instances searched, every one `found` over the three fields; no
  order differences; 1,032 cross-checks, 0 opposite, 0 capped. This is a result of the
  kind the governed levels produce, on the next smaller class, and I saw it before
  writing P1 and P2;
- a timing sample of 300 cut-violating instances of C(5) with a seed the governed run
  does not use: all `none` over the three fields, 900 cross-checks, 0 opposite, 4 capped;
- one hand-built instance of C(12) supplied by the cold reread (below), 20 repeats: all
  `found` over the three fields. `decide` alone on it: `found` over each field in under
  2 seconds.

The scoring function was run on thirteen made-up tallies (all found; a `none` over GF(3);
a `capped`; a monotonicity violation; an errored level; all levels errored; an invalid
code; an order fault; a failing negative control; an aborted control) and returned the
verdict the rules above give in each.

Also before sealing, with throwaway scripts that are not instruments of this entry:

- 400 random networks with 5 to 9 nodes and in-degree up to 3, with the same four reads at
  four random nodes, were searched with `find_code` over GF(3). 272 had a code. For all
  272 the GF(3) labels were checked by direct arithmetic to be a valid code over GF(5) and
  over GF(7). Some of these networks may be members of governed classes (those with
  in-degree at most 2). I did not record which of the 400 satisfy the cut conditions, so
  I have seen no governed verdict, but I cannot say that no governed instance was
  touched.
- The same script first reported some of them as not `found` over GF(5) and GF(7). Those
  were `capped`: `find_code` can exhaust its visit cap on a five-node network that has a
  code. That is why `decide` was written and why `find_code` is used here only as a
  cross-check with a small cap.
- Two earlier versions of this instrument (one that used `find_code` for every verdict,
  one before the changes listed under the cold reread) ran the same n = 4 level with the
  same result.

## Limits

Scalar codes only. Small networks; in-degree at most 2. Labelled counting, so the number
of instances overstates the number of distinct networks. The random levels sample one
distribution and cover a vanishing fraction of their classes. A `none` verdict depends on
the colouring argument except where the SO-E2 search confirms it. The result concerns
fixed networks and says nothing about cost in the plane. The instrument has no governed
mode that refuses to run without a committed registration; it records its own hashes in
the results file. Scored by the script, as run by the session that wrote this entry.

## Cold reread (2026-12-21, before sealing)

A fresh-context reviewer (a separate agent session with no access to this session's
reasoning, read-only, allowed only short local snippets) reread the first draft and the
instrument adversarially. Its verdict was "do not seal as is": 4 blockers, 9 should-fix
items and 8 smaller ones. The draft and the instrument were changed:

1. **Blocker: `decide` could hit its visit cap on an easy instance, and the draft's rule
   then voided the run.** Its memo was keyed on every earlier node. The reviewer built an
   instance of C(12) with an obvious code on which the guesses fail about half the time
   over GF(7) and `decide` was capped. Three changes: the memo is keyed on the frontier;
   a code found over a smaller field is tried first over a larger one; and the void rule
   now applies only to `none` over the larger field, with `capped` scored as undecided.
2. **Blocker: an incomplete or empty run was scored `confirmed`.** The verdict string now
   carries the number of completed levels, an empty run is `not run`, and an error in
   the controls or the negative control voids the run and is recorded.
3. **Blocker: three rules were scored differently by the text and the code** (`invalid`;
   the count of order disagreements; no consequence for an order disagreement). Text and
   code now agree: an invalid code voids, order differences are counted once per subset
   pair, and a difference between `found` and `none` voids.
4. **Blocker: no record of the reread.** This section.
5. The random samples depended on the worker count, which was not saved, and could not
   be regenerated because guesses and draws shared a generator. The count is fixed at 16
   and saved, the generators are separate, and every sampled instance is saved.
6. "retrospective: false" and "on the classes tested" were stronger than the facts. Both
   are reworded, and the throwaway run is described more fully.
7. The reviewer argued that a counterexample may not exist and that P2 may be a known
   theorem. The section "A counterexample may not exist" was added and my confidences
   were raised from 0.8 and 0.6 to 0.9 and 0.8.
8. The summary now carries the negative control's counts; control 3 now fails on an
   opposite cross-check; "instance" has one meaning; the limit on instances written out
   in full matches the code and no longer depends on worker timing; rejection sampling
   has a draw limit; the script hashes its instruments by its own folder.

The reviewer found correct, by reading and by its own tests: the colouring argument and
both consequences; `decide` (against an independent search with no symmetry breaking on
22,385 random cases outside the governed seeds, no mismatch); `check_code`; the cut test
(43,740 node pairs against an independent remove-one-edge search, no mismatch, and its
equivalence to a max-flow of 2); the enumeration and the class sizes; the seeds; the
recorded hashes of the first draft. It did not rerun the smoke run, measure running time,
or check its own sufficiency sketch.

**Not reread:** the changes above were made after the review and were not seen by a fresh
session. In particular the frontier memo key in `decide` is covered only by controls 3
and 5, the hard instance above and the negative control; the reviewer's 22,385-case test
was of the earlier key.
