---
tags: [papers, condensed-matter, graphene, moire, superconductivity, correlated-electrons]
last_updated: 2026-12-22
status: analysis-ingest
related_papers: [supermoire-trilayer-graphene-sc, brown-zak-nonlinear-transport, anyon-trions-twisted-mote2]
source_analysis: "raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity.md"
---

# Magic-Angle Twisted Bilayer Graphene: Correlated Insulator and Superconductivity

**One-line summary:** Two 2018 *Nature* papers from the Jarillo-Herrero group (Paper I, DOI 10.1038/nature26154; Paper S, DOI 10.1038/nature26160) show that graphene bilayers twisted near 1.1° develop interaction-driven insulators at half filling of the flat bands and, on the hole side, superconductivity up to about 1.7 K. The phenomena have been widely reproduced. Whether the insulator is Mott-like, and whether pairing is electronic, remains contested. One wiki page for both papers.

## Key claims and results

- **Papers:** Cao et al. Combined analysis. Paper I reports the half-filling insulators. Paper S reports superconductivity next to the hole-side insulator. Tear-and-stack devices, NIMS hBN encapsulation, no anneal. Paper I: four devices. Paper S: two more (M1 at 1.16°, M2 at 1.05°).
- **The platform.** A twist near 1.1° builds a moiré about 13 nm across. Interlayer tunnelling cancels the Dirac speed. Paper I measures the speed dropping about 25-fold, to roughly $4 \times 10^4$ m/s. Bandwidth collapses to a few meV. A gate then dials filling in one device.
- **Magic is a window.** Devices from 1.05° to 1.16° all show the physics. The angle also varies across each device. The continuum model’s third significant figure is input-dependent; the existence of a magic angle near 1° is robust.
- **Half filling is two electrons per moiré cell, out of four flavour slots** (spin × valley). That is not the textbook one-electron Mott count.
- **Correlated insulator (Paper I).** At ±2 electrons per cell the device insulates, where band theory says it should conduct. Gap about 0.3 meV, about a hundred times smaller than the band gaps. Metallic above about 4 K. Capacitance shows the compressibility dropping at half filling. A few tesla of field, in plane or out, closes the gap, which points to spin. Hall density resets at half filling; oscillation fans restart from half filling with halved degeneracy.
- **Superconductivity (Paper S).** On the hole side of that insulator, four-probe resistance falls to zero below about 1.7 K in M2 and about 0.5 K in M1. Two domes flank the insulator. Critical current about 50 nA in M2. A perpendicular field of order 0.1 T kills it. In-plane critical field sits near the Pauli limit, consistent with spin-singlet pairing.
- **The “unconventional” case is circumstantial.** Pocket density about $1.5 \times 10^{11}$ cm$^{-2}$. Fermi temperature about 20 K. Transition temperature is about 5–8% of that, at the top of the cuprate / iron-selenide band, only if the small-pocket count is right. Coherence length about 50 nm, about twice the carrier spacing. Pairing symmetry is unknown. The paper’s own wording is “strongly suggest.”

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
- Deep-dive companions for this analysis sit in `incoming/md/` and were not staged into `raw/analyses/`. This ingest uses the parent analysis only.

## Connections

- Later graphene moiré SC cascade: [[supermoire-trilayer-graphene-sc]]
- Moiré transport diagnostic: [[brown-zak-nonlinear-transport]]
- Twisted TMD fractionalization, a different moiré question: [[anyon-trions-twisted-mote2]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]]
- Teaching map of phonon glue versus contested pairing: [[excitons-phonons-virtual-particles]]
- Ultraclean graphene Dirac-fluid transport, a different graphene question: [[quantum-critical-flow-graphene]]
- No new concept page. Magic-angle TBG stays on this page and the existing moiré stack until a later paper changes a conclusion.

## Open questions

- Is the half-filling insulator Mott, flavour-polarized, intervalley-coherent, or a Chern insulator?
- Does superconductivity require the neighbouring insulator, or only the flat band?
- What is the pairing symmetry, and how much of the stiffness comes from quantum geometry?
- How much of each device’s phase diagram is set by local twist disorder rather than the mean angle?

## Sources

- `raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity.md`
