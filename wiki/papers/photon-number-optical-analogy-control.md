---
tags: [papers, quantum-optics, cavity-qed, fock-states, superconducting-circuits]
last_updated: 2026-12-31
status: analysis-ingest
related_papers: [quantum-state-sculptor, noise-driven-qubit-entanglement, collective-superradiant-lasing, mmwave-optical-microcomb, ligo-frequency-dependent-squeezing]
source_analysis: "raw/analyses/2026-12-30_doi-10.1103-plv9-bn9t_doi-10.1038-s41567-026-03370-9_fock-space-lenses.md; raw/analyses/2026-12-30_doi-10.1103-plv9-bn9t_doi-10.1038-s41567-026-03370-9_fock-space-lenses_DD-1_2026-12-30.md"
---

# Fock-Space Lenses for Large Photon-Number States

**One-line summary:** A Tsinghua–USTC pair treats photon number in a microwave cavity as a position along a line. The experiment (*Nature Physics* 22, 1498–1505, 2026; DOI 10.1038/s41567-026-03370-9; arXiv:2601.10325) focuses an ordinary 150-photon state so that 17% of it sits in the target slot, and also builds a prism, a double slit, and an imaging system. The theory paper (*PRL* 137, 213602, 2026; DOI 10.1103/plv9-bn9t; arXiv:2601.05118) calculates that three stacked lenses could put about 73% of a lossless state at 10,000 photons. The 10,000-photon figure is a simulation. An earlier wiki ingest mixed these two papers’ identifiers; this page is the corrected joint source.

## Key claims and results

- **Two papers, one wiki page.** Theory: scalable generation of macroscopic Fock states. Experiment: principles of optics in Fock space. Combined Framework analysis of both arXiv v1 texts, including the experiment’s supplement. Published versions were not compared line by line. The PRL supplement was not read. This page replaces a truncated Claude-export ingest that assigned the Nature Physics DOI to the theory paper’s arXiv number.
- **The map.** A weak drive adds or removes one photon at a time, so amplitude moves only between neighboring number slots. Photon number then behaves like position, and time like distance. A phase that grows steadily with number is a prism. A curved phase is a lens.
- **The Kerr wait writes the lens.** The attached qubit makes the cost of the next photon depend on how many are already inside. Waiting about 4.7 µs writes a quadratic phase. Counting photons before and after shows the same spread; only the hidden phases change. A later drive turns that tilt into motion toward the target slot.
- **Experiment at 150 photons.** An ordinary pulse averaging 150 already has about 3.3% in slot 150. After one lens the measured peak is 17%. The calculated peak is 31%. Loss and 80% readout efficiency do not close that gap. The supplement attributes the rest to shortened phase coherence, which it says could not be measured directly. Double-slit fringes appear, shift with relative phase, and vanish when that phase is scrambled. Imaging enlargement is about 1.27 against a predicted 1.36.
- **Theory at 10,000 photons.** One lossless lens tops out near 20% because of aberration. Two lenses reach about 55%; three reach about 73%. At 100,000 photons the published figure is about 61%, not the preprint abstract’s “above 73%.” Quote the published version.
- **Loss.** The theory paper simulates loss for one lens only. Extra lenses need extra Kerr time. At the experiment’s Kerr-to-loss ratio of about 11, an analyst simulation finds three lenses give about 13% and one lens gives 17%. Extra lenses hurt at that loss level. The large gains appear only when the ratio is hundreds of times better. The crossover near 20 is approximate.
- **Old principle, new toolbox.** Kitagawa and Yamamoto (1986) already showed that a Kerr medium plus a displacement can narrow a photon-number spread. Neither preprint cites that paper. What is new is the working hardware at 150 photons, the full set of optical elements, and the stacked-lens calculation.
- **Number-state caveats.** “Deterministic” means nothing is discarded, not that the target slot holds the whole state. The quoted 9.7-fold compression is a reduction in width. The variance shrinks about 94-fold. The quoted 19.7 dB figure matches that 94-fold variance drop. That compression describes a fitted central spike, not the whole distribution including tails.

## Physical intuition

A laser pulse never holds an exact photon number. Ask for 150 and you get 150 give or take about 12. A state with exactly 150 photons is a different object: large and well-defined, so a faint push that adds or removes one photon stands out. These papers do not search for dark matter. They build and design the probe.

The lens is a routing table written by idle clocks. Uneven photon costs make each slot’s phase drift at a different rate. After the wait, neighboring slots disagree in a curve. Switch on the drive and the outer slots move fastest toward the center.

A blend is not a sealed box of marbles. The cavity has no definite photon number until it is counted. The double-slit fringes show that: scramble the relative phase and the fringes vanish.

## Limitations and assumptions

- Single collaboration. The same group later reported 500 photons with two lenses; that is support, not independent replication.
- 10,000 photons is a lossless simulation.
- Measured peak at 150 photons falls short of the calculation.
- At 150 photons the state lasted 4.8 µs instead of the expected 11 µs.
- Only photon counts were measured for the focused state; phases were not reconstructed.
- The qubit–cavity description may strain well below 10,000 photons. Analyst estimate.
- DD-1 covered the Kerr wait, the phase tilt, Fock space versus number states, and why a large exact energy helps sensing. It did not cover the loss simulation. That stays on this page from the parent analysis.

## Connections

- Non-Gaussian oscillator control, a different state-engineering route: [[quantum-state-sculptor]]
- Cavity neighbors: [[noise-driven-qubit-entanglement]], [[collective-superradiant-lasing]], [[mmwave-optical-microcomb]]
- Squeezed light as a different noise-shaping tool: [[ligo-frequency-dependent-squeezing]]
- AMO map: [[amo-quantum-state-control]]
- Ultrafast / photonics map: [[ultrafast-optics-and-solid-state-emitters]]
- Reverse-links already on this slug: [[evanescent-wave-transverse-spin]], [[nonabelian-photonic-braiding]], [[fieldoscopy]]
- No new concept page.

## Deep dives

- DD-1, 2026-12-30: the Kerr effect as the lens; what the phase tilt is and why it grows with distance from the target; photon-number states versus Fock space; why neighbor-only hopping makes number act like position; blends versus unknown numbers, with the double-slit test; the occupied-levels picture versus “slot = count”; the two papers’ roles and why large exact photon number helps sensing. Clarifications folded above.

## Open questions

- Does a three-lens sequence on real hardware, with the full distribution reported, beat one lens?
- Can phase coherence above 100 photons be measured directly?
- Does a Kerr element that can be switched off between steps survive thousands of photons?
- Will another laboratory focus a state above 100 photons and report the full distribution?

## Sources

- `raw/analyses/2026-12-30_doi-10.1103-plv9-bn9t_doi-10.1038-s41567-026-03370-9_fock-space-lenses.md`
- `raw/analyses/2026-12-30_doi-10.1103-plv9-bn9t_doi-10.1038-s41567-026-03370-9_fock-space-lenses_DD-1_2026-12-30.md`
- Previous wiki source, superseded: `claude_export/extracted-analyses/2026-07-11_beam-me-up-a-number-state_239be18f.md`
