---
tags: [papers, topological-order, floquet, kitaev, quantum-processor]
last_updated: 2026-12-25
status: analysis-ingest
related_papers: [cft-spectra-rydberg-simulator, anyon-trions-twisted-mote2]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.1038-s41586-025-09456-3_non-equilibrium-topological-order.md"
---

# Probing Non-Equilibrium Topological Order on a Quantum Processor

**One-line summary:** Will et al. (*Nature* 645, 348–353, 2025; DOI 10.1038/s41586-025-09456-3; arXiv:2501.18461) run a driven Kitaev model on superconducting processors and see chiral Majorana edges plus bulk anyon transmutation, a phase that exists only under periodic driving. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** digital quantum simulation. Legacy import; spot-checked against an arXiv digest.
- **The model.** Floquet Kitaev model on a honeycomb lattice. Each cycle applies XX, then YY, then ZZ Ising kicks. One equilibrium Kitaev phase has Abelian anyons $e$ and $m$. Another has non-Abelian Ising anyons. The driven phase can swap $e$ and $m$ every cycle; that phase has no equilibrium counterpart.
- **Hardware.** Edge experiments use 26 or 27 qubits on a Sycamore chip. The bulk measurement uses up to 58 qubits on a Willow chip. Dynamical decoupling and randomized compiling keep the dynamics visible over several cycles.
- **Edges.** Chiral Majorana modes travel one way. In the interference experiment the state returns every 5 cycles, with a relative phase of $e^{i\pi/2}$. In momentum space the edge signal winds through all quasi-energies in the driven phase and does not in the ordinary Kitaev phase.
- **Bulk transmutation.** Create an $e$ anyon, measure a loop operator around it, and divide by the same measurement with no anyon. The ratio flips between $+1$ and $-1$ every cycle in the driven phase. The ordinary Kitaev phase does not flip. The oscillation survives weak disorder and dies under strong disorder. The authors could not pin down that transition.
- **Classical hardness.** The largest disordered cases are hard to simulate. The paper does not claim a proven quantum advantage.

## Physical intuition

Periodic driving is a strobe. Between flashes the system looks like a static Kitaev magnet. After each full cycle, electric and magnetic anyons have traded names. Topology, not a broken time-crystal symmetry, sets the period of two cycles.

## Limitations and assumptions

- Legacy analysis, spot-checked. Cycle-count “5–10” was not confirmed and is left out.
- Digital simulation of a spin model, not a material sample.
- Disorder threshold remains open.

## Connections

- Rydberg-array CFT spectra, a different quantum-simulator measurement: [[cft-spectra-rydberg-simulator]]
- Optical anyon–trions in twisted MoTe$_2$, a material anyon fingerprint: [[anyon-trions-twisted-mote2]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]]
- No new concept page. Solid-state non-Abelian anyons remain a gap on that map.

## Open questions

- Where does the disorder-driven death of the transmutation oscillation sit?
- Can a second processor reproduce the five-cycle edge revival and the bulk $\pm 1$ flip?

## Sources

- `raw/analyses/g_2025-09-15_doi-10.1038-s41586-025-09456-3_non-equilibrium-topological-order.md` — legacy AI analysis, corrected and spot-checked
