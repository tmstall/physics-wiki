---
tags: [papers, dark-matter, axions, qcd, strong-cp, tutorial]
last_updated: 2026-12-22
status: tutorial-ingest
related_papers: [axion-detector-quantum-erasure, atlas-qcd-instanton-search, eta-prime-mesic-nucleus, lz-dm-eft-high-energy-recoil]
source_analysis: "raw/analyses/2026-12-02_deep-dive_dark-matter-axions.md"
---

# QCD Axion: Strong CP Problem to the Searches

**One-line summary:** A 2 Dec 2026 tutorial through Baudis’s dark-matter notes builds the QCD axion from the strong CP problem, then maps the three search strategies (haloscope, helioscope, light shining through a wall). It is a textbook deep dive, not a paper analysis, and it does not report a new detection.

## Key claims and results

- **Source:** User-led tutorial, 2 Dec 2026, through Laura Baudis, *Introduction to Dark Matter* (Springer Lecture Notes in Physics 1052, DOI 10.1007/978-3-032-28881-3), Ch. 4 §4.3 and the axion parts of Ch. 6. Dark-photon material in Ch. 6 was skipped. Other dark-matter candidates were left for a later dive.
- **Strong CP problem.** QCD allows a CP-odd angle $\bar\theta$. A nonzero value would give the neutron an electric dipole moment. The PSI nEDM result, $(0 \pm 1.1 \pm 0.2)\times 10^{-26}\,e\cdot\mathrm{cm}$, forces $\bar\theta$ below about $10^{-10}$. The angle is the sum of two unrelated pieces (the QCD vacuum angle and a quark-mass phase), so the cancellation looks accidental. A massless quark would have let a chiral rotation absorb the angle; lattice QCD rules that escape out.
- **Peccei–Quinn.** Promote the angle to a field by adding a new global chiral symmetry that breaks at a high scale $f_a$. QCD then supplies a potential whose minimum sits at $\bar\theta = 0$. Only QCD may break the shift symmetry: an explicit mass term would pull the resting point away from zero.
- **The axion.** The Goldstone boson of that broken symmetry. QCD’s pull makes it a *pseudo*-Goldstone with a small mass. Baudis’s rule of thumb is $m_a f_a \approx m_\pi f_\pi$, or $m_a \approx 5.7\,\mu\mathrm{eV}\times(10^{12}\,\mathrm{GeV}/f_a)$. One free parameter: mass and $f_a$ are locked.
- **Invisible axion.** The original weak-scale model died on rare kaon decays and red-giant cooling. Pushing $f_a$ far above the weak scale makes every coupling tiny. Benchmarks: KSVZ (extra heavy quark; no tree-level electron coupling) and DFSZ (second Higgs doublet; direct electron coupling). Classic window: $f_a \sim 10^9$–$10^{12}\,\mathrm{GeV}$, masses from a few meV down to a few µeV. Stellar and supernova cooling set the lower end of $f_a$; dark-matter overproduction sets the upper end.
- **Couplings.** Photons ($E\cdot B$, the usual experimental handle), electrons (axio-electric absorption), nucleons (spin, NMR-style). Photon energy equals the axion mass: $4\,\mu\mathrm{eV}$ is about $1\,\mathrm{GHz}$.
- **Dark matter by misalignment.** While the universe is hot the hinge is flat. After the QCD crossover the field rolls and oscillates. That coherent swing behaves like cold dark matter. Lighter axions store *more* relic density. If axions are all the dark matter and the initial tilt is typical, $m_a \approx 40\,\mu\mathrm{eV}$ ($\sim 10\,\mathrm{GHz}$). About $1\,\mu\mathrm{eV}$ is a robust lower limit from overproduction. A lucky small tilt moves the target, which is why searches scan a wide band.
- **ALPs.** Other broken global symmetries give similar particles that convert to photons in magnets. They do **not** solve the strong CP problem, and mass and $f_a$ become independent.
- **Three searches.** Haloscope: microwave cavity in a strong magnet, tuned to the halo line (ADMX: ~7.6 T, $Q\sim 90{,}000$, scans near $5\,\mu\mathrm{eV}$ reaching KSVZ/DFSZ there, no signal). Helioscope: magnet pointed at the Sun, convert solar axions to X-rays (CAST 2003–2021; BabyIAXO then IAXO). Light shining through a wall: laser → axion → wall → photon (ALPS II; rate scales as $(gBL)^4$, so it mainly probes ALPs).
- **XENON1T.** A 2020 2–3 keV excess could be read as solar axions or as tritium. XENONnT (2022) did not see it. The axion reading is excluded.

## Physical intuition

Picture a pendulum whose arm angle is $\bar\theta$. Two installers tilted the bracket independently, and the arm still points straight down to ten decimal places. Peccei–Quinn replaces the rigid bolt with a frictionless hinge. QCD’s instanton effects act like gravity and pull the arm down. The axion is the leftover swing. Dark-matter axions are that swing, frozen in as a coherent oscillation everywhere.

The picture breaks in several places, and the tutorial flags them. The “angle” is an internal setting at every point, not a direction in space. QCD’s pull switches on only after the universe cools through the QCD crossover. A real pendulum’s frequency goes as $1/\sqrt{L}$; the axion mass goes as $1/f_a$. The field loses amplitude because the universe expands, not because of friction. The “spring” in the analogy is the forbidden mass term, never Peccei–Quinn itself.

A cavity haloscope is a high-Q tank circuit next to a faint tone. Halo axions move at about $10^{-3}c$, so the line is narrow, about one part in a million. The signal is about $10^{-22}\,\mathrm{W}$, well below thermal noise even near 1 K. Scan speed grows as $B^4 V^2 Q / T_{\mathrm{noise}}^2$, which is why magnets, volume, and noise temperature dominate the design.

## Limitations and assumptions

- This page files a teaching dive, not a measurement. Numbers are Baudis’s, with outside notes reconciled against the book and marked in the source.
- The nEDM-to-$\bar\theta$ coefficient has theoretical spread (Baudis uses $\approx 5\times 10^{-16}\,\bar\theta\,e\cdot\mathrm{cm}$; other estimates $\approx 1.5\times 10^{-16}$). The $\sim 10^{-10}$ bound is robust either way.
- The $\eta'$ and the axion do **not** feel the same pull. The $\eta'$ mass tracks the pure-glue topological susceptibility; the axion mass tracks the full-QCD susceptibility, which light quarks suppress. Same anomaly, weaker grip on the axion.
- Nelson–Barr models are a competing strong-CP fix with no axion. They sit outside Baudis and stay a side topic.
- Peccei himself is quoted as saying no invisible-axion model is fully compelling, and nothing forces $f_a$ to the dark-matter value.
- Suggested concept stubs in the source (`strong-cp-problem`, `haloscope`, and the rest) were **not** created. One tutorial plus one existing detector paper is not yet a multi-paper concept hub.

## Connections

- Detector quantum optics: cavities erase nonclassical axion signatures, so classical-field forecasts are what the quantum theory predicts after coarse-graining: [[axion-detector-quantum-erasure]]
- Instantons as the topological engine behind both the $\eta'$ mass and the strong CP problem: [[atlas-qcd-instanton-search]], [[eta-prime-mesic-nucleus]]
- Other DM search channels: [[dark-matter-detection-channels]], [[lz-dm-eft-high-energy-recoil]]
- Synthesis home: [[dark-matter-detection-channels]]

## Open questions

- Standard Halo Model inputs (local density and velocity spread) that set haloscope signal size and linewidth.
- Closing the gap near $40\,\mu\mathrm{eV}$.
- Nelson–Barr as a written side page, if a second source arrives.
- The promised later dive on WIMPs, sterile neutrinos, dark photons, and the other candidates.

## Sources

- `raw/analyses/2026-12-02_deep-dive_dark-matter-axions.md`
