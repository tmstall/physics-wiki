# LINT_REPORT_2026-11-28

Full AGENTS lint after the headless ingest. Ten successes land on the 10-page boundary, so this is the one lint (no separate light lint). Queue empty.

## Catalog
- Papers on disk: **298** (index header 298). Before this run: 288.
- Concepts: **62** (index header 62). No new concept file.
- Synthesis files: **19** = 18 topical hubs + companion [[measurement-threads-1-7-refresher]] (index header 18 + companion). No new hub.
- Each of the ten new slugs appears once in `wiki/index.md`.
- Successes this run: **10**. Skips: 0. Failures: 0.
- READY_QUEUE pending: **0**.
- Inbox root `incoming/md/*.md`: **1** (`2026-11-08_doi-10.1007-jhep08-2026-106_gluon-production-cgc-bcfw.md`). That file already has a wiki page from 2026-11-15 and was not in this queue. It was not ingested again.

## Checks
- Orphans against `wiki/index.md`: **0**. Every paper, concept, and synthesis stem is named in the index.
- Broken wikilinks on the ten new paper pages: **0**. Every target resolves to a paper, concept, or synthesis page. [[hawking-page-weak-coupling]] now resolves from [[spinless-modular-bootstrap-large-c]].
- Reverse links on the hubs this run extended: present for [[color-centers]], [[chemistry-biotech-methods]], [[ultrafast-optics-and-solid-state-emitters]], [[black-hole-thermodynamics]], [[black-hole-evaporation-energy-conditions]], [[entropic-information-gravity]], [[black-hole-feedback-and-changing-look-agn]], [[nuclear-dense-matter-precision]], [[high-energy-astrophysics-multimessenger]], and the closest cousins [[euclid-high-z-quasar-census]], [[eta-prime-mesic-nucleus]], [[supernova-onion-expansion]].
- Wiki-wide wikilink scan: unresolved targets are `[[wikilinks]]` inside `wiki/log.md` (the convention named as a token) and `[[log]]` in `wiki/index.md` (the activity-log pointer; prior lints already treated it as a soft exclusion). Pre-existing. Not from this run.
- One-way cousin links from the new pages are different-question pointers (auroral rulers, modified gravity, 1d anyons, birthmarks, droplets, ultrafast chemistry cousins, SiV, Page curves, de Sitter deep dive, far-from-equilibrium thermo, geodesic tessellation, gravity-from-entropy, relative-entropy Einstein equations, LRD mass, local DCBH, Pop III, GLIMPSE, gluon recursion, X(2370), Yang–Mills existence, ice-core $^{60}$Fe, magnetar SLSN, failed-supernova neutrinos). [[spinless-modular-bootstrap-large-c]] says [[black-hole-thermodynamics]] does not gain a new area law. [[algebraic-quantization-gravity-null-cone]] points at [[hawking-page-weak-coupling]] as a phase diagram, not a quantization. Left one-way on purpose.
- No new concept stub. No new synthesis hub.

## Contradictions and stale claims
- Lunar tides: the page says there is no detection. The cross column is the Moon-tilt column divided by three. Formal floors are not a measured 45-degree tide.
- Water: singlet atomic oxygen is the assignment. Both hydrogens leaving as atoms is energetically open and not coincidence-confirmed. [[chemistry-biotech-methods]] keeps that limit.
- NV: the mechanism is temperature-flat tunneling from nitrogen. Absolute times are a two-sample fit, not a measured pair clock.
- Modular slope: $1/\Lambda_V \approx 9.1266$. It does not reach the BTZ line $c/12$.
- Hawking–Page: the quartic coefficient is negative in this computation, with margin. The page calls it a computation, not a proof that one first-order line runs to strong coupling. The pure-YM diagram-class mismatch is disclosed and does not flip the $\mathcal{N}=4$ sign.
- Null-cone gravity: $A/4$ and $106/45$ are bookkeeping checks. Finite diamond states are conditional on trace-level gluing. The page does not say the Hilbert space is proved finite. Not filed under modified gravity. [[entropic-information-gravity]] and [[black-hole-thermodynamics]] repeat that limit.
- Euclid J1504: $z=8.129$ is the record. The mass is a calibration range around the $3.6\times10^8\,M_\odot$ benchmark. Coasting is one object. Seed toys do not choose a channel. Not a duplicate of the 31-quasar census.
- ATLAS: 3.5σ is a systematic-limited shape excess. The rate factor ~2.3 sits inside a theory band of about twenty. Strangeness and charm were not counted. [[nuclear-dense-matter-precision]] does not call it an instanton discovery.
- Cas A: one grain family per clump is the solid result. The shell-merger reading is qualitative, with a thin depth margin. Warm-dust masses are floors and are not added to the cold-dust budget.
- No directive card matched. The quantised-inertia card was not in this queue.

## Concept gaps (proposals, no stubs)
- Do not add an instanton concept for one unconfirmed excess.
- Do not add a geodesy concept for one simulation paper.
- Do not add a Cas A dust concept until a second remnant shares the grain-family question.
- Do not add a “finite diamond” concept while the finiteness step is conditional.

## Verdict
- **PASS**
