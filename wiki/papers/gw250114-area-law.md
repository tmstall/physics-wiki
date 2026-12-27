---
tags: [papers, black-holes, gravitational-waves, area-law, kerr]
last_updated: 2026-12-26
status: analysis-ingest
related_papers: [horizon-direct-wave-gw250114, gwtc-4-catalog, entropy-maximization-bh-mergers, ligo-frequency-dependent-squeezing]
source_analysis: "raw/analyses/g_2025-09-10_doi-10.1103-kw5g-d732_gw250114-area-law.md"
---

# GW250114 Area Law and Kerr Ringdown

**One-line summary:** The LIGO-Virgo-KAGRA team (*Phys. Rev. Lett.* 135, 111403, 2025; DOI 10.1103/kw5g-d732; arXiv:2509.08054) tests Hawking's area law and Kerr ringdown on GW250114. The remnant horizon is larger at 4.4 sigma in the main analysis, and at least 3.4 sigma in every cut. This is a different paper from [[horizon-direct-wave-gw250114]].

## Key claims and results

- **Paper:** two-detector LIGO result. Virgo was in maintenance and KAGRA was not taking data. Combined signal-to-noise ratio 80, about three times the 2015 detection at 26. Legacy AI analysis, rewritten from the arXiv text (2026-12-26); journal version not compared.
- **The event.** Signal arrived on 14 January 2025. Original black holes about 33.6 and 32.2 solar masses, spins at most about 0.26. Remnant about 62.7 solar masses, spin 0.68. About 3 solar masses left as gravitational waves. Main waveform model NRSur7dq4; other models agree.
- **The ringing.** Late on, one fading tone is enough. Closer to the merger a second, faster-fading tone is needed, detected at 4.1 sigma. It matches the first overtone expected for a Kerr black hole. Allowing its frequency to drift from the Kerr value, the overtone frequency agrees with Kerr only to about 30%. The overtone's fading rate is not usefully constrained.
- **The area test.** Starting areas come only from the early inspiral. Final area comes only from the late ringing. Everything in between is discarded, because a fit to the whole signal already assumes general relativity and builds in the area law. Leaving out the two loudest cycles, the final area is larger at 4.4 sigma. Across all the cuts they tried it holds to at least 3.4 sigma. A two-tone version gives 3.6 sigma. Similar tests on the 2015 event reached about 2 sigma with less cautious assumptions.
- **Size of the increase.** Putting the paper's full-signal masses and spins into its area formula gives roughly 237,000 km² before and 373,000 km² after, an increase of a little under 60%. This arithmetic is Claude's, not a figure quoted by the paper.

## Physical intuition

A settled uncharged black hole should be described by mass and spin alone. Two ringing tones must then agree on one mass and one spin. The area law says the remnant horizon cannot be smaller than the two original horizons combined. Measuring the start from the inspiral and the end from the ringing keeps the loud merger from writing the answer in advance.

## Limitations and assumptions

- The test does not assume the area law, but it does assume a nearly circular orbit, general relativity away from the merger, and Kerr black holes at the start and end.
- Black holes that broke one of those conditions could show up as a mismatch between the early and late parts. None is seen. That is not the same as ruling out every exotic object.
- Agreement to about 30% is a loose limit on one tone's frequency, not a precision test.
- The roughly 60% area increase is worked out from the paper's masses and spins. The paper does not quote that percentage.

## Connections

- Different GW250114 paper, linked both ways: [[horizon-direct-wave-gw250114]] reads a claimed plunge wave near twice the horizon spin frequency. This page is the LVK area-law and Kerr-ringdown test.
- Catalog neighbor: [[gwtc-4-catalog]]
- Remnant-spin heuristic: [[entropy-maximization-bh-mergers]]
- Concepts: [[black-hole-thermodynamics]], [[hawking-radiation]]
- Synthesis: [[gravitational-wave-strong-field-probes]]

## Open questions

- Will a later event pin the overtone frequency tighter than about 30%?
- Can the same inspiral-versus-ringdown split be repeated on a three-detector event?

## Source

- legacy AI analysis, rewritten from the arXiv text (2026-12-26); journal version not compared
- `raw/analyses/g_2025-09-10_doi-10.1103-kw5g-d732_gw250114-area-law.md`
