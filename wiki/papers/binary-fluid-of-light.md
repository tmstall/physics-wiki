---
tags: [papers, fluids-of-light, polaritons, nonlinear-optics, superfluid]
last_updated: 2026-12-25
status: analysis-ingest
related_papers: [photonic-supersolid, nanocavity-exciton-polaritons]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.1103-s58b-3mmx_binary-fluid-of-light.md"
---

# Spin and Density Modes in a Binary Fluid of Light

**One-line summary:** Piekarski et al. (*Phys. Rev. Lett.*, 2025; DOI 10.1103/s58b-3mmx; arXiv:2412.08718) send two circular polarizations through hot rubidium vapor and measure spin and density sound modes of a binary fluid of light. At high power the branches cross because the optical nonlinearity saturates. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** paraxial light-fluid experiment. Legacy import; spot-checked against an arXiv digest. The DOI in the original chat request belonged to a different paper; the frontmatter DOI is the right one.
- **The mixture.** A 795 nm laser (rubidium D1) through a 5 cm cell. The two circular polarizations $\sigma^+$ and $\sigma^-$ act as two superfluids. Propagation distance plays the role of time.
- **Interactions.** Circular light gives $n_2 = -3.9 \pm 0.3 \times 10^{-7}$ cm²/W; linear light gives $-2.8 \pm 0.2 \times 10^{-7}$ cm²/W. That yields $g_{12}/g \approx 0.41 \pm 0.14$, a miscible mixture.
- **Modes.** Density modes: both polarizations oscillate together, $c_d^2 = (gn/m)(1 + g_{12}/g)$. Spin modes: they oscillate against each other, $c_s^2 = (gn/m)(1 - g_{12}/g)$. Bragg-like spectroscopy reads the dispersions.
- **Saturation.** At high intensity the vapor’s nonlinearity saturates, $\chi = \chi_0/(1 + I/I_{\mathrm{sat}})$. Saturation weakens the density response twice as strongly (squared) as the spin response, so the spin branch can become faster. High power here means 900 mW; the low-power run was 20 mW. Detunings: $-2.2$, $-1.8$, and $-2$ GHz.
- **Outlook named by the paper.** Spin superfluidity, the Andreev–Bashkin effect, analog gravity, and the immiscible phase. Atomic gases can also tune interactions with Feshbach resonances; the new optical handle here is saturation.

## Physical intuition

Two polarizations in a nonlinear vapor behave like two mixed superfluids. Squeeze both together and you launch a density sound wave. Push one up while the other goes down and you launch a spin wave. Turn the power up until the atoms cannot respond any harder, and the density wave slows more than the spin wave, so the two speeds cross.

## Limitations and assumptions

- Legacy analysis, spot-checked. Three chat versions were kept and corrected in the source.
- Classical nonlinear optics mapped onto a fluid; not a photon Bose–Einstein condensate.

## Connections

- Polariton supersolid, a different collective light–matter state: [[photonic-supersolid]]
- Nanocavity exciton-polariton switch, a different polariton device: [[nanocavity-exciton-polaritons]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]]
- No new concept page.

## Open questions

- Can the same platform reach the immiscible phase the paper names?
- Does saturation-driven branch crossing survive a second vapor or a different detuning?

## Sources

- `raw/analyses/g_2025-09-15_doi-10.1103-s58b-3mmx_binary-fluid-of-light.md` — legacy AI analysis, corrected and spot-checked
