---
tags: [papers, primer, electrical-engineering, ac-circuits, qed, islands]
last_updated: 2026-12-25
status: primer-ingest
related_papers: [generators-and-magnetism, streetcar-and-high-speed-rail-power]
source_analysis: "raw/analyses/2025-07-31_primer_ac-circuits-from-qft-view.md"
---

# AC Circuits, from the Wall Socket down to Quantum Fields

**One-line summary:** Primer, not a journal paper. Household AC is a closed loop: hot and neutral carry the same oscillating current, the voltage drop sits almost entirely across the load, and the ground wire is idle until a fault. Treat the neutral as live. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Source:** 31 Jul 2025 learning chat, corrected against textbook physics on 25 Dec 2025. Not a measurement and not a wiring guide. Use a licensed electrician for wiring.
- **Safety.** Never treat a neutral as safe to touch. If the neutral is broken between you and the panel, the load-side wire can sit at full line voltage. The original chat said the opposite; that statement is wrong and dangerous.
- **What AC does.** Electrons oscillate locally. Drift is slow, about 0.1 mm/s. Energy travels in the fields around the wires, close to the speed of light. When the hot wire is positive, electrons move from neutral through the load toward hot. Conventional current runs the other way.
- **Hot, neutral, ground.** Hot carries the alternating voltage relative to the grounded reference. Neutral is the return path and is bonded to ground at one point, the main panel. Ground is a safety conductor. In normal operation the ground wire carries no circuit current.
- **Faults.** A hot-to-case short sends fault current through the ground wire back to the panel bond, which trips the breaker. The earth rod alone cannot trip a breaker; soil resistance is too high. The wired path does that job.
- **Why neutral is near 0 V.** Voltage is a difference. Neutral is engineered as the zero reference. A little drop remains, from millivolts up to a volt or two, depending on load and length. In a 120/240 V home the shared neutral carries only the difference between the two hot legs.
- **Motors.** Most household AC motors are induction motors with no permanent magnets. One winding on single-phase power only pulses; a second winding, usually with a capacitor, starts rotation. Most of the supply voltage is balanced by the running motor’s back-EMF.
- **Field-theory reading.** At 60 Hz the household field is strong and slow, so it acts as an ordinary classical field. Virtual photons are terms in a QED calculation, not objects that push electrons one by one. Copper holds about $8.5 \times 10^{22}$ conduction electrons per cubic centimetre. Resistance at room temperature comes mainly from lattice vibrations; the mean free path in copper is about 40 nm.

## Physical intuition

Think of a closed hydraulic loop with a pump and a restriction. The pump sets the pressure difference. The restriction takes the drop. The return line can carry the same flow while sitting near tank pressure. Neutral is that return line. It is still carrying current, so it is not a safe handle.

The quantum picture adds why copper conducts: a Fermi sea of delocalized electrons, with only the states near the Fermi level free to shift. It does not replace the classical circuit laws for house wiring.

## Limitations and assumptions

- Teaching primer from a corrected chat. Spot-checked, not a line-by-line audit of a paper.
- North American 120 V / 60 Hz numbers are the worked example. Other regions use different voltages and frequencies; the loop logic is the same.
- Suggested concept pages in the source were not created. One primer is not a multi-paper hub.
- This page is not a safety code. Local electrical code and a licensed electrician govern real work.

## Connections

- Same 31 Jul 2025 power chat, generator side: [[generators-and-magnetism]]
- Same chat, traction return path: [[streetcar-and-high-speed-rail-power]]
- Islands shelf: electrical engineering / power. Three primers share the reader question of how electric power is generated and delivered. Graduation is proposed, not applied.
- No new concept page.

## Open questions

- How far a later engineering source would change the household numbers without changing the loop picture.
- Whether a second, independent electrical-engineering source should sit next to these three primers before the shelf graduates.

## Sources

- `raw/analyses/2025-07-31_primer_ac-circuits-from-qft-view.md` — legacy AI analysis, corrected and spot-checked
