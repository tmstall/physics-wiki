---
tags: [papers, hubble-tension, cepheids, jwst, cosmology]
last_updated: 2026-12-31
status: analysis-ingest
related_papers: [cigars-i-supernova-cosmology, gw170817-jet-hubble, cosmic-microwave-background-primer, primordial-magnetic-fields-hubble-tension]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.3847-1538-4357-ad8c21_hubble-constant-hst-jwst-riess.md"
---

# JWST Validates HST Distance Measurements: Selection of Supernova Subsample Explains Differences in JWST Estimates of Local H0

**One-line summary:** Riess et al. (*ApJ* 977, 120, 2024; DOI 10.3847/1538-4357/ad8c21; arXiv:2408.11770) find that JWST Cepheid distances agree with HST to about 0.03 mag, and that scatter among early JWST $H_0$ values comes from which supernova hosts were chosen. The full HST ladder still gives $H_0 = 73.2 \pm 0.9$ km/s/Mpc. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** SH0ES distance-ladder cross-check. Legacy import; spot-checked. The title in the original request was not found; the numbers match this paper.
- **Sample.** HST Cepheids in 37 SN Ia host galaxies (42 SNe Ia), plus 4 anchors. JWST early subsample is about a quarter the size. Distances anchored to NGC 4258.
- **Agreement.** Mean HST–JWST Cepheid distance difference about 0.03 mag, far smaller than the 0.18 mag that would erase the tension. Combined Cepheid, TRGB, and JAGB data constrain HST linearity to $0.994 \pm 0.010$.
- **Subsample $H_0$.** CCHP JWST about 70.1 km/s/Mpc; SH0ES JWST about 73.5. The roughly 2.5 km/s/Mpc gap is between CCHP JWST and the full HST sample. HST gives 71.2 and 73.8 for the same two subsamples, which points to selection rather than a telescope offset.
- **Distance-limited JWST set.** 16 SNe Ia at $D \le 25$ Mpc: $H_0 = 73.4 \pm 2.1$ (Cepheids), $72.2 \pm 2.2$ (JAGB), $72.1 \pm 2.2$ (TRGB), averaging $72.6 \pm 2.0$. Full HST: $73.2 \pm 0.9$.
- **Tension.** The $>5\sigma$ mismatch with Planck ($67.4 \pm 0.5$) applies to the full HST ladder. The small JWST sample alone only weakly constrains it. JWST finds no distance-dependent HST Cepheid bias large enough to explain the tension. That is what the test shows; it does not by itself rule out every observational error. Early dark energy and modified gravity are examples from the chat, not from the paper.
- **Scatter.** Intrinsic SN scatter is about 6% in distance (0.13 mag). With only about 10 hosts, subsample uncertainty is 2–3 km/s/Mpc.

## Physical intuition

The distance ladder is a set of nested rulers. If HST Cepheids were systematically wrong because stars blend together, JWST’s sharper infrared images should disagree. They do not, at the 0.03 mag level. Early JWST $H_0$ values that looked lower came from small, uneven host samples, not from a different telescope scale.

## Limitations and assumptions

- Legacy analysis, spot-checked. Distance modulus uses megaparsecs. Figure 3 is the HST Cepheid linearity test, not $H_0$ from subsets.
- JWST sample still much smaller than HST. The paper says matching HST’s sample size will take several years.

## Connections

- Physics-based SN Ia inference, a ladder-systematics neighbor: [[cigars-i-supernova-cosmology]]
- GW170817 siren $H_0$, a different local path: [[gw170817-jet-hubble]]
- CMB primer, including the SPT $H_0$ note: [[cosmic-microwave-background-primer]]
- Ladder versus CMB: [[hubble-tension]]
- SN Ia candles: [[type-ia-supernovae]]
- Cosmology map: [[cosmology-expansion-history-and-structure]]
- Magnetic-field Hubble lever whose strong hint depends on this ladder: [[primordial-magnetic-fields-hubble-tension]]
- No new concept page.

## Open questions

- Does a JWST sample as large as the HST set keep the 0.03 mag agreement?
- Which independent $H_0$ path can match the ladder’s precision without sharing Cepheid systematics?

## Sources

- `raw/analyses/g_2025-09-15_doi-10.3847-1538-4357-ad8c21_hubble-constant-hst-jwst-riess.md` — legacy AI analysis, corrected and spot-checked
