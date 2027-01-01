---
tags: [papers, cosmology, hubble-tension, cmb, magnetic-fields, recombination]
last_updated: 2026-12-31
status: analysis-ingest
related_papers: [hubble-constant-hst-jwst-riess, cosmic-microwave-background-primer, desi-evolving-dark-energy, early-universe-popiii-flash-ionization]
source_analysis: "raw/analyses/2026-12-28_doi-10.1038-s41550-025-02737-x_primordial-magnetic-fields-hubble-tension.md; raw/analyses/2026-12-28_doi-10.1038-s41550-025-02737-x_primordial-magnetic-fields-hubble-tension_DD-1_2026-12-28.md"
---

# Primordial Magnetic Fields and the Hubble Tension

**One-line summary:** Jedamzik, Pogosian and Abel (*Nature Astronomy* 10, 317–324, 2026; DOI 10.1038/s41550-025-02737-x; read as arXiv:2503.09599v2) simulate weak primordial magnetic fields that clump the early gas, so atoms form slightly early and the cosmic ruler shortens. Without the local Hubble measurement the preference is mild and zero field stays allowed. The stronger ~3σ hint, the 5–10 picogauss range, and the cluster-field match appear only when SH0ES is included. This is a candidate, not a detection, and even the best case reaches about 70, not 73.

## Key claims and results

- **Paper:** peer-reviewed data-fitting paper built on the authors’ own 3D simulations. The analysis read arXiv v2 in full and did not compare the journal text. Related ACT, SPT and 2025–26 follow-ups were read through abstracts or excerpts.
- **The mechanism.** On small scales, light leaks out of the gas. A tangled field of a few picogauss today can then push the gas into clumps. Atom formation is a second-order reaction, so lumpy gas forms atoms sooner than smooth gas. Earlier recombination shortens the sound-horizon ruler. Planck measures the ruler’s angle, not its length, so a shorter ruler implies a closer CMB and a faster expansion today.
- **The dial.** Four field strengths, five random starts each, interpolated into one extra parameter. The weakest simulated field is 4.45 picogauss, so every central value found without SH0ES sits on a straight line drawn down to zero.
- **Without SH0ES.** Planck + DESI: field about 4.2 picogauss at the simulation epoch, zero allowed, $H_0$ about 68.5. Preference about 1.8σ.
- **With SH0ES.** Field about 7–10 picogauss, zero excluded at about 3σ, $H_0$ about 69.6–69.9. About 93% of that fit improvement comes from the SH0ES term. The paper’s “tension falls to 2.7σ” compares SH0ES with a fit that already contains SH0ES. A fairer Planck+DESI estimate leaves a gap of about 3.9σ.
- **What the fit actually prefers.** Earlier recombination. A magnetic field is one cause. Nothing in the fit is specifically magnetic.
- **Cluster match.** The abstract’s 5–10 picogauss range, and the match to the field clusters would need without a dynamo, are conditional on SH0ES. Without it, central values today are about 2–3.5 picogauss.
- **Clustering tension.** Like-for-like tables do not show the field relieving $S_8$. The improvement comes from adding data.
- **Upcoming test.** Fine-scale CMB brightness and polarization should differ from the standard model by one to three percent. Sharper maps can confirm or kill the idea without using the distance ladder.

## Physical intuition

The cosmic ruler is the distance sound could travel before the fog cleared. Planck sees how big that ruler looks on the sky, about 0.6°. Turning the angle into a length needs a calculated stopping time, and the standard calculation assumes smooth gas.

A weak field wins because its opponent disappears. On large scales, squeezing the gas means squeezing the light with it. On small scales the light leaks away, and the field faces only the gas’s feeble pressure. The clumps are too small to see directly; their trace is earlier recombination.

The field was stronger at recombination than it is today. “A hundred billion times weaker than Earth’s” is the present-day figure.

## Limitations and assumptions

- Strong signal depends on the measurement it is meant to explain.
- Journal version not compared.
- Simulation boxes are small; repeat runs scatter widely. Main results use the average of five runs.
- Only one field type is tested: untwisted, with most energy on small scales.
- Weak fields are interpolated, never simulated.
- Newer ACT, SPT and DESI data arrived after submission. ACT’s toy-model test found no detection of clumping. An October 2026 electron-clump search found none on scales larger than these simulations.
- Changing recombination also lowers the matter fraction, which supernovae do not prefer.
- DD-1 covered the cosmic ruler, why Planck measures an angle, and how a weak field clumps the gas. It did not cover the fit tables. Those stay on this page from the parent analysis.

## Connections

- Hubble tension hub: [[hubble-tension]]
- Local ladder cross-check: [[hubble-constant-hst-jwst-riess]]
- CMB teaching primer: [[cosmic-microwave-background-primer]]
- Sound-horizon ruler: [[baryon-acoustic-oscillations]]
- DESI expansion history: [[desi-evolving-dark-energy]]
- Another early-universe lever on $H_0$, a different mechanism: [[early-universe-popiii-flash-ionization]]
- Expansion-history map: [[cosmology-expansion-history-and-structure]]
- No new concept page. Primordial magnetic fields stay on this page and [[hubble-tension]] until a second paper shares the question.

## Deep dives

- DD-1, 2026-12-28: what the cosmic ruler is and where it is stamped; why galaxy “pairs” measure a shell that holds many galaxies; why Planck measures an angle and not a length; how a weak field clumps the gas once light leaks out on small scales. Clarifications folded above.

## Open questions

- Does a rerun on the newest CMB and DESI data, quoted without SH0ES, still prefer a field?
- Do simulations at 1–4 picogauss replace the interpolation?
- Do fine-scale CMB maps match the standard model well below the predicted one-to-three-percent difference?
- Can an independent code reproduce the magnetized-gas histories?

## Sources

- `raw/analyses/2026-12-28_doi-10.1038-s41550-025-02737-x_primordial-magnetic-fields-hubble-tension.md`
- `raw/analyses/2026-12-28_doi-10.1038-s41550-025-02737-x_primordial-magnetic-fields-hubble-tension_DD-1_2026-12-28.md`
