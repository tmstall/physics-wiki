# LINT_REPORT_2026-12-25

Full AGENTS lint after the 2026-12-25 ingest. Twenty-five successes this run (5 in batch 1, then 20 after `ingest all, no need to pause`). Light lint ran after the first ten successes. Queue empty.

## Catalog
- Papers on disk: **335** (index header 335). Before this run: 310.
- Concepts: **62** (index header 62). No new concept file.
- Synthesis files: **19** = 18 topical hubs + companion [[measurement-threads-1-7-refresher]] (index header 18 + companion). No new hub.
- Each of the twenty-five new slugs appears once in `wiki/index.md`.
- Successes this run: **25**. Skips: 0. Failures: 0.
- READY_QUEUE pending: **0**.
- Inbox root `incoming/md/*.md`: **9**. None of these files is in this ingest queue:
  - `2026-12-21_arxiv-2612.30255_frontier-de-sitter-m-theory.md` and its DD-1 companion. Not queued.
  - `2026-12-22_arxiv-2509.07640-2612.23162_part1of1_milky-way-superbubbles-radcliffe-wave.md` and its DD-1 companion. Not queued.
  - Deep-dive companions for Swingle DD-2, optical time refraction, MG B2016, and magic-angle TBG DD-1 / DD-2. Parents are already ingested. Stage to `raw/` and queue if those sessions should fold.

## Checks
- Orphans against `wiki/index.md`: **0**. Every paper, concept, and synthesis stem is named in the index.
- Broken wikilinks on the twenty-five new paper pages: **0**. Every target resolves.
- Reverse links: each of the twenty-five new slugs appears on at least one hub or cousin page besides its own page, the index, and the log.
- Wiki-wide wikilink scan excluding `wiki/log.md`: unresolved targets **0**. `[[log]]` in `wiki/index.md` resolves to `wiki/log.md`.
- Pre-existing `quantum-jamming` paper/concept slug pair left as-is.
- No new concept stub. No new synthesis hub.
- Legacy-notebooklm-import card applied to 24 of the 25 files. Nanocavity is a normal analysis. Pass tests: no `[unverified]` claim as fact; no Corrections-made mistake as true; DOIs match frontmatter. Primers say they are primers. Spin-foam and entangled-atom pages keep proposal language. AC and rail primers keep the safety warnings.

## Fixes this lint
- [[loop-quantum-cosmology]] one-liner and physical picture now call the bounce a simplified-model proposal, not a derived full-theory result. Reverse links to [[spin-foams-matter-coupling]] and [[atomic-wave-function-entangled-fields]].
- [[hubble-tension]] now records the Riess JWST Cepheid cross-check and the 2025 SPT CMB $H_0$ without treating either as a close of the mismatch.
- [[black-hole-interiors]] now points at the proposal primers for bounce and white-hole claims.
- Index row for [[loop-quantum-cosmology]] no longer reads as settled bounce cosmologies.

## Contradictions and stale claims
- Hubble tension: local ladder ~73 versus CMB ~67. Riess 2024: JWST Cepheids match HST to about 0.03 mag; full HST $H_0 = 73.2 \pm 0.9$. SPT 2025 on the CMB primer: $66.66 \pm 0.60$, 6.2σ from SH0ES. The pages agree that the mismatch remains.
- Loop quantum cosmology: older hub language treated a bounce as typical. After this lint, the concept page and the two primers agree that the bounce is a proposal of simplified models.
- Nanocavity polaritons: ~4 fJ is an inferred useful-light estimate. Classical thousands of polaritons. Blockade not demonstrated. Follow-up ~100 aJ is the authors’ later device.
- GWTC-4.0: catalog census. Relativity tests for GW230814 live in the companion paper. Most tests agree with GR; ringdown hints match noise.
- Graphene Dirac fluid: $\sigma_Q \approx (4 \pm 1)\,e^2/h$. Digest does not say total versus per electron type. High-temperature return of $L$ to $L_0$ stays unverified and is labeled that way.
- Sgr B2: unreviewed preprint. No widespread YSOs. CMZ efficiency puzzle is not declared solved.
- ODIN: published abstract numbers kept. Preprint occupation-by-redshift noted as digest values. COSMOS +10% bias left out as unverified.
- Fluid of light: wiki DOI is 10.1103/s58b-3mmx. The chat’s Nature Physics link belonged to a different paper.
- Electrical primers from batch 1: neutral, rails, and overhead wires stay unsafe to touch.
- Islands: Rubin/JWST cooler primer joins Life 2.0, HWO, and the Tesla tactile sensor. Four pages, several reader questions. Graduation is not proposed. Electrical-engineering shelf from batch 1 still awaits a graduation decision; not applied.

## Concept gaps (proposals, no stubs)
- Do not add an exciton or phonon concept for one teaching primer. Existing condensed-matter pages already carry the experiments.
- Do not add an OAM concept for one teaching primer. Structured-light papers already sit on the optics pages.
- Do not add a running-coupling concept for one teaching primer.
- Do not add a spin-foam or string-theory concept. Both primers are unconfirmed programs.
- Do not add a nanocavity-polariton concept until a second paper shares the switching question.
- Do not add a Dirac-fluid concept for one graphene transport paper.
- Instrumentation shelf does not share one reader question. Graduation is not proposed.

## Verdict
- **PASS**
