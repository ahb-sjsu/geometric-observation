# Chapter 22 — The Freshness Sweep

*Part VIII — RELIABILITY: The Witnessed Certificate.* Drafted by the assistant on 2026-12-02 from the campaign sources listed at the end of the chapter.

Chapter 19 defined three objects: a certificate (a claim, issued at a time, that a read is within tolerance), a witness (an independent measurement of the true outcome), and the false-clear rate that grades the first against the second. A definition that works on one system could be a fact about that system. Chapter 13 put the allocation result at risk across twelve domains and reported every outcome. This chapter does the same for freshness. It takes one measurement, a certificate graded by a witness under a naive policy and under a witnessed policy, and repeats it on routing, database replication, coordination, cellular radio, optical transport, the power grid, language-model evaluation, quantum devices, market quotes and chemical sensing. For each domain it states what the certificate is, what the witness is, what the substrate is (a real system, a laboratory, or a named simulator), the two rates with their source, the bars that were sealed before the graded run, and the verdict.

Chapter 20 treats the routing result and the ZooKeeper result in depth, and Chapter 21 treats the cellular refresh floor. They get a paragraph each here. The space goes to the domains no other chapter covers.

## The measurement that is repeated

Chapter 19 gives the false-clear rate as a conditional probability, reported beside coverage:

$$ \mathrm{FC} = \Pr\big[\,W \text{ refutes it} \;\big|\; \mathcal{C}_t \text{ clears}\,\big], \qquad c = \Pr\big[\,\mathcal{C}_t \text{ clears}\,\big]. \tag{22.1} $$

Here $\mathcal{C}_t$ is the certificate issued at time $t$, $W$ is the witness, and $c$ is the coverage. Several of the cells below record a different count: the fraction of all decisions that were cleared and wrong. Call it the joint rate $J$. It is the product of the two quantities in (22.1):

$$ J = \Pr\big[\,\mathcal{C}_t \text{ clears} \wedge W \text{ refutes it}\,\big] = \mathrm{FC}\cdot c. \tag{22.2} $$

A policy that acts on every certificate has $c = 1$, and for it $J = \mathrm{FC}$. That is the case for most naive policies in this chapter. Where a policy withholds some clearances, $J$ is smaller than $\mathrm{FC}$, and the chapter says which of the two a source file holds.

Every sealed cell has the same form. Before any graded run, a registration document fixes three bars and three or four manipulation checks. With $\mathrm{FC}_{\text{naive}}$ and $\mathrm{FC}_{\text{wit}}$ the rates under the two policies, the bars are

$$ \text{B1: } \mathrm{FC}_{\text{naive}} \ge b_1, \qquad \text{B2: } \mathrm{FC}_{\text{wit}} \le b_2, \qquad \text{B3: } \mathrm{FC}_{\text{wit}} \le \mathrm{FC}_{\text{naive}} / k, \tag{22.3} $$

where $b_1$ is a vacuity floor set above the certificate's target, $b_2$ is a ceiling for the witnessed policy, and $k$ is a dominance factor. The most common values are $b_1 = 0.25$, $b_2 = 0.10$ or $0.15$, and $k = 2$ or $3$. The manipulation checks confirm that the run produced the condition it was meant to produce: the state did age, the fresh control is sane, the run is not degenerate. A failed manipulation check gives VOID, all checks and all bars on every graded seed give PASS, and anything else gives FAIL and is kept as executed. Each registration also names kill conditions, rates at which the claim is recorded as refuted for that substrate. In the cells registered under the name XPROTO, bars are checked on shakedown seeds $\{0, 1, 2\}$, the registration is sealed at least one day after the family was built, and the graded run uses three seeds disjoint from the shakedown.

Three kinds of evidence appear. A **sealed cell** has a registration in the campaign's seal ledger and a graded file. A **shakedown** is a run on seeds $\{0, 1, 2\}$ with no seal. An **exploration** has no registration at all. The seal ledger and the graded files record seal dates and verdicts and print no class, so the class tags in the table are assigned by the rule of Chapter 20. A sealed registration graded PASS is `[demonstrated]`, and the substrate column says whether the system was real, a laboratory or a simulator. A sealed bar that failed, or a registered kill that fired, is `[refuted]`. A result with no seal is `[exploratory]`. `[replicated]` is used only for a statement that passed separately sealed registrations in independent settings. The outline of this chapter had tagged the replication and coordination rows `[replicated]` and the optical, grid and AI-evaluation rows `[predicted]`. The sensing row keeps the outline's `[refuted]`, although its source is an unsealed exploration, because its template failed and the chapter reports it as a negative.

![Figure 22.1](figures/ch22_fig1.svg)

*Figure 22.1. A schematic of the measurement that the sweep repeats, with the certificate and witness pair of each substrate. A certificate is issued, an action is taken on it later, and a witness grades the action. The naive policy acts on every certificate. The witnessed policy either clears only when a check against the witness channel passes, or corrects when the witness reports a failure. The eight boxes name the certificate (first line) and the witness (second line) used in the cells of this chapter. No measured value is drawn.*

## The sweep in one table

Ranges are the minimum and maximum over the three graded seeds, or over the three shakedown seeds where the row is not sealed. "Worst error" is defined in the database section.

| Domain, cell | Certificate, then witness | Substrate | Naive | Witnessed | Registration and verdict | Class |
|---|---|---|---|---|---|---|
| Routing: D8, XPROTO-ISIS, -OSPF, -BGP | 60 s of silence means converged; the continuation of the update stream | RIPE RIS collectors (real); FRRouting laboratory rings | Internet BGP 0.3513; laboratory IS-IS 0.1836, OSPF 0.0833, eBGP 0.0063 | no lower-rate arm passed (see text) | mixed, see text | `[replicated]` for the Internet rate |
| Replication: XPROTO-PG | replica lag under a threshold; write-ahead-log position per table | PostgreSQL 16 pair, 1 s apply delay (laboratory) | worst error 0.4967 to 0.5017 | worst error 0.0533 to 0.0633 | sealed 2026-08-20, PASS | `[demonstrated]` |
| Replication: XPROTO-MG | replica lag under a threshold; oplog timestamp per collection | MongoDB 7 pair, 1 s delayed secondary (laboratory) | worst error 0.4467 to 0.4817 | worst error 0.0250 to 0.0483 | sealed 2026-08-21, PASS | `[demonstrated]` |
| Replication: XPROTO-PGX | as PG, footprint measured from query statistics | PostgreSQL 16 pair behind emulated wide-area delay (laboratory) | worst error 0.4643 to 0.4700 | worst error 0.0100 to 0.0269 | sealed 2026-08-21, PASS | `[demonstrated]` |
| Replication: XPROTO-GEO | nearest replica is fresh; replay position against the last write | three PostgreSQL replicas at distinct research-network sites (real network, induced staleness) | 0.2889 to 0.3056 | 0.0 | sealed 2026-08-22, PASS | `[demonstrated]` |
| Coordination: XPROTO-ZK | a follower's local read is current; the transaction id of the leader | ZooKeeper 3.9, three nodes, 200 ms delay (laboratory) | hot 0.9928 to 0.9973; cold 0.0111 to 0.0123 | 0.0 | sealed 2026-08-24, PASS | `[demonstrated]` |
| Cellular: XPROTO-CSI | channel-quality report; decode outcome | Sionna 5G NR link simulation | 0.3400 to 0.3728 | 0.1007 to 0.1015 | sealed 2026-08-23, PASS | `[demonstrated]` |
| Cellular: XPROTO-BEAM | reported best beam; decode outcome | exact array factor with Sionna decode curves (simulation) | 0.3098 to 0.3285 | 0.0978 to 0.1035 | sealed 2026-08-23, PASS | `[demonstrated]` |
| Cellular: XPROTO-HO | signal-strength report; serving-link outcome | two-cell geometry with Sionna decode curves (simulation) | 0.2635 to 0.3440 | 0.1007 to 0.1117 | sealed 2026-08-23, PASS | `[demonstrated]` |
| Cellular: XPROTO-PHY | precoder, rank and timing reports; decode outcome | Sionna decode curves (simulation) | 0.2677 to 0.4252 | 0.0547 to 0.1302 | sealed 2026-08-24, PASS | `[demonstrated]` |
| Cellular: XPROTO-URLLC | one report read against two reliability targets; decode outcome against each target | Sionna decode curves, fresh reports (simulation) | 0.1103 to 0.1125 against a target of 0.001 | 0.0 to 0.000019 | sealed 2026-08-24, PASS | `[demonstrated]` |
| Cellular: XPROTO-AICSI | reconstruction error of a learned codec; decode outcome | synthetic channel, small codec (simulation) | 0.2692 to 0.2994 | 0.1280 to 0.1420 | sealed 2026-08-23, PASS; scope-corrected; successor refuted at shakedown | not a headline |
| Optical: XPROTO-QOT | signal-quality estimate at provisioning; quality under the actual loading | GNPy Gaussian-noise model (simulation) | 0.3667 to 0.5500 | 0.0 | sealed 2026-08-25, PASS | `[demonstrated]` |
| Power grid: XPROTO-GRID | held state estimate says all lines within limits; current AC power flow | pandapower, IEEE 14-bus case (simulation) | 0.2265 to 0.2385 | 0.0075 to 0.0135 | sealed 2026-08-25, PASS | `[demonstrated]` |
| AI evaluation: XPROTO-LLM | benchmark accuracy; accuracy on each deployment slice | roberta-large-mnli on MNLI and HANS (real model, real data) | 0.3333 | 0.0333 | sealed 2026-08-25, PASS | `[demonstrated]` |
| Quantum: XPROTO-QUANTUM | aggregate device fidelity; mirror-circuit success | qiskit-aer noise model (simulation) | 0.275 to 0.425 | 0.0 | unsealed, shakedown only | `[exploratory]` |
| Markets: XPROTO-QUOTE | a live quote; the realized mid price | random-walk price model (simulation) | 0.3644 to 0.3896 | 0.0118 to 0.0140 | unsealed, shakedown only | `[exploratory]` |
| Sensing | frozen calibration; co-located reference analyser | UCI Air Quality field data (real) | 0.4710 to 0.4744 | 0.3465 to 0.3513 | exploration; clean template failed | `[refuted]` |

Four entries differ from the outline this chapter replaces. The AI-evaluation cell is sealed and graded, where the outline called it a shakedown. The market cell's witnessed rate is 0.0118 to 0.0140; the 0.003 of the outline is the control that re-quotes at every step. The optical naive rate ranges from 0.3667 to 0.5500. The routing row is one measured Internet rate with laboratory results that do not line up behind it.

![Figure 22.2](figures/ch22_fig2.svg)

*Figure 22.2. The sweep on one axis, drawn from the table. Each row shows the range over three seeds of the rate under the naive policy and under the witnessed policy. Replication rows for PG, MongoDB and PGX show the worst error of equation (22.4); the other rows show false-clear rates. Sealed rows passed their registered bars, quantum and markets are shakedowns on simulators, and sensing is an exploration whose refreshed rate stays far above the 0.10 ceiling the other cells use. The URLLC and AICSI cells are drawn in Figures 22.4 and 22.5. The magnitudes are not claimed to coincide across rows.*

## Routing and coordination, in brief

**Routing.** The certificate is the folk rule that a period of silence on a routing session means the network has converged. For the Border Gateway Protocol (BGP) on the public Internet, a sealed audit of six RIPE RIS collectors on one day found the 60-second rule false at a rate of 0.3513, with every collector between 0.319 and 0.393. Two later sealed audits passed: five further days gave daily rates from 0.266 to 0.393, and 298 vantage points at operators' own routers gave a lowest daily rate of 0.3722. This is the `[replicated]` content of the routing row. The first audit also failed two bars. At 300 seconds the rate was 0.0772 against a bar of 0.10. A two-state detector meant to replace the silence rule did not dominate it, so the routing row has no witnessed arm with a lower rate. In the laboratory, IS-IS (Intermediate System to Intermediate System) gave 0.1836 and passed its bar. OSPF (Open Shortest Path First) gave 0.0833, which failed the bar that predicted it would sit within 0.06 of IS-IS. Laboratory eBGP gave 0.0063, which failed the bar that predicted it would sit above IS-IS; the source reads the Internet figure as a property of the Internet, not of the protocol. Chapter 20 develops all of this, with the monitoring-feed witness.

**Coordination.** A ZooKeeper follower answers reads from its own applied state. With a 200 ms delay on the commit stream to one follower, a reader of three frequently written nodes was stale on 0.9928, 0.9967 and 0.9973 of reads over the three graded seeds, and a reader of three rarely written nodes on the same follower was stale on 0.0114, 0.0123 and 0.0111. The ratios are 87, 81 and 90. Reads preceded by ZooKeeper's own `sync()` call were stale on 0.0 [sealed 2026-08-24, PASS]. Chapter 19 quotes this result as 99 per cent against 1 per cent and a factor of 99, the rounded shakedown description; the graded values are the ones above. Chapter 20 treats the cell and the cost of the witnessed read.

## Database replication: two error directions

The standard replication monitor compares the replica's lag, the time since it last replayed a transaction, with a threshold $T$. It can be wrong in two directions. A **false clear** is a sample where the lag is under $T$ and the rows a consumer reads are stale. A **false alarm** is a sample where the lag is at or over $T$ and those rows are current; it sends reads to the primary for no reason. The replication cells record both as joint rates over all samples, for two consumers. Consumer A reads a table written 4 to 6 times a second in 20-second bursts. Consumer B reads a table written once every 6 to 10 seconds. With $j_i(T)$ the joint false-clear rate and $a_i(T)$ the joint false-alarm rate of consumer $i$, the registered statistic is the best worst error over the threshold grid:

$$ E_{\text{naive}} = \min_{T}\; \max\big\{\, j_A(T),\; a_A(T),\; j_B(T),\; a_B(T) \,\big\}, \qquad T \in \{0.1, 0.5, 1, 2, 5\}\ \text{s}. \tag{22.4} $$

The witnessed certificate reads the write-ahead log, the ordered record of changes that replication itself ships. It tracks the log sequence number (LSN) of the last change to each table and clears consumer $i$ when no change to that consumer's tables lies past the replica's replay position. Its worst error $E_{\text{wit}}$ is the largest of its four rates. The bars were $E_{\text{naive}} \ge 0.25$, $E_{\text{wit}} \le 0.10$ and $E_{\text{wit}} \le E_{\text{naive}}/3$.

The first graded seed of the PostgreSQL cell (600 samples, apply delay 1 s) gives these joint rates:

| Monitor | A false clear | A false alarm | B false clear | B false alarm |
|---|---|---|---|---|
| lag, $T$ = 0.1, 0.5 or 1 s | 0.0 | 0.4850 | 0.0 | 0.9017 |
| lag, $T$ = 2 s | 0.5000 | 0.3817 | 0.0550 | 0.3533 |
| lag, $T$ = 5 s | 0.5150 | 0.2017 | 0.0583 | 0.1617 |
| log-position certificate | 0.0050 | 0.0 | 0.0533 | 0.0133 |

Below the apply delay the monitor never clears a stale read, and it raises a false alarm for consumer B on 0.9017 of samples. Above the delay half of all samples become false clears for consumer A. The best threshold is 2 s, where the largest of the four rates is 0.5000, so $E_{\text{naive}} = 0.5000$. The certificate's largest rate is 0.0533, so $E_{\text{wit}} = 0.0533$, which is under 0.10 and under $0.5000/3 = 0.1667$. The other two seeds give $E_{\text{naive}}$ of 0.5017 and 0.4967 and $E_{\text{wit}}$ of 0.0633 and 0.0600 [sealed 2026-08-20, PASS].

**Worked example: the conditional rate from the joint rates.** The file holds joint rates, and Chapter 19's $\mathrm{FC}$ is conditional, so it has to be derived. Let $s$ be the fraction of samples in which the consumer's rows are truly stale. Samples divide into four groups: cleared and stale ($j$), alarmed and current ($a$), alarmed and stale ($s - j$), and cleared and current ($1 - s - a$). The coverage is the sum of the two cleared groups, and (22.2) gives the conditional rate:

$$ c = j + (1 - s - a), \qquad \mathrm{FC} = \frac{j}{c}. \tag{22.5} $$

For consumer A in the first seed, $s = 0.515$. At $T = 2$ s the monitor has $j = 0.5000$ and $a = 0.3817$, so $c = 0.5000 + (1 - 0.515 - 0.3817) = 0.6033$ and $\mathrm{FC} = 0.5000/0.6033 = 0.829$. The lag monitor clears about 60 per cent of consumer A's reads, and about 83 per cent of those clearances are wrong. The log-position certificate has $j = 0.0050$ and $a = 0.0$, so $c = 0.0050 + (1 - 0.515) = 0.4900$ and $\mathrm{FC} = 0.0050/0.4900 = 0.010$. It clears 49 per cent of the reads, close to the 48.5 per cent that are truly current, and about 1 per cent of its clearances are wrong.

**MongoDB.** The second cell repeats the design, with the same bars, on a MongoDB replica set with a secondary delayed by one second. The witness is the oplog, MongoDB's ordered change record. $E_{\text{naive}}$ was 0.4817, 0.4467 and 0.4817 and $E_{\text{wit}}$ was 0.0317, 0.0483 and 0.0250 [sealed 2026-08-21, PASS]. In this cell the certificate's false-clear rates are 0.0 for both consumers on every seed; its worst error is a false alarm.

**Measured footprints and emergent lag.** The third cell removes two controls of the first. The replica sits behind an emulated wide-area link (about 300 ms delay with jitter) with no dialled apply delay, and the tables each consumer reads are derived from the replica's own query statistics. A fourth manipulation check voids the cell if the derived footprint differs from the intended one. The registration loosened the bars to 0.20, 0.12 and a factor of 2.5. $E_{\text{naive}}$ was 0.4700, 0.4643 and 0.4669 and $E_{\text{wit}}$ was 0.0269, 0.0120 and 0.0100 [sealed 2026-08-21, PASS].

**Routing reads across a real network.** The fourth cell asks which replica to read from. Three replicas ran at three sites of a research network, with round-trip times of about 10.3, 12.8 and 58.2 ms from the reader. Natural replication lag between the sites was a few milliseconds, too small to make any replica stale, and the first shakedown voided for that reason. The cell therefore pauses replay on one replica at a time, and the registration discloses it. Three routers were compared for a consumer of a heavily written table. The nearest-replica router read stale data on 0.3056, 0.2889 and 0.3056 of samples at a mean round trip of about 10.3 ms. The least-lag router read stale data on 0.0 at 16.6 to 18.4 ms. The certificate router, which picks the nearest replica whose replay position has passed the consumer's last write and falls back to the primary, read stale data on 0.0 at 11.0 ms, a factor of 1.07 to 1.08 over the nearest router [sealed 2026-08-22, PASS]. The locality axis in this cell is a real network measurement; the freshness axis is induced.

![Figure 22.3](figures/ch22_fig3.svg)

*Figure 22.3. The four joint error rates of the PostgreSQL replication cell, first graded seed, for the lag monitor at three threshold settings and for the log-position certificate (sealed 2026-08-20, graded PASS). The values are those of the table in the text. No threshold brings all four bars of the lag monitor under 0.25, the registered vacuity floor: a low threshold leaves consumer B with a false-alarm rate of 0.9017, and a high threshold leaves consumer A with a false-clear rate of about one half. The certificate's four rates are all under the registered ceiling of 0.10.*

## Cellular certificates other than the refresh floor

In a 5G link the user equipment reports the state of the channel, and the base station chooses a transmission from the report. Each report is a certificate. The witness is the hybrid automatic repeat request (HARQ) acknowledgement, which says whether the block was decoded. Every transmission is sent, so coverage is one and the false-clear rate is the block error rate (BLER) against a target of 0.10. All the cells in this section are simulations: NVIDIA Sionna, with the 5G low-density parity-check decoder and the fading models of 3GPP Technical Report 38.901, used at link level through measured decode curves. No radio hardware is involved.

**Channel quality.** The channel quality indicator (CQI) selects the modulation and coding scheme. At a Doppler frequency of 200 Hz with a report every 20 transmission time intervals, raw CQI gave a BLER of 0.3662, 0.3400 and 0.3728. Outer-loop link adaptation, a deployed correction that shifts the selection on each acknowledgement, held 0.1007, 0.1015 and 0.1010. A report at every interval gave 0.1155, 0.1150 and 0.1128 [sealed 2026-08-23, PASS]. Chapter 21 takes up how long a report stays usable.

**Beam.** At millimetre-wave frequencies the base station serves the user through a narrow beam chosen from a reported index. With the direction drifting at 300 degrees per second and a 16-element array, a held beam gave 0.3285, 0.3098 and 0.3148. Beam-failure recovery, which re-selects after two consecutive failures, gave 0.1008, 0.0978 and 0.1035 [sealed 2026-08-23, PASS].

**Handover.** A signal-strength report keeps a moving user on its serving cell. At 30 m/s between two cells with a report every 300 slots, the stale report gave 0.3440, 0.3372 and 0.2635. Re-measuring after three consecutive failures gave 0.1068, 0.1117 and 0.1007 [sealed 2026-08-23, PASS].

**Precoder, rank and timing.** One registration covers three further reports, each with a held policy and a policy that re-reports after two consecutive failures. The precoding matrix indicator gave 0.2988 to 0.3108 held and 0.1240 to 0.1302 corrected. The rank indicator gave 0.2677 to 0.2987 and 0.0793 to 0.0847. The uplink timing advance gave 0.4185 to 0.4252 and 0.0547 to 0.0558. The fresh control was 0.0 in all nine runs [sealed 2026-08-24, PASS].

**The reliability target as the read operator.** The same report can serve two consumers with different targets. Enhanced mobile broadband (eMBB) accepts a BLER of 0.1; ultra-reliable low-latency communication (URLLC) was given a target of 0.001, which the registration calls a measurable proxy for the real $10^{-5}$. Reports are fresh in this cell, so nothing ages. A selection calibrated for eMBB achieved 0.1119, 0.1103 and 0.1125, which meets the eMBB target within the registered factor of 1.5 and is 110 to 113 times the URLLC target. A selection made for URLLC backs off 4 dB and adds three independent diversity branches, failing only when all fail. With per-branch failure probability $p$,

$$ p_K = p^{K}, \qquad K = 3, \tag{22.6} $$

and it achieved 0.000017, 0.000019 and 0.0 [sealed 2026-08-24, PASS]. The registration records that margin alone cannot reach the target on a fading channel: deep fades leave a floor of about 4 per cent. The achieved value is the product (22.6) of resolved branch rates, since the decode curves resolve only to about $2.5\times10^{-3}$. A companion cell swept the mean signal-to-noise ratio (SNR) from 3 to 21 dB [sealed 2026-08-26, PASS]. Its first graded seed:

| Mean SNR (dB) | 3 | 6 | 9 | 12 | 15 | 18 | 21 |
|---|---|---|---|---|---|---|---|
| eMBB selection | 0.33631 | 0.20618 | 0.14165 | 0.11496 | 0.10291 | 0.08081 | 0.05807 |
| URLLC-aware selection | 0.0260312 | 0.0045764 | 0.0008436 | 0.0001997 | 0.0000113 | 0.0000121 | 0.0000025 |

From 9 dB up, the eMBB selection stays at 0.058 or more, at least 58 times the URLLC target, and the aware selection stays under 0.001. At 3 dB the eMBB selection misses its own target at 0.33631 and the aware selection misses the URLLC target at 0.0260312; the registration predicted the first, and its bar on the aware selection covers 9 to 18 dB only.

**Two fleets, opposite verdicts.** A further sealed cell gives two user fleets the same mean margin of 1.5 dB under two allocations: policy A by Doppler frequency and policy B by SNR deficit. On the first graded seed the high-mobility fleet had a failure rate of 0.2222 under A and 0.3601 under B, and the low-SNR fleet had 0.2682 under A and 0.1660 under B. The fleet-wide means were 0.2452 and 0.2631, so the aggregate nearly ties two policies that the fleets rank in opposite order. A registered control, one fleet read at two reliability thresholds, showed no inversion [sealed 2026-08-27, PASS].

**A VOID, kept.** One more registration proposed an event-triggered report that would realise a refresh floor proportional to coherence time. It was sealed 2026-08-26 and graded VOID: a manipulation check failed, so the run says nothing about the claim.

![Figure 22.4](figures/ch22_fig4.svg)

*Figure 22.4. Block error rate against mean signal-to-noise ratio for one channel-quality report read by two consumers, first graded seed of the sealed SNR sweep (Sionna link simulation, sealed 2026-08-26, graded PASS). The values are those of the table in the text, on a logarithmic axis. The selection calibrated for the 0.1 target is between 58 and 336 times the 0.001 target across the sweep. The selection made for the stricter consumer is under 0.001 from 9 dB up and misses it at 3 and 6 dB.*

## The AICSI scope correction

One cellular cell passed its seal and was later found not to generalise. The pass and the correction are both part of the record.

In learned feedback of channel state information (CSI), the user equipment compresses the measured channel matrix $H$ with a neural codec and the base station rebuilds an estimate $\hat H$ and derives a precoder from it. The codec is usually trained on the normalised mean squared error (NMSE) of the reconstruction. The consumer is the precoder $w(\cdot)$, the top right singular vector, and what it needs from $\hat H$ is the fraction of the best beamforming gain that the rebuilt precoder still achieves:

$$ \mathrm{NMSE} = \frac{\lVert H - \hat H\rVert^2}{\lVert H\rVert^2}, \qquad g = \frac{\lVert H\, w(\hat H)\rVert^2}{\lVert H\, w(H)\rVert^2}, \qquad \mathrm{SINR} = \mathrm{SINR}_0 + 10\log_{10} g. \tag{22.7} $$

Here $g$ is the gain fraction, $\mathrm{SINR}_0$ is the operating signal-to-interference-plus-noise ratio with perfect feedback, and the decode outcome at the resulting SINR is the witness. The claim was that a codec can win on NMSE and still fail the consumer.

**Version 1.** The channel was a synthetic 2 by 16 matrix with four angular clusters, and the codec a small fully connected autoencoder with a nine-dimensional bottleneck. On the three graded seeds the NMSE-trained codec reconstructed better (NMSE 0.6735, 0.6578, 0.6772 against 1.1876, 1.1596, 1.1251 for a codec trained on the gain) and failed the consumer more often (false-clear rate 0.2936, 0.2692, 0.2994 against 0.1301, 0.1420, 0.1280). The bars were 0.22, 0.18 and a factor of 1.7 [sealed 2026-08-23, PASS].

**Version 2.** The registration of version 1 named a standard channel and a standard codec as later steps. Version 2 took them: the 3GPP clustered-delay-line channel CDL-C and a convolutional autoencoder of the CsiNet class with a 32-dimensional bottleneck. On shakedown seeds 0, 1 and 2 the NMSE-trained codec reached an NMSE of 0.0345, 0.0328 and 0.0399, a gain fraction of 0.9751, 0.9764 and 0.9711, and a false-clear rate of 0.0 on all three. The gain-trained codec was worse on every axis: NMSE 1.1997, 1.3310 and 1.2491, gain fraction 0.7969, 0.8009 and 0.8114, false-clear rate 0.0259, 0.0295 and 0.0207. The registered kill condition was a false-clear rate under 0.15 for the NMSE-trained codec. It fired. The cell is recorded as refuted at shakedown on 2026-08-25 and was not sealed; its graded seeds were never run.

Equation (22.7) shows the size of the difference. In version 1, seed one, the NMSE-trained codec's gain fraction was 0.5317, a loss of $10\log_{10} 0.5317 = -2.74$ dB. In version 2, seed 0, it was 0.9751, a loss of $-0.11$ dB. A codec that reconstructs to an NMSE of 0.03 leaves the precoder almost where perfect feedback would put it.

The source's reading is that the version 1 result came largely from an under-powered codec, whose own NMSE was about 0.67, on a harder synthetic channel. The version 1 seal stands for what it tested and is not retracted. The dissociation between reconstruction and consumer is confined to lossy, high-rank conditions and does not appear at practical feedback operating points on the standard channel. The source instructs that this row not be used as a headline. A sweep over compression ratio and channel rank, to find where the dissociation begins, is named as a future cell and has not been run.

![Figure 22.5](figures/ch22_fig5.svg)

*Figure 22.5. The learned-feedback cell on its two substrates: reconstruction error (left) and false-clear rate (right) for the codec trained on reconstruction and the codec trained on the consumer's gain. Version 1 values are the first graded seed of the sealed cell (synthetic channel, small codec, graded PASS); version 2 values are shakedown seed 0 on the 3GPP CDL-C channel with a CsiNet-class codec. On the standard substrate the reconstruction-trained codec reconstructs to 0.0345 and false-clears 0.0, below the registered kill threshold of 0.15, so the dissociation of version 1 does not reproduce and the successor cell is recorded as refuted at shakedown.*

## Optical, grid and AI evaluation

These three cells were built on 2026-08-24, sealed 2026-08-25 and graded PASS on disjoint seeds. Each has one sealed result on one substrate.

**Optical transport.** Before a lightpath is provisioned, the operator estimates its quality of transmission (QoT) as a generalised signal-to-noise ratio (GSNR) and selects the densest modulation format the estimate clears. The estimate is made under the channel loading at provisioning time. As neighbouring channels are added, nonlinear interference grows and the real GSNR falls. The substrate is GNPy, an open implementation of the Gaussian-noise model, run over 60 transparent routes of the CORONET continental topology. The naive certificate used the GSNR at 6 channels with a 1 dB design margin; the witness is the modelled GSNR under the full 76 channels. The mean loading penalty was 2.63 to 2.65 dB. The naive certificate false-cleared 22, 33 and 28 of the 60 lightpaths (0.3667, 0.5500, 0.4667), and a certificate computed under the actual loading false-cleared none. The witness is the same model evaluated at the true loading. Chapter 19's table names the receiver's pre-correction bit error rate as the optical witness; the registration lists that measurement as a step not yet taken.

A companion sealed cell asks the AICSI question in this domain, and here the answer survived its seal. An estimator trained on squared error had the lower mean absolute error (0.6445, 0.6459, 0.6672 dB against 0.9596, 0.9542, 0.9462 dB for an estimator trained on a lower quantile) and the higher false-clear rate (0.0361, 0.0433, 0.0444 against 0.0089, 0.0050, 0.0089), at delivered capacities within 3 per cent [sealed 2026-08-25, PASS]. The unmodelled impairment in that cell, 0.8 dB, is a declared modelling choice. A third sealed cell reproduced the two-fleet inversion: with a matched mean margin of 1.0 dB, long-reach band-edge services false-cleared 0.3833 under allocation by reach and 0.7333 under allocation by band position, and short-reach band-centre services 0.4667 and 0.2500 [first graded seed; sealed 2026-08-27, PASS]. Two unsealed explorations add a refresh budget: from a certificate made at 6 channels, nine added channels keep the false-clear rate at 0.0393 and the tenth takes it to 0.0727, past a 0.05 target; from a certificate made at 20 channels the rate is still 0.0 after 26 additions, so the budget depends on the baseline [exploratory].

**Power grid.** An operator's state estimate supports a security certificate: all line loadings are within limits. The substrate is pandapower's AC power flow on the IEEE 14-bus test case, with every line rated at 60 per cent loading in the base case and the load following a stressed random walk. Both choices are declared and are what make overloads occur: some line was truly over its limit on 0.4170, 0.4390 and 0.4125 of steps. An estimate held for 60 steps reported all clear while a line was overloaded on 0.2310, 0.2265 and 0.2385 of all steps. An estimate remade at every step did so on 0.0075, 0.0135 and 0.0125. These are joint rates over steps as in (22.2); the file does not record how often each certificate cleared, so the conditional rate cannot be derived from it. The ratios are 31, 17 and 19. The held estimate missed 0.2310/0.4170 = 0.55 of the overloaded steps on the first seed. Bars were 0.20, 0.10 and a factor of 2. An attempt to reproduce the two-fleet inversion on this case was inconclusive and is kept unregistered: the fleets of 4 and 6 lines have overlapping sensitivities, and the intended control also inverted, which exposed it as mis-designed.

**AI evaluation.** A benchmark score is a certificate that a model is fit to deploy. The model is roberta-large-mnli. The benchmark is 1,000 examples of the MNLI validation set, on which it scored 0.909, 0.920 and 0.909 over three bootstrap seeds against a deployment bar of 0.80. The consumers are the 30 subcases of the HANS challenge set, 150 examples each, and the witness is the true accuracy on each subcase. Deploying everywhere on the strength of the benchmark puts the model on 10 of 30 subcases where its accuracy is below the bar, a false-clear rate of 0.3333. Probing each subcase with 50 examples and deploying only where the probe clears gave 1 of 30, or 0.0333; this second figure is a joint rate over the 30 subcases. Mean deployment accuracy was 0.7358. The model and both datasets are real; the consumers are a designed challenge set, not production traffic. The rate is the same on all three seeds because the model and data are fixed and only the benchmark estimate and the probe are resampled. An attempt at the two-fleet inversion found none and is kept: subcase accuracies are near 1.0 or near 0.0, so a 50-example probe almost never errs.

## Quantum and markets: model rungs

Neither cell is sealed. In both, the checker refuses to seal on the simulator and the registration names the real substrate that a seal requires.

**Quantum devices.** A device's average gate fidelity certifies the device as a whole. A circuit uses a few qubits, its footprint. The model is a qiskit-aer simulation of eight qubits, one of which has a single-qubit error rate of 0.12 against 0.001 for the rest. The witness is the success of a mirror circuit, random layers followed by their exact inverse, against a success target of 0.7. The device passes its aggregate certificate at 0.98413 against a threshold of 0.95. Of 40 random three-qubit footprints, 0.350, 0.425 and 0.275 failed on the three shakedown seeds, and a certificate that reads the per-qubit calibration for the footprint mis-cleared none. Circuits on footprints without the bad qubit succeeded on 1.0. The heterogeneity is built into the model by hand, so the shakedown checks the harness and says nothing yet about a real device [exploratory].

**Market quotes.** A market maker's quote certifies a price as tradeable. The consumer is the order book, with the half-spread $s$ as the tolerance. In the model the efficient price is a random walk with step volatility $\sigma$ and $s = 3\sigma$. A quote refreshed every 30 steps was beyond the half-spread on 0.3730, 0.3644 and 0.3896 of steps. A quote refreshed whenever the observed move passes $0.5s$ was beyond it on 0.0126, 0.0118 and 0.0140, and a quote refreshed at every step on 0.0027, 0.0027 and 0.0026. On the same path a tight book ($s = 2\sigma$) was beyond on 0.5245, 0.5223 and 0.5379 and a wide book ($s = 6\sigma$) on 0.1203, 0.1103 and 0.1224 [exploratory; model only]. The registration asserts that the longest safe quote lifetime scales as $(s/\sigma)^2$. A separate unsealed shakedown on real trade data tested the corresponding law for a consumer at threshold distance $d$ reading a feed of lag $L$, in the variable

$$ u = \frac{\sigma\sqrt{L}}{d}, \tag{22.8} $$

on one day of two cryptocurrency pairs. The collapse of decision-flip rates onto $u$ passed its bar on both (rank correlation 0.940 and 0.959). The predicted exponent of 2 for the refresh floor failed on both, at 0.57 and 0.87, and a prediction that the collapse would hold across volatility conditions failed on both. The consumer-relative ordering held at shakedown grade and the diffusive scaling did not [exploratory].

## The sensor negative

The sensing cell was built as the physical counterpart of the quantum cell and it failed its template. It is an exploration and was never sealed. Its data are real.

The data are the UCI Air Quality set: about a year of hourly readings from low-cost metal-oxide gas sensors beside reference analysers. A linear calibration of each sensor against its reference, using temperature and humidity, is fitted on the first 30 days. The certificate is that a calibrated reading is within a tolerance of the truth, and the witness is the reference analyser. The tolerance for each pollutant is a multiple $\tau$ of the standard deviation of the reference over the training period:

$$ \text{tol} = \tau \cdot \operatorname{sd}\big(\text{reference}_{\text{train}}\big), \qquad \text{a reading false-clears when } \lvert \text{calibrated} - \text{reference} \rvert \gt \text{tol}. \tag{22.9} $$

The consumers are four pollutants: carbon monoxide, benzene, nitrogen oxides and nitrogen dioxide. The naive policy freezes the first calibration. The refreshed policy refits every 14 days on the trailing 30 days.

The drift is real. The frozen calibration's error in the second half of the test period is 2.051 times its error in the first half. At $\tau = 0.5$, over 28,552 readings, the frozen calibration is out of tolerance on 0.4710, 0.4744 and 0.4723 of readings (three bootstrap seeds), and the standard deviation of the rate across the four pollutants is 0.2733. Refreshing reduces the rate to 0.3513, 0.3487 and 0.3465, a factor of 1.34 to 1.36. The source's table at other tolerances:

| $\tau$ | 0.75 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|
| frozen calibration | 0.357 | 0.255 | 0.159 | 0.114 |
| refreshed every 14 days | 0.235 | 0.162 | 0.087 | 0.050 |

The ratios are 1.52, 1.57, 1.83 and 2.28. The template of every other cell requires a naive rate of at least 0.25, a witnessed rate of at most 0.10 and a factor of at least 2. No row meets all three. Where the frozen rate is high enough ($\tau$ of 0.75 and 1.0), the refreshed rate is 0.235 and 0.162. Where the refreshed rate is low enough ($\tau$ of 1.5 and 2.0), the frozen rate has fallen to 0.159 and 0.114.

The source's diagnosis is that the residual after refreshing is limited by the calibration model, through the nonlinearity of the sensors and their cross-sensitivity to humidity, and is only partly staleness. A fresh certificate that is itself wrong a third of the time cannot be repaired by refreshing it. The source names two redesigns and has built neither. The first recalibrates when the witness shows the error crossing tolerance, which makes the false-clear rate near zero by construction and turns the result into the cost of consulting the reference. The second uses a calibration model whose fresh residual is under the tolerance. The source's statement is that the witness fully holding the certificate is not supported on this substrate with a linear calibration, and that the cell stays an exploration until a redesign is run.

![Figure 22.6](figures/ch22_fig6.svg)

*Figure 22.6. The sensing exploration on real field data (UCI Air Quality, unsealed): the fraction of readings out of tolerance under a frozen calibration and under recalibration every 14 days, at the four tolerance multiples of the table in the text. The dashed lines are the two thresholds of the template the other cells passed: a naive rate of at least 0.25 and a witnessed rate of at most 0.10. At no tolerance is the frozen line above 0.25 while the refreshed line is below 0.10, so the clean template fails on this substrate.*

## What the sweep supports

Three statements can be made at the strength of their sources.

On real systems, the result has been repeated. A lag threshold as a freshness certificate was vacuous for a heavily written footprint on PostgreSQL, on MongoDB, on PostgreSQL with measured footprints and emergent lag, across a real wide-area fleet with induced staleness, and on ZooKeeper, in five sealed registrations with three witnesses (log position, oplog timestamp, transaction id). In each, a certificate read against the consumer's own footprint held. Each is a separately sealed registration on a different store or network, so the statement that an aggregate lag certificate is vacuous for a heavily written footprint is `[replicated]` in the protocol's sense, while each cell alone is `[demonstrated]`. The Internet routing rate at 60 seconds is `[replicated]` by its two later sealed audits.

In named simulators, the same form passed sealed bars for six kinds of cellular report, for optical provisioning and for the grid security certificate, and on a real model with real data for benchmark-based deployment. These show that the measurement can be defined and graded in each domain. The conditions were chosen to make the certificate age (a 200 Hz Doppler frequency, lines rated at 60 per cent, a band filled from 6 to 76 channels), and the rates belong to those conditions.

Not every cell came out clean, and the failures narrow the claim. The learned-feedback result did not survive a standard substrate. The sensing template failed on real data because a fresh certificate was itself inadequate. One cellular registration was VOID. Two transfers of the two-fleet inversion were inconclusive or absent. In routing, a 300-second bar, a detector-dominance bar and two laboratory ordering bars failed. The lesson of the sensing cell applies generally: a witnessed policy can hold only as much as the fresh certificate is correct, and where the certificate's own model is the limit, refreshing does not repair it. The instrument that acts on these measurements, observing both streams, measuring the rate per consumer and escalating when refreshing cannot close the loop, is the governor of Chapter 23.

## Boundary

The magnitudes are not claimed to coincide across domains. Naive rates between about 0.23 and 0.55 recur because the cells were registered around a vacuity floor of 0.20 to 0.25 that each shakedown had already met, under stress conditions chosen to reach it. The recurrence is a property of the design.

No simulation here is evidence about a deployed network, grid or device. The cellular cells use link-level decode curves, the optical cells an analytical interference model whose witness is the model itself at the true loading, and the grid cell a 14-bus test case with declared ratings. The quantum and market cells are shakedowns on hand-built models and carry no evidential weight in their own registrations.

The replication cells are laboratories with synthetic workloads; the delay or pause that creates staleness is a disclosed control in every one. The deployed corrections that serve as witnessed policies (outer-loop link adaptation, beam-failure recovery, `sync()`, the timing-advance loop) are prior art credited in the registrations. What the cells add is the measured rate per consumer.

Several witnessed rates are joint rates with coverage below one, and the grid file does not allow the conditional rate to be recovered. Three graded seeds give a range and no confidence interval.

The class tags follow the rule stated at the head of the chapter and are the chapter's application of the protocol's definitions, not entries of a ledger. These results have no rows in this book's `claims/LEDGER.md`.

## Sources

All paths are in the `observation-theory-campaigns` repository unless marked.

- Seal ledger and programme documents: `experiments/SEALS.md`, `experiments/FRESHNESS-PROGRAM.md`, `experiments/DATABASE-FRESHNESS-TRACK.md`, `experiments/RADIO-FRESHNESS-TRACK.md`, `experiments/OPTICAL-FRESHNESS-TRACK.md`, `experiments/GRID-FRESHNESS-TRACK.md`, `experiments/LLM-EVAL-TRACK.md`, `experiments/QUANTUM-COMPUTING-TRACK.md`, `experiments/MARKETS-FRESHNESS-TRACK.md`.
- Routing (`network-governor` repository): `analysis/d8/RESULTS-D8-V0.md`, `RESULTS-D8-V2.md`, `RESULTS-D8-V3.md`; `analysis/xproto/RESULTS-XPROTO-ISIS.md`, `RESULTS-XPROTO-OSPF.md`, `RESULTS-XPROTO-BGP.md`.
- Replication and coordination: `analysis/pgrep/PREREG-XPROTO-PG.md`, `XPROTO-PG-graded.json`, `fam_pgrep.py`; `analysis/mongo/PREREG-XPROTO-MG.md`, `XPROTO-MG-graded.json`; `analysis/pgx/PREREG-XPROTO-PGX.md`, `XPROTO-PGX-graded.json`; `analysis/geofleet/PREREG-XPROTO-GEO.md`, `XPROTO-GEO-graded.json`; `analysis/zk/PREREG-XPROTO-ZK.md`, `XPROTO-ZK-graded.json`.
- Cellular: `analysis/csi/PREREG-XPROTO-CSI.md`, `XPROTO-CSI-graded.json`, `PREREG-XPROTO-CSI-FLIP.md`, `XPROTO-CSI-FLIP-graded.json`, `PREREG-XPROTO-CSI-CTRL.md`, `XPROTO-CSI-CTRL-graded.json`; `analysis/beam/PREREG-XPROTO-BEAM.md`, `XPROTO-BEAM-graded.json`; `analysis/ho/PREREG-XPROTO-HO.md`, `XPROTO-HO-graded.json`; `analysis/phy/PREREG-XPROTO-PHY.md`, `XPROTO-PHY-graded.json`; `analysis/urllc/PREREG-XPROTO-URLLC.md`, `XPROTO-URLLC-graded.json`, `PREREG-XPROTO-URLLC-SNR.md`, `XPROTO-URLLC-SNR-graded.json`.
- AICSI: `analysis/aicsi/PREREG-XPROTO-AICSI.md`, `XPROTO-AICSI-graded.json`, `PREREG-XPROTO-AICSI-V2.md`, `AICSIV2REP-family.json`.
- Optical: `analysis/qot/PREREG-XPROTO-QOT.md`, `XPROTO-QOT-graded.json`, `PREREG-XPROTO-QOT-ML.md`, `XPROTO-QOT-ML-graded.json`, `PREREG-XPROTO-QOT-FLIP.md`, `XPROTO-QOT-FLIP-graded.json`, `QOT-sweep2.json`.
- Grid: `analysis/grid/PREREG-XPROTO-GRID.md`, `XPROTO-GRID-graded.json`, `fam_grid.py`, `EXPLORATION-GRID-FLIP.md`.
- AI evaluation: `analysis/llm/PREREG-XPROTO-LLM.md`, `XPROTO-LLM-graded.json`, `fam_llm.py`, `EXPLORATION-LLM-FLIP.md`.
- Quantum: `analysis/quantum/PREREG-XPROTO-QUANTUM.md`, `QUANTUMREP-family.json`.
- Markets: `analysis/econ/PREREG-XPROTO-QUOTE.md`, `QUOTEREP-family.json`, `fam_quote.py`; `analysis/ot-finance/README.md`.
- Sensing: `analysis/sensor/EXPLORATION-SENSOR-DRIFT.md`, `SENSORREP-family.json`, `fam_sensor.py`.
