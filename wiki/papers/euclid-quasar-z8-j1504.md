---
tags: [papers, quasars, euclid, high-redshift, black-holes]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [euclid-high-z-quasar-census, direct-bh-mass-lrd-abell2744, direct-collapse-black-holes-local-lw, early-universe-popiii-flash-ionization, glimpse-17775-cocoon]
source_analysis: "raw/analyses/2026-11-25_doi-10.1051-0004-6361-202662243_euclid-quasar-z8-j1504.md"
---

# Euclid’s First Quasar Past Redshift 8 Is Coasting

**One-line summary:** J1504+6252 at $z=8.129$ is a luminous quasar about 625 million years after the Big Bang, with a single-epoch black-hole mass near $3.6\times10^8\,M_\odot$ that is feeding at only about a quarter of Eddington — a record, not a measured seed. Wolf, Belladitta, Yang et al., *A&A* (2026).

## Key claims and results

- **Paper:** J. Wolf, S. Belladitta, D. Yang, and the Euclid Consortium, “Euclid: Discovery of a quasar at $z = 8.13$ hosting a 360-million-solar-mass black hole,” *Astronomy & Astrophysics* **715**, A356 (2026). DOI [10.1051/0004-6361/202662243](https://doi.org/10.1051/0004-6361/202662243). Received 27 Jul 2026, accepted 8 Oct 2026. Open access. The analysis read the main text and appendices; figures were taken from captions because the image host was blocked.
- Selection: invisible in the optical, bright in the infrared, the Lyman-break signature, in Euclid’s first 3,644 square degrees. All three independent quasar selectors flagged it. Confirmation is a cost ladder: Keck, Hubble slitless spectroscopy (grism chosen from the photometric redshift), the Large Binocular Telescope, then JWST. Nickname in the press material: Dún Aonghasa.
- Systemic redshift from the *narrow* H$\beta$ component is $8.129 \pm 0.005$. The narrow oxygen doublet is not detected. A 150 km/s systematic covers the usual narrow-line offset. On the paper’s cosmology that is about 624–630 million years after the Big Bang, about 39 million years earlier than the previous record ($z=7.77$ from the Euclid census). The carbon line is blueshifted by about 3,500 km/s and is not a rest-frame marker. A brown-dwarf impostor is ruled out by broad lines and a quasar continuum. No deflector within 5 arcseconds; modest unresolved lensing is still possible.
- Benchmark mass uses Vestergaard & Peterson (2006) on intermediate-plus-broad H$\beta$ (combined width $3{,}160 \pm 270$ km/s) and the 5100 Å continuum: $\log_{10}(M_{\rm BH}/M_\odot) = 8.56$, about 360 million solar masses. Four other calibrations (two more on H$\beta$, two on Mg II) span 210–780 million. Statistical error is under 0.1 dex. The total error is about 0.4 dex and is the calibration, not the noise. Mg II, fit on its own at about 3,740 km/s, lands in the middle and supports counting the intermediate component as broad-line gas. Dropping that component and using only the ~7,800 km/s broad piece would jump the mass by about 0.8 dex. The “massive and sub-Eddington” reading would get stronger, not weaker.
- Bolometric luminosity about $10^{46.08}$ erg/s (roughly $3\times10^{12}\,L_\odot$). Eddington ratio 0.26 on the benchmark, range 0.12–0.44. That is the low edge of the known $z>6$ quasar pile, which hugs 0.3–1.
- Growth tracks are toys. Continuous Eddington growth at 10% efficiency from $z=20$ needs a seed of order $10^5\,M_\odot$ (the paper says about 100,000; a recomputation gives about 50,000, same order inside the mass error). A 50% duty cycle pushes the seed to about 4 million solar masses, past typical direct-collapse masses. Super-critical inflow can let a stellar remnant work. A published 5,000-solar-mass primordial seed also reaches the mass. The paper says the object does not discriminate. A 30% change in duty cycle or efficiency moves the seed by more than a decade. At quarter of Eddington *now*, the hole could not have been built at the present rate, so an earlier faster phase is required. An Eddington twin would be about 1.46 magnitudes brighter (infrared magnitude near 21.5), inside Euclid’s reach. The forecast for the searched area is 2–6 redshift-8 quasars, and 8–23 survey-wide. That count is a plausibility argument from one object.

## Physical intuition

A quasar this early is a finished engine, not a seed caught in the act. The spectrum looks like an ordinary quasar at a third of the Universe’s present age: sharp absorption cliff, broad hydrogen, carbon, magnesium, a blue disk. The new fact is the throttle. Brightness says how hard it is eating *today*. Mass says how much it has already eaten. A heavy hole at quarter throttle is a truck that is now coasting. The tank was filled earlier, likely while the engine was dusty and faint. Euclid is good at finding the coasting ones because they are still infrared-bright. The ones still flooring the pedal should be brighter and are the prediction.

The mass is a calibrated speedometer, not a weighing. Nearby reverberation mapping taught a formula that turns line width and a luminosity into a mass. At redshift 8 you cannot re-map the orbit. You reuse the formula. The factor-of-four spread across calibrations is the honest error bar.

## Limitations and assumptions

- Single-epoch masses extrapolate a low-redshift radius–luminosity relation and a geometry factor. The paper says the calibration dominates.
- Redshift is from narrow hydrogen, not the usual oxygen line. The offset is too small to threaten the record. It matters for absorber work.
- Growth curves hold efficiency, Eddington ratio, and duty cycle fixed, start at redshift 20, and ignore feedback and spin-up. The paper calls them toys.
- Bolometric corrections are local. They can move the Eddington ratio by tens of percent. They do not turn 0.26 into order-unity across the calibration range.
- One object does not define the redshift-8 feeding distribution. Host mass, the carbon outflow, the proximate absorber, and the missing oxygen lines are deferred.
- A minor formula slip: the text’s super-critical efficiency at three times Eddington is written as 0.033 and quoted as 0.070. The curves match the self-consistent definition. The record does not move.

## Connections

- The Euclid $z>7$ census this object extends past redshift 8: [[euclid-high-z-quasar-census]]
- A dynamical mass at similar epoch, different method: [[direct-bh-mass-lrd-abell2744]]
- Heavy-seed channels that this spectrum does not select among: [[direct-collapse-black-holes-local-lw]], [[early-universe-popiii-flash-ionization]]
- A cocooned early hole, not this bare quasar: [[glimpse-17775-cocoon]]
- Synthesis: [[black-hole-feedback-and-changing-look-agn]]

## Open questions

- Do later Euclid redshift-8 quasars cluster at high or low Eddington ratio, and do any sit near infrared magnitude 21.5?
- Does an ALMA host redshift from ionized carbon land within about 150 km/s of 8.129?
- Is the hole overmassive relative to its host, the way some slightly lower-redshift JWST results suggest?

## Source

- `raw/analyses/2026-11-25_doi-10.1051-0004-6361-202662243_euclid-quasar-z8-j1504.md`
