# Chapter 27 — Access Width: Staleness, Processes, and Causal Erasure

Chapter 25 priced the reset of a stored record against a context the eraser holds, and
Chapter 26 priced serving two consumers from one record. Both were static: the source
was memoryless and the context was simultaneous with the record. Chapter 19 put a clock
on certificates. This chapter puts a clock on the reset. It covers four ledger rows:
GO-12 `[predicted]`, GO-13 `[demonstrated]`, GO-14 `[predicted]`, and a measurement on a
serving stack (registration 077) whose two sealed predictions came out one
`[demonstrated]` and one `[refuted]`. The rows are long because they record what was
corrected, and those corrections are reported here beside the statements they changed.

One caution on scope applies to the whole chapter. The spectral theorems hold for a
circulant (periodic) embedding of the process, and their transfer to ordinary finite
windows is imported with four lemmas that are not proved. The sources are problem
statements and two paper skeletons with open placeholders
(`paper/paper-VI-spectral-conditional.tex`, `paper/paper-VII-dynamic-tax.tex`).

A second caution concerns the numbers. The worked examples below apply the chapter's
formulas to one set of parameters and are marked as illustrations. They are arithmetic
on definitions. The measured results are the ones that carry a registration number.

## The setting

The context is a stationary first-order autoregressive process $V$ with pole
$a\in(0,1)$ and unit variance. The consumer's read is $Y_t$, also of unit variance. The
eraser (the holder of Chapter 24, now the party that resets the record) observes the
context through white noise:

$$
V_t=a\,V_{t-1}+\sqrt{1-a^2}\,\varepsilon_t,\qquad
Y_t=\rho\,V_t+N_t,\qquad
S_s=V_s+U_s . \tag{27.1}
$$

Here $\varepsilon_t$ is unit-variance white Gaussian noise, so $V$ has unit variance
and the covariance of $V_t$ and $V_s$ is $a^{\lvert t-s\rvert}$. $N_t$ is independent
Gaussian noise of variance $1-\rho^2$, so $\rho$ is the correlation of the read with
the context. $U_s$ is white Gaussian noise of variance $\tau^2$, independent of
everything else. The record $\hat Y$ plays the role of the description $\hat X$; its
mean squared error against the read is at most $D$. Write $T=(V,Y)$. The cost coordinate
is the per-symbol conditional information

$$ L \;=\; \lim_{n\to\infty}\frac1n\, I\big(T^n;\hat Y^n \mid S^n\big), \tag{27.2} $$

where a superscript $n$ denotes a block of $n$ consecutive symbols. With $k_B$
Boltzmann's constant and $T_{\mathrm{env}}$ the temperature of the surroundings,
$k_BT_{\mathrm{env}}\ln 2\cdot L$ is the ideal reset work per symbol under the physical
model of Chapter 25. The functional $L$ is not new: at the single-letter level it is
Gray's conditional rate-distortion function (1972, 1973), and the existence of the
per-symbol limit is Leiner and Gray (1974). Conditional leakage as a coordinate comes
from secure source coding (Villard and Piantanida 2013; Ekrem and Ulukus 2013;
Chapter 24).

The static building block is the function of Chapter 26's ledger row GO-11
`[replicated]`. For one read with correlation $\rho$ to a context observed as $V+U$,
and $s=1+\tau^2$ in the static case,

$$
L_{\mathrm{static}}(\rho^2,s,D)=\tfrac12\log_2 g^\star(\rho^2,s,D),\qquad
g^\star=\frac{(D+s-\rho^2)+\sqrt{(D+s-\rho^2)^2-4Ds(1-\rho^2)}}{2Ds}. \tag{27.3}
$$

$g^\star$ is the larger root of $Dsg^2-(D+s-\rho^2)g+(1-\rho^2)=0$. The quantity $s$ is
the variance of the eraser's observation in units of the context's variance, so a
larger $s$ means a noisier context. As $s\to\infty$ or $\rho\to0$ the value tends to
the unconditional $\tfrac12\log_2(1/D)$: a context that says nothing gives no discount.

**Worked example 1 (an illustration of (27.3), not a measurement).** Take $a=0.8$,
$\rho=0.7$, $\tau^2=0.4$ and $D=0.3$, the parameters the GO-12 and GO-14 harnesses use.
Then $\rho^2=0.49$ and $s=1.4$. The quadratic is $0.42g^2-1.21g+0.51=0$. Its
discriminant is $1.21^2-4(0.42)(0.51)=1.4641-0.8568=0.6073$, with square root $0.7793$,
so $g^\star=(1.21+0.7793)/0.84=2.3682$ and $L_{\mathrm{static}}=\tfrac12\log_2 2.3682=0.622$
bits per symbol. Without a context the cost would be $\tfrac12\log_2(1/0.3)=0.868$ bits,
so a fresh context of this quality discounts the reset by $0.247$ bits per symbol. At
$T_{\mathrm{env}}=300$ K, $k_BT_{\mathrm{env}}\ln 2=2.87\times10^{-21}$ J, and the two
costs are $1.79\times10^{-21}$ J and $2.49\times10^{-21}$ J per symbol.

![Figure 27.1](figures/ch27_fig1.svg)

*Figure 27.1. The setting and the three kinds of access. Top: the context process V drives the consumer's read Y and, through noise, the eraser's observations S; the record of Y is reset by an eraser that holds some of the observations and never the context itself. Bottom: which observations the eraser holds, with the record made at the marked time. With path access it holds every sample. With prefix access it holds every sample up to a horizon, a distance Delta after the record. With slice access it holds the single sample at that distance. The drawing is a schematic of the definitions.*

## Staleness is access width, not delay (GO-12)

Suppose the context the eraser holds is aged by $\Delta$ steps. The question is whether
the age itself costs anything. The answer in ledger row GO-12 `[predicted]`
(registration 065) is that it depends on how much of the context path the eraser can
reach.

**Path access.** If the eraser holds the whole observation path, pure delay is free. In
the circulant embedding, with $P$ the cyclic shift and $S^{(\Delta)}=P^\Delta V+U$,

$$ \big(Y,V,S^{(\Delta)}\big)\;\overset{d}{=}\;\big(Y,V,P^{\Delta}S^{(0)}\big), \tag{27.4} $$

where $\overset{d}{=}$ means equality of joint distributions. The argument has two
steps. First, all the variables are jointly Gaussian with mean zero, so (27.4) holds
once the covariances agree. They do, because $P$ commutes with every circulant matrix:
the covariance of $Y$ with $S^{(\Delta)}$ is $\rho C_VP^{-\Delta}$ on both sides, with
$C_V$ the circulant covariance of $V$, and the covariance of the shifted observation
with itself is $P^\Delta(C_V+\tau^2I)P^{-\Delta}=C_V+\tau^2I$. Second, $P^\Delta$ is a
bijection, so $P^\Delta S^{(0)}$ and $S^{(0)}$ carry the same information. Every
conditional functional that depends on $S$ only through the information it generates,
$L$ included, is therefore exactly independent of $\Delta$ at every $n$. On finite
windows the deviation is an edge term of order $1/n$. The governed harness measured the
invariance at $3.3\times10^{-16}$, and the edge term halved when the window doubled
from 128 to 256 (ratio $0.5000$). The draft stated this as invariance of a conditional
covariance; the fresh-context audit (VI-28) showed that form is weaker and replaced it
with the identity above, and fixed a transpose error. Invariance under recoding of the
conditioning variable is folklore, and the phenomenon at the level of rates is in print
for memoryless pairs (Simeone and Permuter 2013; Matsuta and Uyematsu 2014). The ledger
records as new only the packaged finite-$n$ identity for a conditioner that is neither
encoder nor decoder.

**Slice access.** If the eraser holds one time-local sample, staleness costs, and the
cost is the static function with a substitution fixed by what the *encoder* may use. A
record built from $(Y_t,V_t)$ alone pays

$$ L_{B}(D,\Delta)=L_{\mathrm{static}}\Big(\rho^2,\;\frac{1+\tau^2}{a^{2\Delta}},\;D\Big). \tag{27.5} $$

The derivation is short. The sample is $S=V_{t+\Delta}+U$, and the autoregression gives
$V_{t+\Delta}=a^\Delta V_t+W$ with $W$ independent of $(Y_t,V_t)$ and of variance
$1-a^{2\Delta}$. Dividing by $a^\Delta$, which changes no information, the eraser holds
$V_t$ plus noise of variance $(1-a^{2\Delta}+\tau^2)/a^{2\Delta}$. That is the static
problem with $s=(1+\tau^2)/a^{2\Delta}$ and the read correlation unchanged. The process
is reversible in time, so a sample before the record costs the same as one after it.

A record granted the latent at the context's epoch, $V_{t+\Delta}$, is a different
problem. The pair $(Y_t,V_{t+\Delta})$ has correlation $\rho a^\Delta$, and the eraser
observes $V_{t+\Delta}$ through the original noise, so that record pays the strictly
smaller value

$$ L_{A}(D,\Delta)=L_{\mathrm{static}}\big(\rho^2a^{2\Delta},\;1+\tau^2,\;D\big). \tag{27.6} $$

The gap $L_B-L_A$ reaches $0.053$ bits on the probe grid. Both values increase strictly
in $\Delta$ to the common limit $\tfrac12\log_2(1/D)$. The first draft assigned the
second formula to the first kind of record. The audit before the seal refuted that
pairing and supplied the corrected derivation (VI-28, pass 1: "FAIL as drafted"); both
pilots are disclosed. The governed harness then checked each formula against its own
direct optimization over channels, to $2.4\times10^{-13}$. The substitution device
itself is prior work (Simeone and Permuter 2013; Sun and Cyr 2018 for the staleness
form in the age-of-information literature). What the ledger records as new is the
third-party conditioner and the dependence of the substitution on the encoder's access.

**Worked example 2 (an illustration of (27.5) and (27.6)).** With the parameters of
Worked example 1 and $\Delta=2$, $a^{2\Delta}=0.8^4=0.4096$. For the record built from
$(Y_t,V_t)$, $s=1.4/0.4096=3.418$ and the quadratic is $1.0254g^2-3.2280g+0.51=0$. The
discriminant is $10.4198-2.0918=8.3280$, with square root $2.8858$, so
$g^\star=(3.2280+2.8858)/2.0508=2.9812$ and $L_B=0.788$ bits. For the record granted
the context-epoch latent, $\rho^2a^{2\Delta}=0.49\times0.4096=0.2007$ and $s=1.4$; the
quadratic is $0.42g^2-1.4993g+0.7993=0$, with discriminant $2.2479-1.3428=0.9051$ and
square root $0.9514$, so $g^\star=(1.4993+0.9514)/0.84=2.9174$ and $L_A=0.772$ bits. The
gap at this point is $0.016$ bits. Two steps of age have removed most of the $0.247$
bit discount of Worked example 1: $0.868-0.788=0.080$ bits remain.

This is the link to Chapter 25. The age dependence measured in ledger row GO-8
`[replicated]` (which carries its own caveat, a post-hoc fix to a control statistic in
registration 053) is the operational face of the slice class. Chapter 19's ageing
certificate is the same situation seen from the consumer's side: a time-local sample.

## The conditional-variance reduction

**Theorem 1 of the GO-12 statement (`paper/go12-process-region.tex`, registration
066).** For single-letter records, $\tau^2\gt 0$, $D\in(0,1)$, and any context
$\sigma$-algebra $\mathcal G$ generated by a nonempty subset of the observations
$\{S_s\}$,

$$
L_{\mathcal G}(D)\;=\;\tfrac12\log_2 g^\star\!\Big(\rho^2,\;\frac{1}{1-q_{\mathcal G}},\;D\Big),
\qquad q_{\mathcal G}=\operatorname{Var}\big(V_t\mid\mathcal G\big). \tag{27.7}
$$

The whole access class enters through one number, the variance of the context at the
record's epoch given what the eraser holds. The proof idea is a sufficiency step and a
rescaling. Let $\hat V=\mathbb E[V_t\mid\mathcal G]$ be the eraser's best estimate of
the context at the record's epoch. Given $\hat V$, the rest of $\mathcal G$ is
independent of the pair $(Y_t,V_t)$ and of any record built from that pair, randomized
or not. So the eraser may be replaced by one who holds $\hat V$ alone. The estimate has
variance $1-q_{\mathcal G}$ and error variance $q_{\mathcal G}$, so
$\hat V/(1-q_{\mathcal G})$ is $V_t$ plus independent noise of variance
$q_{\mathcal G}/(1-q_{\mathcal G})$. That is the static problem with
$s=1+q_{\mathcal G}/(1-q_{\mathcal G})=1/(1-q_{\mathcal G})$. The hypotheses are
essential: a $\mathcal G$ correlated with the read noise breaks the sufficiency step.
Because the reduction holds for every record, optimality over all records is imported
from the static converse of GO-11; it is not proved again here.

For slice, causal prefix and full path at equal lag, the variance is a classical
quantity in each case. For the slice it is the single-sample variance

$$ q_{\mathrm{slice}}(\Delta)=1-\frac{a^{2\Delta}}{1+\tau^2}, \tag{27.8} $$

which returns (27.5). For the prefix $\{S_s: s\le t+\Delta\}$ it is the steady-state
variance of the Kalman fixed-lag smoother. Let $P_f$ be the filtering variance, the
fixed point of the Riccati recursion, and $P_{\mathrm{pred}}$ the one-step prediction
variance:

$$
P_{\mathrm{pred}}=a^2P_f+(1-a^2),\qquad
P_f=\frac{P_{\mathrm{pred}}\,\tau^2}{P_{\mathrm{pred}}+\tau^2},\qquad
C=\frac{a\,P_f}{P_{\mathrm{pred}}}\in(0,1). \tag{27.9}
$$

Each further sample the eraser waits for lowers the variance by a term that shrinks by
the factor $C^2$, so (summing the recursion the registered harness runs)

$$
q_{\mathrm{prefix}}(\Delta)=P_f-\frac{(aP_f)^2}{P_{\mathrm{pred}}+\tau^2}\cdot\frac{1-C^{2\Delta}}{1-C^2}. \tag{27.10}
$$

For the full path it is the noncausal Wiener error, with $f_V$ the spectral density of
the context,

$$
q_{\mathrm{path}}=\int_{-\pi}^{\pi}\frac{f_V(\omega)\,\tau^2}{f_V(\omega)+\tau^2}\,\frac{d\omega}{2\pi},
\qquad f_V(\omega)=\frac{1-a^2}{1-2a\cos\omega+a^2}, \tag{27.11}
$$

which is the limit of (27.10) as $\Delta\to\infty$. The classes are nested, a nested
class has a strictly smaller variance, and $g^\star$ increases in $s$, so

$$ L_{\mathrm{slice}}(D,\Delta)\;\gt\;L_{\mathrm{prefix}}(D,\Delta)\;\gt\;L_{\mathrm{path}}(D), \tag{27.12} $$

with the prefix-to-path gap in conditional variance exact at every lag:

$$ q_{\mathrm{prefix}}(\Delta)-q_{\mathrm{path}}\;=\;C^{2\Delta}\,\big(P_f-q_{\mathrm{path}}\big), \tag{27.13} $$

never zero. $W(\Delta)=k_BT_{\mathrm{env}}\ln2\cdot L_{\mathrm{prefix}}(D,\Delta)$ is the
row's dynamic conditional-Landauer curve: the work falls geometrically as the eraser is
allowed to wait. The audit passed this theorem with five sharpenings. The governed
harness (066) checked the reduction against direct optimization on six access classes,
three of them neither slice nor prefix nor path, to $2.1\times10^{-13}$, and found
smallest gaps of $0.047$ (slice to prefix) and $3.3\times10^{-8}$ (prefix to path) in
conditional variance over its lag grid. The Kalman and Wiener forms are classical, and
the physics framing inherits del Rio and co-authors, Sagawa and Ueda, and Still and
co-authors.

**Worked example 3 (an illustration of (27.7) to (27.13)).** With $a=0.8$ and
$\tau^2=0.4$, the two equations for $P_f$ in (27.9) combine to
$0.64P_f^2+0.504P_f-0.144=0$, so $P_f=(-0.504+\sqrt{0.254+0.369})/1.28=0.2227$. Then
$P_{\mathrm{pred}}=0.64\times0.2227+0.36=0.5025$ and $C=0.8\times0.2227/0.5025=0.3546$,
so $C^2=0.1257$. The first waiting step lowers the variance by
$(0.8\times0.2227)^2/(0.5025+0.4)=0.0352$, to $q_{\mathrm{prefix}}(1)=0.1875$. Summing
the geometric series gives $q_{\mathrm{path}}=0.2227-0.0352/(1-0.1257)=0.1825$, which
agrees with numerical integration of (27.11). The table carries these through (27.7)
with $\rho^2=0.49$ and $D=0.3$.

| Lag $\Delta$ | $q_{\mathrm{slice}}$ | $q_{\mathrm{prefix}}$ | $L_{\mathrm{slice}}$ (bits) | $L_{\mathrm{prefix}}$ (bits) | $L_{\mathrm{path}}$ (bits) |
|---|---|---|---|---|---|
| 0 | 0.2857 | 0.2227 | 0.6219 | 0.5866 | 0.5613 |
| 1 | 0.5429 | 0.1875 | 0.7330 | 0.5646 | 0.5613 |
| 2 | 0.7074 | 0.1831 | 0.7879 | 0.5617 | 0.5613 |
| 3 | 0.8128 | 0.1826 | 0.8190 | 0.5613 | 0.5613 |

At lag 0 the slice is the current sample and the prefix is the whole past, and the past
is worth $0.035$ bits. Each step the eraser waits moves the prefix value toward the
path value and the slice value away from it. By lag 3 the prefix is within
$6\times10^{-5}$ bits of the path. The path value, $0.5613$ bits, is the number the
GO-14 harness records as its static reference (0.56126).

![Figure 27.2](figures/ch27_fig2.svg)

*Figure 27.2. The reset cost of a single-letter record under the three kinds of access, from equations (27.5) to (27.11) at the parameters of the worked examples (pole 0.8, read correlation 0.7, observation noise 0.4, distortion 0.3). The slice cost rises with the lag toward the cost with no context. The dashed line is the cheaper slice record that may use the context-epoch latent, equation (27.6). The prefix cost falls with the lag to the path cost, which does not depend on the lag. The points are the table of Worked example 3. These are formula values, not measurements.*

## The spectral conditional rate-distortion function

The results so far are for single-letter records. For block records at the work
endpoint (registrations 070, 071), in the circulant embedding with Gaussian records,
the discrete Fourier modes are independent static problems and

$$
L_n(D)\;=\;\min_{\frac1n\sum_k D_k=D}\;\frac1n\sum_k \tfrac12\log_2
g^\star\!\big(\rho_k^2,\;s_k,\;D_k/S_{Y,k}\big), \tag{27.14}
$$

with $\lambda_k$ the context eigenvalues and

$$
S_{Y,k}=\rho^2\lambda_k+(1-\rho^2),\qquad
\rho_k^2=\frac{\rho^2\lambda_k}{S_{Y,k}},\qquad
s_k=1+\frac{\tau^2}{\lambda_k}. \tag{27.15}
$$

The proof idea is diagonalization followed by a convexity argument. Every covariance in
the circulant model is a circulant matrix, and the discrete Fourier transform
diagonalizes all of them at once. In mode $k$ the context has variance $\lambda_k$, the
read has variance $S_{Y,k}$, and the eraser's observation has variance
$\lambda_k+\tau^2$. Rescaling the mode to unit variances gives a static triple with
squared correlation $\rho_k^2$ and observation variance $s_k$, and a distortion measured
in units of $S_{Y,k}$. A record that mixes modes gains nothing, by the chain rule and
the fact that conditioning on independent modes cannot help. What remains is to split
the distortion budget among the modes. Each per-mode value is strictly convex and
decreasing in $D_k$ (proved by the verifier), so the split that minimizes the sum gives
every mode the same slope: one price $\mu$ on distortion, with
$\partial L_k/\partial D_k=-\mu$ in every mode. As $\tau^2\to\infty$ the formula
recovers classical reverse water-filling, and a flat spectrum recovers the static
theorem.

The weighted version (071) decomposes the same way at every weight $w\in[0,1]$ between
rate and work, each mode carrying the two water levels of GO-11 under **one** common
distortion price. The conjecture had said "a common pair of Lagrange prices"; that
phrasing is refuted as phrased and rescoped to the pair (weight $w$, price $\mu$). Both
theorems are `[predicted]` under row GO-12 and are proved at circulant scope only. On
finite windows the numerics converge at order $1/n$, which the paper calls support and
not a proof. The decomposition generalizes Gray's equal-slope theorem; the novelty
sweeps did not find the spectral form for jointly stationary pairs, with library checks
still owed (Gray 1973 in the journal text, Leiner and Gray 1974, Wyner 1976 to 1978).
Registration 070 was re-sealed after its seal commit with a dated amendment that
records the prior hash and changes no bar, seed or gate (VI-25,
`prereg/SEAL-DISCLOSURES.json`).

**Worked example 4 (an illustration of (27.15) and of the allocation).** In the limit
of a long window the eigenvalues $\lambda_k$ run over the spectral density $f_V$ of
(27.11). At $a=0.8$ it ranges from $f_V(0)=0.36/0.04=9$ at zero frequency to
$f_V(\pi)=0.36/3.24=0.111$ at the highest. At zero frequency (27.15) gives
$S_Y=0.49\times9+0.51=4.92$, $\rho^2=4.41/4.92=0.896$ and $s=1+0.4/9=1.044$: the read
is almost all context, and the eraser sees that context almost without noise. At the
highest frequency $S_Y=0.0544+0.51=0.564$, $\rho^2=0.0544/0.564=0.096$ and
$s=1+0.4/0.111=4.6$: the read is almost all noise, and the eraser's observation is
almost all noise as well. Solving the equal-slope condition numerically at $D=0.3$
gives a price of $2.28$ bits per unit of distortion, a distortion that varies only
from $0.270$ at zero frequency to $0.313$ at the highest, and a total of $0.52995$
bits per symbol. That total reproduces the value the governed harnesses record for the
long-window limit ($0.5299499808$, registration 070). It is $0.0313$ bits below
the best single-letter record under path access ($0.5613$ bits, Worked example 3). The
difference is what coding across symbols is worth to the eraser, and the GO-14 row
records the same number as its spectral gain.

![Figure 27.3](figures/ch27_fig3.svg)

*Figure 27.3. The spectral allocation of equation (27.14) in the long-window limit, at the parameters of the worked examples. Left: the per-frequency quantities of (27.15), the squared correlation of read and context and the inverse of the eraser's observation variance; both are near 1 at low frequency and small at high frequency. Right: the cost each frequency contributes at the equal-slope allocation. Low frequencies cost the most. The mean over frequency, 0.52995 bits, is below the best single-letter cost under path access, 0.5613 bits. Formula values computed by the figure script, which checks them against the numbers in the text.*

## The dynamic complementarity tax (GO-13)

Chapter 26's tax is the excess of the joint cost over the better single-consumer cost.
With an ageing context the work-side tax becomes a function of the eraser's access:

$$ \mathrm{CT}_W(\mathcal G)\;=\;L_{AB}(\mathcal G)-\max\big(L_A(\mathcal G),L_B(\mathcal G)\big). \tag{27.16} $$

Here $L_{AB}$ is the cost of one record that serves consumers $A$ and $B$ within their
distortions, and $L_A$, $L_B$ are the costs of serving each alone. The rate-side tax
$\mathrm{CT}_R$ is the same expression with rates in place of conditional costs, and it
does not depend on the eraser.

Ledger row GO-13 is `[demonstrated]`, on registrations 067, 068, 069, 072, 073, 074. The
`[demonstrated]` grade is the operational face's (069); the registry grades the theorems
netted by 067, 068, 072 and 073 as citable at `[predicted]` grade
(`claims/REGISTRY-ACCOUNTING.md`). Registrations 067 and 068 were re-sealed after their
seal commits with dated amendments that record the prior hashes (VI-25). Theorem numbers
in this section are those the ledger row and the registrations use for the GO-13
statement (`paper/go13-dynamic-tax.tex`). The statement file prints the spectral theorem
before the binary twin, so its own compiled numbering exchanges Theorems 3 and 4.

**Theorem 1, the matrix reduction (067).** For two consumers and single-letter records,
under joint Gaussianity, record noise independent of $(T,\mathcal G)$, the
conditional-independence embedding $\operatorname{Cov}(T,V_s)=\operatorname{Cov}(T,V_t)\,a^{\lvert t-s\rvert}$,
and $w\in[0,1]$, the access enters every coordinate only through

$$ \Sigma_{T\mid\mathcal G}\;=\;\Sigma_T-(1-q_{\mathcal G})\,cc^{\mathsf T},\qquad c=\operatorname{Cov}(T,V_t). \tag{27.17} $$

In this section $T$ collects the two reads and the context at the record's epoch. The
argument is the sufficiency step of (27.7) applied to a two-dimensional record: under
the embedding, the observations bear on $T$ only through $V_t$, the estimate
$\hat V=\mathbb E[V_t\mid\mathcal G]$ is sufficient, and subtracting what $\hat V$
explains from $\Sigma_T$ gives (27.17), since $\hat V$ has variance $1-q_{\mathcal G}$.
For the single-consumer pair $T=(V,Y)$ of (27.1), $c=(1,\rho)$ and (27.17) reads
$\operatorname{Var}(V\mid\mathcal G)=q$, $\operatorname{Cov}(V,Y\mid\mathcal G)=\rho q$,
$\operatorname{Var}(Y\mid\mathcal G)=1-(1-q)\rho^2$; with $\rho=0.7$ and $q=0.2227$ the
last is $1-0.7773\times0.49=0.619$ (an illustration).

With a scalar context, both taxes are functions of $q_{\mathcal G}$ alone: access
classes with equal $q$ pay identical taxes. The coordinates are nondecreasing in $q$,
because the derivative of (27.17) in $q$ is the positive semidefinite matrix
$cc^{\mathsf T}$ and the feasible set does not depend on $q$. As $q\to1$,
$\mathrm{CT}_W\to\mathrm{CT}_R$. The governed harness found the reduction and the
equal-$q$ agreement at machine precision ($1.3\times10^{-15}$ and $8.4\times10^{-15}$)
and the endpoint to $3\times10^{-10}$. The universality is scoped to scalar context. The
verifier's counterexample for context dimension $r\ge2$ is on record (equal trace of the
conditional covariance, coordinates differing by $0.12$).

**Theorem 2, the envelope sign law (068).** The first version claimed the tax is
monotone in staleness. The audit before the seal refuted it (a case where the tax
increases by 0.16 nats, and a kink where the binding consumer switches). The settled
statement, by Danskin's theorem under the paper's attainment and constant-sensitivity
hypotheses, and away from a switch of the binding consumer, is

$$ \frac{d\,\mathrm{CT}_W}{dq}\;=\;\frac{1-w}{2\ln 2}\Big[(Ac)^{\mathsf T}M_1^{-1}(Ac)-s_{\mathrm{binding}}\Big], \tag{27.18} $$

where the joint record is $\hat{\mathbf Y}=AZ+N$ in GO-11's whitened coordinates,
$M_1=A\Lambda A^{\mathsf T}+\Sigma_N$ is its covariance given the context ($\Lambda$ the
whitened conditional covariance, $\Sigma_N$ the record noise), both at the optimal
channel, and $s_{\mathrm{binding}}$ is the same sensitivity for the binding consumer,
the one with the larger single-consumer cost. Danskin's theorem says that the
derivative of a minimum with respect to a parameter is the derivative of the objective
at the minimizer, with the minimizer held fixed. The work term of the objective is
$\tfrac{1-w}{2}\log_2\det M_1$ up to terms free of $q$, and by (27.17) raising $q$ adds
$(Ac)(Ac)^{\mathsf T}$ to $M_1$; the derivative of the log-determinant is the bracket's
first term. That term is nonnegative, so each of the three costs rises with staleness,
and only their difference can fall. Staleness raises the tax exactly when the joint
record couples to the context more than the binding consumer's does. The kink at a
switch is always downward, and at $w=1$ the curve is flat. The governed harness matched
the formula to finite differences within $1.1\times10^{-8}$, realized both signs, and
located a kink at $q^\star=0.108$. The global map of the sign over the parameters is
open. An unregistered 18-point sweep (`[exploratory]`) refutes the reading "rises iff
the binding consumer is context-poor" at 6 of 18 points, and no statement here rests on
it.

**The operational face (069).** The instrument measures each cost as a decoding
threshold on stored codebook records, as in Chapter 26, at two levels of the eraser's
conditional variance, $q=0.35$ and $q=0.65$. At the rising instance the measured tax
was $1.158$ at $q=0.35$ and $1.249$ at $q=0.65$, a rise of $+0.090$ under staleness.
The prediction was $+0.086$: the slope of $0.286$ bits per unit of $q$ at that instance
times the step $0.30$. Two access classes of different structure tuned to the same $q$
gave taxes $1.1584$ and $1.1582$, and their thresholds agreed to $0.001$. At the paired
flat instance the tax moved by $-0.002$. The first governed run failed one instrument
gate (one uniform-control cell of 216) with the five physics gates passing; in that run
the rise was $+0.084$. The rerun, under a dated amendment with every bar unchanged, is
the result quoted, and the as-executed file is kept. The amendment, which classed the
miss as instrumentation and authorized the rerun, was written into the sealed file and
the file re-sealed; it records the prior hash (VI-25, `prereg/SEAL-DISCLOSURES.json`).

**Theorem 3, the binary twin (072).** For a binary symmetric pair with a Markov context
observed through a binary symmetric channel of crossover $q$, the slice collapses
exactly to the static binary function at

$$ q_{\mathrm{eff}}=q*\delta_\Delta,\qquad x*y=x(1-y)+y(1-x), \tag{27.19} $$

where $\delta_\Delta$ is the probability that the context has flipped across $\Delta$
steps. For a chain that flips with probability $f$ per step,
$\delta_\Delta=\tfrac12\big(1-(1-2f)^\Delta\big)$, the formula of Chapter 25's staleness
section. As an illustration, $f=0.15$, $q=0.1$ and $\Delta=1$ give
$q_{\mathrm{eff}}=0.1\times0.85+0.15\times0.9=0.22$. The optimal family survives every
finite access class through the posterior reliability distribution. Single-$q$
universality fails exactly, by about $9\times10^{-5}$ (checked at 50 digits), although
it nearly holds numerically. Equal-$q$ universality is a Gaussian property.

**Theorems 4 and 5 (073, 074).** The two-consumer spectral theorem gives per-frequency
matrix water levels under two common prices, one per distortion constraint, at circulant
scope. The governed harness found the two common slopes distinct, $-2.807$ and $-2.885$,
each constant across modes to about $3\times10^{-6}$. The static kernel is prior
work (Xiao and Luo 2005; Stylianou, Charalambous and Charalambous 2021, 2024); the row
claims the spectral lift, the conditional face and the third-party conditioner. The
moment-convexity lemma proves that, for symmetric matrices $P\succeq Q\succeq0$,

$$ G(C,V)=\log\det\big(V-C^{\mathsf T}QC\big)-\log\det\big(V-C^{\mathsf T}PC\big) \tag{27.20} $$

is jointly convex in the pair $(C,V)$ on the set where the second determinant is
positive. In the application $V$ is the covariance of the record and $C$ its
cross-covariance with the source, and $G$ is the conditional information of the record
written in those moments. The proof writes $G=-\log\det(I-Z)$ with
$Z=R^{1/2}C(V-C^{\mathsf T}QC)^{-1}C^{\mathsf T}R^{1/2}$ and $R=P-Q$. The inner matrix is
jointly concave in $(C,V)$, a matrix of the form $CM^{-1}C^{\mathsf T}$ is jointly
convex and decreasing in $M$, so $Z$ is jointly matrix-convex, and $-\log(1-z)$ is
convex and increasing. The lemma makes the weighted two-consumer program convex in
moments, resolves the uniqueness flag on GO-11's Theorem 9, and makes the two-price
rule globally optimal. The convexity ingredients are standard (Boyd and Vandenberghe;
Ando 1979); the contribution recorded is the lift into moment coordinates.

## Causal erasure (GO-14)

GO-12 settled a causal eraser for one record. Ledger row GO-14 `[predicted]`
(registrations 076 and 078 to 086) treats block records erased cell by cell, where the
eraser of cell $t$ holds the context up to $t+\Delta$ and the cells already erased:

$$ L_a(\Delta)\;=\;\frac1n\sum_{t=1}^{n} I\big(T^n;\hat Y_t \mid S^{t+\Delta},\hat Y^{t-1}\big). \tag{27.21} $$

Here $S^{t+\Delta}$ is the observation path up to time $t+\Delta$ and $\hat Y^{t-1}$ is
the part of the record erased before cell $t$. Two other definitions were rejected: a
memoryless eraser (a floor of 0.0136 bits, and inconsistent with the chain rule) and the
causally conditioned directed information of Kostina and Hassibi, which collapses in
Gaussian settings. A novelty sweep for this framing is owed before any novelty language
(Kramer; Lev and Khina; the nonanticipative line). All numbers in this section are at
the parameters of the worked examples, $a=0.8$, $\rho^2=0.49$, $\tau^2=0.4$, $D=0.3$.

**The record family is a hard hypothesis.** Every statement below is for Gaussian
records independent of the eraser's observation noise $U$:

$$ \hat Y^n=A_yY^n+A_vV^n+Z,\qquad Z\ \text{Gaussian, independent of}\ (V,N,U). \tag{27.22} $$

Outside the family the chain rule fails (by up to 4.59 bits) and the ordering below
inverts; counter-values 0.539536 and 0.092864 are on record.

**The chain rule (076).**

$$
n\,L_a(\Delta)\;=\;I\big(T^n;\hat Y^n\mid S^n\big)+C_\Delta,\qquad
C_\Delta=\sum_t I\big(\hat Y_t;S_{\gt t+\Delta}\mid S^{t+\Delta},\hat Y^{t-1}\big)\;\ge 0 . \tag{27.23}
$$

Here $C_\Delta$ is the smoothing-leakage charge, the price of erasing before the rest of the
context arrives. The identity follows from expanding one mutual information two ways.
Fix a cell $t$, write $A$ for what the eraser holds, $(S^{t+\Delta},\hat Y^{t-1})$, and
$B=S_{\gt t+\Delta}$ for the observations still to come. Then

$$
I\big(\hat Y_t;T^n\mid A\big)+I\big(\hat Y_t;B\mid A,T^n\big)
\;=\;I\big(\hat Y_t;B\mid A\big)+I\big(\hat Y_t;T^n\mid A,B\big). \tag{27.24}
$$

Within the family (27.22) the second term on the left is zero: once the source is
given, the future observations are pure noise $U$, and the record does not depend on
$U$. So the causal cost of the cell is the full-path cost of the cell plus
$I(\hat Y_t;B\mid A)$. Summing over cells, the full-path costs add up to the block term
by the ordinary chain rule. The statement's own proof does the same regrouping on
log-determinants. The step that uses (27.22) is the one that fails for a record coupled
to later samples of $U$, which is why the family is a hypothesis. The governed harness
found the identity to $7.2\times10^{-12}$.

$C_\Delta$ is zero exactly when the record can be simulated causally from $S$ at lag
$\Delta$. The first conjecture, that no useful record collapses, was false: records
built from $N$ alone collapse while carrying bits. The corrected statement is about
feasibility. Below

$$ D\;=\;\rho^2\,\frac{n-\Delta-1}{n} \tag{27.25} $$

the distortion budget forbids every collapsing record, and at the bound one exists. The
reason for the form of (27.25): a collapsing record must be free of $V$ on the first
$n-\Delta-1$ cells, and a cell that does not use $V$ cannot describe $Y=\rho V+N$ to
better than the variance $\rho^2$ of the part it ignores.

**Worked example 5 (an illustration of (27.25)).** With $\rho^2=0.49$ and $n=16$, the
bound at $\Delta=0$ is $0.49\times15/16=0.459$. The budget $D=0.3$ is below it, so at
lag 0 every record that meets the budget pays a positive charge. At $\Delta=6$ the
bound is $0.49\times9/16=0.2756$. The budget is above it, so a collapsing record that
meets the budget exists; the harness exhibits one at exactly this lag, with distortion
$0.27563$ and a charge of $4\times10^{-12}$ bits.

![Figure 27.4](figures/ch27_fig4.svg)

*Figure 27.4. Causal erasure of a block record, cell by cell. The eraser of cell t holds the observations up to t plus Delta and the cells already erased. The observations after the horizon have not arrived. Equation (27.23) splits the cost of the cell into the cost it would have with the whole path in hand and a smoothing-leakage charge, the information the cell shares with the observations still to come. Waiting longer moves the horizon right and lowers the charge. A schematic of the definition; the lag of two is chosen for the drawing.*

## The ordering, convexity and the process limit

The rest of row GO-14 concerns the size of the causal cost: where it sits between known
values, why its minimum can be certified, and what it tends to on long windows.

**The ordering.** With $\mathrm{block}_n$ the smallest full-path block cost on a window
of $n$ cells, $L_a^{\mathrm{diag}}$ the best value within the statement's diagonal
(stationary-symmetric) class of records, and
$\mathrm{slice}(\Delta)$ the single-letter value of (27.5),

$$ \mathrm{block}_n\;\lt\;\min L_a(\Delta)\;\le\;L_a^{\mathrm{diag}}(\Delta)\;\lt\;\mathrm{slice}(\Delta), \tag{27.26} $$

with the upper bounds strictly decreasing in $\Delta$ (version 0.1 said increasing, a
sign error) and the lower margin closing at rate $\lambda_s^{2\Delta}$, where
$\lambda_s=a(1-K)$ is the Kalman smoothing pole and $K=P_{\mathrm{pred}}/(P_{\mathrm{pred}}+\tau^2)$
the steady Kalman gain. At $n=16$ the governed harness (076) gives
$\mathrm{block}_{16}=0.534968$ and diagonal-class values $0.572255$, $0.536038$ and
$0.534970$ at $\Delta=0$, 2 and 5, so the excess over the block value is $0.0373$,
$0.0011$ and $2.4\times10^{-6}$ bits. The diagonal class is provably beaten, so every
quoted minimum is an upper bound, and the seal forbids calling 0.572255 "the minimum":
the first-order optimality test fails at the diagonal optimum, and an explicit record
outside the class improves on it by $2.4\times10^{-3}$ bits. The pole statement is
local to time-local records ($\lambda_s^{-2}=7.955$ at the tested parameters; the
harness measured per-cell ratios within $1.7\times10^{-4}$ of it in relative terms).
Code-mixing records decay more slowly, and that rate is open. The value
$\mathrm{block}_\infty=0.529950$ carries a dated erratum.

With the numbers of Worked example 3, $K=0.5025/0.9025=0.5568$ and
$\lambda_s=0.8\times0.4432=0.3546$, so $\lambda_s^{-2}=7.955$. This is the constant $C$
of (27.9): $1-K=\tau^2/(P_{\mathrm{pred}}+\tau^2)=P_f/P_{\mathrm{pred}}$. The rate at
which a single record's prefix cost approaches its path cost in (27.13) and the rate at
which the margin in (27.26) closes are set by the same pole.

**Convexity (079).** Write $W=(V^n;Y^n)$, and take as coordinates the moments
$H=\operatorname{Cov}(\hat Y,W)$ and $\Gamma=\operatorname{Cov}(\hat Y)$. With
$P=\Sigma_W^{-1}$ and
$Q=\Sigma_W^{-1}\Sigma_{WS}\Sigma_S^{-1}\Sigma_{WS}^{\mathsf T}\Sigma_W^{-1}$, and with
$k(j)$ the number of cells already erased when the observation $S_j$ arrives,

$$
2\ln2\cdot n\,L_a
=\Big[\ln\det\big(\Gamma-HQH^{\mathsf T}\big)-\ln\det\big(\Gamma-HPH^{\mathsf T}\big)\Big]
+\sum_{j=1}^{n}\Big[\ln\operatorname{Var}\big(S_j\mid S^{j-1}\big)-\ln\operatorname{Var}\big(S_j\mid S^{j-1},\hat Y^{k(j)}\big)\Big]. \tag{27.27}
$$

The bracket is the block term and the sum is the charge $C_\Delta$, rewritten from the
side of the observations. The bracket is the function $G$ of (27.20), so it is jointly
convex. Each conditional variance in the sum is a minimum of functions affine in
$(H,\Gamma)$, hence concave, and minus its logarithm is convex. The distortion is
affine in the moments. So the family program is jointly convex for any nondecreasing
access schedule, every stationary point is the global family minimum, and the
finite-$n$ anchors are certified two-sided, under disclosed floating-point
certificates. At $n=16$ the certified family minima lie in $[0.566754,\,0.566759]$ at
$\Delta=0$, $[0.540802,\,0.540807]$ at $\Delta=1$ and $[0.535890,\,0.535894]$ at $\Delta=2$, and
the margin over the block value at $\Delta=0$ is the interval $[0.0317872,\,0.0317906]$.
After the governed run the harness was changed four times under dated instrumentation
amendments and moved out of the tier that CI re-runs (VI-25,
`prereg/SEAL-DISCLOSURES.json`). Convexity holds for the regrouped sum only. Per-cell
convexity was tested and refuted for every cell after the first (086), with an exact
rational witness whose midpoint violates convexity by $6.95\times10^{-2}$ bits.

**The process limit (080 to 085).** Let $\phi_n(\Delta)$ be the family minimum of
$L_a(\Delta)$ on a window of $n$ cells. The limit

$$ L^\infty(\Delta)\;=\;\lim_{n\to\infty}\phi_n(\Delta)\;=\;\inf_n\phi_n(\Delta) \tag{27.28} $$

exists unconditionally, by subadditivity under block concatenation and Fekete's lemma.
The argument: place near-optimal records for windows of $n_1$ and $n_2$ cells side by
side, independent of each other. The result meets the distortion budget on the window
of $n_1+n_2$ cells, and each cell costs no more than it did in its own window, because
the eraser now conditions on more. So $n\phi_n$ is subadditive, and Fekete's lemma
gives the limit and its equality with the infimum. One consequence is that every
certified finite-$n$ value is an upper bound on the limit.

A proposed bound on the boundary charge was refuted, and the route that depended on it
was left conditional. (On that route, registration 081 demoted one sealed sub-gate to
reported in an amendment appended after its run; VI-25.) A different chain (082, with
its convexity step proved in 083) gives an unconditional lower bound
$L^\infty(\Delta)\ge\Psi(D;\Delta)$ at $\Delta=0,1,2$, where $\Psi$ is a stationary
spectral value held as a certified bracket. The chain starts from an identity that
holds for every record of the family, every $n$ and every nondecreasing schedule,

$$
2\ln2\cdot n\,L_a\;=\;\sum_{t=1}^{n}\ln\sigma_t-\ln\det\operatorname{Cov}(Z),
\qquad \sigma_t=\operatorname{Var}\big(\hat Y_t\mid S^{t+\Delta},\hat Y^{t-1}\big), \tag{27.29}
$$

which holds because, given the source, each cell of the record is its own noise $Z_t$
and the observations are noise independent of it. Repeating a window record along the
whole time axis with independent copies of its noise leaves the distortion and the
determinant term unchanged per symbol and can only lower each $\sigma_t$, so the
periodic record costs no more than the window record. Averaging the periodic record
over its shifts gives a stationary record of no larger cost, by the convexity proved in
083. The stationary cost is at least $\Psi$. Every step is an inequality in the same
direction, so the chain gives a lower bound and cannot give the reverse. An explicit
feasible record on a 2048-cell window gives the other side (084):

$$
L^\infty(0)\in[0.5627264963,\,0.5627656412],\quad
L^\infty(1)\in[0.5364013784,\,0.5364458112],\quad
L^\infty(2)\in[0.5310500198,\,0.5310994872]. \tag{27.30}
$$

These brackets are the quotable numbers. Their widths are $3.9\times10^{-5}$,
$4.4\times10^{-5}$ and $4.9\times10^{-5}$ bits. Registration 085 adds the equality
$L^\infty(\Delta)=\Psi(D;\Delta)$ at those three lags as a scoped theorem with five
named inputs, one of them a classical citation whose hypotheses were checked and whose
proof was not redone. In reaching it, one supporting lemma (Lemma M) was sealed
restated, with two of its claims withdrawn. The row is explicit that "unconditional"
attaches to the one-directional chain, not to the equality or to any value of $\Psi$,
and that the equality is not a licence to quote a value as exact.

Subtracting the block value $\mathrm{block}_\infty=0.529950$ from the brackets gives
the excess of causal erasure over full-path erasure in the long-window limit: about
$0.0328$ bits per symbol with no wait, $0.0065$ with a wait of one step and $0.0011$
with a wait of two. This is arithmetic on the printed numbers.

![Figure 27.5](figures/ch27_fig5.svg)

*Figure 27.5. Causal erasure cost against the lag the eraser waits, at the parameters of the worked examples. Open circles: the diagonal-class upper bounds at a window of 16 cells (registration 076). Filled circles: the certified family minima at 16 cells (079). Squares: the brackets on the process limit of equation (27.30), whose widths are smaller than the marks. Dashed lines: the block values at 16 cells and in the long-window limit, which the causal costs approach from above. The single-letter slice value at lag 0, 0.622 bits, is above the plotted range. Every plotted number is printed in the text.*

## A measurement on a serving stack (077)

The fourth row tests the idea outside the Gaussian model: eviction from the key-value
cache of a language model (Qwen2.5-7B) at matched budget. The successor arc is recorded
with its losses: registration 056 was a miss (ledger row NEG-16, Chapter 16), registration number 075 was burned on a
disclosed design failure, and 077 was sealed before the run.

The mapping to this chapter is as follows. The cached key-value entries of a long
prompt are the records. Evicting an entry erases it. The consumer is the model's
attention during decoding, and the task is passage retrieval from a benchmark of long
documents, scored 0 or 1 per prompt. A scorer decides which entries to keep, and all
scorers keep the same number. Each scorer ranks entries by the mean attention they
received from the last $W$ query positions, with $W=1024$, 256 or 32; $W$ is the
nominal width of the scorer's access. A shuffled scorer ranks at random. The quantity
the registration puts in place of $q_{\mathcal G}$ is the measured predictive
uncertainty

$$
u\;=\;\frac{\text{variance of the future attention mass left unexplained by the score}}
{\text{variance of the future attention mass}}, \tag{27.31}
$$

computed per layer and head on the logarithm of the attention each entry receives over
the next 48 decoding steps, with the score binned into 20 quantiles, and averaged. A
scorer with $u=1$ predicts nothing about what the consumer will read; lower is better.

**P1 `[demonstrated]`.** Task quality tracks the measured predictive uncertainty $u$
about the consumer's future reads, not the nominal width of the scorer. The measured
uncertainties ran against the nominal width: $u=0.939$ for 1024 queries, $0.908$ for
256 and $0.893$ for 32, with the shuffled scorer at $0.998$. The registration's reading
is that an unweighted wide window includes staler evidence. The scores by scorer and
fraction of entries kept, over 64 prompts, were:

| Scorer | $u$ | 3% kept | 5% kept | 10% kept |
|---|---|---|---|---|
| 1024 queries | 0.939 | 0.266 | 0.484 | 0.906 |
| 256 queries | 0.908 | 0.578 | 0.859 | 0.938 |
| 32 queries | 0.893 | 0.922 | 0.922 | 0.938 |
| 32 queries, degraded to the $u$ of 256 | 0.908 | 0.938 | 0.938 | 0.938 |
| shuffled | 0.998 | 0.172 | 0.188 | 0.250 |

With nothing evicted the score is $0.9375$. The 3% column was registered as measured
and not gated. A 32-query snapshot beat a 1024-query scorer by $+0.4375\pm0.070$ at 5%
keep (bar 0.30), which is $0.922-0.484$, and survived 97% eviction: at 3% keep it
scored $0.922$, a drop of $0.016\pm0.015$ from the unevicted score, which is one prompt
of 64. Wide-window scoring was statistically indistinguishable from random eviction at
extreme budgets ($0.266$ against $0.172$ at 3% keep). The telemetry gate also passed:
in the two oldest age bands the oracle-miss fraction of the 1024-query scorer exceeded
that of the 32-query scorer by a mean of $0.370$ (bar 0.25). The
limits: one governed run (tier B, $n=64$), a binary task metric, passage retrieval only,
and 89 thermal duty cycles disclosed.

**P2 `[refuted]` as sealed.** The control predicted that equal scalar $u$ gives equal
quality. The control scorer was the 32-query snapshot with fixed-seed Gaussian noise
added to its scores, the noise level chosen offline so that its $u$ equals that of the
256-query scorer. The match held: $0.907606$ against $0.907614$. The quality did not
match: the equality gate failed ($+0.078$ against a tolerance of 0.0625) and the
registered contrast was $+0.359\pm0.068$, 5.3 standard errors, with calibration well
inside its gates. In the table these are $0.938-0.859$ at 5% keep, which is a net of five
prompts of 64 where the tolerance allowed four, and $0.938-0.578$ at 3% keep. Equal
scalar uncertainty is insufficient; the structure of the error matters. The row reads
this as consistent with GO-13 Theorem 1's own scoping, where equal-$q$ universality
fails once the context has dimension two or more. The verdict was 5 of 6 gates, with
the failure on the branch the registration had named as a finding.

![Figure 27.6](figures/ch27_fig6.svg)

*Figure 27.6. Registration 077: task score against the fraction of cache entries kept, for the five scorers, over 64 prompts. The dashed line is the score with nothing evicted, 0.9375. The 32-query scorer holds its score down to 3% kept while the 1024-query scorer falls toward the shuffled one (P1, demonstrated). The degraded 32-query scorer and the 256-query scorer have the same measured uncertainty and do not have the same score at 5% or 3% kept (P2, refuted as sealed). The 3% column was registered as measured and not gated. The values are the table in the text.*

## What is open

- **Toeplitz transfer** of the spectral theorems (GO-12 registrations 070 and 071; GO-13
  Theorem 4): open. The four transfer lemmas are imported, not proved.
- **The spectral-tilt conjecture** (GO-12): open, unregistered.
- **Library checks** for GO-12's attribution (Gray 1973, Leiner and Gray 1974, Wyner
  1976 to 1978): owed.
- **The global map of the tax's sign** (GO-13): open; only an `[exploratory]`
  sweep exists.
- **Operational faces beyond 069** (the kink, the two-price spectral face, prefix and
  path access, the binary twin) and **the price rule for $m$ consumers**: open.
- **GO-14**: uniqueness of the minimizer, the reset-protocol construction that would
  make $L_a$ operational, the decay rate for code-mixing records, the closure constant
  beyond $\Delta\approx6$, and the novelty sweep. Records coupled to the eraser's noise
  are a different coordinate, which an unregistered probe suggests is much cheaper; a
  problem statement on them
  (`paper/go15-reference-coupled.tex`) is exploratory work with no ledger row and no
  result claimed here.
- **A successor to 077** that matches the profile of uncertainty and not its scalar
  value: named as a candidate, not drafted.
