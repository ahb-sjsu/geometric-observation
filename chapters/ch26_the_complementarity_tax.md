# Chapter 26 — The Complementarity Tax

Chapter 7 priced two observers served in sequence, a coarse one and then a fine one.
Chapter 25 priced the reset of one stored description against a context $S$ that the
eraser holds and the consumer never sees. This chapter joins the two: one description
serves two read operators at once, and the question is what the second consumer adds, in
bits stored and in ideal reset work. Two ledger rows carry it. Row GO-10 is the
complementarity tax. Row GO-11 is the exact conditional region behind the tax. Both rows
are class `[replicated]` today, and every result below carries that class. The replication
is of the rows' operational faces, each measured on two source families (registrations 058
and 059, 061 and 062); the registry grades the theorems netted by the sealed harnesses 060,
063 and 064 as citable at `[predicted]` grade (`claims/REGISTRY-ACCOUNTING.md`). No theorem of
this chapter has a `[proved]` row.

The first half of the chapter (GO-10) gives a floor on the rate and a floor on the reset
content and reports the tax measured on stored records. The second half (GO-11) gives
the exact function, the exact frontier, and the condition under which the reset floor is
attained. Three worked examples are carried through by hand. They illustrate the
definitions and are not measurements.

## The setting: two rank-one reads and the read plane

The source is $X\sim\mathcal N(0,\Sigma)$ on $\mathbb R^d$ with $\Sigma\succ0$ (the papers
write $\Sigma_x$). Consumers $A$ and $B$ have linearly independent read directions $u,v$,
read operators $P_A=uu^{\mathsf T}$ and $P_B=vv^{\mathsf T}$, and distortions
$d_A(x,\hat x)=(u^{\mathsf T}(x-\hat x))^2$, $d_B(x,\hat x)=(v^{\mathsf T}(x-\hat x))^2$.
Consumer $A$ is judged only on the scalar $u^{\mathsf T}X$ and consumer $B$ only on
$v^{\mathsf T}X$. Collect the two directions in the matrix $B=[u\ \ v]$ and write

$$
Y=B^{\mathsf T}X=\begin{pmatrix}u^{\mathsf T}X\\ v^{\mathsf T}X\end{pmatrix},
\qquad \Sigma_Y=B^{\mathsf T}\Sigma B . \tag{26.1}
$$

$Y$ is the read plane: it is all that the two consumers can be judged on, and $\Sigma_Y$
is its $2\times2$ covariance. The one number that the pair of reads contributes to
everything below is its determinant,

$$
\kappa=\det(B^{\mathsf T}\Sigma B)=\sigma_u^2\,\sigma_v^2\,(1-\rho_{AB}^2), \tag{26.2}
$$

where $\sigma_u^2=u^{\mathsf T}\Sigma u$, $\sigma_v^2=v^{\mathsf T}\Sigma v$ and
$\rho_{AB}=u^{\mathsf T}\Sigma v/(\sigma_u\sigma_v)$ is the correlation of the two reads
under the source. Geometrically $\kappa$ is the squared area of the parallelogram spanned
by $\Sigma^{1/2}u$ and $\Sigma^{1/2}v$ (Figure 26.1). For $\Sigma=\sigma^2I$ and unit
reads at angle $\theta$ it is $\sigma^4\sin^2\theta$. $\kappa$ tends to zero
as the reads align, and it is largest when the reads are uncorrelated.

The costs are the two coordinates of Chapter 25. A description $(\hat X_A,\hat X_B)$,
one reproduction per consumer, has rate $R$ and reset content $L$ bounded by

$$
R\ \ge\ I(X;\hat X_A,\hat X_B),\qquad
L\ \ge\ I(X;\hat X_A,\hat X_B\mid S),\qquad
W^\star=k_{\mathrm B}T\ln 2\cdot L, \tag{26.3}
$$

where $I$ is mutual information in bits, $W^\star$ is the ideal isothermal reset work at
temperature $T$, and $k_{\mathrm B}$ is Boltzmann's constant. The context $S$ is jointly
Gaussian with $X$ and obeys the Markov chain $(\hat X_A,\hat X_B) - X - S$: the
description is made from the source and never from the context. The conditional
coordinate is not new: conditional leakage comes from secure source coding
(Villard and Piantanida 2013, Ekrem and Ulukus 2013; Chapter 24). The multi-consumer
region that supplies these coordinates is Paper V's Theorem 3 (Chapter 25; ledger row
PAPER-V.c, class `[exploratory]`). Its source paper states it for finite alphabets and bounded
distortion; its Gaussian use here is an extension that the note flags and does not
re-prove (VI-10).

For one consumer alone the rate is the classical one for a rank-one read,

$$
R_A(D_A)=\tfrac12\log_2\frac{\sigma_u^2}{D_A},\qquad
R_B(D_B)=\tfrac12\log_2\frac{\sigma_v^2}{D_B}, \tag{26.4}
$$

for $0\lt D_A\le\sigma_u^2$ and $0\lt D_B\le\sigma_v^2$. With $R_{AB}$, $L_{AB}$ the
least values of the two coordinates in (26.3) over all descriptions that meet
$\mathbb E\,d_A\le D_A$ and $\mathbb E\,d_B\le D_B$, and $R_A,R_B,L_A,L_B$ the
single-consumer ones, the tax is the excess of joint service over the more expensive
consumer alone:

$$
\mathrm{CT}_R=R_{AB}-\max(R_A,R_B),\qquad \mathrm{CT}_W=L_{AB}-\max(L_A,L_B). \tag{26.5}
$$

Both are at least zero, because a joint description contains a description for each
consumer. The content of row GO-10 is how large they must be and how the context
separates them. One reduction is used throughout. Replacing the pair
$(\hat X_A,\hat X_B)$ by the single reproduction $\mathbb E[X\mid\hat X_A,\hat X_B]$
does not raise either distortion or either coordinate, so $R_{AB}$ equals the value of
the simultaneous-service max-determinant program of the two-observer paper (Chapter 7):
maximize $\log\det\Sigma_e$ over error covariances $\Sigma_e\preceq\Sigma$ with
$u^{\mathsf T}\Sigma_eu\le D_A$ and $v^{\mathsf T}\Sigma_ev\le D_B$. Every exact
statement about $R_{AB}$ below can therefore be checked against a numerical solver.

![Figure 26.1](figures/ch26_fig1.svg)

*Figure 26.1. A schematic of the setting. Left: the read plane for an isotropic source of unit variance and two unit read directions u and v at 60 degrees. The shaded parallelogram is spanned by the two directions; its area is the sine of the angle, 0.866, and kappa is the square of that area, 0.75. Turning v toward u flattens the parallelogram and sends kappa to zero. Right: who holds what. One stored description serves both consumers, each judged only on its own read. The eraser resets the description with the help of a context S that neither consumer sees. The description is charged twice: the rate R to store it and the reset content L to erase it.*

## The rate floor and when it is exact

For any description meeting $\mathbb E\,d_A\le D_A$ and $\mathbb E\,d_B\le D_B$,

$$
I(X;\hat X_A,\hat X_B)\ \ge\ \tfrac12\log_2\frac{\kappa}{D_AD_B},
\qquad\text{equivalently}\qquad D_A\,D_B\ \ge\ \kappa\,2^{-2R}. \tag{26.6}
$$

In the second form, lowering one consumer's distortion at a fixed rate raises the least
distortion left for the other (Figure 26.2).

The proof has three steps. Write $V=(\hat X_A,\hat X_B)$ and let
$\Sigma_W=B^{\mathsf T}\,\mathbb E[\operatorname{Cov}(X\mid V)]\,B$ be the error
covariance of the read plane under the best estimate from $V$. First, the conditional
mean is at least as good as any estimator for every quadratic read, so the diagonal of
$\Sigma_W$ is bounded by the two budgets: $(\Sigma_W)_{11}\le D_A$ and
$(\Sigma_W)_{22}\le D_B$. Second, $Y$ is a function of $X$, so
$I(X;V)\ge I(Y;V)=h(Y)-h(Y\mid V)$, where $h$ is differential entropy. $h(Y)$ is the
Gaussian entropy with determinant $\kappa$, and $h(Y\mid V)$ is at most the Gaussian
entropy with determinant $\det\Sigma_W$ (a Gaussian maximizes entropy at fixed
covariance, and $\log\det$ is concave). This gives
$I(X;V)\ge\tfrac12\log_2(\kappa/\det\Sigma_W)$. Third, a positive semidefinite
$2\times2$ matrix has determinant at most the product of its diagonal entries, so
$\det\Sigma_W\le D_AD_B$. Chaining the three gives (26.6).

The floor is exactly the joint rate-distortion function if and only if the budget matrix
fits under the read-plane covariance:

$$
R_{AB}(D_A,D_B)=\tfrac12\log_2\frac{\kappa}{D_AD_B}
\quad\Longleftrightarrow\quad
\mathrm{diag}(D_A,D_B)\ \preceq\ B^{\mathsf T}\Sigma B . \tag{26.7}
$$

Here $M\preceq N$ means that $N-M$ is positive semidefinite. Sufficiency is a
construction. If $\Delta=\mathrm{diag}(D_A,D_B)\preceq\Sigma_Y$, take a reproduction
$\hat Y$ of the read plane with covariance $\Sigma_Y-\Delta$ and write
$Y=\hat Y+Z$ with $Z\sim\mathcal N(0,\Delta)$ independent of $\hat Y$. The two errors
are the two coordinates of $Z$, so each budget is met with equality, and the rate is
$h(Y)-h(Z)=\tfrac12\log_2(\kappa/(D_AD_B))$. The condition is what makes
$\Sigma_Y-\Delta$ a covariance. Necessity runs the proof of (26.6) backward. If a
description attains the floor, the third step is an equality, which forces
$\Sigma_W=\Delta$. An error covariance is never larger than the prior covariance, so
$\Delta=\Sigma_W\preceq\Sigma_Y$. When the condition fails, (26.6) is a strict floor
and $R_{AB}$ is the value of the max-determinant program. [`[replicated]`, ledger row
GO-10; the information-level statements are netted by the sealed harness 055: all 7
gates passed, the floors never violated on 8000 channels, exactness switching exactly
at the boundary of the condition, the discount identity below to $4.3\times10^{-11}$.]

For the isotropic case ($\Sigma=\sigma^2I$, unit reads at angle $\theta$,
$D_A=D_B=D$) the matrix $\Sigma_Y$ has eigenvalues $\sigma^2(1\pm\cos\theta)$, and
(26.7) becomes

$$
D\ \le\ \sigma^2\,(1-\lvert\cos\theta\rvert). \tag{26.8}
$$

The first draft stated this condition wrongly. It read $D\le\sigma^2(1-\cos\theta)$,
which is false for obtuse angles. A fresh-context derivation pass (VI-10, 2026-08-03)
ran the counterexample $\theta=120^\circ$, $D=0.7$: the printed condition holds, since
$1-\cos120^\circ=1.5$, yet the smallest eigenvalue of $\Sigma_Y-DI$ is $0.5-0.7=-0.2$
and the max-determinant program exceeds the floor by $0.061$ bits. The error was caught before the note
asserted it, the matrix statement (26.7) survived a 135-instance net with no mismatch,
and the obtuse probe is a gate of 055. The same pass recorded five sharpenings. The
recorded content hash of registration 055 matches no stored version of its file; the
file is unchanged since its seal commit and the cause cannot be shown (VI-25, disclosed
in `prereg/SEAL-DISCLOSURES.json`).

![Figure 26.2](figures/ch26_fig2.svg)

*Figure 26.2. The rate floor (26.6) for one description that serves two reads. Each curve is the set of distortion pairs at which the floor is met with equality at the stated rate, drawn for a read plane with kappa = 1 (two orthogonal reads of unit variance). Below a curve the pair cannot be reached at that rate. Lowering one consumer's distortion at a fixed rate raises the other's. In this case the floor is the joint rate-distortion function on the whole square shown, since the exactness condition (26.7) is that both distortions are at most 1. The dot is the pair of equal distortions 0.25 at 2 bits, which the second worked example uses.*

## The tax in closed form, with a worked example

Where (26.7) holds, subtracting the larger single rate (26.4) from the exact joint rate
gives the tax in closed form. Let $m$ be the consumer of smaller single rate. Then

$$
\mathrm{CT}_R=\tfrac12\log_2\frac{\sigma_m^2\,(1-\rho_{AB}^2)}{D_m}
=R_m-\tfrac12\log_2\frac{1}{1-\rho_{AB}^2},
\qquad
\mathrm{CT}_R=\tfrac12\log_2\frac{\sigma^2\sin^2\theta}{D}\ \ \text{(isotropic)}. \tag{26.9}
$$

The middle form says what the tax is: the cheaper consumer's full rate, less the mutual
information $\tfrac12\log_2\bigl(1/(1-\rho_{AB}^2)\bigr)$ between the two reads, which
is the part of the second read that the first already carries. The tax is positive when
$D_m\lt\sigma_m^2(1-\rho_{AB}^2)$. [`[replicated]`, ledger row GO-10, registration 055.]

**Worked example 1 (an illustration, not a measurement).** Take $\Sigma=I_2$, unit
reads at $\theta=60^\circ$ and $D_A=D_B=D=0.1$. The read-plane covariance has ones on
the diagonal and $\cos60^\circ=0.5$ off it, so $\kappa=1-0.25=0.75$, the value drawn in
Figure 26.1. The condition (26.8) is $0.1\le1-0.5$, which holds. By (26.7),

$$
R_{AB}=\tfrac12\log_2\frac{0.75}{0.1\times0.1}=\tfrac12\log_2 75=3.114\ \text{bits},
\qquad R_A=R_B=\tfrac12\log_2 10=1.661\ \text{bits},
$$

and the tax is $\mathrm{CT}_R=3.114-1.661=1.453$ bits, which is
$\tfrac12\log_2(0.75/0.1)=\tfrac12\log_2 7.5$ as (26.9) says. The shared part is
$1.661-1.453=0.208$ bits, equal to $\tfrac12\log_2(1/0.75)$.

The same arithmetic at other angles gives the table. The last column is the tax computed
from the max-determinant program in registration 055.

| Angle $\theta$ | $\kappa=\sin^2\theta$ | Condition (26.8): $0.1\le1-\lvert\cos\theta\rvert$ | $\mathrm{CT}_R$ by (26.9), bits | $\mathrm{CT}_R$ from the program (055), bits |
|---|---|---|---|---|
| $15^\circ$ | $0.067$ | fails ($1-\cos15^\circ=0.034$) | does not apply | $0.122$ |
| $30^\circ$ | $0.250$ | holds | $0.661$ | $0.661$ |
| $45^\circ$ | $0.500$ | holds | $1.161$ | $1.161$ |
| $60^\circ$ | $0.750$ | holds | $1.453$ | $1.453$ |
| $75^\circ$ | $0.933$ | holds | $1.611$ | $1.611$ |
| $90^\circ$ | $1.000$ | holds | $1.661$ | $1.661$ |

The row at $15^\circ$ shows what happens outside the condition. The floor (26.6) there is
$\tfrac12\log_2(0.067/0.01)=1.372$ bits, which is below the single rate $1.661$, so the
floor says nothing. The program's value exceeds the floor by $0.411$ bits (registration
055), which makes $R_{AB}=1.783$ bits and the tax $1.783-1.661=0.122$ bits, the value the
fresh-context pass also found. The closed form (26.9) would give a negative number. The
boundary between the two cases at $D=0.1$ is $\theta=\arccos(0.9)=25.84^\circ$
(Figure 26.3). Registration 055 also bracketed the boundary at $\theta=45^\circ$, where
it lies at $D=1-\cos45^\circ=0.293$: at $D=0.273$ the program met the floor to
$10^{-12}$ bits, and at $D=0.313$ it exceeded the floor by $0.003$ bits.

The sweep of the rate tax over the angle $\theta$ on stored records was deliberately
left unregistered on 2026-08-04. Its predictions are the attributed rate theory, already
checked by 055, so it is at most `[exploratory]`, and nothing in this chapter rests on
it.

![Figure 26.3](figures/ch26_fig3.svg)

*Figure 26.3. The rate tax against the angle between two unit reads of an isotropic source of unit variance, at equal distortions 0.1. The curve is the closed form (26.9), half the base-2 logarithm of the squared sine of the angle divided by the distortion. It is exact to the right of the dashed line at 25.84 degrees, where the exactness condition (26.8) holds. The five dots on the curve are the angles of the worked table. To the left of the dashed line the floor is strict and the closed form does not apply: the single dot at 15 degrees is the value 0.122 bits of the max-determinant program, where the closed form would give a negative number. The tax falls to zero as the reads align.*

## The work floor and the discount

The reset side repeats the rate side with every covariance conditioned on the context.
Put

$$
\Sigma_{X\mid S}=\mathbb E[\operatorname{Cov}(X\mid S)],\qquad
\kappa_S=\det(B^{\mathsf T}\Sigma_{X\mid S}B), \tag{26.10}
$$

so that $\kappa_S$ is the squared area of the read-plane parallelogram as the eraser
sees it, after the context has removed what it knows. For $(X,S)$ jointly Gaussian and
any description meeting the two distortion constraints,

$$
I(X;\hat X_A,\hat X_B\mid S)\ \ge\ \tfrac12\log_2\frac{\kappa_S}{D_AD_B},
\qquad
W^\star\ \ge\ k_{\mathrm B}T\ln 2\cdot\tfrac12\log_2^{+}\frac{\kappa_S}{D_AD_B}, \tag{26.11}
$$

where $\log_2^{+}$ is the logarithm when it is positive and zero otherwise. The proof is
the three steps of (26.6) with $S$ added to every conditioning: $h(Y\mid S)$ is the
Gaussian entropy with determinant $\kappa_S$, and $h(Y\mid V,S)$ is at most the Gaussian
entropy of the error covariance given $V$ and $S$, which is no larger than the error
covariance given $V$ alone. The budgets still bound the diagonal of the unconditioned
error covariance, because the consumers never see $S$. The inequality needs no Markov
hypothesis (a strengthening found by VI-10); the chain scopes the model in which the
left side is the reset coordinate. The two floors differ by exactly

$$
\tfrac12\log_2\frac{\kappa}{\kappa_S}=I(u^{\mathsf T}X,\,v^{\mathsf T}X;\,S), \tag{26.12}
$$

the information the reset context holds about the read plane. The identity is
$I(Y;S)=h(Y)-h(Y\mid S)$ with both entropies Gaussian. So $\kappa_S\le\kappa$
always, and a context independent of the read plane discounts nothing. A context that
determines one direction of the read plane makes $\kappa_S=0$, and the floor (26.11) is
then empty. [`[replicated]`, ledger row GO-10, registration 055.] Unlike the rate floor,
the work floor is generally not attained at $D\gt0$: the description is made without
$S$, so it keeps some correlation with $S$ that a description made with $S$ would not
need. Row GO-11 says exactly when it is attained.

A worked instance sets the operational targets: $\Sigma=I_2$, orthogonal reads
$u=e_1$, $v=e_2$, equal distortion $D$, and $S=X_1+N$ with independent noise $N$ of
variance $\tau^2$, so that $s^2=\operatorname{Var}(X_1\mid S)=\tau^2/(1+\tau^2)$. The two
coordinates of the source are independent and the context touches only the first, so
both joint programs split into one scalar problem per consumer. Consumer $A$ is the
scalar source of Chapter 25 with a context of squared correlation $1-s^2$, and consumer
$B$ has no context at all:

$$
L_A=\tfrac12\log_2\frac{s^2+(1-s^2)D}{D},\qquad
L_B=\tfrac12\log_2\frac1D,\qquad L_{AB}=L_A+L_B . \tag{26.13}
$$

Since $L_A\le L_B$, the work tax is $\mathrm{CT}_W=L_{AB}-L_B=L_A$. The rate tax is
$\mathrm{CT}_R=\tfrac12\log_2(1/D)$ by (26.9) with $\theta=90^\circ$, and the gap
between the two taxes is

$$
\mathrm{CT}_R-\mathrm{CT}_W=\tfrac12\log_2\frac{1}{s^2+(1-s^2)D}, \tag{26.14}
$$

which is zero for a useless context ($s^2=1$) and rises to
$I(X_1;S)=\tfrac12\log_2(1/s^2)$ as $D\to0$.

**Worked example 2 (an illustration, not a measurement).** Take $D=0.25$ and $s^2=0.2$
(context noise $\tau^2=0.25$). The rate side: $R_A=R_B=\tfrac12\log_2 4=1$ bit,
$\kappa=1$, the condition (26.7) holds since $0.25\le1$, so
$R_{AB}=\tfrac12\log_2(1/0.0625)=2$ bits and $\mathrm{CT}_R=1$ bit. This is the dot of
Figure 26.2. The reset side:

$$
L_A=\tfrac12\log_2\frac{0.2+0.8\times0.25}{0.25}=\tfrac12\log_2 1.6=0.339\ \text{bits},
\qquad L_B=1,\qquad L_{AB}=1.339\ \text{bits},
$$

so $\mathrm{CT}_W=0.339$ bits and the gap is $1-0.339=0.661$ bits, which is
$\tfrac12\log_2(1/0.4)$ as (26.14) says. Now compare with the floors. Here
$\kappa_S=\det\mathrm{diag}(0.2,1)=0.2$, so the work floor (26.11) is
$\tfrac12\log_2(0.2/0.0625)=\tfrac12\log_2 3.2=0.839$ bits, and the exact $L_{AB}=1.339$
sits $0.500$ bits above it. The floors differ by
$\tfrac12\log_2(1/0.2)=1.161$ bits, which is $I(X_1;S)$ by (26.12), but the exact
coordinates differ by only $2-1.339=0.661$ bits. Shrinking $D$ closes the difference:
the gap (26.14) is $1.029$ bits at $D=0.05$ and $1.147$ bits at $D=0.005$, against the
limit $1.161$. Registration 055 checked this instance on a discretized optimizer: at
$s^2=0.2$, $D=0.25$ it found $L_A=0.3389$, $L_{AB}=1.3383$ and a tax gap of $0.6605$
bits against the predicted $0.3390$, $1.3390$ and $0.6610$.

## What is prior work and what the record found no prior for

The novelty record (`paper/complementarity-tax-NOVELTY.md`, four independent searches,
2026-08-03) rescoped the note. After the reduction to the read plane, the rate floor is
the Gaussian evaluation of Gray's 1973 conditional rate-distortion lower bound, and the
exactness condition is the low-distortion branch of the bivariate individual-distortion
problem: Xiao and Luo 2005, Lapidoth and Tinguely 2010, and the semidefinite-condition
literature (Stylianou and coauthors 2021, Chen and coauthors 2026). The book attributes
both and keeps the proofs for completeness. The Xiao and Luo paper was checked through two
restatements, not at the source. The record found no prior, under its recorded queries,
for the tax quantity, for the packaging of two rank-one reads through $\kappa$, and for
the whole work side (the conditional floor, the discount identity, the tax gap). That is
absence under those queries, not a proof of novelty. One literature chore is open:
the full text of Kastner and Schlatter 2024, which could not be retrieved.

The floor (26.6) has the shape of an uncertainty relation, a product of two precisions
bounded below. The note claims no quantum content for it: the resource is description
rate and the obstruction is statistical.

## The tax measured on stored records

Two registrations measured the gap between rate tax and work tax on codebook records,
with the decode-threshold instrument of rows GO-7 to GO-9 (Chapter 25), each sealed with a logged pilot and
run once. A record is the index of a codeword in a random codebook. The eraser is given a hash
of that index, called a bin, of $r_b$ bits per symbol, together with its context, and
tries to recover the record by maximum a posteriori decoding. The decode threshold is
the binning rate at which the error rate of that decoding crosses $0.25$; it estimates
how many bits of the record the context does not supply. The joint record is the pair of
the two consumers' records. The operational taxes apply (26.5) to thresholds, without a
context for the rate tax and with it for the work tax.

In registration 058 the source is the Gaussian instance of (26.13), with block length
12, $2^{10}$ codewords and 400 trials. The records came out at distortion
$\hat d=0.401$ for consumer $A$. Without a context the thresholds were $0.802$ for $A$,
$0.806$ for $B$ and $1.550$ for the joint record, so the operational rate tax is
$1.550-0.806=0.743$ bits. With the context at $s^2=0.2$ they were $0.420$, $0.805$ and
$1.282$, so the operational work tax is $1.282-0.805=0.477$ bits and the gap is
$0.743-0.477=0.266$ bits. The prediction (26.14) at the measured distortion is
$\tfrac12\log_2\bigl(1/(0.2+0.8\times0.401)\bigr)=0.470$ bits. At $s^2=0.5$ the joint
threshold was $1.450$, the gap $0.094$ bits, and the prediction $0.257$ bits. Consumer
$B$'s threshold moved by $0.001$ and $0.005$ when the context was supplied.

Registration 059 repeats the design on a binary source: two independent fair bits per
symbol, one read by each consumer, with context $S=U\oplus W$ for the first bit $U$ and
$W$ a Bernoulli bit of crossover $q$. The record's bit, the source bit and the context
form a cascade of two binary symmetric channels with crossovers $\hat d$ and $q$, so
the information the context holds about the record is one minus the binary entropy of
the combined crossover, and the predicted gap is

$$
\mathrm{GAP}_{\mathrm{pred}}(q)=1-h_2(\hat d\ast q),\qquad a\ast q=a(1-q)+q(1-a), \tag{26.15}
$$

with $h_2$ the binary entropy in bits. The registration derived this floor before its
seal. With block length 24, $2^{13}$ codewords and 400 trials the records came out at
$\hat d=0.131$. The thresholds without a context were $0.508$, $0.514$ and $1.021$
(rate tax $0.507$ bits). With the context at $q=0.1$ the joint threshold was $0.814$
and the gap $0.207$ bits, against a prediction of
$1-h_2(0.131\ast0.1)=1-h_2(0.205)=0.268$ bits. At $q=0.25$ the gap was $0.043$ bits
against $0.100$.

| Registration | Source | Predicted gap | Measured gap | Fraction of prediction | Mismatched-context null |
|---|---|---|---|---|---|
| 058 | Gaussian, orthogonal reads | $\tfrac12\log_2\bigl(1/(s^2+(1-s^2)\hat d)\bigr)$ | $0.266$, $0.094$ bits at $s^2=0.2$, $0.5$ | $0.57$, $0.37$ | within $\pm0.003$ |
| 059 | binary | $1-h_2(\hat d\ast q)$ | $0.207$, $0.043$ bits at $q=0.1$, $0.25$ | $0.77$, $0.43$ | $0.001$, $-0.002$ |

Both runs passed 6 of 6
gates. The measured gap is monotone in context quality and zero for a mismatched context
[`[replicated]` on two source families, ledger row GO-10, registrations 058 and 059].
The mismatched context is a shuffled copy with no relation to the source.
The instrument realized between $0.37$ and $0.77$ of the predicted gap, not all of it;
the Gaussian strong-side fraction matches the $0.56$ of row GO-9. In both runs the joint
eraser put its bin bits on the record its context cannot resolve, which the row reports
and does not gate. The pilots changed the gates before sealing: 058's tracking gate was
reshaped to a fraction window, and for 059 an instrument crash was fixed and two bars
were calibrated on the pilot, all disclosed in the registrations.

One unregistered check belongs beside these, and it is negative. A note of 2026-09-10
(`paper/GO10-GET-G4-EXACTNESS-NOTE.md`, exploratory, with no registration and no claim)
asked whether the exactness condition (26.7) holds on the committed data of another
programme's experiment, in which several evaluators read one shared representation. The
condition failed in 5,328 of 5,328 pairwise instances, because the leading read
directions there are strongly aligned (median $\lvert\cos\theta\rvert$ of $0.73$), so
on that data the closed form is a lower envelope only. The note records that its two
earlier passes were wrong and are withdrawn, that the check does not explain the
experiment it was aimed at, and that no exactness theorem for reads of rank above one
exists in the corpus, so the computation is a diagnostic only.

![Figure 26.4](figures/ch26_fig4.svg)

*Figure 26.4. The gap between rate tax and work tax, predicted and measured on stored codebook records [replicated], registrations 058 (Gaussian, left) and 059 (binary, right). Each curve is the prediction as a function of the record's distortion, (26.14) on the left and (26.15) on the right. The dashed vertical line is the distortion the records actually had, 0.401 and 0.131. On that line the filled dots are the measured gaps, and the grey dot at zero is the gap with a mismatched context, which is within 0.003 of zero in all four runs. The measured gaps lie below their curves: the instrument realized 0.57 and 0.37 of the Gaussian prediction and 0.77 and 0.43 of the binary one.*

## GO-11: the exact conditional function for one rank-one read

Theorem and conjecture numbers from here to the end of the chapter are those of the GO-11
manuscript (`paper/go11-conditional-region.tex`, v0.11), not of this book.

The floors of GO-10 leave the exact region open. One identity organizes it. For any
description $\hat X$ with $\hat X - X - S$,

$$
I(X;\hat X)-I(X;\hat X\mid S)=I(\hat X;S), \tag{26.16}
$$

so the reset content of a description is its rate less what the context already knows
about the description itself. The manuscript
attributes this chain-rule identity: it is used inside Paper V's proof and is working
knowledge in the secure-source-coding literature.

The first result shows that this changes the answer already for one consumer. Take
$X\sim\mathcal N(0,I_2)$, the read $Y=X_1$ and the context $S=X_1+X_2$, which is a
function of the source. A record that encodes the read alone pays the scalar value of
Chapter 25 for a context of squared correlation one half. A record allowed to use both
coordinates pays less (Proposition 1):

$$
L_{\mathrm{marg}}(D)=\tfrac12\log_2\frac{1+D}{2D},\qquad
L_{\mathrm{vec}}(D)=\tfrac12\log_2^{+}\frac{1}{2D},\qquad
L_{\mathrm{marg}}-L_{\mathrm{vec}}=\tfrac12\log_2(1+D)\ \ \text{for }D\le\tfrac12 . \tag{26.17}
$$

$L_{\mathrm{vec}}$ is Gray's conditional rate-distortion function of the pair $(Y,S)$,
the cost when the encoder sees the context. It is attained for $D\le\tfrac12$ by
$\hat Y=(1-D)X_1+DX_2+N$ with $N\sim\mathcal N(0,D(1-2D))$, and for $D\ge\tfrac12$ by
$\hat Y=S/2$, which is a function of the context and so has zero reset content. The
converse is one line: any admissible record induces a channel that is feasible for
Gray's problem at the same distortion. An encoder that sees $X$ can compute any context that is a function of $X$, so the
Markov chain costs nothing there. At $D=0.25$ the two values are $\tfrac12\log_2(1.25/0.5)=0.661$ bits and
$\tfrac12\log_2 2=0.500$ bits; these are the targets of registration 061 below.

The general case splits the context into a part the encoder can compute and a part it
cannot. Take one consumer with read $Y=w^{\mathsf T}X$, normalized to unit variance, and a context
$S=V+U$, where $V$ is a unit-variance linear function of $X$ with $\rho=\mathbb E[YV]$,
$\lvert\rho\rvert\lt1$, and $U\sim\mathcal N(0,\tau^2)$ is independent noise. $V$ is the
part of the context the encoder can compute. Theorem 1 (pair sufficiency): the channel may
depend on $X$ only through $(Y,V)$, so in any dimension the problem depends on
$(\rho,\tau^2)$ alone. The proof resamples. Given any admissible record, draw a new one
from its conditional law given $T=(Y,V)$ with fresh randomness. The pair $(T,\hat Y)$
keeps its joint law, so the distortion is unchanged; $S$ depends on everything else only
through $V$, so the triple $(T,\hat Y,S)$ keeps its law as well; and the new record is
independent of the rest of $X$ given $T$, so its reset content is $I(T;\hat Y\mid S)$,
which is at most the original $I(X;\hat Y\mid S)$.

Theorem 2: with $s=1+\tau^2$ (not the $s^2$ of the instance
above), for $0\lt D\lt1$ the minimum of $I(X;\hat Y\mid S)$ subject to
$\mathbb E(Y-\hat Y)^2\le D$ is

$$
L(D)=\tfrac12\log_2 g^\star,\qquad
g^\star=\text{the larger root of }\ D\,s\,g^2-(D+s-\rho^2)\,g+(1-\rho^2)=0 . \tag{26.18}
$$

Since the quadratic equals $(D-1)\tau^2\lt0$ at $g=1$, exactly one root exceeds $1$. The
optimum is attained by a Gaussian record that mixes the read with the computable part of
the context,

$$
\hat Y=aY+bV+N,\qquad a=\frac{g^\star-1}{g^\star},\qquad
b=\frac{(g^\star-1)\,\rho}{g^\star\,(g^\star s-1)},\qquad
N\sim\mathcal N\Bigl(0,\ \frac{Q_1}{g^\star-1}\Bigr), \tag{26.19}
$$

with $Q_1=a^2+b^2+2ab\rho-(a\rho+b)^2/s$ the variance of $aY+bV$ given $S$. The
coefficient $b$ is the tilt: it is nonzero whenever $\rho\ne0$.

The converse, as the manuscript proves it, works with three second moments of an
arbitrary record: $c=\mathbb E[Y\hat Y]$, $q=\mathbb E[V\hat Y]$ and
$v=\operatorname{Var}\hat Y$. The independence of the noise $U$ forces
$\mathbb E[S\hat Y]=q$. The reset content is at least the Gaussian value computed from
the error covariance $\Sigma_e$ of the best linear estimate of $T$ from $(\hat Y,S)$,
by entropy maximization, whatever the record's alphabet. The step that closes the
argument is a determinant identity. In the variables $(a,b)$ defined by the regression
of $\hat Y$ on $T$ and $n=v-(a^2+b^2+2ab\rho)$,

$$
\frac{\det\Sigma_{T\mid S}}{\det\Sigma_e}=\frac{\operatorname{Var}(aY+bV\mid S)+n}{n}, \tag{26.20}
$$

so the bound for an arbitrary record with those moments equals the reset content of the
linear Gaussian record $aY+bV+N$ with $\operatorname{Var}N=n$. Minimizing over moments
is then minimizing over linear Gaussian records, a problem in two variables whose
stationary point is (26.19). The first draft left this last minimization numerical; a
fresh-context pass closed it analytically.

The value reduces to the classical $1/D$ at $\rho=0$, to Gray's conditional function as
$\tau^2\to0$, and to Steinberg's scalar common-reconstruction corner as $\rho^2\to1$.
[`[replicated]`, ledger row GO-11; harness 060 passed 6 of 6, the quadratic against
direct optimization to $2.0\times10^{-13}$.] The row calls this the first vector-Gaussian
function of common-reconstruction type; the targeted search found none in print. The
attribution is recorded with it: the chain-rule identity (26.16)
and the one-constraint region are Paper V's
or folklore, and the scalar single-distortion instance of the frontier is prior work
(Wang and coauthors; Günlü and coauthors for the conditional coordinate under
degradedness).

**Worked example 3 (an illustration, not a measurement).** Take $\rho^2=0.75$,
$\tau^2=0.5$ and $D=0.3$, so $s=1.5$. The quadratic of (26.18) is
$0.45\,g^2-1.05\,g+0.25=0$. Its discriminant is $1.05^2-4\times0.45\times0.25=0.6525$,
with square root $0.8078$, so

$$
g^\star=\frac{1.05+0.8078}{0.9}=2.0642,\qquad L=\tfrac12\log_2 2.0642=0.5228\ \text{bits}.
$$

The single-consumer form of the floor (26.11) is
$\tfrac12\log_2(\operatorname{Var}(Y\mid S)/D)$ with
$\operatorname{Var}(Y\mid S)=1-\rho^2/s=0.5$, which is
$\tfrac12\log_2(0.5/0.3)=0.3685$ bits: the exact value is $0.1543$ bits above the floor.
A record that encodes the read alone pays the scalar value for the pair $(Y,S)$,
$\tfrac12\log_2\bigl((0.7\times0.5+0.3)/0.3\bigr)=\tfrac12\log_2 2.1667=0.5577$ bits: the
tilt saves $0.0349$ bits. And the instance $(\rho^2,\tau^2)=(0.5,0)$ of (26.17) has the
same joint law of read and context (squared correlation $0.5$) and costs $0.3685$ bits,
the floor itself. So two problems with the same law of $(Y,S)$ have different answers,
$0.5228$ and $0.3685$ bits at $D=0.3$, and $1.2105$ and $1.1610$ bits at $D=0.1$
(Figure 26.5). The exact function depends on how the context divides into a computable
part and noise, and not only on how informative the context is.

The drafting record carries two catches (verification addenda 1 to 8 of
`paper/go11-conditional-region-NOVELTY.md`). The draft stated a cubic; the fresh-context
pass showed one factor spurious, reduced it to the quadratic, proved uniqueness and closed
the converse analytically. The draft also claimed that Theorem 2 settled the whole
frontier. That was an overclaim, and correcting it produced the next result.

![Figure 26.5](figures/ch26_fig5.svg)

*Figure 26.5. The reset content of one consumer against distortion, for three situations in which the read and the context have the same joint law (squared correlation one half). Top curve: the record encodes the read alone. Bottom curve: the context is a function of the source, and the optimal record attains Gray's conditional function, which is zero from distortion 0.5 upward. Middle curve: Theorem 2, equation (26.18), for squared correlation 0.75 with the computable part of the context and noise variance 0.5. The curves differ although the law of the read and the context is the same, so the reset content is not a function of that law.*

## The frontier: two water levels and two corners

Theorem 3 gives the whole rate-work region for $\rho^2\in(0,1)$, $\tau^2\gt0$, $0\lt D\lt1$. Its
Pareto frontier is traced by a weight $\alpha\in[0,1]$ on the rate, through channels $\hat Y=aY+bV+N$,
$N\sim\mathcal N(0,n)$, solving

$$
a=1-\alpha\gamma_0-(1-\alpha)\gamma_1,\qquad
m=\frac{a\rho}{s-(1-\alpha)\gamma_1},\qquad b=(1-\alpha)\gamma_1 m, \tag{26.21}
$$

$$
n=D-h(a,b),\qquad \gamma_0=\frac{n}{Q_0+n},\qquad \gamma_1=\frac{n}{Q_1+n}, \tag{26.22}
$$

with $h=(1-a)^2-2(1-a)b\rho+b^2$ the part of the distortion that comes from the
coefficients, $Q_0=a^2+b^2+2ab\rho$ the variance of $aY+bV$ and
$Q_1=Q_0-(a\rho+b)^2/s$ its variance given $S$. The frontier point is

$$
(R,L)=\Bigl(\tfrac12\log_2\frac{1}{\gamma_0},\ \tfrac12\log_2\frac{1}{\gamma_1}\Bigr), \tag{26.23}
$$

two water levels, one per coordinate: $\gamma_0$ is the share of the record's variance
that is noise, and $\gamma_1$ is the same share as the eraser sees it. The proof reuses
the moment method of Theorem 2. Both coordinates are convex in the channel, so
minimizing $\alpha R+(1-\alpha)L$ traces the whole frontier. Both coordinates are
bounded below by Gaussian values on the same three moments, the identity (26.20) and
its unconditioned twin turn those bounds into $\tfrac12\log_2((Q_0+n)/n)$ and
$\tfrac12\log_2((Q_1+n)/n)$, and the stationarity conditions of the weighted sum reduce
to (26.21) and (26.22). A later proposition proves the minimizer unique at every weight.

At $\alpha=1$ the system gives $b=0$, $a=1-D$ and $R=\tfrac12\log_2(1/D)$, the classical
channel, which ignores the context. Its reset content has the closed form

$$
L(1)=\tfrac12\log_2\frac{(1-D)(1-\rho^2/s)+D}{D}, \tag{26.24}
$$

the scalar value of Chapter 25 for the pair $(Y,S)$. At $\alpha=0$ the system gives the
channel (26.19) of Theorem 2, with $b\ne0$. The rate-optimal moments are unique with
$b=0$ and the work-optimal moments are unique with $b\ne0$, so whenever the context is
misaligned, $\rho^2\in(0,1)$, no channel attains both corners.

For the numbers of worked example 3, $(\rho^2,\tau^2,D)=(0.75,0.5,0.3)$, the corners
are these. The rate-optimal channel has $a=0.7$, $b=0$, rate
$\tfrac12\log_2(1/0.3)=0.8685$ bits and, by (26.24), reset content $0.5577$ bits. The
work-optimal channel has $a=0.5155$, $b=0.2130$, reset content $0.5228$ bits and rate
$0.9085$ bits. The two excesses are $0.9085-0.8685=0.0400$ bits of rate and
$0.5577-0.5228=0.0349$ bits of reset content (Figure 26.6). At the middle weight the
system gives $(0.8772,0.5328)$, a value harness 063 checks. The single-corner region of
Paper V's scalar case (Chapter 25) is exactly the
alignment degeneracy ($\rho^2\to1$, or $\rho=0$). [`[replicated]`, ledger row GO-11,
harness 060: corner excesses exact.]

![Figure 26.6](figures/ch26_fig6.svg)

*Figure 26.6. The rate and reset-content frontier of one consumer for squared correlation 0.75, context noise variance 0.5 and distortion 0.3, computed from the two-water-level system (26.21) to (26.23). Points above and to the right of the curve are achievable. The upper left end is the rate-optimal channel, which ignores the context direction (b = 0). The lower right end is the work-optimal channel of Theorem 2, which mixes in the computable part of the context (b = 0.213). The hollow marker is the pair of the two minima, which no channel attains: the frontier misses it by 0.0400 bits of rate at one end and 0.0349 bits of reset content at the other.*

## Two consumers, and the correction of Conjecture 3

For two rank-one consumers and a scalar context, Theorems 4 and 5 reduce the problem to
the triple $T=(Y_A,Y_B,V)$ and show that Gaussian channels $\hat{\mathbf Y}=AT+N$ exhaust
the region. With $\Sigma_T$ the covariance of the triple, $\Sigma_{T\mid S}$ its
covariance given the context and $N\sim\mathcal N(0,\Sigma_N)$, the two coordinates of
a channel are

$$
R=\tfrac12\log_2\frac{\det(A\Sigma_TA^{\mathsf T}+\Sigma_N)}{\det\Sigma_N},\qquad
L=\tfrac12\log_2\frac{\det(A\Sigma_{T\mid S}A^{\mathsf T}+\Sigma_N)}{\det\Sigma_N}, \tag{26.25}
$$

subject to the two distortion budgets. The matrix $A$ is $2\times3$ and $\Sigma_N$ is
symmetric $2\times2$, which makes a nine-parameter matrix program. The reduction to the
triple is the resampling proof of Theorem 1, and the converse is the moment method with
the determinant identities in matrix form. The conjectured scalar water-filling for two
consumers was withdrawn: none emerged. From the program the GO-10 gap formula (26.14) is
derived, not assumed: for orthogonal reads and a context aligned with consumer $A$ the
region is a single corner at $(R_A+R_B,\ L_A+L_B)$, because the context and consumer
$A$'s read are jointly independent of consumer $B$'s read. Harness 060 solved the
program at the instance of worked example 2 and found $R=2.0000$, $L=1.3390$ and a tax
gap of $0.6610$ bits, the values computed there by hand (060: anchors to 4 decimals).

Conjecture 3 guessed that the work floor is attained when
$\Delta=\mathrm{diag}(D_A,D_B)\preceq\Sigma_{Y\mid S}$. Theorem 6 corrects it. With
$\beta=\operatorname{Cov}(Y,V)$ and $\Sigma_{Y\mid V}=\Sigma_Y-\beta\beta^{\mathsf T}$, the
floor $\tfrac12\log_2(\det\Sigma_{Y\mid S}/\det\Delta)$ is attained if and only if

$$
\text{(a)}\ \ \tau^2=0\ \text{ and }\ \Delta\preceq\Sigma_{Y\mid V},
\qquad\text{or}\qquad
\text{(b)}\ \ \beta=0\ \text{ and }\ \Delta\preceq\Sigma_Y . \tag{26.26}
$$

The context must be computable from $X$ and satisfy the semidefinite condition, or be
blind to the read plane. The matrix that matters is the encoder-accessible
$\Sigma_{Y\mid V}$, not $\Sigma_{Y\mid S}$. The proof of necessity reads off what
equality in the floor requires: the error $Z=Y-\hat{\mathbf Y}$ must have covariance
$\Delta$ and be uncorrelated with both the record and the context, and the record must
carry nothing about $V$ beyond what the read plane and the context carry. With those
moments fixed, the last requirement holds only if $\beta=0$ or $\tau^2=0$. Sufficiency
in case (a) is the backward construction of (26.7) with an error uncorrelated with $V$,
which exists exactly when $\Delta\preceq\Sigma_{Y\mid V}$. In every other case the floor
is strict. On the misaligned branch ($\tau^2\gt0$, $\beta\ne0$) with
$\Delta\prec\Sigma_{Y\mid V}$ the same construction bounds the deficit:

$$
0\ \lt\ L_{\min}-\tfrac12\log_2\frac{\det\Sigma_{Y\mid S}}{\det\Delta}\ \le\
\tfrac12\log_2\frac{\det\bigl(I-\Sigma_{Y\mid S}^{-1}\Delta\bigr)}{\det\bigl(I-\Sigma_{Y\mid V}^{-1}\Delta\bigr)}, \tag{26.27}
$$

and the right side tends to zero as $\Delta\to0$. [`[replicated]`, ledger row GO-11.]
For one consumer the theorem says the floor is attained if and only if $\rho\tau=0$,
and worked example 3 shows the mechanism: substituting the floor's value
$g_f=(s-\rho^2)/(Ds)$ into the quadratic of (26.18) gives $-\rho^2\tau^2/s$, which is
$-0.25$ there, so the root $g^\star$ lies strictly above $g_f$. Worked example 2 also meets neither case of (26.26) ($\tau^2=0.25$, and the context is
correlated with consumer $A$'s read), and its floor was strict by $0.500$ bits. At the two-consumer test instance of
harness 060 the gap between the program's least reset content and the floor was
$0.0664$, $0.0187$ and $0.0053$ bits at $D_A=D_B=0.3$, $0.1$ and $0.03$: positive and
shrinking, as (26.27) requires.

## Theorems 7 to 10

- **Theorem 7** (vector context, one rank-one read). After whitening
  ($\Sigma_T\to I$, $\Sigma_{T\mid S}\to\Lambda$, read direction $y_0$), the frontier is
  the generalized two-water-level system
  $u=\bigl(1-\alpha\gamma_0-(1-\alpha)\gamma_1\bigr)\bigl[(1-(1-\alpha)\gamma_1)I+(1-\alpha)\gamma_1\Lambda\bigr]^{-1}y_0$,
  $n=D-\lvert y_0-u\rvert^2$.
- **Theorem 8** (higher-rank reads). The region is a matrix program. It decomposes
  exactly into per-mode Theorem 7 systems when $\Sigma_T$ and $\Sigma_{T\mid S}$ are
  simultaneously block-diagonal. A companion proposition proves the minimizer unique at
  every interior $\alpha$ by matrix convexity, which retires a hedge in Theorem 3.
- **Theorem 9** (the frontier system for two consumers). The water levels become
  $2\times2$ matrices $M_0,M_1$. With $w\in[0,1]$ the weight on rate, $\Sigma_N$ the channel
  noise covariance and $\mu$ the distortion multipliers, and assuming an optimum is attained
  with $\Sigma_N\succ0$, every Pareto-optimal channel satisfies

$$
\Sigma_N^{-1}=wM_0^{-1}+(1-w)M_1^{-1}+\mathrm{diag}(\mu), \tag{26.28}
$$

  off-diagonal entry included;
  at $w=1$, where the two-consumer rate floor is exact, $\mu_i=1/D_i$ with no
  symmetry assumption. The frontier is contained in
  the solution set; the theorem does not claim the converse.
- **Theorem 10** (binary pair). For a doubly symmetric binary pair with
  $\Pr[Y\ne V]=p$ and $S=V\oplus\mathrm{Bern}(q)$, the conditional function is

$$
L(D)=h_2(u)-(1-p)\,h_2(d_0)-p\,h_2(d_1),\qquad u=a\ast q,\qquad a=(1-p)d_0+p(1-d_1), \tag{26.29}
$$

  where
  $(d_0,d_1)$ solves $(1-p)d_0+p\,d_1=D$ and the tilt equation
  $\ell(d_0)-\ell(d_1)=2(1-2q)\,\ell(u)$, $\ell(x)=\ln\frac{1-x}{x}$. Here $d_0$ and
  $d_1$ are the record's error rates when $Y$ and $V$ agree and when they disagree,
  $a=\Pr[\hat Y\ne V]$ and $u=\Pr[\hat Y\ne S]$. The discount is
  exactly $1-h_2(u)$, which is (26.16) in closed form. The proof is elementary: the
  reset content is convex in the channel, a global bit flip is a symmetry of the
  problem, so an optimum exists in the two-parameter symmetric family, and on that
  family the tilt equation is the stationarity condition of a convex function.

All four are `[replicated]` under ledger row GO-11. Harness 064 passed 6 of 6 on
Theorems 9 and 10 (the off-diagonal identity to $1.3\times10^{-7}$, the binary
certificates to $3.4\times10^{-14}$). Harness 063 covers Theorems 7, 8 and uniqueness;
its pass (6 of 6) is recorded in `claims/REGISTRY-ACCOUNTING.md`, while the ledger
row's result cell lists no outcome for it.

## The encoder tilt measured

Theorem 2's optimal record is tilted toward the computable part of the context. Two
registrations tested this at matched consumer distortion, comparing a tilted record with
one that encodes the read alone. Registration 061 uses the instance of (26.17) at
$D=0.25$, where the read-only record should carry $0.661$ bits of reset content and the
tilted record $0.500$ bits. Registration 062 uses the binary pair of Theorem 10 with
$p=0.25$, $D=0.2$ and a noiseless context. By (26.29) at $q=0$ the tilted record's
target is $h_2(0.25)-h_2(0.2)=0.8113-0.7219=0.0894$ bits. The read-only record has rate
$1-h_2(0.2)=0.2781$ bits and a discount of $1-h_2(0.2\ast0.25)=1-h_2(0.35)=0.0659$
bits, hence a target of $0.2121$ bits.

| Registration | Source | Tilt advantage | Content of tilted record | Content of read-only record | Blind probe |
|---|---|---|---|---|---|
| 061 | Gaussian | $0.595$ bits per symbol | $0.621$ against Gray floor $0.500$ | $1.015$ against Steinberg $0.661$ | $0.000$ |
| 062 | binary | $0.5214$ against committed $0.5203$ | target $0.0894=h_2(p)-h_2(D)$ | target $0.2121$ | $0.000$ |

The tilt advantage is the tilted record's context discount minus the read-only
record's, each discount being the drop in decode threshold when the context is
supplied. In 061 the discounts were $0.679$ and $0.085$ bits.
Both passed 6 of 6: the encoder-side tilt holds on two source families [`[replicated]`,
ledger row GO-11, registrations 061 and 062]. The blind probe is a record built to have
zero coupling with the context; its dependence on the context measured $0.000$. The
qualifications sit beside these numbers. The tilt costs rate, a premium of $0.161$ bits
in 061, reported and not gated. The Gaussian advantage of $0.595$ exceeds the
asymptotic prediction $0.3219$ of registration 061, whose pilot note attributes this to
the read-only record realizing its content slowly at finite block length ($1.015$
against $0.661$). The first 061 pilot exposed three gate defects, restated before
sealing. Theorem 10 later derived the noisy-context discount that 062 had reported
without a formula. The record that is optimal for the noiseless context has
$a=(p-D)/(1-2D)=0.05/0.6=1/12$; under a context of crossover $0.1$ its discount is
$1-h_2(\tfrac1{12}\ast0.1)$, and $\tfrac1{12}\times0.9+\tfrac{11}{12}\times0.1=\tfrac16$,
so the derived value is $1-h_2(1/6)=0.3500$ against $0.3432$ measured.

## What is still open

- The full text of Kastner and Schlatter 2024 is unread (GO-10 row, open chore). The
  Xiao and Luo 2005 primary is also unretrieved (novelty record).
- The $\theta$ sweep of the rate tax is unregistered, at most `[exploratory]`.
- Uniqueness of Theorem 9's system was open in the manuscript; the GO-13 row records it
  resolved by a moment-convexity lemma (registration 074), in a row of class
  `[demonstrated]`.
- Whether decode thresholds track the exact frontier, and what the unrealized fraction
  ($0.37$ to $0.77$ realized) is made of, is posed in the manuscript and not registered.
- The strict-floor deficits of Theorem 6 are below the instrument's resolution and were
  not gated (registration 061).
- No exactness condition for reads of rank above one has been written. The check of
  (26.7) on another programme's data is unregistered and supports no claim.
- The GO-11 theorems have fresh-context passes and sealed harnesses but no `[proved]`
  row. The dynamic extension is Chapter 27.
