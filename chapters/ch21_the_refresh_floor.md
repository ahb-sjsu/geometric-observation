# Chapter 21 — The Refresh Floor

*Part VIII — RELIABILITY: The Witnessed Certificate.* Drafted by the assistant on 2026-12-02 from the campaign sources listed at the end of the chapter.

Chapter 19 named three objects: the certificate $\mathcal{C}_t$, the witness $W$, and
the refresh floor $\phi$, "the maximum renewal interval that keeps the certificate
honest". It gave the first two a definition and a measurement, the false-clear rate
FC. It left the third as a promise. This chapter keeps the promise for one substrate,
a simulated cellular radio link, where the floor has been measured under a sealed
registration.

The chapter has five results, and two of them are negative. A first fit, which made the
floor a fixed fraction of the coherence time, is refuted, and the chapter shows why.
The sealed rerun finds a floor of a few report intervals at walking speed and of one
interval at every higher speed tested. The floor moves with the consumer's target, and
for a strict enough target it does not exist. A predictor does not lengthen it. On
links whose round trip is longer than the coherence time, no renewal interval helps.

## The object: a floor defined by a target

A certificate is renewed every $\tau$ units of time. Between renewals the holder acts
on the last certificate, so the age $\Delta$ of the certificate at the moment of use
runs from 0 up to $\tau$. Write $\mathrm{FC}(\tau)$ for the false-clear rate of
Chapter 19 when the renewal interval is $\tau$, and $\beta$ for the consumer's target,
the largest false-clear rate the consumer accepts. The refresh floor is

$$ \phi(\beta) \;=\; \max\{\,\tau \;:\; \mathrm{FC}(\tau) \le \beta\,\}. \tag{21.1} $$

In words: $\phi(\beta)$ is the largest renewal interval that still holds the false-clear
rate at the target. Three things follow from the definition before any measurement.
The floor is a function of the target, so it belongs to a consumer, as FC does. The
set in (21.1) can be empty: if even the shortest possible interval gives a false-clear
rate above $\beta$, there is no floor. The sealed source calls that case *censored*
and records it as such; it does not round it to the shortest interval. Last, the floor
is found by measuring $\mathrm{FC}(\tau)$ against a witness. It is never read off a
formula.

The substrate of this chapter is a cellular downlink. The terms are these. The
receiver sends the transmitter a **channel quality indicator** (CQI), a report of the
signal-to-noise ratio (SNR) it currently sees; the general name for such reports is
channel state information (CSI). The transmitter uses the report to pick a
**modulation and coding scheme** (MCS), which is a data rate: a higher MCS carries
more bits and needs a higher SNR to decode. The transmitter then sends one block per
**transmission time interval** (TTI), which is 1 ms in the simulator used here. The
receiver answers each block through **hybrid automatic repeat request** (HARQ) with an
acknowledgement (ACK) if the block decoded and a negative acknowledgement (NACK) if
it did not. The fraction of blocks that fail is the **block error rate** (BLER).

In the vocabulary of Chapter 19, the CQI report is the certificate: it clears an MCS
as supportable. The HARQ answer is the witness, as the witness table of Chapter 19
lists for the cellular row. The renewal interval $\tau$ is the report period in TTI
(the sources write it $P$; this chapter writes $\tau$ to keep $P_C$ for the read
operator). In the simulator a block is sent in every TTI, so the certificate clears
every time and its coverage is one. For a certificate with coverage one, Chapter 19
notes that the conditional and joint rates are the same number, so here

$$ \mathrm{FC}(\tau) \;=\; \mathrm{BLER}(\tau) \;=\; \frac{\text{number of NACKs}}{\text{number of TTI}}. \tag{21.2} $$

The conventional target for ordinary mobile data, which the standards call enhanced
mobile broadband (eMBB), is $\beta = 0.10$. That is the budget of the sources below.

![Figure 21.1](figures/ch21_fig1.svg)

*Figure 21.1. A schematic of the refresh floor on the cellular link. Top: the loop. The channel quality report is the certificate, the choice of data rate is the action it licenses, and the acknowledgement that comes back for each block is the witness. Bottom: a time axis in transmission time intervals with a report every four intervals. Each report is held until the next one, so the age of the certificate in use runs 0, 1, 2, 3 and starts again. The false-clear rate is the fraction of blocks the witness refuses, counted over all ages. The refresh floor is the largest report period for which that fraction stays at or below the consumer's target. The period of four is chosen for the drawing and is not a measurement.*

## Coherence time and Doppler frequency

The state a CQI certifies is the channel gain, and it changes because the receiver
moves. A receiver moving at speed $v$ through a signal of carrier frequency $f_c$ sees
frequency shifts up to the **maximum Doppler frequency**

$$ f_D \;=\; \frac{v\,f_c}{c}, \tag{21.3} $$

where $c$ is the speed of light. The sources set the Doppler frequency and derive the
speed from (21.3) with $f_c = 3.5$ GHz and $c = 3 \times 10^8$ m/s. The **coherence
time** $T_{\mathrm{coh}}$ is the time over which the channel gain stays correlated with
itself. The sources define it by Clarke's rule,

$$ T_{\mathrm{coh}} \;=\; \frac{0.423}{f_D}, \tag{21.4} $$

with $f_D$ in hertz and $T_{\mathrm{coh}}$ in seconds. This is a convention for where
to place a threshold on a correlation that decays smoothly. The correlation is not
zero at $T_{\mathrm{coh}}$, and other conventions give other constants. Every
coherence time in this chapter is (21.4) applied to a Doppler frequency.

**Worked example.** At $f_D = 10$ Hz, (21.3) gives
$v = 10 \times (3 \times 10^8) / (3.5 \times 10^9) = 0.857$ m/s, which is about 3.1
km/h, a walking pace. Then (21.4) gives $T_{\mathrm{coh}} = 0.423 / 10 = 0.0423$ s
$= 42.3$ ms, or 42.3 TTI. The six Doppler frequencies of the sweeps give:

| $f_D$ (Hz) | 10 | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|---|
| $T_{\mathrm{coh}}$ (ms) | 42.3 | 16.92 | 8.46 | 4.23 | 2.12 | 1.06 |

The substrate note records that 200 Hz corresponds to 17.1 m/s at 3.5 GHz, which is
(21.3) again. At 400 Hz the coherence time is about one TTI.

## The simulator and what it can show

Every measurement in this chapter is a simulation. The simulator is NVIDIA Sionna
1.2.2, an open-source library for the physical layer of the fifth-generation (5G)
New Radio (NR) standard. The substrate note describes two parts. The first is the
decoder: the low-density parity-check (LDPC) code of the 5G standard is decoded for
13 MCS entries over additive white Gaussian noise, at 400 blocks per SNR point, which
gives one measured BLER-against-SNR curve per MCS. The second is the channel: a
tapped delay line model (TDL-A) from the 3GPP technical report TR 38.901, run at the
chosen Doppler frequency, gives one SNR value per TTI around a mean of 12 dB. The two
are joined by what the source calls link-to-system simulation: in each TTI the
transmitter picks an MCS from the last report, and the ACK or NACK is drawn at random
with the failure probability that the MCS curve gives at the SNR the channel actually
has in that TTI. Each report carries measurement noise of 1 dB.

The substrate note states the limits. The decoder curves come from a real 5G decoder,
but the per-TTI outcome is a draw from those curves, not a full decode of every
block. The channel is one narrowband profile with one antenna at each end. No radio
hardware is involved.

## The first fit and why it is refuted

The first measurement of the floor was an exploration: one seed, 6,000 TTI per point,
no registration and no row in the campaign's seal ledger. It swept the six Doppler
frequencies against report periods of 1, 2, 5, 10, 20, 40 and 80 TTI, and located the
floor by interpolating between grid points. With $\tau_i$ the last grid period whose
BLER $b_i$ is at or below a threshold $\theta$, and $\tau_{i+1}$, $b_{i+1}$ the next
grid point, the exploration's floor is

$$ \ln \phi \;=\; \ln \tau_i + \frac{\theta - b_i}{b_{i+1} - b_i}\,\big(\ln \tau_{i+1} - \ln \tau_i\big). \tag{21.5} $$

It then fitted a line through the origin by least squares. With $x_j$ the coherence
time and $y_j$ the floor at the $j$-th Doppler frequency, the slope and the
coefficient of determination are

$$ K \;=\; \frac{\sum_j x_j y_j}{\sum_j x_j^2}, \qquad R^2 \;=\; 1 - \frac{\sum_j (y_j - K x_j)^2}{\sum_j (y_j - \bar{y})^2}, \tag{21.6} $$

where $\bar{y}$ is the mean of the $y_j$. The record is:

| $f_D$ (Hz) | 10 | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|---|
| $T_{\mathrm{coh}}$ (ms) | 42.3 | 16.92 | 8.46 | 4.23 | 2.12 | 1.06 |
| BLER at $\tau = 1$ | 0.1048 | 0.1153 | 0.1132 | 0.107 | 0.1108 | 0.1133 |
| recorded floor (TTI) | 7.39 | 2.77 | 1.82 | 1.41 | 1.26 | 1.22 |

The fit gave $K = 0.177$ with $R^2 = 0.915$ (the file stores 0.17727 and 0.91460; the
outline of this chapter and Chapter 19 print the second as 0.92). It was written up as
a law, $\phi \approx 0.177\,T_{\mathrm{coh}}$.

**Worked example: the 10 Hz floor.** The 10 Hz row of the exploration's grid has BLER
0.125 at $\tau = 5$ and 0.1693 at $\tau = 10$. The exploration used the threshold
$\theta = 0.15$. The fraction in (21.5) is $(0.15 - 0.125)/(0.1693 - 0.125) = 0.025 / 0.0443 = 0.564$. With $\ln 5 = 1.609$ and $\ln 10 = 2.303$, $\ln \phi = 1.609 + 0.564 \times 0.693 = 2.000$, so $\phi = e^{2.000} = 7.39$ TTI, the recorded value. The slope
can be checked the same way: $\sum x_j y_j = 384.79$ and $\sum x_j^2 = 2170.66$, and
their ratio is 0.1773.

The source file now carries a header that records the fit as **[refuted]** and tells
the reader not to cite it. It gives two reasons, both found in external review of a
paper draft, and both visible in the table above.

1. **The floors were measured at the wrong threshold.** The claim was a floor for the
   0.10 budget. The floors were located at $\theta = 0.15$, a threshold 1.5 times the
   budget. A floor at 0.15 says nothing about the interval that holds 0.10.
2. **The freshest certificate never met the budget.** At $\tau = 1$ the report is
   renewed in every TTI, and nothing can be fresher on this grid. The BLER there runs
   from 0.1048 to 0.1153, above 0.10 at every Doppler frequency (the source
   summarises it as about 0.113). The selection rule carried no backoff, and the
   policy missed the target before any aging was added.

Put the two together and apply definition (21.1) to the exploration's own grid at the
budget it claimed: the set is empty at all six Doppler frequencies. The exploration
did not measure a short floor at 0.10. It measured no floor at 0.10, and reported a
floor for a different target under the first target's name.

One further observation is this chapter's own arithmetic on the record; the source
does not list it as a reason. The fitted line predicts $0.177 \times 1.06 = 0.19$ TTI
at 400 Hz, and the recorded floor there is 1.22 TTI. The high $R^2$ comes mostly from
the single 10 Hz point, which is far from the other five.

The record is kept: the file, its figure and the script remain in the campaign
repository with the refutation written at the top. One naming point needs care. The
campaign files call the refuted fit "the OT-14 law". In this book OT-14 names a
different test, the Third Crucible's test of the revised principle P4, and the
refutation here does not touch it.

![Figure 21.2](figures/ch21_fig2.svg)

*Figure 21.2. The refuted exploration, drawn from its kept record [refuted]. Left: the block error rate with a fresh report in every interval, at each Doppler frequency. Every bar is above the 0.10 budget the fit was claimed for, so the freshest certificate already missed the target; the floors were instead located at the 0.15 threshold drawn above it. Right: the six recorded floors against coherence time, with the fitted line of slope 0.177. One point at 42.3 ms sets the slope, and the five points at short coherence times sit above the line and barely move. The fit is shown as the record of a superseded exploration and supports no claim.*

## The sealed rerun at the 0.10 budget

The rerun is registration **XPROTO-CSI-SWEEP2**, sealed 2026-08-27 and graded PASS on
three seeds (20260827, 20260828, 20260829). The seal ledger gives it a row with the
sealing commit and the hash of the registration; it does not print a class. By the
book's protocol a registered experiment with a committed result is `[demonstrated]`,
and that is the class used here, on a simulated substrate. The graded seeds are
disjoint from the pilot seeds and from the calibration seed.

The design answers the two faults in order.

**Calibrate first.** The transmitter now picks the highest MCS whose required SNR,
plus a fixed backoff $D_{\mathrm{cal}}$, is at or below the reported SNR:

$$ m(t) \;=\; \max\{\,m \;:\; \mathrm{req}_m + D_{\mathrm{cal}} \le \hat{s}(t)\,\}, \tag{21.7} $$

where $\mathrm{req}_m$ is the SNR at which the measured curve of MCS $m$ crosses a BLER
of 0.10 and $\hat{s}(t)$ is the last report. The backoff is the smallest multiple of
0.25 dB for which the fresh policy, a report in every TTI, has BLER at or below 0.09
at every Doppler frequency on a disclosed calibration seed (999). The result was
$D_{\mathrm{cal}} = 0.5$ dB, and every policy carries it. In the graded run the fresh
BLER lies between 0.0665 and 0.0804 over all three seeds and six Doppler frequencies,
so the first registered bar (B1, fresh BLER at most 0.10) holds everywhere.

**Floor at the budget, and censor.** The floor is (21.1) with $\beta = 0.10$ on the
grid $\tau \in \{1, 2, 3, 4, 6, 8, 12, 16, 24, 32\}$ TTI, at 12,000 TTI per point,
with no interpolation. A Doppler frequency with no compliant period is recorded as
censored. None was (manipulation check MC4).

The measured BLER for seed 20260827 is the table below. The other two seeds differ in
the third decimal and are in the graded file.

| $\tau$ (TTI) | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 Hz | 0.0766 | 0.0744 | 0.0808 | 0.087 | 0.1024 | 0.1219 | 0.1552 | 0.181 | 0.2253 | 0.2687 |
| 25 Hz | 0.0783 | 0.0891 | 0.1074 | 0.1257 | 0.1715 | 0.1996 | 0.2393 | 0.2702 | 0.2846 | 0.3169 |
| 50 Hz | 0.075 | 0.1142 | 0.1518 | 0.1777 | 0.2366 | 0.2582 | 0.2931 | 0.2888 | 0.3066 | 0.3112 |
| 100 Hz | 0.0725 | 0.1563 | 0.2127 | 0.2467 | 0.2731 | 0.2959 | 0.3058 | 0.3221 | 0.3268 | 0.3359 |
| 200 Hz | 0.0757 | 0.201 | 0.2433 | 0.2732 | 0.2998 | 0.3172 | 0.3205 | 0.3222 | 0.3372 | 0.3262 |
| 400 Hz | 0.0724 | 0.2094 | 0.2554 | 0.279 | 0.2985 | 0.3133 | 0.3324 | 0.31 | 0.3397 | 0.3132 |

Reading a row left to right is reading the certificate age. At 10 Hz the BLER stays
under 0.10 through $\tau = 4$ and crosses at $\tau = 6$. At 50 Hz a report held for
one extra TTI already gives 0.1142. At 400 Hz it gives 0.2094, twice the budget.

![Figure 21.3](figures/ch21_fig3.svg)

*Figure 21.3. The sealed rerun XPROTO-CSI-SWEEP2 (sealed 2026-08-27, graded PASS), seed 20260827, a Sionna simulation [demonstrated]. Each line is one Doppler frequency: the false-clear rate, which here equals the block error rate, against the report period on a logarithmic axis. The dashed line is the 0.10 budget. At a period of one interval all six lines sit below the budget, because the fresh baseline was calibrated to do so. The refresh floor at each Doppler frequency is the last point at or below the dashed line: period 4 at 10 Hz, period 2 at 25 Hz, period 1 at 50 Hz and above.*

## The horizon by Doppler frequency

The floors of the graded run, in TTI, with the coherence time for comparison:

| $f_D$ (Hz) | 10 | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|---|
| $T_{\mathrm{coh}}$ (ms) | 42.3 | 16.92 | 8.46 | 4.23 | 2.12 | 1.06 |
| seed 20260827 | 4 | 2 | 1 | 1 | 1 | 1 |
| seed 20260828 | 6 | 2 | 1 | 1 | 1 | 1 |
| seed 20260829 | 4 | 3 | 1 | 1 | 1 | 1 |

All four bars and all four manipulation checks passed on every seed: the fresh
baseline meets the budget (B1); the floor is at most 2 TTI at 50 Hz and above (B2);
the 10 Hz floor is between 1 and 6 TTI (B3), where the refuted line would predict
$0.177 \times 42.3 = 7.5$; and the through-origin slope is at most 0.14 (B4).

Four things in this table deserve to be said plainly.

**The floor is short.** At walking pace the certificate may be held for 4 to 6 ms out
of a coherence time of 42.3 ms. At 50 Hz and above it may not be held at all: only a
report in every TTI meets the budget.

**"1 TTI" is the bottom of the grid.** The simulator sends one block per TTI and
cannot report more often. A floor of 1 at 50 Hz and above therefore means that the
shortest interval the simulation has is the only compliant one. The true horizon at
those speeds could be shorter than one TTI; the run cannot say.

**The floor is not a fixed fraction of the coherence time.** From 50 Hz to 400 Hz the
coherence time falls from 8.46 ms to 1.06 ms and the floor stays at 1 TTI. The ratio
$\phi / T_{\mathrm{coh}}$ is $1/8.46 = 0.118$ at 50 Hz and $1/1.06 = 0.943$ at 400 Hz,
an eightfold range. At 10 Hz it is $4/42.3 = 0.095$ or $6/42.3 = 0.142$ by seed.
There is no constant to carry.

**The slope bar passed narrowly on one seed.** The slopes are 0.1008, 0.1398 and
0.1086, with $R^2$ of 0.7376, 0.9218 and 0.6174. The second is 0.0002 under the bar of
0.14, and its $R^2$ is as high as the refuted fit's. The reason is the weight of the
10 Hz point: $42.3^2 = 1789.29$ is 82% of $\sum x_j^2 = 2170.63$, so the slope is
close to the 10 Hz floor divided by 42.3. On that seed the 10 Hz floor is 6 because
the BLER at $\tau = 6$ is 0.0979, which is 0.0021 under the budget; on the other two
seeds it is 0.1024 and 0.1043. For a rate of 0.10 counted over 12,000 independent
TTI the standard error would be $\sqrt{0.1 \times 0.9 / 12000} = 0.0027$, and
fading makes neighbouring TTI dependent, so the real uncertainty is larger. The data
do not separate a 10 Hz floor of 4 from one of 6, and the 25 Hz floor of 3 on the
third seed rests on a BLER of 0.0999. The evidence against proportionality is the
flat floor at 50 Hz and above; the slope statistic adds little to it.

**Worked example: the slope for seed 20260827.** The floors are $y = (4, 2, 1, 1, 1, 1)$ ms against $x = (42.3, 16.92, 8.46, 4.23, 2.115, 1.0575)$ ms. Then $\sum x_j y_j = 169.2 + 33.84 + 8.46 + 4.23 + 2.115 + 1.0575 = 218.90$ and $\sum x_j^2 = 2170.63$, so
$K = 218.90 / 2170.63 = 0.1008$ by (21.6), the recorded value.

The registration's operational reading is that periodic reporting alone cannot
protect a 0.10 budget at practical mobility. The alternative it names is a correction
driven by the witness: outer-loop link adaptation (OLLA), which shifts the MCS choice
down after each NACK and up after each ACK. In the earlier sealed cell XPROTO-CSI
(sealed 2026-08-23, graded PASS, `[demonstrated]`), at 200 Hz with a report period of
20 TTI, the uncorrected policy has BLER 0.34 to 0.3728 over three seeds and the
witness-corrected policy has 0.1007 to 0.1015. That is the target to the third
decimal, though not under it, in a cell that predates the calibration step (its fresh
policy has 0.1128 to 0.1155). It is reached at twenty times the floor measured here,
without refreshing faster.

![Figure 21.4](figures/ch21_fig4.svg)

*Figure 21.4. The refresh floor at the 0.10 budget against Doppler frequency, on logarithmic axes (XPROTO-CSI-SWEEP2, three graded seeds, a Sionna simulation [demonstrated]). The dots are the sealed floors, one per seed, in transmission time intervals of 1 ms. The upper line is the coherence time from Clarke's rule, 0.423 divided by the Doppler frequency. The lower line is the refuted fit, 0.177 times the coherence time [refuted]. The floors sit below that line at 10 Hz and are pinned at one interval, the shortest period the simulation has, from 50 Hz upward, while both lines keep falling. The floor does not follow a fixed fraction of the coherence time.*

## The floor depends on the consumer's target

Definition (21.1) makes the floor a function of $\beta$. The sealed table lets a
reader see the dependence directly, by holding the certificate fixed and applying
(21.1) to the same rows at other targets. This is a reading of sealed data after the
fact. It was not a registered bar, and it is `[exploratory]`. For seed 20260827:

| target $\beta$ | 0.08 | 0.10 | 0.15 | 0.20 | 0.25 |
|---|---|---|---|---|---|
| floor at 10 Hz (TTI) | 2 | 4 | 8 | 16 | 24 |
| floor at 25 Hz (TTI) | 1 | 2 | 4 | 8 | 12 |
| floor at 50 Hz (TTI) | 1 | 1 | 2 | 4 | 6 |

On one channel and one certificate, a consumer that accepts 0.20 may hold the report
for 16 TTI at walking pace, and a consumer that needs 0.08 may hold it for 2. The
table also explains the refuted fit in one line: reading the floor at 0.15 for a 0.10
claim doubles it, from 4 to 8 at 10 Hz and from 2 to 4 at 25 Hz.

Below 0.0744, the smallest entry of the 10 Hz row, the set in (21.1) is empty for
this seed. The certificate was calibrated for the 0.10 consumer, and a stricter
consumer finds no interval at which it holds. The sealed sources test that case with
a consumer whose target is a hundred times stricter.

**Ultra-reliable low-latency communication** (URLLC) is the 5G service class for
control traffic. The registration **XPROTO-URLLC** (sealed 2026-08-24, graded PASS,
three seeds, `[demonstrated]`, same simulator) gives the same report and the same
channel to an eMBB consumer with target $10^{-1}$ and a URLLC consumer with target
$10^{-3}$, the latter a measurable stand-in for the service's real $10^{-5}$. The
report is fresh in every TTI, so aging is removed and only the target differs. The
MCS chosen for the eMBB target delivers a BLER of 0.1119, 0.11031 and 0.11251 on the
three seeds. For the eMBB consumer that is close to its target (the registered check
allows up to 0.15). For the URLLC consumer it
is $0.1119 / 0.001 = 112$ times the budget on the first seed, with the certificate as
fresh as it can be. For this consumer and this certificate there is no refresh
floor.

So the sources support two statements. Loosening or tightening the target moves the
floor (the table above, `[exploratory]`). At the URLLC target the floor does not
exist for the eMBB-calibrated certificate (XPROTO-URLLC, `[demonstrated]`). No source
measures a finite, shorter floor at $10^{-3}$.

## The limit of prediction

If a held report ages, the transmitter could predict the channel forward from past
reports and act on the prediction. The question is whether that lengthens the
horizon. One exploration addresses it, and its parts have different standing.

**What is derived.** Let $s(t)$ be a zero-mean stationary series. The best linear
predictor of $s(t)$ from the $M$ samples ending $\Delta$ steps earlier is the Wiener
predictor,

$$ \hat{s}(t) \;=\; \sum_{k=0}^{M-1} w_k\, s(t - \Delta - k), \qquad \sum_{k=0}^{M-1} r(|j - k|)\, w_k \;=\; r(\Delta + j), \quad j = 0, \dots, M-1, \tag{21.8} $$

where $r(\ell)$ is the autocovariance of the series at lag $\ell$ and the weights $w_k$
solve the linear system on the right. Two facts follow from (21.8) without any
simulation. First, when the series is a Gaussian process, the conditional mean of the
future given the past is linear in the past, so the Wiener predictor is the best
predictor of any kind: no nonlinear or learned predictor has a smaller mean-squared
error. Second, at a lookahead for which $r(\Delta + j)$ is zero for every $j$, the
weights are zero and the prediction is the mean. The error is then the series itself,
with variance $\sigma^2$. Holding the last sample has error $s(t) - s(t - \Delta)$,
whose variance is $2\sigma^2$ when the two samples are uncorrelated. Past the memory
of the process, therefore,

$$ \frac{\text{root-mean-square error of holding}}{\text{root-mean-square error of predicting}} \;=\; \frac{\sqrt{2\sigma^2}}{\sqrt{\sigma^2}} \;=\; \sqrt{2} \;\approx\; 1.414. \tag{21.9} $$

Both estimators are then guessing; the predictor guesses the mean and the holder
guesses a stale sample. The model of Rayleigh fading makes the complex channel gain a
Gaussian process, which is where the first fact applies.

**What is simulated.** The exploration (`csi_predict.py`, unsealed, one seed, 12,000
TTI, the same TDL-A channel in Sionna) fits an 8-tap predictor (21.8) to the
effective SNR in decibels and compares its mean absolute error with that of holding
the last report, at lookaheads of 1 to 60 ms:

| lookahead (ms) | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 20 | 40 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 50 Hz, hold (dB) | 1.728 | 3.104 | 4.172 | 4.963 | 5.521 | 5.867 | 6.028 | 5.784 | 5.930 | 5.897 | 5.965 |
| 50 Hz, predict (dB) | 1.271 | 2.474 | 3.308 | 3.805 | 4.054 | 4.156 | 4.188 | 4.193 | 4.224 | 4.223 | 4.235 |
| 200 Hz, hold (dB) | 5.125 | 6.170 | 5.778 | 6.121 | 6.136 | 6.046 | 6.027 | 6.113 | 6.183 | 6.128 | 6.165 |
| 200 Hz, predict (dB) | 4.083 | 4.336 | 4.337 | 4.367 | 4.367 | 4.365 | 4.368 | 4.368 | 4.369 | 4.372 | 4.369 |

At 50 Hz the coherence time is 8.46 ms. The predictor's error at 8 ms is 4.188 dB and
at 60 ms it is 4.235 dB, so it has reached $4.188 / 4.235 = 99\%$ of its plateau
within one coherence time. At 200 Hz the coherence time is 2.12 ms and the error at 2
ms is 4.336 dB against 4.369 dB at 60 ms, again 99%. The ratio of the two plateaus is
$5.965 / 4.235 = 1.41$ at 50 Hz and $6.165 / 4.369 = 1.41$ at 200 Hz, the value in
(21.9). The predictor's lasting advantage at 60 ms, $5.965 - 4.235 = 1.73$ dB at 50
Hz and $6.165 - 4.369 = 1.80$ dB at 200 Hz, is the advantage of guessing the mean
over holding a stale sample. It is not sight of the future.

**The class.** The simulated curves are `[exploratory]`: one seed, no registration.
The derivation holds for a Gaussian process. Three gaps separate the two. The
simulated predictor has 8 taps, so it is the best linear predictor from 8 samples and
not from the whole past. It runs on the SNR in decibels, a nonlinear function of the
Gaussian gain that is not itself Gaussian, so the optimality argument does not
transfer to it exactly. And the errors are mean absolute errors, for which (21.9) is
exact only when the two error distributions have the same shape. The match to 1.41 is
evidence that both estimators have lost the channel; it is not a proof. The source
note adds that real channels have structure the Rayleigh model lacks, such as
deterministic motion and geometry, which a predictor can use. The result file also
carries horizon and extension fields computed against a loose error budget; the note
records them as superseded, and this chapter does not use them.

**What it means for the floor.** The note was first written to say that the
coherence-time wall *is* the refresh floor. Its header withdraws that identification,
since the floor law it leaned on is refuted, and keeps the wall. The two now sit in
different places. Prediction tracks the channel for lookaheads up to about one
coherence time: 8.46 ms at 50 Hz. The sealed floor at 50 Hz is 1 TTI. The window in
which prediction is accurate is one that the 0.10 budget has already closed. Whether a
predictor inside that window would lengthen the sealed floor was not measured: the
sealed sweep holds reports and does not predict.

![Figure 21.5](figures/ch21_fig5.svg)

*Figure 21.5. The error of two estimators of the signal-to-noise ratio against lookahead, at Doppler frequencies of 50 Hz and 200 Hz, from an unsealed single-seed Sionna simulation [exploratory]. The upper series holds the last report; the lower series is an 8-tap Wiener predictor. The vertical dashed line is the coherence time, 8.46 ms and 2.12 ms. Both errors rise and flatten by about one coherence time, and the gap that remains is a ratio of 1.41, which is what guessing the mean gains over holding a stale sample. Past the coherence time neither estimator is tracking the channel.*

## When refreshing cannot work

The floor is the answer to "how often must the certificate be renewed". Three cases
in the sources have no answer of that form.

**The fresh certificate already fails.** This is the URLLC case above. The sealed
registration states the cause: on a Rayleigh channel a margin on the MCS alone
cannot reach URLLC reliability, because deep fades put the link in outage about 4% of
the time whatever the margin. (That figure is stated in the registration text and in
a comment in the family script; no graded field records it.) What does reach the
target is a different mechanism. The consumer-aware policy of XPROTO-URLLC uses a 4
dB backoff and $K = 3$ independent diversity branches, where a block is lost only if
it is lost on all branches. Its BLER on the three graded seeds is $1.7 \times 10^{-5}$, $1.9 \times 10^{-5}$ and 0.0. The registration's scope note says how to read
those values: the decoder curves resolve BLER down to about $2.5 \times 10^{-3}$, so
the result rests on the product of per-branch rates and on branches that are
independent by construction, which real repetition is not.

**The channel is too weak for any certificate.** The companion registration
**XPROTO-URLLC-SNR** (sealed 2026-08-26, graded PASS, three seeds, `[demonstrated]`)
sweeps the mean SNR from 3 to 21 dB with fresh reports. At 3 dB, the cell edge, the
eMBB certificate itself delivers a BLER of 0.326 to 0.336 against its own target of
0.10, because the lowest MCS cannot meet the target there, and the diversity policy
delivers 0.023 to 0.026 against $10^{-3}$. Between 9 and 18 dB the diversity policy
stays at or below $8.4 \times 10^{-4}$. Even at 21 dB the eMBB certificate read by
the URLLC consumer delivers 0.054 to 0.058, about 54 to 58 times that consumer's
budget.

**The report is stale on arrival.** A **non-terrestrial network** (NTN) serves users
from satellites. The report must travel to the node that decides and the decision
must travel back, and the **round-trip time** (RTT) of that loop is a lower bound on
the age of every certificate in use. The source states the condition as

$$ \text{feedback is viable} \iff \mathrm{RTT} \lt T_{\mathrm{coh}}. \tag{21.10} $$

When the round trip exceeds the coherence time, every report describes a channel that
has decorrelated before the decision using it is transmitted, and shortening the
report period changes nothing. The source evaluates (21.10) for seven scenarios. It
is an analytical exploration (`csi_ntn.py`, unsealed, `[exploratory]`): the Doppler
frequencies and round-trip times are inputs written into the script with a one-line
description each, the satellite Doppler values are residuals assumed to remain after
compensation, and nothing is simulated or measured.

| scenario | $f_D$ (Hz) | $T_{\mathrm{coh}}$ (ms) | RTT (ms) | RTT / $T_{\mathrm{coh}}$ | viable by (21.10) |
|---|---|---|---|---|---|
| terrestrial pedestrian | 10 | 42.3 | 1 | 0.02 | yes |
| terrestrial vehicular | 200 | 2.115 | 1 | 0.47 | yes |
| terrestrial high-speed rail | 1000 | 0.423 | 2 | 4.73 | no |
| low Earth orbit, on-board base station | 1000 | 0.423 | 7 | 16.55 | no |
| low Earth orbit, via ground gateway | 1000 | 0.423 | 30 | 70.92 | no |
| medium Earth orbit | 300 | 1.41 | 100 | 70.92 | no |
| geostationary orbit | 80 | 5.287 | 270 | 51.06 | no |

**Worked example.** For the geostationary row, (21.4) gives $T_{\mathrm{coh}} = 0.423 / 80 = 5.29$ ms. The round trip is 270 ms, so the ratio is $270 / 5.287 = 51$: the
channel has passed through 51 coherence times before the decision arrives.

Two cautions belong with the table. The result file also carries a
"refresh floor" column computed as 0.177 times the coherence time. The script's own
header records that constant as a heuristic taken from the refuted fit, kept only so
the script still runs, and this chapter does not print the column. The condition
(21.10) does not use the constant. And (21.10) is a threshold on a smooth decay, with
the same conventional constant as (21.4); the vehicular row at a ratio of 0.47 is
labelled viable by the rule, and the sealed sweep shows that at 200 Hz a report
period of 2 TTI already gives a BLER of 0.201. Passing (21.10) is necessary for
feedback to help. It does not show that a floor exists.

![Figure 21.6](figures/ch21_fig6.svg)

*Figure 21.6. Seven link scenarios placed by coherence time and feedback round-trip time, on logarithmic axes, from an unsealed analytical exploration whose Doppler frequencies and round-trip times are assumed inputs [exploratory]. The diagonal is the source's viability condition, round-trip time equal to coherence time. Below it the loop closes within a coherence time. Above it the report is stale on arrival: the channel has decorrelated before the decision that uses the report is sent, so no report period helps. The two terrestrial mobile cases fall below the line; high-speed rail and all four satellite cases fall above it.*

## What the floor hands to the governor

The measurements sort a vacuous certificate into two kinds. If the certificate is
renewed more slowly than its floor, renewing faster repairs it, at the cost of the
reports. If it is already at the floor, or has no floor, renewing faster does
nothing, and the repair is a different mechanism: a correction driven by the witness,
as in XPROTO-CSI; diversity, as in XPROTO-URLLC; or, where (21.10) fails, a design
that does not close the loop through feedback. Chapter 23 describes the governor, the
instrument that measures FC per consumer and chooses between these steps.

## Boundary

- Every result here is a simulation or an analytical exploration. The simulator is
  Sionna 1.2.2 with decoder curves from the 5G LDPC code and a TDL-A fading trace,
  joined by a per-TTI draw. Nothing was measured on radio hardware or on a full
  protocol stack.
- The sealed floors hold for one channel profile, one carrier frequency, a mean SNR
  of 12 dB, 1 dB of report noise, one selection rule with a 0.5 dB backoff, and a
  grid of ten report periods. The floor at 50 Hz and above is the bottom of that
  grid.
- No proportionality constant between the floor and the coherence time is claimed,
  for this substrate or any other. The fit that supplied one is `[refuted]` and is
  shown only as a kept record. No formula for the floor is offered in its place: the
  sources measure the floor and do not derive it.
- The 10 Hz floor is known to lie between 4 and 6 TTI and no finer.
- The dependence of the floor on the target is read from sealed rows after the fact
  and is `[exploratory]`. No finite floor has been measured at the URLLC target.
- The prediction result is `[exploratory]`. The optimality of the linear predictor is
  a property of Gaussian processes; the simulated predictor has 8 taps and runs on
  decibel values, and real channels need not be Gaussian or stationary.
- The non-terrestrial table is arithmetic on assumed inputs, `[exploratory]`.
- The classes `[demonstrated]` given to the sealed cells are this chapter's
  application of the book's protocol to registrations that were sealed and graded in
  the campaign repository. None of the results in this chapter has a row in this
  book's `claims/LEDGER.md`.

## Sources

All paths are in the `observation-theory-campaigns` repository.

- Seal ledger and programme: `experiments/SEALS.md` (rows XPROTO-CSI,
  XPROTO-CSI-SWEEP2, XPROTO-URLLC, XPROTO-URLLC-SNR), `experiments/FRESHNESS-PROGRAM.md`,
  `experiments/RADIO-FRESHNESS-TRACK.md`.
- Simulator and its limits: `analysis/csi/SUBSTRATE.md`, `analysis/csi/csi_sionna.py`.
- The refuted exploration: `analysis/csi/CSI-refreshfloor.json`,
  `analysis/csi/csi_sweep.py`.
- The sealed rerun: `analysis/csi/PREREG-XPROTO-CSI-SWEEP2.md`,
  `analysis/csi/XPROTO-CSI-SWEEP2-graded.json`, `analysis/csi/fam_csi_sweep2.py`,
  `analysis/csi/csi_sweep2_check.py`.
- The witness-corrected cell: `analysis/csi/PREREG-XPROTO-CSI.md`,
  `analysis/csi/XPROTO-CSI-graded.json`.
- The strict-target consumer: `analysis/urllc/PREREG-XPROTO-URLLC.md`,
  `analysis/urllc/XPROTO-URLLC-graded.json`, `analysis/urllc/fam_urllc.py`,
  `analysis/urllc/PREREG-XPROTO-URLLC-SNR.md`,
  `analysis/urllc/XPROTO-URLLC-SNR-graded.json`.
- Prediction: `analysis/csi/CSI-PREDICT.json`, `analysis/csi/CSI-PREDICT-NOTES.md`,
  `analysis/csi/csi_predict.py`.
- Non-terrestrial links: `analysis/csi/CSI-NTN.json`, `analysis/csi/csi_ntn.py`.
