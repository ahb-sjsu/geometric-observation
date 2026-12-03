# Chapter 20 — The False-Clear Rate

*Part VIII — RELIABILITY: The Witnessed Certificate.* Drafted by the assistant on 2026-12-02 from the campaign sources listed at the end of the chapter.

Chapter 19 defined three objects: a certificate $\mathcal{C}_t$, which is a claim issued at time $t$ that the consumer's read is within tolerance; a witness $W$, which is an independent measurement of the true outcome; and the false-clear rate FC, which is the probability that the witness refutes a certificate given that the certificate cleared. This chapter turns that definition into a reported quantity. It fixes what is counted and for which pair of certificate and consumer. It shows a certificate whose false-clear rate exceeds its bar on the public Internet, and the laboratory audits that failed to explain why. It shows one replica that has two false-clear rates at one time because two consumers read different parts of it. It shows that removing false clears has a price, and what the price was in one measured case.

The results come from two sibling repositories: `observation-theory-campaigns`, which holds the database and coordination cells, and `network-governor`, which holds the routing audits. Their records give verdicts (PASS, FAIL, VOID) against sealed registrations and do not carry bracketed class tags. The tags in this chapter are assigned by one rule. A sealed registration graded PASS is `[demonstrated]`. A sealed bar graded FAIL is `[refuted]` for the claim that bar encoded. Work with no seal is `[exploratory]`. `[replicated]` is used only where the same sealed claim passed in further sealed registrations on independent data, and those registrations are named.

## The quantity and the pair it belongs to

Chapter 19 states the false-clear rate and the coverage for one certificate. Written for a certificate $\mathcal{C}$ and a consumer $C$ with read operator $P_C$, the same two quantities are

$$ \mathrm{FC}(\mathcal{C}, C) \;=\; \Pr\big[\,W \text{ refutes it} \;\big|\; \mathcal{C}_t \text{ clears for } C\,\big], \qquad \mathrm{cov}(\mathcal{C}, C) \;=\; \Pr\big[\,\mathcal{C}_t \text{ clears for } C\,\big]. \tag{20.1} $$

Here "clears" means the certificate licenses the action (serve the read, declare convergence), and "refutes" means the witness shows that the consumer's read was outside tolerance at the time of use. Over $N$ decisions, of which $N_{\mathrm{clear}}$ were cleared and $N_{\mathrm{false}}$ were cleared and then refuted, the estimates are

$$ \widehat{\mathrm{FC}} \;=\; \frac{N_{\mathrm{false}}}{N_{\mathrm{clear}}}, \qquad \widehat{\mathrm{cov}} \;=\; \frac{N_{\mathrm{clear}}}{N}. \tag{20.2} $$

The joint rate $J$, the fraction of all decisions that were cleared and wrong, is the product of the two:

$$ J \;=\; \mathrm{FC}\cdot\mathrm{cov} \;=\; \frac{N_{\mathrm{false}}}{N}. \tag{20.3} $$

Several of the source files report $J$ and not FC. Where that happens this chapter says so and converts with (20.3). A certificate that clears every decision has coverage 1, and for it $J$ and FC are the same number.

Let $\varepsilon_C$ be the target the certificate is supposed to guarantee for consumer $C$, as a rate of wrong clearances. Chapter 19 calls a certificate vacuous for a consumer when its false-clear rate exceeds that target:

$$ \mathcal{C} \text{ is vacuous for } C \quad\Longleftrightarrow\quad \mathrm{FC}(\mathcal{C}, C) \;\gt\; \varepsilon_C. \tag{20.4} $$

A report in this form has four entries: the certificate, the consumer, the witness, and the pair of numbers (FC, coverage) with the counts behind them. The conventions this replaces state a threshold and stop there. A replica-lag bound says "lag under two seconds". A convergence timer says "sixty seconds without an update". A confidence interval says "the estimate is within the band". Each is a rule for clearing. None of them includes, as part of the convention, the measured rate at which its clearances were wrong for a named consumer. The sections below measure that rate.

![Figure 20.1](figures/ch20_fig1.svg)

*Figure 20.1. A schematic of why the false-clear rate is reported per pair. One ZooKeeper follower applies the leader's writes after a delay. A reader of frequently written data nodes almost always finds that the leader holds a newer version, and a reader of rarely written data nodes almost never does. The certificate, the replica and the instant are the same for both readers, and the witness returns a different rate for each. The spacing of the write marks is illustrative and is not drawn to the scale of the experiment.*

## Sixty seconds of silence on the Internet

The Border Gateway Protocol (BGP) is the protocol by which networks on the Internet announce to each other which address prefixes they can reach. After a change, routers exchange update messages until their choices settle, and the network is then said to have converged. Operators and tools commonly infer convergence from silence. The quiescence certificate is the rule "no update for this prefix for $X$ seconds, therefore the prefix has converged".

The D8 audit grades that rule on public data. The Routing Information Service of RIPE (Réseaux IP Européens) operates collectors that record the updates their peer routers send, and it announces and withdraws a set of beacon prefixes on a fixed schedule. The audit groups the updates for one unit, a triple of prefix, collector and peer, into episodes: an episode ends after $G = 600$ seconds of silence. Within an episode, every maximal silence that begins at time $s$ and lasts at least $X$ issues one certificate:

$$ \text{issued at } s + X; \qquad \text{false} \iff \text{another update for the same unit arrives before the episode ends}. \tag{20.5} $$

The witness in this audit is the continuation of the same update stream.

The first registration, PREREG-D8 (sealed 2026-08-14), was graded on the evaluation day 2026-08-12 over six collectors and 8,117 episodes. Its bar B1 required a false-certificate rate above 0.10 at $X = 60$ s, with the confidence interval excluding 0.10 and every collector above 0.10. The result was 0.3513, with a 95% interval of 0.342 to 0.362 and collector rates from 0.319 to 0.393. B1 was graded PASS. The full curve of that day is in the first row of the table below.

Two later registrations repeated the audit. PREREG-D8-V2 (sealed 2026-09-17) graded five further days at the same collectors and was graded PASS. PREREG-D8-V3 (sealed 2026-09-19) graded four days at 298 vantage points of a different collection system, bgproutes.io, which are operational routers of stub and regional networks, and was graded PASS. On the one day both systems graded, 2026-09-10, the two rates were 0.3932 and 0.3750, a difference of $0.3932 - 0.3750 = 0.0182$.

| Registration | Day | FC at 30 s | 60 s | 120 s | 180 s | 300 s |
|---|---|---|---|---|---|---|
| D8-V0 | 2026-08-12 | 0.520 | 0.351 | 0.203 | 0.136 | 0.077 |
| D8-V2 | 2026-08-19 | | 0.3345 | | | 0.0701 |
| D8-V2 | 2026-08-27 | | 0.3380 | | | 0.0381 |
| D8-V2 | 2026-08-30 | | 0.2664 | | | 0.0194 |
| D8-V2 | 2026-09-05 | | 0.3591 | | | 0.1430 |
| D8-V2 | 2026-09-10 | | 0.3932 | | | 0.0814 |
| D8-V3 | 2026-09-10 | | 0.3750 | | | 0.0733 |
| D8-V3 | 2026-09-13 | | 0.3722 | | | 0.0701 |
| D8-V3 | 2026-09-15 | | 0.4222 | | | 0.0995 |
| D8-V3 | 2026-09-17 | | 0.4214 | | | 0.1333 |

Across the ten graded days the rate at 60 seconds runs from 0.2664 to 0.4222. Against the registered bar of 0.10, the sixty-second quiescence certificate is vacuous in the sense of (20.4) on every day and at both collection systems `[replicated]`. The bar of 0.10 is the registration's threshold. The sources do not record a target stated by an operator.

**Worked example.** The D8-V2 record prints counts. On 2026-08-19, 11,666 certificates were issued at 60 seconds and 3,902 of them were false. By (20.2), $\widehat{\mathrm{FC}} = 3902 / 11666 = 0.3345$, which is the table entry. At 300 seconds on the same day, 8,349 were issued and 585 were false, so $\widehat{\mathrm{FC}} = 585 / 8349 = 0.0701$. The audit does not define a count of decisions that were not cleared, so it reports no coverage.

Two bars of the first registration failed. B2 required the rate at 300 seconds also to exceed 0.10. It was 0.0772, with an interval of 0.071 to 0.083, and B2 was graded FAIL. The source records the 300-second claim as unsupported and not as refuted, because its refutation line was 0.05. The 300-second rate also moves with the day (0.0194 to 0.1430 in the table). B3 claimed that a posterior detector built from the same stream would have fewer false declarations than the quiescence rule at five matched operating points. It was better at two of the five and B3 was graded FAIL `[refuted]`.

![Figure 20.2](figures/ch20_fig2.svg)

*Figure 20.2. The false-clear rate of the BGP quiescence certificate on the public Internet, as a function of the silence threshold X [replicated at 60 seconds]. The line is the sealed D8-V0 audit of 2026-08-12. The separate points at 60 seconds are the nine further days graded under D8-V2 and D8-V3. The dashed line is the registered bar of 0.10. Every day is above the bar at 60 seconds, and the 300-second point of D8-V0 is below it.*

## The same audit in the laboratory

The campaign's first account of what sets this rate was a taxonomy: a protocol that hides more of its state from its neighbours should have a higher false-clear rate. BGP is a path-vector protocol, in which a router advertises only its chosen path. Intermediate System to Intermediate System (IS-IS) and Open Shortest Path First (OSPF) are link-state protocols, in which every router floods a description of its own links. The taxonomy predicted link-state rates below the BGP rate, and equal rates within the link-state family.

To compare protocols with different timers, the threshold is expressed in units of each protocol's batching constant $B$:

$$ X \;=\; m\,B, \qquad m \in \{1, 2, 4, 6, 10\}, \qquad G = 20\,B. \tag{20.6} $$

For BGP, $B = 30$ s, the minimum route advertisement interval, so $m = 2$ is the 60-second threshold of the last section. For IS-IS and OSPF in the laboratory, $B = 5$ s, so $m = 2$ is 10 seconds. The laboratory is a ring of ten routers with two chords running FRRouting (FRR), an open-source routing suite, with one link switched off and on at a fixed period. Three sealed audits used it.

| Multiple of $B$ | Internet BGP (D8-V0) | IS-IS, laboratory | OSPF, laboratory | BGP, laboratory |
|---|---|---|---|---|
| 1 | 0.5195 | 0.184 | 0.302 | 0.1520 |
| 2 | 0.3513 | 0.184 | 0.083 | 0.0063 |
| 4 | 0.2032 | 0.184 | 0.000 | 0.0000 |
| 6 | 0.1358 | 0.133 | 0.000 | 0.0000 |
| 10 | 0.0772 | 0.000 | 0.000 | 0.0000 |

**IS-IS: the bar passed.** PREREG-XPROTO-ISIS (sealed 2026-08-15) required the rate at $2B$ to lie below the BGP anchor 0.351 with the interval excluding it. Over 1,134 episodes the rate was 0.1836, with an interval of 0.1674 to 0.1992. The bar was graded PASS `[demonstrated]`. A confirmation run over 1,158 episodes gave 0.1879.

**OSPF: the invariance bar failed.** PREREG-XPROTO-OSPF (sealed 2026-08-16) required OSPF to land within 0.06 of the IS-IS value 0.184 at $2B$. Over 836 episodes it was 0.0833, with an interval of 0.068 to 0.100. The claim that the protocol family fixes the rate is `[refuted]`: two link-state implementations with the same batching constant differ by a factor of $0.1836 / 0.0833 = 2.2$. Its second bar, that OSPF lies below the BGP anchor, passed.

**Laboratory BGP: the ordering bar failed.** After these two audits the campaign's record read that opacity orders the bands, with path-vector above link-state, and that the implementation places a protocol within its band. PREREG-XPROTO-BGP (sealed 2026-09-17) tested this on the same ring, with every nominal constant shared. Its bar required the lower end of the laboratory BGP interval at $2B$ to exceed 0.184. Of 320 certificates issued, 2 were false: $2 / 320 = 0.0063$, with an interval of 0.0000 to 0.0155. The bar was graded FAIL, and the registration had committed in advance to retract the ordering sentence in that case. On one substrate, the path-vector protocol had the lowest rate of the three from $2B$ upward. The ordering of protocols by opacity is `[refuted]` as a property of the protocols on this ring. The source's reading is that the Internet figure measures the Internet: path exploration across many networks and peers.

**The attempt to rebuild the Internet rate was void.** PREREG-XPROTO-BGP-V2 (sealed 2026-09-18) added delay, loss, mixed advertisement intervals and background churn to an emulated sample of 40 networks. Two of its four arms failed a floor on episodes per router and the registration was graded VOID. The rate at $2B$ was 0.0000 in all four arms, and the churn arm lost its load after ten minutes.

The measurement stands: the 0.35 on the Internet is replicated. The explanations do not. Protocol family and opacity ordering each failed a sealed bar, and the emulation of a cause was void.

![Figure 20.3](figures/ch20_fig3.svg)

*Figure 20.3. The same audit at matched multiples of each protocol's batching constant B, for the Internet BGP audit and three laboratory audits on FRRouting. IS-IS passed its sealed bar [demonstrated]; the OSPF invariance bar and the laboratory BGP ordering bar failed [refuted]. Laboratory BGP is the lowest curve from 2B upward, so the order of the curves does not follow the order of protocol opacity.*

## The witness is part of the pair

The audits above grade the certificate against later control-plane updates. A different witness gives a different number for the same certificate.

PREREG-D8-V1 (sealed 2026-08-16) replaced the witness with the dataplane: pings from RIPE Atlas probes to the beacon addresses, with a certificate counted false when reachability changed unexpectedly after it was issued. It was graded VOID: a manipulation check on dataplane noise failed. PREREG-D8-V1b (sealed 2026-09-02) repeated the design with eight live probes and five clean beacons. All five manipulation checks passed. Its bar required a dataplane-false rate above 0.10 at 60 seconds. The rate was 0.0000: none of 12,034 certificates over 120 beacon events was followed by an unscheduled change in reachability. The bar was graded FAIL, and the claim that the quiescence certificate is vacuous against a reachability witness on these beacons is `[refuted]`.

The two results are compatible. Sixty seconds of silence was followed by more updates about one time in three, and on the clean beacons it was not followed by a loss or return of reachability. A consumer that reads the update stream or the chosen path and a consumer that reads only whether packets arrive are different consumers, and (20.1) assigns them different rates. This reading fits both records and was not itself a registered test.

The D8-V3 record shows the same dependence inside one registration, in strata that carried no bar. At vantage points that export a plain BGP session the rate at 60 seconds ran from 0.416 to 0.464 over the four days. At vantage points that export a BGP Monitoring Protocol feed taken after the router's policy, it ran from 0.132 to 0.210. A post-policy feed omits updates the router discarded. Routers of large transit networks ran from 0.273 to 0.310 and routers of stub networks from 0.389 to 0.470. A single pooled rate would describe none of these observers.

## One follower, two readers

ZooKeeper is a coordination service that keeps small data nodes on an ensemble of servers. Writes go through one leader, which orders them and assigns each a transaction identifier, the zxid. A client may read from any server, and a follower answers from the state it has applied so far. A local read is therefore an implicit certificate that the follower is fresh enough. The witness is the zxid: each data node $k$ records the zxid of its last modification, $z(k)$, and a read of node $k$ is stale when the follower's copy is behind the leader's copy captured just before the read,

$$ \text{stale} \iff z_{\mathrm{F}}(k) \;\lt\; z_{\mathrm{L}}(k), \tag{20.7} $$

where the subscripts F and L mark the follower's and the leader's value.

PREREG-XPROTO-ZK (sealed 2026-08-24) ran this on a three-server ZooKeeper 3.9 ensemble. The follower's copy of the leader's commit stream was delayed by 200 ms with the Linux network emulator, and reads to the follower were not delayed. A writer updated three hot nodes about every 12 ms and three cold nodes about every 3.6 s. Two readers used the same follower in the same run: one read the hot nodes and one read the cold nodes. A third policy called ZooKeeper's `sync()`, which makes the follower catch up with the leader, before each read. The naive local read clears every read, so its coverage is 1 and its stale rate is its false-clear rate. The target in the registration was $\varepsilon = 0.10$.

| Seed | Hot reader | Cold reader | After `sync()` | Reads | `sync()` reads | Ratio hot to cold |
|---|---|---|---|---|---|---|
| 20260824 | 0.9928 | 0.0114 | 0.0 | 5,254 | 60 | 87 |
| 20260825 | 0.9967 | 0.0123 | 0.0 | 5,514 | 60 | 81 |
| 20260826 | 0.9973 | 0.0111 | 0.0 | 5,244 | 60 | 90 |

All bars and manipulation checks passed on every seed and the registration was graded PASS `[demonstrated]`. By (20.4), the local-read certificate is vacuous for the hot reader ($0.9928 \gt 0.10$) and is not vacuous for the cold reader ($0.0114 \le 0.10$), on one follower, with one lag. The ratio in the last column is the quotient of the two rates, for example $0.9928 / 0.0114 = 87$. Earlier drafts of Chapter 19 quoted this result as 99% against 1%, a factor of 99, which is the quotient of the rounded shakedown rates. The graded seeds give 81 to 90. An unsealed notebook run on a different workload gave 0.033 and 0.930, which the notebook prints as a factor of 29 `[exploratory]`. The factor depends on the write rates of the two footprints. The finding common to all of these runs is that the rate is set by the footprint.

**How much a zero supports.** The `sync()` policy was stale on 0 of 60 reads per seed. With $n$ independent reads and no failures, the largest rate not excluded at confidence $1 - \alpha$ is

$$ u \;=\; 1 - \alpha^{1/n}. \tag{20.8} $$

For $n = 60$ and $\alpha = 0.05$ this is $u = 1 - 0.05^{1/60} = 0.049$, and for the 180 reads of the three seeds together it is $0.017$. The measured zero supports a rate below the 0.10 target and does not establish a rate of exactly zero.

**The aggregate over readers.** If decisions from several consumers are pooled, the pooled rate is a weighted mean of the per-consumer rates,

$$ \mathrm{FC}_{\mathrm{pool}} \;=\; \sum_{c} w_c\,\mathrm{FC}(\mathcal{C}, c), \qquad w_c = \frac{N_{\mathrm{clear},c}}{\sum_{c'} N_{\mathrm{clear},c'}}, \tag{20.9} $$

where $w_c$ is consumer $c$'s share of the cleared decisions. With equal shares, chosen here for illustration because the graded file does not print the split of reads, the first seed would pool to $(0.9928 + 0.0114)/2 = 0.5021$. That number is wrong by a factor of two for the hot reader and by a factor of 44 for the cold reader, and it changes whenever the mix of readers changes.

![Figure 20.4](figures/ch20_fig4.svg)

*Figure 20.4. Stale-read rates on one ZooKeeper follower for the three graded seeds of XPROTO-ZK [demonstrated]. Each group is one seed: the hot-footprint reader, the cold-footprint reader, and the reader that calls sync() first. The dashed line is the 0.10 target. The hot reader's certificate is vacuous and the cold reader's is not, on the same follower in the same run.*

## The aggregate monitor and the footprint certificate

The database cells test the certificate that operators deploy. A PostgreSQL replica applies the primary's write-ahead log (WAL), and each position in that log has a log sequence number (LSN). The standard monitor computes the replica's lag, the time since the last replayed transaction, and clears the replica when the lag is under a threshold $T$. It is one number for the whole replica. The alternative certificate is per consumer: consumer $i$ reads a footprint, a set of relations, and its certificate clears when no change to that footprint lies past the replica's replay position. The PostgreSQL registration writes this condition as

$$ \operatorname{tr}\big(P_i \cdot \mathrm{drift}\big) \;=\; 0, \tag{20.10} $$

where $P_i$ selects the relations consumer $i$ reads and the drift is the set of changes the replica has not yet applied. This is Chapter 19's $\operatorname{tr}(P_C\Sigma_\delta)$ with the unapplied log in the place of $\Sigma_\delta$. The lag monitor weights every relation equally. It is the certificate of the consumer that reads everything, $P_C = I$, which Chapter 2 identified as one slice of a family of read metrics. Chapter 19 calls the aggregate lag bound the $P_C = I$ error with a clock, and these cells measure it.

PREREG-XPROTO-PG (sealed 2026-08-20) used a PostgreSQL 16 primary and a replica with a one-second apply delay. Consumer A read a table written about five times a second in alternating 20-second phases. Consumer B read a table written once every 6 to 10 seconds. Truth for each of 600 samples came from a schedule of marked writes, independent of the log. The graded file reports two joint fractions per consumer and threshold, over all samples:

$$ \mathit{fc} \;=\; \Pr[\text{clears} \wedge \text{stale}], \qquad \mathit{fa} \;=\; \Pr[\text{does not clear} \wedge \text{fresh}]. \tag{20.11} $$

The first is the joint rate $J$ of (20.3). The second is the false-alarm fraction: the replica was current for that consumer and the monitor refused it. If $s$ is the fraction of samples that are truly stale for the consumer, the fresh samples split into those cleared and those refused, so the coverage is

$$ \mathrm{cov} \;=\; \mathit{fc} + (1 - s) - \mathit{fa}, \qquad \mathrm{FC} \;=\; \frac{\mathit{fc}}{\mathrm{cov}}. \tag{20.12} $$

The values for seed 20260820, where $s_A = 0.515$ and $s_B = 0.0983$, are:

| Certificate | $\mathit{fc}_A$ | $\mathit{fa}_A$ | $\mathit{fc}_B$ | $\mathit{fa}_B$ |
|---|---|---|---|---|
| lag under 0.1 s | 0.0 | 0.485 | 0.0 | 0.9017 |
| lag under 0.5 s | 0.0 | 0.485 | 0.0 | 0.9017 |
| lag under 1 s | 0.0 | 0.485 | 0.0 | 0.9017 |
| lag under 2 s | 0.5 | 0.3817 | 0.055 | 0.3533 |
| lag under 5 s | 0.515 | 0.2017 | 0.0583 | 0.1617 |
| footprint certificate | 0.005 | 0.0 | 0.0533 | 0.0133 |

**Worked example.** Take the 5-second threshold. For A, (20.12) gives $\mathrm{cov} = 0.515 + (1 - 0.515) - 0.2017 = 0.7983$ and $\mathrm{FC} = 0.515 / 0.7983 = 0.645$. For B, $\mathrm{cov} = 0.0583 + (1 - 0.0983) - 0.1617 = 0.7983$ and $\mathrm{FC} = 0.0583 / 0.7983 = 0.073$. The two coverages agree, as they must, because the monitor makes one decision for the whole replica. The same clearances are wrong 64.5% of the time for A and 7.3% of the time for B. Now take the 1-second threshold. For A, $\mathrm{cov} = 0 + 0.485 - 0.485 = 0$: the monitor never clears, because the lag never falls under the apply delay. Its false-clear rate is undefined and its false-alarm fraction is every fresh sample, 0.485 for A and 0.9017 for B. For the footprint certificate, A has $\mathrm{cov} = 0.005 + 0.485 - 0.0 = 0.490$ and $\mathrm{FC} = 0.005 / 0.490 = 0.010$, and B has $\mathrm{cov} = 0.0533 + 0.9017 - 0.0133 = 0.9417$ and $\mathrm{FC} = 0.0533 / 0.9417 = 0.057$. The conditional rates here are derived from the file's fields and are not printed in the source.

The registration's bar was stated on the worst of the four errors. For the lag monitor it takes the best threshold:

$$ m_{\mathrm{naive}} \;=\; \min_{T}\;\max\big(\mathit{fc}_A, \mathit{fa}_A, \mathit{fc}_B, \mathit{fa}_B\big)(T), \tag{20.13} $$

and for the footprint certificate it takes the largest of its four entries, $m_{\mathrm{aware}}$. In the table the row maxima are 0.9017, 0.9017, 0.9017, 0.5 and 0.515, so $m_{\mathrm{naive}} = 0.5$, and $m_{\mathrm{aware}} = 0.0533$. The bars required $m_{\mathrm{naive}} \ge 0.25$, $m_{\mathrm{aware}} \le 0.10$ and $m_{\mathrm{aware}} \le m_{\mathrm{naive}}/3$ on every seed. Two further registrations bound the same bars: PREREG-XPROTO-MG (sealed 2026-08-21) on a MongoDB 7 replica set with a delayed secondary, witnessed by the operations log, and PREREG-XPROTO-PGX (sealed 2026-08-21) on PostgreSQL with the lag produced by an emulated wide-area link and with each consumer's footprint derived from the query statistics the server records.

| Registration | Substrate | $m_{\mathrm{naive}}$, three seeds | $m_{\mathrm{aware}}$, three seeds | Verdict |
|---|---|---|---|---|
| XPROTO-PG | PostgreSQL, fixed apply delay | 0.5, 0.5017, 0.4967 | 0.0533, 0.0633, 0.06 | PASS |
| XPROTO-MG | MongoDB, delayed secondary | 0.4817, 0.4467, 0.4817 | 0.0317, 0.0483, 0.025 | PASS |
| XPROTO-PGX | PostgreSQL, emulated link, measured footprint | 0.47, 0.4643, 0.4669 | 0.0269, 0.012, 0.01 | PASS |

Each of the three is `[demonstrated]`, and the same bars passed on two database systems. The outline of this chapter summarised the table as "about 0.5 for the aggregate, about 0.02 to 0.06 per footprint". The graded seeds give 0.4467 to 0.5017 and 0.01 to 0.0633. Both columns are worst errors in either direction, and they are joint fractions, so they are not false-clear rates in the sense of (20.1) until converted as in the worked example.

A case outside databases has the same shape and is `[exploratory]`, because its data were public before the analysis. In a laboratory study of flood reduction in IS-IS, routers decide whether to relay a link-state packet from a stored snapshot of the topology. After a failure, 6,538 of 10,709 relay decisions (61%) could be reproduced only from a snapshot that still held the failed element, and 371 of those (5.7%) changed whether a late router received the packet. The source notes that the second count is partly fixed by how "consequential" was defined.

![Figure 20.5](figures/ch20_fig5.svg)

*Figure 20.5. The naive lag monitor of XPROTO-PG, seed 20260820, across its five thresholds [demonstrated]. The four lines are the joint false-clear and false-alarm fractions for consumer A (bursty footprint) and consumer B (sparse footprint). Below the one-second apply delay the monitor clears nothing and every fresh sample is a false alarm. Above it, half of all samples are false clears for A. No threshold brings all four lines below 0.25.*

## The cost has two sides

A false clear is the dangerous error: the action proceeds on a read that was wrong. Its counterpart is the false refresh: the certificate is renewed, or the action is refused, when the read would have been fine. If a false clear costs $c_{\mathrm{fc}}$, a refresh costs $c_{\mathrm{r}}$, and $\rho$ is the fraction of decisions that trigger a refresh, the expected cost per decision of a policy is

$$ L \;=\; c_{\mathrm{fc}}\,J \;+\; c_{\mathrm{r}}\,\rho. \tag{20.14} $$

The campaign sources do not assign values to the two unit costs. They measure $J$ and $\rho$.

The two policies ZooKeeper offers are the ends of this trade. The naive local read has $\rho = 0$ and, for the hot reader, $J$ near 1. Calling `sync()` on every read has $J$ near 0 and $\rho = 1$. For the cold reader of the first seed, $1 - 0.0114 = 0.9886$ of those `sync()` calls would precede a read that was already fresh. The lag monitor of the last section has the same two ends: a low threshold refuses every fresh sample, and a high threshold clears stale reads.

A design note in the ZooKeeper cell proposes a policy between the ends, and measures it. Because the leader orders all writes, a follower that has applied zxid $z_{\mathrm{F}}$ holds every write with a zxid up to $z_{\mathrm{F}}$. A reader states the watermark $W$ it needs, and the wrapper `read_fresh` clears a local read exactly when

$$ z_{\mathrm{F}} \;\ge\; W, \tag{20.15} $$

and calls `sync()` otherwise. The follower's zxid arrives with the read reply, so the test adds one comparison. In the measurement the reader's need is a tolerance $\tau$: $W$ is the leader's zxid as of $\tau$ seconds ago. The sweep ran on the same laboratory with a jittered lag of about 200 ms, 80 reads of hot nodes per value of $\tau$.

| Policy | $\tau$ (ms) | Refresh rate $\rho$ (`sync()` calls per read) | False clears |
|---|---|---|---|
| naive local read | | 0 | 0.9891 against the latest version |
| `read_fresh` | 0 | 1.0 | 0.0 against $W$ |
| `read_fresh` | 50 | 1.0 | 0.0 against $W$ |
| `read_fresh` | 100 | 0.675 | 0.0 against $W$ |
| `read_fresh` | 150 | 0.45 | 0.0 against $W$ |
| `read_fresh` | 200 | 0.1125 | 0.0 against $W$ |
| `read_fresh` | 250 | 0.025 | 0.0 against $W$ |
| `read_fresh` | 300 | 0.0 | 0.0 against $W$ |
| `read_fresh` | 450 | 0.0 | 0.0 against $W$ |
| `sync()` on every read | | 1.0 | 0.0 |

The refresh rate falls from 1 to 0 as the tolerance passes the follower's lag, and no read cleared locally violated the watermark it was promised. The source reads the cost curve as the probability that the follower's lag exceeds $\tau$. At a tolerance equal to the lag, a reader paid a `sync()` on 0.1125 of its reads.

This sweep is `[exploratory]`: it is a single unsealed run dated 2026-08-23. The zero is also bounded by its sample. Only reads cleared locally test the witness, and from the table those number $80\,(1 - \rho)$ per row, which is 26, 44, 71, 78, 80 and 80 for the rows from 100 ms upward, 379 in all. By (20.8), no violation in 379 reads excludes rates above $1 - 0.05^{1/379} = 0.008$. The false-clear column also changes its reference between rows: the naive rate is against the latest version, and the `read_fresh` rate is against the declared watermark. A reader that needs the latest version has $\tau = 0$ and pays $\rho = 1$.

A sealed result on the same trade comes from routing reads across sites. PREREG-XPROTO-GEO (sealed 2026-08-22, graded PASS, `[demonstrated]`) placed three PostgreSQL replicas at three sites of the National Research Platform and compared three routers for a reader of a heavily written relation. Staleness was induced by pausing replay on one replica at a time. Routing to the nearest replica served a stale replica on 0.3056, 0.2889 and 0.3056 of samples in the three seeds, at a mean round trip of about 10.3 ms. Routing to the replica with the least aggregate lag was never stale and cost 16.6 to 18.4 ms. Routing to the nearest replica certified fresh for the reader's footprint was never stale and cost 11.0 to 11.1 ms. The aggregate certificate bought freshness with about 6 to 8 ms of distance, and the footprint certificate bought it with under 1 ms.

The refresh does not always work. An unsealed exploration dated 2026-08-26 stopped at its fourth pilot and registered nothing. With the follower 1,200 ms behind, cold readers were stale on 0.067, 0.075 and 0.080 of reads when 10% of reads were synchronised, and on 0.065, 0.058 and 0.055 when 90% were. Nine times the refreshes bought differences of 0.002, 0.017 and 0.025, each under the pre-declared bar of 0.10. The exploration's account is that `sync()` travels the same delayed channel, so its round trip is about the lag, and new writes arrive while it is in flight `[exploratory]`. Chapter 21 takes up how often a certificate must be renewed, and Chapter 23 describes the governor, the instrument that measures these rates in operation and chooses between refreshing and changing the mechanism.

![Figure 20.6](figures/ch20_fig6.svg)

*Figure 20.6. The read_fresh sweep on the ZooKeeper laboratory [exploratory, 80 reads per point]. The horizontal axis is the reader's declared tolerance τ. The line is the fraction of reads that needed a sync() call. The false-clear rate against the declared watermark was 0 at every point. The two labelled reference values are the naive local read (no sync, 0.9891 stale against the latest version) and sync() on every read (cost 1, no stale reads).*

## Boundary

The false-clear rate needs a witness that is sound and independent of the certificate. Where no such witness exists, a statement about how often a certificate is wrong is an inference from a model and not a certification. Chapter 23 returns to that case. Within that limit, this chapter does not claim the following.

- It does not claim an operator's target for convergence. The 0.10 in the routing audits is the registrations' bar.
- It does not claim to know why the Internet's sixty-second rate is about one in three. The family and ordering explanations failed sealed bars, and the emulation that tried to reproduce the rate was void.
- It does not claim that silence misleads a consumer that reads reachability. The one sealed test of that, on five beacons, found no false certificate in 12,034.
- It does not claim a production result for the replication cells. The lags were induced (an apply delay, an emulated link, a paused replay) and the consumers were synthetic footprints. Each registration lists a production workload as a later step.
- It does not claim that the factor between hot and cold readers is a constant. It was 81 to 90 in the graded seeds and 29 in a notebook run.
- It does not claim that `read_fresh` is validated. Its sweep is one unsealed run, and its zero is bounded as shown.

None of the results in this chapter has a row in this book's `claims/LEDGER.md`. Their registrations, seals and graded records are in the two sibling repositories named below, and the class tags here follow the rule stated at the head of the chapter, not a ledger entry.

## Sources

From `observation-theory-campaigns`:

- `experiments/SEALS.md`: seal dates and sealing commits of XPROTO-PG, XPROTO-MG, XPROTO-PGX, XPROTO-GEO and XPROTO-ZK.
- `experiments/FRESHNESS-PROGRAM.md` and `experiments/DATABASE-FRESHNESS-TRACK.md`: the grammar of certificate, witness and false-clear rate, and the list of cells.
- `analysis/zk/PREREG-XPROTO-ZK.md`, `analysis/zk/XPROTO-ZK-graded.json`: the hot and cold reader result.
- `analysis/zk/FIX-PROPOSAL.md`, `analysis/zk/ZK-FIX.json`, `analysis/zk/zk_fix.py`: the `read_fresh` rule and sweep.
- `analysis/zk/ZK-USE-CASES.ipynb`: the notebook run (0.033 and 0.930).
- `analysis/zk/EXPLORATION-ZK-FLIP.md`: the unregistered exploration at 1,200 ms lag.
- `analysis/pgrep/PREREG-XPROTO-PG.md`, `analysis/pgrep/XPROTO-PG-graded.json`, `analysis/pgrep/fam_pgrep.py`: the lag monitor and footprint certificate, and the definitions of the joint fractions.
- `analysis/mongo/PREREG-XPROTO-MG.md`, `analysis/mongo/XPROTO-MG-graded.json`; `analysis/pgx/PREREG-XPROTO-PGX.md`, `analysis/pgx/XPROTO-PGX-graded.json`: the two further replication cells.
- `analysis/geofleet/PREREG-XPROTO-GEO.md`, `analysis/geofleet/XPROTO-GEO-graded.json`: the three routers.
- `experiments/FLOODING-TRACK.md`: the stale relay decisions.

From `network-governor`:

- `analysis/d8/PREREG-D8.md`, `analysis/d8/RESULTS-D8-V0.md`: the certificate definition and the first Internet audit.
- `analysis/d8/RESULTS-D8-V2.md`, `analysis/d8/RESULTS-D8-V3.md` and their preregistrations: the nine further days, the counts, and the strata.
- `analysis/d8/RESULTS-D8-V1.md`, `analysis/d8/RESULTS-D8-V1b.md` and their preregistrations: the dataplane witness.
- `analysis/xproto/PREREG-XPROTO-ISIS.md`, `analysis/xproto/RESULTS-XPROTO-ISIS.md`, `analysis/xproto/RESULTS-XPROTO-OSPF.md`, `analysis/xproto/RESULTS-XPROTO-BGP.md`, `analysis/xproto/RESULTS-XPROTO-BGP-V2.md` and their preregistrations: the laboratory audits.
