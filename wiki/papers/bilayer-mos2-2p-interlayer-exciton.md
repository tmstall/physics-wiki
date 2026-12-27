---
tags: [papers, condensed-matter, tmd, excitons, mos2, spectroscopy]
last_updated: 2026-12-22
status: analysis-ingest
related_papers: [anyon-trions-twisted-mote2, tise2-core-level-cdw-excitons, snte-light-topological-inversion]
source_analysis: "raw/analyses/2026-12-09_doi-10.21203-rs.3.rs-6734783-v1_2p-interlayer-exciton-bilayer-mos2.md"
---

# Interlayer 2p Exciton in Bilayer MoS₂, Seen by Gate-Tuned Borrowing

**One-line summary:** An unreviewed Research Square preprint (DOI 10.21203/rs.3.rs-6734783/v1, posted 20 June 2025) reports the first one-photon reflectance sighting of a p-like interlayer exciton in naturally stacked bilayer MoS₂, identified most strongly by a g-factor whose sign is opposite to the s-like states. Adversarial posture: single group, three devices, no independent replication found at analysis.

## Key claims and results

- **Paper:** Cha, Xu, Ouyang, Yao, Paudel, Taniguchi, Watanabe, Joe, Chang, Gabor, and Lui. hBN-encapsulated 2H bilayer MoS₂, dual graphite gates, reflectance versus vertical field up to about 0.227 V/nm. Full paper plus supplement read. No peer-reviewed journal version confirmed at analysis.
- **The ladder.** Interlayer s-like rungs 1s through 4s are resolved. A screened-Coulomb calculation with fitted parameters reproduces spacings within a few meV. The interlayer 2s and 3s stay surprisingly bright (about 40% and 15% of their 1s), attributed to borrowing from the nearby intralayer B exciton. The 4s brightness is fit-dependent.
- **The new line.** A weak feature appears only between about 0.12 and 0.21 V/nm, 18 meV below the interlayer 2s and moving parallel to it. Extrapolated to zero field it would sit 56 meV above the interlayer 1s, where theory places the 2p. It is absent at zero field.
- **Why a p state is dark.** A photon creates the electron and hole at the same spot. A p-like envelope has a node there, so ordinary absorption misses it. Intensity borrowing is the workaround: slide the dark state toward a bright one until they mix.
- **The gate trick.** An interlayer exciton is a vertical dipole (about 0.60 e·nm). A vertical field shifts it linearly. The intralayer A 1s barely moves. The field can therefore drag the interlayer 2p across the bright A 1s.
- **Symmetry filter.** Only the spin-down 2p-plus shares rotation label and spin with the spin-down A 1s, and positive field pushes that branch toward the A 1s. The spin-up partner moves the wrong way and never meets it.
- **Magnetic fingerprint.** Measured g-factor near −10.7, opposite in sign to the interlayer s states (about +7). Going from s to p flips which circular polarization reaches which valley, and the orbital motion adds roughly two units. The sign flip is the decisive test. Measured magnitudes run smaller than the band model (interlayer s states by about a third).
- **Coupling.** The supplement traces mixing to conduction electrons that cannot hop between layers exactly at the K corner but can just away from it. In a layer-labelled basis that off-corner mixing appears as a coupling of about 4.5 meV. The analysis reads this as a new *consequence* of known band physics, not a new interaction.
- **Phonon replica excluded.** The MoS₂ two-phonon 2LA band sits near 56–57 meV, the same as the 1s→2p gap. A replica would exist at zero field and inherit the 1s g-factor. The line does neither.

## Physical intuition

A p orbital is a spinning doughnut with a hole at the center. Light creates the exciton at that center, so the doughnut stays invisible. Bring a bright s exciton close in energy and the two mix, like a weak overtone borrowing intensity from a strong infrared fundamental. The gate is the dial that slides the doughnut onto the bright line.

The magnetic sign is the checksum. An s-like and a p-like interlayer exciton contain the same electron and hole, but the p state’s extra orbital motion flips the circular-polarization assignment. A phonon replica of the 1s cannot fake that flip.

The “new coupling mechanism” language is basis bookkeeping. Away from K the electron already lives in both layers. Relabelling those mixed states by a home layer creates an off-diagonal term. The physics is real; calling it a separate interaction is a choice of description.

## Limitations and assumptions

- Unreviewed preprint, one group, three devices from the same lab. The group’s later WSe₂ work is method convergence, not independent replication.
- The 2p is seen only in a narrow field window. Its zero-field energy is an extrapolation, never a measurement.
- The anticrossing sits at the top of the field range (crossing near 0.21 V/nm, maximum field 0.227 V/nm). The upper branch above about 0.19 V/nm is labelled the post-anticrossing 2p in one figure and the spin-up A 1s in another. The paper’s simulation puts three lines where the data show two. The 2p identification survives on the lower-field line and its g-factor; the anticrossing should not be counted as independent evidence.
- The spin-splitting map’s energy axis appears offset by about 17 meV relative to Figure 2a.
- The theory is partly fitted to these same spectra (dielectric constant, screening lengths, a band-curvature factor, linewidths, one defect-assisted coupling). The calculated couplings are the genuinely predictive part.
- The supplement quotes a calculated 56.8 meV 2p spacing; that number matches the 2p-minus, while the assigned 2p-plus comes out at 60.4 meV. The honest comparison may be a 4 meV gap, not sub-meV agreement.
- Minor slips: “2.043 ± 1.0 meV” should be eV; main text says 20 states, supplement says 24.

## Connections

- TMD optical spectroscopy neighbor, different question (fractional charges in twisted MoTe₂): [[anyon-trions-twisted-mote2]]
- Transient exciton / CDW probes: [[tise2-core-level-cdw-excitons]]
- Light-induced band inversion in a TMD: [[snte-light-topological-inversion]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]] as a TMD exciton neighbor, not a fractionalization result
- Teaching map of excitons, phonons, and virtual particles: [[excitons-phonons-virtual-particles]]
- Nanocavity exciton-polariton switch in a gated monolayer: [[nanocavity-exciton-polaritons]]
- No new concept page. Interlayer p excitons stay on this page until a second paper shares the question.

## Open questions

- Does a direct infrared or two-photon 1s→2p measurement find the gap near 56–60 meV?
- Does reversing the field brighten the layer- and spin-swapped partner in the predicted circular polarization?
- Can a device driven well past 0.21 V/nm separate the 2p continuation from the spin-up A 1s?
- Does the same scheme work in 2H MoSe₂ and WSe₂ bilayers?

## Sources

- `raw/analyses/2026-12-09_doi-10.21203-rs.3.rs-6734783-v1_2p-interlayer-exciton-bilayer-mos2.md`
