---
tags: [papers, primer, instrumentation, rubin, jwst, cryocooler, islands]
last_updated: 2026-12-25
status: primer-ingest
related_papers: [hwo-high-resolution-imager, life2-telescope-array-biosignatures]
source_analysis: "raw/analyses/2025-10-11_primer_rubin-optics-jwst-cryocoolers.md"
---

# Rubin Observatory Optics and the JWST Cryocooler

**One-line summary:** Primer, not a journal paper. Rubin’s three-mirror design puts a 3.5-degree field on a 3.2-gigapixel camera. JWST’s MIRI needs an active cooler: a three-stage pulse-tube pre-cooler plus a Joule–Thomson stage, with two separate helium loops. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Source:** 11 Oct 2025 learning chat, corrected against observatory pages and two MIRI cooler papers on 25 Dec 2025.
- **Rubin optics.** Modified Paul–Baker three-mirror anastigmat. The 8.4 m primary is annular and monolithic; the outer ring is M1 and the inner surface is M3. M2 is a 3.4 m convex mirror of low-expansion glass. All three surfaces are general aspheres. Collecting area is about 35 m², like a clear 6.7 m mirror. Field of view 3.5 degrees, about 9.6 square degrees, roughly 48–49 Moons. Camera: 3.2 gigapixels, filters $ugrizy$, usually about 30 s per visit. Rubin takes images only; it has no spectrograph. It surveys the visible southern sky every few nights. First images were released in June 2025.
- **Rubin corrections that matter.** The telescope has a dome. The primary is one of the largest single-piece mirrors, not the largest. Casting began in 2008; final polish ended in February 2015. About 800 visits per sky point, not 1,000.
- **JWST cooling split.** The five-layer sunshield passively cools most of the telescope to about 40 K, enough for NIRCam, NIRSpec, and NIRISS. MIRI, at 5–28 µm, needs about 6–7 K.
- **MIRI cooler.** Three-stage pulse-tube cooler pre-cools helium to about 14–18 K. A second, separate helium loop then expands through a Joule–Thomson throttle and holds MIRI near 6–7 K. Helium cools on expansion only if it starts below roughly 45 K. Heat is dumped on the warm spacecraft bus and radiated to space. Two pumps, each with opposed pistons. Power comes from one five-panel solar array of about 2 kW.
- **Unverified.** Cooler electrical power (the chat’s 100–200 W is probably too low), cooling power at 6 K (tens of milliwatts is typical for the design; no exact figure confirmed), pump frequency, vibration level, and ground test-cycle counts.

## Physical intuition

Rubin is a survey camera. Three mirrors cancel the aberrations that would smear a wide field, so one exposure covers tens of Moons. Depth per field is modest; speed and sky coverage are the point.

JWST’s cooler is a heat pump with a hard starting condition. The pulse-tube stage gets helium cold enough that a throttle can finish the job. Two helium supplies keep the pre-cooler and the instrument loop from sharing one circuit.

## Limitations and assumptions

- Teaching primer. Spot-checked. Not an observatory operations manual.
- Several cooler numbers stay unverified.
- Suggested instrument pages in the source were not created.

## Connections

- Other space-telescope concept, flagship imager rather than a survey camera: [[hwo-high-resolution-imager]]
- Distributed biosignature array, a different architecture: [[life2-telescope-array-biosignatures]]
- Islands instrumentation shelf. Rubin plus JWST cooler is a teaching page, not a new mission-concept cluster.
- No new concept page.

## Open questions

- What published figures close the unverified MIRI cooler power and vibration numbers?
- How Rubin’s first survey years compare with the 800-visit design load.

## Sources

- `raw/analyses/2025-10-11_primer_rubin-optics-jwst-cryocoolers.md` — legacy AI analysis, corrected and spot-checked
