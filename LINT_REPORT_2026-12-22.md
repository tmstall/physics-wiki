# LINT_REPORT_2026-12-22

Full AGENTS lint after the 2026-12-22 ingest. Twelve successes this run. Light lint already ran after the first ten. Queue empty.

## Catalog
- Papers on disk: **310** (index header 310). Before this run: 298.
- Concepts: **62** (index header 62). No new concept file.
- Synthesis files: **19** = 18 topical hubs + companion [[measurement-threads-1-7-refresher]] (index header 18 + companion). No new hub.
- Each of the twelve new slugs appears once in `wiki/index.md`.
- Successes this run: **12**. Skips: 0. Failures: 0.
- READY_QUEUE pending: **0**.
- Inbox root `incoming/md/*.md`: **7**. None of these files is in `raw/analyses/`, so ingest did not fold them:
  - `2026-12-21_arxiv-2612.30255_frontier-de-sitter-m-theory.md` and its DD-1 companion. Not queued.
  - Deep-dive companions for Swingle DD-2, optical time refraction, MG B2016, and magic-angle TBG DD-1 / DD-2. Parents are already ingested. Stage to `raw/` and queue if those sessions should fold.

## Checks
- Orphans against `wiki/index.md`: **0**. Every paper, concept, and synthesis stem is named in the index.
- Broken wikilinks on the twelve new paper pages: **0**. Every target resolves.
- Reverse links on the hubs and cousins this run extended: present for the twelve new pages, including [[dual-agn]], [[supermassive-black-hole-binaries]], [[strong-gravitational-lensing]], [[dynamical-friction]], [[epsilon-near-zero]], [[fieldoscopy]], [[dark-matter-detection-channels]], [[ultrafast-optics-and-solid-state-emitters]], [[condensed-matter-topology-fractionalization]], [[black-hole-feedback-and-changing-look-agn]], [[cosmology-expansion-history-and-structure]], [[multi-agent-collective-ai]], and [[entropic-information-gravity]].
- Wiki-wide wikilink scan: unresolved targets are `[[wikilinks]]` inside `wiki/log.md` (the convention named as a token). `[[log]]` in `wiki/index.md` resolves to `wiki/log.md`. Pre-existing. Not from this run.
- Pre-existing `quantum-jamming` paper/concept slug pair left as-is.
- [[perfect-monitor-surface-sensing]] stays Islands. Outbound link is [[index]]. No second diffusion-sensing paper shares the question.
- One-way cousin links from the new pages are different-question pointers (Life 2.0 versus HWO; NVIDIA memo versus Kokotajlo podcast; TMD fractionalization versus bilayer MoS₂ 2p; modified-gravity rotation pages versus LEDA dynamical mass). Left one-way on purpose where the cousin is a different reader question.
- No new concept stub. No new synthesis hub.

## Fixes this lint
- [[mg-b2016-compact-dual-agn]] one-line summary called the pair “the tightest confirmed pair that far back,” while the same page, [[dual-agn]], and [[black-hole-feedback-and-changing-look-agn]] keep the dual-engine reading at about 3σ. The one-liner now matches that limit.
- [[swingle-large-n-mera-holography]] `related_papers` now includes [[algebraic-quantization-gravity-null-cone]], which the body already linked.
- [[entropic-information-gravity]] `related_papers` now includes [[swingle-large-n-mera-holography]], which the body already linked as a tensor-network neighbor.

## Contradictions and stale claims
- Magic-angle TBG: half-filling insulators and hole-side superconductivity near 1.1° are the reproduced phenomena. The Mott label and the pairing mechanism stay contested. Half filling is two electrons per moiré cell, not the textbook one-electron Mott count. [[condensed-matter-topology-fractionalization]] and [[supermoire-trilayer-graphene-sc]] treat the 2018 papers as the founding bilayer platform, not as a settled Mott or pairing result.
- MG B2016+112: dual-engine reading at about 3σ. Masses unsettled. A consistent recipe gives about 1:18. [[supermassive-black-hole-binaries]] calls it a dual-AGN confirmation candidate, not a bound binary.
- LEDA 4014647: dark-matter-rich and not trail-born. Interloper versus progenitor stays open. DF2/DF4/DF9 “appear to lack dark matter” on the paper page; the wiki has no separate DF2 page that upgrades that to a settled absence.
- Optical time reflection: preprint ingest. Opposite-helicity control missing. *Science* text unread. Index drop of about 0.65 is the analysis fit, not a measured step.
- Swingle MERA: discrete Ryu–Takayanagi equality follows from large $N$ plus strong mixing. MERA-as-AdS stays contested. The page does not say the network is the bulk geometry.
- QCD axion tutorial: teaching dive, not a detection and not a new bound. [[dark-matter-detection-channels]] and [[nuclear-dense-matter-precision]] keep that limit. The $\eta'$ and the axion share the anomaly and not the same susceptibility.
- Kokotajlo podcast: credences, not measurements. [[multi-agent-collective-ai]] files it as Thread G. No operational incident detail.
- HWO HRI: architecture credible. Quoted 9.35 mas pixel and radiator story fail a check of the paper’s own numbers. Islands instrumentation, next to Life 2.0 and the Tesla tactile-sensor patent. Three papers, three reader questions.
- EUV silicon craters: repeatable depths. Molecular dynamics misses by 2.5–3×. Defocus claim sits awkwardly with the dose rule. Lite analysis; supplement unread.
- Bilayer MoS₂ 2p: unreviewed preprint. g-factor sign flip is the strong identification. Anticrossing evidence is weaker.
- Perfect monitor: optimal linear readout counts the skin. Sphere variance 5/6 and 7/10. Optimality is inside linear, time-uniform readouts.
- Mechanistic indicators: lite digest; figures not viewed. Three tiers plus a motley mix. The page does not say the paper proved that LLMs understand. Islands ML, not multi-agent.
- No directive card matched. The quantised-inertia card was not in this queue.

## Concept gaps (proposals, no stubs)
- Do not add a MERA / Ryu–Takayanagi concept for one 2012 conceptual paper.
- Do not add a magic-angle TBG concept while the Mott and pairing labels stay contested; the paper page and the moiré stack already carry the platform.
- Do not add a time-varying-media concept until a second paper shares the question. [[epsilon-near-zero]] already holds the switching lever.
- Do not add a diffusion-sensing concept for one theory paper.
- Do not add an LLM-understanding concept for one lite philosophy digest.
- Do not add a dual-AGN mass-ratio concept; [[dual-agn]] already holds the 3σ reading and the unsettled masses.
- Instrumentation shelf (Life 2.0, HWO, Tesla tactile sensor) does not share one reader question. Graduation is not proposed.
- Machine-learning Islands shelf now holds three papers with three reader questions. Graduation is not proposed.

## Verdict
- **PASS**
