---
tags: [papers, gravitational-waves, ligo, gwtc, black-holes]
last_updated: 2026-12-25
status: analysis-ingest
related_papers: [horizon-direct-wave-gw250114, ligo-frequency-dependent-squeezing, lvk-o4a-cosmological-gwb]
source_analysis: "raw/analyses/g_2025-09-10_doi-10.3847-2041-8213-ae2c74_gwtc-4-catalog.md"
---

# GWTC-4.0: Updating the Gravitational-Wave Transient Catalog with Observations from the First Part of the Fourth LIGO-Virgo-KAGRA Observing Run

**One-line summary:** LVK (*ApJL* 1004, L22, 2026; DOI 10.3847/2041-8213/ae2c74; arXiv:2508.18082) add 128 O4a candidates with $p_{\mathrm{astro}} \ge 0.5$, study 86 in detail, and bring the catalog to 218 events. The two loudest binary black holes have SNR 42.1 and 33.7. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** catalog Letter. Legacy import; spot-checked against the abstract and digests, not a line-by-line paper read. Relativity tests for GW230814 live in a companion paper, *ApJL* 1004, L23 (2026), arXiv:2509.07348.
- **Counts.** O4a ran from May 2023 to January 2024, plus a short engineering run. Four search pipelines produced 1,382 candidates with FAR below 2 per day. After vetoes, 128 have $p_{\mathrm{astro}} \ge 0.5$. Eighty-six with FAR $< 1$ per year get detailed parameters. Combined with GWTC-3.0’s 90, the catalog totals 218.
- **Masses.** Median component masses among the 86 run from $5.79\,M_\odot$ (GW230627_015337) to $137\,M_\odot$ (GW231123_135430). That range covers either black hole in a pair, not only the heavier one. GW231123 was probably the most massive pair. Two likely neutron-star–black-hole mergers: GW230518_125908 and GW230529_181500. GW230529 has a neutron star with a $2.5$–$4.5\,M_\odot$ companion.
- **GW230814_230901.** SNR 42.1, LIGO Livingston alone. Source-frame masses $33.6^{+2.8}_{-2.2}$ and $28.3^{+2.1}_{-3.0}\,M_\odot$. $\chi_{\mathrm{eff}} = -0.01^{+0.06}_{-0.08}$. Luminosity distance about $0.28^{+0.17}_{-0.13}$ Gpc. Sky localization is poor (about 26,000 square degrees). The companion paper finds that most relativity tests agree with GR. A few ringdown hints match what realistic detector noise produces.
- **GW231226_101520.** SNR 33.7, seen in Hanford and Livingston. Masses $40.1^{+4.4}_{-2.9}$ and $35.0^{+3.2}_{-4.9}\,M_\odot$. $\chi_{\mathrm{eff}} = -0.09^{+0.09}_{-0.10}$, with 93% probability below zero. Distance about $1.2^{+0.2}_{-0.4}$ Gpc. Waveform overlaps with minimally modeled reconstructions sit at $0.96$–$0.99$.

## Physical intuition

A catalog is a population census. Doubling the event count widens the mass range and starts to show which binaries look like isolated stellar pairs and which look like dynamical mergers in clusters. A loud, clean waveform is a microscope on one merger. It is not, by itself, a new test of general relativity; that work sits in the companion paper.

## Limitations and assumptions

- Legacy analysis, spot-checked. Main counts and the two loud events’ masses, spins, and distances matched the paper at correction.
- Part 3 of the source chat stops mid-sentence.
- One-detector GW230814 cannot localize the host.

## Connections

- Horizon-direct-wave reading of a later loud event: [[horizon-direct-wave-gw250114]]
- Detector noise engineering that sets what this catalog can hear: [[ligo-frequency-dependent-squeezing]]
- Cosmological gravitational-wave background null, a different LVK product: [[lvk-o4a-cosmological-gwb]]
- Waveform-as-instrument map: [[gravitational-wave-strong-field-probes]]
- No new concept page.

## Open questions

- Do O4b and later catalogs confirm the wider mass range and the NSBH candidates?
- Can a multi-detector rerun of GW230814-class events shrink the sky area enough for electromagnetic follow-up?

## Sources

- `raw/analyses/g_2025-09-10_doi-10.3847-2041-8213-ae2c74_gwtc-4-catalog.md` — legacy AI analysis, corrected and spot-checked
