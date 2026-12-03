# Chapter 28 — The Adversarial Observer

Every observer so far has been one the encoder works for. Chapter 24 added a second
party, a holder that learns from the description without decoding it, but that holder
is passive: it has a fixed map, it does not choose what to look at, and its gain is
charged as a conditional mutual information (the leakage coordinate of secure source
coding, Villard and Piantanida 2013, Ekrem and Ulukus 2013). This chapter reports the
case in which the second party is an adversary. It reads the encoder's own record
through a read operator of rank at most $k$, it chooses that operator, and what it
resolves becomes the encoder's loss. The same record is also the instrument by which
the encoder earns its value, so the encoder cannot simply stay silent.

The material is ledger row GO-16, and the row's class cell is split. I give the split
first, because every statement below carries one of its parts. Theorem, corollary and
conjecture numbers in this chapter are those of the GO-16 statement
(`paper/go16-adversarial-observer.tex`), not of this book.

- Theorems 1 and 2 at their scope, and the measured discrete twin: `[predicted]`
  (ledger row GO-16, registrations 090 and 091).
- Theorem 3 as sealed in registration 090: `[refuted]` (ledger row NEG-17,
  verification incident VI-30).
- Theorem 3 as corrected: netted by `experiments/verify_go16_diagonal.py` (9/9, run
  in continuous integration), ungoverned, and not re-registered (VI-30, VI-33,
  VI-35). It has no class of its own.
- The campaign as a whole: `[exploratory]`, pending an operational face. Until
  2026-11-21 the row's status read "theorems netted"; VI-35 corrected that.

Three terms recur. A statement is **governed** when a registration sealed before the
run names the harness, the seed and the pass bars. It is **netted** when a committed
numerical harness, built to fail if the statement is false, passes; a net can refute a
statement and cannot prove one. A **fresh-context pass** is a re-derivation by a
verifier that has not seen the working of the session that wrote the proof.

## The disclosure game

A private type $X\sim\mathcal N(0,I_n)$ is known to the encoder. The encoder commits
to a record

$$ A = FX + W,\qquad W\sim\mathcal N(0,\Sigma_w)\ \text{independent of } X, \tag{28.1} $$

with $F\in\mathbb R^{m\times n}$ the gain the encoder applies to its type and
$\Sigma_w\succeq0$ the covariance of noise it adds on purpose, which this chapter
calls **dither**. A matrix $S\in\mathbb R^{m\times n}$ is the value-ideal policy, the
record the encoder would keep if nobody were reading. (In this chapter $S$ is that
matrix, following the row and the paper. It is not the holder of Chapter 24.) The
value loss charges the distance of the gain from $S$ and the noise power:

$$ L_{\mathrm{val}} = \lVert F-S\rVert_F^2 + \operatorname{tr}\Sigma_w . \tag{28.2} $$

Here $\lVert\cdot\rVert_F$ is the Frobenius norm, the root of the sum of squared
entries. The reader picks a read $\Theta\in\mathbb R^{k\times m}$ of rank $k$, taken
without loss of generality with $\Theta\Theta^\top=I_k$, observes $Y=\Theta A$, and
exploits $Z=HX$, where $H$ is a fixed matrix that says which combinations of the type
the reader can turn into the encoder's loss. Write $N=FF^\top+\Sigma_w$ for the
covariance of the record. The leakage is the variance of $Z$ that the read resolves,

$$ R(\Theta)=\operatorname{tr}\operatorname{Cov}\big(\mathbb E[Z\mid Y]\big)
   =\operatorname{tr}\Big((\Theta N\Theta^\top)^{-1}\,\Theta F M F^\top\Theta^\top\Big),
   \qquad M=H^\top H . \tag{28.3} $$

The second form is Gaussian conditioning: $\operatorname{Cov}(X,Y)=F^\top\Theta^\top$
and $\operatorname{Cov}(Y)=\Theta N\Theta^\top$, so
$\mathbb E[Z\mid Y]=HF^\top\Theta^\top(\Theta N\Theta^\top)^{-1}Y$. The paper cites this
step as standard and it is not among the machine-checked lemmas. With $\lambda\gt0$
the price of a unit of leakage, the encoder, committing first, minimizes

$$ J(F,\Sigma_w) = L_{\mathrm{val}} + \lambda\max_{\Theta}R(\Theta;F,\Sigma_w). \tag{28.4} $$

I call $M$ the exploit weight and $\Sigma_S=S^\top S$ the value weight. The paper
restricts to policies with $N\succ0$ and treats a singular $N$ as the limit of
$N+\varepsilon I$.

The reader's best value has a classical form. Substituting
$U=N^{1/2}\Theta^\top(\Theta N\Theta^\top)^{-1/2}$, which has orthonormal columns,
turns (28.3) into $\operatorname{tr}(U^\top GU)$, and Ky Fan's maximum principle says
the largest value of that trace over $k$ orthonormal columns is the sum of the $k$
largest eigenvalues:

$$ \max_\Theta R(\Theta)=\sum_{i=1}^{k}\lambda_i(G)=\lVert G\rVert_{(k)},\qquad
   G=N^{-1/2}FMF^\top N^{-1/2}. \tag{28.5} $$

Here $\lambda_1(G)\ge\lambda_2(G)\ge\dots$ are the eigenvalues in decreasing order and
$\lVert\cdot\rVert_{(k)}$ is my notation for the sum of the first $k$. The maximum is
attained on the span of the top $k$ eigenvectors, and it stops growing with $k$ once
$k$ exceeds the rank of $HF^\top$.

![Figure 28.1](figures/ch28_fig1.svg)

*Figure 28.1. A schematic of the disclosure game. The encoder holds a private type X and commits to a record A = FX + W, with a gain F and added noise W. Two parties read the same record. The value functional charges the record for departing from the value-ideal policy S and for the noise. The adversary reads k directions of the record, chosen after the policy is fixed, and the variance it resolves of the exploitable combination HX is charged at price lambda. The encoder minimizes the sum of the two charges. Schematic of the definitions (28.1) to (28.4); it shows no measurement.*

## Theorem 1: leakage depends on the policy only through $K$

The **revelation operator** is

$$ K = F^\top N^{-1}F,\qquad \operatorname{Cov}(X\mid A)=I-K,\qquad 0\preceq K\preceq I . \tag{28.6} $$

It is the part of the type's unit covariance that the whole record resolves. An
eigenvalue of $K$ equal to 1 marks a direction of the type the record gives away, an
eigenvalue 0 a direction it hides, and a value between is partial revelation; in one
dimension $K=f^2/(f^2+w)$, the fraction of the record's variance that is signal.

Theorem 1 has three parts, `[predicted]` at their scope (ledger row GO-16,
registration 090; re-checked by the fresh-context audit VI-30, which found them
standing).

(i) The nonzero eigenvalues of $G$ and of $M^{1/2}KM^{1/2}$ coincide, so the priced
leakage is

$$ \lambda\max_\Theta R(\Theta)=\lambda\,\lVert M^{1/2}KM^{1/2}\rVert_{(k)} . \tag{28.7} $$

Two policies with the same $K$ leak the same.

(ii) For $m\ge n$ and $S$ of full column rank, the least value cost of achieving a
given $K$ is

$$ C(K)=\operatorname{tr}\big(S(I-K)S^\top\big)=\operatorname{tr}\big(\Sigma_S(I-K)\big), \tag{28.8} $$

attained by **shrink-and-dither**:

$$ F^\star=SK,\qquad \Sigma_w^\star=SK(I-K)S^\top,\qquad N^\star=SKS^\top . \tag{28.9} $$

The case $m\lt n$ adds a rank constraint on $K$ and is left open in the paper. For
$m\gt n$ the attaining $N^\star$ is singular and the attainment is in the limit sense
(corrected 2026-11-20, VI-30; the earlier text said the harness checks singular and
projection $K$, and it does not).

(iii) The game is therefore the convex semidefinite program

$$ \min_{0\preceq K\preceq I}\ \operatorname{tr}\big(\Sigma_S(I-K)\big)
   +\lambda\,\lVert M^{1/2}KM^{1/2}\rVert_{(k)}
   \;=\;\min_{0\preceq K\preceq I}\ \max_{W\in\mathcal W_k}\ \mathcal L(K,W), \tag{28.10} $$

with $\mathcal L(K,W)=\operatorname{tr}(\Sigma_S(I-K))+\lambda\operatorname{tr}(WM^{1/2}KM^{1/2})$
and $\mathcal W_k=\{0\preceq W\preceq I,\ \operatorname{tr}W=k\}$ the reader's mixed
attention operators. Both sets are compact and convex and $\mathcal L$ is bilinear,
so a saddle point $(K^\ast,W^\ast)$ exists.

**The argument.** For (i), put $B=N^{-1/2}F$. Then $G=BMB^\top$ and $K=B^\top B$, and
$BMB^\top$ has the same nonzero eigenvalues as $M^{1/2}B^\top BM^{1/2}$, because a
product $XY$ and the product $YX$ always share their nonzero spectrum. For the lower
bound in (ii), write $P=N^{1/2}$, so that $F=PB$ and $\Sigma_w=N-FF^\top$, and let
$T=SB^\top$ with symmetric part $Q=\tfrac12(T+T^\top)$. Expanding (28.2),

$$ L_{\mathrm{val}}=\operatorname{tr}(SS^\top)+\operatorname{tr}P^2-2\operatorname{tr}(PQ)
   \;\ge\;\operatorname{tr}(SS^\top)-\operatorname{tr}Q^2
   \;\ge\;\operatorname{tr}(SS^\top)-\operatorname{tr}(TT^\top)
   =\operatorname{tr}\big(S(I-K)S^\top\big). \tag{28.11} $$

The first inequality is $\operatorname{tr}((P-Q)^2)\ge0$. The second is
$\operatorname{tr}Q^2=\tfrac12[\operatorname{tr}T^2+\operatorname{tr}TT^\top]\le\operatorname{tr}TT^\top$,
which holds because $\operatorname{tr}TT^\top-\operatorname{tr}T^2=\tfrac12\lVert T-T^\top\rVert_F^2\ge0$.
The last step is $TT^\top=SB^\top BS^\top=SKS^\top$. For attainment, substitute (28.9):
$N^\star=SK^2S^\top+SK(I-K)S^\top=SKS^\top$ by $K^2+K(I-K)=K$, and the cost is
$\operatorname{tr}(S(I-K)^2S^\top)+\operatorname{tr}(SK(I-K)S^\top)=\operatorname{tr}(S(I-K)S^\top)$
by $(I-K)^2+K(I-K)=I-K$. That the policy (28.9) has revelation operator $K$ is a
computation with the singular value decomposition of $S$, which uses the full column
rank. For (iii), the sum of the $k$ largest eigenvalues of a symmetric matrix $G$ is
$\max_{W\in\mathcal W_k}\operatorname{tr}(WG)$ (Ky Fan again), a maximum of linear
functions and therefore convex; a linear term plus a convex term is convex, and a
bilinear function on two compact convex sets has a saddle point (von Neumann, Sion).
The two ring identities and the two trace inequalities are machine-checked (see
"Machine checking" below). The spectrum coincidence, the singular value step, Ky
Fan's principle and saddle existence are cited as standard and are not formalized.

**Worked example 1: one contested coordinate.** This is an illustration of the
definitions, computed by hand; the same instance is the exact two-coordinate example
of the governed harness. Take $n=m=2$, $S=\operatorname{diag}(1,\sqrt2)$ so that
$\Sigma_S=\operatorname{diag}(1,2)$, $M=\operatorname{diag}(4,1)$, $\lambda=1$ and
$k=1$. Choose $K=\operatorname{diag}(\tfrac14,1)$. Then (28.9) gives
$F^\star=\operatorname{diag}(\tfrac14,\sqrt2)$,
$\Sigma_w^\star=\operatorname{diag}(1\cdot\tfrac14\cdot\tfrac34,\,0)=\operatorname{diag}(\tfrac{3}{16},0)$
and $N^\star=\operatorname{diag}(\tfrac1{16}+\tfrac3{16},\,2)=\operatorname{diag}(\tfrac14,2)$.
Check (28.6): $F^{\star\top}N^{\star-1}F^\star=\operatorname{diag}(\tfrac1{16}/\tfrac14,\,2/2)=\operatorname{diag}(\tfrac14,1)$.
The value loss (28.2) is $(\tfrac14-1)^2+\tfrac3{16}=\tfrac9{16}+\tfrac3{16}=\tfrac34$,
and (28.8) gives the same number, $1\cdot(1-\tfrac14)+2\cdot0=\tfrac34$. The leakage
matrix is $M^{1/2}KM^{1/2}=\operatorname{diag}(4\cdot\tfrac14,\,1\cdot1)=\operatorname{diag}(1,1)$,
and directly $G=\operatorname{diag}\big((\tfrac1{16}\cdot4)/\tfrac14,\ (2\cdot1)/2\big)=\operatorname{diag}(1,1)$,
as (i) says. The reader's best single direction resolves 1, so $J=\tfrac34+1=\tfrac74$.
Compare two policies that do not dither. Full revelation, $K=I$, costs nothing and
leaks the largest weight, $J=4$. Hiding the first coordinate, $K=\operatorname{diag}(0,1)$,
costs $1$ and leaks $1$, $J=2$. The partial policy beats both, and the two
eigenvalues of the leakage matrix are equal. Worked example 2 below finds $\tfrac74$
as the optimum from the corrected Theorem 3.

**Attribution.** Parametrizing a Gaussian disclosure game by the posterior covariance
and recasting it as a semidefinite program is imported machinery (Sayin, Akyol and
Başar; Tamura), and the operator theory of the sum of the largest eigenvalues is
classical (Fan; Overton and Womersley; Warmuth and Kuzmin). The novelty file
`paper/GO16-NOVELTY-FLANK.md` adds a restriction on wording: the objective in the
Sayin and Başar program is already linear in the posterior covariance, so "the cost
is linear in a covariance variable" is not claimable. What the row records as its own
is the identification of the least value cost of revelation $K$ with
$\operatorname{tr}(S(I-K)S^\top)$ in the game where the record is the payoff
instrument, with the shrink-and-dither attainment. The sweep behind this checked 16
citations against their primary pages: 13 verified, 2 corrected, 1 not verifiable at
its primary source (Tamura), which is carried with that caveat.

**Dither, and three corrections.** A noiseless record ($\Sigma_w=0$, $F$ of full row
rank) has $K=F^\top(FF^\top)^{-1}F$, which is idempotent: revelation is all or nothing
in each direction. Rescaling a noiseless record shields nothing, because the reader
rescales it back. Fractional revelation needs $\Sigma_w\ne0$. In one coordinate the
mechanism is a completion of squares. A gain $f$ with noise variance $w$ has revealed
fraction $\rho=f^2/(f^2+w)$, so $w=f^2(1-\rho)/\rho$, and its cost against the ideal
gain $s$ is

$$ (f-s)^2+\frac{f^2(1-\rho)}{\rho}\;=\;s^2(1-\rho)+\frac{(f-\rho s)^2}{\rho}, \tag{28.12} $$

least at $f=\rho s$, $w=\rho(1-\rho)s^2$, where it equals $s^2(1-\rho)$. Of that
least cost, the part $s^2(1-\rho)^2$ is paid in shrinking the gain and the part
$s^2\rho(1-\rho)$ in noise; in Worked example 1 these are $\tfrac9{16}$ and
$\tfrac3{16}$. The row records this corollary's history. Version 0.1 conjectured that the optimum never
dithers; that conjecture is refuted by the corollary. Version 0.2 then explained the
probe that had suggested it as an instrument artifact; the first fresh-context pass
(`paper/GO16-R-IND-5-NOTES.md`, finding 8) refuted that explanation, and a
measurement replaced it: the probe's instances have optima that are close to
projections and need almost no dither. In the governed run that measurement (gate
V10 of registration 090, a measurement and not a pass bar) gives a required dither
trace below $2\times10^{-12}$ at three of the probe's four cells and $0.027$ at the
fourth, where the fractional part of $K$ is $0.114$. Version 0.3 went on to say that generic
instances whose weights do not commute behave the same way; that is contradicted by
the harness's own random instance, whose optimal $K$ has eigenvalues $0.461$ and
$0.060$ at the governed seed, and is withdrawn (VI-30). All-or-nothing noiseless
Gaussian disclosure also has published instances (Sayin and Başar; arXiv:2602.19292).

**Commitment.** By part (iii), minimax equals maximin in the reduced game whose
reader strategy is $W$, a reader who may condition its read on the encoder's policy
$(F,\Sigma_w)$. The first pass (finding 9) narrowed an earlier, wider claim to this
game. VI-30 narrowed it again: conditioning on $N$ alone is not enough. The paper's
example has $N=I$, $M=I$ and $c=0.8$: the policies $F_1=c\,e_1e_1^\top$ and
$F_2=c\,e_1e_2^\top$, each with $\Sigma_w=I-FF^\top$, have the same $N$, and the
attention $W=e_1e_1^\top$ resolves $c^2=0.64$ against the first and $0$ against the
second. The row's
body text still says "$N$-conditioned"; the row's Notice says that text predates the
audit. The game in which the reader commits to a mixture over fixed instruments
$\Theta$ is a different game, treated under Theorem 6 below.

![Figure 28.2](figures/ch28_fig2.svg)

*Figure 28.2. The least cost of revealing a fraction rho of one coordinate, in units of the value weight, from (28.12). The total is the straight line 1 - rho. It splits into the cost of shrinking the gain, (1 - rho) squared, and the cost of the added noise, rho (1 - rho), which is largest at rho = 1/2. At rho = 1/4, the contested coordinate of Worked example 1, the two parts are 9/16 and 3/16. A record with no added noise can sit only at the two ends, rho = 0 or rho = 1. Drawn from the formula; it shows no measurement.*

## Theorem 2: the partition and the tie

Let $(K^\ast,W^\ast)$ be a saddle point of (28.10), and set

$$ G^\ast=M^{1/2}K^\ast M^{1/2},\qquad \Delta^\ast=\lambda M^{1/2}W^\ast M^{1/2}-\Sigma_S . \tag{28.13} $$

$G^\ast$ is the leakage matrix the reader faces. $\Delta^\ast$ is the net price of
revelation: the priced attention the reader puts on each direction, less what the
encoder would lose by hiding it. Theorem 2 is `[predicted]` at
its scope (ledger row GO-16, registration 090; standing after VI-30).

(i) *Pricing.* $K^\ast$ minimizes the linear functional $\operatorname{tr}(K\Delta^\ast)$
over $0\preceq K\preceq I$.
On the negative eigenspace of $\Delta^\ast$, $K^\ast=I$: these directions are
revealed. They are of two kinds, **conceded** (full attention is still priced below
the value) and **submerged** (the reader ignores them). On the positive eigenspace,
$K^\ast=0$: **blacked out**. Every eigenvector of $K^\ast$ with a fractional
eigenvalue lies in $\ker\Delta^\ast$: **contested**, where the reader's mixed
attention prices revelation to exact encoder indifference,

$$ \lambda M^{1/2}W^\ast M^{1/2}=\Sigma_S\quad\text{on the contested directions.} \tag{28.14} $$

(ii) *Attention.* $W^\ast$ maximizes $\operatorname{tr}(WG^\ast)$ over $\mathcal W_k$:
it is the projector onto the eigenvalues of $G^\ast$ above $\lambda_k(G^\ast)$, plus a
part supported on the eigenspace of $\lambda_k(G^\ast)$.

(iii) *Tie.* If $W^\ast$ has an eigenvalue strictly between 0 and 1 (the reader
mixes), then

$$ \lambda_k(G^\ast)=\lambda_{k+1}(G^\ast). \tag{28.15} $$

**The argument.** Collect the terms of $\mathcal L$ that contain $K$:
$\mathcal L(K,W^\ast)=\operatorname{tr}\Sigma_S+\operatorname{tr}(K\Delta^\ast)$. At a
saddle, $K^\ast$ minimizes this over $0\preceq K\preceq I$, and a linear functional
on that set is minimized by putting $K=I$ where $\Delta^\ast$ is negative and $K=0$
where it is positive; only on the kernel of $\Delta^\ast$ is the encoder indifferent,
so only there can $K^\ast$ be fractional. That is (i), and (ii) is the same statement
for the reader, with Ky Fan's equality cases. For (iii), suppose
$\lambda_k(G^\ast)\gt\lambda_{k+1}(G^\ast)$. Then the top $k$ eigenvalues are separated
from the rest, the only maximizer of $\operatorname{tr}(WG^\ast)$ is the projector
onto the top $k$ eigenvectors, and a projector has eigenvalues 0 and 1 only. So a
$W^\ast$ with a fractional eigenvalue forces the tie.

Part (iii) is one direction only. The tie has an ancestor in the coalescence of
eigenvalues at optimizers of sums of largest eigenvalues (Overton and Womersley), and
the equalization it resembles in poker, Blotto and security games is published
folklore. The row records the partition with indifference pricing as its own.

In Worked example 1 the saddle attention is $W^\ast=\operatorname{diag}(\tfrac14,\tfrac34)$
(derived under Theorem 3). Then
$\Delta^\ast=\operatorname{diag}(4\cdot\tfrac14-1,\ 1\cdot\tfrac34-2)=\operatorname{diag}(0,-\tfrac54)$.
The first coordinate is in the kernel and is contested, with $K^\ast_{11}=\tfrac14$;
the second is negative and revealed; $W^\ast$ has fractional eigenvalues and
$\lambda_1(G^\ast)=\lambda_2(G^\ast)=1$.

## Theorem 3: what was sealed is false, and what replaced it

**The refutation comes first.** Registration 090 sealed, as part of Theorem 3, the
following statement about the diagonal game, in which $\Sigma_S$ and $M$ are diagonal
with entries $s_i^2$ and $\mu_i$:

$$ \text{sealed, and false:}\qquad t^\ast\in\{\mu_1,\dots,\mu_n\}\quad\text{and}\quad
   \lambda_k(G^\ast)=\lambda_{k+1}(G^\ast)\iff\text{the contested set is nonempty}. \tag{28.16} $$

Here $t^\ast$ is the water level defined below. That statement is `[refuted]` (ledger
row NEG-17). It is false on an
open set of the parameters its own hypotheses allow. A fresh-context re-check three
months after the seal (VI-30, 2026-11-20) found the missing case: the level can be
zero. The witness is $\mu=(5,3,2,1)$, $s^2=(10,0.1,0.1,0.1)$, $\lambda=1$, $k=2$.
There $J(0)=5.3$ is below the value at every $\mu_j$, the optimum is
$K^\ast=\operatorname{diag}(1,0,0,0)$, and the tie holds at zero,
$\lambda_2=\lambda_3=0$, with no contested coordinate. It was confirmed two ways, from
the paper's own function $J(t)$ and by brute force over $\rho\in[0,1]^4$.

The arithmetic can be redone by hand with the function $J(t)$ of (28.17) below. The
first coordinate has $\lambda\mu_1=5\lt10=s_1^2$ and is conceded; the other three
have $\lambda\mu_i\gt s_i^2$ and are shieldable. At $t=0$ the conceded coordinate
contributes $\lambda\mu_1=5$ and each shieldable one its full $s_i^2=0.1$, so
$J(0)=5.3$. At the weights, $J(1)=2+4+0.1\cdot\tfrac23+0.1\cdot\tfrac12=6.117$,
$J(2)=4+3+0.1\cdot\tfrac13=7.033$, $J(3)=6+2=8$ and $J(5)=10$. The slope of $J$ at
zero is $\lambda(k-1)-(0.1/3+0.1/2+0.1/1)=1-0.183=0.817$, which is positive, so $J$
rises from $t=0$ and the minimum is there. At the optimum the leakage matrix is
$G^\ast=\operatorname{diag}(5,0,0,0)$: its second and third eigenvalues are both zero,
the tie holds, and nothing is contested.

The governed run of 090 passed (9/9). It passed because the gate that should have
tested the "if and only if" (V6) was circular by construction, checking
$\sum_i\theta_i=k$ against a slack defined as $k$ minus that sum, and because no
instance it ran was in the blackout case. The first fresh-context pass in August
had already flagged V6 as circular (finding 10) and had already found one fault in
the same clause (finding 7); the two-case statement written to repair it was the
one that missed the blackout. Registration 090's file is unchanged; the refutation is
disclosed in its registry row. Its only hash field, like 091's, records the harness's
hash, not a content hash of the registration's own text, and 090's harness was hardened
for CI after the governed run; re-running the sealed harness reproduces the governed
verdict (VI-25, `prereg/SEAL-DISCLOSURES.json`). Chapter 16 carries this negative as NEG-17 and draws
the lesson there: a passing gate certifies only what it can fail.

How common the missed case is can be read from the net written after the
refutation. `experiments/verify_go16_diagonal.py` draws 601 instances (seed
20261122) and examines every optimal level of each that is zero or a weight, 633
levels in all. Of these, 394 are at zero, and the sealed statement fails at each of
the 394 (`results/GO16-diagonal.json`, fields `regime_counts` and
`old_statement_violations`). The net is ungoverned, and the count describes its own
sampler, not a population.

![Figure 28.3](figures/ch28_fig3.svg)

*Figure 28.3. The function J(t) of the corrected Theorem 3 on the instance that refuted the sealed statement: weights (5, 3, 2, 1), value weights (10, 0.1, 0.1, 0.1), price 1, attention budget 2. J is convex and piecewise linear, and here it rises from t = 0, so the attention water level is 0. The sealed statement placed the level at one of the weights, marked on the curve, and J is larger at every one of them than its value 5.3 at 0. This is the blackout case the sealed statement missed.*

## The corrected statement, at its grade

What follows is netted, ungoverned and
not re-registered. The NEG-17 row describes the corrected statement as "a proposal,
not yet proved". The later audit rows VI-33 and VI-35 record that a fresh-context
agent re-derived its core by hand and found it right, with the fixes below. No
registration governs it and I do not give it a class.

Let $\Sigma_S=\operatorname{diag}(s_1^2,\dots,s_n^2)\succ0$,
$M=\operatorname{diag}(\mu_1,\dots,\mu_n)$, $1\le k\lt n$, $\lambda\gt0$, with (G1) the
$\mu_i$ distinct and positive and (G2) $\lambda\mu_i\ne s_i^2$ for all $i$. Call $i$
conceded, $i\in\mathcal C$, if $\lambda\mu_i\lt s_i^2$, and shieldable,
$i\in\mathcal H$, if $\lambda\mu_i\gt s_i^2$. Write $(x)_+=\max(x,0)$. Define, for $t\ge0$,

$$ J(t)=\lambda kt+\sum_{i\in\mathcal C}\lambda(\mu_i-t)_+
   +\sum_{i\in\mathcal H}s_i^2\Big(1-\frac{t}{\mu_i}\Big)_+ , \tag{28.17} $$

which is convex and piecewise linear, with breakpoints at the weights $\mu_i$. A
diagonal optimum $K^\ast=\operatorname{diag}(\rho_i)$ exists, and the diagonal optima
are exactly

$$ \rho_i=1\ \ (i\in\mathcal C),\qquad \rho_i=\min\Big(1,\frac{t^\ast}{\mu_i}\Big)\ \ (i\in\mathcal H),
   \qquad t^\ast\in\arg\min_{t\ge0}J(t). \tag{28.18} $$

The number $t^\ast$ is the **attention water level**. The minimizers of $J$ form a
closed interval whose end points are weights or zero, and the optimum is unique
exactly when (28.18) gives the same $\rho$ along that interval. The level falls in one
of three cases:

- **blackout**, $t^\ast=0$, optimal if and only if

$$ J'(0+)=\lambda\big(k-\lvert\mathcal C\rvert\big)-\sum_{i\in\mathcal H}\frac{s_i^2}{\mu_i}\ \ge\ 0 ; \tag{28.19} $$

- a positive level with the contested set nonempty;
- a positive level with the contested set empty.

With $g_i=\mu_i\rho_i$ the leak a coordinate offers and $\theta_i$ the reader's
attention on it (the $i$-th diagonal entry of $W^\ast$, the probability that the
reader watches coordinate $i$), the classes are:

| Class | Condition | Revelation $\rho_i$ | Attention $\theta_i$ |
|---|---|---|---|
| conceded | $\lambda\mu_i\lt s_i^2$, $\mu_i\gt t^\ast$ | $1$ | $1$ |
| contested | $\lambda\mu_i\gt s_i^2$, $\mu_i\gt t^\ast\gt0$ | $t^\ast/\mu_i$ | $s_i^2/(\lambda\mu_i)$ |
| level | $\mu_j=t^\ast\gt0$ | $1$ | the slack, in $[0,\min(1,s_j^2/(\lambda\mu_j))]$ |
| submerged | $\mu_i\lt t^\ast$ | $1$ | $0$ |
| blacked out | only when $t^\ast=0$; every $i\in\mathcal H$ | $0$ | in $[s_i^2/(\lambda\mu_i),1]$, summing to $k-\lvert\mathcal C\rvert$ |

On a contested coordinate $g_i=t^\ast$ exactly, and the reader's mixing frequency is
the ratio of shielding cost to priced attention, fixed by the encoder's indifference.
The slack on the level coordinate is what remains of the budget,
$\theta_j=J'(\mu_j+)/\lambda$, the right-hand slope of $J$ at the level.
The tie statement, corrected, is

$$ \lambda_k(G^\ast)=\lambda_{k+1}(G^\ast)=t^\ast
   \iff t^\ast=0\ \text{or the contested set is nonempty}, \tag{28.20} $$

that is, if and only if some coordinate is contested or blacked out. At a positive
level with nothing contested every $\theta_i$ is 0 or 1 and the top $k$ eigenvalues
are strictly separated; the example $\mu=(4,2.5,1.8)$, $s^2=(5,5,5)$, $\lambda=1$,
$k=2$ (all conceded, $\theta=(1,1,0)$) is the first pass's own witness.

**The argument, as the paper gives it.** *Diagonality.* The program (28.10) is convex
and is unchanged when $K$ is replaced by $DKD$ for any diagonal matrix $D$ of signs,
because $\Sigma_S$ and $M$ commute with $D$. Averaging an optimum over the $2^n$ sign
matrices keeps it feasible, does not raise the objective, and returns its diagonal.
So a diagonal optimum exists. *One coordinate.* At a diagonal $K$, coordinate $i$
costs $s_i^2(1-\rho_i)$ by (28.12) and offers the leak $\mu_i\rho_i$. *The level.* The
sum of the $k$ largest entries of a nonnegative vector $g$ has the representation

$$ \sum_{i=1}^{k}g_{(i)}=\min_{t\ge0}\Big[kt+\sum_{i}(g_i-t)_+\Big], \tag{28.21} $$

where $g_{(1)}\ge g_{(2)}\ge\dots$ are the entries sorted, and $k\lt n$ puts the
minimizing $t$ at or above zero. Substituting (28.21) into the diagonal program makes
it jointly convex in $(\rho,t)$ and separable at fixed $t$: coordinate $i$ minimizes
$s_i^2(1-\rho_i)+\lambda(\mu_i\rho_i-t)_+$ over $\rho_i\in[0,1]$. That function is
linear with slope $-s_i^2$ while $\mu_i\rho_i\lt t$ and linear with slope
$\lambda\mu_i-s_i^2$ above. A conceded coordinate has both slopes negative and goes to
$\rho_i=1$. A shieldable coordinate has a negative slope followed by a positive one
and stops at the kink, $\rho_i=\min(1,t/\mu_i)$. Two linear pieces leave no interior
optimum except the kink, and this is where the tie comes from: every contested
coordinate is driven to offer exactly $t$. Putting these minimizers back gives
(28.17), and minimizing over $t$ gives (28.18); convexity gives (28.19). The reader's
attention is a subgradient of (28.21), which is 1 above the level, 0 below it and
free on it with $\sum_i\theta_i=k$, and the encoder's first-order conditions fix the
rest: equality $\lambda\mu_i\theta_i=s_i^2$ at a contested kink, an upper cap at a
level coordinate, a lower bound at a blacked-out one. *The tie.* At a positive level
with $c\ge1$ contested coordinates, $a$ coordinates above the level and $\ell\in\{0,1\}$
level coordinates, the budget reads $k=a+\sum_{\text{contested}}\theta_i+\ell\theta_j$
with every contested $\theta_i$ strictly between 0 and 1, so $a\lt k\lt a+c+\ell$ and
both $\lambda_k$ and $\lambda_{k+1}$ fall in the group of entries equal to $t^\ast$.
In blackout, (28.19) forces $\lvert\mathcal C\rvert\lt k$, the leakage matrix has only
$\lvert\mathcal C\rvert$ nonzero entries, and both $\lambda_k$ and $\lambda_{k+1}$ are
zero. At a positive level with nothing contested, every $\rho_i=1$, the spectrum is
the distinct $\mu_i$ and there is no tie.

Of this argument, the per-coordinate identity (28.12) and the one-flip averaging step
are machine-checked. The sign-averaging argument as a whole, the level assembly and
the counting are prose, and the net checks the diagonal program only: the paper says
"the diagonalization step is proved, not netted".

## Two instances of the water level

Both instances are pinned, hand-derived values that the governed harness of
registration 090 reproduces (its gates V8, and V5 and V6); the registration declares
them committed-value reproductions, not out-of-sample tests. The arithmetic below is
an illustration of (28.17) to (28.20) that a reader can redo.

**Worked example 2: two coordinates.** Take Worked example 1: $\mu=(4,1)$,
$s^2=(1,2)$, $\lambda=1$, $k=1$. Coordinate 1 has $\lambda\mu_1=4\gt1$ and is
shieldable; coordinate 2 has $\lambda\mu_2=1\lt2$ and is conceded. So
$J(t)=t+(1-t)_++(1-t/4)_+$. On $[0,1]$ the slope is $1-1-\tfrac14=-\tfrac14$; on
$[1,4]$ it is $1-\tfrac14=\tfrac34$. The minimum is at $t^\ast=1$, with
$J(1)=1+0+\tfrac34=\tfrac74$, against $J(0)=2$ and $J(4)=4$, the two undithered
policies of Worked example 1. Coordinate 1 is contested with $\rho_1=t^\ast/\mu_1=\tfrac14$
and attention $\theta_1=s_1^2/(\lambda\mu_1)=\tfrac14$. Coordinate 2 sits at the
level, $\mu_2=t^\ast$, fully revealed, and takes the slack
$\theta_2=1-\tfrac14=\tfrac34$, which is also the right-hand slope of $J$ at 1. The
reader watches the shielded coordinate a quarter of the time. The governed run
records $J=1.75$, $t=1$, $\theta=(0.25,0.75)$, and a direct numerical minimization of
(28.4) over full matrices that lands at $1.750002$.

**Worked example 3: six coordinates, four classes.** Take
$\mu=(4,\ 2.5,\ 1.8,\ 1,\ 0.55,\ 0.3)$, $s^2=(0.5,\ 3,\ 0.4,\ 2,\ 0.3,\ 0.25)$,
$\lambda=1$, $k=2$. Coordinates 2 and 4 are conceded ($2.5\lt3$, $1\lt2$); the other
four are shieldable. So

$$ J(t)=2t+(2.5-t)_++(1-t)_++0.5\Big(1-\frac t4\Big)_++0.4\Big(1-\frac t{1.8}\Big)_+
   +0.3\Big(1-\frac t{0.55}\Big)_++0.25\Big(1-\frac t{0.3}\Big)_+ . \tag{28.22} $$

The slope of (28.22) on each stretch between breakpoints is:

| Stretch of $t$ | $[0,0.3]$ | $[0.3,0.55]$ | $[0.55,1]$ | $[1,1.8]$ | $[1.8,2.5]$ |
|---|---|---|---|---|---|
| Slope of $J$ | $-1.726$ | $-0.893$ | $-0.347$ | $+0.653$ | $+0.875$ |

For example on $[0.55,1]$ the slope is $2-1-1-0.5/4-0.4/1.8=-0.125-0.222=-0.347$.
The slope changes sign at $t^\ast=1$, and
$J(1)=2+1.5+0+0.5\cdot0.75+0.4\cdot0.4444=4.0528$, against $J(0)=4.95$. The classes
follow from the table of the previous section:

| $i$ | $\mu_i$ | $s_i^2$ | Class | $\rho_i$ | $g_i=\mu_i\rho_i$ | $\theta_i$ |
|---|---|---|---|---|---|---|
| 1 | 4 | 0.5 | contested | $1/4$ | 1 | $0.5/4=0.125$ |
| 2 | 2.5 | 3 | conceded | 1 | 2.5 | 1 |
| 3 | 1.8 | 0.4 | contested | $1/1.8=0.556$ | 1 | $0.4/1.8=0.222$ |
| 4 | 1 | 2 | level | 1 | 1 | $0.653$ (slack) |
| 5 | 0.55 | 0.3 | submerged | 1 | 0.55 | 0 |
| 6 | 0.3 | 0.25 | submerged | 1 | 0.3 | 0 |

The slack is $2-1-0.125-0.222=0.653$, equal to the right-hand slope at $t^\ast$, and
the attentions sum to $k=2$. The leaks sorted are $2.5,1,1,1,0.55,0.3$: the second
and third are equal, which is the tie (28.20) at $t^\ast=1$. The reader's value is
$2.5+1=3.5$ and the encoder's value cost is $0.5\cdot\tfrac34+0.4\cdot\tfrac49=0.553$,
which sum to $4.0528$. The noise the optimum needs has trace
$0.5\cdot\tfrac14\cdot\tfrac34+0.4\cdot\tfrac59\cdot\tfrac49=0.0938+0.0988=0.193$,
all of it on the two contested coordinates. The net prices (28.13) are
$\Delta^\ast=\operatorname{diag}(0,\,-0.5,\,0,\,-1.347,\,-0.3,\,-0.25)$: zero on the
contested coordinates and negative on the revealed ones, as Theorem 2(i) requires.

The governed run of registration 090 (seed 20260822,
`results/go16-partition-verify-governed.json`) records the same values:
$t=1.0$, $J=4.052778$, $\theta=(0.125,1,0.2222,0.6528,0,0)$, tie gap $0.0$ and dither
trace $0.1925$. Its direct minimization of the full-matrix game reaches $4.0555$,
above the closed form as it must be. On a rotated copy of the instance a general
semidefinite solver recovers the fractional eigenvalues of $K$ as $0.555$ and $0.243$
against $0.556$ and $0.25$ (spectrum error $6.5\times10^{-3}$) and the tie to a
relative gap of $7\times10^{-4}$. These gates passed. They are the gates of a
registration whose sealed Theorem 3 is refuted, and this instance has a positive
level, so it says nothing about the blackout case.

**A flat stretch.** The paper's example $\mu=(4,2,1)$, $s^2=(2,1,0.5)$, $\lambda=1$,
$k=1$ has every coordinate shieldable and $J(t)=t+2(1-t/4)_++(1-t/2)_++0.5(1-t)_+$,
with slopes $-0.5$ on $[0,1]$, $0$ on $[1,2]$ and $+0.5$ on $[2,4]$. Every $t$ in
$[1,2]$ is a minimizer, with $J=3$. At the left end $t^\ast=1$ the third coordinate
is the level coordinate and its attention is the right-hand slope, $0$; the two
contested coordinates take $\theta=(2/4,\ 1/2)$, which already sums to $k=1$. This is
the case in which the level coordinate's attention is not interior and the diagonal
optimum is not unique.

![Figure 28.4](figures/ch28_fig4.svg)

*Figure 28.4. Worked example 3, the six-coordinate instance. Left: J(t) from (28.22), with its minimum 4.0528 at the water level t = 1; J(0) = 4.95. Right: for each coordinate, the outline is the weight, which is the leak offered at full revelation, and the filled bar is the leak offered at the optimum. The two contested coordinates are shielded down to the level, so three coordinates offer exactly 1 and the second and third largest leaks tie. The reader's attention is printed under each coordinate and sums to 2. Drawn from the formulas and the hand-computed values in the text, which the governed run of registration 090 reproduces.*

## The audits of the correction

The correction was itself corrected twice, and both rounds belong here. VI-33
(2026-11-20) found the core right, given $\lambda\gt0$, and found three errors the
correction had introduced: a false non-uniqueness clause, a claim that the level
coordinate's attention is always interior (it can be 0 or the cap at the end of a
flat stretch of $J$), and a remark that mixing happens only on contested coordinates.
Its own primal and dual run on 3000 instances, 517 of them constructed flat
stretches, found 0 violations. VI-35 (2026-11-21) confirmed the core on 803 instances
(507 flat stretches, 150 with $J'(0+)=0$) with 0 violations and found one further
minor error: a fractional entry of $W^\ast$ does not force mixing, a fractional
eigenvalue does. The net now has nine checks (603 cases, 317 flat stretches, 0
violations, 9/9), requires the sealed "tie iff contested" to fail, and fires when
each of VI-33's errors is put back.

The net compares the closed form (28.17) and (28.18) with an exact linear program on
601 instances; the worst relative difference in the value is $1.4\times10^{-15}$
(`results/GO16-diagonal.json`). Its optimal levels fall as 394 at zero, 175 positive
with something contested and 64 positive with nothing contested; the three counts sum
to 633, more than 601, because an instance whose minimizers form an interval is
counted once at each end that is zero or a weight. On the witness of NEG-17 it records the value
$5.3$ and the slope $J'(0+)=0.817$ computed above.

The audits did not re-register the corrected statement, and the ledger records each
verifier as a fresh-context agent. The corrected Theorem 3 therefore stays where the
status list at the head of the chapter puts it.

## The discrete twin

**The measured twin** is `[predicted]` (ledger row GO-16, registration 091, 4/4 at
the governed seed 20260822). Each of $n$ spots holds a private bit, 0 or 1 with equal
probability. The encoder plays a randomized policy $(q_0,q_1)$ per spot, where
$q_0=\Pr[A=1\mid X=0]$ and $q_1=\Pr[A=1\mid X=1]$, pays $s_i^2\Pr[A_i\ne X_i]$, and a
reader watches $k$ of the $n$ spots. A watched spot leaks $\mu_i\rho_i$, where
$\rho_i$ is the **resolved-variance ratio**, the fraction of the bit's variance that
the action resolves; it plays the part of the Gaussian revealed fraction. Four
findings. The shielding frontier is the symmetric
channel exactly, error $e(\rho)=(1-\sqrt\rho)/2$ at resolved-variance ratio $\rho$,
which is convex: the linear cost of Theorem 1 is special to the Gaussian case. The
tie survives, with pricing $\theta_i=s_i^2/(4\lambda\sqrt{\mu_i t^\ast})$. A fifth
class appears that the Gaussian game forbids, a spot partially balanced above the
water level while the reader always watches it, at the value predicted by hand before
the run. Deterministic policies give $\rho\in\{0,1\}$ only, so mixing is the discrete
carrier of dither.

The numbers behind the four findings are in
`results/go16-discrete-twin-governed.json`.

*Frontier (gate P1).* At five interior ratios a constrained optimizer over all
policies $(q_0,q_1)$ was compared with the symmetric channel:

| $\rho$ | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| least error found | 0.3419 | 0.2261 | 0.1464 | 0.0817 | 0.0257 |
| $(1-\sqrt\rho)/2$ | 0.3419 | 0.2261 | 0.1464 | 0.0817 | 0.0257 |

No asymmetric policy beat the symmetric one at any of the five (field
`asym_beats_sym_count`, 0). The largest distance between the frontier and the straight
line $(1-\rho)/2$ through the same end points is $0.125$, which is the value of
$(\sqrt\rho-\rho)/2$ at $\rho=\tfrac14$. The four deterministic policies give
$\rho=0,1,1,0$.

*Tie (gate P2).* The six-coordinate instance of Worked example 3, transplanted to
bits, has water level $t^\ast=0.36754$ and value $J=2.3649$. Five of the six spots
offer exactly $t^\ast$ (spread $0.0$) with attentions
$\theta=(0.103,\ 0.782,\ 0.123,\ 0.825,\ 0.167,\ 0)$, which sum to 2 within
$4\times10^{-16}$; the sixth is submerged. The first entry is the pricing formula by
hand: $0.5/(4\sqrt{4\times0.36754})=0.5/4.850=0.103$. An independent grid solver
gives $J=2.3638$, a difference of $1.1\times10^{-3}$ that the registration declares as
that solver's half-bin bias. No spot is conceded: spot 2, which the Gaussian game
concedes, is shielded here to $\rho_2=0.147$. The paper's reason is that the first
unit of shielding is cheaper on the binary frontier, whose slope at full revelation
is $s^2/4$ against the Gaussian $s^2$.

*Mixing (gate P4).* Every shielded spot at the two optima plays a strictly randomized
policy; for example spot 1 of the six-spot instance plays $q_0=0.32$, $q_1=0.63$ at
$\rho=0.092$.

**Worked example 4: the fifth class (gate P3).** This instance was derived by hand
before any run, and the registration records that the prediction was never moved. It
can be redone with the best-response rule of Theorem 4 below, (28.25). Take
$\mu=(4,1,0.5)$, $s^2=(12,5,1)$, $\lambda=1$, $k=1$. Suppose the reader always
watches spot 1, $\theta=(1,0,0)$. Spot 1's best response is
$\sqrt{\rho_1}=\min(1,\,s_1^2/(4\lambda\theta_1\mu_1))=12/16=0.75$, so
$\rho_1=0.5625$ and it offers $g_1=4\times0.5625=2.25$. Its cost is
$s_1^2(1-\sqrt{\rho_1})/2=12\times0.25/2=1.5$. Spots 2 and 3 are unwatched and fully
revealed at no cost, offering $1$ and $0.5$. The reader's best single spot is indeed
spot 1, since $2.25\gt1$, so the pair is a saddle, and $J=1.5+2.25=3.75$. Spot 1 is
partly shielded, always watched, and $1.25$ above the next leak, with no tie. In the
Gaussian game the same spot has $\lambda\mu_1=4\lt12$ and is conceded at $\rho_1=1$:
the two linear pieces of the Gaussian cost leave no interior balance, and the convex
binary cost does. The governed run records $\rho_1=0.5625$, $J=3.75$ and the gap
$1.25$, with the grid solver at $3.749$.

![Figure 28.5](figures/ch28_fig5.svg)

*Figure 28.5. The cost of shielding one binary spot, as an error probability against the resolved-variance ratio rho. The curve is the frontier (1 - sqrt(rho))/2 of the symmetric channel, (28.24). The five points are the least errors found by the optimizer in the governed run of registration 091, which lie on the curve. The dashed straight line (1 - rho)/2 joins the same end points and has the shape of the Gaussian cost of Theorem 1; the frontier lies below it by at most 0.125, at rho = 1/4. The marked point at rho = 0.5625 is spot 1 of Worked example 4.*

## Theorems 4 to 6

**Theorems 4 to 6** were added in version 0.5 of the paper. No registration governs
them, their harness (`experiments/go16_theory_extensions.py`) is not in continuous
integration, and they sit under the campaign's `[exploratory]`. They were first
audited on 2026-11-20 (VI-31), which found the core holding and the following.

*Theorem 4 (binary water level).* The ratio has the closed form

$$ \rho(q_0,q_1)=\frac{(q_1-q_0)^2}{(q_0+q_1)\,(2-q_0-q_1)}, \tag{28.23} $$

with $\rho=0$ at the two constant channels, and every policy satisfies

$$ \mathrm{err}=\Pr[A\ne X]\ \ge\ \frac{1-\sqrt\rho}{2}. \tag{28.24} $$

The proof is short. Put $u=q_0+q_1$ and $v=q_1-q_0$. The error is
$\tfrac12(q_0+1-q_1)=(1-v)/2$, and (28.23) reads $v^2=\rho\,u(2-u)$. Since
$u(2-u)\le1$, $v\le\lvert v\rvert\le\sqrt\rho$, which is (28.24). Equality needs
$v=\sqrt\rho$, that is $v\ge0$ and either $u=1$ or $v=0$. As first written, the
equality clause ("exactly on
the symmetric family $q_0+q_1=1$") was false in both directions; the corrected clause
is equality if and only if $q_1\ge q_0$ and ($q_0+q_1=1$ or $q_0=q_1$). The paper's
counterexamples are the policy $(0.8,0.2)$, which is symmetric and misses the bound
(it has $v=-0.6$, error $0.8$ and $\rho=0.36$, where the bound is $0.2$), and
$(0.3,0.3)$, which is not symmetric and attains it ($\rho=0$, error $0.5$). The
frontier cost $c(\rho)=s^2(1-\sqrt\rho)/2$ is convex. Against attention $\theta_i$,
spot $i$ minimizes $s_i^2(1-x)/2+\lambda\theta_i\mu_ix^2$ over $x=\sqrt{\rho_i}$, and
completing the square gives the best response

$$ \sqrt{\rho_i}=\min\Big(1,\ \frac{s_i^2}{4\lambda\theta_i\mu_i}\Big). \tag{28.25} $$

On a tied spot $\mu_i\rho_i=t^\ast$, and (28.25) solved for $\theta_i$ is the pricing
$\theta_i=s_i^2/(4\lambda\sqrt{\mu_it^\ast})$ of the measured twin. The five
classes are those measured by 091; the theorem asserts them and does not derive them
in general (VI-31, gap). The paper adds that the binary water level need not be
unique: in Worked example 4 any $t$ in $[1,2.25]$ is optimal. Any two coordinates
with fractional attention carry equal
leak, by a reader-side exchange argument that does not depend on the alphabet: an
optimal attention cannot be below 1 on a leakier coordinate while positive on a less
leaky one. Because $k$ is an integer, a single fractional coordinate is impossible, so
fractional attention forces a tie between at least two.

*Theorem 5 (commuting scope).* If $\Sigma_S$ and $M$ commute, the corrected Theorem 3
holds in the joint eigenbasis, under its hypotheses and Theorem 1(ii)'s. The argument
is the sign-averaging step of Theorem 3 carried out in that basis. No governed
or netted check covers it as corrected, and the blackout case has no rotated test
at all. The one rotated check that exists (gate S1 of the extensions harness, at a
positive level) measures a fractional mass of $0.6896$ against the closed form's
$0.6944$ (`results/go16-theory-extensions.json`).

*Theorem 6 (commitment with fixed instruments).* For $k=1$ at commuting scope, a
reader who commits in advance to one glance along eigendirection $i$ with probability
$\theta_i^\ast$ holds the encoder to the saddle value against all policies: no
commitment gap. The proof idea: against glances along the axes the encoder's
objective separates across the rows of the record; within a row, signal about other
coordinates can be replaced by dither of the same variance without changing the cost
or the variance read, and without raising what the glance resolves; each row then
reduces to the scalar problem (28.12), and summing the rows and using the saddle
property gives the bound. The paper's version 0.5 stated this for all $k$. VI-31
found that for
$k\ge2$ the proof covers only an additive surrogate in which glances are read
separately, not the game in which $k$ directions are read jointly. Against the
six-coordinate saddle policy, two non-axis glances yield $4.88$ against a top-two
value of $3.50$. The extensions harness also searches for an encoder policy that
does better than the saddle value against the committed mixture and finds none: the
best it reaches is $1.749999999999$ against $\tfrac74$ in Worked example 2 at $k=1$.
A search of that kind can fail to find a counterexample; it cannot certify the bound.
No-gap results of this kind are minimax folklore (Conitzer) with a
published Gaussian instance (arXiv:2005.05743).

## Machine checking

`lean/README.md` lists what is checked in Lean. For Theorem 1: the shrink-and-dither
cost identity, the record-variance identity $N^\star=SKS^\top$, the two trace
inequalities of the converse, and the per-coordinate completion of squares. For
Theorems 4 to 6: the binary channel algebra, the frontier bound and its attainment,
convexity of the frontier cost, the exchange lemma, and the row reduction of
Theorem 6. Not formalized, by the README's own list: Ky Fan's principle, saddle
existence, the optimality bookkeeping of Theorems 2 and 3, the water-level assembly
and Theorem 6's assembly. Theorem 3 is therefore not machine-checked as a statement,
sealed or corrected. The row counts six lemmas plus eleven;
the paper counts eight and twelve. The paper records the build (2026-08-21, zero
`sorry`) as the drafting session's claim, not re-checked by VI-30 or VI-31.

In this chapter's numbering, the checked steps are the two ring identities behind
(28.9), the two inequalities of (28.11), the identity (28.12), the closed form
(28.23), the bound (28.24) with attainment on the branch $q_0+q_1=1$, and the
completion of squares behind (28.25). The README still describes the unformalized
remainder as netted by the governed harnesses. The paper withdrew that description
after VI-30 and VI-31, because gate V6 of registration 090 is circular and the solver
of registration 091 builds the class rules in.

![Figure 28.6](figures/ch28_fig6.svg)

*Figure 28.6. The standing of each part of ledger row GO-16, as the row's class cell and the audit rows give it. Theorems 1 and 2 and the measured discrete twin are predicted, under registrations 090 and 091. Theorem 3 as sealed in registration 090 is refuted (NEG-17). Theorem 3 as corrected is netted in continuous integration, ungoverned and not re-registered, and has no class. Theorems 4 to 6 have no registration and sit under the campaign's exploratory status, with Theorem 6 settled for one glance only. Schematic of the status list at the head of the chapter; it adds no claim.*

## What is still open

From the row (updated 2026-11-20) and the paper:

- **Re-registration of the corrected Theorem 3.** Not done. Netted in continuous
  integration, ungoverned.
- **The operational face.** Not built. The campaign stays `[exploratory]` until it
  is.
- **The general-scope converse (Conjecture 1).** Open: whether a contested direction
  forces a fractional $W^\ast$ outside commuting scope, and which function of
  $(\Sigma_S,M,\lambda,k)$ marks the boundary of the contested phase. The extensions
  harness has one exploratory scan on this (gate S1, one seed, no registration): along
  random perturbations of a commuting pair, the fractional mass of the optimal $K$
  stays between $0.49$ and $0.77$ while the Frobenius norm of the commutator of
  $\Sigma_S$ and $M$ is below about $2.2$, and is at most $0.022$ in the three runs at
  the largest perturbation, whose commutator norms are $2.25$, $4.44$ and $4.62$.
- **The joint-subset converse for $k\ge2$.** Open. A fresh-context search found no
  gap on two instances (VI-31); that is evidence, not proof.
- **Instruments that do not commute.** Open.
- **The case $m\lt n$** of Theorem 1(ii), and a check of Theorem 5's blackout case.
  Neither exists.

## Sources

- The statement: `paper/go16-adversarial-observer.tex` (version 0.6), with
  `paper/GO16-R-IND-5-NOTES.md` and `paper/GO16-NOVELTY-FLANK.md`.
- Ledger rows GO-16, NEG-17, VI-30, VI-31, VI-33 and VI-35 in `claims/LEDGER.md`, and
  the audit records `claims/audits/VI-30-GO16-T1-3.md`, `VI-31-GO16-T4-6.md`,
  `VI-33-GO16-corrections.md` and `VI-35-GO16-confirming.md`.
- Registrations `prereg/GO-P-2026-090-go16-partition-tie.md` and
  `prereg/GO-P-2026-091-go16-discrete-twin.md`; governed results
  `results/go16-partition-verify-governed.json` and
  `results/go16-discrete-twin-governed.json`.
- The ungoverned net and harness: `experiments/verify_go16_diagonal.py` with
  `results/GO16-diagonal.json`; `experiments/go16_theory_extensions.py` with
  `results/go16-theory-extensions.json`.
- Machine checking: `lean/README.md`.
