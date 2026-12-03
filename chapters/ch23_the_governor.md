# Chapter 23 — The Governor

*Part VIII — RELIABILITY: The Witnessed Certificate.* Drafted by the assistant on 2026-12-02 from the campaign sources listed at the end of the chapter.

Chapter 19 defined a certificate $\mathcal{C}_t$, a witness $W$ that grades it, the
false-clear rate $\mathrm{FC}$ as the probability that the witness refutes a certificate given
that the certificate cleared, and the refresh floor $\phi$. Chapters 20 to 22 report what was
measured with those definitions: the vacuity results, the refresh floor measurements, and the
cross-domain table. All of those are measurements taken after the fact. This chapter describes
the instrument that takes the same measurement while a system runs and acts on it. The
programme calls that instrument the **governor**.

The chapter has a narrow job. It states what the governor code does, with the estimators and
thresholds written as equations and the function that implements each one named. It traces
worked examples through the code by hand. It then says, surface by surface, what exists as code
and tests and what exists only as a design note, and what the documents in the campaign's
`standards/` folder are. The governor is a reference implementation. The section "What has and
has not been measured" says what that phrase covers.

## The loop and where its code lives

The design note for the radio access network (RAN) governor names four steps: observe, measure,
govern, certify (`analysis/ran/DESIGN.md`, section 3).

1. **Observe.** Take in, for each certificate, the certificate's value and the witness outcome
   for the decision that the certificate licensed.
2. **Measure.** Estimate the false-clear rate for each pair of certificate type and consumer,
   and estimate how fast the certified quantity decorrelates.
3. **Govern.** Compare the estimate with the consumer's target and choose an action.
4. **Certify.** Emit, for that consumer, a statement that the certificate clears or does not,
   carrying the measured rate.

There is no single package that implements this loop for every domain. The code is in four
places, and the chapter keeps them apart.

| Code | Repository and path | What it is |
|---|---|---|
| `RanGovernor` | campaigns, `analysis/ran/ran_governor.py` | the loop and the escalation ladder, on abstract streams |
| `FreshRead` | campaigns, `analysis/freshread/core.py`, `adapters.py` | the witness gate for replicated stores |
| `GovernedBackend` | campaigns, `analysis/quantum/quantum_governor.py` | a wrapper around a quantum backend |
| `governor.*` | network-governor, `governor/` | routing: detector, vacuity-carrying certificates, per-consumer licensing, witness guard |

The outline of this chapter named two modules, `governor.sealed` and `governor.detector`, as the
source of the loop. Reading them shows something narrower. `governor.sealed` is a harness for
registered runs: `require_seal` refuses to run against a registration document that is not
marked sealed, `Schedule` renders one event list into both the executable script and the
evaluator's nominal timings, `check_intervals` compares each recorded interval with its nominal
within a tolerance (default 3.0 s), and `write_record` writes a result file once and refuses to
overwrite it. It contains no false-clear estimator. `governor.detector` is one certificate
issuer, described below. The loop itself is in `ran_governor.py`.

![Figure 23.1](figures/ch23_fig1.svg)

*Figure 23.1. A schematic of the governor loop as the reference code implements it, with the function that carries each step. Top: observe, measure, govern, certify, repeated. Below: the three branches of RanGovernor.govern. If the estimated false-clear rate is at or under the consumer's target, the certificate is certified for that consumer. If it is over the target and the report period is above the estimated floor, the period is shrunk to the floor. If it is over the target and the period is already at or under the floor, the mechanism is changed. The diagram shows structure only and carries no measurement.*

## Measure: the estimators the code uses

**The rolling estimator.** `FalseClearMeter` in `ran_governor.py` keeps the last $n$ witness
outcomes for one pair of certificate type $k$ and consumer $c$. Write $y_i = 1$ when the
witness refuted decision $i$ (in the radio case, a negative acknowledgement) and $y_i = 0$
otherwise. The property `rate` returns

$$ \widehat{\mathrm{FC}}_{k,c} \;=\; \frac{1}{n}\sum_{i=1}^{n} y_i, \qquad n = \min(N,\,500), \tag{23.1} $$

where $N$ is the number of outcomes observed so far and 500 is the default window. Three things
about (23.1) should be stated plainly. It is a plain fraction with no confidence bound. It
returns 0.0 when no outcome has been observed, so a pair with no data is reported as certified.
And it is the conditional rate of Chapter 19 only if the caller feeds it outcomes of decisions
that the certificate cleared; the meter counts whatever it is given and does not compute
coverage.

**The audit estimator.** The routing audit counts certificates directly. For a silence
threshold $X$, `audit_episode` in network-governor's `analysis/d8/vacuity.py` walks a train of
update timestamps and issues one certificate at every gap of at least $X$ seconds that is
followed by more updates (a false certificate, since convergence was still in progress), plus
one true certificate after the final update. `CertificateStats.false_rate` is

$$ \widehat{\mathrm{FC}}(X) \;=\; \frac{F(X)}{I(X)}, \tag{23.2} $$

with $I(X)$ the number of certificates issued and $F(X)$ the number of those that were false.
The denominator is the set of certificates that cleared, so (23.2) is the conditional rate by
construction. The unit test gives a case small enough to do by hand: updates at 0, 10, 80 and
90 seconds with $X = 60$. The gaps are 10, 70 and 10 seconds. One gap is at least 60, so
$F = 1$. Adding the terminal certificate gives $I = 2$, and $\widehat{\mathrm{FC}}(60) = 1/2$.

**The decision threshold.** Each consumer is registered with a `target`, here written
$\epsilon_c$: the largest false-clear rate that consumer tolerates. `RanGovernor.govern`
applies Chapter 19's definition of vacuity literally,

$$ \text{vacuous}_{k,c} \iff \widehat{\mathrm{FC}}_{k,c} \gt \epsilon_c, \qquad \text{certified}_{k,c} = \neg\,\text{vacuous}_{k,c}. \tag{23.3} $$

The inequality is strict: an estimate equal to the target is certified.

**The coherence estimate.** `RefreshFloorEstimator` keeps the last 512 values of the
certificate itself, $x_1,\dots,x_m$, and needs at least 32 of them. With $\bar x$ their mean,
it computes the sample autocorrelation

$$ \hat r(\ell) \;=\; \frac{\sum_{t=1}^{m-\ell}(x_t-\bar x)(x_{t+\ell}-\bar x)}{\sum_{t=1}^{m}(x_t-\bar x)^2} \tag{23.4} $$

and `coherence_slots` returns the first lag at which it falls under $1/e$,

$$ \hat T_{\mathrm{coh}} \;=\; \min\{\ell \ge 1 : \hat r(\ell) \lt e^{-1}\}, \tag{23.5} $$

searching lags up to half the window and returning half the window if none qualifies. The
estimator is keyed by certificate type only. The meter of (23.1) is keyed by certificate type
and consumer. So two consumers of one certificate share a coherence estimate and have separate
false-clear estimates.

**The floor.** `floor_slots` returns

$$ \hat\phi \;=\; K\,\hat T_{\mathrm{coh}}, \qquad K = 0.177. \tag{23.6} $$

The constant needs a warning, and the code carries one. $K$ is the slope of the fit that
Chapters 19 and 21 report as [refuted]: an unsealed exploration measured its floors at a
relaxed threshold, and the sealed rerun XPROTO-CSI-SWEEP2 (sealed 2026-08-27, graded PASS)
found no proportional law. The comment above `K_FLOOR` in `ran_governor.py` says the value is
kept unchanged as an explicit heuristic so that the reference implementation keeps working, and
that it is not a measured constant. Equation (23.6) is therefore what the code computes. It is
not a result. Replacing it with the measured floors of Chapter 21 is recorded in the same
comment as a design decision that has not been taken.

## Govern: the escalation ladder

`RanGovernor.govern(cert, consumer, report_period_slots)` takes the current report period $P$
(in slots) and returns a `GovernanceDecision`. Its `mechanism` field is set by

$$ \text{refresh faster to } P' = \max(\operatorname{round}(\hat\phi),\,1) \ \text{ if } \ \widehat{\mathrm{FC}}_{k,c} \gt \epsilon_c \text{ and } P \gt \hat\phi; \qquad \text{change mechanism} \ \text{ if } \ \widehat{\mathrm{FC}}_{k,c} \gt \epsilon_c \text{ and } P \le \hat\phi. \tag{23.7} $$

When $\widehat{\mathrm{FC}}_{k,c} \le \epsilon_c$ neither condition holds and the field is `ok`.
The first branch sets the field to `refresh_faster`. The second sets it to `route_elsewhere`
when the certificate type is `beam` or `rsrp` and to `add_diversity` for any other type.

Here $P'$ is the recommended report period. The three rungs of the ladder in the outline correspond
to (23.7) as follows.

**Refresh faster, down to the floor.** A vacuous certificate reported less often than the
estimated floor is told to report at the floor. The code does not go below it.

**Change the mechanism.** A certificate that is vacuous while already reported at or under the
floor cannot be repaired by reporting faster. The code then names a different mechanism. For
the link certificates in its set `LINK_CERTS` (channel quality indicator, channel state
information, precoding matrix indicator, rank indicator) it returns `add_diversity`. For the
serving certificates in `SERVING_CERTS` (beam index and reference signal received power) it
returns `route_elsewhere`. Any certificate name in neither set gets `add_diversity`. The same
branch is taken when the coherence estimate is undefined because fewer than 32 values have
been seen.

**Certify per consumer.** This rung is the keying of (23.1) and (23.3) and has no branch of its
own. One stream of witness outcomes, compared with two targets, gives two verdicts.

The decision returns names. It actuates nothing: `add_diversity` and `route_elsewhere` are
strings in a returned record, and no code in `ran_governor.py` changes a radio parameter.

**Worked example.** The inputs below are chosen for the example and use the targets of
`test_ran_governor.py`: an enhanced mobile broadband (eMBB) consumer with
$\epsilon = 0.10$ and an ultra-reliable low-latency communication (URLLC) consumer with
$\epsilon = 0.01$, both reading one channel quality indicator (CQI) stream.

*Measure.* Suppose the window holds 500 outcomes of which 25 are negative acknowledgements.
By (23.1), $\widehat{\mathrm{FC}} = 25/500 = 0.05$ for both consumers, since they share the
stream. Suppose (23.5) returns $\hat T_{\mathrm{coh}} = 10$ slots. By (23.6),
$\hat\phi = 0.177 \times 10 = 1.77$ slots.

*Govern, eMBB.* $0.05 \le 0.10$, so the certificate is not vacuous. The mechanism is `ok`,
`certified` is true, and the recommended period equals the current one.

*Govern, URLLC, at $P = 20$.* $0.05 \gt 0.01$, so the certificate is vacuous. $20 \gt 1.77$, so
the mechanism is `refresh_faster` with $P' = \max(\operatorname{round}(1.77), 1) = 2$ slots.

*Govern, URLLC, at $P = 2$.* Still vacuous, and $2 \gt 1.77$, so the code again returns
`refresh_faster` with $P' = 2$. The recommendation equals the current period. This is a
property of the reference code: the floor is compared as a real number and the recommendation
is rounded to a whole slot, so a period equal to the rounded floor and above the unrounded one
never reaches the next rung.

*Govern, URLLC, at $P = 1$.* Vacuous, and $1 \le 1.77$, so the mechanism is `add_diversity`.
Had the certificate been `rsrp`, the same inputs would give `route_elsewhere`.

The four tests in `test_ran_governor.py` assert the same branches on synthetic first-order
autoregressive streams with witness failures drawn at fixed rates (about 5% and 30%). They test
the logic of (23.1) to (23.7). They are not measurements of a radio.

![Figure 23.2](figures/ch23_fig2.svg)

*Figure 23.2. The worked example of the escalation ladder, drawn from the numbers in the text (inputs chosen for the example, traced by hand through RanGovernor.govern; not a measurement). The horizontal axis is the report period in slots on a logarithmic scale, and the dashed line is the heuristic floor of 1.77 slots. The upper row is the ultra-reliable consumer (target 0.01), for which the estimated false-clear rate 0.05 is vacuous: at 20 slots the code recommends 2 slots, at 2 slots it recommends 2 slots again, and at 1 slot it changes the mechanism. The lower row is the broadband consumer (target 0.10), for which the same rate is certified at every period.*

## Certify: per consumer, with a bound

The RAN reference certifies on the bare fraction (23.1). The routing code in network-governor
does more, and it is the place where a confidence bound enters the governor.

**A certificate that carries its own false rate.** `vacuity_prior` in
`governor/certificates.py` attaches to a quiescence claim ("X seconds of silence, so the
network has converged") the false-certificate rate recorded for claims of that shape. For the
Border Gateway Protocol (BGP) at a silence of 60 s, which is twice the 30 s batching constant
the code uses for BGP, the stored rate is $r = 0.3513$ with a 95% interval $(0.342, 0.362)$.
The code cites network-governor's `analysis/d8/RESULTS-D8-V0.md` and calls the result sealed.
That registration is kept in the network-governor repository and has no row in the campaign
seal ledger, so this chapter gives it no class tag of its own; Chapter 22 places it in the
cross-domain table. The certificate also carries a transfer status, which defaults to
`transfer-unvalidated`: a rate measured in one setting is not assumed to hold in another.

**The licensing rule.** `governor/licensing.py` decides, per consumer, whether that certificate
may be acted on. It recovers a standard error from the stored interval and inflates the rate,

$$ \mathrm{SE} = \frac{\mathrm{hi}-\mathrm{lo}}{2 \times 1.96}, \qquad E_c \;=\; r + z_c\,\mathrm{SE} + \kappa_c, \tag{23.8} $$

where $z_c$ (default 2.0) scales the sampling term and $\kappa_c$ (default 0) is a penalty a
consumer may add when it sits close to the action it will trigger. `license_for` then returns

$$ \text{LICENSED} \iff E_c \le \text{tolerance}_c, \qquad \text{otherwise ABSTAIN}. \tag{23.9} $$

Abstaining withholds the license and leaves the detector's decision unchanged. Two further
branches come first. If the consumer's harmful direction is a false busy (a late "converged")
the function abstains, because the stored rates measure false clears only. If the detector is
not asserting quiescence the verdict is NOT_APPLICABLE.

**Worked example.** Take the BGP claim above. From (23.8),
$\mathrm{SE} = (0.362 - 0.342)/3.92 = 0.0051$ and
$E = 0.3513 + 2 \times 0.0051 + 0 = 0.3615$. `test_licensing.py` uses three consumers. An
audit log with tolerance 0.5 is licensed, since $0.3615 \le 0.5$. A teardown with tolerance 0.2
and a consumer that drops redundancy with tolerance 0.1 both get ABSTAIN. One decision, one
measured rate, opposite verdicts: that is the consumer-relativity of Chapter 19 turned into a
rule.

**A guard on the witness.** A certificate graded by a witness is only as good as the witness.
`assess_witness_coupling` in `governor/witness.py` counts, among $N$ certificates that the
later record showed to be false, the number $K$ on which the witness was live and silent. When
$K \gt 0$ it reports a Wilson interval for $p = K/N$ at $z = 1.96$,

$$ \frac{p + \frac{z^2}{2N} \;\pm\; z\sqrt{\frac{p(1-p)}{N} + \frac{z^2}{4N^2}}}{1 + \frac{z^2}{N}}, \tag{23.10} $$

and abstains. When $K = 0$ it reports a one-sided upper bound at confidence $\gamma$,

$$ u(N) \;=\; 1 - (1-\gamma)^{1/N}, \tag{23.11} $$

and lets licensing proceed only if $u(N) \le \epsilon_w$, where $\epsilon_w$ is a declared
budget for witness failure (default 0.02) and $N$ is at least 30. The test file uses the two
recorded runs of the network-governor witness comparison. For 40 failures in 49, (23.10) gives
about $(0.686, 0.900)$ and the verdict is PREMISE_BREACHED. For 0 failures in 144, (23.11) at
$\gamma = 0.95$ gives $u = 1 - 0.05^{1/144} \approx 0.0206$. That clears a budget of 0.05 and
fails a budget of 0.01, as the tests assert. It also fails the default budget of 0.02, by a
small margin. The module's own comment states the reading: zero failures give an upper bound
on the failure rate and never establish that the witness is independent.

**The issuer on the routing side.** `CalibratedQuiescenceDetector.decide` issues the quiescence
claim itself. With $X$ the operator's silence threshold, $s$ the observed silence, $\pi$ the
lower bound of an ensemble posterior that the network is stable, and $\theta = 0.95$,

$$ \text{quiescent} \iff \pi \ge \theta \ \text{ when } 30 \le X \le 120 \text{ seconds}; \qquad \text{quiescent} \iff s \ge X \ \text{ otherwise}. \tag{23.12} $$

The band in (23.12) has a status that the module states at its head. The registered test of
the posterior detector (called B3) failed as sealed: the bar required it to be at least as
good as the silence rule at all five matched points and strictly better at three or more, and
the run produced two of five on each count. The 30 to 120 second band is where the two strict
wins fell. It was found
after the run, so it is [exploratory], and the module defers to the plain silence rule outside
it. The module names a confirmatory registration and records it as pending.

![Figure 23.3](figures/ch23_fig3.svg)

*Figure 23.3. The licensing worked example, drawn from the numbers in the text. The bar is the exposure of equation (23.8) for a Border Gateway Protocol quiescence claim at 60 seconds of silence: the stored false-certificate rate 0.3513 (recorded as sealed in the network-governor repository) plus the sampling term 0.0102, giving 0.3615. The dashed lines are the tolerances of the three consumers in the licensing tests. The consumer with tolerance 0.5 is licensed, and the consumers with tolerances 0.2 and 0.1 receive an abstention. The same certificate and the same decision give different verdicts for different consumers.*

## The witness gate

For replicated stores the governor takes a sharper form, because the witness there is a single
ordered number. A replica applies writes in a total order, and its position in that order is
its applied watermark, $w_{\mathrm{app}}$. A reader states the position it needs,
$w_{\mathrm{req}}$: the position of the latest write it depends on. (The code calls this
requirement `W`. This chapter keeps $W$ for the witness, as in Chapter 19.) `FreshRead.get` in
`analysis/freshread/core.py` is

$$ \text{mode} = \text{LOCAL} \iff w_{\mathrm{app}} \ge w_{\mathrm{req}}; \qquad \text{mode} = \text{REFRESHED} \iff w_{\mathrm{app}} \lt w_{\mathrm{req}}. \tag{23.13} $$

In LOCAL mode the local read is served as it is. In REFRESHED mode the store is first forced
to catch up to at least $w_{\mathrm{req}}$ and the read is served after that.

The argument for soundness is one line. If $w_{\mathrm{app}} \ge w_{\mathrm{req}}$ and the
order is total, the replica holds every write at or before $w_{\mathrm{req}}$, so a read served
locally cannot be missing a write the reader required. The consumer-relativity is entirely in
$w_{\mathrm{req}}$: the replica keeps one number, and each reader brings its own requirement.

`adapters.py` supplies the watermark and the refresh for three stores. For ZooKeeper the
watermark is the session's last-seen transaction identifier (zxid) and the refresh is
`sync(path)`. For PostgreSQL the watermark is the replica's replay position in the write-ahead
log, its log sequence number (LSN), and the refresh is a read of the primary. For MongoDB the
watermark is the secondary's applied operation-log time and the refresh is a causal read.

**What it costs.** A reader that tolerates staleness $\tau$ sets $w_{\mathrm{req}}$ to the
leader's position $\tau$ ago. By (23.13) a refresh happens exactly when the replica is further
behind than that, so the fraction of reads that pay for a refresh is

$$ \rho(\tau) \;=\; \Pr[\,L \gt \tau\,], \tag{23.14} $$

with $L$ the replica's lag at the time of the read. Equation (23.14) follows from the rule; it
is the complement of the lag distribution function.

The cost was measured once, on the ZooKeeper prototype of the gate (`analysis/zk/zk_fix.py`,
results in `ZK-FIX.json`, dated 2026-08-23 in `FIX-PROPOSAL.md`). The lab is the one of the
sealed track XPROTO-ZK (sealed 2026-08-24, graded PASS; Chapter 20 reports it), with the
follower's commit stream delayed by 200 ms, described in the note as jittered. A writer
wrote to one of three hot paths every 12 ms. This run is not a sealed track. It is one unregistered
run with 80 reads per tolerance, so its numbers are [exploratory].

| Policy, tolerance $\tau$ | Refresh (sync) rate | False-clear rate | Reference for the false clear |
|---|---|---|---|
| naive local read | 0 | 0.9891 | the leader's latest value |
| sync on every read | 1.0 | 0.0 | the leader's latest value |
| gate, $\tau = 0$ | 1.0 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 50$ ms | 1.0 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 100$ ms | 0.675 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 150$ ms | 0.45 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 200$ ms | 0.1125 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 250$ ms | 0.025 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 300$ ms | 0.0 | 0.0 | $w_{\mathrm{req}}$ |
| gate, $\tau = 450$ ms | 0.0 | 0.0 | $w_{\mathrm{req}}$ |

**Worked example.** At $\tau = 200$ ms, the tolerance equal to the nominal lag, the sync rate
is 0.1125. With 80 reads that is $0.1125 \times 80 = 9$ reads refreshed and 71 served locally.
Against a policy that syncs on every read, the gate avoided $1 - 0.1125 = 0.8875$ of the
syncs, and none of the 71 local reads was missing a write at or before its requirement.

Three limits on the table. First, the two false-clear columns use different references. The
naive read is graded against the leader's latest value. The gate is graded against the
reader's own requirement, checked in the script against a log of writes per path. The file
also records, for the reads the gate served locally, the fraction that were behind the
leader's latest value: 1.0 at most tolerances and 0.9318 at 150 ms. Those reads were stale
relative to the latest write and fresh relative to what the reader asked for, which is what
the gate promises and all it promises. Second, at $\tau = 0$ and $\tau = 50$ ms every read was
refreshed, so the zero in those rows is a zero over no local reads. Third, the count behind
"no false clear" is finite. The local reads number
$26 + 44 + 71 + 78 + 80 + 80 = 379$ across the six tolerances from 100 ms up (each is 80 times
one minus the sync rate). Applying the governor's own bound (23.11) to 0 failures in 379 gives
$u \approx 0.0079$ at 95%, a figure derived here that treats the reads as independent, which
reads taken within one run are not. The claim that survives is the argument under (23.13),
with a run that did not contradict it.

`test_freshread.py` has five tests. Four check the branches of (23.13) on fixed numbers,
including that a read exactly at the requirement is served locally. The fifth simulates a
replica with Gaussian lag and asserts that no uncertified result is returned and that the
refresh rate falls as the tolerance grows. None of them contacts a store. The package README
says the PostgreSQL and MongoDB adapters were exercised live in their measurement cells; the
test file does not cover them.

![Figure 23.4](figures/ch23_fig4.svg)

*Figure 23.4. The measured cost of the witness gate on the ZooKeeper prototype, from ZK-FIX.json as tabulated in the text [exploratory: one unregistered run, 80 reads per tolerance, follower lag about 200 ms]. The line is the fraction of reads that needed a sync, against the staleness the reader tolerates. It falls from 1.0 at tolerances of 0 and 50 ms through 0.1125 at 200 ms to 0.0 at 300 ms and above. The false-clear rate against the reader's own requirement was 0.0 at every tolerance. The two fixed policies are marked for reference: a sync on every read costs 1.0, and the naive local read costs nothing and was stale against the leader's latest value on 0.9891 of reads.*

## Where the governor attaches

One sentence of the outline, "one core, many actuation surfaces", is ahead of the code. The
four surfaces below share definitions. They do not share a code base, and they are at
different stages.

**The radio access network.** The design note places the governor in the Open Radio Access
Network (O-RAN) RAN Intelligent Controller. In its words, a non-real-time application (an
rApp, on timescales above 1 s) ingests the certificate and witness streams over the E2
interface using the E2 service model for key performance measurement (E2SM-KPM), computes the
per-consumer false-clear rate and the floor, and sets policy over the A1 interface. A
near-real-time application (an xApp, 10 ms to 1 s) enacts the policy through the E2 service
model for RAN control (E2SM-RC) by tuning report cadence and loop thresholds per user or
slice. What exists as code is `ran_governor.py`: the estimators and the ladder of the
preceding sections, taking values through a Python call
`observe(cert, consumer, value, witness_ok)`, with four tests on synthetic streams. No code
reads E2SM-KPM, writes A1 or E2SM-RC, or runs inside a controller. The module's docstring says
so: it is "a reference/skeleton, not a production xApp", and the two service models "are the
integration surface". The design note's statement that the rApp is deployable on existing
measurements with no change to a standard is a design claim that no test in the folder
exercises.

**The quantum backend.** `quantum_governor.py` wraps a Qiskit backend. Here the consumer is a
circuit, and its read operator is its footprint: the physical qubits and gates it uses.
`Calibration.predict_success` scores a circuit $q$ placed on a layout $\ell$ as a product over
its gates,

$$ \hat s(q,\ell) \;=\; \prod_{g \in q}\bigl(1 - e_{\ell(g)}\bigr), \qquad \text{cleared} \iff \hat s(q,\ell) \ge s^\ast, \tag{23.15} $$

where $e_{\ell(g)}$ is the published error of the qubit, or pair of qubits, on which gate $g$
lands, and $s^\ast = 0.70$ is the success target in the tests. The baseline it is compared with
is the device-wide certificate, `aggregate_fidelity`,

$$ \bar F \;=\; 1 - \frac{1}{n_q}\sum_{j=1}^{n_q} e_j, \qquad \text{cleared} \iff \bar F \ge 0.95, \tag{23.16} $$

the mean over the $n_q$ qubits of one minus the single-qubit error. `best_layout` chooses the
qubits with the lowest error (a greedy connected choice when a coupling map is given), `run`
certifies on that layout and executes, and a circuit that no layout clears is labelled
`add_mitigation`.

**Worked example.** The test device (`analysis/quantum/fam_quantum.py`) has 8 qubits. Seven
have single-qubit error 0.001 and qubit 3 has 0.12. The two-qubit error is 0.006, multiplied
by 8 on any pair that includes qubit 3. By (23.16),
$\bar F = 1 - (7 \times 0.001 + 0.12)/8 = 1 - 0.015875 = 0.984$, which clears 0.95: the
device is certified. The test circuit is a mirror circuit on three qubits with 6 layers. Each
layer applies one single-qubit gate per qubit and one two-qubit gate on the first two, and the
circuit then applies the inverse, so each qubit carries 12 single-qubit gates and the first
pair carries 12 two-qubit gates. On layout $[0, 1, 2]$, (23.15) gives
$0.999^{36} \times 0.994^{12} = 0.9646 \times 0.9303 = 0.897$, which clears 0.70. On layout
$[3, 1, 2]$ the first qubit is the bad one and its pair error is $0.006 \times 8 = 0.048$, so
(23.15) gives $0.88^{12} \times 0.999^{24} \times 0.952^{12} = 0.2157 \times 0.9763 \times 0.5542 = 0.117$,
which does not. The design note reports the same two values as 0.90 and 0.12. The aggregate
certificate clears both placements.

The stage of this surface is stated in the track document: the cell XPROTO-QUANTUM is unsealed,
and its only results are from a simulator (Qiskit Aer with a depolarizing noise model), which
the checker refuses to seal. On that simulator the track document records, for three seeds, a
false-clear rate of 0.275 to 0.425 for the aggregate certificate and 0.0 for the footprint
certificate, and the design note records that the governed backend took the rate from 0.40 to
0.00 against a placement that ignores calibration, with three of three tests passing. These
are [exploratory] simulation results. The batch test counts circuits that cleared and then
failed, divided by all circuits; for the aggregate certificate, which clears every circuit,
that equals the conditional rate. Three parts of the design are not in the code. The design
lists a rolling false-clear meter and a drift-floor estimator for calibration data, and a
first rung that recalibrates faster; `quantum_governor.py` has none of them, and its ladder
starts at placement. The `add_mitigation` branch sets a label and applies no mitigation. And
no run on hardware exists: `Calibration.from_target`, which reads a real backend's published
errors, is written, the design note lists wiring it to a live backend under "Remaining", and
the track document calls it "already wired". The two files disagree on the wording; neither
reports a hardware run.

**The PostgreSQL read path.** The code is `pg_adapter` in the campaign's `freshread`: the gate
(23.13) with the replica's replay LSN as $w_{\mathrm{app}}$ and a read of the primary as the
refresh. A fuller read router for PostgreSQL replicas exists in a separate repository that is
not public, and this chapter does not describe it.

**Routing.** The network-governor repository, where the loop began, implements the observe,
measure and certify steps for routing and stops short of acting. Its README lists what is
implemented and tested (the audit, the detector, the certificates, the witness guard, the
licensing gate, a hash-chained ledger) and what is specified and deliberately not operational:
the adapters that would write to routers raise `NotImplementedError` by design, and the README
says control authority stays disabled until it has been earned by experiment. The README
also records that the audit has been run on recorded public BGP data and on emulated labs.

![Figure 23.5](figures/ch23_fig5.svg)

*Figure 23.5. The quantum worked example, drawn from the numbers in the text (computed by hand from the device constants of the test family; a model device, not hardware). Left: the device-wide certificate, 0.984, clears its threshold of 0.95, so the aggregate certificate clears any placement. Right: the footprint certificate of equation (23.15) for the same three-qubit mirror circuit on two layouts. On qubits 0, 1, 2 the predicted success is 0.897 and clears the target 0.70. On qubits 3, 1, 2, which include the bad qubit, it is 0.117 and does not. The aggregate certificate cannot tell the two placements apart, and the footprint certificate can.*

![Figure 23.6](figures/ch23_fig6.svg)

*Figure 23.6. A schematic of what exists for each attachment surface, as stated in the text. Rows are the four surfaces. Columns are the decision logic, unit tests, a connection to the live system's interfaces, actuation, and a registered measurement of the governor itself on that surface. A filled cell means code or a record exists, a half cell means it exists in part or only on a simulator or in a lab, and an empty cell means it is designed or absent. No surface has a registered measurement of the governor acting in a closed loop.*

## The standards path

The campaign's `standards/` folder holds five files. Each is described here by what the file
itself says it is.

1. `ieee-sa-ic-freshness-whitepaper.md` is headed as an IEEE Standards Association Industry
   Connections whitepaper, "DRAFT v0.1, 2026-08-23". It says it is "written to seed" an
   Industry Connections activity, names a "proposed" activity lead, and says nothing in it is
   normative. It defines the certificate, the consumer's read operator, the witness, the
   false-clear rate and the refresh floor as a measurement methodology that applies across
   domains, tabulates evidence, and proposes a path: initiation of an activity through the
   Industry Connections committee, then the whitepaper and workshops, then a Project
   Authorization Request for an IEEE Recommended Practice, then profiles per domain. The file
   records none of those steps as taken.
2. `ieee-p3787-freshness-attestation.md` is headed "A proposed contribution to IEEE P3787
   (Secure Data Encapsulation)", "DRAFT v0.1, 2026-08-27. Owner reviews and submits. Not
   submitted by the assistant." It proposes adding to that project's metadata a validity
   attestation class with four terms (consumer class and read operator, witness, false-clear
   rate, refresh floor) and one conformance obligation: an enforcement point re-evaluates
   validity at the time of use, for the consumer class that is asking. It ends with a list of
   suggested next actions, which is a list of things not yet done. It also excludes from the
   contribution the mechanism of a private database utility that is under institutional
   intellectual-property review.
3. `p3787-chair-intro.md` is an outreach letter marked "DRAFT. Owner reviews and sends. Not
   sent by the assistant." Its first-person statements are draft text.
4. `p3787-contribution-deck.md` is an outline for a ten-minute presentation, marked "DRAFT
   v0.1, 2026-08-27. Owner presents."
5. `DPE-RECORDS.md` is not addressed to a standards body. It defines four record types for the
   programme's own evidence accounting. One of them is called a witness and means something
   else there: the smallest transformation that breaks a claim. It should not be read as the
   witness $W$ of this Part.

The RAN design note adds a plan for which body fits which layer (an Industry Connections
activity for the domain-general core, the O-RAN Alliance and 3GPP for the radio specifics, IEEE
802.11 for the wireless local area network case) and names a first step that includes an O-RAN
use-case submission. No such submission is in the folder.

So the standards path, as of these files, is a set of drafts. No file states that anything has
been submitted, accepted, presented or balloted, and no file states a membership or a role in
a working group as a fact. One point of substance should travel with the drafts. Section 2 of
the whitepaper still defines the refresh floor as proportional to the coherence time, while
its Section 3, like Chapter 21, reports that the proportional fit did not survive the sealed
rerun. The P3787 draft has the corrected wording: a floor is meaningful only with the target
and calibration it was measured under.

## What has and has not been measured

The governor is a reference implementation: code that fixes the definitions and the decision
rules precisely enough to be read, tested and argued with. The following has been measured or
checked on it.

- The witness gate's cost and its zero false-clear count against the reader's requirement, on
  a ZooKeeper lab, in one unregistered run [exploratory].
- The footprint certificate and the governed placement, on a simulated quantum device
  [exploratory, simulation, unsealed].
- The decision logic of each module, by unit tests on synthetic or fixed inputs. The test files
  were read for this chapter and were not rerun.

The following has not been measured.

- No governor has been run in a closed loop on a live radio network, routing domain or
  production database with the false-clear rate recorded before and after it acted.
- The escalation ladder's second rung has never actuated anything. It returns a name.
- The floor in (23.6) is a heuristic taken from a refuted fit. The measured floors of Chapter
  21 are not in the code.
- The overhead of refreshing at the floor (uplink signalling, battery, leader load) has not
  been measured. The design note calls that trade "the governor's real job, not a solved
  problem".
- The estimator (23.1) has no confidence bound, no minimum sample size and no coverage
  estimate. The bounds (23.10) and (23.11) exist in the routing code and are not connected to
  the RAN reference.
- No registered test has the governor itself as its object. The sealed tracks cited in this
  Part grade certificates. They do not grade the instrument that would act on them.

## Boundary

The governor adds no physics and replaces no domain machinery. Hybrid automatic repeat
request, quantum error correction, grid state estimation and replication protocols keep their
own loops. The governor measures the certificate those systems already issue and, in the
reference code, recommends.

This chapter does not claim that the ladder lowers the false-clear rate of any real system,
that the O-RAN attachment works, that the quantum wrapper helps on hardware, or that any
standards body has received or accepted anything. It claims that the code computes equations
(23.1) to (23.16) as written, which a reader can check against the files, and that the
ZooKeeper and simulator numbers are what the cited files record.

The results quoted here have no rows in this book's `claims/LEDGER.md`. Their classes come
from the campaign repository's seal ledger and graded files, and where a number comes from an
unregistered run or a simulator the text says so.

Chapter 19 ended on a sentence: keep the structure the observer can use, keep it current, and
grade the claim that it is. The governor is the proposal for the next step, acting on the
grade. On the evidence of this chapter that step is specified and partly coded, and it has not
yet been measured.

## Sources

Campaign repository (`observation-theory-campaigns`):

- `analysis/ran/DESIGN.md`, `analysis/ran/ran_governor.py`, `analysis/ran/test_ran_governor.py`:
  the loop, equations (23.1) and (23.3) to (23.7), the ladder example's targets, the O-RAN
  attachment.
- `analysis/freshread/README.md`, `core.py`, `adapters.py`, `test_freshread.py`: the witness
  gate, equation (23.13), the adapters.
- `analysis/zk/ZK-FIX.json`, `analysis/zk/FIX-PROPOSAL.md`, `analysis/zk/zk_fix.py`,
  `analysis/zk/XPROTO-ZK-graded.json`: the cost table and its definitions; the sealed track
  the lab belongs to.
- `analysis/quantum/DESIGN.md`, `quantum_governor.py`, `test_quantum_governor.py`,
  `fam_quantum.py`; `experiments/QUANTUM-COMPUTING-TRACK.md`: equations (23.15) and (23.16),
  the device constants, the simulator results and the track's unsealed status.
- `standards/ieee-sa-ic-freshness-whitepaper.md`, `standards/ieee-p3787-freshness-attestation.md`,
  `standards/p3787-chair-intro.md`, `standards/p3787-contribution-deck.md`,
  `standards/DPE-RECORDS.md`: the standards path.
- `experiments/SEALS.md`, `experiments/FRESHNESS-PROGRAM.md`,
  `experiments/DATABASE-FRESHNESS-TRACK.md`, `experiments/MIGRATION.md`: seal dates and the
  status of each cell.

Network-governor repository (`network-governor`):

- `README.md`; `governor/sealed.py`, `governor/detector.py`, `governor/certificates.py`,
  `governor/licensing.py`, `governor/witness.py`; `analysis/d8/vacuity.py`;
  `tests/test_vacuity.py`, `tests/test_licensing.py`, `tests/test_witness.py`: equations (23.2)
  and (23.8) to (23.12), the BGP rate and interval, the witness-guard counts.

