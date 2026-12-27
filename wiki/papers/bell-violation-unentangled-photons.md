---
tags: [papers, quantum-foundations, bell-tests, quantum-optics, interference]
last_updated: 2026-12-26
status: analysis-ingest
related_papers: [certified-randomness-amplification, quantum-jamming, feynman-path-integral-single-photons]
source_analysis: "raw/analyses/2026-12-26_doi-10.1126-sciadv.adr1794_bell-violation-unentangled-photons.md"
---

# Four-Photon Interference, and a Disputed Bell Claim

**One-line summary:** Wang et al. (*Science Advances* 11, eadr1794, 2025; DOI 10.1126/sciadv.adr1794; arXiv:2507.07756) show deep four-photon interference from two indistinguishable origins. The paper also reports a Bell score above 2 without calling the kept photons entangled. That Bell violation is disputed and is not an established result.

## Key claims and results

- **Paper:** experimental quantum-optics Letter with a foundational claim attached. The analysis read arXiv v1 in full, including Methods and appendices. The journal text was not compared. Three arXiv replies dispute the Bell reading. No published author reply was found.
- **The solid result.** Four photons can be born in two ways that leave no record of which crystals fired. Turning two mirrors, one on Alice’s side and one on Bob’s, makes four-photon coincidences common or nearly absent. Counts swing from about 370 a minute down to about 40. The pattern depends on the sum of the two settings. Each side’s own pair counts stay flat. None of the three replies questions this interference.
- **The disputed score.** A Bell test needs two answers on each side. This setup records only one event: both detectors on that side fired. The authors shift a mirror by half a cycle and treat that count as the missing minus answer. They also keep only runs in which all four detectors fire. With that recipe the score is about 2.28, or 2.275 ± 0.057 from the appendix counts. The arithmetic reproduces. What the number means does not follow.
- **Why the violation is not established.** A Bell score above 2 excludes local stories only if every run counts, or the discarded runs are a fair sample, and only if the recorded event is a measurement outcome rather than a change in how many photons were made. Here the mirrors change the chance that the four photons are produced. Runs with fewer than four photons are dropped. An explicit local model matches the counts. A classical wave model, scored with the same recipe, does even better than the experiment. The abstract’s “more than four standard deviations” comes from a selected slice. The same appendix figure gives 2.106 ± 0.046 for the full set, about 2.3 standard deviations above 2.
- **What the authors already grant.** They say they keep only four-photon events, and that the two settings sit on one table, too close to rule out ordinary influence. Those admissions do not settle the design objection.
- **A later, different experiment.** Cieśliński and colleagues propose switching each side’s upper crystal on or off and counting every run. They expect that redesigned test could beat a proper Bell limit. They would credit that result to entanglement in the light before the upper crystals. That proposal is not a result of this paper.

## Physical intuition

Hide the birthplace well enough and two possible histories can cancel, so the four photons are simply not made. That is ordinary quantum interference, and this lab does it cleanly.

A Bell test is a different machine. It asks whether distant answers match more strongly than any local story allows. The score only means something if the misses stay in the count. Keep only the successes, and even ordinary waves can print a number above 2.

## Limitations and assumptions

- The Bell violation is disputed. Do not cite this page as evidence that unentangled photons beat a Bell limit.
- The interference itself is the result that stands.
- Both mirrors sit on one table. Locality is not closed.
- Journal wording was not compared with the arXiv text.
- Whether the unfiltered light is entangled depends on where the source ends and the measurement begins. That point stays contested.

## Connections

- Standard Bell tests and the classical score limit: [[bell-tests]]
- Flat local counts mean the mirrors do not send a message: [[no-signaling]]
- Bell-certified randomness still assumes a proper Bell test: [[certified-randomness-amplification]]
- Foundations map: [[measurement-problem-threads]]
- No new concept page. The interference and the disputed score stay on this page and on [[bell-tests]].

## Open questions

- Does a redesigned test, with crystal on-off settings and every run counted, beat a proper Bell limit?
- Will the authors answer the explicit local model and explain the selected data slice?
- Does the journal text change the scoring or the significance claim?

## Sources

- `raw/analyses/2026-12-26_doi-10.1126-sciadv.adr1794_bell-violation-unentangled-photons.md`
