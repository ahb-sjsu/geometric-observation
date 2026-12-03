# Chapter 29 — Observation for Estimation and Control

The earlier chapters composed the read operator $P_C$ with the error of a code. This
chapter composes it with the error of a filter. A Kalman filter tracks a state $x$ and
reports an estimate $\hat x$ together with an error covariance $\Sigma$, the covariance
of $x-\hat x$. In this chapter $\Sigma$ always means that covariance, where earlier
chapters used the same letter for a source covariance. The consumer $C$ is a map from the state space $\mathbb{R}^d$ to an output space $\mathbb{R}^m$. It reads the
estimate, and its read operator at the state $x$ is

$$
P_C(x) \;=\; J_C(x)^{\top}\, G\big(C(x)\big)\, J_C(x), \tag{29.1}
$$

with $J_C(x)=\partial C/\partial x$ the $m\times d$ Jacobian of the consumer and $G$ the symmetric positive semidefinite metric on its output, as in Chapter 5. Write $\delta = x-\hat x$ for the estimation error. If the consumer is judged by the output loss $(C(x)-C(\hat x))^{\top}G\,(C(x)-C(\hat x))$, then a first-order expansion of $C$ about $x$ gives

$$
\big(C(x)-C(\hat x)\big)^{\top} G\, \big(C(x)-C(\hat x)\big) \;\approx\; \delta^{\top} P_C(x)\, \delta , \tag{29.2}
$$

and for a linear consumer $C(x)=Lx$ the two sides are equal, with $P_C = L^{\top}GL$. Taking the expectation over an error of mean zero and covariance $\Sigma$, and using $\mathbb{E}[\delta^{\top}P\delta]=\operatorname{tr}(P\,\mathbb{E}[\delta\delta^{\top}])$, the expected loss to second order is

$$
U_C \;=\; \operatorname{tr}(P_C\,\Sigma). \tag{29.3}
$$

Ordinary mean squared error is the case $P_C = I$, where (29.3) is $\operatorname{tr}\Sigma$. The paper defines $G$ as the Hessian of a divergence on the output, which puts a factor of one half in front of (29.2) and (29.3); the factor is the same for every policy and changes no comparison in this chapter.

The estimation-and-control campaign (OT-EC, paper `paper/ot-estimation-control.tex`)
asks what this number is good for: choosing sensors, deciding when to transmit, and
setting a control penalty. Figure 29.1 places the three decisions on the chain from plant to consumer.

Two propositions of the paper come first, numbered as there, then six measured results. Every measured result in this
chapter is `[predicted]`: a single governed run at a sealed seed, on synthetic linear
time-invariant systems with planted or frozen consumers, and none on hardware.

All six runs share one system class (`python/blind_scheduling.py` in the campaign repository `observation-theory-campaigns`). The state has dimension $d=12$ and evolves as $x_{t+1}=Ax_t+w_t$, with $A$ a random matrix scaled to spectral radius 0.95 and $w_t$ Gaussian with covariance $Q$. There are 30 candidate scalar sensors $y=h^{\top}x+v$ with unit-norm rows $h$ and noise variances $r$ drawn between 0.01 and 1. A schedule may use 3 sensors per step for 60 steps, which is 180 sensor uses. Each policy is scored on 24 held-out rollouts per system, and every policy replays the same noise draws, so that a difference between two policies is a difference of policy and not of noise. Each governed run draws 20 fresh systems.

![Figure 29.1](figures/ch29_fig1.svg)

*Figure 29.1. A schematic of where the read operator enters. A Kalman filter turns measurements into an estimate and an error covariance, and the consumer reads the estimate. A fixed read operator does not change the filter (Proposition 1). The composition of equation (29.3) is used for three decisions, each labelled with the ledger rows that test it. The drawing shows structure only and carries no measurement.*

## What is prior work and what the ledger records as new

The Kalman filter is Kalman's (1960), and optimality of the posterior mean under a
weighted quadratic loss is classical. Weighted-trace objectives
$\operatorname{tr}(M\Sigma)$ for a weight $M$ chosen by the designer are established in
sensor selection, in sensing co-design for linear-quadratic-Gaussian (LQG) control
(Tzoumas, Carlone, Pappas and Karaman), in goal-oriented experimental design (Attia and
co-authors), and in value-of-information triggering (Soleymani, Baras, Hirche and
Johansson). Recovering a quadratic task metric from a black-box oracle by sampled
perturbations is in decision-focused learning (Shah and co-authors). The paper claims
none of these and concedes the analytic LQG case entirely
(`paper/PRIOR-ART-SWEEP-estimation-control.md`).

What the paper puts forward is a conjunction, stated as a hypothesis and not as a
verdict of novelty: a read operator recovered under query access only, composed with the
filter's covariance, and tested prospectively, out of sample, at matched budgets that
include the cost of the probes. The sweep found no single work that combines these, and
it records that a referee could reasonably call the conjunction an integration.

## Why the filter does not change for a fixed weight

**Proposition 1 (weighted posterior-mean invariance).** Let $X$ be an integrable random
state with finite weighted conditional second moment, let $Y$ be the observations, and
let $P$ be a weighting that does not depend on $X$, with positive semidefinite symmetric
part. Over estimators $\hat x$ that are measurable functions of $Y$,

$$
\mathbb{E}\big[(X-\hat x)^{\top}P\,(X-\hat x)\mid Y\big]
\;=\; \operatorname{tr}\big(P\,\Sigma_{X\mid Y}\big) + (m-\hat x)^{\top}P\,(m-\hat x),
\qquad m=\mathbb{E}[X\mid Y], \tag{29.4}
$$

so the posterior mean $\hat x=m$ is a minimizer. In the linear-Gaussian case $m$ is the
Kalman estimate. Here $\Sigma_{X\mid Y}$ is the covariance of $X$ given $Y$.

The proof is the paper's. Write $X-\hat x=(X-m)+(m-\hat x)$ and expand the quadratic form into three parts. The first, $(X-m)^{\top}P(X-m)$, has conditional expectation $\operatorname{tr}(P\,\Sigma_{X\mid Y})$. The cross terms are $(X-m)^{\top}P(m-\hat x)$ and its transpose. Given $Y$, the vector $m-\hat x$ is fixed and $P$ does not depend on $X$, so each cross term is linear in $X-m$, whose conditional expectation is zero. The last part, $(m-\hat x)^{\top}P(m-\hat x)$, involves only the symmetric part of $P$ and is nonnegative when that part is positive semidefinite. The step that removes the cross terms is where the independence of $P$ from $X$ is used.

The three hypotheses on $X$, $\hat x$ and the second moment were missing from the prose
until the fresh-context audit VI-11 named them. The same audit, which found no error,
added two strengthenings: only the symmetric part of $P$ needs to be positive
semidefinite, and $P$ may be any weighting measurable in $Y$.

A consumer whose read operator is constant therefore gains nothing from a reweighted
filter, because the filter already minimizes every such loss at once. What remains to be
decided is which covariance to buy. $\operatorname{tr}(P_C\Sigma)$ depends on the shape of $\Sigma$, and
the shape is set by which sensors are read, when updates are sent, and what the
controller penalizes. Those decisions are where the consumer enters.

**When the read operator depends on the state.** For a nonlinear consumer $P_C(x)$
varies with $x$, the loss is no longer a fixed-weight quadratic, and the invariance
fails. Writing $P_s$ for the symmetric part of $P_C$, the minimizer is the tilted mean

$$
\hat x^{\star} \;=\; \big(\mathbb{E}[P_s(X)\mid Y]\big)^{-1}\,\mathbb{E}[P_s(X)\,X\mid Y], \tag{29.5}
$$

whenever the averaged weighting is invertible. The argument is a completion of squares. Write $\bar P=\mathbb{E}[P_s(X)\mid Y]$ and $b=\mathbb{E}[P_s(X)\,X\mid Y]$. For an estimate $a$ that is fixed given $Y$,

$$
\mathbb{E}\big[(X-a)^{\top}P_s(X)\,(X-a)\mid Y\big]
\;=\; \big(a-\bar P^{-1}b\big)^{\top}\bar P\,\big(a-\bar P^{-1}b\big) \;+\; \mathbb{E}\big[X^{\top}P_s(X)X\mid Y\big] - b^{\top}\bar P^{-1}b , \tag{29.6}
$$

which follows by expanding the left side into $a^{\top}\bar P a-2a^{\top}b$ plus a term without $a$. The first term on the right is nonnegative and vanishes at $a=\bar P^{-1}b$. The tilted mean equals the posterior mean exactly when $b=\bar P m$, that is, when

$$
\mathbb{E}\big[P_s(X)\,(X-m)\mid Y\big] \;=\; 0 . \tag{29.7}
$$

A weighting that does not depend on $X$ satisfies (29.7), which recovers Proposition 1. VI-11 checked a counterexample in which the
posterior mean loses by a factor of 25, and it narrowed what the paper had called an
open problem: the single-stage tilted mean is a two-line completion of squares, and only
the recursive, filtering form is open.

**Worked example (an illustration of (29.5), and not the audit's counterexample).** Let the posterior put probability one half on each of the scalar states $x=0$ and $x=1$, and let the consumer weight errors by $P_s(0)=1$ and $P_s(1)=9$. The posterior mean is $m=0.5$, and its loss is $\tfrac12(1)(0.5)^2+\tfrac12(9)(0.5)^2=0.125+1.125=1.25$. The tilted mean is $\hat x^{\star}=\big(\tfrac12\cdot9\cdot1\big)/\big(\tfrac12\cdot1+\tfrac12\cdot9\big)=4.5/5=0.9$, and its loss is $\tfrac12(1)(0.9)^2+\tfrac12(9)(0.1)^2=0.405+0.045=0.45$. The posterior mean loses by the factor $1.25/0.45=2.78$. Condition (29.7) fails here: $\tfrac12(1)(-0.5)+\tfrac12(9)(0.5)=2$. The estimate moves toward the state at which the consumer is more sensitive.

**The recursive form.** A filter would need (29.5) at every step. A note outside the paper (`paper/TILTED-FILTER-NOTE.md`) treats linear-Gaussian dynamics, where the posterior is Gaussian with the mean $m$ and covariance $S$ of the ordinary Kalman recursion, and an operator that is affine in the state, $P_s(x)=P_0+\sum_kx_kP_k$ with each $P_k$ symmetric. With $\bar P(m)=P_0+\sum_km_kP_k$ invertible and $e_k$ the $k$-th coordinate vector, the Gaussian second-moment identity $\mathbb{E}[X_kX_j]=m_km_j+S_{kj}$ turns (29.5) into

$$
\hat x^{\star} \;=\; m+\bar P(m)^{-1}\sum_kP_k\,S\,e_k . \tag{29.8}
$$

The tilted estimate is then the unchanged Kalman filter followed by a fixed map of $(m,S)$, with a correction that is linear in $S$. The note's status is `[exploratory]`; it is listed among the open items at the end of the chapter.

**The value of an observation.** Let a filter hold the prior covariance $\Sigma^{-}$ and take a measurement $y=Hx+v$ with noise covariance $R$. The Kalman update gives the covariance after the measurement,

$$
\Sigma^{+} \;=\; \Sigma^{-} - \Sigma^{-}H^{\top}\big(H\Sigma^{-}H^{\top}+R\big)^{-1}H\,\Sigma^{-} , \tag{29.9}
$$

and the paper defines the consumer-relative value of the observation as the drop in (29.3):

$$
V_C \;=\; \operatorname{tr}\big(P_C\,(\Sigma^{-}-\Sigma^{+})\big)
\;=\; \operatorname{tr}\big(P_C\,\Sigma^{-}H^{\top}(H\Sigma^{-}H^{\top}+R)^{-1}H\,\Sigma^{-}\big). \tag{29.10}
$$

**Proposition 2 (rank-one value of observation).** Let the prior covariance
$\Sigma^{-}$ be symmetric, let a scalar measurement be $y=h^{\top}x+v$ with noise
variance $r \gt 0$, and let $\Sigma^{+}$ be the covariance after the Kalman update. For a
rank-one consumer $P_C=gg^{\top}$, the consumer-relative value of the observation is

$$
V_C \;=\; \operatorname{tr}\big(P_C(\Sigma^{-}-\Sigma^{+})\big)
\;=\; \frac{\big(g^{\top}\Sigma^{-}h\big)^{2}}{h^{\top}\Sigma^{-}h+r}. \tag{29.11}
$$

The proof is two lines. For a scalar measurement (29.9) reads $\Sigma^{-}-\Sigma^{+}=\Sigma^{-}hh^{\top}\Sigma^{-}/s$ with $s=h^{\top}\Sigma^{-}h+r$. Then $\operatorname{tr}(gg^{\top}\Sigma^{-}hh^{\top}\Sigma^{-})=(g^{\top}\Sigma^{-}h)(h^{\top}\Sigma^{-}g)$ by moving $g$ around the trace, and the two factors are equal when $\Sigma^{-}$ is symmetric. The same steps with a general symmetric $P_C$ in place of $gg^{\top}$ give the score that the experiments below use to rank a sensor,

$$
V_C(h) \;=\; \frac{h^{\top}\Sigma^{-}P_C\,\Sigma^{-}h}{h^{\top}\Sigma^{-}h+r} , \tag{29.12}
$$

which is (29.10) for one scalar sensor.

A sensor is valuable to the consumer when its direction $h$, carried through the current
uncertainty, overlaps a direction $g$ the consumer reads. The covariance algebra is
classical. The audit VI-12 found that
symmetry of $\Sigma^{-}$ is the hypothesis that carries the identity. Without it the
correct form is $(g^{\top}\Sigma h)(h^{\top}\Sigma g)/s$ with $s=h^{\top}\Sigma h+r$,
and the squared form failed in 4,999 of 5,000 asymmetric draws. Positive
semidefiniteness is not needed, and the condition on the denominator, silent in the
first draft, is met by $r \gt 0$. The audit's own net of 65,000 draws agreed to a maximum
relative deviation of $2.1\times10^{-14}$.

**Worked example (an illustration of (29.11), not a measurement).** Let the prior covariance be $\Sigma^{-}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and let two sensors each have noise variance $r=1$: sensor A measures the first coordinate, $h_A=(1,0)$, and sensor B the second, $h_B=(0,1)$. Consumer 1 reads the first coordinate, $g_1=(1,0)$, and consumer 2 the second, $g_2=(0,1)$. For both sensors $s=2+1=3$. For consumer 1, $g_1^{\top}\Sigma^{-}h_A=2$ and $g_1^{\top}\Sigma^{-}h_B=1$, so (29.11) gives $V=4/3$ for sensor A and $V=1/3$ for sensor B. Sensor B never measures the coordinate that consumer 1 reads, and it still has value $1/3$ to that consumer, because the prior correlation carries its information across. By symmetry consumer 2 values B at $4/3$ and A at $1/3$.

The updated covariances are $\Sigma^{+}_A=\begin{pmatrix}2/3&1/3\\1/3&5/3\end{pmatrix}$ and $\Sigma^{+}_B=\begin{pmatrix}5/3&1/3\\1/3&2/3\end{pmatrix}$. Both have trace $7/3$, so mean squared error cannot tell the two sensors apart: each lowers it from 4 by $5/3$. Consumer 1 is left with $\operatorname{tr}(P_1\Sigma^{+}_A)=2/3$ under sensor A and $5/3$ under sensor B, and consumer 2 with the reverse. Each consumer does better with its own sensor by the relative gap $(5/3-2/3)/(5/3)=60\%$. This is the flip of the next section in its smallest form, and Figure 29.2 draws it.

**What the Lean statements cover.** `lean/README.md` records that
`weighted_mean_invariance` checks Proposition 1 in its discrete form: for any matrix
with nonnegative quadratic form and any finite weights summing to one, the weighted mean
minimizes the expected quadratic loss. Signed weights are permitted. The paper's
conditional-expectation statement is reached from this by a short bridge that is not
formalized, and the continuous case rests on the standard argument.
`value_of_observation_rank_one` checks the trace identity under $\Sigma^{\top}=\Sigma$
and a nonzero denominator; that second hypothesis is carried but unused, because Lean's
convention $x/0=0$ makes the equation hold at $s=0$, so the formal statement is slightly
stronger than the paper's. The ledger section for this campaign has no claim row for
either proposition, so I attach no class to them. What exists is the Lean check of the
discrete and matrix forms and the audits VI-11 and VI-12, each confirming with no error.

![Figure 29.2](figures/ch29_fig2.svg)

*Figure 29.2. The worked example of Proposition 2, drawn from its numbers. Dashed: the one-standard-deviation contour of the prior covariance with entries 2, 1, 1, 2. Solid: the contour after one measurement of the first coordinate (sensor A, left) or of the second (sensor B, right). Both updated covariances have trace 7/3. The bar under each panel is the standard deviation left to consumer 1, which reads the first coordinate: the square root of 2/3 under sensor A and of 5/3 under sensor B. An illustration, not a measurement.*

## The flip, transferred to sensor schedules

Chapter 8's flip compared two codes with matched reconstruction error. Here the two arms
are sensor schedules. Let $\bar\Sigma$ be the time average of the filter covariance
under a schedule. Two schedules are matched when their $\operatorname{tr}\bar\Sigma$
agree within 10%, and each is aligned to one of two planted consumers with read
operators $P_1$, $P_2$.

In symbols, a schedule $a$ that runs for $T$ steps and leaves the filter covariance $\Sigma_t(a)$ after the updates of step $t$ has

$$
\bar\Sigma(a) \;=\; \frac1T\sum_{t=1}^{T}\Sigma_t(a), \qquad
\frac{\big|\operatorname{tr}\bar\Sigma(a_1)-\operatorname{tr}\bar\Sigma(a_2)\big|}{\max\{\operatorname{tr}\bar\Sigma(a_1),\,\operatorname{tr}\bar\Sigma(a_2)\}} \;\le\; 0.10 , \tag{29.13}
$$

the second expression being the registered matching condition. Schedule $a_i$ picks, at every step, three sensors in turn by the score (29.12) with $P_C=P_i$, updating the covariance after each pick. The two consumers are linear of rank 3, $P_i=L_i^{\top}L_i$, with the rows of $L_1$ and $L_2$ in mutually orthogonal subspaces. Write $\ell_i(a)$ for the mean loss of consumer $i$ under schedule $a$ on the held-out rollouts. The verdict inverts in full in a system when

$$
\ell_1(a_1) \lt \ell_1(a_2) \quad\text{and}\quad \ell_2(a_2) \lt \ell_2(a_1), \tag{29.14}
$$

and the relative gap for consumer 1 is $(\ell_1(a_2)-\ell_1(a_1))/\ell_1(a_2)$, with the same expression for consumer 2. The prediction is that the sign of $\operatorname{tr}(P_i\bar\Sigma(a_1))-\operatorname{tr}(P_i\bar\Sigma(a_2))$ gives the sign of $\ell_i(a_1)-\ell_i(a_2)$.

In all of the matched systems (100%, gate at least 80%) the verdict inverted in full:
each consumer preferred its own schedule. $\operatorname{tr}(P_i\bar\Sigma)$ predicted
the loss ordering in 100% of cells (gate at least 85%), and the mean relative gap
between consumers was 31.8% (gate at least 10%) `[predicted]` (ledger row GO-EC-2,
registration 088, governed seed 20260821, 20 systems, all 6 gates passed). The limits
recorded in the row belong beside those numbers. Only 6 of the 20 systems met the trace
match, and the registered minimum was 6. A second gate, the isotropic-control fraction,
read 0.250 against a ceiling of 0.25. Both gates passed exactly at their bars. The
consumers were planted and orthogonal, the clean case. The first governed invocation
finished its measurement and crashed while writing its result file; the logs were
committed, a dated amendment fixed the serializer only, and the second invocation
reproduced the first line for line.

The six matched systems are listed below from the committed result file (`results/GO88-consumer-flip.json`, field `per_system`; the system number is the position in that list). Losses are means over 24 rollouts.

| System | $\operatorname{tr}\bar\Sigma(a_1)$ | $\operatorname{tr}\bar\Sigma(a_2)$ | $\ell_1(a_1)$ | $\ell_1(a_2)$ | $\ell_2(a_2)$ | $\ell_2(a_1)$ |
|---|---|---|---|---|---|---|
| 3 | 1.925 | 1.762 | 0.585 | 0.760 | 0.538 | 0.733 |
| 8 | 2.288 | 2.468 | 0.773 | 0.984 | 0.623 | 0.810 |
| 11 | 1.762 | 1.685 | 0.532 | 0.762 | 0.513 | 0.725 |
| 12 | 1.800 | 1.759 | 0.467 | 0.756 | 0.231 | 0.463 |
| 14 | 1.642 | 1.567 | 0.314 | 0.401 | 0.343 | 0.526 |
| 15 | 1.375 | 1.326 | 0.393 | 0.607 | 0.160 | 0.306 |

In every row the own-schedule loss is the smaller of its pair, which is (29.14) six times. The twelve relative gaps run from 0.214 to 0.501, and their mean is the reported 0.318. The isotropic control is the schedule that scores sensors with $P_C=I$. It beat the aligned schedule on that schedule's own consumer in 3 of the 12 cells, both cells of system 3 and one of system 11, which is the fraction 0.250 at its ceiling. The isotropic schedule reaches a smaller $\operatorname{tr}\bar\Sigma$ than either aligned schedule in all six systems (1.423 against 1.925 and 1.762 in system 3), so it is not trace-matched to them. The 14 excluded systems had trace gaps between 0.107 and 0.417.

![Figure 29.3](figures/ch29_fig3.svg)

*Figure 29.3. The six trace-matched systems of the sensing flip (ledger row GO-EC-2, predicted), from the table in the text. Each row is one consumer in one system. The filled dot is its mean loss under the schedule aligned to it, and the open dot its loss under the schedule aligned to the other consumer. The filled dot is to the left in all twelve rows. Synthetic systems, planted orthogonal consumers, one governed run.*

## Blind recovery, then scheduling, with the probes charged

Chapter 10 recovers a read operator from the consumer's outputs alone. Here the
recovery is used to make a decision and is charged for. The pipeline is: probe the black
box by finite differences to get $\hat P_C$, score candidate sensors by
$\operatorname{tr}(\hat P_C\Sigma)$, select greedily, and judge on the held-out
consumer. Every probe query is charged against the same budget as the sensors.

The recovery step estimates (29.1) with the identity as output metric, averaged over a declared distribution of probe points. With $n$ probe points $x_i$ drawn from a zero-mean Gaussian whose covariance is the steady-state prior covariance of the plant,

$$
\hat P_C \;=\; \frac1n\sum_{i=1}^{n}\hat J(x_i)^{\top}\hat J(x_i), \qquad
\hat J(x)\,e_j \;=\; \frac{C(x+\varepsilon e_j)-C(x-\varepsilon e_j)}{2\varepsilon}, \tag{29.15}
$$

where $e_j$ is the $j$-th coordinate vector and $\varepsilon=10^{-3}$. Each probe point costs $2d$ queries.

**The probe budget, by hand.** The run used $n=40$ probe points in dimension $d=12$, so the recovery cost $40\times2\times12=960$ queries. The registered price is 0.002 sensor uses per query, so the charge is $0.002\times960=1.92$, rounded up to 2 sensor uses. The charged schedule gives up one of its three sensors at each of two steps, and so runs on 178 of the 180 sensor uses that every other policy has (`results/GO87-blind-scheduling.json`, field `_meta`: 960 queries and 2 charged uses in every system).

The run has two arms. In arm P, the positive control, the consumer is linear of rank 3, so the true operator $L^{\top}L$ is known and a schedule that uses it, the oracle, sets the target. In arm N the consumer is a frozen two-layer network with a planted first layer of rank 4, or a scalar sigmoid threshold, in alternate systems, and the oracle is replaced by a reference that probes with eight times the points and is not charged. The three registered quantities are a pooled capture ratio in arm P, a mean relative improvement in arm N, and an ordering rate:

$$
\text{P1}=\frac{\sum_s\big(\ell_s^{\mathrm{iso}}-\ell_s^{\mathrm{blind}}\big)}{\sum_s\big(\ell_s^{\mathrm{iso}}-\ell_s^{\mathrm{oracle}}\big)}, \qquad
\text{P2}=\frac1{20}\sum_s\frac{\ell_s^{\mathrm{agn}}-\ell_s^{\mathrm{blind}}}{\ell_s^{\mathrm{agn}}}, \tag{29.16}
$$

where $s$ runs over systems, $\ell_s^{\mathrm{iso}}$ is the loss of the schedule that scores with $P_C=I$, and $\ell_s^{\mathrm{agn}}$ is the smaller of that loss and the loss of a greedy log-determinant schedule, the two consumer-agnostic policies. The third quantity, P3, takes the pairs of schedules whose $\operatorname{tr}\bar\Sigma$ agree within 5%, predicts that the blind schedule wins and that the anti-operator schedule loses, and counts the predictions that hold.

On a positive-control arm, where the consumer is analytic and its optimum is known, the
blind pipeline captured 94.6% of the known optimum's gain (gate at least 75%). On
consumers with no closed form (a frozen low-rank network and a smoothed threshold,
`paper/go-ec-3-bridge.tex`) it improved 16.3% over the best consumer-agnostic policy
(gate at least 8%). Among trace-matched pairs the composition carried the ordering in
86.9% of 61 pairs (gate at least 65%) `[predicted]` (ledger row GO-EC-3, registration
087, governed seed 20260819, 20 systems, all 5 gates passed, a single run). Five
calibration pilots preceded the seal and are disclosed as design fixes. The controls: a
shuffled consumer gave $+0.080$, the policy that schedules against the recovered
operator was worst pooled in each arm, and the probe charge itself cost $+0.0030$, a
sensitivity row with no weight in the verdict. The systems are synthetic with planted
consumers.

The pooled mean losses behind those numbers, computed from the `armP` and `armN` fields of the result file as means over the 20 systems, are:

| Policy | Arm P | Arm N |
|---|---|---|
| oracle (arm P) or eight-times reference (arm N), not charged | 0.3394 | 0.0734 |
| blind, charged | 0.3442 | 0.0748 |
| blind, not charged | 0.3394 | 0.0736 |
| isotropic | 0.4288 | 0.0880 |
| log-determinant | 0.4538 | 0.0861 |
| anti-operator, charged | 0.5272 | 0.0975 |
| shuffled consumer, charged | 0.5697 | 0.1078 |
| random | 0.7599 | 0.1442 |

The first gate can be redone from the arm P column by (29.16): $(0.4288-0.3442)/(0.4288-0.3394)=0.0846/0.0894=0.946$. The charge is the difference between the two blind rows, 0.0048 in arm P and 0.0012 in arm N, with mean 0.0030. The shuffled control is the mean over both arms of the shuffled loss minus the isotropic loss, $(0.1409+0.0198)/2=0.080$: an operator probed from a consumer with permuted inputs does worse than no operator. Three qualifications come from the same file. The anti-operator control was registered as worse pooled than the isotropic, log-determinant and blind schedules. It is, and the shuffled and random policies are worse still. The improvement of 16.3% in arm N is a mean of per-system values that range from $-0.295$ to $+0.470$, and it is negative in 4 of the 20 systems (field `P2_per_system`). The per-system capture ratios in arm P range from 0.59 to 1.47 (field `P1_per_system`), which is why the registered quantity is the pooled ratio.

The greedy selection carries no optimality claim. Weighted-trace objectives are not
supermodular in general (Jawaid and Smith, 2015), so the classical $1-1/e$ guarantee
does not transfer. Conditions under which it would are a named target of the paper and
not a result.

This run has the shape of the learn-then-serve problem of Chapter 17: recover, charge
the probing, then serve. It is a measurement in the sensing setting and not the theorem
T1, which concerns codes.

## When to transmit: the trigger must see the signal

A sensor holds the state and decides when to send it to a remote estimator. Let $e$ be
the realized gap between the sensor's state and the remote estimate. The operational
trigger transmits when

$$
e_t^{\top}P_C\,e_t \;\gt\; \tau , \tag{29.17}
$$

with threshold $\tau$ tuned to a transmission budget. Between transmissions the remote estimate coasts, $\hat x_{t+1}=A\hat x_t$, so the gap obeys $e_{t+1}=Ae_t+w_t$. A transmission sends the exact state and resets the gap to zero. The budget is 15 transmissions in 60 steps. For each system and each trigger, $\tau$ is set by bisection on one set of 24 noise draws so that the mean number of transmissions meets the budget, and the trigger is then scored on a second set of 24 draws. The compared weights are the true $P_C$, the probed $\hat P_C$ of (29.15), and the identity, each scaled to unit trace, together with a periodic schedule that transmits at 15 evenly spaced steps.

The first pilot for this experiment produced a registered null finding. A trigger built on the covariance alone, $\operatorname{tr}(P_C\Sigma_t) \gt \tau$,
collapses to a nearly periodic schedule. The covariance recursion does not depend on the
measurements, so at a fixed budget every functional of it fires on a clock, and the
consumer weighting adds nothing. Direction matters to the timing only through the
realized error.

In the setting just described the reason can be written in one line. If the last transmission was $k$ steps ago, the gap is $e=\sum_{j=0}^{k-1}A^{j}w_{(j)}$, where $w_{(j)}$ is the process noise that entered $j+1$ steps back, and its covariance is

$$
\Sigma(k) \;=\; \sum_{j=0}^{k-1}A^{j}\,Q\,(A^{\top})^{j} , \tag{29.18}
$$

which depends on $k$ and on nothing that was measured. Each added term is positive semidefinite, so $\operatorname{tr}(P\,\Sigma(k))$ is nondecreasing in $k$ for every positive semidefinite $P$. A threshold on it is first crossed at one value $k^{\star}$ of $k$, the same after every transmission, and the trigger transmits every $k^{\star}$ steps.

**Worked example (an illustration of (29.18), not a measurement).** Take two dimensions, $A=0.9\,I$, $Q=I$ and a consumer that reads the first coordinate, $P=\begin{pmatrix}1&0\\0&0\end{pmatrix}$. Then $\operatorname{tr}(P\Sigma(k))=\sum_{j=0}^{k-1}0.81^{j}$, which is 1, 1.81, 2.4661 and 2.9975 for $k=1,2,3,4$. With $\tau=2$ the covariance trigger fires at $k=3$ after every transmission: a period of three steps, or 20 transmissions in 60 steps. The isotropic functional $\operatorname{tr}\Sigma(k)$ is twice as large at every $k$ and crosses $\tau=4$ at the same $k=3$, so at the same budget the two triggers are the same clock. The realized quantity $e^{\top}Pe$ is random with mean $\operatorname{tr}(P\Sigma(k))$. It crosses the threshold early on a path where the first coordinate has drifted far and late on a path where it has not. The left panel of Figure 29.4 draws the clock.

With the signal-aware form, the trigger beat periodic and isotropic triggers by 20.0%
in arm P and 33.3% in arm N in mean relative consumer loss, at matched realized
transmission budgets (gate at least 10% in both arms). A trigger built on the blindly
recovered $\hat P_C$, with probes charged, captured 86.9% of the advantage of the true
operator (gate at least 75%) `[predicted]` (ledger row GO-EC-4, registration 089,
governed seed 20260822, 20 systems, all 6 gates passed, three disclosed pilots). The
setting is an idealized smart sensor that transmits the exact state. Noisy links are not
covered. The analytic ancestor is the value-of-information trigger of Soleymani, Baras
and Hirche, which is provably optimal in the LQG case.

The isotropic trigger in this comparison is itself signal-aware: it fires on $e^{\top}e$. The registered improvement is, per system, the loss of the best of the periodic and isotropic triggers minus the loss of the true-operator trigger, divided by the former, averaged over the 20 systems of an arm. Arm P has the linear consumer and arm N the network and threshold consumers, as in the previous section. The pooled mean losses and mean realized transmissions, from the `armP` and `armN` fields of `results/GO89-operational-trigger.json`, are:

| Trigger | Arm P loss | Arm P transmissions | Arm N loss | Arm N transmissions |
|---|---|---|---|---|
| true operator | 0.2256 | 14.95 | 0.0464 | 14.96 |
| blind operator, charged | 0.2459 | 14.03 | 0.0512 | 13.97 |
| isotropic, signal-aware | 0.2801 | 15.11 | 0.0673 | 14.91 |
| periodic | 0.3810 | 15.00 | 0.0826 | 15.00 |

The probe charge for the blind trigger is one transmission: 960 queries at 0.002 sensor uses each, divided by the 3 sensors of an update, is 0.64, rounded up to 1, so its target is 14. The capture ratio can be redone from the arm P column: $(0.3810-0.2459)/(0.3810-0.2256)=0.1351/0.1554=0.869$. In both arms the periodic schedule is the worst of the four, and the signal-aware isotropic trigger is between it and the operator triggers. The shuffled-consumer control read $+0.048$ against the isotropic trigger.

![Figure 29.4](figures/ch29_fig4.svg)

*Figure 29.4. Left: the worked example of equation (29.18). The consumer-weighted covariance of the gap follows the same curve after every transmission, so a threshold on it (dashed, at 2) is crossed every three steps whatever was measured. Right: the pooled mean consumer loss of four triggers in the two arms of ledger row GO-EC-4 (predicted), from the table in the text, each divided by the loss of the periodic schedule in its arm. Synthetic systems, exact-state transmission, one governed run.*

## A simulated free-space optical link

The consumer here is a physics-based model of a free-space optical link: a Gaussian
far-field pattern and a fiber rolloff, over a hidden map from state to physical
quantities, queried as a black box. Its endpoints are close to thresholds, where a local
Hessian is degenerate, so the operator probed is the belief-averaged one,

$$
\bar P_C(b) \;=\; \mathbb{E}_{X\sim b}\big[J_C(X)^{\top}G(C(X))\,J_C(X)\big], \tag{29.19}
$$

with $b$ the filter's belief, in a smoothed finite-perturbation form.

The model in the harness (`python/ec5_fso_consumer.py`) is this. A hidden orthonormal matrix $R$ turns a state-space vector $v$ into physical coordinates $p=Rv$. Two of them are attitude angles and two are transverse positions, and they combine into a pointing offset $\theta(v)$ with hidden gains $k_1,\dots,k_4$; the other eight coordinates are not read. The coupling efficiency and the endpoint are

$$
\eta(v) \;=\; \exp\!\big(-\theta(v)^2/\theta_0^2\big), \qquad
\theta(v)=\sqrt{(k_1p_0+k_3p_3)^2+(k_2p_1+k_4p_4)^2}, \qquad
\text{loss}=1-\eta(x-\hat x), \tag{29.20}
$$

with $\theta_0$ set per system to the root-mean-square offset under the prior, so that a typical state sits where the coupling is $e^{-1}=0.368$. The scheduler may query only $\eta$ at states of its choosing. The loss is the coupling lost when the terminal points with the estimate. The probe replaces the small step of (29.15) with a step of half a prior standard deviation in each coordinate,

$$
\hat J(x)\,e_j \;=\; \frac{\eta(x+\tfrac12\sigma_je_j)-\eta(x-\tfrac12\sigma_je_j)}{\sigma_j}, \qquad \sigma_j=\sqrt{\Sigma_{jj}} , \tag{29.21}
$$

and averages $\hat J^{\top}\hat J$ over 40 points drawn from the prior, which is a sampled form of (29.19) with secant slopes in place of derivatives. The cost is again 960 queries and 2 sensor uses.

$\operatorname{tr}(\bar P_C\bar\Sigma)$ predicted the ordering of physical coupling loss
between trace-matched schedules, before the loss was measured, in 94.1% of 17 pairs
(gate at least 80%). The probe-charged aligned schedule beat the best consumer-agnostic
policy by 12.5% in mean coupling loss (gate at least 4%). The blind operator captured
89.8% of a reference that used eight times the probes (gate at least 70%) `[predicted]`
(ledger row GO-EC-5, registration PREREG-EC5-001, governed seed 20260824, 20 systems,
all 6 gates passed, three disclosed pilots). The consumer is simulated, and a real
link needs its own seal. During the pilots the anti-operator control was respecified to
its pooled form.

The first number is a prediction in the strict sense. The covariance path of each schedule is deterministic, so $\operatorname{tr}(\bar P_C\bar\Sigma)$ is available for the aligned, isotropic and log-determinant schedules before any loss is simulated. Among the pairs of those schedules whose traces agree within 10%, the schedule with the smaller composition had the smaller coupling loss in 16 of 17. The pooled mean coupling losses (`results/EC5-fso-consumer.json`, field `per_system`) were 0.1579 for the charged aligned schedule, 0.1553 for the eight-times reference, 0.1808 for the isotropic schedule and 0.1965 for the log-determinant schedule, and the capture ratio is $(0.1808-0.1579)/(0.1808-0.1553)=0.0229/0.0255=0.90$. Outage, the fraction of steps with coupling below 0.1, was lower under the aligned schedule by 0.0004 against the best agnostic policy (field `outage_gain`), a secondary number with no gate.

The registration also seals a narrowed statement of prior art. Deriving sensor
requirements from the link is established as a static flow-down of a pointing budget
(JPL IPN 42-161); probing the coupling surface by nutation or stochastic parallel
gradient descent is established for the fine-steering control loop; and scheduling by
covariance exists without an optical application (Al Ahdab and co-authors). The looser
claim, that nobody derives estimator requirements from the link, is conceded false.

## The tax for serving two consumers

Chapter 26 prices one description that serves two read operators. The corresponding
question here is one sensor budget serving two consumers. The measured quantity is the
egalitarian tax: on the worse-off of the two consumers, the loss under the best shared
schedule divided by the loss each consumer would get from a schedule of its own. The
pairs were planted with their read subspaces at a controlled principal angle.

Write $W(a)=\max\{\ell_1(a),\ell_2(a)\}$ for the loss of the worse-served consumer under schedule $a$. Two shared schedules are tried: the joint schedule $a_J$ scores sensors by (29.12) with the average operator $(P_1+P_2)/2$, and the split schedule $a_S$ alternates between $P_1$ and $P_2$ from step to step. The dedicated schedules $a_1$ and $a_2$ give the whole budget to one consumer. The tax at angle $\varphi$ is

$$
\operatorname{tax}(\varphi) \;=\; \frac{\min\{W(a_J),\,W(a_S)\}}{\max\{\ell_1(a_1),\,\ell_2(a_2)\}} , \tag{29.22}
$$

averaged over the 20 systems. The denominator cannot be attained for both consumers at once, since it gives each of them the whole budget. The pair is built from two orthonormal 3-frames $B_1$ and $B'$ that are orthogonal to each other: consumer 1 reads $B_1$, consumer 2 reads $B_2=\cos\varphi\,B_1+\sin\varphi\,B'$, and both use the same three weights within their subspaces, so that all three principal angles equal $\varphi$ and the angle is the only difference between the consumers.

**Worked example (an illustration of (29.22), not a measurement).** Return to the prior $\Sigma^{-}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ with consumers reading the first and second coordinate, an angle of 90°, and allow a single measurement with $r=1$. A consumer served alone takes its own sensor and is left with $2/3$, so the denominator of (29.22) is $2/3$. If the one shared measurement is sensor A or sensor B, the worse-served consumer is left with $5/3$. A third sensor along the diagonal, $h=(1,1)/\sqrt2$, has $h^{\top}\Sigma^{-}h=3$ and $s=4$, and by (29.9) it leaves $\Sigma^{+}=\begin{pmatrix}7/8&-1/8\\-1/8&7/8\end{pmatrix}$, so each consumer is left with $7/8$. Among these three sensors the best shared choice has $W=7/8$, and the tax is $(7/8)/(2/3)=21/16=1.31$. If the two consumers read the same coordinate, the shared choice is the dedicated one and the tax is 1.

The ratio was 1.000, 1.037, 1.123 and 1.149 at 0°, 30°, 60° and 90°. Sharing was free
when the geometries coincided (gate at most 1.05 at 0°), the rise was monotone (gate at
least 0.05), and the tax at orthogonality was 14.9% (gate at least 1.05 at 90°).
Consumer-aware sharing beat consumer-agnostic sharing by 12.5% pooled on the worse of
the two (gate at least 5%) `[predicted]` (ledger row GO-EC-6, registration
PREREG-EC6-001, governed seed 20260826, all 6 gates passed, two disclosed pilots).

The two-observer coding theorem motivated the design and was not imported as a result.
One
further observation in the row is `[exploratory]`, reported and not claimed: scalarized
joint scheduling did better than time-sharing in 72 of 80 cells at this budget. Nothing
in this chapter rests on it.

The four ratios are means, and the committed per-system values (`results/EC6-multiconsumer.json`, field `per_system`) spread around them. At 0° every system has ratio exactly 1, since the two consumers are then the same consumer. At 30° the per-system ratio runs from 0.88 to 1.28 and is below 1 in 9 of the 20 systems; at 60° it runs from 0.97 to 1.30 with 2 below 1, and at 90° from 0.90 to 1.36 with 3 below 1. A ratio below 1 means a shared greedy schedule served the worse-off consumer better than that consumer's own dedicated greedy schedule. That can happen because greedy selection is not optimal, so the denominator of (29.22) is a greedy stand-in for the best dedicated schedule. The pooled comparison with consumer-agnostic sharing is the mean over all 80 cells of $(W(\text{iso})-W(\text{shared}))/W(\text{iso})$, which is the reported 12.5%; the shared schedule was the better of the two in 85% of cells (field `M4_frac`, reported and not gated).

![Figure 29.5](figures/ch29_fig5.svg)

*Figure 29.5. The measured tax for serving two consumers with one sensor schedule, against the principal angle between their read operators (ledger row GO-EC-6, predicted). The ratio is equation (29.22), averaged over 20 systems. It is 1.000 when the two geometries coincide and 1.149 when they are orthogonal. The dotted line at 1.05 is the registered bar, a ceiling at 0 degrees and a floor at 90 degrees. Synthetic systems and planted consumers, one governed run.*

## Closed loop at matched control effort

Near a set point, $P_C$ is a candidate state penalty for an LQG controller. The test
compares a penalty derived from the consumer with an isotropic one, on the consumer's
endpoint, with both arms spending the same control effort.

The plant now has an input, $x_{t+1}=Ax_t+Bu_t+w_t$ with four actuators, and the controller applies $u_t=-K\hat x_t$ to the Kalman estimate. The gain $K$ is the stationary linear-quadratic gain for the cost

$$
\sum_t\big(x_t^{\top}Q_c\,x_t+\rho\,u_t^{\top}u_t\big), \tag{29.23}
$$

with state penalty $Q_c$ and effort weight $\rho$. The arms differ only in $Q_c$: the true $P_C$ of a linear rank-3 consumer (the oracle), the probed $\hat P_C$ with its probes charged, the identity, and the best of five diagonal penalties (the identity and four random diagonals) chosen on the endpoint. The oracle and blind penalties have $10^{-3}I$ added. Sensing is the same isotropic greedy schedule in every arm. The endpoint is the consumer's loss $\lVert Lx_t\rVert^2$ about the set point at the origin, averaged over time. A larger $\rho$ buys less control effort $\lVert u_t\rVert^2$, so a comparison between penalties means nothing unless the arms spend the same effort. The oracle at $\rho=1$ sets the target, and $\rho$ is tuned in every other arm to meet it.

This result passed on its third seal, and the two failures come first. The first seal
(PREREG-EC7-001, seed 20260828) failed its effort-matching integrity gate, in a way
common to all arms. The second (PREREG-EC7-002, seed 20260830) failed its cross-arm
spread gate, and that failure differed between arms: the paper reports the isotropic
arms undershooting effort by about 35% in one system, a contaminated comparison.
In both, $\rho$ had been tuned by bisection on simulated rollouts, 3 noise draws per system in the first seal and 8 in the second, and the effort measured on the held-out draws did not stay where the tuning had put it. The lineage section of PREREG-EC7-003 records the first failure as held-out effort more than 30% from its target in 2 of 20 systems, all four arms drifting together, and the second as a cross-arm spread of 0.322 against a band of 0.15 in 1 of 20 systems (`results/EC7B-closedloop.json`, field `spread_max`). The
prediction bars were inherited unchanged, and the predictions passed numerically in all
three runs (the first gate read 0.083, 0.094 and 0.084), but no comparison was claimed
from the first two. The row keeps them as context and never as evidence.

The third seal replaced matching by simulation with an analytic instrument. The Kalman
recursion does not depend on the control, so expected effort follows from propagating
the joint second moments of $(x,\hat x)$. Stack the two as $z=(x,\hat x)$ and let $\Pi_t=\mathbb{E}[z_tz_t^{\top}]$, starting from $\Pi_0=\operatorname{diag}(S_0,0)$ with $S_0$ the prior covariance. One time step and one scalar measurement update, with Kalman gain vector $k$, sensor row $h$ and noise variance $r$, act as

$$
\begin{aligned}
\Pi \;&\leftarrow\; F\,\Pi\,F^{\top}+\begin{pmatrix}Q&0\\0&0\end{pmatrix}, &\quad F&=\begin{pmatrix}A&-BK\\0&A-BK\end{pmatrix}, \\
\Pi \;&\leftarrow\; M\,\Pi\,M^{\top}+\begin{pmatrix}0&0\\0&r\,kk^{\top}\end{pmatrix}, &\quad M&=\begin{pmatrix}I&0\\kh^{\top}&I-kh^{\top}\end{pmatrix}.
\end{aligned} \tag{29.24}
$$

The first map is the dynamics of the pair under $u=-K\hat x$. The second is the update $\hat x\leftarrow\hat x+k\,(h^{\top}x+v-h^{\top}\hat x)$. The schedule of sensors and the gains $k$ come from the covariance recursion alone, so they are computed once per system and are the same for every $K$. With $\Xi_t$ the lower-right block of $\Pi_t$, the second moment of the estimate, the expected effort over a horizon of $T$ steps is

$$
\frac1T\sum_{t=0}^{T-1}\mathbb{E}\lVert u_t\rVert^2 \;=\; \frac1T\sum_{t=0}^{T-1}\operatorname{tr}\big(K\,\Xi_t\,K^{\top}\big), \tag{29.25}
$$

and $\rho$ is bisected until (29.25) meets the target. No noise draw enters the matching. With effort matched to a residual of
$10^{-5}$, the consumer-derived penalty beat the isotropic penalty by 8.4% on the
consumer endpoint (gate at least 4%). The probe-charged blind penalty captured 99.5% of
the oracle's advantage (gate at least 60%). The full operator beat the best diagonal
penalty tuned on the endpoint by 7.7% (gate above 0). Every loop was stable and bounded
`[predicted]` (ledger row GO-EC-7, registration PREREG-EC7-003, governed seed 20260901,
20 systems, all 8 gates passed, held-out spread 0.0407 against a band of 0.10).

The pooled means in `results/EC7C-closedloop.json` (field `per_system`) show what the matching did. The endpoint loss was 0.8822 for the oracle penalty, 0.8826 for the blind penalty, 0.9710 for the isotropic penalty and 0.9635 for the best diagonal. The effort computed by (29.25) was 0.1428 in all four arms, and the effort measured on the held-out rollouts was 0.1420, 0.1421, 0.1418 and 0.1420. To reach that common effort the isotropic arm needed a mean effort weight of $\rho=8.8$ against the oracle's 1. The capture ratio is pooled, $(0.9710-0.8826)/(0.9710-0.8822)=0.0884/0.0888=0.995$, and the 8.4% and 7.7% are means of per-system relative differences. The largest closed-loop spectral radius over all systems and arms was 0.92. In the two failed runs the blind capture read 1.037 and 1.026 and the third gate 0.077 and 0.086; like the first gate, they are context.

The instrument was checked after the run by the fresh-context audit VI-13. A derivation
in the different coordinates $(x,\,x-\hat x)$ agreed to $8.2\times10^{-16}$ relative on
18 configurations, and a net of 900,000 rollouts bounded any bias below about 0.03%.
The audit's first batch showed a marginal tilt (pooled $z=-2.01$), which it did not
dismiss; the larger net gave pooled $z=-0.74$.

![Figure 29.6](figures/ch29_fig6.svg)

*Figure 29.6. The three sealed runs of the closed-loop experiment (ledger row GO-EC-7). Top: the first prediction gate read 0.083, 0.094 and 0.084 against an unchanged bar of 0.04. Bottom: the effort-matching integrity gate. The first run failed (held-out effort more than 30% from target in 2 of 20 systems), the second failed (cross-arm spread 0.322 against a band of 0.15), and the third, with the analytic instrument of equation (29.25), passed (spread 0.0407 against a band of 0.10). Only the third run supports a claim, at class predicted.*

## What is still open

- **Hardware.** The optical link is simulated (GO-EC-5), and no result here has a
  physical endpoint. Status: open, needs its own seal.
- **Replication.** Status: every row `[predicted]` from one governed run, none
  replicated.
- **A guarantee for greedy selection.** Status: named target, no result.
- **The recursive tilted filter.** VI-11 left only the filtering form open. A note
  (`paper/TILTED-FILTER-NOTE.md`) derives that, for linear-Gaussian dynamics and an
  affine $P_s(x)$, the tilted estimate is a static map of the Kalman mean and
  covariance (equation (29.8) above), checked numerically on 20 instances. Status: `[exploratory]`, not sealed,
  not independently audited, not in the paper. `claims/FRONTIER.md` lists the
  non-Gaussian case as open.
- **Noisy links and staleness.** GO-EC-4 assumes exact-state transmission. The paper
  reports three further sealed runs on staleness, and the audits VI-14 and VI-15
  confirmed their closed forms and their comparison with no error. VI-14 also found that
  one DR-1 gate could not fail (what it tested holds for every system in the class) and
  that one DR-2 gate was worded so that a misreading would have failed the run; a
  clarifying amendment records the sealed reading. I found no claim row
  for them in this ledger section, so they carry no class here.
- **More than two consumers, unequal priorities, layered descriptions.** Status: open.
- **Overlapping consumers in the flip.** GO-EC-2 used orthogonal consumers. Status:
  open.
- **A class for the two propositions.** Status: Lean-checked in discrete and matrix
  forms, audited (VI-11, VI-12), no claim row.

## Sources

- `paper/ot-estimation-control.tex`, with `paper/go-ec-3-bridge.tex`, `paper/PRIOR-ART-SWEEP-estimation-control.md` and `paper/TILTED-FILTER-NOTE.md`.
- `claims/LEDGER.md`, rows GO-EC-2 to GO-EC-7 and verification entries VI-11 to VI-15; `lean/README.md`.
- The campaign repository `observation-theory-campaigns`: the registrations under `experiments/`, the harnesses under `python/` and the result files under `results/` that the text names. Pooled means, per-system ranges and the six-system table were computed from the per-system fields of the result files.
