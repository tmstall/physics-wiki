---
tags: [papers, astronomy, instrumentation, hwo, mission-concept, islands]
last_updated: 2026-12-22
status: analysis-ingest
related_papers: [life2-telescope-array-biosignatures]
source_analysis: "raw/analyses/2026-12-06_arxiv-2610.29957_hwo-high-resolution-imager-design.md"
---

# HWO High Resolution Imager: Two Mirrors, Then a Split

**One-line summary:** A UK-led design study (arXiv:2610.29957, unrefereed preprint) re-derives the Habitable Worlds Observatory High Resolution Imager and lands on two mirrors before a dichroic split, versus four in NASA’s EAC-1 sketch; the architecture is credible, while the quoted 9.35 mas pixel and the APD-radiator story do not survive a check of the paper’s own numbers.

## Key claims and results

- **Paper:** UK-led concurrent-design study, arXiv:2610.29957v1, 17 pages, submitted to a RASTI special issue. Unrefereed preprint. Full PDF read, including tables.
- **Why HRI is on the critical path.** HWO’s headline job is coronagraphy of Earth-like planets. HRI carries most of the general-purpose load: 33 of 76 science investigations need it. It also supplies fine guidance, wavefront sensing, and pupil imaging. Without it the telescope cannot point or align. The astrometric channel is a separate French effort and is only touched on here.
- **Architecture.** Short common path, filters at an intermediate pupil, dichroic split into ultraviolet–visible and near-infrared arms. That skeleton matches LUVOIR’s High Definition Imager. Two independent routes landing on the same layout is the authors’ evidence that the requirements nearly force it.
- **Two mirrors before the split.** A flat fold plus a nearly spherical collimator, versus four mirrors in NASA’s EAC-1 baseline. The split sits in a collimated beam so the tilted dichroic adds no astigmatism to the transmitted infrared. Collimation is deliberately imperfect; residual aberrations are pushed into the four freeforms of each arm.
- **One wheel as an architecture switch.** A six-position pupil wheel chooses dual-band, single-band, flat-field, and pupil-imaging modes. Pupil imaging was added during the study, feeding JWST micrometeoroid lessons forward.
- **Detectors.** Visible: CMOS. Infrared: the <2.5 electron read-noise target in 20 s is missed by conventional H4RG readout (~7.5 electrons, or ~5 with doubled outputs). Avalanche-photodiode arrays at 75 K reach under 2 electrons with one pair of reads. The paper calls APDs “the only route we found.” APDs need ~75 K rather than ~90 K, which feeds the radiator budget.
- **Readout modes.** Full frame at 1 Hz, 800 rows at 10 Hz, and 8 rows at 1 kHz all sit near 65–67 million pixels per second per sensor: one bandwidth curve, three orders of magnitude in cadence.
- **Budgets.** Mass table sums to 284.7 kg (37% margin against 450 kg). Imager power sums to 161.5 W at 75% supply efficiency (12% margin against 183 W). Radiator total 4.28 m². The power margin is the tight one.
- **Image quality.** Diffraction-limited in the infrared and nearly so in the visible *at the five optimization points*. Extra field points show the freeforms overfit. Closing the gap may need one or two more surfaces. The authors call this the principal open item.

## Physical intuition

A flagship camera is flowed down from science cases, not invented. Simultaneity of ultraviolet and infrared forces a split. Throughput and stability argue for a short shared path. The interesting content is the map of who pays for what: a read-noise target ends up as radiator area; a sharpness target ends up as extra mirrors; a coating-phase error on a steep freeform could masquerade as segment misalignment in wavefront sensing.

“Two mirrors instead of four” is a real but modest design improvement. Some of the saved complexity has moved downstream into the freeforms whose overfitting is the open problem.

An APD is a source-end preamp: gain before the noisy amplifier, so one read pair can beat twenty up-the-ramp reads. Gain also multiplies dark current, which is why the operating point drops from ~90 K to ~75 K.

## Limitations and assumptions

- Single team, no independent ray-trace or thermal re-run. Convergence with LUVOIR supports the layout, not the numbers.
- **Pixel scale.** The quoted 9.35 mas pixel contradicts the 3-arcminute field over 24,576 pixels, Table 3’s mode sizes, and two-pixel sampling at 420 nm on a 6 m aperture, all of which imply about 7.3 mas. At 9.35 mas the mosaic would span about 3.8 by 2.6 arcminutes and would undersample the 420 nm target. The 9.35 figure appears three times, so it looks stale rather than a typo.
- **Radiators.** Using the paper’s own sizing recipe, the 150 K readout chips need about 0.05–0.07 m² and the 75 K detectors about 0.4–0.8 m². The figure’s 1.13 m² and 0.06 m² look swapped. A first-order trade then gives APDs comparable or *less* infrared radiator than H4RGs, not “marginally larger.” This does not break the instrument; all cases still fit 4.28 m². It does undercut the flagship coupling example. Caveat: the analysis cannot see the conductance network or radiator temperatures.
- Table 6’s astrometry total is internally inconsistent (closer to 369 W at supply input than the printed 328 W). UVIS detector temperature is 220 K in Table 4 and 173 K in the thermal block diagram.
- Mass and power compliance figures exclude harness, radiator supports, bipods, the spacecraft interface, and the astrometric channel.
- Large-format APDs at 4k×4k with very low dark current at 75 K are less mature than H4RGs.
- The coating-phase-as-false-piston concern is flagged and not yet bounded.

## Connections

- Other space-telescope concept, different architecture (distributed 1 m array, photon collecting power rather than a single flagship imager): [[life2-telescope-array-biosignatures]]
- Islands shelf: Instrumentation / mission concepts. One HWO paper plus Life 2.0 is not yet a graduated instrumentation section.
- Teaching primer on Rubin survey optics and the JWST MIRI cooler: [[rubin-optics-jwst-cryocoolers]]
- No new concept page.

## Open questions

- Do one or two extra surfaces restore diffraction-limited performance across the full field without breaking throughput?
- Is coating-induced differential segment piston at 12° incidence small enough for the wavefront-sensing budget?
- Which pixel scale is intended, 9.35 mas or ~7.3 mas?
- Do the infrared radiator panels stay swapped after a published temperature table?

## Sources

- `raw/analyses/2026-12-06_arxiv-2610.29957_hwo-high-resolution-imager-design.md`
