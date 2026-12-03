# Chapter 25 — The Reset: Rate, Work, and Distortion

Chapter 7 charged a description one cost, its rate. Chapter 24 added a holder and a
second cost, the leakage $I(X;\hat X\mid S)$. This chapter keeps that information
quantity and changes who holds $S$ and what the quantity is read as. The holder is now
a physical reset agent, and the quantity is the content that must be discarded when the
memory carrying the description is cleared. The source is Paper V,
`paper/consumer-relative-landauer.tex`. Its results sit in four theorem rows of the
ledger (PAPER-V.a and PAPER-V.b at `[proved]`, PAPER-V.c and PAPER-V.d at
`[exploratory]`) and three operational rows (GO-7, GO-8, GO-9, each `[replicated]`,
the last two with a recorded caveat). Each result below carries its row and class.

The chapter states each definition and result as a numbered equation, gives the
argument of the paper for the main ones, and works several small examples by hand. The
examples illustrate the definitions. They are arithmetic on the formulas, not
measurements. The measurements are in the section on the three operational results.

## Two parties and two costs

A source block $X^n=(X_1,\dots,X_n)$ is drawn together with a correlated block $S^n$, the pairs $(X_i,S_i)$ being independent and identically distributed (i.i.d.) copies of a pair $(X,S)$.
An encoder $f_n$ that sees only $X^n$ writes an index $M=f_n(X^n)$ into a memory with alphabet
$\mathcal M_n$. The consumer reads $\hat X^n=g_n(M)$ from the memory alone and is judged
by a bounded consumer distortion

$$ d_C(x,\hat x)=D_{\mathcal Y}\bigl(\mathcal C(x),\mathcal C(\hat x)\bigr), \tag{25.1} $$

where $\mathcal C$ is the consumer's map and $D_{\mathcal Y}$ the loss on its output.
Ordinary reconstruction is the case in which $\mathcal C$ is the identity. Later the
memory is reset to a standard state by an agent that holds $S^n$. The consumer never
sees $S^n$. Three numbers describe a code:

$$
R_n=\frac1n\log_2\lvert\mathcal M_n\rvert,\qquad
D_n=\frac1n\sum_{i=1}^n\mathbb{E}\,d_C(X_i,\hat X_i),\qquad
L_n=\frac1n H(M\mid S^n).
\tag{25.2}
$$

$R_n$ is the description rate, in bits per source symbol. $D_n$ is the average consumer
distortion. $L_n$ is the reset content of the memory relative to the retained side
information: the conditional entropy $H(M\mid S^n)$ of the index given what the reset
agent holds, per symbol. Paper V calls it the Landauer content. Landauer's bound, in its
conditional form, reads it as work: an ideal isothermal reset at temperature $T$ costs
at least

$$ W_n\ \ge\ n\,k_B T\ln 2\;L_n , \tag{25.3} $$

with $k_B$ Boltzmann's constant. This bound, its asymptotic tightness, and the memory
model are imported, not proved here (the paper cites Landauer 1961, del Rio and
co-authors 2011, and Faist and co-authors 2015; ledger rows PAPER-V.a and PAPER-V.d
record the import). It prices only the reversible lower limit of resetting a classical
degenerate memory, not sensing, transmission, error correction, or finite-time
operation. The codebook and any permanent lookup tables count as apparatus. Only the
index $M$ is reset.

A triple $(R,L,D)$ is **achievable** if there is a sequence of codes with

$$
\limsup_{n\to\infty}R_n\le R,\qquad
\limsup_{n\to\infty}L_n\le L,\qquad
\limsup_{n\to\infty}D_n\le D,
\tag{25.4}
$$

and $\mathrm{RW}_C(D)$ denotes the closure of the set of achievable pairs $(R,L)$ at
distortion $D$.

The two coordinates are separate because they answer to different parties. The consumer
needs the whole index and has no side information, so $R_n$ counts the size of the
memory. The reset agent holds $S^n$, so only the part of $M$ that $S^n$ does not predict
has to be discarded. The consumer enters the work only through the codes its distortion
admits: once the joint law of $(M,S^n)$ is fixed, the minimum reset work does not depend
on who the consumer is.

**Worked example: the size of the unit.** Boltzmann's constant is
$k_B=1.380649\times10^{-23}$ joules per kelvin and $\ln2=0.693147$. At $T=300$ kelvin
the factor in (25.3) is
$k_BT\ln2=1.380649\times10^{-23}\times300\times0.693147=2.871\times10^{-21}$ joules per
bit of reset content. A memory whose reset content is $0.1187$ bits per symbol (the
least content of the two-bit example below) therefore has a bound of
$0.1187\times2.871\times10^{-21}=3.41\times10^{-22}$ joules per symbol, and one with a
content of 1 bit has a bound of $2.871\times10^{-21}$ joules per symbol. The paper
states that real devices operate far above this scale. The numbers fix the unit and
describe no device.

![Figure 25.1](figures/ch25_fig1.svg)

*Figure 25.1. A schematic of the model. The encoder sees the source block and writes an index M into the memory. The consumer reads its reconstruction from M alone, so the memory must hold the whole index, and its size sets the description rate R of (25.2). Later a reset agent that holds the correlated block S^n returns the memory to a standard state. Only the part of M that S^n does not predict has to be discarded, which is the reset content L of (25.2), and Landauer's bound (25.3) reads that content as work. The side information reaches the reset agent and never the consumer.*

## Whose quantity this is

The conditional information $I(X;\hat X\mid S)$ is not new. It is the conditional
leakage of secure source coding (Villard and Piantanida 2013; Ekrem and Ulukus 2013).
The repository's novelty assessment (`articles/2026-10-01-ot-novelty-assessment.md`)
records that Paper V's discrete region is Villard and Piantanida's Theorem 3 with no
decoder side information, up to a constant, and that the paper's contribution is the
thermodynamic reading and the Gaussian corners. It lists that credit as owed by the
paper, and the paper's related-work section in the repository does not yet carry it.
The paper does credit the minimum of the work coordinate as the common-reconstruction
rate-distortion function of Steinberg (2009), and conditional entropy-constrained
quantization (Chou and co-authors, 1989 and 1990) as a precursor of the two-resource
view. Chapter 24 reads the same quantity as what a holder learns. Here it is what a
reset agent cannot recover from $S$.

## The single-letter region and the coding theorem

A **test channel** is a conditional law $q(\hat x\mid x)$ of one reconstruction symbol
given one source symbol. For a test channel the Markov chain $\hat X - X - S$ holds,
because the description is formed without $S$. Let

$$ \mathcal T_C(D)=\bigl\{q(\hat x\mid x):\ \mathbb{E}\,d_C(X,\hat X)\le D\bigr\} \tag{25.5} $$

be the channels that meet the distortion, and define the single-letter region

$$
\mathcal U_C(D)=\bigcup_{q\in\mathcal T_C(D)}
\bigl\{(R,L):\ R\ge I(X;\hat X),\ \ L\ge I(X;\hat X\mid S)\bigr\}.
\tag{25.6}
$$

Each channel contributes a quadrant whose corner is its pair of mutual informations.
"Single-letter" means that the region is computed from one copy of $(X,S)$, with no
block length in it.

**Lemma 1 (convexity).** Both coordinates are convex in the test channel `[proved]`
(ledger row PAPER-V.a, net sealed as registration 042). The first is classical. For the
second, the chain $\hat X-X-S$ gives $p(\hat x\mid x,s)=q(\hat x\mid x)$, so

$$ I(X;\hat X\mid S)=\sum_s p(s)\,I_{p(x\mid s)}(q), \tag{25.7} $$

where $I_{p(x\mid s)}(q)$ is the mutual information across the channel $q$ when the
input has law $p(x\mid s)$. Each term is convex in $q$ at a fixed input law, and the sum
has nonnegative weights. The route through
$I(X;\hat X)-I(S;\hat X)$ fails, because $I(S;\hat X)$ is itself convex in $q$; a
fresh-context audit (VI-8) caught that the first draft asserted the convexity without
an argument. The custody file records the net: 0 violations in 2,000 sampled midpoints,
which is a check and not a proof.

**Theorem 1 (region).** For a discrete memoryless pair $(X,S)$ on finite alphabets and
a bounded $d_C$, the closure of the achievable pairs at distortion $D$ equals the
single-letter region,

$$ \mathrm{RW}_C(D)=\mathcal U_C(D), \tag{25.8} $$

and no time sharing is needed. This is `[exploratory]` (ledger row PAPER-V.c). The
proof is written, and the audits VI-8, VI-41, VI-43 and VI-44 found no false step, but
the row records that no numerical check can fail on it: the tested corner is an
identity, and every other code tested sits at least 0.311 bits above the boundary.
Promotion needs a net on the converse steps and on binning, then a custody file.

*The converse, as the paper proves it.* The reconstruction $\hat X^n$ is a function of
$M$, so for any code

$$
\log_2\lvert\mathcal M_n\rvert\ \ge\ H(M)\ \ge\ I(X^n;M)\ \ge\ I(X^n;\hat X^n)\ \ge\ \sum_{i=1}^nI(X_i;\hat X_i),
\tag{25.9}
$$

$$
H(M\mid S^n)\ \ge\ I(X^n;M\mid S^n)\ \ge\ I(X^n;\hat X^n\mid S^n)\ \ge\ \sum_{i=1}^nI(X_i;\hat X_i\mid S_i).
\tag{25.10}
$$

The last step of each line uses that the pairs are independent across $i$ and that
conditioning reduces entropy (the paper's Appendix A). Each per-letter channel
$p(\hat x_i\mid x_i)$ satisfies $\hat X_i-X_i-S_i$, because $S_i$ is independent of the
other source symbols given $X_i$. Let $\bar q$ be the average of the $n$ per-letter
channels. Its distortion is exactly $D_n$, so $\bar q\in\mathcal T_C(D_n)$, and by
Lemma 1 the averages on the right of (25.9) and (25.10) are at least
$I_{\bar q}(X;\hat X)$ and $I_{\bar q}(X;\hat X\mid S)$. Every code therefore has
$(R_n,L_n)\in\mathcal U_C(D_n)$, at its own distortion. The passage from $D_n$ to the
limit $D$ uses that the set of channels between finite alphabets is compact, that the
distortion is linear in the channel, and that both mutual informations are continuous.

*Achievability.* Fix a channel $q\in\mathcal T_C(D)$ and $\epsilon\gt0$. Draw a codebook of
$2^{n(I(X;\hat X)+2\epsilon)}$ independent codewords from the output law of $q$. The
encoder stores the index $M$ of a codeword jointly typical with $x^n$, and the consumer
reads that codeword. This is the standard rate-distortion code, with rate
$I(X;\hat X)+2\epsilon$ and distortion at most $D+o(1)$. To bound the reset content,
partition the indices at random into $2^{n(I(X;\hat X\mid S)+3\epsilon)}$ bins and let
$B$ be the bin of $M$. Because $\hat X-X-S$,

$$ I(X;\hat X\mid S)=I(X;\hat X)-I(S;\hat X), \tag{25.11} $$

so each bin holds about $2^{nI(S;\hat X)}$ codewords, few enough that the packing
argument of Wyner and Ziv gives a decoder recovering $M$ from $(B,S^n)$ with error
probability tending to zero. That decoder is a device of the proof. The consumer still
receives no side information. Fano's inequality then gives

$$
H(M\mid S^n)\ \le\ H(B)+H(M\mid B,S^n)\ \le\ n\bigl(I(X;\hat X\mid S)+3\epsilon\bigr)+o(n).
\tag{25.12}
$$

One stored index thus has description rate $I(X;\hat X)$ and reset content
$I(X;\hat X\mid S)$. Since Lemma 1 makes the union (25.6) convex, no mixing of codes
over time is needed to reach the rest of the region. The ledger row PAPER-V.c names
GO-7, below, as the operational evidence for the binning step.

**Corollary 1 (endpoints).** Write

$$
R_C(D)=\min_{q\in\mathcal T_C(D)}I(X;\hat X),\qquad
L_C(D\mid S)=\min_{q\in\mathcal T_C(D)}I(X;\hat X\mid S),\qquad
W^\star_C(D,T\mid S)=k_BT\ln2\,L_C(D\mid S)
\tag{25.13}
$$

for the least rate, the least reset content, and the least ideal reset work per symbol.
The work endpoint has the same row and class as Theorem 1 (PAPER-V.c, `[exploratory]`).
The two minima can be attained by different channels, which is why the region carries
more than its two intercepts. $L_C(D\mid S)$ is Steinberg's common-reconstruction
function, and the paper places it between the function of Wyner and Ziv, in which the
reconstruction may use $S$, and the ordinary rate-distortion function:

$$ R_{\mathrm{WZ},C}(D\mid S)\ \le\ L_C(D\mid S)\ \le\ R_C(D). \tag{25.14} $$

The second inequality is $I(X;\hat X\mid S)\le I(X;\hat X)$, which follows from (25.11).

The scope is exact. Achievability is claimed for finite alphabets only. On general
alphabets the paper proves a per-code converse, $(R_n,L_n)\in\mathcal U(D_n)$, and the
passage to the limit $\mathcal U(D)$ uses a closed-graph property proved only for the
Gaussian regions below (also row PAPER-V.c, `[exploratory]`). Achievability with reset
side information on continuous alphabets is not claimed.

![Figure 25.2](figures/ch25_fig2.svg)

*Figure 25.2. A schematic of the binning step in the proof of Theorem 1, drawn for a codebook of 32 codewords placed in 8 bins of 4. The stored index names one codeword among all 32, which takes 5 bits, and the consumer needs all of it. The reset agent can tell the codewords of one bin apart with its side information, because codewords in the same bin are few enough to be distinguished by their correlation with S^n. So it needs only the bin label, 3 bits, to recover the index and clear the memory reversibly up to that label. In the proof the codebook has about 2^(n I(X;X̂)) codewords and about 2^(n I(X;X̂|S)) bins, and each bin holds about 2^(n I(S;X̂)) codewords, as (25.11) splits it. The numbers 32, 8 and 4 are for the drawing only.*

## The boundary and a two-bit example

Three further statements about $\mathcal U_C(D)$ are `[proved]` (row PAPER-V.a).

**Proposition 1 (supporting channels).** Because the region is convex, every exposed
point of its lower boundary minimizes, for some weight $\alpha\in[0,1]$ and some
multiplier $\beta\ge0$,

$$ J_{\alpha,\beta}(q)=\alpha\,I(X;\hat X)+(1-\alpha)\,I(X;\hat X\mid S)+\beta\,\mathbb{E}\,d_C(X,\hat X). \tag{25.15} $$

Where $q(\hat x\mid x)\gt0$, the minimizing channel satisfies

$$
q(\hat x\mid x)=\frac{q(\hat x)^{\alpha}\,\prod_s q(\hat x\mid s)^{(1-\alpha)p(s\mid x)}\,2^{-\beta d_C(x,\hat x)}}
{\sum_{\tilde x}q(\tilde x)^{\alpha}\,\prod_s q(\tilde x\mid s)^{(1-\alpha)p(s\mid x)}\,2^{-\beta d_C(x,\tilde x)}},
\tag{25.16}
$$

with $q(\hat x)=\sum_xp(x)q(\hat x\mid x)$ the output law and
$q(\hat x\mid s)=\sum_xp(x\mid s)q(\hat x\mid x)$ the output law seen by the reset agent.
The proof differentiates (25.15) with one normalization multiplier per $x$. Lemma 1
makes the objective convex, so the stationarity conditions are sufficient. At
$\alpha=1$ the factor in $s$ disappears and (25.16) is the fixed point of Blahut and
Arimoto for the rate-distortion function. At $\alpha=0$ it supports the least-content
endpoint. The custody file notes that the fixed-point residual of the net is an
identity of the iteration that produces the channel and cannot fail; the check that can
fail is that no random channel beat the computed minimum, and the closest was 0.26%
above it.

**Paper V's Cor. 2 (exact output).** For a deterministic consumer output
$U=\mathcal C(X)$ recovered exactly,

$$ R_C(0)=H(U),\qquad L_C(0\mid S)=H(U\mid S). \tag{25.17} $$

Choosing the reproduction to be $U$ attains both, and any zero-distortion reproduction
determines $U$, so data processing gives the matching lower bounds. The object that is
priced is the consumer's output $U$, not the source $X$.

**Proposition 2 (two bits).** Let $X=(A,B)$ be two independent fair bits, let the reset
agent hold $S=A$, and let the distortion be the average Hamming distortion
$\tfrac12\mathbf 1\{a\ne\hat a\}+\tfrac12\mathbf 1\{b\ne\hat b\}$. For $0\le D\le1/4$
the lower boundary is

$$
R(t)=2-h_2(t)-h_2(2D-t),\qquad L(t)=1-h_2(2D-t),\qquad 0\le t\le D,
\tag{25.18}
$$

with $h_2(x)=-x\log_2x-(1-x)\log_2(1-x)$ the binary entropy and $t$ the error
probability placed on $A$, which leaves $2D-t$ on $B$. The proof bounds any channel
with error probabilities $D_A$ and $D_B$ on the two bits:
$R=I(A;Y)+I(B;Y\mid A)\ge 1-h_2(D_A)+1-h_2(D_B)$ and
$L=I(B;Y\mid A)\ge1-h_2(D_B)$, where $Y$ is the reproduction. The bit $A$ costs the
reset agent nothing, since it holds $A$. Two independent binary symmetric channels meet
both bounds at once. A point that is not dominated spends the whole budget,
$D_A+D_B=2D$, and for $D_A\gt D$ the reflected allocation has the same rate and less
content, so only $0\le t\le D$ remains.

**Worked example: the two-bit boundary at $D=0.15$.** The budget is $D_A+D_B=0.30$. The
needed entropies are $h_2(0.05)=0.28640$, $h_2(0.15)=0.60984$, $h_2(0.25)=0.81128$ and
$h_2(0.30)=0.88129$.

| allocation | $D_A$ | $D_B$ | $R$ from (25.18) | $L$ from (25.18) |
|---|---|---|---|---|
| $t=0$, all error on $B$ | 0 | 0.30 | $2-0-0.88129=1.1187$ | $1-0.88129=0.1187$ |
| $t=0.05$ | 0.05 | 0.25 | $2-0.28640-0.81128=0.9023$ | $1-0.81128=0.1887$ |
| $t=D=0.15$, error split evenly | 0.15 | 0.15 | $2-2\times0.60984=0.7803$ | $1-0.60984=0.3902$ |
| reversed, all error on $A$ | 0.30 | 0 | $2-0.88129-0=1.1187$ | $1-0=1.0000$ |

Moving from the first row to the third lowers the rate by $0.3384$ bits and raises the
content by $0.2715$ bits. The last row is not on the boundary. It has the rate and the
distortion of the first row, and its content is $1/0.1187=8.42$ times as large,
because all the error has been put on the bit the reset agent already knows and none on
the bit it must discard. Two descriptions with the same rate and the same distortion
can therefore differ in reset content by 0.88 bits per symbol.

Two limits stand beside this row. The
boundary is that of the achievable region only through Theorem 1, which is
`[exploratory]`. The custody file `claims/custody/PAPER-V.a.md` records that the
net covers $D=0.15$ only, with slack from 0.0074 to 0.13 bits depending on direction,
and that a 0.015-bit raise of the boundary for $t\lt0.9D$ was not caught. A mutation test
of the nets fired 18 of 18 gates and 9 of 17 probes, and was committed only after its
runs.

![Figure 25.3](figures/ch25_fig3.svg)

*Figure 25.3. The lower boundary of the rate and reset-content region for two fair bits (A, B) with the reset agent holding A, at average Hamming distortion D = 0.15, drawn from (25.18). Moving along the curve shifts the allowed error from B to A. The endpoint at the lower right puts all error on B, the bit the reset agent does not know, and has the least content, 0.1187 bits, at rate 1.1187. The endpoint at the upper left splits the error evenly and has the least rate, 0.7803 bits, at content 0.3902. The point between them is the worked example at t = 0.05. The cross is the allocation with the two errors reversed: the same rate and the same distortion as the lower-right endpoint, and a content of 1 bit, 8.42 times as much. It lies inside the region and is not on the boundary.*

## Gaussian sources

For a Gaussian source the alphabets are continuous and squared error is unbounded, so
Theorem 1 does not apply as proved, and the results are statements about
the single-letter region $\mathcal U(D)$. All three below are `[proved]` (ledger row
PAPER-V.b, net sealed as registration 044; its fresh-context passes are VI-9, VI-41,
VI-43, VI-44 and VI-46 to VI-49). By the per-code converse above they bound the rate and
the reset content of every code from below. That reading belongs to row PAPER-V.c.

*No side information.* Let $X\sim\mathcal N(0,\Sigma)$ with $\Sigma\succ0$, let the
distortion be $(x-\hat x)^{\mathsf T}P_C(x-\hat x)$ with $P_C$ the consumer's read
operator of Chapter 7, and let $\lambda_1,\dots,\lambda_r$ be the nonzero
eigenvalues of $\Sigma^{1/2}P_C\Sigma^{1/2}$. For $0\lt D\lt\sum_i\lambda_i$,

$$
R_C(D)=L_C(D)=\frac12\sum_{i=1}^r\Bigl[\log_2\frac{\lambda_i}{\theta}\Bigr]_+,
\qquad\text{with }\theta\text{ set by }\sum_{i=1}^r\min\{\lambda_i,\theta\}=D,
\tag{25.19}
$$

where $[x]_+=\max\{x,0\}$ (Paper V's Cor. 4). The proof changes variables to the
eigenmodes, which are independent Gaussians of variance $\lambda_i$ under plain squared
error, bounds any channel by the vector result below with every correlation zero, and
attains the bound with a product of scalar channels. With no side information the two
coordinates coincide, and directions in the null space of $P_C$ cost neither rate nor
content, provided they are never written to the memory. The row excludes its operational
reading and the case of singular $\Sigma$, which is proved but not netted. Its own check
in Paper V's sealed net is circular (VI-41), so its net is Paper III's rate-identity
harness.

**Worked example: water-filling with two modes.** Take $\lambda=(4,1)$. At $D=1$ the
level $\theta=0.5$ gives $\min\{4,0.5\}+\min\{1,0.5\}=1$, both modes are active, and
(25.19) gives $\tfrac12\log_2(4/0.5)+\tfrac12\log_2(1/0.5)=1.5+0.5=2$ bits. At $D=3$
the level $\theta=2$ gives $\min\{4,2\}+\min\{1,2\}=2+1=3$. The second mode is given
distortion equal to its whole variance and drops out, and (25.19) gives
$\tfrac12\log_2(4/2)=0.5$ bits. With the unit of the first worked example, the work
bound at $D=1$ and 300 kelvin is $2\times2.871\times10^{-21}=5.74\times10^{-21}$ joules
per symbol.

*Scalar source.* Let $(X,S)$ be jointly Gaussian with zero mean, variance $\sigma^2$ of
$X$, correlation coefficient $\rho\in(-1,1)$, squared error, and $0\lt D\lt\sigma^2$. Then

$$
\mathcal U(D)=\Bigl\{(R,L):\ R\ge\tfrac12\log_2\frac{\sigma^2}{D},\ \
L\ge\tfrac12\log_2\frac{\sigma^2(1-\rho^2)+\rho^2D}{D}\Bigr\}
\tag{25.20}
$$

(Paper V's Prop. 3). The region is one quadrant, and one channel attains both bounds, so a
scalar source has no trade-off between rate and work. The discount

$$ R_{\min}-L_{\min}=\tfrac12\log_2\frac{\sigma^2}{\sigma^2(1-\rho^2)+\rho^2D} \tag{25.21} $$

decreases in $D$ and tends to $I(X;S)=\tfrac12\log_2\frac{1}{1-\rho^2}$ as $D\to0$.

The proof normalizes $\sigma=1$ and describes a channel by two second moments,
$c=\operatorname{Cov}(X,\hat X)$ and $v=\operatorname{Var}\hat X$. Under $\hat X-X-S$
these fix all second moments of $(X,\hat X,S)$, and the distortion constraint reads
$1-2c+v\le D$. The conditional entropy of $X$ given $(\hat X,S)$ is at most that of a
Gaussian with the variance of the best linear estimate, which gives
$L\ge\tfrac12\log_2\frac{v-\rho^2c^2}{v-c^2}$ for any reproduction alphabet. On the line
where the constraint binds, the minimum of the right side is at $c=v=1-D$ and equals the
bound in (25.20). The channel $\hat X=(1-D)X+W$, with $W\sim\mathcal N(0,D(1-D))$
independent of $(X,S)$, has exactly these moments and attains both bounds.

**Worked example: a scalar corner.** Take $\sigma^2=1$, $\rho=0.8$ and $D=0.25$. The
least rate is $\tfrac12\log_2(1/0.25)=1$ bit. In (25.20),
$\sigma^2(1-\rho^2)+\rho^2D=0.36+0.64\times0.25=0.52$, so the least content is
$\tfrac12\log_2(0.52/0.25)=\tfrac12\log_2 2.08=0.5283$ bits. The discount (25.21) is
$1-0.5283=0.4717$ bits, against a ceiling of
$I(X;S)=\tfrac12\log_2(1/0.36)=0.7370$ bits. At $D=0.01$ the same formulas give
$3.3219$ and $2.5977$ bits, a discount of $0.7242$: as the description sharpens, almost
all of what $S$ knows about $X$ comes off the reset content. The setting of the second
GO-7 run below is $\rho=0.98$ and $D=0.25$, for which
$0.0396+0.9604\times0.25=0.2797$ and the least content is
$\tfrac12\log_2(0.2797/0.25)=0.081$ bits against a rate of 1 bit.

*Vector source.* For $r$ independent pairs $(X_i,S_i)$ with variances $\sigma_i^2$,
correlations $\rho_i\in(-1,1)$, weights $p_i\gt0$ in the distortion
$\sum_ip_i(x_i-\hat x_i)^2$, and $c_i=\sigma_i^2(1-\rho_i^2)$, the lower
boundary is traced by $\alpha\in[0,1]$. Mode $i$ receives distortion
$d_i=\min\{\sigma_i^2,\delta_i\}$, with $\delta_i$ the positive root of

$$ 2\mu p_i\rho_i^2\,\delta^2+(2\mu p_ic_i-\alpha\rho_i^2)\,\delta-c_i=0 \tag{25.22} $$

(and $\delta_i=1/(2\mu p_i)$ when $\rho_i=0$), with $\mu\gt0$ set by $\sum_ip_id_i=D$. The
boundary point is

$$
R=\sum_i\tfrac12\log_2\frac{\sigma_i^2}{d_i},\qquad
L=\sum_i\tfrac12\log_2\frac{c_i+\rho_i^2d_i}{d_i}
\tag{25.23}
$$

(Paper V's Prop. 4, reset water-filling). The proof applies the chain-rule step of the
converse across the independent modes in place of time, so that every channel is
bounded mode by mode by the scalar corner at its own $d_i$. What is left is to choose
the $d_i$ to minimize $\alpha R+(1-\alpha)L$ under the budget. Both per-mode functions
are convex in $d_i$, so the stationarity condition is sufficient, and clearing
denominators in it gives (25.22). At $\alpha=1$ this is classical reverse
water-filling. At $\alpha=0$ it moves distortion toward the modes the reset agent knows
least. The trade-off returns because modes differ in $\rho_i$.

**Worked example: two modes that the reset agent knows unequally.** Take unit variances,
$\rho=(0.95,0)$, weights $p=(1,1)$ and $D=0.5$, so $c=(0.0975,1)$. At $\alpha=1$ the
allocation is the classical one, $d=(0.25,0.25)$. Then
$R=\tfrac12\log_24+\tfrac12\log_24=2$ bits, and in (25.23)
$c_1+\rho_1^2d_1=0.0975+0.9025\times0.25=0.3231$, so
$L=\tfrac12\log_2(0.3231/0.25)+\tfrac12\log_2(1/0.25)=0.1851+1=1.1851$ bits. At
$\alpha=0$ the level is $\mu=1.4215$. Mode 2 gets $d_2=1/(2\mu)=0.3517$. Mode 1 solves
(25.22), $2.5658\,\delta^2+0.2772\,\delta-0.0975=0$, whose positive root is
$d_1=0.1483$, and $d_1+d_2=0.5$. Then
$R=\tfrac12\log_2(1/0.1483)+\tfrac12\log_2(1/0.3517)=1.3769+0.7537=2.1306$ bits and
$L=\tfrac12\log_2(0.2313/0.1483)+0.7537=0.3208+0.7537=1.0745$ bits. The two endpoints
differ by $1.1851-1.0745=0.1105$ bits of content (with unrounded values) and
$2.1306-2=0.1306$ bits of rate. The least-content
allocation gives more distortion to the mode about which the reset agent knows nothing
and less to the mode it nearly knows. The custody file `claims/custody/PAPER-V.b.md`
records the same two differences as re-derived in the audit VI-44. It also
records that the component inequalities of the proof are netted only in part, and that
the code-level reading of both propositions belongs to row PAPER-V.c.

*Memory banks at different temperatures.* If eigenmode $i$ is reset in a separate bank
at temperature $T_i$, the least work is at

$$ d_i^\star=\min\{\lambda_i,\nu T_i\},\qquad \sum_{i=1}^rd_i^\star=D, \tag{25.24} $$

for a level $\nu\gt0$ (Paper V's Prop. 5, `[proved]`, row PAPER-V.a, as an
optimization inside an imported memory model). Each active mode costs
$\tfrac{k_BT_i}{2}\ln(\lambda_i/d_i)$, and setting the derivative of the sum to a common
multiplier gives $d_i$ proportional to $T_i$. For $\lambda=(4,1)$, $T=(300,600)$ kelvin
and $D=0.9$, the level is $\nu=0.9/900=0.001$ per kelvin and $d^\star=(0.3,0.6)$, where
equal temperatures would give $(0.45,0.45)$. More distortion goes to the mode stored in
the hotter bank.

![Figure 25.4](figures/ch25_fig4.svg)

*Figure 25.4. Gaussian sources, drawn from the formulas of the text. Left: a scalar pair with unit variance and correlation 0.8. The upper curve is the least rate and the lower curve the least reset content of (25.20), against the distortion D. One channel attains both, so at each D the region is a single corner. The gap between the curves is the discount (25.21), which at D = 0.25 is 1 − 0.5283 = 0.4717 bits and grows toward I(X;S) = 0.7370 bits as D falls. Right: two unit-variance modes with correlations 0.95 and 0, equal weights and D = 0.5. The lower boundary of (25.22) and (25.23) runs from the least-rate point (2.0000, 1.1851) at alpha = 1 to the least-content point (2.1306, 1.0745) at alpha = 0, a difference of 0.1306 bits of rate and 0.1105 bits of content. The trade-off that a scalar source lacks returns when modes differ in what the reset agent knows about them.*

## Storing the full block before projecting

**Theorem 2 (materialization).** If one register holds the full block $A=X^n$ and a
second holds any deterministic description $M=f_n(A)$, the reset content of the pair is

$$ H(A,M\mid S^n)=H(A\mid S^n)=n\,H(X\mid S), \tag{25.25} $$

whatever distortion $M$ meets. This is `[exploratory]` (ledger row PAPER-V.d). The
mathematics is one line of the chain rule: $M$ is a function of $A$, so it adds no
entropy to the pair, and the block is i.i.d. Resetting the two registers in sequence
gives the same total, $H(A\mid M,S^n)+H(M\mid S^n)$. The content of the theorem is the
imported Landauer reading, and the row records that no net can fail on it.

An observer that writes only $M$ pays $L_C(D\mid S)$ of (25.13) instead. The difference,
in work per symbol, is

$$
\Delta W_C(D,T\mid S)=k_BT\ln2\,\bigl[H(X\mid S)-L_C(D\mid S)\bigr],
\qquad
\Delta W_C(0,T\mid S)=k_BT\ln2\;H(X\mid U,S),
\tag{25.26}
$$

the second form holding at zero distortion for a deterministic output $U=\mathcal C(X)$,
by (25.17). In the two-bit source with $S=A$, $H(X\mid S)=H(B)=1$ bit. A consumer whose
output is $U=A$ has $L_C(0\mid S)=H(A\mid A)=0$, so storing the full pair first costs 1
bit of reset content per symbol that a direct description of $A$ does not. Compressing
after the full record exists saves rate and later storage. It does not return this
content, unless the discarded detail is kept and reversibly uncomputed.

## Several consumers

One memory serving consumers $1,\dots,m$, with consumer $j$ reading
$\hat X_j^n=g_{j,n}(M)$ at distortion $D_j$, has the joint single-letter region

$$
\mathrm{RW}_{1:m}(D_1,\dots,D_m)=\overline{\operatorname{conv}}\bigcup_{q}
\bigl\{(R,L):\ R\ge I(X;\hat X_1,\dots,\hat X_m),\ \ L\ge I(X;\hat X_1,\dots,\hat X_m\mid S)\bigr\},
\tag{25.27}
$$

the union being over joint channels $q(\hat x_1,\dots,\hat x_m\mid x)$ that meet every
consumer's distortion (Theorem 3, `[exploratory]`, row PAPER-V.c). The proof treats the
vector of reconstructions as one reproduction symbol in Theorem 1.

For exact outputs $U_j=\mathcal C_j(X)$,
with consumer $j$ decoding from its own memory $M_j$ alone, the least summed content
under independent reset is $\sum_jH(U_j\mid S)$ per symbol, and under coordinated reset
(each reset may use the memories not yet cleared) it is $H(U_1,\dots,U_m\mid S)$. They
differ by the conditional total correlation

$$ \mathrm{TC}(U_1;\dots;U_m\mid S)=\sum_{j=1}^mH(U_j\mid S)-H(U_1,\dots,U_m\mid S)\ \ge 0 \tag{25.28} $$

(Corollary 3, `[exploratory]`, row PAPER-V.d). The proof holds at every block length.
The outputs are functions of the memories, so a joint memory has
$H(M\mid S^n)\ge nH(U_1,\dots,U_m\mid S)$. Memories reset in sequence, each against
$S^n$ and those not yet cleared, cost

$$ \sum_{j=1}^mH(M_j\mid M_{j+1},\dots,M_m,S^n)=H(M_1,\dots,M_m\mid S^n) \tag{25.29} $$

by the chain rule, so the same bound applies. Reset independently they cost
$\sum_jH(M_j\mid S^n)\ge n\sum_jH(U_j\mid S)$. The code $M_j=U_j^n$ meets all three
bounds with equality.

**Worked example: two records that share a bit.** Let $X=(A,B,C)$ be three independent
fair bits, $S=A$, $U_1=(A,B)$ and $U_2=(B,C)$. This is the source of the GO-9 run below.
Then $H(U_1\mid S)=H(B)=1$ bit and $H(U_2\mid S)=H(B,C)=2$ bits, so independent reset
costs $3$ bits per symbol. The joint output is all of $X$, and
$H(U_1,U_2\mid S)=H(B,C)=2$ bits, so coordinated reset costs $2$. The total correlation
(25.28) is $3-2=1$ bit: the shared bit $B$ is paid once if one record may be used to
clear the other, and twice if not.

Its history is part of the result. The
audit VI-41 found that Corollary 3 had no written proof. The audit VI-43 found that the
restated corollary omitted the condition that consumer $j$ reads $M_j$ alone, without
which the independent-reset clause is false: one memory could then hold every output
and the others be empty. Both were fixed on 2026-11-21. The ledger
also records that the class of row PAPER-V.d was written by the assistant after the
author's reply of 2026-11-21 ("yes, I accept. Proceed as you recommend") to a question
about the split and the class of that row, a question that carried no recommendation
for the row, and that the class is open to the author's revision.

## Staleness

Let $X_0,X_1,\dots$ be a stationary Markov chain and let $M$ be made from $X_0$,
conditionally independent of the future given $X_0$. If the reset agent holds $X_t$,

$$ L_t=H(M\mid X_t)=H(M)-I(M;X_t), \tag{25.30} $$

and $L_t$ is nondecreasing in $t$ (Paper V's Prop. 6, `[proved]`, row PAPER-V.a). The
identity is the definition of mutual information. For the monotonicity, the hypothesis
makes $M-X_t-X_{t+1}$ a Markov chain, and data processing gives
$I(M;X_{t+1})\le I(M;X_t)$. The unconditional content $H(M)$ does not change with age.
What changes is the share of it that the present state can account for.

For a fair bit that flips with probability $p\in(0,1/2)$ per step and $M=X_0$, the
probability that the bit at age $t$ differs from the stored one is

$$ q_t=\Pr\{X_t\ne X_0\}=\tfrac12\bigl(1-(1-2p)^t\bigr), \tag{25.31} $$

and

$$ L_t=H(X_0\mid X_t)=h_2(q_t),\qquad I(X_0;X_t)=1-h_2(q_t). \tag{25.32} $$

The reset content and the predictive information sum to 1 bit at every age.

**Worked example: the aging bit at $p=0.05$.** Here $1-2p=0.9$. At age 8,
$0.9^8=0.4305$, so $q_8=\tfrac12(1-0.4305)=0.2848$ and $L_8=h_2(0.2848)=0.8619$ bits,
leaving $0.1381$ bits of predictive information. The other ages of the GO-8 run follow
in the same way:

| age $t$ | 0 | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|---|
| $q_t$ from (25.31) | 0 | 0.0500 | 0.0950 | 0.1719 | 0.2848 | 0.4073 | 0.4828 | 0.4994 |
| $L_t$ from (25.32), bits | 0 | 0.2864 | 0.4529 | 0.6621 | 0.8619 | 0.9751 | 0.9991 | 1.0000 |

Chapter 19 treats age as what makes a certificate false.
Here the same age raises the work of clearing the record that the certificate was read
from. Chapter 27 takes up which access to the context makes age matter (ledger row
GO-12, `[predicted]`).

![Figure 25.5](figures/ch25_fig5.svg)

*Figure 25.5. Reset content against the age of the side information, for a record of one fair bit that flips with probability 0.05 per step (Paper V's Proposition 6 and (25.32)). At age 0 the reset agent knows the bit and the content is 0. As the side information ages the content rises toward 1 bit, and the predictive information, the complement, falls toward 0. The two sum to 1 bit at every age. The marked points are the rows of the table in the text; at age 8 the content is 0.8619 bits. The curves are the formula of the text, not a measurement; the measured thresholds are under GO-8 below.*

## What is machine-checked

The build record `paper/consumer-relative-landauer-lean-blocks-2026-11-21.txt` and
`lean/README.md` state that seven Lean modules compile with no `sorry` and that the
audited theorems use only the standard axioms. On a finite-alphabet entropy layer they
cover Theorem 2's identity (25.25), Corollary 3 for $m$ consumers at every blocklength,
Paper V's Prop. 6 on the law of the whole path, and the per-code converse chain of
Theorem 1 for deterministic codes, which is (25.10). Not formalized: the
Landauer reading, randomized
encoders, Lemma 1, the region and all of achievability, Paper V's Cor. 2, and every
Gaussian result. The audits VI-50 and VI-51 read the formal statements of six modules against
the paper and found none unfaithful. `Covering.lean` has had no such reading. `claims/FRONTIER.md`
(row G14) records that no class changes on this account until a charter rule is added.

## Three operational results

These experiments run finite-length random codebooks and ask at what bin rate a
maximum-likelihood decoder recovers the stored index from its bin and the side
information. They carry out the binning step of Figure 25.2 as an actual decoder: build
a random codebook, encode source blocks, place the indices in random bins at a bin rate
$r_b$ bits per symbol, and try to recover the index from the bin label and $S^n$. A
control decoder gets the bin label and no side information. No physical work is
measured. All information quantities marked with a hat are computed from the channel
the code realized.

**GO-7, separation** `[replicated]` (registrations 043, 045, 047; 046 is a miss). The
source of registration 043 is the two-bit source of Proposition 2. An
index needing $\hat R\approx0.67$ bits per symbol to describe is recovered from side
information at bin rate $0.26=0.39\hat R$ (error at $n=32$: 0.15, 0.06, 0.03 at bin
rates 0.13, 0.19, 0.26). Below its conditional content, at bin rate 0.03, the error
rises from 0.445 to 0.67 with $n$. The full curve at $n=32$ (100 trials, measured
$\hat R=0.672$, $\hat L=0.069$, $\hat D=0.213$) is:

| bin rate $r_b$ | 0.03 | 0.08 | 0.13 | 0.19 | 0.26 | 0.35 | 0.50 |
|---|---|---|---|---|---|---|---|
| error with $S^n$ | 0.67 | 0.43 | 0.15 | 0.06 | 0.03 | 0.01 | 0.00 |
| error of the control, no $S^n$ | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

Across block lengths $n=12,16,20,24,28,32$ the error at bin rate 0.26 is
0.13, 0.11, 0.06, 0.04, 0.05, 0.03, and at bin rate 0.03 it is
0.445, 0.455, 0.575, 0.535, 0.725, 0.67. Without $S$ the error is 1.00 at every bin
rate at $n=32$; at the shortest block, $n=12$, the control's error is between 0.915 and
1.00.
Registration 043 passed 7 of 7 gates, 045 passed 6 of 6 across 5 codebooks (spread
0.03: the five errors at bin rate 0.26 and $n=32$ are 0.01, 0.03, 0.02, 0.04, 0.03, and
at bin rate 0.03 they are 0.63, 0.72, 0.75, 0.64, 0.69), and 047, on a scalar Gaussian
source with $\rho=0.98$ and target $D=0.25$, passed 6 of 6 (decoding at $0.41\hat R$
with error 0.17 at $n=24$, where $\hat R=0.885$ and the bin rate is 0.36; the error at
bin rate 0.05 is 0.79, and the control's error is at least 0.995). Registration 046, the
first Gaussian run, is a recorded
miss at 4 of 6: two instrumentation windows were set wrongly, the four physics gates
passed, and 047 is the corrected rerun with those gates unchanged. In 250 random
sources, 29.6% show endpoint gaps above 0.01 bit (median 0.004, maximum 0.067), so the
separation is small without structure in $S$.

**GO-8, staleness** `[replicated]`, with a caveat (registrations 049 and 053,
superseding 048 and 051; 048 missed at 4 of 5 on its control gate). A record of a
binary Markov chain with $p=0.05$ is binned once, and the decoder is given the chain's
state at age $t$. The registered prediction for the decodable bin rate is

$$ r_b^{\mathrm{pred}}(t)=R_c-1+h_2(\hat d\ast q_t),\qquad a\ast b=a(1-b)+b(1-a), \tag{25.33} $$

where $R_c$ is the codebook rate, $\hat d$ the realized fraction of positions in which
the stored codeword differs from $X_0$, and $q_t$ is (25.31). The term
$1-h_2(\hat d\ast q_t)$ is the information per symbol that the aged state carries about
the codeword. In registration 049, $R_c=0.55$, $\hat d=0.1148$, $n=40$ and 200 trials.
At age 0, $h_2(0.1148)=0.5142$ and the prediction is $0.55-1+0.5142=0.064$. At age 8,
$0.1148\ast0.2848=0.3342$, $h_2=0.9191$, and the prediction is $0.469$. The measured
threshold is the smallest bin rate on a grid spaced 0.075 apart at which the error is at
most 0.25:

| age $t$ | 0 | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|---|
| predicted, (25.33) | 0.064 | 0.168 | 0.247 | 0.357 | 0.469 | 0.535 | 0.549 | 0.550 |
| measured | 0.100 | 0.175 | 0.325 | 0.400 | 0.550 | 0.550 | 0.550 | 0.550 |
| error at bin rate 0.175 | 0.00 | 0.225 | 0.495 | 0.795 | 0.98 | 1.00 | 1.00 | 1.00 |

For a fixed record of a binary Markov chain with $p=0.05$,
the decodable bin rate rises from 0.10 to 0.55 bits per symbol across ages 0 to 64,
within one grid step of the prediction at every age, and a fixed bin rate goes from 1%
error at age 0 to 100% at age 32. Two details of the files stand beside that sentence,
which is the ledger's. The largest differences in the table are 0.078 at age 2 and
0.081 at age 8, slightly more than the grid spacing of 0.075 and inside the registered
bar of 0.11. The 1% at age 0 is the value of registration 048; in 049 the error at bin
rate 0.175 and age 0 is 0.00, as the table shows.

On a Gaussian first-order autoregressive source (coefficient 0.9, so the correlation at
age $t$ is $0.9^t$; registration 053, $n=22$, 250 trials, realized distortion 0.279,
codebook rate 1.0455) the prediction is the codebook rate minus the discount (25.21) at
unit variance. At age 0 that is $1.0455-\tfrac12\log_2(1/0.279)=1.0455-0.9208=0.125$.
The thresholds, here interpolated between grid points, rise from 0.189 to 1.051, and
the error at bin rate 0.35 goes from 0.076 to 1.00:

| age $t$ | 0 | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|
| predicted | 0.125 | 0.413 | 0.583 | 0.777 | 0.942 | 1.027 | 1.045 |
| measured | 0.189 | 0.579 | 0.762 | 0.920 | 1.024 | 1.047 | 1.051 |
| error at bin rate 0.35 | 0.076 | 0.696 | 0.88 | 0.996 | 1.00 | 1.00 | 1.00 |

The largest difference is 0.179, against a registered bar of 0.20, and the measured rise
is 0.862 against 0.920 predicted. In both tables the measured threshold is at or above the
prediction at every age.

The caveat stands at the same weight as the result. Registration 051 missed at 3
of 5. Registration 053, as executed, also recorded a miss: it failed only its control
gate, only on bins holding a single codeword, where an exact test must return a
p-value of 1.0 and the function `binom_sf` ignored its count argument when the success
probability was 1. The fix was made after the run. The as-executed result file is
committed unchanged, the rerun used the same seeds, the experimental data is
bit-identical, and the physics gates passed in the as-executed run too. The notes
(`experiments/GO-landauer-gaussian-secondsettings-NOTES.md`) call this the third
control-instrument defect of the campaign, and the `[replicated]` class of GO-8 rests
on the correction. The same notes record what the two misses of 051 were: the gate on
the error at age 0 failed by one trial (13 errors in 120 where the bar allowed 12), and
the control gate used a normal approximation where it does not hold. The first bar was
kept exactly as sealed in 053, where the error at age 0 is the 0.076 of the table.

**GO-9, coordinated reset** `[replicated]`, with the same caveat (registrations 050
and 054, the latter superseding 052). The source of registration 050 is the three-bit
source of the worked example above, with each record a lossy description at a realized
per-bit distortion $\hat d=0.0631$ ($n=16$, 150 trials, codebook rate 1.5, grid spacing
0.15). The registered prediction for the saving is

$$ \mathrm{gap}_{TC}=1-h_2(\hat d\ast\hat d), \tag{25.34} $$

the information that one record's noisy copy of the shared bit carries about the
other's. Here $\hat d\ast\hat d=2\times0.0631\times0.9369=0.1182$, $h_2=0.5243$, and the
gap is $0.476$ bits per symbol, against the 1 bit of the exact case.

| record | independent reset | coordinated reset | saving | mismatched pairing |
|---|---|---|---|---|
| $M_1$, describes $(A,B)$ | 0.95 | 0.35 | 0.60 | 1.25 |
| $M_2$, describes $(B,C)$ | 1.55 | 1.10 | 0.45 | 1.55 |

With two records sharing a component, recovering either
record with the other intact lowers the decodable threshold by 0.60 and 0.45 bits per
symbol against 0.476 predicted (050, binary, 6 of 6 gates), including on the record
whose own side information is useless. A mismatched pairing saves nothing. The 0.35 is
the lowest rate of the grid, so the first saving is at least 0.60 as measured on that
grid. On the
Gaussian source, 054 ($n=14$, 250 trials) measured thresholds of 0.869 and 0.676 for
the first record and 1.524 and 1.328 for the second, savings of 0.193 and 0.196, which
is 0.56 of the asymptotic gap of 0.3475; the registered bar was 0.40 of that gap.
Registration 052 missed at 5 of 6, its saving on the first record being 0.1316 against
a bar of 0.1331, and 054's pass rests on the same post-hoc fix to the
control statistic, with the same record: as executed a miss on single-codeword bins
only, data bit-identical between runs.

![Figure 25.6](figures/ch25_fig6.svg)

*Figure 25.6. Two of the measured runs, drawn from the tables of the text. Left: registration 043 at block length 32. The decoder that holds the side information recovers the stored index with error 0.03 at a bin rate of 0.26 bits per symbol, which is 0.39 of the measured description rate 0.67, and its error rises to 0.67 at bin rate 0.03, below the measured conditional content 0.069. The control decoder without side information fails in every trial at every bin rate. Right: registration 049. The bin rate at which a fixed record becomes decodable, against the age of the side information, beside the prediction (25.33). The measured value can only fall on the grid of bin rates, spaced 0.075 apart; the largest difference from the prediction is 0.081, inside the registered bar of 0.11. No physical work is measured in either run.*

## What is still open

- Theorem 1, Theorem 3 and Corollary 1: nets on the converse steps and on binning, then
  a custody file (row PAPER-V.c, `[exploratory]`).
- Corollary 3: a search net over small codes for the independent-reset clause.
  Theorem 2 stays `[exploratory]` unless the charter gains a rule for such identities
  (row PAPER-V.d).
- Achievability with reset side information on continuous alphabets: not proved.
- The Lean attempt at Theorem 1's finite-alphabet achievability: paused on 2026-11-21
  with two of four milestones done (`claims/FRONTIER.md`, row G14).
- Gaussian coupling in which $\Sigma$, the conditional covariance given $S$, and $P_C$
  are not simultaneously diagonal: left open in the paper.
- Sources with memory, finite blocklength, quantum memories, and the cost of acquiring
  $S$: outside the model.
- Proposition 2's net at other distortions, and Paper V's Cor. 4 for singular
  $\Sigma$: not netted.
- The citation of Villard and Piantanida and of Ekrem and Ulukus in the paper: owed.
