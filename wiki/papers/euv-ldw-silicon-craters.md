---
tags: [papers, euv, laser-machining, silicon, free-electron-laser, materials]
last_updated: 2026-12-22
status: analysis-ingest
related_papers: [narrowband-tunable-euv-soft-xray-harmonics, atomic-scale-double-slit-si, correlated-electrons-xray-hhg]
source_analysis: "raw/analyses/2026-12-06_doi-10.1038-s41598-026-74550-z_euv-ldw-silicon-craters.md"
---

# Single-Shot EUV Direct Writing of Silicon Craters

**One-line summary:** A SACLA free-electron-laser study (*Scientific Reports* 16:40335, 2026; DOI 10.1038/s41598-026-74550-z) fires single 30 fs, 13.5 nm pulses into silicon and finds micrometer craters that repeat well in depth; the authors’ molecular-dynamics model still underestimates depth by a factor of 2.5–3, and the “dose sets the size” rule sits awkwardly with the reported defocus tolerance. Lite-mode analysis; supplement not read.

## Key claims and results

- **Paper:** experimental proof-of-concept plus a supporting simulation. Single-group, single beamtime, one wafer, five craters per dose. The supplement (AFM extras, focal size versus defocus) was not retrieved.
- **Why EUV.** At 92 eV per photon, silicon absorbs 13.5 nm light one photon at a time, with almost no reflection. The energy lands over an attenuation depth of about 0.6 µm, and the photoelectrons travel only nanometers. That is a cleaner energy voxel than an infrared laser, which deposits energy by nonlinear, shot-to-shot absorption.
- **The shot.** Single 30 fs pulses at SACLA, focused smaller than a micrometer, at three absorbed doses (about 8, 5, and 2 eV/atom). Craters measured by AFM.
- **What the holes look like.** Highest dose: about 1.5 µm deep and wide, a broad bowl plus a narrow central spike. Middle dose: smooth bowls about 1 µm deep. Lowest dose: about 0.6 µm deep, jagged, double bottoms, leftover ridges. Every profile shows a rim of redeposited material.
- **Repeatability.** At fixed dose the in-focus craters vary by up to about a sixth of their size at the highest dose, close to the FEL’s 6–8% pulse-energy jitter. Depth is the robust quantity. Width is not: at the middle dose, Table 1 depths sit at 1.0–1.1 µm (about 6% spread) while one crater’s width drives a 36% spread. The text says the reverse.
- **Defocus.** Moving the sample 15 µm either side of focus does not visibly change the highest-dose crater. That is the manufacturing-relevant claim: wafer flatness and stage stability.
- **Simulation.** SURFwiX molecular dynamics, scaled 70-fold with energy per atom held fixed, about ten million atoms. Simulated depths about 0.47, 0.42, and 0.27 µm against measured 1.55, 1.06, and 0.6 µm. The model keeps the ordering (8 and 5 similar, 2 much smaller) and misses the size. The authors put the miss on classical silicon potentials and on physics the model leaves out (electron heat transport, surface charging).
- **A simpler depth estimate does better.** Remove silicon wherever the deposited energy exceeds the heat-to-melt budget (about 0.9–1 eV/atom). That crude rule lands within about 20% of the measured depths and still misses the width.

## Physical intuition

Think of a drill press with a very short bit. EUV dumps its energy in a thin skin, so the hole depth is set by how much energy arrived, not by how far heat wandered. Repeatability is what a machining primitive needs. The crater is a voxel.

The simulation miss is the more durable result. A melt-threshold cartoon gets the depth; a ten-million-atom classical model does not. That is a statement about interatomic potentials at extreme energy density, not a demonstration that EUV direct writing is ready.

The analogy breaks when you try to draw a line. Isolated holes on fresh spots are not a pattern. The next shot hits a rim of debris and a surface the previous shot already heated.

## Limitations and assumptions

- Lite-mode analysis. Headline numbers were spot-checked; the supplement was not read.
- **Defocus versus dose.** At 15 µm from focus the quoted spots are several times larger than in focus. Same pulse energy over a larger spot should drop the dose well below the lowest in-focus value, where craters were only about 0.6 µm deep. The paper still reports those defocused craters inside the in-focus range. Either the quoted defocused spots do not describe the energy that reaches the surface, or crater size is not set by dose alone. The “robust to defocus” headline rests on resolving that tension.
- Internal number mismatches: the closing summary says highest-dose craters are about 1.1 µm deep without a narrow dip, then says they have a dip reaching 1.5 µm. Table 1’s “Photon energy” column actually lists absorbed dose.
- Nothing below the surface was examined. No cross-section, no electron microscopy, no Raman or diffraction check for cracks or amorphized silicon.
- The “sub-micrometer machining” claim uses the lowest dose, which the paper itself excludes from Table 1 because those craters are too rough to measure. Quantified craters are about a micrometer or more across, two to four times the beam spot.
- Holes are not patterns. No overlapping shots, no written line or mask feature.
- Table-top and photomask vision is ahead of the evidence. Older large-geometry masks are already written maskless by mature laser and electron-beam tools; the paper does not compare cost, speed, or quality.
- Five craters per dose and one photon energy cannot establish a scaling law. They show that three doses give three sizes.

## Connections

- EUV source engineering, a different question (tunable harmonics, no machining): [[narrowband-tunable-euv-soft-xray-harmonics]]
- Silicon as a measurement platform, atomic scale rather than ablation: [[atomic-scale-double-slit-si]]
- Table-top XUV / HHG neighbors: [[correlated-electrons-xray-hhg]], [[xuv-stimulated-raman-phase-control-helium]]
- Ultrafast map: [[ultrafast-optics-and-solid-state-emitters]]
- No new concept page. EUV ablation stays on this page until a second paper shares the machining question.

## Open questions

- Do the unread supplement figures reconcile the defocused spot sizes with the dose rule?
- What does a cross-section show under a highest-dose crater: melt, cracks, or clean removal?
- Can overlapping shots write a line without the rim of one crater ruining the next?
- Does another facility, or a table-top high-harmonic source, reproduce the same crater sizes at the same absorbed dose?

## Sources

- `raw/analyses/2026-12-06_doi-10.1038-s41598-026-74550-z_euv-ldw-silicon-craters.md`
