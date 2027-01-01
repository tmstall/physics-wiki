---
tags: [papers, condensed-matter, graphene, moire, superconductivity, correlated-electrons]
last_updated: 2026-12-31
status: analysis-ingest
related_papers: [supermoire-trilayer-graphene-sc, brown-zak-nonlinear-transport, anyon-trions-twisted-mote2]
source_analysis: "raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity.md; raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity_DD-1_2026-12-12.md; raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity_DD-2_2026-12-12.md"
---

# Magic-Angle Twisted Bilayer Graphene: Correlated Insulator and Superconductivity

**One-line summary:** Two 2018 *Nature* papers from the Jarillo-Herrero group (Paper I, DOI 10.1038/nature26154; Paper S, DOI 10.1038/nature26160) show that graphene bilayers twisted near 1.1° develop interaction-driven insulators at half filling of the flat bands and, on the hole side, superconductivity up to about 1.7 K. The phenomena have been widely reproduced. Whether the insulator is Mott-like, and whether pairing is electronic, remains contested. One wiki page for both papers.

## Key claims and results

- **Papers:** Cao et al. Combined analysis. Paper I reports the half-filling insulators. Paper S reports superconductivity next to the hole-side insulator. Tear-and-stack devices, NIMS hBN encapsulation, no anneal. Paper I: four devices. Paper S: two more (M1 at 1.16°, M2 at 1.05°).
- **The platform.** A twist near 1.1° builds a moiré about 13 nm across. Lattice spacing 0.246 nm divided by 1.1° in radians is about 12.8 nm. Neither 2018 paper imaged that pattern; both inferred the angle, and hence the period, by counting electrons needed to fill the moiré bands. At 1.08° the cell holds about 11,000 carbon atoms, so four flavour slots are a density a gate can count. Interlayer tunnelling cancels the Dirac speed. Paper I measures the speed dropping about 25-fold, to roughly $4 \times 10^4$ m/s. Bandwidth collapses to a few meV. A gate then dials filling in one device.
- **Why the bands flatten.** Each layer has Dirac cones. A twist separates the two layers’ cones by a momentum proportional to the angle. Interlayer tunnelling, about 110 meV in the Bistritzer–MacDonald model, does not shrink with angle; the kinetic cost of crossing the cone separation does. The model’s single knob is that ratio. A first-ring estimate of the Dirac speed, $(1-3\alpha^2)/(1+6\alpha^2)$, hits zero near $\alpha \approx 0.58$, about 1.05° for graphene’s numbers. Including more hops gives a magic sequence of smaller angles. In the 2019 chiral limit, with AA tunnelling switched off, the band is exactly flat at a discrete set of knob values; real relaxation shrinks AA regions and pushes the observed magic angle toward 1.1°.
- **Commensurate versus incommensurate.** Exact atomic registry repeats only at a discrete set of angles. Near 1° the low-energy electrons see the smooth stacking pattern, so the continuum model works at a generic angle. Commensuration still matters for large twists, for atomistic calculations that need a finite cell, and for fine symmetry gaps.
- **Magic is a window.** Devices from 1.05° to 1.16° all show the physics. The angle also varies across each device. The continuum model’s third significant figure is input-dependent; the existence of a magic angle near 1° is robust.
- **Half filling is two electrons per moiré cell, out of four flavour slots** (spin × valley). That is not the textbook one-electron Mott count.
- **Correlated insulator (Paper I).** At ±2 electrons per cell the device insulates, where band theory says it should conduct. Gap about 0.3 meV, about a hundred times smaller than the band gaps. Metallic above about 4 K. Capacitance shows the compressibility dropping at half filling. A few tesla of field, in plane or out, closes the gap, which points to spin. Hall density resets at half filling; oscillation fans restart from half filling with halved degeneracy.
- **Superconductivity (Paper S).** On the hole side of that insulator, four-probe resistance falls to zero below about 1.7 K in M2 and about 0.5 K in M1. Two domes flank the insulator. Critical current about 50 nA in M2. A perpendicular field of order 0.1 T kills it. In-plane critical field sits near the Pauli limit, consistent with spin-singlet pairing.
- **The “unconventional” case is circumstantial.** Pocket density about $1.5 \times 10^{11}$ cm$^{-2}$. Fermi temperature about 20 K. Transition temperature is about 5–8% of that, at the top of the cuprate / iron-selenide band, only if the small-pocket count is right. Coherence length about 50 nm, about twice the carrier spacing. Pairing symmetry is unknown. The paper’s own wording is “strongly suggest.”
- **Why “Mott” is now questioned.** Flat-band states cannot be built from tidy localized orbitals on the AA sites without violating their fragile topology. Compressibility and scanning-tunnelling work after 2018 found flavour cascades: near each integer filling the system dumps electrons into one or two flavours. The half-filling insulator is often weak or absent under stronger screening or slightly off-magic angles. Interaction-driven, yes. Textbook one-band Mott insulator, probably not. Leading later pictures include intervalley-coherent states and a heavy-fermion split of localized and itinerant electrons. The heavy-fermion status after 2024 still needs a fresh search.
- **What later work did with the superconductivity.** Yankowitz and colleagues reproduced both phases in 2019 and used pressure to bring a 1.27° device into the flat-band regime. Some 2020–21 devices superconducted with no neighbouring correlated insulator; screening could suppress the insulator and enhance superconductivity, which undercut the simplest “doped Mott” reading. A 2024 Manchester screening experiment suppressed both phases. Those screening results point in opposite directions. STM saw a V-shaped gap, a pseudogap, and a gap ratio far above BCS. 2025 stiffness measurements sit above Fermi-liquid expectations for such flat bands and implicate quantum geometry. Unconventional *features* are now well supported. The *mechanism* is not settled.
- **Experimental craft.** Tear-and-stack sets the twist from one crystal. Measured angles came out smaller than the set angle because the layers partly relax. Twist is not uniform: nanoSQUID maps found gradients of order 0.1° across a few micrometres, a new kind of disorder that varies the band structure itself. NIMS hBN is the cleanliness bottleneck. Aligning hBN with graphene adds a second moiré of similar size, can gap the Dirac points, and in later devices produced orbital magnetism and lost superconductivity. Neither 2018 paper reports the graphene–hBN angle.

## Physical intuition

Twist is a bandwidth knob. Geometry sets how slowly the electrons can move. A gate sets how many of them there are. When kinetic energy collapses, repulsion runs the show: the half-filled flat band freezes into an insulator, and a little extra charge can pair.

The analogy breaks at the label. “Mott-like” is the 2018 reading. Later work found flavours filling one after another, which looks more like a symmetry-broken flavour-polarized state than a one-orbital Hubbard freeze. The Hall reset and halved degeneracy show that the low-temperature carriers are a small pocket counted from half filling. They do not by themselves prove a Mott insulator.

The cuprate-like dome is a phase-diagram resemblance. Adjacency is not a mechanism. Later devices showed superconductivity with no neighbouring correlated insulator.

## Limitations and assumptions

- Single group at publication. Independent confirmation arrived in 2019 (Yankowitz, Dean, Young and colleagues), including pressure-induced superconductivity in a 1.27° device. The phenomena are now among the most replicated results in the field. The interpretation is not.
- The strong-coupling ratio hinges on counting carriers from half filling. Counting all carriers from neutrality would drop the ratio below 1%.
- Sample inhomogeneity: superconducting and insulating regions overlap at the lowest temperatures; critical-current oscillations look like a junction array; the transition is broad. Existence of superconductivity survives. Coherence length and dome boundaries carry more uncertainty than the quoted precision.
- hBN alignment is not reported. Later aligned devices showed ferromagnetism and lost superconductivity. Consistency across six devices makes a hidden alignment effect unlikely to drive the main results.
- Several Paper I devices used two contacts. Capacitance was asymmetric between electron and hole sides.
- Full filling at $\pm 4$ is a single-particle gap. The dips at $\pm 1$, $\pm 2$, and $\pm 3$ are a different kind, from repulsion. The filling ruler that reads the angle from the $\pm 4$ cliff is blurred by disorder, can be misread below about 1°, and gives an average over a nonuniform device.
- DD-1 flags 2025–26 items other than the stiffness and Manchester screening papers as needing a fresh search before they are treated as settled.

## Connections

- Later graphene moiré SC cascade: [[supermoire-trilayer-graphene-sc]]
- Moiré transport diagnostic: [[brown-zak-nonlinear-transport]]
- Twisted TMD fractionalization, a different moiré question: [[anyon-trions-twisted-mote2]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]]
- Teaching map of phonon glue versus contested pairing: [[excitons-phonons-virtual-particles]]
- Ultraclean graphene Dirac-fluid transport, a different graphene question: [[quantum-critical-flow-graphene]]
- No new concept page. Magic-angle TBG stays on this page and the existing moiré stack until a later paper changes a conclusion.

## Deep dives

- DD-1, 2026-12-12: moiré period and commensuration; Bistritzer–MacDonald flattening and the magic sequence; kinetic versus Coulomb energy and why the Mott label is questioned; the unconventional-superconductivity case and later revisions; tear-and-stack, twist disorder, relaxation, NIMS hBN, and the second moiré from hBN alignment; a brief map of the field after 2018. Clarifications folded above.
- DD-2, 2026-12-12: Level 1 tutorial of Thread 1 only — a single graphene sheet, AA/AB/BA stackings, why 1.1° gives about 13 nm, the moiré as a new crystal, filling from $-4$ to $+4$ as a twist-angle ruler, and commensurate versus incommensurate angles. Threads 2–6 were left for a later dive. Clarifications folded above.

## Open questions

- Is the half-filling insulator Mott, flavour-polarized, intervalley-coherent, or a Chern insulator?
- Does superconductivity require the neighbouring insulator, or only the flat band?
- What is the pairing symmetry, and how much of the stiffness comes from quantum geometry?
- How much of each device’s phase diagram is set by local twist disorder rather than the mean angle?

## Sources

- `raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity.md`
- `raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity_DD-1_2026-12-12.md`
- `raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity_DD-2_2026-12-12.md`
