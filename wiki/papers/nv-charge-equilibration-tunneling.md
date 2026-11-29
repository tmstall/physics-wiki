---
tags: [papers, diamond, nv-center, charge-state, tunneling, quantum-sensing]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [snv-super-coherent-excitation, siv-hydrostatic-strain-symmetry, color-centers]
source_analysis: "raw/analyses/2026-11-19_doi-10.1103-l3yf-k48t_nv-charge-equilibration-tunneling.md"
---

# An Ionized NV Center Gets Its Electron Back by Tunneling

**One-line summary:** In bulk diamond the extra electron on NV$^-$ returns from a nearby nitrogen by temperature-flat multiphonon tunneling; distance sets an exponential clock from nanoseconds to hours, but the absolute times are a two-parameter fit to two ensemble curves. Alkauskas et al., *Phys. Rev. Lett.* (2026).

## Key claims and results

- **Paper:** A. Alkauskas, C. G. Van de Walle, L. Razinkovas, and R. Ulbricht, *Phys. Rev. Lett.* **137**, 136401 (22 Sep 2026). DOI [10.1103/l3yf-k48t](https://doi.org/10.1103/l3yf-k48t). Open access. Main text and the 12-page supplement were read. Journal figures could not be embedded in the analysis; they were viewed on the APS site.
- NV$^-$ sits about 2.7 eV below the conduction band. Substitutional nitrogen sits about 1.7 eV below it. Moving the electron from neutral nitrogen to neutral NV releases about 1 eV, with no photon. The conduction-band route is shut: nitrogen holds its electron too deeply for thermal release to matter.
- The rate is a golden-rule product. Distance enters only through the electronic coupling. Temperature enters only through the vibrational factor that says how willingly the lattice swallows 1 eV. Density-functional curves for nitrogen’s broken-bond motion (strongly anharmonic) give a vibrational factor of about 1.19 per eV at 0 K and 1.16 per eV at 300 K, a change under 3%. The 1 eV release sits near the peak of that curve — the solid-state version of Marcus’s activationless point. A path through NV’s metastable singlet is about 50 times weaker.
- At long range the coupling is set by the more weakly bound electron (nitrogen). The rate falls by about a factor of $e$ every 1.25 Å at the fitted decay constants. The ensemble average assumes each ionized NV recovers from its nearest neutral nitrogen.
- Experiment: a 200 ms train of 620 nm femtosecond pulses ionizes NV$^-$ (two-photon). A weak 589 nm probe, absorbed only by NV$^-$, watches transmission relax for up to 10 s. The 180 ppm sample recovers roughly ten times faster than the 10 ppm sample. Curves at 10 K and 290 K overlie. A fuller temperature series in the supplement shows no trend.
- One fit to both 10 K curves, with diamond’s average conduction-band mass held fixed, gives wavefunction decay rates 0.40 per Å (nitrogen) and 0.89 per Å (NV), against effective-mass estimates 0.51 and 0.64. The model then says: nanoseconds inside about 20 Å, about a second near 40 Å, an hour or more beyond about 52 Å. At 1 ppm, only about 11% of ionized NV centers recover within an hour. A recomputation with the published parameters reproduces the quoted lifetimes and the recovery fractions (about 49% still ionized at 10 ppm after 10 s; about 90% at 1 ppm after an hour).

## Physical intuition

Charge recovery is not a thermal hop into a shared bus (the conduction band) and back down. It is a private tunnel from the nearest nitrogen, and the lattice soaks up the 1 eV as that nitrogen’s broken bond re-forms. Because the energy lands on the peak of the vibrational response, warming the crystal barely changes the rate. The clock is geometry.

Random donors turn one exponential into a fast drop plus a long tail. Close pairs finish in nanoseconds and never accumulate during a 200 ms pump. Distant pairs sit neutral for seconds to hours. One crystal therefore holds every timescale at once. NV charge stability in bulk is a nitrogen-spacing problem.

## Limitations and assumptions

- The lifetime-versus-distance curve is a model output, not a measured pair at a known separation. Both data and model are normalized (pre-pump = 1, 9 s = 0), so the fit compares shapes.
- Temperature flatness rules out thermally activated return. It does not by itself prove tunneling. The positive evidence is the concentration trend plus the shared two-parameter curve.
- Only two samples, and they differ in growth (CVD vs HPHT), strain, and other defects, not only in nitrogen. A 10% shift in the nitrogen decay rate moves the lifetime at 40 Å by a factor of about 20. The “hours at 1 ppm” line is an extrapolation.
- The supplement’s 10 ppm sample has about 4.5 ppm of NV centers, about 3 ppm of them negative, which implies roughly a third of the nitrogen is positive in equilibrium. That strains the assumption that nearly all nitrogen is neutral, and therefore strains the nearest-neutral-donor distances used in the fit. The authors argue the pump scrambles local charge. That rescue is not quantified.
- Charge hopping among nitrogen sites is ignored (named as future work). Shallow NV centers used for sensing can break the 1 eV match by band bending. NV’s own vibrations are neglected (relaxation factor about 1.3, versus nitrogen’s about 14).
- The point-well model of the coupling ignores atomic structure. The authors call the fitted decay rates a rough estimate.

## Connections

- How you drive and strain other diamond defects, not how NV$^-$ recharges: [[snv-super-coherent-excitation]], [[siv-hydrostatic-strain-symmetry]]
- Concept hub: [[color-centers]]
- Synthesis: [[ultrafast-optics-and-solid-state-emitters]] (Thread B — charge clock, not an optical drive)

## Open questions

- Does one growth method, stepped from about 1 to 200 ppm nitrogen, keep the same two decay rates?
- Do single NV centers with a magnetically measured nitrogen neighbor follow roughly one factor of $e$ per extra ångström?
- Where the energy match fails (surfaces, SiC divacancies), does temperature dependence come back?

## Source

- `raw/analyses/2026-11-19_doi-10.1103-l3yf-k48t_nv-charge-equilibration-tunneling.md`
