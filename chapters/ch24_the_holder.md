# Chapter 24 — The Holder: Rate, Leakage, and Distortion

Chapter 7 priced one consumer and summarized four papers written for the *IEEE
Transactions on Information Theory*, the rate-leakage-distortion (RLD) series, in
which a second party holds the description and learns from it without decoding it.
This chapter states the series' definitions and theorems as numbered equations, gives
the argument behind each main result, works four examples by hand, and reports what
the papers' numerical checks recorded, the failed ones included.

**Class of everything below.** Every result in this chapter is `[exploratory]`
(ledger rows RLD-I to RLD-IV.4). The ledger gives the reason: each row has a written
proof and fresh-context model audits (verification incidents VI-16 to VI-21, later
VI-26, VI-27 and VI-29), and the ledger records the author's statement of 2026-11-18
that the author has read all the proofs of the four papers. No row has a sealed
registration. The numerical checks had their criteria fixed in the scripts before
they ran but were not sealed, so they cannot carry a row at `[predicted]` or
`[demonstrated]`, and `[proved]` also needs a constants and slack table, which the
papers do not yet have. Promotion is to `[proved]` once such a table is attached to a
row's theorem, or to `[predicted]` once a registration seals a numerical consequence
before it is run.

**Status of the papers.** In this chapter Papers I to IV are the four papers of the RLD
series (ledger rows RLD-I to RLD-IV), not the program's Papers I to V that the other
chapters cite (Paper I is there the angular observer, Paper III the consumer-relative
rate–distortion paper of Chapter 7). Paper I (`paper/tit-rate-leakage`) is recorded as submitted
and under review. Paper II (`paper/tit-stationary`) was submitted on 2026-11-18 as
manuscript IT-26-1961 (its `README.md`). Papers III (`paper/tit-beyond-stationary`)
and IV (`paper/tit-unstable-ergodic`) are drafts, not submitted (their `README.md`
files).

**The worked examples.** The four worked examples are arithmetic on the formulas,
illustrations of the definitions. They are not measurements and carry no ledger row.

## The setting: three parties and two costs

An encoder observes independent copies of a Gaussian vector $X\in\mathbb{R}^p$ with
covariance $\Sigma\succ0$. A decoder receives a message $M$ and reproduces a linear
part $Y=FX$ under a weighted quadratic distortion,

$$
\mathbb{E}\big[(Y-\hat Y)^{\mathsf T}W(Y-\hat Y)\big]\le D,\qquad
Q:=F^{\mathsf T}WF\succeq0,\qquad D_{\max}:=\operatorname{tr}(Q\Sigma). \tag{24.1}
$$

Here $F$ has full row rank and selects what the decoder wants, $W\succ0$ weighs the
errors, and $D_{\max}$ is the distortion of reproducing zero. The matrix $Q$ is the
series' fixed weight. The third party, the **holder**, has the message and
its own observation

$$
S=HX+U,\qquad U\sim\mathcal N(0,\Sigma_U),\ \Sigma_U\succ0,\qquad
J:=H^{\mathsf T}\Sigma_U^{-1}H,\qquad \Sigma_{X\mid S}=(\Sigma^{-1}+J)^{-1}, \tag{24.2}
$$

and reconstructs nothing. The matrix $J$ is the information that $S$ carries about
$X$, and $\Sigma_{X\mid S}$ is the covariance of $X$ that remains once $S$ is known.
The decoder has no side information, so this is not the arrangement of Wyner and Ziv.
A code of blocklength $n$ has rate $R_n=\tfrac1n\log\lvert\mathcal M_n\rvert$, where
$\mathcal M_n$ is the set of messages, and leakage

$$
L_n=\tfrac1nH(M\mid S^n)=\tfrac1nI(X^n;M\mid S^n), \tag{24.3}
$$

whose single-letter form is the conditional information $I(X;\hat X\mid S)$ of a
description $\hat X$ formed without $S$. Logarithms are to base two, so both costs
are in bits per source symbol.

**The leakage coordinate is not new.** Conditional leakage is the quantity of secure
source coding. Paper I attributes the single-letter region of rate, distortion and
equivocation to Villard and Piantanida (2013, their Theorem 3), and the minimum
leakage for vector Gaussian sources at unconstrained rate, under a matrix distortion
on the whole source, to Ekrem and Ulukus (2013), who left the joint region open. Xu,
Chen, Chen and Jin later characterized the rate-distortion-equivocation function as
a matrix program. The leakage endpoint is Steinberg's common-reconstruction
functional. Paper I states as its contribution the *structure* of the region under a
trace-type distortion on part of the source.

Gaussian descriptions exhaust the region and are indexed by their error covariance
$\Delta$, the covariance of the error of the best estimate of $X$ from the
description, with $0\prec\Delta\preceq\Sigma$ and $\operatorname{tr}(Q\Delta)\le D$:

$$
r(\Delta)=\tfrac12\log\frac{\det\Sigma}{\det\Delta},\qquad
\ell(\Delta)=\tfrac12\log\frac{\det\Sigma_{X\mid S}}{\det(\Delta^{-1}+J)^{-1}} . \tag{24.4}
$$

The matrix $(\Delta^{-1}+J)^{-1}$ is the error covariance of the holder, who has the
description and $S$ together. Paper I's coding theorem (its Theorem 3) states that for
$0\lt D\lt D_{\max}$ the closure $\mathcal R(D)$ of the set of achievable pairs is

$$
\mathcal R(D)=\bigcup_{\Delta\in\mathcal P(D)}\big\{(R,L):\ R\ge r(\Delta),\ L\ge\ell(\Delta)\big\},\qquad
\mathcal P(D)=\big\{\Delta:\ 0\prec\Delta\preceq\Sigma,\ \operatorname{tr}(Q\Delta)\le D\big\}, \tag{24.5}
$$

the union of the quadrants above $(r(\Delta),\ell(\Delta))$ `[exploratory]` (ledger
row RLD-I; no registration).

**The argument.** The proof has three parts. The first is a Gaussian exhaustion lemma
(Paper I's Lemma 1). Take any description $\hat Y$ with finite second moments, let
$\Delta$ and $\Delta_{\mathrm h}$ be the error covariances of the best affine
estimates of $X$ from $\hat Y$ and from $(\hat Y,S)$, and suppose the residual of
$\hat Y$ after regression on $X$ is uncorrelated with $S$ and has a nonsingular
covariance. Then

$$
I(X;\hat Y)\ \ge\ \tfrac12\log\frac{\det\Sigma}{\det\Delta},\qquad
I(X;\hat Y\mid S)\ \ge\ \tfrac12\log\frac{\det\Sigma_{X\mid S}}{\det\Delta_{\mathrm h}}, \tag{24.6}
$$

and the jointly Gaussian description with the same second moments meets both with
equality. The second part (its Proposition 2) uses (24.6) to replace every admissible
description by a Gaussian one that costs no more and whose error covariance $\Delta$
lies in $\mathcal P(D)$, and shows conversely that the description $GX+N$ with
$G^{\mathsf T}G=\Delta^{-1}-\Sigma^{-1}$ and unit Gaussian noise $N$ attains any
$\Delta\in\mathcal P(D)$. The third part is operational: the discrete core is the
region of Villard and Piantanida without decoder side information, and the Gaussian
extension quantizes and passes to the limit.

The audit VI-27 (fresh-context
agent, 2026-11-20) found no false step and one gap: the achievability rested on a
paraphrase of the Villard-Piantanida theorem, which was checked against the source
the same day and matched. The audit records that no harness netted this theorem.
VI-29 records that a harness for Lemma 1 and for the identity of Proposition 2 was
written afterwards and added to the re-run tier of continuous integration (CI).

Under a *matrix* distortion on the whole source one description minimizes both costs,
as the bounds of Ekrem and Ulukus imply. Paper I states this in its notation as
Proposition 4: if the decoder must reproduce all of $X$ with error matrix at most
$\Lambda$ in the Loewner order, with $0\prec\Lambda\preceq\Sigma$, then

$$
\mathcal R_{\Lambda}=\big\{(R,L):\ R\ge r(\Lambda),\ L\ge\ell(\Lambda)\big\}, \tag{24.7}
$$

a single quadrant, because both $r$ and $\ell$ decrease when $\Delta$ increases in
the Loewner order and the feasible set $\{0\prec\Delta\preceq\Lambda\}$ has a largest
element. A trace constraint has no largest feasible element. It leaves the encoder a
choice among error covariances, and that choice is the trade-off.

![Figure 24.1](figures/ch24_fig1.svg)

*Figure 24.1. The three parties of the rate-leakage-distortion series. The encoder sees the source and writes a message. The decoder has the message only and must reproduce a linear part of the source within distortion D. The holder has the message and its own noisy observation S of the source, and reconstructs nothing. The rate counts the message. The leakage counts what the message tells the holder beyond S.*

## Paper I: reverse water-filling on a tilted weight

Both costs are strictly convex in $\Delta$ (Paper I's Theorem 5), so each frontier
point is the unique minimizer of

$$
\min\big\{\alpha\,r(\Delta)+(1-\alpha)\,\ell(\Delta):\ \Delta\in\mathcal P(D)\big\} \tag{24.8}
$$

for a weight $\alpha\in[0,1]$: only the rate counts at $\alpha=1$, only the leakage at
$\alpha=0$. The rate is convex as $-\log\det$ is. For the leakage, the holder's error
covariance $(\Delta^{-1}+J)^{-1}$ is the error of the best linear estimate of a
vector with covariance $\Delta$ from a noisy linear image of it. For a fixed
estimator gain that error is affine in $\Delta$, and the best gain gives the smallest
error, so the holder's error covariance is a pointwise minimum of affine maps and is
matrix-concave. Composing with $-\log\det$, which is convex and decreasing in the
Loewner order, gives convexity. The same theorem concludes that the minimizer of
(24.8) is unique, that the distortion constraint is active at it, and that the
minimizers over $\alpha$ trace the frontier of $\mathcal R(D)$.

The characterization rests on the identity

$$
\ell=r-I(\hat Y;S), \tag{24.9}
$$

which holds because the description is formed without $S$. Whiten by the
source,

$$
E=\Sigma^{-1/2}\Delta\Sigma^{-1/2},\qquad
\tilde Q=\Sigma^{1/2}Q\Sigma^{1/2},\qquad \tilde H=H\Sigma^{1/2},\qquad
\Phi(A)=\sum_i\min\{1,1/\lambda_i\}\,e_ie_i^{\mathsf T}, \tag{24.10}
$$

where $(\lambda_i,e_i)$ are the eigenpairs of a symmetric $A\succeq0$. The map $\Phi$
is reverse water-filling at level one: an eigenvalue of $A$ above one is inverted, and
an eigenvalue at or below one is replaced by one. In the whitened coordinate
$E\preceq I$, the distortion is $\operatorname{tr}(\tilde QE)$, and $E=I$ means that
nothing is described. (The paper writes $T$ for the source and $X$ for the whitened
error covariance.)

**Theorem (paper I, Theorem 7).** For $\alpha\in[0,1]$ and $0\lt D\lt D_{\max}$, the
frontier point of weight $\alpha$ is the unique $E$ with
$\operatorname{tr}(\tilde QE)=D$ and

$$
E=\Phi\big(\tilde A(E)\big),\qquad
\tilde A(E)=2\nu\,\tilde Q+(1-\alpha)\,\tilde H^{\mathsf T}\big(\tilde HE\tilde H^{\mathsf T}+\Sigma_U\big)^{-1}\tilde H, \tag{24.11}
$$

for some $\nu\gt 0$ `[exploratory]` (ledger row RLD-I; no registration). The second term
is the tilt: the information the holder's observation adds to the description. It is
evaluated at the solution, so the statement is a fixed point and not a closed form.
At $\alpha=1$ the tilt vanishes and the theorem is classical reverse water-filling on
$\tilde Q$.

**The argument.** In the whitened coordinate the objective of (24.8) is, up to a
constant, $-\tfrac12\ln\det E+\tfrac{1-\alpha}2\ln\det(\tilde HE\tilde H^{\mathsf T}+\Sigma_U)$,
by (24.9). The program is convex with a strictly feasible point, so $E$ is the
minimizer exactly when there are multipliers $\nu\ge0$ for the distortion and
$\Theta\succeq0$ for the cap $E\preceq I$ with

$$
E^{-1}=\tilde A(E)+2\Theta,\qquad \Theta\,(I-E)=0,\qquad \nu\,\big(\operatorname{tr}(\tilde QE)-D\big)=0. \tag{24.12}
$$

Let $\mathcal N$ be the null space of $I-E$, the directions that are not described.
The range of $\Theta$ lies in $\mathcal N$, so (24.12) makes $\mathcal N$ and its
orthogonal complement invariant under $\tilde A$. On $\mathcal N$ the first relation
reads $\tilde A=I-2\Theta\preceq I$ with $E=I$. On the complement $\Theta=0$, so
$E^{-1}=\tilde A$, and $E\preceq I$ forces $\tilde A\succeq I$. Together these say
$E=\Phi(\tilde A)$. The converse constructs $\Theta$ from the eigenvalues of
$\tilde A$ below one. Finally $\nu=0$ is impossible: without the distortion
constraint the minimizer is $E=I$, whose distortion is $D_{\max}\gt D$.

Paper I's Corollary 8 reads (24.11) as ordinary rate–distortion theory for an
augmented weight: the frontier point of weight
$\alpha\lt 1$ is the rate–distortion optimal error covariance, at its own distortion,
for

$$
Q'=Q+\varkappa\,H^{\mathsf T}\big(H\Delta H^{\mathsf T}+\Sigma_U\big)^{-1}H,\qquad \varkappa=\frac{1-\alpha}{2\nu}, \tag{24.13}
$$

that is, for a decoder that must also reproduce the holder's noiseless view $HX$. The
least-leaking description at a given rate is the one a rate–distortion encoder would
produce if it also had to describe what the holder sees. The weight $Q'$ depends on
the solution, so the paper calls this an equivalence of single-letter solutions and
not a construction.

When $\tilde Q$ and $\tilde J=\Sigma^{1/2}J\Sigma^{1/2}$ commute, the fixed point is
explicit (Paper I's Theorem 13). In a common eigenbasis with eigenvalues $q_i$ and
$j_i$, the frontier point is diagonal with entries $x_i=\min\{1,\xi_i\}$, where
$\xi_i$ is the positive root of

$$
\theta q_ij_i\,x^2+(\theta q_i-\alpha j_i)\,x-1=0,\qquad
R=\sum_i\tfrac12\log\frac1{x_i},\qquad L=\sum_i\tfrac12\log\frac{1+j_ix_i}{x_i(1+j_i)}, \tag{24.14}
$$

$x_i=1$ where $q_i=0$, and $\theta\gt 0$ is the one level with $\sum_iq_ix_i=D$. The
level $\theta$ is $2\nu$ of (24.11).

VI-27 found no false step here and records the theorem as netted by independent
programs, and the check scripts as exiting with status zero on failure. The Lean
build record `lean-tilted-complete-2026-10-07.txt` states a `sorry` count of zero
and that the listed theorems, among them `tilted_waterfilling_complete`, depend only
on the three standard axioms. It does not say what those theorems assert, and I
report no more than that.

## A worked example: two coordinates, one seen by the holder

Take $p=2$, $\Sigma=I$, $F=I$ and $W=I$, so $Q=I$ and $D_{\max}=2$. The holder
observes the second coordinate, $H=(0\ \ 1)$, in noise of variance $\Sigma_U=1/3$, so
$J=\operatorname{diag}(0,3)$ and $\Sigma_{X\mid S}=\operatorname{diag}(1,\tfrac14)$.
The budget is $D=1$. Everything commutes, so the error covariance is
$\Delta=\operatorname{diag}(x_1,x_2)$ with $x_1+x_2=1$, and by (24.4)

$$
r=\tfrac12\log\frac1{x_1x_2},\qquad
\ell=\tfrac12\log\frac1{x_1}+\tfrac12\log\frac{1+3x_2}{4x_2}. \tag{24.15}
$$

*Rate only, $\alpha=1$.* The tilt in (24.11) vanishes, $\tilde A=2\nu I$, and
$E=\Phi(\tilde A)=I/(2\nu)$. The budget $x_1+x_2=1$ gives $2\nu=2$ and
$x_1=x_2=\tfrac12$. Then $r=\tfrac12\log4=1$ bit and
$\ell=\tfrac12\log2+\tfrac12\log\tfrac{2.5}{2}=0.5+0.161=0.661$ bits.

*Leakage only, $\alpha=0$.* The tilt is
$\tilde H^{\mathsf T}(\tilde HE\tilde H^{\mathsf T}+\Sigma_U)^{-1}\tilde H=\operatorname{diag}\big(0,\,1/(x_2+\tfrac13)\big)$,
so (24.11) reads $1/x_1=2\nu$ and $1/x_2=2\nu+1/(x_2+\tfrac13)$. The second equation
rearranges to $x_2(1+3x_2)=1/(2\nu)=x_1$, which is (24.14) at $\alpha=0$. With
$x_1=1-x_2$ this is $3x_2^2+2x_2-1=0$, whose positive root is $x_2=\tfrac13$. So
$x_1=\tfrac23$, $2\nu=1.5$, the tilt is $1/(\tfrac13+\tfrac13)=1.5$, and the fixed
point checks: $\tilde A=\operatorname{diag}(1.5,\,3)$ and
$\Phi(\tilde A)=\operatorname{diag}(\tfrac23,\tfrac13)$. Then
$r=\tfrac12\log\tfrac92=1.085$ bits and
$\ell=\tfrac12\log\tfrac32+\tfrac12\log\tfrac{2}{4/3}=\log\tfrac32=0.585$ bits.

*Equal weight, $\alpha=\tfrac12$.* Solving (24.14) numerically gives $2\nu=1.7215$,
$x_1=0.5809$, $x_2=0.4191$ and tilt $0.5/(0.4191+0.3333)=0.6645$, with $r=1.019$ and
$\ell=0.606$ bits.

The holder already knows three quarters of the variance of the second coordinate, so
describing that coordinate tells the holder little that is new. The least-leaking
description spends accuracy there and gives it up on the coordinate the holder cannot
see. Against the rate-optimal description this lowers the leakage by
$0.661-0.585=0.076$ bits and raises the rate by $0.085$ bits. Under the matrix
constraint of (24.7) with $\Lambda=\tfrac12I$ there would be one point, $(1,\,0.661)$.

![Figure 24.2](figures/ch24_fig2.svg)

*Figure 24.2. The worked example: identity covariance and weight in two dimensions, a holder that observes the second coordinate in noise of variance one third, and a budget of 1. An illustration of (24.11), not a measurement. Left: the two eigenvalues of the tilted weight at three weights. The holder's tilt is added on the coordinate the holder observes, and the number above each bar is the error variance left in that coordinate, the reciprocal of the bar. Right: the frontier the same formula traces, from (1.000, 0.661) at rate only to (1.085, 0.585) at leakage only.*

## The direction turns with the budget

In the example above the optimal description reads the same two coordinates at every
weight and budget, because the two parties' matrices commute. In general it does not.
Write $\delta=D_{\max}-D$ for the reduction
in distortion the description must buy, and $A(\delta)=\Sigma Q\Sigma-\delta\Sigma$. A
one-dimensional description $b^{\mathsf T}X+N$, with $N$ independent Gaussian noise,
has least leakage

$$
L_{\mathrm{1d}}(D)=\tfrac12\log\Big(1+\frac{\delta}{\mu_{\max}(\delta)}\Big), \tag{24.16}
$$

with $\mu_{\max}(\delta)$ the largest root of
$\det\big(A(\delta)-\mu\Sigma_{X\mid S}\big)=0$, attained at a generalized
eigenvector $b(\delta)$ (Paper I's Thm 16(a)). The argument is a Rayleigh quotient.
The leakage $\tfrac12\log(1+b^{\mathsf T}\Sigma_{X\mid S}b/\sigma^2)$ falls as the
noise variance $\sigma^2$ grows, so the noise is taken as large as the distortion
allows, and the leakage becomes
$\tfrac12\log\big(1+\delta\,b^{\mathsf T}\Sigma_{X\mid S}b/b^{\mathsf T}A(\delta)b\big)$.
Minimizing over $b$ maximizes $b^{\mathsf T}A(\delta)b/b^{\mathsf T}\Sigma_{X\mid S}b$,
whose maximum is $\mu_{\max}(\delta)$. Part (c) of the theorem states that when the
reproduced variable is scalar the one-dimensional description is leakage-optimal at
every budget.

Paper I's Thm 20 states: if $\mu_{\max}(\delta)$
is simple and positive on an open interval, then $b(\delta)$ spans one line
throughout if and only if some $b_0=b(\delta_0)$ satisfies

$$
Q\Sigma b_0=\lambda b_0\quad\text{and}\quad J\Sigma b_0=\varsigma b_0,\qquad \lambda\gt 0,\ \varsigma\ge0, \tag{24.17}
$$

that is, $b_0$ is a common generalized eigenvector of the two parties' pencils;
otherwise $b(\delta)$ is constant on no open subinterval `[exploratory]` (ledger row
RLD-I). With no holder ($J=0$) the direction is fixed at every budget, as in
classical reverse water-filling.

**The argument.** The matrix $A(\delta)$ depends on $\delta$ through the term
$-\delta\Sigma$ only. Suppose $b$ stays fixed on an open interval. Differentiating
the eigenvector equation $A(\delta)b=\mu_{\max}(\delta)\Sigma_{X\mid S}b$ in $\delta$
gives $\Sigma b=c\,\Sigma_{X\mid S}b$ for a scalar $c\ge1$. Substituting back gives
$Q\Sigma b=\lambda b$, and multiplying $\Sigma b=c\,\Sigma_{X\mid S}b$ by
$\Sigma_{X\mid S}^{-1}=\Sigma^{-1}+J$ gives $J\Sigma b=(c-1)b$. For the converse, a
vector that satisfies (24.17) is a generalized eigenvector of the pencil at every
$\delta$, with eigenvalue $(\lambda-\delta)(1+\varsigma)$, and simplicity of
$\mu_{\max}$ together with connectedness of the interval keeps it the top one.

**A second worked example: a scalar variable and a correlated context.** Let
$X=(Y,V)$ with unit variances and correlation $\rho$, let the decoder reproduce $Y$
under squared error, and let the holder observe $S=V+U$ with noise variance $\tau^2$.
Write $s=1+\tau^2$. Paper I's Corollary 17 gives the least leakage in closed form for
$0\lt D\lt 1$:

$$
L(D)=\tfrac12\log g^\star,\qquad
g^\star=\frac{(D+s-\rho^2)+\sqrt{(D+s-\rho^2)^2-4Ds(1-\rho^2)}}{2Ds}, \tag{24.18}
$$

attained by a description $aY+bV+N$ whose coefficients satisfy

$$
\frac ba=\frac{\rho}{g^\star s-1}. \tag{24.19}
$$

Take $\rho=0.6$, $\tau^2=0.25$ and $D=0.5$. Then $s=1.25$, $\rho^2=0.36$ and
$D+s-\rho^2=1.39$. The discriminant is
$1.39^2-4(0.5)(1.25)(0.64)=1.9321-1.6=0.3321$, its square root is $0.5763$, and
$g^\star=(1.39+0.5763)/1.25=1.5730$. So $L=\tfrac12\log1.5730=0.3268$ bits. By
(24.19), $b/a=0.6/(1.5730\times1.25-1)=0.6/0.9663=0.6209$, an angle of
$\arctan0.6209=31.8$ degrees from the $Y$ axis in the plane of $Y$ and $V$.

Compare the description that minimizes the rate, which reads $Y$ alone: $Y+N$ with
noise variance $D/(1-D)=1$ and rate $\tfrac12\log(1/D)=0.5$ bits. The holder's
remaining variance of $Y$ is $1-\rho^2/s=0.712$, so it leaks
$\tfrac12\log(1.712)=0.3878$ bits, $0.061$ more than the least. The least-leaking
description has rate $0.6013$ bits, $0.101$ more than the least.

Now move the budget. As $D\to0$, $g^\star\to\infty$ and $b/a\to0$: the description
must reveal $Y$ and reads $Y$. As $D\to1$, $g^\star\to1$ and
$b/a\to\rho/\tau^2=2.4$, an angle of $67.4$ degrees. Between the two the direction
turns continuously. Condition (24.17) says when it would not. Here
$Q\Sigma b_0=\lambda b_0$ with $\lambda\gt 0$ forces $b_0$ to be a multiple of
$(1,0)$, and then $J\Sigma b_0=(0,\rho/\tau^2)$, a multiple of $b_0$ only when
$\rho=0$. With $\rho=0$ the context carries nothing about $Y$, (24.19) gives $b=0$,
and the direction stays at $Y$ for every budget.

This statement was narrowed. The ledger row first read as a claim about frontier
descriptions in general; VI-27 recorded that as an overclaim, and the row was
narrowed on 2026-11-20. Paper I's Thm 20 is about the *best one-dimensional*
description, which is leakage-optimal only where the certificate of its Thm 16(b)
holds. VI-27 records that Thm 20 was netted only weakly, and the harness then written for it
contained an error of the assistant's (VI-29, round 1), corrected in a second round.
The error was this: the harness claimed to refute the variant "constancy
requires only the first equation of (24.17)", but for a $b_0$ that lies on the curve
$b(\delta)$ either equation implies the other, so that variant is the theorem.
Paper I is under review, so VI-27's items went to the owner unapplied, and the ledger
leaves the row's class to the owner, from the paper's own verification record, which
was not reviewed for the row.

![Figure 24.3](figures/ch24_fig3.svg)

*Figure 24.3. The scalar worked example: Y and a context V have unit variances and correlation 0.6, and the holder observes V in noise of variance 0.25. An illustration of (24.18) and (24.19), not a measurement. Left: the least leakage against the budget, and the leakage of the rate-optimal description, which reads Y alone. Right: the angle, in the plane of Y and V, of the direction the least-leaking description reads. It turns from Y toward 67.4 degrees as the budget grows. With correlation zero the direction satisfies (24.17) and stays at Y.*

## Paper II: stationary sources and the spectral region

Let the source be a stationary Gaussian process with a continuous spectral density
$\Sigma(\omega)\succ0$, and let the holder observe $S_t=\sum_kH_kX_{t-k}+U_t$ with
frequency response $H(\omega)$ and a continuous noise spectrum
$\Sigma_U(\omega)\succ0$. With $\tilde Q(\omega)$, $\tilde H(\omega)$ the whitened
quantities and $\ell_\omega$ the leakage at each frequency, the spectral cost is

$$
V(\alpha,D)=\min\Big\{\int_{-\pi}^{\pi}\big[\alpha r+(1-\alpha)\ell_\omega\big]\big(E(\omega)\big)\,\frac{d\omega}{2\pi}:\
\int_{-\pi}^{\pi}\operatorname{tr}\big(\tilde Q(\omega)E(\omega)\big)\,\frac{d\omega}{2\pi}\le D\Big\}, \tag{24.20}
$$

attained by the field that solves paper I's fixed point at every frequency,

$$
E(\omega)=\Phi\Big(2\nu\,\tilde Q(\omega)+(1-\alpha)\,\tilde H(\omega)^{\ast}\big(\tilde H(\omega)E(\omega)\tilde H(\omega)^{\ast}+\Sigma_U(\omega)\big)^{-1}\tilde H(\omega)\Big), \tag{24.21}
$$

under **one** level $\nu$, the only thing the frequencies share (Paper II's Theorem
4; the star is the conjugate transpose). The spectral region is

$$
\mathcal R(D)=\big\{(R,L):\ \alpha R+(1-\alpha)L\ge V(\alpha,D)\ \text{ for every }\alpha\in[0,1]\big\}. \tag{24.22}
$$

The claim is that the spectral region is the operational region, with deterministic
encoders `[exploratory]` (ledger row RLD-II; no registration). Holders covered (Paper
II's theorems, per its `README.md`): a memoryless map in white noise (Thm 16); a filter of finite length in colored noise (Thm 20); every filter with real taps
and a continuous frequency response, of finite or infinite memory (Thm 22); and
a holder with its whole observation process (Thm 23). Excluded: band-limited
sources and a holder that sees a component without noise.

**Why the frequencies separate.** Paper II first treats a source of period $n$ (its
Theorem 3). The covariance of one period is block-circulant, so the cyclic shift is a
symmetry of both costs, of the distortion and of the cap. The minimizer of (24.8) is
unique, so it is fixed by the shift, hence block-circulant, hence block-diagonal in
the Fourier basis. Applying (24.11) to it gives (24.21) at the $n$ Fourier
frequencies with one level, and (24.20) is the limit $n\to\infty$.

For a scalar source with spectrum $S(\omega)$ and $Q=1$, write
$j(\omega)=\lvert H(\omega)\rvert^2S(\omega)/S_U(\omega)$ for the holder's information
at each frequency and $x(\omega)$ for the scalar $E(\omega)$. Then (24.21) is
water-filling under a surface that is no longer flat:

$$
S(\omega)\,x(\omega)=\min\big\{S(\omega),\ \lambda(\omega)\big\},\qquad
\lambda(\omega)=\Big(2\nu+\frac{(1-\alpha)\,j(\omega)}{S(\omega)\big(1+j(\omega)x(\omega)\big)}\Big)^{-1}. \tag{24.23}
$$

At $\alpha=1$ the surface is the flat level $1/(2\nu)$ of Kolmogorov's formula. For
$\alpha\lt 1$ it is lowered where $j$ is large, so the description moves toward the
frequencies the holder already observes well. Paper II computes one instance (its
Figure 2): $S(\omega)=0.75/(1.25-\cos\omega)$, a filter of squared gain
$\sin^2\omega$, white noise of spectrum $0.02$, and $D=0.6\,D_{\max}$. The paper
reports that the rate-optimal description has rate $0.206$ bits per symbol and leaks
$0.048$, and the leakage-optimal description leaks $0.019$ at rate $0.311$. Figure
24.4 recomputes the instance from (24.23) and reproduces the four numbers, which are
a computed instance of a formula and not a registered measurement. For a scalar process
with a scalar context, Paper II's Corollary 6 gives a sufficient condition under
which the rate-optimal and leakage-optimal descriptions describe disjoint bands for
every budget close enough to $D_{\max}$. On the paper's disjoint-bands instance, a
different one from the instance above, the bands separate at $0.9501\,D_{\max}$ on a
grid of 512 frequencies (`sweep_bands.json`, fields `onset_lo` and `onset_hi`).

**From the formula to codes.** Two further steps make the spectral region
operational. The first compares a window of $N$ symbols with the spectral limit. With $V^{\mathrm w}_N$ the
cost of the window treated as one Gaussian vector under (24.8), Paper II's Theorem 15
states, for a memoryless holder map in white noise,

$$
0\ \le\ V^{\mathrm w}_N(\alpha,D)-V(\alpha,D)\ \le\ \frac{s_N(\Sigma)+(1-\alpha)\,s_N(F^{\star})}{2N\ln2},\qquad
s_N(F)=\ln\det T_N(F)-N\int_{-\pi}^{\pi}\ln\det F(\omega)\,\frac{d\omega}{2\pi}, \tag{24.24}
$$

where $T_N(F)$ is the block Toeplitz matrix of the spectrum $F$, and $F^\star$ is
built from the error spectrum of the spectral frontier point. The quantity $s_N$ is
nonnegative, $s_N/N\to0$, and it is bounded in $N$ for Lipschitz spectra, which makes
the gap $O(1/N)$. The lower bound is the converse: every code of blocklength $N$
obeys the spectral bound. The convergence is from above but not monotone: the paper
prints a case with no holder and $D=0.95$ in which the window cost is $0.017278$ bits
at $N=5$ and $0.017288$ at $N=6$.

The second step is achievability (Paper II's Theorem 16), in four moves. A source
with finite memory is coded in independent blocks separated by guard intervals as
long as the memory, by (24.5). A source with a continuous spectrum is a finite-memory
source plus an independent source of small power. The encoder, which sees only the
sum, draws the finite-memory part from its conditional law. The private randomness of
that draw is removed by running a fixed schedule of seeds on consecutive windows. For
the filtered holders (Paper II's Theorems 20 and 22) a window's observations depend on the
source outside the window, and the proof compares systems instead: adding noise gives
a degraded holder, and edge observations are dropped at a cost that does not grow
with $N$.

VI-16 (fresh-context agents, 2026-11-13 to 15) found no error that invalidates a
theorem and fixed gaps, among them that the closing argument (achievable region
equals spectral region) did not follow as first written. The executed notebook
reports 69 PASS and 0 FAIL, on criteria in the scripts, unsealed. The Lean record (`lean-spectral-2026-11-13.txt`: 21 theorems,
`sorry` count 0) covers, per the `README.md`, algebraic steps only. On prior work,
the paper cites conditional rate-distortion theory with memory to Gray (1973) and
Leiner and Gray, and the `README.md` records that the first window bound at
$\alpha=1$ is the Wyner-Ziv (1971) memory bound applied to blocks, not a new one.

![Figure 24.4](figures/ch24_fig4.svg)

*Figure 24.4. Water-filling on a tilted spectrum, (24.23), recomputed for the instance of Paper II's Figure 2. A computed instance, not a sealed measurement. The solid line is the source spectrum, the dashed line the surface of (24.23), and the shaded area the error spectrum. Left, rate only: the surface is flat and frequencies below about 1.23 are described. Right, leakage only, same budget: the surface is lowered where the holder observes the source well, and the description moves there. The rate rises from 0.206 to 0.311 bits per symbol and the leakage falls from 0.048 to 0.019.*

## Paper III: four branches and the inequality that joins them

**Slowly varying sources.** For a Gaussian source that is locally stationary with
local spectrum $\Sigma(u,\omega)$ (the paper's conditions L1 to L3), a fixed weight
and a fixed memoryless holder in white noise, the region is water-filling over the time-frequency plane: the program (24.20) with a
double integral over $u\in[0,1]$ and $\omega$, under one level, with deterministic
encoders `[exploratory]` (ledger row RLD-III.1). The achievability has no rate in the
blocklength. The closest prior result at the rate-only weight is Hammerich (2016),
of which the `README.md` says only the abstract was read. Paper II's proofs use
stationarity at every step. Paper III replaces them with a comparison of a long
Gaussian vector with its blocks (Paper III's Lemmas 10 to 12, per the `README.md`).

**Cyclostationary sources.** For period $q$, stack one period into a vector; the
stacked process is stationary, and

$$
V_{\mathrm{cs}}(\alpha,D)=\tfrac1q\,\tilde V(\alpha,qD), \tag{24.25}
$$

with $\tilde V$ paper II's spectral cost of the stacked process `[exploratory]`
(ledger row RLD-III.2). The stacking is classical (Gladyshev; Kipnis, Goldsmith and
Eldar); the ledger records the leakage as new.

**Sources that are not Gaussian.** For a memoryless source, with $V_{\mathrm G}$ the
cost of the Gaussian source with the same second moments and $\vartheta(X)$,
$\vartheta(X\mid S)$ the relative entropies of the source, and of its conditional law
given $S$, from the Gaussian laws with the same covariances,

$$
V_{\mathrm G}(\alpha,D)-\alpha\,\vartheta(X)-(1-\alpha)\,\vartheta(X\mid S)\ \le\ V(\alpha,D)\ \le\ V_{\mathrm G}(\alpha,D) \tag{24.26}
$$

`[exploratory]` (ledger row RLD-III.3). The upper bound says the Gaussian region is
achievable. The lower bound needs additive holder noise independent of the source,
and is tight as $D\to0$ when the whole source is reproduced ($Q\succ0$). Both sides
are maximum-entropy arguments. For the upper bound, the Gaussian test channel $GX+N$
of (24.5) is applied to the source as it is, and each information is an output
entropy, at most its Gaussian value, less the entropy of $N$. For the lower bound,
the conditional entropy of the source given a description is at most the Gaussian
entropy of its conditional covariance, and concavity of $\log\det$ carries the
average through.

**The covariance-mixture inequality** (Paper III's Cor. 6). For $K_1,\dots,K_C\succ0$,
weights $\lambda_c\gt 0$ summing to one, and $\bar K=\sum_c\lambda_cK_c$,

$$
V_{\mathrm G}(\alpha,D;\bar K)\ \ge\ \min\Big\{\sum_c\lambda_c\,V_{\mathrm G}(\alpha,D_c;K_c):\ \sum_c\lambda_cD_c\le D\Big\} \tag{24.27}
$$

`[exploratory]` (ledger row RLD-III.4). A Gaussian source whose covariance is an
average costs at least as much, at every weight, as a source that switches between
the covariances. This is what shows that averaging a spectrum over time, or over the
phase of a cycle, never lowers the cost. The paper's introduction uses it to join
its branches: in each, the model that forgets structure is conservative.

The proof passes through a source that is not Gaussian. Let a hidden state take the
value $c$ with probability $\lambda_c$, and let the source be Gaussian with
covariance $K_c$ given the state. Its covariance is $\bar K$, so by the upper bound
of (24.26) the optimal Gaussian test channel for $\bar K$ costs at most
$V_{\mathrm G}(\alpha,D;\bar K)$ on it. Conditioning on the state lowers both
informations, and given the state the channel is admissible for the Gaussian source
$K_c$ at some distortion $D_c$, so it costs at least $V_{\mathrm G}(\alpha,D_c;K_c)$.

**A third worked example.** Take a scalar source, $Q=1$, two variances $K_1=1$ and
$K_2=4$ with equal weights, and $D=0.5$, at the rate-only weight, where
$V_{\mathrm G}=\tfrac12\log(K/D)$ for $D\le K$. The averaged source has variance
$\bar K=2.5$ and costs $\tfrac12\log(2.5/0.5)=\tfrac12\log5=1.161$ bits. The switching
source is reverse water-filled at a common level $0.5$, below both variances, so each
state gets $D_c=0.5$ and the cost is
$\tfrac12\big[\tfrac12\log2+\tfrac12\log8\big]=\tfrac12[0.5+1.5]=1.000$ bit. The
difference, $0.161=\tfrac12\log(2.5/2)$ bits, is the logarithm of the ratio of the
arithmetic mean of the variances to their geometric mean.

**Scalar unstable sources.** For a scalar autoregressive source with poles $\rho_i$
off the unit circle, a scalar holder gain $H$, and
$\rho_\star=\sum_{\lvert\rho_i\rvert\gt 1}\log\lvert\rho_i\rvert$,

$$
\mathcal A(D)=\big(\rho_\star,\ \rho_\star\mathbf 1_{\{H=0\}}\big)+\mathcal R_f(D), \tag{24.28}
$$

where $\mathcal A(D)$ is the achievable region and $\mathcal R_f(D)$ the spectral
region of the stationary source with the reflected spectrum $f$ `[exploratory]`
(ledger row RLD-III.5). The rate term is classical (Gray; Hashimoto and Arimoto);
the ledger records the leakage as new. In this scalar model there is no trade-off.
Two lemmas carry the proof. The cost of a window separates over the eigenvalues
$\lambda_k$ of its covariance, with per-eigenvalue cost

$$
c_\alpha(\lambda,d)=\tfrac12\log\frac\lambda d+\frac{1-\alpha}2\log\frac{1+Jd}{1+J\lambda},\qquad
d_k=\min\{\lambda_k,\theta\}, \tag{24.29}
$$

and the same allocation $d_k$ is optimal at every weight, which is why the region is
a single quadrant (Paper III's Lemma 24). And the window covariance of an unstable
autoregression of order $d$ has at most $d$ exceptional eigenvalues, whose logarithms
sum to $2N\rho_\star$ in the limit, and a bulk distributed like the values of the
reflected spectrum (Paper III's Lemma 25).

For all five rows: VI-17 (fresh-context agents, 2026-11-15 and 16) found no error in
the mathematics, one false sentence (which stationary processes satisfy the
definition), one unproved remark that was softened, and gaps that were fixed. The
`README.md` records two post-hoc changes: `verify_ls.py` passed only after a
criterion was changed following a failed first run, and `verify_unstable.py` failed its first full run and had its criteria
changed after that run had been seen. The Lean record (`lean-beyond-2026-11-16.txt`:
15 theorems, `sorry` count 0) formalizes no coding theorem (`README.md`).

## Paper IV: unstable poles, the unit circle, and sources that never repeat

In paper IV the decoder reproduces the whole source.

**Hidden poles.** Take a vector autoregressive source with no pole on the unit circle
and a holder whose filter has finite memory or is rational and stable. Write the
source and the holder's filter in state-space form with state matrix $\mathbf A$ and
observation matrix $\mathbf C$. The poles are the nonzero eigenvalues of
$\mathbf A$, and the unobservable subspace is
$\mathcal N=\bigcap_{k\ge0}\ker(\mathbf C\mathbf A^k)$. Then

$$
\rho_\star=\sum_{\lvert\rho\rvert\gt 1}\log\lvert\rho\rvert,\qquad
\rho_{\mathrm{hid}}=\sum_{\lvert\rho\rvert\gt 1,\ \rho\ \text{hidden}}\log\lvert\rho\rvert, \tag{24.30}
$$

where a pole is hidden when its mode is unobservable by the holder in the sense of
Kalman, that is, when it is an eigenvalue of $\mathbf A$ restricted to
$\mathcal N$ (the holder's filter cancels it). The theorem is

$$
\mathcal A(D)=\big(\rho_\star,\ \rho_{\mathrm{hid}}\big)+\mathcal R_f(D),\qquad
V^{\mathrm w}_N(\alpha,D)\ \to\ \alpha\rho_\star+(1-\alpha)\rho_{\mathrm{hid}}+V_f(\alpha,D), \tag{24.31}
$$

where $f$ is the spectral density of the
stationary counterpart and $V_f$ its spectral cost `[exploratory]` (ledger row RLD-IV.1). An unstable pole is paid for once, in rate, when the holder can see it,
and again in leakage when it cannot. **Priority for the rate part is not claimed**:
Toms and Berger (1971) was read only as an abstract.

The paper gives the smallest example. Let the source have two coordinates with
$X_t=\operatorname{diag}(1.5,\,0.5)X_{t-1}+\xi_t$. The only unstable pole is $1.5$,
so $\rho_\star=\log1.5=0.585$ bits. A holder that observes the first coordinate sees
the unstable mode, and the region moves by $(0.585,\,0)$. A holder that observes only
the second does not, and the region moves by $(0.585,\,0.585)$. The proof, per the
`README.md`'s table of lemmas, writes a window as a stationary bridge plus its final
state: the final state's covariance grows at rate $\rho_\star$, and its covariance
given the holder's observations at rate $\rho_{\mathrm{hid}}$.

**The check on a hidden pole.** The first check script computes window costs for a
second-order source with unstable poles $2$ and $-1.19$ whose pole at $2$ is hidden
(case C8 of `verify_unstable_vector.json`). By (24.30),
$\rho_\star=\log2+\log1.1905=1+0.2515=1.2515$ bits and $\rho_{\mathrm{hid}}=1$ bit,
the values the record holds. The table gives the stationary cost $V_f$, the predicted
limit of (24.31), and the amount by which the computed window cost falls short of it.

| weight $\alpha$ | $V_f$ | shift | predicted limit | $N=40$ | $N=80$ | $N=160$ | $N=320$ |
|---|---|---|---|---|---|---|---|
| 0 | 0.4540 | 1.0000 | 1.4540 | 0.00607 | 0.00305 | 0.00153 | 0.00077 |
| 0.5 | 0.5785 | 1.1258 | 1.7043 | 0.01079 | 0.00541 | 0.00271 | 0.00135 |
| 1 | 0.7005 | 1.2515 | 1.9521 | 0.01565 | 0.00784 | 0.00392 | 0.00196 |

All entries are bits per symbol. The shift at $\alpha=0.5$ is
$0.5\times1.2515+0.5\times1=1.1258$. The shortfall halves each time the window
doubles. These are computed instances, with criteria in the script, unsealed.

Losses on this row: VI-21 found
an **error in a proof step** (a coupling's seed is not independent of the remainder,
as the proof said; the conclusion stands), and VI-20 found two false framing claims,
one of them "every truncation of a filter that cancels a pole sees the pole", with a counterexample. In
the first check script one criterion failed (a cost changed by up to 1.9e-6 bits
against a bar of 1e-6), and its criteria were written after exploratory probes. The
failing quantity is the change in the window cost between two settings of a numerical
cap, $10^3$ and $10^5$, on the same case C8 at $N=40$ and $N=80$; the failing record
is committed, and the `README.md` records a follow-up in which the cost changed by at
most 2e-8 bits between caps of $10^5$ and $10^7$.

**Poles on the unit circle.** For a scalar source with poles anywhere and a scalar
holder gain, the region at every $D\gt 0$ is the quadrant above

$$
\big(\rho_\star+r_f(D),\ \ \rho_\star\mathbf 1_{\{H=0\}}+\ell_f(D)\big), \tag{24.32}
$$

with $r_f$, $\ell_f$ the reverse water-filling rate and leakage on $f$; poles on the
circle cost nothing `[exploratory]` (ledger row RLD-IV.2; `verify_unit_circle.json`,
30 of 30). With a pole on the circle the eigenvalues of the window covariance
$\Gamma_N$ are no longer bounded. What replaces boundedness, the paper says, is
uniform integrability of their logarithms, which follows from
$\det\Gamma_N=\sigma^{2N}$, with $\sigma^2$ the innovation variance. VI-20 found a gap in the achievability (a constructed case had a 1.05-bit
overhead), since fixed.

![Figure 24.5](figures/ch24_fig5.svg)

*Figure 24.5. The hidden-pole instance of Paper IV's first check script (case C8 of verify_unstable_vector.json, criteria in the script, unsealed) [exploratory]. Left: the predicted limit of the window cost at three weights, the stationary cost plus the shift of (24.31). Right: the computed window cost falls short of that limit by an amount that halves each time the window length doubles. The script's one failed criterion is on a different quantity, the change of the cost between two caps.*

## Paper IV, continued: sources that never repeat

**Incommensurate sampling.** For a scalar source with uniformly bounded window
covariances whose eigenvalue distributions converge to a measure $\mu$, and a scalar
holder in white noise, the region is the quadrant above $(r_\mu(D),\ell_\mu(D))$,
with water level $\theta$:

$$
r_\mu=\int\tfrac12\log^+\frac\lambda\theta\,d\mu,\qquad
\ell_\mu=\int_{\lambda\gt \theta}\tfrac12\log\frac{1/\theta+J}{1/\lambda+J}\,d\mu,\qquad
Q\int\min\{\lambda,\theta\}\,d\mu=D . \tag{24.33}
$$

This is (24.29) with the eigenvalues replaced by their limiting distribution.

**A fourth worked example.** Let $\mu$ put mass one half on $\lambda=4$ and one half
on $\lambda=1$, with $Q=1$, $J=1$ and $D=1.5$. The level solves
$\tfrac12\min\{4,\theta\}+\tfrac12\min\{1,\theta\}=1.5$, so $\theta=2$: the
eigenvalues at 4 are described down to 2, and the eigenvalues at 1 are not described.
Then $r_\mu=\tfrac12\cdot\tfrac12\log\tfrac42=0.25$ bits and
$\ell_\mu=\tfrac12\cdot\tfrac12\log\tfrac{1/2+1}{1/4+1}=\tfrac14\log1.2=0.066$ bits.
Here the leakage is about a quarter of the rate.

For a cyclostationary process with a continuous correlation of finite range, sampled
at a rate incommensurate with its period, the limit exists and does not depend on
the sampling phase `[exploratory]` (ledger row RLD-IV.3). Sampling at an
irrational multiple of the period is a rotation of the circle of phases, which is
uniquely ergodic, and for such a map averages of continuous functions along an orbit
converge uniformly in the starting point (Oxtoby's theorem), so the moments of the
eigenvalue distribution have the same limit for every phase. The ledger records this as
a proof of the conjecture of Tan, Dabora and Poor (ISIT 2024, Remark 1), restated as
open in an April 2026 seminar, **with the caveat that their 2026 journal article was
read only as an abstract**; the `README.md` says it is not known whether that article
addresses the conjecture. The finite-range hypothesis had been dropped from the
abstract, the introduction and the ledger row, and was restored on 2026-11-20
(VI-26). VI-26 found no false step, and found that the harness's phase-independence
check had no power: runs at rational rates passed it too. The ledger records that the
harness then gained a control with power, the paper's exact rational example. In that
record (`verify_spectral_law.json`, entry `rational_example_exact`) two sampling
phases at a rational rate differ in rate by 0.3685 bits at window lengths 1000 and
2000.

**Ergodically driven vector sources.** For a vector source driven by a homeomorphism
all of whose powers are uniquely ergodic, with continuous finite-range correlations,
covariances bounded below, and a holder of finite memory, the region is the limit of
programs over independent blocks, with error $O(1/n)$, the same for every starting
phase `[exploratory]` (ledger row RLD-IV.4). The memoryless check **failed all six of
its checks** on absolute tolerances on its first run; a follow-up with criteria
written before it ran passed nine of nine. VI-19 found gaps, since fixed, and an
appendix claim false ("phase spread at most a quarter"; the recorded ratio is
0.2508). The folder holds no
Lean build record for paper IV.

The two records of that check are `verify_vector_ergodic.json` and
`verify_vector_ergodic_followup.json`. At the leakage-only weight the frozen-block
program $V_n$, the cost over independent blocks of length $n$, and the window cost
$W_N$ averaged over four starting phases are:

| block length $n$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| $V_n$, bits | 0.9436 | 0.8914 | 0.8679 | 0.8562 | 0.8504 | 0.8475 |

| window length $N$ | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|
| $W_N$, phase mean, bits | 0.8520 | 0.8483 | 0.8464 | 0.8455 | 0.8450 |
| spread over phases, bits | 0.0412 | 0.0064 | 0.0058 | 0.0039 | 0.0014 |

The first run stopped at $n=16$ and $N=200$ and asked for a phase spread of at most
0.002 bits and a gap between $V_{16}$ and $W_{200}$ of at most 0.005. It measured
0.0039 and $0.8562-0.8455=0.0107$, and the same two checks failed at the other two
weights. The follow-up extended both sequences and asked for monotone sequences,
extrapolated limits that agree (0.8446 bits from each sequence at this weight), and a
spread at $N=400$ of at most half the spread at $N=100$. The measured ratio is
recorded as 0.2508. The follow-up's criteria were written before it ran and after the
first run's numbers had been seen.

![Figure 24.6](figures/ch24_fig6.svg)

*Figure 24.6. The check of the ergodically driven vector theorem at the leakage-only weight, from the two records of verify_vector_ergodic (criteria in the script, unsealed) [exploratory]. Left: the frozen-block program against block length and the phase mean of the window cost against window length, with the extrapolated common value 0.8446 bits. Right: the spread of the window cost over four phases. The first run failed all six of its checks on absolute tolerances, among them the spread of 0.0039 bits at window length 200 against a bar of 0.002. The follow-up passed nine of nine.*

## What the series takes as given

**The weight is an input, and it is not the consumer's read metric.** The consumer's
geometry is the local read metric $P_C(x)$ of Chapter 5; the series' $Q$ is a fixed
per-symbol weight. The turning of the optimal description with the budget is a
property of the description, which depends on $Q$, $\Sigma$, the holder and $D$
together; it does not mean the consumer's metric has changed. Replacing $P_C(x)$ by a
constant $Q$ is the bridge of Chapter 5.

**The weight is assumed known.** Chapter 10 recovers the read subspace, not the
weights within it. Composing recovery with these coding theorems, and charging for
the probing, is the keystone T1 of Chapter 17.

**Leakage as reset work is a further claim.** The leakage here is the conditional
information $I(X;\hat X\mid S)$. Reading it as the ideal work to reset a record
against the holder's knowledge needs a physical memory and reset model, and belongs
to Chapter 25.

## What is still open

- **Promotion of every row.** Open: a constants and slack table per theorem for
  `[proved]`, or a sealed registration of a numerical consequence for `[predicted]`.
- **RLD-I.** The class is the owner's to set (VI-27).
- **RLD-II.** Not proved, per the paper: a rate of convergence in the blocklength for
  a filter; block codes against a holder that keeps a causal prefix; side information
  at the decoder.
- **RLD-III.** Open: a time-varying weight or holder; tightness of the non-Gaussian
  lower bound at positive distortion. Owed: reading Hammerich (2016) in full.
- **RLD-IV.** Open: poles on the unit circle for vector sources or holders with
  memory; filters of infinite memory that are not rational; fast variation without
  the floor on the covariances. Owed: reading Toms and Berger (1971) and the 2026
  article of Tan, Dabora and Poor in full; CI wiring and custody for RLD-IV.3.
