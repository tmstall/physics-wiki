---
tags: [papers, ads-cft, hawking-page, n-equals-4, phase-transition, ai-assisted]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [spinless-modular-bootstrap-large-c, black-hole-thermodynamics, entanglement-islands-page-curves-kerr-ads, bh-thermo-far-from-equilibrium]
source_analysis: "raw/analyses/2026-11-20_hexagon-2611.00175v1_hawking-page-transition-weak-coupling.md"
---

# The Hawking–Page Switch Is Already First Order at Weak Coupling

**One-line summary:** A Claude-team computation finds the $\mathcal{N}=4$ quartic coefficient negative, so the gauge-theory cousin of the Hawking–Page transition starts first order where there is no geometry; the sign has a wide margin, and no outside group has reproduced the number. Hexagon 2611.00175v1 (2026). A computation, not a proof.

## Key claims and results

- **Paper:** Hexagon 2611.00175v1, 42 pp. A coordinated team of Claude instances, unrefereed. It finishes a calculation Aharony, Marsano, Minwalla, Papadodimas, and Van Raamsdonk set up in 2003 and completed only for pure Yang–Mills (2005). The analysis read the full PDF and recomputed the arithmetic from the paper’s quoted inputs.
- Hawking and Page (1983): in anti-de Sitter space, hot gas is stable at low temperature and a large black hole is cheaper above a higher temperature. The switch is first order. A small unstable black hole appears with the large one, so a narrow window holds three saddles.
- On the gauge-theory side the same question is the deconfinement transition of $\mathcal{N}=4$ super Yang–Mills on a sphere, read from the Polyakov loop. At zero coupling the transition is balanced. The sign of one quartic coefficient $b$ in the loop’s effective free energy decides whether weak coupling tips it abrupt or smooth.
- All four pieces of $b$ come out negative. In the paper’s units the total is about $-36.94$ (one-loop square $-29.45$, heavy-mode exchange $-1.61$, two-loop tree $-1.93$, two-loop loop $-3.95$). In the usual ’t Hooft coupling, $b \approx -0.0015$ times the coupling squared — about ten times the pure-glue value, so extra matter makes the jump *more* first order. The two-loop bars would have to reach about $+31$ together to cancel the rest. They total about $-6$.
- The free Hagedorn point is $0.37966$. At coupling equal to one, the temperatures that matter are split by about one part in ten thousand, but the order is stable: black holes can exist first, then the transition, then the Hagedorn point. Latent heat is $3/8$ of $N^2$ in units of the inverse sphere radius. It does not shrink as the coupling goes to zero. What shrinks is the width of the metastable window.
- Nine near-BPS corners, where only one-loop physics survives, are also negative. In one of them the first term alone would have made $b$ positive and the exchange term flips it.
- The one-loop stiffness matches Spradlin and Volovich (2004). Closed subsectors match exact forms. Perturbation rules match small-matrix diagonalization to ten digits. The two-loop Hagedorn temperature matches Harmark–Wilhelm to half a percent ($-10.71$ vs $-10.73$), but that match was not blind: the first answer was $-9.7$, and a missing Coulomb correction was fixed by other exact conditions. That repair does not enter $b$.
- Rerunning the 2005 pure-glue calculation, six of seven diagram classes agree. The class with two Coulomb exchanges plus a six-field vertex gives $-2.095$ against AMMPV’s $-3.388$. That one class is the whole gap between coefficients ($-4.3$ vs $-5.7$ in AMMPV’s units). The paper does not know which side is wrong. For $\mathcal{N}=4$ the mismatch is worth about $0.8$ against a margin of about fourteen. If AMMPV are right, $b$ gets more negative.

## Physical intuition

At strong coupling the transition *is* a black hole forming. At zero coupling there is no geometry, only a matrix that says whether color is confined. The quartic term is the spring constant of that matrix near the tipping point. A negative spring means the free energy jumps: the system does not slide smoothly from confined to deconfined. It boils.

The three saddles line up in the same order as hot gas, the small black hole, and the large black hole. That is consistency with the old dictionary, not a derivation that the middle hump *is* a small black hole where spacetime has dissolved. The latent heat stays finite as the coupling vanishes. Only the temperature window collapses. Abrupt does not mean a wide gap.

## Limitations and assumptions

- Weak coupling and large $N$, at order coupling-squared. Whether the first-order line runs unbroken to the gravity point is not something this calculation can test.
- A lattice study of a related matrix model at 8 and 12 colors sees an apparently continuous transition at the weakest couplings, even with negative perturbative $b$. Finite $N$ is a separate question. The paper cites that study and does not discuss what it means for $\mathcal{N}=4$.
- The sign flips only if the two-loop term is about $+11.8$ instead of $-2.2$. The least-checked tail (one code, from seventh order on) is $-0.34$ of that $-2.2$. The margin is real. A shared design error could still be systematic.
- “Two independent programs” means two programs written by instances of the same model from one design document. Those two codes once agreed with each other while both computed the wrong regulated theory. An external exact result caught it. That is the right caution about common-mode checks.
- No outside physicist is named as having checked the $\mathcal{N}=4$ coefficient. The uniform-cutoff argument that shields $b$ from the one dangerous counterterm was followed in the analysis and not re-derived.
- The recomputation confirms the arithmetic from published inputs to the headline. It does not re-run the two-loop operator.

## Connections

- Same Hexagon setting, a different question (how heavy the lightest primary can be): [[spinless-modular-bootstrap-large-c]]
- Horizon thermodynamics this result does not rewrite: [[black-hole-thermodynamics]], [[bh-thermo-far-from-equilibrium]]
- Page-curve bookkeeping in Kerr-AdS, not this weak-coupling coefficient: [[entanglement-islands-page-curves-kerr-ads]]
- Synthesis: [[black-hole-evaporation-energy-conditions]] (the switch is a phase diagram, not an evaporation endpoint)

## Open questions

- Does a human Lagrangian calculation reproduce $-36.94$?
- Which side is wrong on the one pure-glue diagram class?
- Does $b$ stay negative once chemical potentials are turned on?

## Source

- `raw/analyses/2026-11-20_hexagon-2611.00175v1_hawking-page-transition-weak-coupling.md`
