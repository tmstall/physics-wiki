---
tags: [papers, strong-field, tunneling, attosecond, amo]
last_updated: 2026-12-25
status: analysis-ingest
related_papers: [correlated-electrons-xray-hhg, attosecond-stm-lightwave]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.1103-PhysRevLett.134.213201_under-the-barrier-electron-dynamics.md"
---

# Unveiling Under-the-Barrier Electron Dynamics in Strong Field Tunneling

**One-line summary:** Khurelbaatar et al. (*Phys. Rev. Lett.* 134, 213201, 2025; DOI 10.1103/PhysRevLett.134.213201; no arXiv found) combine xenon and krypton photoelectron spectra with a Coulomb-corrected model and argue that an electron can recollide with the ion while still under the tunneling barrier, feeding Freeman resonances. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** theory plus velocity-map imaging. Legacy import; spot-checked. Supplement unread. Several intensity scalings stay unverified.
- **The regime.** 800 nm, 30 fs pulses. Xenon at 10–70 TW/cm²; krypton up to 90 TW/cm². Keldysh parameter $\gamma$ of about 1 or more, where the laser’s oscillation matters during tunneling.
- **Under-the-barrier recollision.** The electron tunnels partway, reflects at the far side of the barrier, returns, and recollides with the core, exciting a Rydberg state. That happens during tunneling, not as a separate multiphoton step before escape. The model is a 3D Coulomb-corrected strong-field approximation whose recollision path has four steps.
- **Spectra.** Above-threshold ionization peaks sit at $\varepsilon = n\omega - (I_p + U_p)$. High-order Freeman resonances dominate at high photoelectron energies and appear as nearly horizontal bands, reaching about $8 U_p$. The $2 U_p$ cutoff is the textbook classical limit for direct ATI.
- **Yield.** Freeman-resonance yield flattens with intensity near $\gamma \sim 1$. The paper compares the direct path with 7th-order perturbation theory, about $I^7$. The $I^{-3/2}$ recollision factor and the $I^{n-3/2}$ scaling stay unverified.
- **States.** For xenon, 5d and 6p contribute most at the photoelectron energies examined, around 8 to 9 eV. TDSE simulations reproduce the measured structures.

## Physical intuition

Textbook tunneling treats the barrier as a black box: the electron is in, then out. This paper opens the box. While the electron is still classically forbidden, the oscillating field can bounce it back onto the ion and park it in a Rydberg orbit. The later escape then carries that resonance as a sharp spectral line.

## Limitations and assumptions

- Legacy analysis, spot-checked. Supplement unread.
- Unverified: $I^{n-3/2}$ and $I^{-3/2}$ scalings; the SAE remark.
- One group’s xenon and krypton data.

## Connections

- Correlated two-electron HHG, a different strong-field recollision story: [[correlated-electrons-xray-hhg]]
- Attosecond lightwave STM, a different ultrafast electron probe: [[attosecond-stm-lightwave]]
- Ultrafast map: [[ultrafast-optics-and-solid-state-emitters]]
- No new concept page.

## Open questions

- Does a second laboratory see the same flat Freeman-resonance yield in xenon?
- Can a coincidence measurement catch the under-barrier recollision more directly than the spectral fingerprint?

## Sources

- `raw/analyses/g_2025-09-15_doi-10.1103-PhysRevLett.134.213201_under-the-barrier-electron-dynamics.md` — legacy AI analysis, corrected and spot-checked
