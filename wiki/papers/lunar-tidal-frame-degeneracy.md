---
tags: [papers, geodesy, gravimetry, lunar-tides, systematics]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [big-g-bipm-torsion-balance-nist, alfvenic-modulation-auroral-potential]
source_analysis: "raw/analyses/2026-11-08_doi-10.3847-1538-4357-aeacd5_lunar-tidal-frame-degeneracy-sine-quadrature.md"
---

# A 45-Degree Lunar Tide Is the Ordinary Tide Aimed Wrong

**One-line summary:** A synthetic gravimeter forecast shows that a “cross” lunar tide is exactly a small tilt of the ordinary tide, so gravity data alone cannot bound it, and the sharpest formal floors become false detections once Earth-response timing is allowed to differ by constituent. Eser, *ApJ* (2026). No real data and no detection.

## Key claims and results

- **Paper:** Muhittin Cenk Eser, “Frame Degeneracy and Sine-quadrature Residuals in Lunar Tidal Modeling,” *The Astrophysical Journal* **1011**, 226 (10 Nov 2026). DOI [10.3847/1538-4357/aeacd5](https://doi.org/10.3847/1538-4357/aeacd5). arXiv:2605.21074. Open access. Code on Zenodo 10.5281/zenodo.22896632. The 127 pages include a long Julia listing.
- The target is not “the tide at 45 degrees.” The ordinary tide already has a value there. The extra piece is an independent sine-of-twice-the-angle coefficient in the tidal tensor, motivated as a shape by Halilsoy’s cylindrical waves. That sector supplies no amplitude and is not used in the forecast.
- Proposition 1 is an identity, not an approximation: at every station and every hour, the design-matrix column for the cross term is one third of the column for a small tilt of the Moon’s direction. The overlap diagnostic is exactly 1. Gravity measures only the sum. Any finite bound is borrowed from outside knowledge of direction and timing.
- A coefficient of $10^{-3}$ is the same, at first order, as a 69-arcsecond error in where the Moon is thought to be. The full lunar scale used in the check is 55.0 microgal.
- Synthetic networks (1 / 3 / 10 stations) give formal worst-axis uncertainties about $9.5\times10^{-3}$, $4.5\times10^{-4}$, and $4.2\times10^{-5}$. The worst axis is the east–west coefficient, because a timing lag rotates the apparent Moon about Earth’s spin axis. A shared Sun–Moon lag is what pins that axis.
- Stress tests (10,000 draws) inject mismatches the fit does not include, especially constituent-dependent lags. In the 10-station case the true value sits inside the formal 95% ellipse only 32% of the time, and a null is called a detection 69% of the time. Recalibrated bars are about 4.7 times larger ($2.0\times10^{-4}$).
- The abstract calls the floor “intrinsically prior limited” by lunar-frame knowledge. A re-implementation that matches the formal numbers to about 8–15% finds the opposite once the direction prior is a milliarcsecond: the binding limit is Earth-response phase, not the ephemeris. Separate Moon and Sun lags inflate the optimistic axis about sixfold. A looser ocean-loading prior (0.05 microgal) worsens it about eightfold. Those two readings are analyst recomputations, not new paper tables.

## Physical intuition

Two registers that are always written together can report only their sum. Here one register is “new 45-degree physics” and the other is “the Moon is a hair off the catalog.” A gravimeter cannot tell them apart, any more than a scale can tell a tilted platform from a heavier sample if both change the same reading. More stations do not split the registers. Only an outside ruler for direction and clock phase does.

The sharper the formal error bar, the more it trusts that the model already contains every mundane leak. Constituent-dependent lag is the largest leak: a few seconds of “Earth answered late” looks like the Moon shifted east or west.

## Limitations and assumptions

- Every number is a forecast on synthetic stations. The paper claims no detection and no bound on a Halilsoy coupling.
- Nothing predicts the size of a real cross coefficient. A light-travel-time offset of the Moon is about 0.7 arcseconds (coefficient near $10^{-5}$), below even the optimistic floor, and general relativity is expected to cancel most of it. That comparison is analyst context, not a paper prediction.
- Declared direction priors (0.7–11 arcseconds) are far looser than laser-ranging ephemerides. The headline “prior limited by the frame” points at the wrong prior.
- Ocean-loading priors look tighter than current models support, and the paper gives no source for them.
- The Stress recalibration only repairs the mismatch families the author chose to inject. Moon and Sun directions are crude surrogates. Station count, duration, noise, and priors all change together.

## Connections

- Another precision-gravity floor set by systematics, not by photon noise: [[big-g-bipm-torsion-balance-nist]]
- A different ground instrument separating a static signal from a wave: [[alfvenic-modulation-auroral-potential]]
- Islands shelf (geodesy). Not a modified-gravity result: the Halilsoy block does not enter the numbers. See [[modified-speculative-gravity]] only as the place speculative gravity claims are kept honest.

## Open questions

- On real superconducting-gravimeter residuals (IGETS or similar), do formal bars under-cover until each tidal constituent has its own lag?
- What physical misalignment, if any, should $\chi$ have once loading and Earth-orientation products replace the synthetic priors?

## Source

- `raw/analyses/2026-11-08_doi-10.3847-1538-4357-aeacd5_lunar-tidal-frame-degeneracy-sine-quadrature.md`
