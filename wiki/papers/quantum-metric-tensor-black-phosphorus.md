---
tags: [papers, condensed-matter, quantum-geometry, arpes, black-phosphorus]
last_updated: 2026-12-26
status: analysis-ingest
related_papers: [quantum-metric-spin-momentum-locking, brown-zak-nonlinear-transport, nonlinear-circular-dichroism-berry-curvature]
source_analysis: "raw/analyses/2026-12-26_doi-10.1126-science.ado6049_quantum-metric-tensor-black-phosphorus.md"
---

# Quantum Metric Map in Black Phosphorus

**One-line summary:** Kim et al. (*Science* 388, 1050–1054, 2025; DOI 10.1126/science.ado6049) map the quantum metric of black phosphorus from polarized ARPES. The supplement was not read. The three tensor components come from only two slopes. This is a different paper from [[quantum-metric-spin-momentum-locking]].

## Key claims and results

- **Paper:** experimental condensed-matter method paper. The analysis read the authors’ accepted manuscript. The supplement was not read. The typeset *Science* text was not compared.
- **What was mapped.** Berry curvature is the twist of a Bloch state around a loop. The quantum metric is the distance between neighboring states. In black phosphorus, symmetry reduces the internal state near the gap to one angle. Four polarized brightness maps fix that angle. A ninth-order polynomial smooths the angle map. Slopes of that fit give the metric.
- **Two slopes, three entries.** Each metric entry is a product of slopes: $G_{ij} = \tfrac{1}{4} (\partial\theta/\partial k_i)(\partial\theta/\partial k_j)$. The three table entries therefore come from only two measured numbers at each momentum, the armchair slope and the zigzag slope. Symmetry makes that table complete for this crystal. It does not show that three independent components can be measured in a crystal without that symmetry.
- **Direction is the clear result.** The internal state changes much faster along the armchair axis than along the zigzag axis, even though the energies look nearly alike both ways. The largest entry has the right order of magnitude.
- **The weak entries are not ready for theory tests.** Reading the figure scales, the mixed entry is several times the model and the zigzag entry is about eight times the model. Those factors come from figure colors and could be off by about a fifth. The main text gives no error bars. The sine-and-cosine closure test is not in the main text and may sit in the unread supplement.
- **Different paper.** [[quantum-metric-spin-momentum-locking]] infers a metric fingerprint from nonlinear magnetoresistance in an LAO/STO interface. This paper photographs a momentum map in black phosphorus. Same quantity, different crystal, different readout.

## Physical intuition

An energy chart says how fast an electron can move. The quantum metric says how quickly its internal state changes when momentum changes a little. Black phosphorus was chosen because that state collapses to one angle, so a photograph of brightness can become a slope.

The crystal does a lot of the work. Two slopes fill a three-entry table only because symmetry has already thrown away the rest.

## Limitations and assumptions

- Supplement not read. Claims that rest on photon-energy and geometry checks, fitting details, or error estimates stay limited to what the main text shows.
- No independent repeat of this map was found. A CoSn companion shares senior authors.
- The map covers a small window around the band center.
- Brightness can still carry outgoing-state effects. The authors say the patterns ignore light energy and geometry; that evidence is in the unread supplement.
- Using the zigzag entry to test a theory would be premature.

## Connections

- Different quantum-metric experiment, LAO/STO nonlinear transport: [[quantum-metric-spin-momentum-locking]]
- Nonlinear transport as a geometry probe: [[brown-zak-nonlinear-transport]]
- Berry-curvature neighbor, a different geometric half: [[nonlinear-circular-dichroism-berry-curvature]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]]
- No new concept page. Two metric papers now share a reader question; a hub can wait until the map is used more widely.

## Open questions

- Does an unrelated group repeat the map with published error bars?
- Does the armchair peak grow as the gap is closed with surface atoms?
- Can a crystal that needs two angles yield three independent metric entries?
- Does the supplement contain the closure test or the missing uncertainties?

## Sources

- `raw/analyses/2026-12-26_doi-10.1126-science.ado6049_quantum-metric-tensor-black-phosphorus.md`
