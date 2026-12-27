---
tags: [papers, primer, electrical-engineering, generators, magnetism, islands]
last_updated: 2026-12-25
status: primer-ingest
related_papers: [ac-circuits-from-qft-view, streetcar-and-high-speed-rail-power]
source_analysis: "raw/analyses/2025-07-31_primer_generators-and-magnetism.md"
---

# Generators and Magnetism, from Classical Fields to Quantum Fields

**One-line summary:** Primer, not a journal paper. A spinning magnet changes the flux through a coil; Faraday’s law induces an electric field; charge piles up at the coil ends and becomes the AC voltage. Power-station generators make about 10–25 kV, not wall-socket 120 V. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Source:** 31 Jul 2025 learning chat, corrected against textbook physics on 25 Dec 2025. Read the classical parts first. Faraday’s law fully explains a generator.
- **The classical chain.** The rotor’s magnetic field changes through the stator coils. The changing vector potential induces $E = -\partial A/\partial t$ along the wire. Charge collects at the coil ends until the scalar potential nearly cancels that field inside the copper. The terminal voltage oscillates because the rotor turns.
- **Voltage level.** A power-station generator makes roughly 10,000 to 25,000 volts. Transformers step that down to household voltage.
- **Poles and frequency.** Alternating north and south poles reverse the flux each half-turn. For a two-pole machine, 60 Hz means 3600 rpm. More poles allow lower speed. Large hydro generators can have dozens of poles. Which half-cycle counts as positive depends on how the coil is wound and labeled.
- **Neutral.** In a three-phase generator, neutral is the common point of the three windings. In a home it is the grounded center tap of the nearby transformer.
- **Energy source.** The stator current makes its own magnetic field, which drags on the rotor. The turbine must push against that drag. That is where the electrical energy comes from.
- **Synchronous versus induction.** A synchronous generator has a fixed rotor field and locks frequency to shaft speed. An induction generator has no inherent poles; the stator field induces rotor currents only while there is slip. The rotor body turns faster than the stator field; the rotor’s magnetic field turns at the same speed as the stator field, slightly ahead of it. Slip sets how much power flows. It does not distort the sine wave.
- **Magnetism.** Magnetism is one side of electromagnetism. A stationary magnet produces a static field: no real photons, nothing emitted. Electron spin is magnetic in its own right ($g \approx 2$). Ferromagnetism comes from exchange: electric repulsion plus the exclusion principle. Magnons are ripples in already aligned spins.
- **What the original chat got wrong.** Virtual photons do not push from north poles, pull toward south poles, or carry a twist. In generators and wires the field is strong and slow, so it acts as an ordinary classical field. Electrons move together because the same field drives all of them. The exclusion principle is not what synchronizes them.

## Physical intuition

A generator is a flux pump. Turn the magnet and the coil sees a changing magnetic field. That change is an electric field wrapped around the coil. The coil is a long wire, so the wrapped field adds up to a voltage. Half a turn later the flux change reverses, and the voltage reverses.

The quantum description agrees with this classical one. It adds why copper has a Fermi sea that can shift, and why the magnet’s spins line up.

## Limitations and assumptions

- Teaching primer from a corrected chat. Spot-checked, not a generator design manual.
- Efficiency figures (largest synchronous machines about 98–99%; induction machines somewhat lower) are textbook ranges, not a plant measurement.
- Many modern wind turbines use doubly fed induction generators or permanent-magnet synchronous generators with power electronics. The two-type split is the teaching cut.
- Suggested concept pages in the source were not created.

## Connections

- Household loop this generator ultimately drives: [[ac-circuits-from-qft-view]]
- Traction use of the same AC supply: [[streetcar-and-high-speed-rail-power]]
- Spin-wave quanta in ordered magnets, a different magnetism question: [[magnons]]
- Islands shelf: electrical engineering / power. Graduation is proposed, not applied.
- No new concept page.

## Open questions

- How a later source would treat inverter-based wind and solar plants, which do not lock frequency to a spinning shaft in the same way.
- Whether the electrical-engineering shelf should graduate once a non-primer source shares the same reader question.

## Sources

- `raw/analyses/2025-07-31_primer_generators-and-magnetism.md` — legacy AI analysis, corrected and spot-checked
