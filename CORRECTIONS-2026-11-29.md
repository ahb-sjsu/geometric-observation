# Corrections of 2026-11-29

The owner, 2026-11-29: "make the updates and addrress S1-S7 as you recommend". The updates are
the repairs that the series inventory of 2026-11-28
(`erisml-lib/tools/series-build/volume15-2026-11-28/INVENTORY.md`, section 5, and its report
`reports/geometric-observation.md`) found in this volume. Decisions S1 to S7 are in
`DECISIONS-S1-S7.md` beside it. Under S1, the Paper I legibility results stay where they are,
with their marking "(proved in Paper I; not yet a ledger row)"; no text changes for S1.

## Repairs

1. **A simulation called a real physical layer** (report row 16, SIMULATED, unmarked).
   - Ch. 19 L120: "On a real 5G physical layer an unsealed exploration" → "On a 5G NR
     link-level simulation (Sionna LDPC with TR 38.901 fading) an unsealed exploration".
   - Ch. 21 L14: "on a real 5G NR physical layer (Sionna LDPC + TR38.901 fading)" → "on a 5G
     NR link-level simulation (Sionna LDPC + TR38.901 fading)".
   - Ch. 22 L33: "under a *physical* coherence process" → "under a simulated physical
     coherence process (TR 38.901 fading in Sionna)".
   - **Checked against** observation-theory-campaigns 8174a98: `analysis/csi/PREREG-XPROTO-CSI-CM.md`
     gives the substrate as "real Sionna 5G NR LDPC BLER curves + TDL-A fading" (mode
     "nrsionna"), where "real" distinguishes the Sionna curves from the toy "sim" mode;
     `CSI-SIM-validation.json` marks the toy mode "sim_is_code_validation_not_evidence". Both
     are simulations; no hardware or over-the-air run is recorded for the cellular track.
     "Standards-grade LDPC" is kept: the code chain is the 5G NR one.
2. **The refuted refresh-floor fit called a law in the outline** (report row 20; Corrections
   of 2026-11-26, Open 13). `BOOK-OUTLINE.md` L70 and L88 called the 0.177·T_coh fit "the
   OT-14 law" and "**[demonstrated]**". Both now say it is refuted at its source and
   superseded by the sealed XPROTO-CSI-SWEEP2, and L88 adds that it was never ledger row
   OT-14. **Checked against** `analysis/csi/CSI-refreshfloor.json` ("The fit below … is
   REFUTED … Record kept; do not cite"). The old cellular range on L80 is left (Open 8 of
   2026-11-26, the author's choice of cells).

## Still open

- GO-16's corrected Theorem 3: the ledger calls it a proposal and its checks pass in CI. Its
  class is the author's to set (report row on GO-16).
- Part VIII has no ledger rows (Open 8 of 2026-11-26).
