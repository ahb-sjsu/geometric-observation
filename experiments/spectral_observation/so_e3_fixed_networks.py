"""SO-E3 (GO-P-2026-095): four reads a, b, a+b, a+2b on small FIXED networks.

Question: on a fixed unit-capacity acyclic network that satisfies the cut conditions
(every consumer reachable, every pair of consumers not separated from the source by one
edge), does a scalar linear code exist over GF(3), GF(5), GF(7)?

Network class C(n).  Nodes 0..n, node 0 the source.  Node v >= 1 has one or two incoming
unit edges, each from a node u < v (two edges from the same tail are allowed).  Four
distinct nodes are the consumers.  Every node that is not a consumer has at least one
outgoing edge.  The instance is (network, ordered 4-tuple of consumers); the consumers
take the reads (1,0), (0,1), (1,1), (1,2) in the order of the tuple.

Arms:
  exhaustive n = 5: every network, every 4-subset, all 24 orders
  exhaustive n = 6: every network, every 4-subset, increasing order only
  random n = 8, 10, 12: seeded rejection sampling of cut-satisfying instances
  negative control: seeded sample of instances of C(5) that VIOLATE a pair condition
Verdicts.  `found` always comes with a certificate: an explicit assignment of a vector
of GF(p)^2 to every edge, checked by explicit arithmetic in `check_code`.  The
certificate is produced by a randomized guess or, failing that, by `decide`.  `none`
is returned only by `decide`, an exhaustive search over direction patterns (see its
docstring for the symmetry it uses); `capped` if it exceeds DECIDE_CAP visits.  Two
cross-checks against so_e2_four_reads.find_code, the search of SO-E2, unchanged and run
with a visit cap of FC_CAP: every AUDIT-th certified verdict (counted per worker chunk,
across the three fields), and every `none`.  If find_code returns the opposite verdict
the run is void; if it is capped the cross-check is counted as unconfirmed.  A code
found over a smaller field is first tried, unchanged, over each larger field.

Usage:
  python so_e3_fixed_networks.py --smoke                 (not governed: n = 4 and controls)
  python so_e3_fixed_networks.py --out so_e3_results.json --workers 16
"""
import argparse
import hashlib
import os
import itertools
import json
import multiprocessing as mp
import random
import sys
import time

import numpy as np
import scipy

from so_e2_four_reads import READS, find_code

FIELDS = [3, 5, 7]
SEED = 20261221
RANDOM_ARM = {8: 4000, 10: 4000, 12: 4000}   # cut-satisfying instances per n
NEG_CONTROL = 2000                           # cut-violating instances of C(5)
TRIES = 60                                   # randomized guesses before the exhaustive search
AUDIT = 50                                   # every AUDIT-th certified instance is re-searched
DECIDE_CAP = 5_000_000                       # visits of the exhaustive search per (instance, field)
FC_CAP = 300_000                             # visit cap of find_code when used as a cross-check
WORKERS = 16                                 # a governed run uses exactly this many
MAX_DRAWS = 5_000_000                        # rejection sampling gives up after this many draws per worker
KEEP = 200                                   # non-found instances written out in full per level
HERE = os.path.dirname(os.path.abspath(__file__))


def tails_choices(v):
    """All multisets of size 1 or 2 from 0..v-1, as tuples."""
    one = [(u,) for u in range(v)]
    two = [(u, w) for u in range(v) for w in range(u, v)]
    return one + two


def reach_without(n, ins, skip):
    """Bitmask of nodes reachable from 0 when edge index `skip` (v, slot) is removed."""
    mask = 1
    for v in range(1, n + 1):
        for slot, u in enumerate(ins[v]):
            if (v, slot) == skip:
                continue
            if mask >> u & 1:
                mask |= 1 << v
                break
    return mask


def pair_ok_table(n, ins):
    """ok[i][j] True iff no single edge separates the source from both i and j."""
    masks = [reach_without(n, ins, (v, slot)) for v in range(1, n + 1) for slot in range(len(ins[v]))]
    ok = [[True] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            good = all((m >> i & 1) or (m >> j & 1) for m in masks)
            ok[i][j] = ok[j][i] = good
    return ok


def cut_ok(ok, cons):
    return all(ok[i][j] for i, j in itertools.combinations(cons, 2))


def no_dead_node(n, ins, cons):
    has_out = [False] * (n + 1)
    for v in range(1, n + 1):
        for u in ins[v]:
            has_out[u] = True
    return all(has_out[v] or v in cons for v in range(1, n + 1))


def support_of(n, ins):
    return [((float(u), 0.0), (float(v), 0.0), 1.0) for v in range(1, n + 1) for u in ins[v]]


def check_code(n, ins, want, lab, p):
    """Explicit check of a proposed code.  lab[v][slot] is the vector on the slot-th
    edge into v.  True iff every label is nonzero and lies in the span of the labels
    entering its tail (any vector at the source), and every sink's read lies in the
    span of the labels entering it."""
    det = lambda x, y: (x[0] * y[1] - x[1] * y[0]) % p
    def in_span(x, vecs):
        if any(det(a, b) for a in vecs for b in vecs):
            return True
        return all(det(x, a) == 0 for a in vecs)
    for v in range(1, n + 1):
        for slot, u in enumerate(ins[v]):
            x = lab[v][slot]
            if x[0] % p == 0 and x[1] % p == 0:
                return False
            if u != 0 and not in_span(x, lab[u]):
                return False
    return all(in_span(r, lab[v]) for v, r in want.items())


def guess_code(n, ins, want, p, rng):
    """One randomized guess: a node that holds two independent labels (or the source)
    sends the read of the edge's head with probability 0.7 when the head is a sink, and
    otherwise a uniformly random direction; a node that holds one direction forwards it."""
    pts = [(1, t) for t in range(p)] + [(0, 1)]
    det = lambda x, y: (x[0] * y[1] - x[1] * y[0]) % p
    lab = [None] * (n + 1)
    for v in range(1, n + 1):
        row = []
        for u in ins[v]:
            if u == 0 or any(det(a, b) for a in lab[u] for b in lab[u]):
                if v in want and rng.random() < 0.7:
                    row.append(tuple(want[v]))
                else:
                    row.append(rng.choice(pts))
            else:
                row.append(lab[u][0])
        lab[v] = row
    return lab


def decide(n, ins, want, p):
    """Exhaustive search for a scalar code over GF(p).  Returns (status, labels).

    A label is a direction, a point of the projective line over GF(p), which has p + 1
    points.  Whether an assignment is a code depends only on (i) which labels are equal
    and (ii) which labels equal which sink's read: a node that holds two different
    directions may send any direction, a node that holds one may only forward it, and a
    sink needs two different directions or its own read.  So the directions that are not
    among the reads in `want` are interchangeable, and the search uses each of them only
    in order of first use.  Directions are coded as integers: 0..k-1 are the distinct
    reads, k.. are the others.  Nodes are processed in index order (a topological order).
    Failed states are memoized on the frontier: what is held (one direction, or TWO) by
    the earlier nodes that still have an edge into a node not yet processed, and how
    many of the other directions are in use.
    """
    reads = []
    for r in want.values():
        if tuple(r) not in reads:
            reads.append(tuple(r))
    k = len(reads)
    extra = p + 1 - k
    if extra < 0:
        return "none", None
    TWO = -1
    need = {v: reads.index(tuple(r)) for v, r in want.items()}
    last = [0] * (n + 1)             # last[u]: the largest head of an edge out of u
    for v in range(1, n + 1):
        for u in ins[v]:
            last[u] = max(last[u], v)
    live = [[u for u in range(1, v) if last[u] >= v] for v in range(n + 2)]
    hold = [None] * (n + 1)          # per node: a direction, or TWO
    lab = [None] * (n + 1)
    dead = set()
    visits = [0]

    class Cap(Exception):
        pass

    def rec(v, used):
        visits[0] += 1
        if visits[0] > DECIDE_CAP:
            raise Cap()
        if v > n:
            return True
        state = (v, used, tuple(hold[u] for u in live[v]))
        if state in dead:
            return False
        opts = []
        for u in ins[v]:
            if u == 0 or hold[u] == TWO:
                opts.append(None)
            else:
                opts.append(hold[u])

        def fill(slot, row, used_now):
            if slot == len(opts):
                h = TWO if len(set(row)) > 1 else row[0]
                if v in need and h != TWO and h != need[v]:
                    return False
                hold[v] = h
                lab[v] = list(row)
                if rec(v + 1, used_now):
                    return True
                hold[v] = None
                return False
            if opts[slot] is not None:
                return fill(slot + 1, row + [opts[slot]], used_now)
            cands = list(range(k)) + [k + i for i in range(min(used_now + 1, extra))]
            if v in need:
                cands.sort(key=lambda c: c != need[v])
            for c in cands:
                nu = used_now + 1 if c == k + used_now else used_now
                if fill(slot + 1, row + [c], nu):
                    return True
            return False

        if fill(0, [], used):
            return True
        dead.add(state)
        return False

    try:
        ok = rec(1, 0)
    except Cap:
        return "capped", None
    if not ok:
        return "none", None
    others = [q for q in [(1, t) for t in range(p)] + [(0, 1)] if q not in reads]
    vec = lambda c: reads[c] if c < k else others[c - k]
    return "found", [None] + [[vec(c) for c in lab[v]] for v in range(1, n + 1)]


def cross_check(n, ins, want, p):
    import so_e2_four_reads as e2
    sinks = [((float(c), 0.0), r) for c, r in want.items()]
    old = e2.VISIT_CAP
    e2.VISIT_CAP = FC_CAP
    try:
        return find_code(support_of(n, ins), (0.0, 0.0), sinks, p)["status"]
    finally:
        e2.VISIT_CAP = old


def one_status(n, ins, want, p, rng, stats, hint=None):
    """Returns (status, labels or None)."""
    status, lab = None, None
    if hint is not None and check_code(n, ins, want, hint, p):
        status, lab = "found", hint
        stats["lifted"] += 1
    if status is None:
        for _ in range(TRIES):
            g = guess_code(n, ins, want, p, rng)
            if check_code(n, ins, want, g, p):
                status, lab = "found", g
                break
    if status is None:
        stats["exhaustive"] += 1
        status, lab = decide(n, ins, want, p)
        if status == "found" and not check_code(n, ins, want, lab, p):
            stats["invalid_codes"] += 1
            status, lab = "invalid", None
    if status == "found":
        stats["certified"] += 1
        if stats["certified"] % AUDIT == 0:
            stats["audited"] += 1
            other = cross_check(n, ins, want, p)
            if other == "none":
                stats["audit_disagreements"] += 1
            elif other != "found":
                stats["audit_unconfirmed"] += 1
    elif status == "none":
        stats["none_checked"] += 1
        other = cross_check(n, ins, want, p)
        if other == "found":
            stats["audit_disagreements"] += 1
        elif other != "none":
            stats["audit_unconfirmed"] += 1
    return status, lab


def statuses(n, ins, cons, rng, stats, want=None):
    want = want or dict(zip(cons, READS))
    out, hint = [], None
    for p in FIELDS:
        st, lab = one_status(n, ins, want, p, rng, stats, hint)
        out.append(st)
        if lab is not None:
            hint = lab
    return out


def new_tally():
    return {"subset_pairs": 0, "cut_satisfying": 0, "searched": 0, "certified": 0, "lifted": 0,
            "exhaustive": 0, "audited": 0, "audit_disagreements": 0, "audit_unconfirmed": 0,
            "none_checked": 0, "invalid_codes": 0, "draws": 0,
            "patterns": {}, "order_faults": 0, "order_undecided": 0, "reported": [], "sample": []}


COUNTS = ("subset_pairs", "cut_satisfying", "searched", "certified", "lifted", "exhaustive", "audited",
          "audit_disagreements", "audit_unconfirmed", "none_checked", "invalid_codes", "draws",
          "order_faults", "order_undecided")
SHOW = COUNTS + ("patterns", "seconds", "error")


def record(t, n, ins, cons, st, keep=KEEP):
    key = "/".join(st)
    t["patterns"][key] = t["patterns"].get(key, 0) + 1
    if key != "found/found/found" and len(t["reported"]) < keep:
        t["reported"].append({"n": n, "in_edges": {str(v): list(ins[v]) for v in range(1, n + 1)},
                              "consumers": list(cons), "status": dict(zip(map(str, FIELDS), st))})


def merge(a, b, keep=KEEP):
    for k in COUNTS:
        a[k] += b[k]
    for k, v in b["patterns"].items():
        a["patterns"][k] = a["patterns"].get(k, 0) + v
    a["reported"] = (a["reported"] + b["reported"])[:keep]
    a["sample"] += b["sample"]
    return a


def pooled(func, jobs, workers):
    """Run the jobs and merge their tallies in job order, so the result does not depend
    on which worker finishes first."""
    with mp.Pool(workers) as pool:
        parts = pool.map(func, jobs, chunksize=1)
    total = new_tally()
    for part in parts:
        merge(total, part)
    return total


def exhaustive_chunk(args):
    """One chunk: n, the fixed choices for nodes 1..3, all_orders."""
    n, head, all_orders = args
    t = new_tally()
    rng = random.Random(repr((SEED, "guess", n, head)))
    rest = [tails_choices(v) for v in range(len(head) + 1, n + 1)]
    for tail in itertools.product(*rest):
        ins = [None] + list(head) + list(tail)
        ok = pair_ok_table(n, ins)
        for sub in itertools.combinations(range(1, n + 1), 4):
            if not no_dead_node(n, ins, sub):
                continue
            t["subset_pairs"] += 1
            if not cut_ok(ok, sub):
                continue
            t["cut_satisfying"] += 1
            orders = itertools.permutations(sub) if all_orders else [sub]
            seen = set()
            for cons in orders:
                st = statuses(n, ins, cons, rng, t)
                t["searched"] += 1
                record(t, n, ins, cons, st)
                seen.add(tuple(st))
            if len(seen) > 1:      # one count per (network, subset) pair
                if all(x in ("found", "none") for st in seen for x in st):
                    t["order_faults"] += 1
                else:
                    t["order_undecided"] += 1
    return t


def run_exhaustive(n, all_orders, workers):
    heads = list(itertools.product(*[tails_choices(v) for v in range(1, 4)]))
    jobs = [(n, h, all_orders) for h in heads]
    t0 = time.time()
    total = pooled(exhaustive_chunk, jobs, workers)
    total.update(arm="exhaustive", n=n, all_orders=all_orders, seconds=round(time.time() - t0, 1))
    return total


def random_network(rng, n):
    ins = [None]
    for v in range(1, n + 1):
        k = rng.choice([1, 2, 2])
        ins.append(tuple(sorted(rng.randrange(v) for _ in range(k))))
    return ins


def random_chunk(args):
    n, target, seed, want_cut = args
    rng = random.Random(seed)                       # draws instances only
    grng = random.Random(repr((seed, "guess")))     # guesses only
    t = new_tally()
    while t["searched"] < target:
        t["draws"] += 1
        if t["draws"] > MAX_DRAWS:
            raise RuntimeError("rejection sampling exceeded MAX_DRAWS")
        ins = random_network(rng, n)
        cons = tuple(rng.sample(range(1, n + 1), 4))
        if not no_dead_node(n, ins, cons):
            continue
        t["subset_pairs"] += 1
        good = cut_ok(pair_ok_table(n, ins), cons)
        if good:
            t["cut_satisfying"] += 1
        if good != want_cut:
            continue
        st = statuses(n, ins, cons, grng, t)
        t["searched"] += 1
        record(t, n, ins, cons, st)
        t["sample"].append([[list(x) for x in ins[1:]], list(cons), st])
    return t


def run_random(n, target, workers, want_cut=True, tag=0):
    per = [target // workers + (1 if i < target % workers else 0) for i in range(workers)]
    jobs = [(n, per[i], SEED * 1000 + n * 100 + tag * 50 + i, want_cut) for i in range(workers) if per[i]]
    t0 = time.time()
    total = pooled(random_chunk, jobs, workers)
    total["sample_sha256"] = hashlib.sha256(json.dumps(total["sample"]).encode()).hexdigest()
    total.update(arm="random" if want_cut else "negative_control", n=n, target=target,
                 seconds=round(time.time() - t0, 1))
    return total


def controls():
    """Hand-built networks with known answers.  Returns a list of (name, expected, got)."""
    out = []
    s = (0.0, 0.0)
    P = lambda k: (float(k), 0.0)
    # (1) a star: found over every field
    star = [(s, P(i), 1.0) for i in (1, 2, 3, 4)]
    four = [(P(i), r) for i, r in zip((1, 2, 3, 4), READS)]
    out.append(("star", ["found"] * 3, [find_code(star, s, four, p)["status"] for p in FIELDS]))
    # (2) two consumers behind one unit edge: none over every field
    shared = [(s, P(5), 1.0), (P(5), P(1), 1.0), (P(5), P(2), 1.0), (s, P(3), 1.0), (s, P(4), 1.0)]
    out.append(("shared edge", ["none"] * 3, [find_code(shared, s, four, p)["status"] for p in FIELDS]))
    # (3) a fifth direction is needed: none over GF(3), found over GF(5) and GF(7).
    # Nodes 1..4 are relays, each fed by its own source edge; node 5 is a relay fed by
    # one more source edge e.  Consumer j (node 5+j) hears only relay j, so that source
    # edge must carry read j.  Extra sink 9+j hears relay j and relay 5 and wants a read
    # different from read j, so e must differ from all four reads.  This control goes
    # through the same path as the governed instances (guesses, then exhaustive search).
    ins = [None, (0,), (0,), (0,), (0,), (0,)] + [(j,) for j in (1, 2, 3, 4)] + [(j, 5) for j in (1, 2, 3, 4)]
    want = {5 + j: READS[j - 1] for j in (1, 2, 3, 4)}
    want.update({9 + j: READS[j % 4] for j in (1, 2, 3, 4)})
    st = new_tally()
    got = statuses(13, ins, None, random.Random(SEED), st, want=want)
    out.append(("fifth direction", ["none", "found", "found", 0, 0],
                got + [st["audit_disagreements"], st["invalid_codes"]]))
    # (3b) check_code rejects a wrong code and accepts a right one on the star
    ins4 = [None, (0,), (0,), (0,), (0,)]
    w4 = dict(zip((1, 2, 3, 4), READS))
    good = [None] + [[r] for r in READS]
    bad = [None] + [[READS[0]] for _ in READS]
    out.append(("check_code", [True, False], [check_code(4, ins4, w4, good, 3), check_code(4, ins4, w4, bad, 3)]))
    # (3c) decide against a brute force without symmetry breaking, on every network of
    # C(4) with all four nodes consumers (cut-satisfying or not)
    def brute(n, ins, want, p):
        pts = [(1, t) for t in range(p)] + [(0, 1)]
        slots = [(v, i) for v in range(1, n + 1) for i in range(len(ins[v]))]
        for choice in itertools.product(pts, repeat=len(slots)):
            lab = [None] + [[] for _ in range(n)]
            for (v, i), c in zip(slots, choice):
                lab[v].append(c)
            if check_code(n, ins, want, lab, p):
                return "found"
        return "none"
    agree = total = 0
    for net in itertools.product(*[tails_choices(v) for v in range(1, 5)]):
        ins = [None] + list(net)
        want = dict(zip((1, 2, 3, 4), READS))
        for p in (3, 5):
            total += 1
            agree += decide(4, ins, want, p)[0] == brute(4, ins, want, p)
    out.append(("decide equals brute force on all of C(4), GF(3) and GF(5)", [total], [agree]))
    # (4) the cut test itself
    ins = [None, (0,), (1,), (1,), (0,), (0,)]          # consumers 2 and 3 behind edge 0->1
    ok = pair_ok_table(5, ins)
    out.append(("cut test: 2,3 behind one edge", [False], [cut_ok(ok, (2, 3, 4, 5))]))
    ins = [None, (0, 0), (1,), (1,), (0,), (0,)]        # the same with a doubled trunk
    ok = pair_ok_table(5, ins)
    out.append(("cut test: doubled trunk", [True], [cut_ok(ok, (2, 3, 4, 5))]))
    return out


def score(levels, ctrl, neg, planned, abort=None):
    """Every decision rule of the registration.  levels: the governed levels as run
    (an errored level carries "error").  ctrl: controls() rows.  neg: the negative
    control tally.  abort: an error raised by the controls or the negative control."""
    done = [l for l in levels if "error" not in l]
    pat = {}
    for l in done:
        for k, v in l["patterns"].items():
            pat[k] = pat.get(k, 0) + v
    split = {k: k.split("/") for k in pat}
    f = lambda i, s: sum(v for k, v in pat.items() if split[k][i] == s)
    und = lambda idx: sum(v for k, v in pat.items() if any(split[k][i] not in ("found", "none") for i in idx))
    # found over a smaller field and NONE over a larger one contradicts the colouring argument
    mono = sum(v for k, v in pat.items()
               if (split[k][0] == "found" and "none" in split[k][1:]) or (split[k][1] == "found" and split[k][2] == "none"))
    tot = lambda key: sum(l[key] for l in done) + neg.get(key, 0)
    reasons = []
    if abort:
        reasons.append("controls or negative control raised: " + abort)
    if any(e != g for _, e, g in ctrl):
        reasons.append("a hand-built control failed")
    if any(k != "none/none/none" for k in neg.get("patterns", {})) or (not abort and not neg.get("patterns")):
        reasons.append("negative control not all none")
    if tot("audit_disagreements"):
        reasons.append("a cross-check returned the opposite verdict")
    if tot("invalid_codes"):
        reasons.append("decide returned a code that check_code rejects")
    if mono:
        reasons.append("found over a smaller field and none over a larger one")
    if tot("order_faults"):
        reasons.append("orders of one consumer subset gave different found/none verdicts")
    void = bool(reasons)
    searched = sum(pat.values())
    complete = len(done) == planned

    def verdict(nones, undecided):
        if void:
            return "void"
        if searched == 0:
            return "not run"
        if nones:
            base = "refuted"
        else:
            base = "undecided" if undecided else "confirmed"
        return base if complete else "%s (incomplete: %d of %d levels)" % (base, len(done), planned)

    return {
        "searched": searched, "patterns": pat,
        "none_gf3": f(0, "none"), "none_gf5": f(1, "none"), "none_gf7": f(2, "none"),
        "undecided_gf3": und([0]), "undecided_gf5_gf7": und([1, 2]),
        "monotonicity_violations": mono,
        "governed": {k: sum(l[k] for l in done) for k in COUNTS},
        "negative_control": {k: neg.get(k, 0) for k in COUNTS},
        "negative_control_patterns": neg.get("patterns", {}),
        "controls_pass": all(e == g for _, e, g in ctrl) and not abort,
        "levels_complete": len(done), "levels_planned": planned,
        "void": void, "void_reasons": reasons,
        "P1_gf5_gf7": verdict(f(1, "none") + f(2, "none"), und([1, 2])),
        "P2_gf3": verdict(f(0, "none"), und([0])),
    }


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def smoke(workers):
    for name, exp, got in controls():
        print("control", name, "expected", exp, "got", got, "PASS" if exp == got else "FAIL", flush=True)
    t = run_random(5, 300, workers, want_cut=False, tag=2)   # timing only; a seed the governed run does not use
    print("timing sample, 300 cut-violating instances of C(5), smoke seed:",
          {k: t.get(k) for k in SHOW}, flush=True)
    t = run_exhaustive(4, True, workers)
    print("n=4 exhaustive (not governed):", {k: t.get(k) for k in SHOW}, flush=True)
    # the reviewer's hard instance of C(12): an easy code that the guesses often miss
    ins = [None, (0,), (0,), (0, 0), (0, 0), (0, 0), (0, 0), (3, 4), (5, 6), (7, 8), (7, 8), (1,), (2,)]
    st = new_tally()
    t0 = time.time()
    got = [statuses(12, ins, (10, 12, 11, 9), random.Random(i), st) for i in range(20)]
    print("hard C(12) instance, 20 repeats:", sorted({"/".join(g) for g in got}),
          {k: st[k] for k in ("certified", "lifted", "exhaustive", "audit_disagreements", "invalid_codes")},
          "seconds", round(time.time() - t0, 1), flush=True)
    for n in (5, 6):
        count = 1
        for v in range(1, n + 1):
            count *= len(tails_choices(v))
        print("class size n=%d: %d labelled networks, %d subsets each" %
              (n, count, len(list(itertools.combinations(range(n), 4)))), flush=True)


PLAN = [("exhaustive", 5, True), ("random", 8, None), ("random", 10, None), ("random", 12, None),
        ("exhaustive", 6, False)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--workers", type=int, default=WORKERS)
    a = ap.parse_args()
    if a.workers > 20:
        sys.exit("at most 20 workers")
    if a.smoke:
        smoke(a.workers)
        return
    if not a.out:
        sys.exit("--out is required for a governed run")
    if a.workers != WORKERS:
        sys.exit("a governed run uses exactly %d workers (the random samples depend on it)" % WORKERS)
    res = {"registration": "GO-P-2026-095", "started_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
           "python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__,
           "instruments_sha256": {f: sha256(os.path.join(HERE, f)) for f in
                                  ("so_e3_fixed_networks.py", "so_e2_four_reads.py", "so_e1_lp.py")},
           "fields": FIELDS, "seed": SEED, "workers": a.workers, "levels": []}

    def save():
        with open(a.out, "w") as fh:
            json.dump(res, fh, indent=1)

    ctrl, neg, abort = [], {}, None
    try:
        ctrl = controls()
        res["controls"] = [{"name": n, "expected": e, "got": g} for n, e, g in ctrl]
        print("controls", res["controls"], flush=True)
        neg = run_random(5, NEG_CONTROL, a.workers, want_cut=False, tag=1)
        res["negative_control"] = neg
        print("negative control", {k: neg.get(k) for k in SHOW}, flush=True)
    except Exception as e:  # the run is void; the governed levels are not run
        abort = repr(e)
        print("ABORT", abort, flush=True)
    save()
    if not abort:
        for arm, n, flag in PLAN:
            try:
                lev = run_exhaustive(n, flag, a.workers) if arm == "exhaustive" else run_random(n, RANDOM_ARM[n], a.workers)
            except Exception as e:  # reported, run continues
                lev = dict(new_tally(), arm=arm, n=n, error=repr(e))
            res["levels"].append(lev)
            print("LEVEL", arm, n, {k: lev.get(k) for k in SHOW}, flush=True)
            save()
    res["summary"] = score(res["levels"], ctrl, neg, len(PLAN), abort)
    res["finished_utc"] = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
    save()
    print("SUMMARY", json.dumps(res["summary"]), flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
