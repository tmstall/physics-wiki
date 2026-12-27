---
tags: [papers, condensed-matter, non-hermitian, skin-effect, theory]
last_updated: 2026-12-26
status: analysis-ingest
related_papers: [photonic-momentum-space-topology, non-equilibrium-topological-order]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.1103-cwwd-bclc_algebraic-non-hermitian-skin-effect.md"
---

# Algebraic Non-Hermitian Skin Effect in Two or More Dimensions

**One-line summary:** Zhang, Shu, and Sun (*Phys. Rev. X* 15, 031039, 2025; DOI 10.1103/cwwd-bclc; arXiv:2406.06682) show that edge pile-up in two or more dimensions can fade as a power law. This is theory and simulation, no experiment. Reciprocity guarantees the power law for nearly every state but is not required. Appendix proofs were not checked.

## Key claims and results

- **Paper:** theory and simulation. Legacy AI analysis, rewritten from the arXiv text (2026-12-26); journal version not compared. The rewrite read the main text in full. Appendix proofs were not checked.
- **The effect.** In one dimension the non-Hermitian skin effect piles nearly every state at one end and fades exponentially. In two or more dimensions the pile-up can fade much more slowly, as a power law, so the edge is felt far into the interior.
- **Generalized Fermi surface.** In two dimensions and above, a state at a given energy can be made of a continuous family of waves with different fading lengths. The authors call that family the generalized Fermi surface.
- **Where the power law comes from.** If the family includes some waves that do not fade at all, the total is a sum of exponentials whose fading rates run down to zero. That sum falls as a power law. In their two-dimensional example the density in each layer falls as one over the distance from the edge.
- **Two conditions.** The family must be continuous, which requires at least two dimensions, and it must include non-fading waves. Reciprocity guarantees the power law for nearly every state but is not required. The paper gives a non-reciprocal example that also shows the power law.
- **Shape matters.** Roll the sheet into a cylinder, open in one direction only, and the fading goes back to exponential. The power law needs open edges all round.
- **Checks.** Wave patterns built with the method match direct numerical solutions for a two-dimensional lattice and a small three-dimensional one (12 sites on a side). A continuous two-dimensional system is also covered.
- **Disorder and finite size.** Random disturbances at the edges do not destroy the effect. Even weak ones break reciprocity and make the power law steeper. Only edge disorder was tested. In a finite sample the power law is cut off by a slow exponential. How soon depends on the width along the edge, not on the depth.

## Physical intuition

In one dimension a biased hop makes every wave lean to one end with one fading length. In two dimensions a state can mix a whole fan of fading lengths. If that fan reaches "no fading at all," the pile-up cannot die as a single exponential. It leaks into the interior as a power law.

## Limitations and assumptions

- This is theory and simulation, no experiment. The paper mentions another group's proposal for a photonic version.
- Reciprocity guarantees the power law for nearly every state but is not required.
- Appendix proofs were not checked.
- The method covers box-like shapes, not arbitrary outlines.
- This is a different effect from earlier one-dimensional power-law or size-dependent skin effects, which need fine-tuning.

## Connections

- Lossy photonic topology readout, a different non-Hermitian neighbor: [[photonic-momentum-space-topology]]
- Synthesis: [[condensed-matter-topology-fractionalization]]

## Open questions

- Will a photonic or circuit experiment see the power-law interior leak on a fully open sheet?
- Do the unchecked appendix proofs close every step of the generalized Fermi-surface construction?

## Source

- legacy AI analysis, rewritten from the arXiv text (2026-12-26); journal version not compared
- `raw/analyses/g_2025-09-15_doi-10.1103-cwwd-bclc_algebraic-non-hermitian-skin-effect.md`
