---
tags: [papers, cosmology, lyman-alpha, clustering, galaxies]
last_updated: 2026-12-26
status: analysis-ingest
related_papers: [mxdfz4-4-lyc-emitter, cosmos-web-cosmic-web, isolated-early-type-dwarf-galaxy]
source_analysis: "raw/analyses/g_2025-10-11_doi-10.3847-2041-8213-adec82_odin-lyman-alpha-emitter-clustering.md"
---

# ODIN: Clustering Analysis of 14,000 Lyα-emitting Galaxies at z = 2.4, 3.1, and 4.5

**One-line summary:** Herrera et al. (*ApJL* 988, L57, 2025; DOI 10.3847/2041-8213/adec82; arXiv:2503.17824) cluster about 14,000 Lyman-alpha emitters in 9 deg² of COSMOS. Bias rises with redshift while halo mass falls, and LAEs occupy 3–7% of matching-clustering halos. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** narrowband clustering Letter. Legacy import; spot-checked. Sample sizes, bias, halo masses, and the 3–7% occupation match the published abstract. Contamination, occupation by redshift, and LAE-phase length were re-checked on 2026-12-26 against the full arXiv text, whose bias values match the published ones.
- **Sample.** COSMOS 9 deg²: 5233 LAEs at $z = 2.4$, 5220 at $z = 3.1$, 3706 at $z = 4.5$. Rest-frame equivalent-width cut $> 20$ Å. Contamination about 23%, 12%, and 15%, from the purities in the paper's table. Correcting for contamination raises the bias.
- **Bias and halo mass.** $b = 1.72^{+0.26}_{-0.27}$, $2.01^{+0.26}_{-0.29}$, $2.95^{+0.40}_{-0.46}$. Halo masses $\log(M_h/M_\odot) = 11.44^{+0.30}_{-0.28}$, $11.13^{+0.26}_{-0.26}$, $10.85^{+0.24}_{-0.24}$. Masses are in solar masses. Bias rises with redshift while halo mass falls.
- **Occupation.** 3–7% of matching-clustering halos. The central values fall with redshift: about 6.7%, 4.7%, and 3.2% at $z = 2.4$, 3.1, and 4.5. The error bars are large, and the authors call these three points alone consistent with no evolution. A short LAE phase of roughly 40–180 Myr if each galaxy has one such phase.
- **Model.** Linear bias plus a simple assumption of one LAE per halo above a minimum mass. Not a full halo occupation distribution.
- **Unverified.** A possible +10% COSMOS field bias.

## Physical intuition

A Lyman-alpha emitter is a galaxy caught while Lyman-alpha light can still escape. Clustering asks which dark-matter halos host that brief phase. At higher redshift the same kind of galaxy sits in rarer, more biased, somewhat lighter halos. Most matching halos are dark in Lyman-alpha at any one time.

## Limitations and assumptions

- Legacy analysis, spot-checked. One field. Contamination uncertain by about 10 percentage points.
- Halo model is deliberately simple.

## Connections

- A $z = 4.44$ Lyman-continuum leak, a different escape measurement: [[mxdfz4-4-lyc-emitter]]
- JWST cosmic-web density maps, a different structure tracer: [[cosmos-web-cosmic-web]]
- Isolated quenched dwarf, a local galaxy-environment neighbor: [[isolated-early-type-dwarf-galaxy]]
- Cosmic web: [[cosmic-web]]
- Cosmology map: [[cosmology-expansion-history-and-structure]]
- No new concept page.

## Open questions

- Does the full ODIN area, beyond COSMOS, keep the same bias and halo masses?
- Do JWST spectra show that the short LAE phase matches the 40–180 Myr clustering inference?

## Sources

- `raw/analyses/g_2025-10-11_doi-10.3847-2041-8213-adec82_odin-lyman-alpha-emitter-clustering.md` — legacy AI analysis, corrected and spot-checked. Its occupation fractions, LAE-phase length, contamination, and 0.2 dex assembly-bias remark are superseded by this page (full-text check, 2026-12-26).
