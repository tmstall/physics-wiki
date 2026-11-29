---
tags: [papers, cgc, gluons, bcfw, heavy-ion, qcd]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [alice-jpsi-gluon-saturation, cms-jet-diffusion-wake, yang-mills-existence-mass-gap, parton-jets]
source_analysis: "raw/analyses/2026-11-08_doi-10.1007-jhep08-2026-106_gluon-production-cgc-bcfw.md"
---

# Gluon Production in the CGC without a Bulk Gauge

**One-line summary:** Gelis re-derives the known dilute–dense gluon-production amplitude with off-shell BCFW recursion; source-color precession becomes one class of poles, and the method is shown only at an order that was already tractable. *JHEP* 08 (2026) 106.

## Key claims and results

- **Paper:** François Gelis. *JHEP* **08** (2026) 106. DOI [10.1007/JHEP08(2026)106](https://doi.org/10.1007/JHEP08(2026)106). arXiv:2605.02299. Open access.
- Leading-order gluon production in the color-glass condensate comes from classical Yang–Mills with a shockwave color source. The field depends on the gauge. The gluon count does not. Earlier derivations spend their effort on pieces that cancel.
- This paper builds the same tree amplitude from smaller on-shell amplitudes. Off-shell source momenta are a light-like direction plus two transverse coordinates that do not depend on the reference spinor. A shift along the nucleus direction hides nucleus-side charge precession. Proton-side precession survives as eikonal-propagator poles. The result is the Lipatov vertex of the nucleus’s total transverse momentum, times a Wilson line, matching three older gauges. Only the initial-time gauge is fixed.
- One proton kick, any number of nucleus kicks, infinitely thin sources. The author says the final results are not new. Next order in the proton’s charge, and finite nucleus thickness, are named and not computed. No timing benchmark. The analysis confirmed the algebra that turns the recursion output into the Wilson line and the color-basis reduction.

## Physical intuition

A dense nucleus at collider energy is a flattened sheet of color charge. Solving for the gluon field is like computing in a coordinate system you chose, then throwing away everything that depended on the choice. BCFW never builds those pieces. It only adds the ways an amplitude can split into two smaller physical amplitudes. The CGC’s extra graphs, which keep the color charge’s rotation gauge invariant, collapse into one residue. That is bookkeeping, not a new cross section.

## Limitations and assumptions

- Reproduces a known answer in the easy regime. Whether it wins at the next order, where light-cone gauge is no longer simple, is open.
- Falloff under a large deformation is proved for one shift class and argued for the production shifts.
- The last longitudinal integral and the mixed-direction color relations are asserted by analogy with the scattering case.
- Gauge invariance is assembled from Ward identities and invariant sub-amplitudes, not derived as an independent theorem.

## Deep-dive clarifications

The 2026-11-08 appendix explains the method. It does not add a cross section.

- **BCFW is a dial and a partial-fraction rebuild.** Add a complex number to two momenta and subtract it so momentum is still conserved. The physical answer is the dial at zero. The amplitude blows up at a few settings of that dial, and those blowups rebuild the answer, the way a transfer function is rebuilt from its poles. This is valid only if the amplitude dies off when the dial is turned far. If it does not, a piece is missed. That missing piece is a boundary term, and proving the falloff for these shifts is the Appendix C issue.
- **Each blowup is two smaller physical amplitudes.** At the blowup an internal line is a real particle, so the process splits into “make it” times “it does the rest.” The pieces are whole amplitudes. They are not gauge-dependent diagram fragments that have to cancel at the end.
- **The transverse-coordinate trick keeps nucleus gluons legal under the dial.** A nucleus gluon is off-shell and must stay pointed along the source. The paper writes its momentum as a piece along that direction plus two transverse numbers, the sideways kick in its two helicity components. Those two numbers do not depend on the helper reference vector. The “stay attached to the source” rule then cannot be broken by the shift, and you can see which propagators a given shift can move.
- **Two new poles come with the nucleus.** One: the nucleus’s gluon, normally just a push from the source, becomes a real on-shell gluon. Nucleus amplitudes then factor into ordinary amplitudes that are already known. That is the bootstrap in §5. Two: a pole in the fast source line’s eikonal propagator splits that line into “before the kink” and “after the kink” (§7). Which two legs carry the dial decides which of these poles show up.

## Connections

- Saturation evidence in data, not this amplitude: [[alice-jpsi-gluon-saturation]]
- Where the produced gluon’s momentum ends up in the medium: [[cms-jet-diffusion-wake]], [[parton-jets]]
- Existence of the theory being calculated, a different question: [[yang-mills-existence-mass-gap]]
- Synthesis: [[nuclear-dense-matter-precision]]

## Open questions

- Does the recursion produce a two-kick dilute–dense amplitude that matches a classical lattice Yang–Mills solve?

## Source

- `raw/analyses/2026-11-08_doi-10.1007-jhep08-2026-106_gluon-production-cgc-bcfw.md` (re-sourced 2026-11-28; file now includes the 2026-11-08 deep-dive appendix)
