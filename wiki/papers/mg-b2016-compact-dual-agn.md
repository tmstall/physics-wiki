---
tags: [papers, agn, dual-agn, gravitational-lensing, x-ray, high-redshift]
last_updated: 2026-12-22
status: analysis-ingest
related_papers: [dual-agn-green-pea, high-z-quasar-pair-merger, muse-desi-lens-confirmation, mrk501-double-jet-smbbh]
source_analysis: "raw/analyses/2026-12-10_doi-10.3847-1538-4357-aeaed4-2041-8213-aec41d_part1of1_mg-b2016-112-compact-dual-agn.md"
---

# Compact Dual AGN in the Lensed Radio Source MG B2016+112

**One-line summary:** Two same-day papers (ApJ 1013:132, DOI 10.3847/1538-4357/aeaed4; ApJL 1013:L8, DOI 10.3847/2041-8213/aec41d) argue that the z = 3.273 lens MG B2016+112 holds two buried AGN 175 pc apart. The dual-AGN reading is supported at about 3σ, while the first mass and feeding-rate numbers are internally inconsistent and currently predict either a near-equal pair or a 1-to-18 pair depending on the recipe.

## Key claims and results

- **Two papers, one object.** Paper X (Schwartz, Sisk-Reynés, Barnacka) is a deep Chandra spectral confirmation. Paper M (Huyan et al., overlapping authors) is archival MUSE characterization plus first mass estimates. Combined analysis. Both PDFs read in full.
- **The geometry.** A foreground elliptical at z ≈ 1, helped by a satellite, lenses the radio source into images A, B, and C. The 2019 lens model puts two sources 175 pc apart: source 1 on the caustic, magnified about 350 times into image C; source 2 just outside, magnified about twice into A and B. The rival reading was a single AGN whose jet knot got blown up into a fake second nucleus.
- **Paper X.** 175,000 s of Chandra data, enough to fit each source separately. Source 1 needs a thick absorbing column, at least 4 × 10²² atoms per square centimetre at 3σ (likelihood test about 3.2σ). That is typical of a buried nucleus and atypical of a jet knot. Source 2 may or may not be absorbed. The paper’s “definitive” / “unambiguously” wording oversells a 3σ result.
- **Paper M.** Helium II to carbon III] ratios match in A and B, as they must for one source, and differ in C. That is a built-in lensing control: gravity bends all wavelengths equally, so two images of one source must agree on any ratio. The table publishes no uncertainties, so the quoted significance cannot be redone from the paper. The MUSE data also cannot separate “different black hole” from “different part of one narrow-line region.”
- **Masses and feeding rates.** Paper M estimates a few million solar masses from the carbon IV line. The analysis finds the mass table and the feeding-rate table use inconsistent recipes (magnified luminosities minus one standard deviation versus magnification-corrected central masses). Done consistently, source 1 looks about 18 times lighter than source 2, which undercuts the “relatively high mass ratio / major merger” remark. The feeding-rate contrast (source 2 near its Eddington limit, source 1 far below) survives.
- **Carbon IV caveat.** The broad carbon IV component is about 1,400 km/s, narrower than typical broad lines. Both sources are type 2. Carbon IV masses are biased by outflows. Paper M itself labels the masses as limits.

## Physical intuition

A lens near a fold is a zoom lens with a spatially varying magnification. A few parsecs of source get smeared across a large patch of sky, so a jet knot can look as bright as a nucleus. Positions cannot settle the question. Absorption can: a nucleus sits behind a torus that eats soft X-rays; a knot sits in thin host gas and should not.

The lens is also a control experiment. Images A and B are two copies of the same source, so any line ratio must match. Image C’s departure from that match is the optical evidence for a second engine.

The masses are a different claim. Single-epoch virial masses need the *intrinsic* luminosity. A 350-times magnification, or a gas column that dims the source, changes what you measure without changing the real radius. That is why the existence of the pair is better supported than its mass ratio.

## Limitations and assumptions

- One lens model (2019) sets the 175 pc separation and the 350-times and 2-times magnifications. Both papers share authors. Independent data, not independent groups.
- Image C’s 350-times magnification is an average over a patch where magnification changes rapidly. Optical and X-ray emitting regions need not sit where the radio core does.
- Merger gas could absorb a jet knot too. Shared central gas in a gas-rich merger can reach about 10²³ atoms per square centimetre on 100-parsec scales. Other clues still favour two nuclei: the 2019 flat-spectrum radio cores, their perpendicular motions, and the line ratio. Neither paper discusses the shared-absorber alternative.
- Source 2’s X-ray luminosity used in Paper M looks about ten times too low relative to Paper X, which undercuts the stated optical–X-ray consistency check. The direction is robust; the exact factor is an estimate.
- 3σ spectral evidence that agrees with prior radio and 2021 X-ray positions is strong evidence, not proof.

## Connections

- Concepts: [[dual-agn]], [[strong-gravitational-lensing]], [[supermassive-black-hole-binaries]], [[dynamical-friction]]
- Other confirmed duals: [[dual-agn-green-pea]] (local Green Pea, 8.4 kpc), [[high-z-quasar-pair-merger]] (z = 5.7, kiloparsec-scale hosts)
- Lens confirmation factory, different science: [[muse-desi-lens-confirmation]]
- Synthesis: [[black-hole-feedback-and-changing-look-agn]]
- No new concept page.

## Open questions

- Do near-infrared hydrogen lines (Hα near 2.8 µm, Hβ near 2.1 µm) show distinct ratios and widths for C versus A and B, and which mass recipe do they support?
- Does an independent lens model recover the same source assignment and magnifications?
- Does source 1 flicker on month timescales, as a nucleus can and a kiloparsec-scale knot should not?
- Can a joint radio–optical–X-ray reconstruction place source 1 at the same spot in all three bands?

## Sources

- `raw/analyses/2026-12-10_doi-10.3847-1538-4357-aeaed4-2041-8213-aec41d_part1of1_mg-b2016-112-compact-dual-agn.md`
