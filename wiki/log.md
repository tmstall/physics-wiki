# Wiki activity log

Append-only. Newest entries at the bottom.

---

## [2026-07-31] ingest | Batch 1 — quantum clocks, massive cats, superradiant laser

Ingested four analyses from `raw/analyses/` (left `Quantum Jamming.md` for a later batch).

### Papers created
- `wiki/papers/time-goes-quantum.md` — from *Time Goes Quantum.md*
- `wiki/papers/quantum-proper-time-ion-clocks.md` — from *Quantum Proper Time Goes Live in Ion Clocks.md*
- `wiki/papers/massive-tunneling-schrodinger-cats.md` — from *Quantum Tunneling…608-Dalton…*
- `wiki/papers/collective-superradiant-lasing.md` — from *The Atom-Synchronized Clock…* (Reilly et al. PRL 2026)

### Concepts created
- Quantum relativity / ion metrology: `quantum-proper-time`, `second-order-doppler-shift`, `optical-ion-clocks`, `motional-squeezing`, `ramsey-interferometry`
- Cold atoms: `collective-tunneling`, `noon-states`, `optical-lattices`, `mott-insulator`
- Active clocks: `superradiance`, `cavity-pulling`, `active-atomic-clocks`

### Index
- Created `wiki/index.md` as master catalog

### Notes / caveats
- Writing kept intuition-first and math-light per AGENTS.md.
- Several analyses note reconstructed details without full PDF verification; paper pages mark provisional numerical claims.
- Cross-links established between the two proper-time ion-clock papers; Ramsey page links all three sensing papers.
- Empty root-level `index.md` / `log.md` left untouched; schema lives under `wiki/`.

---

## [2026-07-31] ingest | Batch 2 — six analyses (jamming, randomness, cosmology, soft matter, ISR)

Ingested remaining + newly dropped analyses in `raw/analyses/`.

### Papers created
- `wiki/papers/quantum-jamming.md` — multipaper jamming / monogamy / ONS debate
- `wiki/papers/certified-randomness-amplification.md` — ETH loophole-free Bell randomness amplification
- `wiki/papers/boronate-velcro-synthetic-cells.md` — one-pot MCM protocells
- `wiki/papers/cigars-i-supernova-cosmology.md` — hierarchical SN Ia + TMNRE
- `wiki/papers/cosmos-web-cosmic-web.md` — Hatamnia et al. ApJ 2026 cosmic web to \(z\sim7\)
- `wiki/papers/levinthal-high-pt-isr.md` — ISR high-\(p_T\) thesis chapter (*thin source*: outline only)

### Concepts created
- Foundations/crypto: `quantum-jamming`, `monogamy-of-entanglement`, `no-signaling`, `device-independence`, `bell-tests`, `randomness-amplification`
- Cosmology: `cosmic-web`, `environmental-quenching`, `photometric-redshifts`, `type-ia-supernovae`, `mass-step`, `simulation-based-inference`
- Soft matter: `coacervates`, `dynamic-covalent-chemistry`, `synthetic-cells`
- Particle physics: `high-pt-scaling`, `parton-jets`

### Index
- Rebuilt `wiki/index.md` with themed paper/concept sections; all 10 analyses marked ingested

### Notes
- Bidirectional links between jamming ↔ randomness via Bell / DI / no-signaling; CIGaRS ↔ COSMOS-Web via photo-\(z\) and large photometric samples
- `David Thesis.md` lacks full prose — paper page flagged `analysis-ingest-thin-source`
- Style: intuition-first, active voice, math-light per AGENTS.md

---

## [2026-07-31] ingest | Batch 3 — five papers (GR freeze-in, BH evaporation, SnV SUPER, weak values, WDM)

### Pre-clean
- Scanned new batch files for `![](data:image/png;base64,` images.
- Permanently stripped all such images from:
  - `raw/analyses/frozen gravity.md` (10 images; ~5.7 MB → ~0.2 MB)
  - `raw/analyses/Evaporating Charged Black Holes Avoid Singularities.md` (3 images)
- Other batch files had zero base64 images. Skipped already-ingested files for this clean pass.
- Skipped `Gemini Learnings.md` (not a paper analysis).

### Papers created
- `wiki/papers/frozen-in-gravitational-fields.md`
- `wiki/papers/evaporating-charged-black-holes.md`
- `wiki/papers/snv-super-coherent-excitation.md`
- `wiki/papers/negative-weak-valued-excitation-times.md`
- `wiki/papers/filming-plasma-birth.md`

### Concepts created
- GR/BH: `frozen-in-gravity`, `gravitational-helicity`, `weyl-curvature`, `hawking-radiation`, `null-energy-condition`, `reissner-nordstrom`, `black-hole-interiors`
- Quantum optics foundations: `weak-values`, `group-delay`, `coherent-forward-scattering`
- Solid-state networks: `color-centers`, `super-scheme`, `spin-photon-interface`
- Plasma/HED: `warm-dense-matter`, `xfel-pump-probe`, `inertial-confinement-fusion`

### Cross-links
- Frozen-in ↔ evaporating BH (GR interiors); evaporating BH ↔ quantum-jamming (horizons); weak values ↔ quantum-proper-time (different “quantum time”)

### Index
- Updated paper/concept sections and raw inbox status (15 paper analyses tracked)

---

## [2026-07-31] ingest | Batch 4 — five papers (GW DM, double-copy Hawking, ISR, HOLISMOKES, SPHEREx ice)

### Pre-clean
- Scanned new batch files for `![](data:image/png;base64,` images.
- Permanently stripped all such images from:
  - `raw/analyses/Hawking Radiation from a Charge Shel.md` (20 images)
  - `raw/analyses/High-pT Physics at the CERN ISR.md` (7 images)
- Other batch files had zero base64 images.

### Papers created
- `wiki/papers/gw-induced-fermion-freeze-in.md` — Maleknejad & Kopp PRL 2026
- `wiki/papers/hawking-radiation-charge-shell.md` — double-copy Vaidya/charge shell thermality
- `wiki/papers/high-pt-physics-cern-isr.md` — fuller ISR high-\(p_T\) narrative (links [[levinthal-high-pt-isr]])
- `wiki/papers/holismokes-sn-winny.md` — HOLISMOKES XIX & XX lensed SLSN Winny
- `wiki/papers/interstellar-glaciers-spherex.md` — SPHEREx ice maps

### Concepts created
- DM/GWs: `freeze-in`, `conformal-invariance`, `stochastic-gw-background`, `fermionic-dark-matter`
- Double copy: `double-copy`, `vaidya-spacetime`, `bogoliubov-coefficients`
- Lensing: `strong-gravitational-lensing`, `time-delay-cosmography`, `hubble-tension`, `superluminous-supernovae`
- ISM: `interstellar-ice`, `spherex`, `pahs`, `giant-molecular-clouds`

### Cross-links
- Charge-shell Hawking ↔ existing `hawking-radiation` / evaporating BH cluster
- ISR full paper ↔ thin Levinthal outline + high-pt concepts
- HOLISMOKES ↔ Type Ia SN / Hubble-tension path
- Index now tracks 20 paper analyses

---

## [2026-07-31] synthesis | Two cross-cutting pages filed

### Created
- `wiki/synthesis/quantum-time-across-platforms.md` — ion proper time / SODS / revivals + weak-valued dwell times + massive tunneling NOON Ramsey duration
- `wiki/synthesis/black-hole-evaporation-energy-conditions.md` — evaporating RN + NEC, double-copy charge-shell Hawking, frozen-in topology, jamming side door; agreements and tensions

### Bookkeeping
- Bidirectional links from core papers/concepts back to each synthesis
- `wiki/index.md` Synthesis section populated (was placeholder)

---

## [2026-08-01] ingest | Batch 5 — four analyses (3 new papers + Sorci consolidate)

### Pre-clean
- Stripped `![](data:image/…)` images from:
  - `Ion Clocks Enter the Quantum Proper-Time Regime.md` (3)
  - `Kinetic Barcoding Cracks One-Pot.md` (3)
  - `Lattice Stretch Flips the Switch.md` (6)
- `Loki - Early Accreted VMP Stars.md`: zero data images

### Papers
- **Consolidated:** Sorci et al. *Quantum Signatures of Proper Time…* PRL 136, 163602 (2026) into existing [[quantum-proper-time-ion-clocks]] (full DOI/arXiv + dual analysis sources; not a second paper page)
- **New:** [[kinetic-barcoding-cas13a]], [[siv-hydrostatic-strain-symmetry]], [[loki-early-accreted-vmp]]

### Concepts created
- Diagnostics: `cas13a`, `kinetic-barcoding`, `droplet-microfluidics`
- Diamond strain: `silicon-vacancy`, `hydrostatic-strain` (updated `color-centers`)
- Galactic archaeology: `very-metal-poor-stars`, `chemical-tagging`, `galactic-accretion`

### Cross-links
- SiV ↔ SnV / color centers; Loki ↔ COSMOS-Web assembly narrative
- Index + log updated

---

## [2026-08-01] ingest | Batch 6 — seven papers + List1 extract / List2 defer

### Pre-clean
- Stripped data:image markdown from `Magnesium Hijacks the Benzidine Rearrangement.md` (3) and `Photonic Supersolid.md` (8)
- Lists had zero base64 data images

### Papers created (7)
- Standalone: [[magnesium-benzidine-rearrangement]], [[newton-ksz-force-law]], [[photonic-supersolid]]
- From List1 only: [[plasma-relativistic-amplifier]], [[pre-bang-leftovers]], [[pulsars-satellite-masses]], [[quantum-metallurgy-cdw]]

### Concepts created (~18)
- Chem: benzidine-rearrangement, biaryl-scaffolds
- Gravity/cosmo: ksz-effect, pairwise-velocity, modified-newtonian-dynamics, bouncing-cosmology, primordial-black-holes, particle-horizon
- Photonics: supersolid, exciton-polaritons, bound-state-in-the-continuum
- Laser plasma: relativistic-oscillating-mirror, coherent-harmonic-focus
- CDW: charge-density-wave, kthny-melting, hexatic-phase
- Pulsars: millisecond-pulsars

### Notes
- `List2_Combined_Clean.md` deliberately **not** fully ingested (large remaining set: dark-matter vortices, Shor budget, chondrite dust trap, collapse models, magnon flip-flop, SMBH pairs, etc.) — next batch candidate
- Wiki paper count ~30

---

## [2026-08-01] lint | Stub fold + index rebuild

### Thin stubs
- **Deleted 44** single-paper / low-value concept stubs (content folded into parent papers as plain-language terms where links were scrubbed).
- **Kept 41** multi-paper hubs or synthesis-critical concepts (e.g. quantum-proper-time, black-hole-interiors, hubble-tension, color-centers).

### Index
- Rebuilt `wiki/index.md` by major clusters + final **Islands / Other** section.
- Removed demoted concepts from the catalog; paper count still ~30.

---

## [2026-08-01] ingest | List2 first 10 — batch 7

### Pre-clean
- Scanned all List2 sections for this batch in `raw/analyses/List2_Combined_Clean.md`
- **Zero** `![](data:image/…)` base64 images remaining (List2 already cleaned / IMAGE REMOVED markers only)

### Papers created (10)
1. `wiki/papers/alena-tensor-rotation-dm.md` — Ogonowski Alena Tensor / rotational energy as halo
2. `wiki/papers/shor-algorithm-budget.md` — neutral-atom + qLDPC Shor resource estimate
3. `wiki/papers/chondrite-pressure-bump.md` — single Jupiter dust trap → CC diversity
4. `wiki/papers/collapse-models-clock-precision.md` — Bortolotti et al. collapse noise → clock floor
5. `wiki/papers/spin-flip-flop-saf.md` — magnon mode hop in synthetic antiferromagnet
6. `wiki/papers/ancient-immigrant-lmc-star.md` — SDSS J0715−7334 extreme UMP / LMC
7. `wiki/papers/smbh-inclination-angle.md` — ~20° / ~45° SMBH pairing filter
8. `wiki/papers/aquila-booster-pevatron.md` — LHAASO PeVatron PWN efficiency crisis
9. `wiki/papers/b-meson-fcnc-anomaly.md` — LHCb `B→K*μμ` / `C9` anomaly
10. `wiki/papers/desi-evolving-dark-energy.md` — DESI BAO evolving dark energy

### Concepts created (~17)
- Gravity/DM: `alena-tensor`
- QC: `qldpc-codes`, `neutral-atom-qubits`
- Foundations: `spontaneous-collapse-models`
- Cosmology: `baryon-acoustic-oscillations`, `dark-energy-equation-of-state`
- Galactic archaeology: `ultra-metal-poor-stars`, `population-iii`
- Magnonics: `synthetic-antiferromagnets`, `magnons`
- SMBH dynamics: `dynamical-friction`, `supermassive-black-hole-binaries`
- UHE / PWN: `pevatron`, `pulsar-wind-nebulae`
- Flavor: `flavor-changing-neutral-current`, `wilson-coefficients`
- Planetary: `pressure-bumps`

### Concepts updated (bidirectional)
- `modified-newtonian-dynamics` ↔ Alena Tensor
- `hubble-tension` ↔ DESI / DE equation of state
- `quantum-proper-time` ↔ collapse-model clock floor
- `galactic-accretion` + `loki-early-accreted-vmp` ↔ Ancient Immigrant

### Index
- Rebuilt `wiki/index.md`: 40 papers · 58 concepts · 2 synthesis
- New/extended clusters: high-energy astrophysics (UHE), flavor/collider, planetary, QC resource estimates under foundations/crypto
- List2 remaining ~15 sections still deferred

### Notes
- Style kept intuition-first / math-light per AGENTS.md
- Several analyses flag reconstructed numbers; paper pages mark provisional claims where noted
- Prefer multi-paper concept hubs; single-paper concepts kept only where they are clear cross-link anchors

---

## [2026-08-01] ingest | List2 next 8 — batch 8

### Pre-clean
- Scanned List2 sections 11–18 in `raw/analyses/List2_Combined_Clean.md`
- **Zero** `data:image/` base64 images (already clean)

### Papers created (6 new)
1. `wiki/papers/3d-electron-diffraction-osc.md` — Kraus et al. 3D ED for OSC films
2. `wiki/papers/ic1262-metal-mixing.md` — galaxy group metal transport (sloshing/shock/jet)
3. `wiki/papers/eta-prime-mesic-nucleus.md` — Sekiya/Itahashi η′-mesic semi-exclusive search
4. `wiki/papers/ciss-homochirality.md` — Paltiel et al. CISS magnitude asymmetry / homochirality
5. `wiki/papers/color-superconductivity-qcd.md` — color SC / CFL / NS cores (List2 tutorial deep-dive; not a single DOI)
6. `wiki/papers/beam-driven-plasma-mirror.md` — ELI Beamlines particle-beam flying mirror pair

### Consolidated (2 List2 sections → existing pages)
- **Flavor Anomaly That Won't Die** = same LHCb PRL/arXiv as [[b-meson-fcnc-anomaly]] — dual analysis sources merged; DOI/arXiv + theory-limited plateau noted
- **Time Goes Quantum** (List2) = same program as [[time-goes-quantum]] — source note + collapse-model cross-link; no second page

### Concepts created (~14)
- Materials: `three-d-electron-diffraction`, `organic-solar-cells`
- Groups: `intragroup-medium`, `gas-sloshing`
- QCD/hadrons: `eta-prime-meson`, `mesic-nuclei`, `u1a-anomaly`, `color-superconductivity`, `color-flavor-locking`, `qcd-phase-diagram`
- Spin/bio: `chiral-induced-spin-selectivity`, `homochirality`
- Plasma: `relativistic-flying-mirror`, `plasma-wakefield`

### Cross-links
- Beam-driven mirror ↔ existing [[plasma-relativistic-amplifier]] (ROM)
- η′-mesic ↔ color SC / QCD vacuum cluster (new index section)
- CISS ↔ magnonics solid-state neighborhood
- B-meson page strengthened from second List2 analysis

### Index
- Rebuilt `wiki/index.md`: **46 papers · 72 concepts · 2 synthesis**
- New section: **QCD, dense matter & hadrons**
- List2 remaining ~6 unfiled paper analyses (+ frozen gravity already filed)

### Notes
- IC 1262 analysis flagged partial reconstruction — numbers marked provisional on paper page
- Color-superconductivity page explicitly tagged as tutorial/deep-dive, not peer-reviewed single paper

---

## [2026-08-01] lint | Post–List2 batch 8 pass (report only)

### Scope
- 46 papers · 72 concepts · 2 synthesis
- Orphans, thin pages, missing high-value bidirectional links
- No large rewrites (per lint protocol)

### Headline findings
- True orphan papers: chemistry/biotech island (boronate zero outbound wikilinks; magnesium & kinetic-barcoding only mutual/island neighbors)
- No broken `[[wikilinks]]` targets
- Quantum-time synthesis not yet aware of collapse-model clock floor
- Cosmology SN ladder pages not yet linked back to DESI evolving DE
- Many List2 concepts remain single-paper hubs (expected post-batch; demote later if still lonely)

### Suggested next actions
- 4–6 bidirectional link adds (see lint report in chat)
- Optional thin-page deepening queue for island + provisional analyses

---

## [2026-08-01] lint-followup | Implement §2 bidirectional links

Applied all six high-value link suggestions from the post–List2 lint report:

1. `quantum-time-across-platforms` — new collapse-model side thread + map rows for `collapse-models-clock-precision` / `spontaneous-collapse-models`
2. `type-ia-supernovae` + `cigars-i-supernova-cosmology` → DESI / DE EOS / BAO
3. `certified-randomness-amplification` → `shor-algorithm-budget`
4. `cosmos-web-cosmic-web` → `ic1262-metal-mixing` (+ IGrM / sloshing)
5. `spin-flip-flop-saf` → `ciss-homochirality` / CISS (also `photonic-supersolid` → SAF for prior one-way)
6. `boronate-velcro-synthetic-cells` → kinetic barcoding + magnesium biaryl (closes zero-outbound island)

No content rewrites beyond Connections / synthesis glue text.

---

## [2026-08-01] lint-followup | Honorable-mention cross-links

- `smbh-inclination-angle` <-> `pulsars-satellite-masses` (dynamical friction / satellite vs SMBH pairing)
- `photonic-supersolid` <-> `spin-flip-flop-saf` already closed in prior §2 pass
- Bonus on pulsars page: light pointers to Aquila PeVatron / PWN concepts

---

## [2026-08-01] ingest | List2 final remainder — batch 9 (List2 complete)

### Pre-clean
- Scanned remaining List2 sections (Topology … frozen gravity)
- **Zero** `data:image/` base64 images

### Papers created (6)
1. `topological-cosmological-constant.md` — Alexander et al. gravitational θ-vacua / CSK
2. `high-z-quasar-pair-merger.md` — Yue et al. J2037−4537 dual quasars at z=5.7
3. `mrk501-double-jet-smbbh.md` — Britzen et al. VLBA double jet / close binary
4. `ultramassive-bh-binary-cavity.md` — McDonald et al. A402 core-scouring cavity
5. `w-state-entangled-measurement.md` — Park et al. W-state entangled measurement
6. `bata2s5-field-induced-sc.md` — Zhao et al. BaTa2S5 field-induced SC phases

### Consolidated (1)
- List2 `frozen gravity.md` → existing [[frozen-in-gravitational-fields]] (+ topology CC cross-link)

### Concepts created (~10)
- QG/Λ: `gravitational-theta-vacua`, `ashtekar-variables`
- SMBH: `dual-agn`, `core-scouring`, `pulsar-timing-arrays`, `blazars`
- QI: `w-states`, `entangled-measurements`
- SC: `spin-triplet-superconductivity`, `ising-superconductivity`

### Hub updates
- `supermassive-black-hole-binaries`, `smbh-inclination-angle`, `desi-evolving-dark-energy` bidirectional links into new papers

### Index
- **52 papers · 82 concepts · 2 synthesis**
- List2 marked **fully ingested**

---

## [2026-08-01] stub+index | Aggressive concept stub cleanup + index rebuild

### A. Thin stubs
- **Deleted / folded: 26** single-paper low-value concept stubs
- Useful one-line definitions folded into parent paper `Key terms` / Connections
- Inbound `[[wikilinks]]` rewritten to plain language or remaining hubs

**Deleted concepts:** ising-superconductivity, spin-triplet-superconductivity, blazars, charge-density-wave, homochirality, mesic-nuclei, neutral-atom-qubits, organic-solar-cells, pevatron, entangled-measurements, plasma-wakefield, population-iii, qldpc-codes, qcd-phase-diagram, core-scouring, ashtekar-variables, w-states, synthetic-antiferromagnets, three-d-electron-diffraction, color-flavor-locking, wilson-coefficients, freeze-in, superradiance, eta-prime-meson, color-superconductivity, u1a-anomaly

- **Kept: 56** multi-paper hubs, synthesis-critical, or multi-concept anchors

### B. Index
- Full rebuild of `wiki/index.md` by major clusters + **Islands / Other**
- Catalog: **52 papers · 56 concepts · 2 synthesis**

### C. Not done (per prompt)
- No new synthesis pages
- No broad link-addition pass beyond stub fold rewrites

---

## [2026-08-01] stub+index | Residual second pass

- Folded/deleted 2 more single-paper stubs: `pressure-bumps`, `relativistic-flying-mirror`
- Cumulative this cleanup cycle: **28 deleted**, **54 kept**
- Catalog: 52 papers · 54 concepts · 2 synthesis

---

## [2026-08-01] ingest | ITO nanocrystal fieldoscopy (missing paper)

### Pre-clean
- Copied `Watching a Nanocrystal Flip a Light Switch.md` into `raw/analyses/`
- Stripped `![](data:image/…)` base64 images (3)

### Paper
- `wiki/papers/ito-nanocrystal-fieldoscopy.md` — Herbst et al. Advanced Science 2025; fieldoscopy of ITO NC switch

### Concepts
- `fieldoscopy`, `epsilon-near-zero`

### Links
- Photonic supersolid + 3D-ED OSC neighbors; ultrafast plasma cousins noted

### Catalog
- **53 papers · 56 concepts · 2 synthesis**

---

## [2026-08-01] ingest | Export batch 1/8 (5 papers) — gravastars, GW gauge, shear, entropy, Big Ring

Controlled unattended run from `claude_export/extracted-analyses/` (target 40).

### Papers
1. `gravastar-dust-collapse` — Jampolski & Rezzolla PRD 2026
2. `second-order-gw-strain-gauge` — Newton-gauge TT as free-fall strain
3. `quantum-damping-cosmological-shear` — mLQC-I shear vs no-hair critique
4. `entropy-maximization-bh-mergers` — PRL entropy peak → remnant spin
5. `big-ring-ultra-large-structure` — Mg II Big Ring ~400 Mpc

### Concepts
`gravastars`, `induced-gravitational-waves`, `gravitational-wave-memory`, `loop-quantum-cosmology`, `cosmic-no-hair`, `black-hole-thermodynamics`, `cosmological-principle`, `large-scale-structure`

### Catalog after batch 1
- Papers: 58 · Concepts: 64 · Synthesis: 2
- Progress: 5 / 40

---

## [2026-08-01] ingest | Export batch 2/8 (papers 6–10) + lint links

### Papers
6. `star-jpsi-spin-interference` — STAR UPC J/ψ spin interference
7. `noise-driven-qubit-entanglement` — Kraus–Cirac noise entanglement
8. `brown-zak-nonlinear-transport` — Brown–Zak fermions via nonlinear voltage
9. `horizon-direct-wave-gw250114` — direct wave horizon thermodynamics
10. `mond-external-field-sparc` — EFE fingerprint on SPARC

### Lint (at 10 papers)
Bidirectional / hub links added:
- `black-hole-interiors` ↔ gravastars / entropy mergers / horizon direct wave
- `stochastic-gw-background` ↔ induced GW / second-order strain / memory
- `modified-newtonian-dynamics` ↔ mond-external-field-sparc
- `newton-ksz-force-law` ↔ mond-external-field-sparc (scale tension note)
- `black-hole-thermodynamics` ↔ horizon-direct-wave

### Progress: 10 / 40

---

## [2026-08-01] ingest | Export run complete — STOPPED at 40 papers

Controlled unattended ingest from `claude_export/extracted-analyses/`.

### Run structure
- Batches of 5; lint+links at 10; stub cleanup at ~20–40 end; **hard stop at 40**

### Totals this run
- **New papers ingested: 40**
- **New concept pages created (net after stub trim): ~8–10** (gravastars, induced-gw, LQC, BH thermodynamics, cosmological principle, fieldoscopy/ENZ already present from ITO, etc.)
- Catalog now: **93 papers · 61 concepts · 2 synthesis**

### Notable clusters added
- Gravastars / horizonless mimickers + BH thermodynamics / direct-wave horizon probes
- Induced GW strain gauge + memory language
- LQC shear damping vs cosmic no-hair
- MOND EFE on SPARC vs kSZ large-scale n≈2 tension
- Noise-driven entanglement + retrocausal channel capacity (QI)
- Euclid high-z quasars, Big Ring, Gpc anisotropy claims
- Ultrafast: attosecond STM, sunlight SPDC, photon-number optical analogy

### Skipped / not ingested
- Hard wiki duplicates in `_possible_wiki_duplicates/`
- Remaining extract files beyond the 40 (still in folder)
- Soft overlaps kept as alternate analyses where useful

### Confirmation
**STOPPED at 40 new papers. No further ingest in this run.**


---

## [2026-08-02] ingest | Export wave-2 batch 1/8 (5 papers)

Continue from remaining claude_export/extracted-analyses/ after wave-1 stop at 40.

### Queue
- Built claude_export/remaining_queue_wave2.json (~42 not-yet-in-wiki candidates after map40/junk/content-dup filters)
- Prefer physics-heavy Tier A; skip hard dups and soft overlaps

### Papers created
1. beyond-iron-ultraheavy-cosmic-rays — UH nuclei as UHECRs / Amaterasu path
2. nucleus-shell-src-memory — JLab CaFe SRC orbital memory
3. black-hole-third-law-violation — vacuum 5D finite-time extremality
4. dissipative-cavity-entanglement — dark-state many-body entanglement via cavity decay
5. jwst-filament-cnd-ngc4696 — JWST filament to CND feeding NGC 4696

### Concepts
- No new single-paper stubs (policy). Updated hub: black-hole-thermodynamics (third-law note)
- Bidirectional: noise-driven-qubit-entanglement <-> dissipative cavity; gas-pedal notes soft-dup of Lorentz extract

### Soft-dup not ingested
- Lorentz-violation emergent gravity extract maps to universe-gas-pedal-leaky (same Isichei-Magueijo Otto-cycle program)

### Catalog after batch 1
- **Papers: 98 · Concepts: 61 · Synthesis: 2**
- Wave-2 progress: **5 / 40**



---

## [2026-08-02] ingest | Export wave-2 batch 2/8 (papers 6–10) + lint links

### Papers created
6. category-79-quasar-wind — J2318 UV BAL wind ~0.3c
7. peters-cycle-cosmic-rays — DAMPE multi-species rigidity softening
8. fractional-fermi-sea-1d-bosons — holonomy fractional Fermi seas
9. quantum-state-sculptor — Oxford non-Gaussian oscillator cats
10. freeze-fiber-brillouin — frozen CS2 liquid-core Brillouin gain

### Lint at 10 (high-value bidirectional links)
- beyond-iron <-> peters-cycle; aquila-booster <-> peters + beyond-iron
- jwst-filament <-> category-79-quasar-wind
- massive-tunneling-cats <-> quantum-state-sculptor
- problem-of-time-cold-atoms <-> fractional-fermi-sea-1d-bosons
- two-clocks-one-laser <-> freeze-fiber-brillouin

### Concepts
- No new stubs

### Catalog
- **Papers: 103 · Concepts: 61 · Synthesis: 2**
- Wave-2 progress: **10 / 40**



---

## [2026-08-02] ingest | Export wave-2 COMPLETE (36 papers)

Processed remaining unique extracts after wave-1 (40) + wave-2 batches 1–2 (10).

### Cadence applied
- Batches of 5 through remainder
- Lint + high-value links at 10 (batch 2), 20, 30 + final pass
- Stub policy: no new single-paper concept stubs; key terms folded into papers
- Index: counts rebuilt + Wave-2 appendix table

### Wave-2 slugs (36)
beyond-iron-ultraheavy-cosmic-rays, nucleus-shell-src-memory, black-hole-third-law-violation, dissipative-cavity-entanglement, jwst-filament-cnd-ngc4696, category-79-quasar-wind, peters-cycle-cosmic-rays, fractional-fermi-sea-1d-bosons, quantum-state-sculptor, freeze-fiber-brillouin, radio-changing-look-agn, glimpse-17775-cocoon, mot-metal-hydride, molecular-rotation-superfluid-he, droplet-rewrites-ring, nucleus-tells-on-itself, confinement-stiffening-films, metal-fall-apart-on-purpose, topo-chirality-structured-light, color-space-geometry, qg-deep-dive-1-mergers-emission, qg-deep-dive-2-info-holography, qg-deep-dive-3-holographic-codes, qg-deep-dive-4-de-sitter, cryptochrome-ascorbate-compass, ultrafast-chemical-shifts, two-lasers-one-reaction, gpu-mass-spectrometry, bond-breaking-discount, millisecond-pharma-factory, ruthenium-atom-catalysis, water-rna-polymerase, molecular-bias-point, interstellar-sulfur-ice, one-bond-inductive-effect, enzyme-resistance-tax

### Soft-dups / skips (not pages)
- Lorentz emergent gravity ≡ universe-gas-pedal-leaky
- spin-flip SAF, SnTe light symmetry, BH census alt, water-dissociation (double-life)
- why-thinner-is-tougher ≡ confinement-stiffening-films
- mass-and-instantons extract rematch → eta-prime (already in wiki); deleted bad page
- AI language-model scratchpad (non-physics)
- Hard dups folder untouched

### Catalog
- **Papers: 129 · Concepts: 61 · Synthesis: 2**
- Wave-2 progress: **36 / 36 COMPLETE — queue exhausted**



---

## [2026-08-04] synthesis | BH feedback ladder + AMO state control

### Created
- wiki/synthesis/black-hole-feedback-and-changing-look-agn.md — fuel (filament/CND), UV winds, radio changing-look, duals/inclination, cavities/recoils; tensions + open questions
- wiki/synthesis/amo-quantum-state-control.md — unitary cats/sculptor, dissipative/noise resources, 1D holonomy, photonic/Brillouin infrastructure

### Index
- Synthesis section now 4 pages; catalog synthesis count 2 → 4

### Bidirectional links
- Key AGN/SMBH paper pages → BH feedback synthesis
- Key AMO/QI paper pages → AMO state-control synthesis
- Sister notes on evaporation + quantum-time synthesis pages



---

## [2026-08-04] synthesis | Measurement problem threads 1–7

### Created
- wiki/synthesis/measurement-problem-threads.md — two-column sort (decoherence vs outcome-selection); Threads 1–7 map (problem statement, einselection, collapse, Bohm, Everett, epistemic/relational, Born bill); intersections with collapse clock floor, quantum time, problem-of-time cold atoms, Bell/DI, engineered measurement

### Index
- Synthesis count 4 → 5

### Reverse links
- Key papers, concepts (collapse, weak values, Bell/DI, proper time), and sister syntheses (quantum-time, AMO control)

### Source note
- Export study: claude_export/extracted-analyses/2026-07-28_measurement-problem-threads-1-7_19ad1981.md (not a single peer-reviewed paper page)



---

## [2026-08-04] ingest | SpaceX Wave-1 (5 NEW papers)

First ingest batch from spacex_export/TRIAGE.md NEW list only (27 eligible; 22 remain).

### Sources chosen (high-value experimental/theory papers)
1. 
ickelate-nodeless-gap-arpes <- nickelate ARPES nodeless gap + 70 meV kink
2. nyon-trions-twisted-mote2 <- Nature 2026 anyon-trions in twisted MoTe2
3. supermoire-trilayer-graphene-sc <- Nature Physics 2026 supermoire SC cascade
4. 
hic-net-proton-fluctuations <- STAR BES-II net-proton cumulants
5. mc-effect-marathon-a3 <- JLab MARATHON EMC in 3H/3He

### Concepts
- No new single-paper stubs (policy). Multi-paper hubs expanded via links only:
  - ata2s5-field-induced-sc, rown-zak-nonlinear-transport, color-superconductivity-qcd, 
ucleus-shell-src-memory, ractional-fermi-sea-1d-bosons

### Catalog
- **Papers: 134** (+5) · **Concepts: 61** · **Synthesis: 5**
- SpaceX NEW remaining: 22

### Notes
- Light lint: bidirectional links among new CM trio and nuclear pair + existing hubs.
- Soft-dups / THIN from triage not ingested.



---

## [2026-08-04] ingest | SpaceX Wave-2 (papers 6–10 of NEW)

Next 5 from remaining TRIAGE NEW list (prefer experimental / sharp theory).

### Papers
6. 
a61-isospin-kaon-asymmetry — NA61 charged-vs-neutral kaon excess (isospin breaking)
7. quantum-metric-spin-momentum-locking — Science 2025 quantum metric from Rashba locking (LAO/STO)
8. muse-quasar-filament-z3 — Nature Astronomy MUSE LyA filament at z~3.22
9. magnetar-slsn-2017egm-fermi — Fermi-LAT GeV detection of SLSN 2017egm
10. psr-j1906-binary-timing — 18 yr timing of PSR J1906+0746

### Concepts
- No new stubs. Links expanded on: rhic-net-proton, snte-light, pulsars-satellite-masses, jwst-filament-cnd, supernova-onion, nickelate-nodeless-gap

### Catalog
- **Papers: 139** · **Concepts: 61** · **Synthesis: 5**
- SpaceX NEW remaining: **17**



---

## [2026-08-04] ingest | SpaceX Wave-3 (papers 11–15 of NEW)

### Papers
11. 1d-anyons-momentum-tails — PRA 2025 universal 1D anyon momentum tails
12. magnetic-heliknoton-electric-write — Nature Materials electric heliknoton write/steer
13. positronium-diffraction-graphene — Nature Comm positronium diffraction
14. 
onabelian-photonic-braiding — PRL programmable non-Abelian photonic lattices
15. ice-core-fe60-local-cloud — PRL Antarctic 60Fe maps Local Interstellar Cloud

### Concepts
- No new stubs. Links: fractional-fermi-sea, anyon-trions, spin-flip-flop-saf, 3d-electron-diffraction, photon-number control, supernova-onion, interstellar-glaciers

### Catalog
- **Papers: 144** · **Concepts: 61** · **Synthesis: 5**
- SpaceX NEW remaining: **12**



---

## [2026-08-04] lint | SpaceX Waves 1–3 bidirectional link pass

Full lint of 15 SpaceX NEW paper pages (no new ingest).

### Work
- Reverse-link audit: ~33 missing paper→paper edges fixed (~36 links added/strengthened)
- Cross-links among CM moiré trio, nuclear trio, anyon 1D/2D, photonics topology, ISM/SN ash
- Concept hubs expanded (no new stubs): cosmic-web, magnons, pulsar-timing-arrays
- Index placement confirmed for all 15

### Notes
- Thin/verify later: RHIC (noisy source), EMC (conversational extract), NA61 (mislabeled source title), heliknoton & positronium (shorter pages)
- Report: spacex_export/LINT_REPORT.md
- Remaining TRIAGE NEW: 12 (untouched)

### Catalog
- Unchanged: **144 papers · 61 concepts · 5 synthesis**



---

## [2026-08-04] ingest | SpaceX Wave-4 (papers 16–20 of NEW)

Next 5 from remaining TRIAGE NEW list (prefer experimental / sharp theory). Final 7 NEW left untouched.

### Sources → wiki paths
| Source extract | Wiki page |
| --- | --- |
| `2025-11-08_massive-gravity-gluon-magic_a16227af.md` | [[massive-gravity-drgt]] |
| `2025-08-20_early-universe-ionization-by-supermassive-stars_fd46ef60.md` | [[early-universe-popiii-flash-ionization]] |
| `2026-05-13_trinity-test-creates-novel-ca-cu-si-clathrate_42edff4d.md` | [[trinity-ca-cu-si-clathrate]] |
| `2026-02-26_iras-21204-4913-eruptive-low-mass-fuor_48e8a69e.md` | [[iras-21204-fuor]] |
| `2026-01-14_laboratory-suppression-of-blazar-instabilities_fcdb46c3.md` | [[lab-blazar-pair-instability]] |

### Concept hubs expanded (no new stubs)
- [[dark-energy-equation-of-state]] — massive-gravity alternative
- [[hubble-tension]] — Pop III.1 τ lever
- [[cosmic-web]] — early flash ionization bubbles
- [[warm-dense-matter]] — Trinity HED + lab pair beams
- [[supermassive-black-hole-binaries]] — heavy-seed / Pop III.1 channel

### Reverse links (high-value)
- Cosmology: desi, universe-gas-pedal, muse, euclid
- Materials/plasma: metal-fall-apart, filming-plasma-birth, beam-driven-plasma-mirror
- Astro: mrk501 (blazar cascade), dr21 (YSO accretion)

### Cluster placement
| Page | Cluster |
| --- | --- |
| massive-gravity-drgt | Black holes, GR & dense gravity |
| early-universe-popiii-flash-ionization | Cosmology, galaxies & large-scale gravity |
| iras-21204-fuor | Cosmology, galaxies & large-scale gravity (star formation) |
| trinity-ca-cu-si-clathrate | Solid-state, optics & materials |
| lab-blazar-pair-instability | Islands / Plasma & high-energy-density |

### Catalog
- **Papers: 149** · **Concepts: 61** · **Synthesis: 5**
- SpaceX NEW remaining: **7**



---

## [2026-08-04] ingest | SpaceX final NEW wave (papers 21–27)

All remaining TRIAGE NEW analyses ingested. **NEW queue empty (27/27).**

### Sources → wiki paths
| Source extract | Wiki page |
| --- | --- |
| `2026-05-25_axion-quantum-signatures-erased-in-detectors_6487c8e0.md` | [[axion-detector-quantum-erasure]] |
| `2026-01-07_five-dimensional-classical-gravity-model_c344a460.md` | [[five-dimensional-classical-gravity]] |
| `2026-02-07_jwst-reveals-hydrocarbon-factory-in-ulirg_757ca7d7.md` | [[jwst-ulirg-hydrocarbons]] |
| `2026-02-25_phosphorus-radical-catalyzed-markovnikov-hydroamination_de2d756d.md` | [[phosphorus-radical-hydroamination]] |
| `2026-02-09_physically-possible-warp-drive-breakthrough_a388b090.md` | [[warp-drive-positive-energy]] |
| `2026-01-11_temporal-imbalance-theory-gravity-s-new-clock_bc2d307c.md` | [[temporal-imbalance-gravity]] |
| `2026-02-05_v3-4-3-prompt-evanescent-waves-hidden-transverse-spin-moment_2c39fa3c.md` | [[evanescent-wave-transverse-spin]] |

### Concept hubs expanded (no new stubs)
- [[null-energy-condition]] — positive-energy warp shell
- [[fieldoscopy]], [[epsilon-near-zero]] — evanescent transverse spin
- [[quantum-proper-time]] — time-first gravity contrast

### Reverse links
- DM: synchrotron-dm-detector ↔ axion
- Gravity foundations: gravity-from-entropy, problem-of-time, retrocausal, evaporating-BH
- Astrochemistry: interstellar-sulfur-ice, interstellar-glaciers ↔ ULIRG
- Chemistry: bond-breaking-discount ↔ phosphorus hydroamination
- Optics: topo-chirality ↔ evanescent spin

### Cluster placement
| Page | Cluster |
| --- | --- |
| warp-drive-positive-energy | Black holes, GR & dense gravity |
| five-dimensional-classical-gravity | Black holes, GR & dense gravity |
| temporal-imbalance-gravity | Black holes, GR & dense gravity |
| jwst-ulirg-hydrocarbons | Cosmology / galaxies |
| axion-detector-quantum-erasure | Cosmology / galaxies (DM) |
| evanescent-wave-transverse-spin | Solid-state, optics & materials |
| phosphorus-radical-hydroamination | Islands / Chemistry & biotech |

### Catalog
- **Papers: 156** · **Concepts: 61** · **Synthesis: 5**
- SpaceX TRIAGE NEW remaining: **0**



---

## [2026-08-04] cleanup | SpaceX attention list resolved

No new ingest. No new synthesis/concept stubs. Full write-up: `spacex_export/CLEANUP_REPORT.md`.

### Work
1. **rhic-net-proton-fluctuations** — retied to arXiv:2504.00817; extract chat noise discarded; clarified BES-II $C_4/C_2$ (below Poisson; min deviation ~2–5σ vs non-critical baselines @ 19.6 GeV).
2. **emc-effect-marathon-a3** — retied to arXiv:2410.12099; kinematics + slopes fixed; **no** large isovector EMC claim (K-P isoscalar OK).
3. **na61-isospin-kaon-asymmetry** — content confirmed ($R_K$, DOI); **filename mismatch** documented (extract title “nuclear magnetization” is wrong; body is NA61).
4. **magnetic-heliknoton-electric-write**, **positronium-diffraction-graphene** — +1 high-value link / clarifying sentence each.
5. **five-dimensional-classical-gravity**, **temporal-imbalance-gravity** — `status: exploratory` + top blockquote non-consensus disclaimers.
6. **Last 7 NEW pages** — all wikilinks resolve; light cross-link polish on axion + warp.

### Catalog
- Unchanged: **156 papers · 61 concepts · 5 synthesis**



---

## [2026-08-04] synthesis | Condensed-matter topology & fractionalization

New comparative synthesis across moiré FCIs, 1D anyons/holonomy, supermoiré SC, quantum metric, heliknotons, and photonic non-Abelian braiding.

### Page
- `wiki/synthesis/condensed-matter-topology-fractionalization.md`

### Structure
- Platform × mechanism map (table)
- Thread A: fractionalization (charge / statistics / occupancy)
- Thread B: band geometry, folding, mini-band SC
- Thread C: writable classical spin textures
- Thread D: photonic emulators
- Strong vs thin coverage + open questions

### Bidirectional links
- Key papers: anyon-trions, 1d-anyons, fractional-fermi-sea, supermoiré, quantum-metric, brown-zak, heliknoton, nonabelian-photonic
- Concept hub: magnons

### Catalog
- **Papers: 156** · **Concepts: 61** · **Synthesis: 6**



---

## [2026-08-04] synthesis | High-energy astrophysics, multi-messenger & early thermal history

New comparative synthesis of energetic transients, multi-messenger fossils, ISM/ULIRG chemistry, cosmic-web lighting, and Pop III.1 ionization.

### Page
- `wiki/synthesis/high-energy-astrophysics-multimessenger.md`

### Structure
- Messenger × epoch map (table)
- Thread A: energetic engines & HE photons (SLSN, PeVatron, lab blazar)
- Thread B: nucleosynthetic fossils ($^{60}$Fe ice, SN onion)
- Thread C: gas lighting, chemistry, accretion (MUSE, ULIRG, FUor, ice)
- Thread D: early ionization / thermal history (Pop III.1 flash)
- Strong vs thin coverage + open questions

### Bidirectional links
- Core papers: magnetar-slsn, ice-core-fe60, muse filament, jwst-ulirg, popiii flash, iras-fuor
- Hubs: supernova-onion, interstellar-glaciers, cosmic-web; cross-pointer from BH-feedback synthesis

### Catalog
- **Papers: 156** · **Concepts: 61** · **Synthesis: 7**



---

## [2026-08-04] synthesis | Nuclear and dense-matter precision observables

New comparative synthesis of RHIC cumulants, NA61 isospin, MARATHON EMC, SRC shell memory, hard probes, and dense-QCD theory.

### Page
- `wiki/synthesis/nuclear-dense-matter-precision.md`

### Structure
- Observable → constraint map (table)
- Thread A: hot dense (fluctuations, isospin, color SC)
- Thread B: cold nuclei (EMC, SRC)
- Thread C: hard scattering / nuclear gluons
- Thread D: finite-density rare probes (η′, color SC)
- Strong vs thin coverage + open questions

### Bidirectional links
- Core: rhic, na61, emc, nucleus-shell-src, color-sc, star-jpsi
- Concepts: high-pt-scaling, parton-jets

### Catalog
- **Papers: 156** · **Concepts: 61** · **Synthesis: 8**


---

## [2026-08-04] synthesis | Modified and speculative gravity approaches

Comparative map of dRGT, positive-energy warp shells, exploratory 5D/temporal-imbalance/GfE foundations, MOND/EFE, with energy-condition constraints from the BH evaporation synthesis. Explicit non-consensus framing.

### Page
- `wiki/synthesis/modified-speculative-gravity.md`

### Structure
- Approach × modification × constraint table
- Thread A: field-theory IR mods (massive gravity vs DE data)
- Thread B: metric engineering + NEC referee (warp, gravastar, evaporation library)
- Thread C: exploratory ontology rewrites (5D, temporal imbalance, GfE)
- Thread D: phenomenological force laws (MOND/EFE, kSZ)
- Strong vs thin + open questions

### Bidirectional links
- Core: massive-gravity-drgt, warp-drive, 5D classical, temporal-imbalance
- Hubs: null-energy-condition, dark-energy-equation-of-state; cross-pointer from black-hole-evaporation-energy-conditions

### Catalog
- **Papers: 156** · **Concepts: 61** · **Synthesis: 9**


---

## [2026-08-04] polish | Index hygiene + light link/front-matter pass

No new pages. No deepening.

### Index
- Folded 16 Wave-2-only papers into topical clusters
- Removed duplicate Wave-2 batch table (was double-listing 21 slugs)
- Inbox/provenance table updated; all 156 papers + 9 synthesis indexed once under correct clusters

### Links
- Spot-check of recent synthesis reverse links: OK
- One add: desi-evolving-dark-energy → modified-speculative-gravity

### Front-matter
- No defects found

### Report
- `spacex_export/POLISH_REPORT.md`

### Catalog
- Unchanged: **156 papers · 61 concepts · 9 synthesis**


---

## [2026-08-04] deepen | Thin pages (8 papers + 2 concept hubs)

No new papers/synthesis. Focused density pass after index polish.

### Deepened papers
- magnetic-heliknoton-electric-write, positronium-diffraction-graphene
- brown-zak-nonlinear-transport, quantum-metric-spin-momentum-locking, nonabelian-photonic-braiding
- star-jpsi-spin-interference, supernova-onion-expansion (rewrite)
- eta-prime-mesic-nucleus, lab-blazar-pair-instability, color-space-geometry

### Concept hubs
- magnons, parton-jets

### Report
- `spacex_export/DEEPEN_REPORT.md`

### Catalog
- Unchanged: **156 papers · 61 concepts · 9 synthesis**


---

## [2026-08-14] ingest | raw/analyses batch of 6 (cowork pipeline)

First post-checkpoint ingest from `raw/analyses/` only (listed files). Catalog **156 → 162** papers.

### Sources → wiki paths
| Source | Wiki page | Cluster |
| --- | --- | --- |
| `2026-08-12_..._dephasingless-flying-focus-wakefield.md` | [[dephasingless-flying-focus-wakefield]] | Islands · Plasma & HED |
| `2026-08-13_..._globular-cluster-stellar-stream.md` | [[oyashio-extragalactic-gc-stream]] | Cosmology / galaxies |
| `2026-08-13_..._alice-jpsi-gluon-saturation.md` | [[alice-jpsi-gluon-saturation]] | QCD, dense matter & flavor |
| `2026-08-13_..._imf-variation-milky-way.md` | [[imf-variation-milky-way]] | Cosmology / galaxies |
| `2026-08-14_..._tc-vertical-alignment.md` | [[tc-vertical-alignment]] | Islands · Atmosphere / Earth system |
| `2026-08-14_..._primordial-tidal-torque-galaxy-spin.md` | [[primordial-tidal-torque-galaxy-spin]] | Cosmology / galaxies |

### Concept hubs expanded (no new stubs)
- [[cosmic-web]] — Oyashio stream, TTT spins, IMF
- [[parton-jets]] — ALICE UPC J/ψ saturation
- [[ultra-metal-poor-stars]] — IMF variation link

### Reverse links
- star-jpsi ↔ alice-jpsi; beam-driven-plasma-mirror ↔ flying-focus

### Catalog
- **Papers: 162** · **Concepts: 61** · **Synthesis: 9**


---

## [2026-08-16] ingest | raw/analyses batch of 5

Ingest from `raw/analyses/` only (listed files; note life2.0 file is dated `2026-08-15_arxiv-2608.04342_...` not `5_arxiv-...`). Catalog **162 → 167**.

### Sources → wiki paths
| Source | Wiki page | Cluster |
| --- | --- | --- |
| `2026-08-15_arxiv-2608.04342_life2.0-...md` | [[life2-telescope-array-biosignatures]] | Islands · Instrumentation |
| `2026-08-15_doi-10.1088-..._bound-states-continuum-gravitational-waves.md` | [[gw-bound-states-continuum]] | BH/GR (exploratory) |
| `2026-08-15_doi-10.3847-..._cygnus-x3-pevatron-cygnus-bubble.md` | [[cygnus-x3-pevatron-bubble]] | Islands · HEA |
| `2026-08-16_arxiv-2407.00772_core-level-signature-density-wave-tise2.md` | [[tise2-core-level-cdw-excitons]] | Solid-state / CM |
| `2026-08-16_doi-10.1103-98cx-7t43_dark-photon-...md` | [[dark-photon-plasma-saturation]] | Cosmology / DM |

### Concept hubs
- No new stubs. Reverse/links on aquila, quantum-metallurgy-cdw, axion-detector, nonabelian-photonic.

### Notes
- Life 2.0: preprint/concept — adversarial framing kept.
- GW BIC: abstract-only analysis — `status: exploratory`.
- TiSe₂: arXiv; peer-review status flagged on page.

### Catalog
- **Papers: 167** · **Concepts: 61** · **Synthesis: 9**


---

## [2026-08-16] lint | Deeper link pass after recent ingest

### Checks
- Index: all 167 papers + 9 synthesis present; only dual listing `quantum-jamming` (paper+concept)
- True orphans (excl. index): 7 → **0** after reverse-link patches
- Recent papers folded into nuclear / HEA / CM-topology / modified-gravity synthesis maps

### Report
- `LINT_REPORT_2026-08-16.md` (repo root)

### Catalog
- Unchanged: **167 papers · 61 concepts · 9 synthesis**


---

## [2026-08-18] lint | Full 167-paper reverse-link audit

### Checks
- Exhaustive paper↔paper, paper↔concept, paper↔synth, synth→paper, orphans, unresolved targets
- Parser fix: inline YAML `related_papers: [...]` now counted (earlier body-only scans under-counted)

### Results
- Paper↔paper asymmetries: **15 → 0**
- Synth→paper missing reverse: **41 → 0**
- Paper→concept / paper→synth missing reverse: **0** (already closed)
- True orphans: **0**
- Unresolved wikilink targets: **0**
- Files touched: **47** paper pages (`Reverse-link` / `Synthesis` lines under Connections)

### Report
- `RLINK_REPORT_2026-08-18.md` (repo root)
- Reusable auditor: `_rlink_audit.py`

### Catalog
- Unchanged: **167 papers · 61 concepts · 9 synthesis**


---

## [2026-08-18] synthesis | Four new hubs + HEA/modified-gravity slim

### New synthesis (build order 1–4)
1. [[cosmology-expansion-history-and-structure]] — BAO/SN/sirens/delays vs LSS anomalies / early levers
2. [[gravitational-wave-strong-field-probes]] — waveforms, sirens, timing as strong-field instruments
3. [[ultrafast-optics-and-solid-state-emitters]] — fieldoscopy/ENZ, attosecond STM, SnV/SiV, structured light
4. [[dark-matter-detection-channels]] — axion cavities, PBH γ-glow, dark-photon bounds, streams (+ Alena/MOND contrast)

### Existing updates
- [[high-energy-astrophysics-multimessenger]] — slimmed; peeled cosmology/DM/AGN/TC overflow; fixed duplicate `last_updated`
- [[modified-speculative-gravity]] — DESI / gas-pedal phenomenology handed to cosmology synth; force-law / dRGT kept
- [[black-hole-evaporation-energy-conditions]] — extended-neighbor map (third-law, QG deep-dives, pre-bang); GW instruments pointed out
- [[amo-quantum-state-control]] — explicit out-of-scope → ultrafast emitters
- [[quantum-time-across-platforms]] — thorium / two-clocks / superradiant metrology neighbors
- [[nuclear-dense-matter-precision]] — `nucleus-tells-on-itself`; YAML cleanup
- [[condensed-matter-topology-fractionalization]] — ultrafast dual-link note; YAML cleanup

### Wiring
- Synthesis reverse-links added on ~41 seed papers; index catalog **9 → 13** synthesis

### Notes
- Former `synchrotron-dm-detector` was a mis-titled ingest (see next log entry) — rewritten as [[bessy-tes-soft-xray-spectrometer]]

### Catalog
- **Papers: 167** · **Concepts: 61** · **Synthesis: 13**


---

## [2026-08-18] fix | Rename mis-titled synchrotron “DM detector” page

### Problem
Claude-export title / old slug `synchrotron-dm-detector` claimed dark-matter detection; primary analysis is RSI soft x-ray **TES spectrometer commissioning** at BESSY II (materials / chemistry instrumentation).

### Fixes
1. New page [[bessy-tes-soft-xray-spectrometer]] rewritten from source analysis; old `wiki/papers/synchrotron-dm-detector.md` deleted
2. Retagged away from dark-matter → instrumentation / soft-x-ray / condensed-matter
3. Removed from [[dark-matter-detection-channels]] (removal note kept)
4. Homed under [[ultrafast-optics-and-solid-state-emitters]] + Solid-state index row; reverse links cleaned on axion / dark-photon / GW freeze-in / beyond-iron / PBH concept

### Catalog
- Unchanged count: **167 papers · 61 concepts · 13 synthesis** (rename, not net add)


---

## [2026-08-19] ingest | raw/analyses batch of 6

Ingest **only** the six listed analyses from `raw/analyses/` (batch-of-6 exception). Catalog **167 → 173** papers; **61 → 62** concepts.

### Sources → wiki paths
| Source | Wiki page | Cluster |
| --- | --- | --- |
| `2026-08-16_doi-10.1126-science.adc9818_high-energy-neutrinos-galactic-plane.md` | [[icecube-galactic-plane-neutrinos]] | HEA / neutrinos |
| `2026-08-17_arxiv-2607.17729_dual-agn-green-pea-galaxy.md` | [[dual-agn-green-pea]] | AGN duals (arXiv-only) |
| `2026-08-17_mnras-stag1355_pks2233-148-neutrino-lensing.md` | [[pks2233-neutrino-lensing]] | HEA / neutrinos |
| `2026-08-18_doi-10.1126-sciadv-aea6091_ai-agents-majority-following-coordination.md` | [[ai-agents-majority-following]] | Islands · complex systems |
| `2026-08-19_arxiv-2602.06744_bridging-quantum-semiclassical-thermodynamics-cavity-qed.md` | [[cavity-qed-tur-io-bookkeeping]] | AMO / quantum thermo (arXiv) |
| `2026-08-19_doi-10.1038-s41586-022-04998-2_intrinsic-charm-proton-nnpdf.md` | [[intrinsic-charm-proton-nnpdf]] | QCD / PDFs |

### Concept / synthesis hubs
- **New multi-paper concept:** [[astrophysical-neutrinos]] (IceCube Galactic + PKS2233)
- Updated: [[dual-agn]], [[parton-jets]], [[strong-gravitational-lensing]]
- Synthesis: [[high-energy-astrophysics-multimessenger]], [[black-hole-feedback-and-changing-look-agn]], [[nuclear-dense-matter-precision]], [[amo-quantum-state-control]]
- No thin single-paper concept stubs (AI agents left as island only)

### Notes
- Dual Green Pea + cavity TUR: adversarial (arXiv / preprint) posture preserved on pages
- IceCube Galactic ~4.5σ trial-corrected — not formal 5σ discovery
- PKS lensing claims hedged; Bayesian flash test rejects lensing
- Intrinsic charm: ~3σ “evidence,” not discovery

### Catalog
- **Papers: 173** · **Concepts: 62** · **Synthesis: 13**

---

## [2026-08-22] ingest | READY_QUEUE batch 1 of 2 (5 papers)

Staged ingest per `incoming/prompts/INGEST.md`. Triage: ingest all 10 in filename order.

### Sources → wiki paths
| Source | Wiki page | Cluster |
| --- | --- | --- |
| `...02932-4_bottom-heavy-imf-...` | [[bottom-heavy-imf-early-galaxies]] | Cosmology / galaxies |
| `...03382-5_time-domain-competing-cdw-ErTe3.md` | [[erte3-competing-cdw-time-domain]] | CM / ultrafast |
| `...5pr6-5fmd_quantum-droplets-...` | [[quantum-droplets-bose-fermi]] | AMO / cold atoms |
| `...s301-star-sensitive-to-spin-sgrA-star.md` | [[s301-sgra-spin-sensitive-star]] | BH / GC (preprint) |
| `...2607.20366_x2370-...glueball.md` | [[x2370-pseudoscalar-glueball]] | QCD / hadrons (arxiv) |

### Hubs touched
- Synthesis: cosmology-expansion-history, CM-topology, ultrafast emitters, AMO state control, GW strong-field, nuclear-dense-matter
- Papers: imf-variation-milky-way, quantum-metallurgy-cdw reverse links
- No new concept stubs

### Catalog
- **Papers: 173 → 178** · Concepts: 62 · Synthesis: 13
- Queue remaining: 5 pending

---

## [2026-08-22] ingest | READY_QUEUE batch 2 of 2 (5 papers)

### Sources → wiki paths
| Source | Wiki page | Cluster |
| --- | --- | --- |
| `...76747-2_mmwave-comb-...` | [[mmwave-optical-microcomb]] | Photonics / metrology |
| `...10904-x_cft-spectra-...` | [[cft-spectra-rydberg-simulator]] | Quantum simulation / CFT |
| `...gymp-vp87_...oo-nene...` | [[alice-oo-nene-nuclear-geometry-flow]] | Nuclear / QGP |
| `...lmq8-nsty_quantum-relative-entropy-...` | [[quantum-relative-entropy-einstein-equations]] | QG / BH thermo |
| `...ae8f31_stellar-spin-...tde.md` | [[stellar-spin-repeating-partial-tde]] | TDE / SMBH |

### Hubs touched
- AMO, ultrafast, nuclear, BH evaporation, modified gravity, BH feedback, HEA
- Reverse links: gravity-from-entropy, s301↔rpTDE

### Catalog
- **Papers: 178 → 183** · Concepts: 62 · Synthesis: 13
- Queue: **0 pending** (all 10 done). Final full AGENTS lint on next `continue`.

---

## [2026-08-22] synthesis + lint | Two hubs then full AGENTS lint

### New synthesis (before lint)
1. [[smbh-stellar-encounters]] — S301 + rpTDE / Hills one-star SMBH probes
2. [[entropic-information-gravity]] — relative-entropy Jacobson upgrade + GfE lane
- Skipped third (would be thin)

### Full lint
- Report: `LINT_REPORT_2026-08-22.md`
- Index complete; 0 broken wikilinks; new pages all synth-linked
- Orphans: ai-agents, tc-vertical (accepted islands)
- Patched reverse `Synthesis:` links for the two new hubs
- Deferred: exhaustive 71 paper↔paper asymmetry re-rlink

### Catalog
- **Papers: 183** · **Concepts: 62** · **Synthesis: 13 → 15**

---

## [2026-08-22] lint + deepen | Paper↔paper rlink + GfE rewrite + COPY refresh

### COPY prompt
- Reviewed Cowork-updated `incoming/prompts/COPY.md` (device_bash / mount paths) — **keep**; light refresh only: preserve READY_QUEUE `done` history; never re-pending finished files. Re-paste into Cowork recommended.

### Rlink
- Paper↔paper asymmetries: **71 → 0** (batch Reverse-link pass on neighbors of recent ingest)
- Orphans unchanged: ai-agents, tc-vertical (accepted islands)

### Deepen
- [[gravity-from-entropy]] rewritten from `claude_export/.../gravity-as-a-compression-error_...md` (claims, FRW thermo, limits, synth links)

### Catalog
- Unchanged counts: **183 papers · 62 concepts · 15 synthesis**

---

## [2026-08-29] ingest | Batch 1 — baryon junction, e⁻–ion hybrid, X-ray HHG, NN WF, 43 GeV line

First phase of staged ingest from READY_QUEUE (11 pending → 5 done this batch).

### Papers created
- [[tracking-baryon-number-nuclear-collisions]] — STAR *Science* baryon-junction transport
- [[coupling-free-electrons-trapped-ion]] — free electrons coupled to trapped-ion QC
- [[correlated-electrons-xray-hhg]] — correlated-electron X-ray HHG beyond SAE cutoff
- [[particle-view-nn-wavefunction]] — neural many-body WF / quasiparticle view
- [[43gev-gamma-ray-line-clusters]] — ~43 GeV Fermi-LAT cluster γ-line (~4.3σ global)

### Hubs touched (no new thin concepts)
- Synthesis: [[nuclear-dense-matter-precision]], [[amo-quantum-state-control]], [[ultrafast-optics-and-solid-state-emitters]], [[dark-matter-detection-channels]] (+ HEA peel note)
- Concepts: [[motional-squeezing]], [[optical-ion-clocks]] (links only)

### Catalog
- Papers **183 → 188** · Concepts 62 · Synthesis 15
- Queue remaining pending: **6**

### Pause
- STOP after batch 1 per INGEST.md — await `continue` / `next` / `go`

## Deferred (do not start until READY_QUEUE current pending wave is fully ingested)

1. **Widen wiki charter** — update AGENTS.md Current Priority + add a first-class index section (e.g. Multi-agent systems & collective AI); former "non-physics islands" are in-scope.
2. **Island policy** — future: investigate when Islands stay islands vs graduate to topical hubs (avoid too many permanent islands).
3. **Thorough synthesis** — wait until all current staged papers are in the wiki before a broad multi-paper synthesis pass on the new cluster (and any backlog).

Recorded 2026-08-29 during ingest batch 1→2 handoff per user direction.

---

## [2026-08-29] ingest | Batch 2 — LLM conventions, GW Ori, OASIS, Si double-slit, O+O core–corona

### Papers created
- [[emergent-social-conventions-llm-populations]] — *Sci. Adv.* LLM population conventions / collective bias
- [[gw-ori-streamer-misalignment]] — GW Ori circumtriple disk streamer misalignment
- [[oasis-million-agent-social-simulator]] — OASIS million-agent social simulator
- [[atomic-scale-double-slit-si]] — atomic-scale double-slit on Si (*Nature*)
- [[equilibrated-fraction-oo-qcd]] — Ito & Hirano O+O equilibrated fraction / DCCI2

### Hubs touched
- Multi-agent: reverse-linked [[ai-agents-majority-following]] (in-scope note)
- Nuclear: [[alice-oo-nene-nuclear-geometry-flow]], [[nuclear-dense-matter-precision]] (A2b geometry vs core/corona)
- Disk/YSO neighbors: chondrite, IRAS FUor, DR21
- Diffraction neighbors: 3D ED, positronium, hot-electron phonons, attosecond STM

### Catalog
- Papers **188 → 193** · Concepts 62 · Synthesis 15
- Queue remaining pending: **1** (ASTRID z=0)

### Note
- Multi-agent papers parked under index Islands → Complex systems for now; charter promotion + thorough synthesis still deferred (see deferred block above).

### Pause
- STOP after batch 2 — await `continue` for final pending (ASTRID) then charter implementation.

---

## [2026-08-29] ingest | Batch 3 (final) — ASTRID z=0 MBH/LSS

### Paper created
- [[astrid-z0-mbh-lss]] — Zhou et al. *ApJ* 999:41; DF vs repositioning; non-monotonic BH bias; BHAD/seed/GSMF wounds

### Hubs touched
- Concept: [[dynamical-friction]]
- Synthesis: [[black-hole-feedback-and-changing-look-agn]], [[gravitational-wave-strong-field-probes]], [[cosmology-expansion-history-and-structure]]

### Catalog
- Papers **193 → 194** · Concepts 62 · Synthesis 15
- READY_QUEUE pending: **0** (this wave complete; 11 successes)

### Next
- Full AGENTS lint (appropriate at end of run)

---

## [2026-08-29] lint | Full AGENTS lint after READY_QUEUE wave (11 papers)

- Report: `LINT_REPORT_2026-08-29.md`
- Catalog: **194 papers · 62 concepts · 15 synthesis**
- Index complete; **0** unresolved wikilinks
- Orphan: [[tc-vertical-alignment]] only (accepted Earth-system island)
- Multi-agent pages no longer singleton-orphaned; synth hub intentionally deferred
- Patched synth links on GW Ori, Si double-slit, particle-view during lint

---

## [2026-08-29] charter | Steps 1–2 — widen scope + promote multi-agent section

### AGENTS.md
- Vault described as physics-first Karpathy wiki **plus** in-scope multi-agent / collective AI
- Current Priority rewritten; Islands kept for true one-offs
- No forced physics metaphors on multi-agent papers

### Index
- New top-level `## Multi-agent systems & collective AI` with the three LLM/agent papers
- Removed from Islands; Islands blurb notes graduation
- Root `index.md` counts → 194 + scope line

### Pipeline
- `INGEST.md` triage + `PIPELINE.md` stub updated for in-scope multi-agent

### Still deferred (not this step)
- Island graduation audit (step 3)
- Multi-agent synthesis hub (step 4)

---

## [2026-08-29] charter | Steps 3–4 — island graduation + multi-agent synthesis

### Step 3 — Island policy + audit
- Policy written into `AGENTS.md` (≥2–3 papers + clear question + not already owned; audit-then-move)
- **Graduated to first-class index sections:** Plasma & HED; High-energy astrophysics; Historical particle physics; Chemistry & biotech
- **Remain Islands:** [[chondrite-pressure-bump]], [[tc-vertical-alignment]], [[life2-telescope-array-biosignatures]]

### Step 4 — Synthesis
- Created [[multi-agent-collective-ai]] (Threads A/B/C: $, conventions/bias, OASIS scale)
- Linked from all three multi-agent paper pages; root + wiki index Synthesis tables updated
- Catalog: synthesis **15 → 16**

---

## [2026-08-29] coordinator | Grok Bot + Build/Cowork wiring (plan execute)

### Wave 0 defaults
- Analyzer: always ask; inbox threshold **5**; MSL dir `Documents/MSL`; status card yes; dual analyses both in raw + human wiki choice; Bot may scorecard

### Physics-Wiki
- Prompts: `COORDINATOR.md`, `ANALYZE_KICKOFF.md`, `COMPARE.md`, `COWORK_ANALYZE.md`
- Bot packs: `incoming/bot/` (Wiki only)
- Patched: `PIPELINE.md`, `AGENTS.md`, `ANALYZE.md`, `COPY.md`, `INGEST.md`
- Build skill: `.grok/skills/wiki-compare`
- Status: `incoming/_PIPELINE_STATUS.md` + Drive `Analyses/_PIPELINE_STATUS.md`

### MSL (sibling)
- Copied `Build_dir_v3.23` → `Documents/MSL` (source left in place)
- `AGENTS.md` + `docs/bot/` profile/skills (Roon = taste only; Bot researches new candidates)

### Human still must
- Create two grok.com Bots from paste packs
- Re-paste Cowork `COPY` + `COWORK_ANALYZE`
- Optional inbox routine on Wiki Bot

---

## [2026-08-31] ingest | Wave of 6 — vacuum imaging, urban routing, LRD BH mass, discrete gravity, path-integral photons, LZ EFT

`ingest all` on READY_QUEUE pending (staged 2026-09-03). Batches 5+1 completed in one run (6 successes this run; light lint threshold not hit).

### Papers created
- [[imaging-vacuum-fluctuations-qft]] — cold-atom QFT vacuum jitter (arXiv:2608.20311)
- [[urban-congestion-routing-app]] — Google Maps shadow-toll cities experiment (Islands / urban)
- [[direct-bh-mass-lrd-abell2744]] — first direct dynamical mass for z~7 LRD
- [[discrete-gravity-planck-cells]] — Chamseddine–Mukhanov discrete GR
- [[feynman-path-integral-single-photons]] — Feynman postulates with single photons
- [[lz-dm-eft-high-energy-recoil]] — LZ high-E NR + 293 EFT models; 2.6σ anomaly (preprint)

### Synthesis touched
- [[dark-matter-detection-channels]] (+ LZ channel row)
- [[black-hole-feedback-and-changing-look-agn]] (+ direct LRD mass)
- [[modified-speculative-gravity]] (+ discrete cells)
- [[measurement-problem-threads]] (+ path-integral / slits links)
- [[amo-quantum-state-control]] (+ vacuum imaging)

### Catalog
- Papers **194 → 200** · concepts 62 · synthesis 16
- READY_QUEUE: **0 pending**

---

## [2026-08-31] index | Move urban routing into multi-agent cluster

[[urban-congestion-routing-app]] removed from Islands; listed under **Multi-agent systems & collective AI** with the three LLM-agent papers. Synthesis [[multi-agent-collective-ai]] gains **Thread D** (human selfish vs system-optimal routing contrast — not an LLM paper).

---

## [2026-08-31] lint | Full AGENTS lint + chemistry/plasma synthesis

### New synthesis
- [[chemistry-biotech-methods]] — map for graduated Chemistry & biotech shelf
- [[plasma-hed-lab]] — map for graduated Plasma & HED lab shelf

### Lint
- Report: `LINT_REPORT_2026-08-31.md`
- Unresolved wikilinks: **0** (soft `[[log]]` excluded)
- Index complete for papers/concepts; synthesis **18** topical hubs
- Urban already in multi-agent; no new LRD/LZ/discrete hubs (owned)
- Light reverse links for a few synth-orphan papers

### Catalog
- Papers 200 · Concepts 62 · Synthesis **18** (+ measurement 1–7 refresher companion)

---

## [2026-09-05] ingest | Claude export wave (12 papers) + auto-continue

Overrides: `ingest all` / `no triage` / `auto-continue`. Batches 5+5+3; light lint @10 successes; full lint at empty queue.

### Papers created (12)
- [[missing-watts-tarantula]] — 30 Dor leaky wind bubble (ApJ 998:318)
- [[bh-thermo-far-from-equilibrium]] — dynamical BH first law / MTS entropy (arXiv:2512.11659)
- [[vacuum-birefringence-magnetar-xrays]] — magnetar X-ray VB fingerprint (arXiv:2604.10477)
- [[extracting-reasoning-traces-proprietary-llms]] — encrypted LLM reasoning break (arXiv:2608.09867)
- [[mirror-that-lies-diffractive-concealment]] — passive diffractive lying mirror (Nat Commun)
- [[electron-hole-migrate-molecule]] — attosecond hole-migration movie (Nat Phys)
- [[hi-intensity-mapping-meerkat]] — MeerKAT 21 cm autopower (ApJL)
- [[25gpps-diffractive-microscope]] — ~25 Gpx/s compressive microscope
- [[deepmind-hurricane-forecasting]] — WN-C cyclone AI / NHC 2025
- [[desktop-ct-electron-clouds]] — lab 3D orbital tomography
- [[recycling-idler-quantum-superresolution]] — multi-pass idler ~4× resolution
- [[woven-ferroelectric-domains-optical]] — KTN:Li woven domains + optical write

### Skipped
- `…phase-transition-hides-fingerprints.md` → **skipped_duplicate** of [[erte3-competing-cdw-time-domain]]

### Synthesis touched
- [[multi-agent-collective-ai]] — Threads E (trace security) + F (weather ML cousin)
- [[high-energy-astrophysics-multimessenger]] — Tarantula + magnetar VB rows
- [[black-hole-evaporation-energy-conditions]] — dynamical first-law addendum
- related_papers updates: chemistry, ultrafast, cosmology, condensed-matter topology

### Catalog
- Papers **200 → 212** · Concepts 62 · Synthesis 18

## [2026-09-12] ingest | 4-paper Cowork wave + lint

### Papers created
- [[ultraheavy-dm-levitated-magnet-polonaise]] — levitated mg magnet ultraheavy DM search (arXiv:2608.20464)
- [[baryon-semileptonic-polarization-entanglement]] — BESIII hyperon semileptonic via pol.+entanglement (Nature)
- [[eccentric-massive-protobinary-core-merger]] — massive YSO capture binary (Nat Astron)
- [[ch3oh-hcn-3i-atlas-outgassing]] — 3I/ATLAS CH3OH/HCN outgassing (ApJL)

### Synthesis
- **No new hub** — all four land in existing maps (DM channels, nuclear/flavor, HEA, chemistry + Islands planetary)
- Updated: [[dark-matter-detection-channels]], [[nuclear-dense-matter-precision]], [[high-energy-astrophysics-multimessenger]], [[chemistry-biotech-methods]]

### Catalog
- Papers **212 → 216** · Concepts 62 · Synthesis 18

## [2026-09-20] ingest | 7 analyses → 6 papers (LBT Yp merged)

`ingest all` after triage. No new synthesis hub (all owned).

### Papers
- [[rapid-orbital-decay-erassu-j060839]] — ultracompact DD; GW decay = GR
- [[unconventional-materials-light-dm]] — plasmon/CDW light-DM antennas (PRL roadmap)
- [[entanglement-islands-page-curves-kerr-ads]] — Kerr-AdS islands / Page jump
- [[lbt-yp-primordial-helium]] — LBT Yp I–V (methods+results analyses merged)
- [[zz-entanglement-higgs-decays]] — Higgs→ZZ entanglement
- [[topology-of-the-universe]] — cosmic topology review

### Catalog
- Papers **216 → 222** · Concepts 62 · Synthesis 18

## [2026-10-01] ingest | 20 analyses (ingest all)

### Special cases
- [[s301-sgra-spin-sensitive-star]] **updated** to *Nature* DOI 10.1038/s41586-026-10894-w (still a spin forecast, not a measurement)
- [[geodesic-tessellation-schwarzschild-holography]] merges arXiv:2609.21471 v1 + v2 foundations

### New pages (18)
- [[dynamics-informed-imputation]] · [[big-g-bipm-torsion-balance-nist]] · [[orbformer-wavefunction-foundation-model]]
- [[narrowband-tunable-euv-soft-xray-harmonics]] · [[extreme-loss-suppression-dipolar-molecules]] · [[quantum-jumps-of-sound]]
- [[tempos-metal-poor-o-stars]] · [[cosmic-lockdown-vacuum-tunneling]] · [[star-pt-correlations-qcd-critical]]
- [[phantom-halo-verlinde-surface-density]] · [[fdm-wave-lensing-hs0810]] · [[negative-mass-objects-in-the-sky]]
- [[cms-black-holes-sphalerons-svm]] · [[jet-aligned-halpha-cgm]]
- [[hrv-biofeedback-methods-review]] · [[hrv-resonance-baroreflex]] (new Physiology shelf; no synth hub yet)
- [[looking-inside-a-quantum-black-hole]]

### Synthesis
- No new hub. Touched AMO, ultrafast, chemistry, nuclear, DM, modified gravity, BH evaporation, entropic gravity, BH feedback, cosmology, HEA.

### Catalog
- Papers **222 → 240** · Concepts 62 · Synthesis 18

## [2026-10-05] ingest | Batch 1 — levitated entanglement, UFD iron, LyC leak, failed SNe, jet wake

### Papers created
- [[levitated-oscillator-stationary-entanglement]] — from `2026-10-01_arxiv-2602.03456_stationary-entanglement-levitated-oscillator-optical-field.md` (sonnet twin kept in raw, not a second page)
- [[megatron-ufd-iron-plateau]] — from `2026-10-02_arxiv-2510.05232_megatron-pop3-iron-plateau-ultra-faint-dwarfs.md`
- [[mxdfz4-4-lyc-emitter]] — from `2026-10-02_arxiv-2603.04517_mxdfz4-4-lyc-emitter-lya-halo-tracer.md`
- [[neutrino-flavor-failed-supernovae]] — from `2026-10-02_arxiv-2605.16504_neutrino-flavor-conversion-failed-supernova-rate.md`
- [[cms-jet-diffusion-wake]] — from `2026-10-02_doi-10.1103-g49y-8cjl_cms-jet-diffusion-wake-dijets-heavy-ion.md`

### Skipped
- `2026-10-02_doi-10.1038-s41586-026-10904-x_cft-spectra-rydberg-quantum-simulator.md` — skipped_duplicate of [[cft-spectra-rydberg-simulator]] (same DOI; no Deep Dive block to fold)

### Hubs touched
- Concepts: [[ultra-metal-poor-stars]], [[parton-jets]]
- Synthesis: [[amo-quantum-state-control]], [[nuclear-dense-matter-precision]], [[high-energy-astrophysics-multimessenger]], [[cosmology-expansion-history-and-structure]]

### Catalog
- Papers **240 → 245** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining after this batch: 6 pending rows (CHIME pair, BH occupation, PSR J1856, photonic topology, Gauss–Bonnet QNMs). Sonnet twin marked done with the levitated page.

## [2026-10-05] ingest | Batch 2 — CHIME autopower, ASTRID occupation, J1856, photonic Zak, Gauss–Bonnet

### Papers created
- [[chime-21cm-autopower-z1]] — from `2026-10-04_arxiv-2511.19620_chime-21cm-auto-power-detection-z1_plain.md` (technical twin kept in raw, not a second page)
- [[astrid-bh-occupation-fraction]] — from `2026-10-03_arxiv-2607.09853_black-hole-occupation-fraction-fossil-record.md` (same ASTRID box as [[astrid-z0-mbh-lss]], not a duplicate)
- [[psr-j1856-lightest-dns]] — from `2026-10-03_arxiv-2607.27333_psr-j1856-0039-lightest-double-neutron-star.md`
- [[photonic-momentum-space-topology]] — from `2026-10-03_arxiv-2609.38352_interferometric-readout-momentum-space-topology-photonic-circuit.md`
- [[gauss-bonnet-qnm-spectral-atlas]] — from `2026-10-04_arxiv-2608.06083_gauss-bonnet-black-hole-quasinormal-modes-spectral.md`

### Hubs touched
- Concepts: [[baryon-acoustic-oscillations]], [[dynamical-friction]]
- Synthesis: [[cosmology-expansion-history-and-structure]], [[black-hole-feedback-and-changing-look-agn]], [[gravitational-wave-strong-field-probes]], [[modified-speculative-gravity]], [[condensed-matter-topology-fractionalization]], [[high-energy-astrophysics-multimessenger]]

### Catalog
- Papers **245 → 250** · Concepts 62 · Synthesis 18
- Successes this run: 10. Queue remaining: 0.

## [2026-10-05] lint | Full AGENTS lint after headless ingest (10 papers)

- Report: `LINT_REPORT_2026-10-05.md`
- Catalog: **250 papers · 62 concepts · 18 synthesis** (+ companion refresher on disk)
- Index complete for every paper file; **0** unresolved wikilinks
- Light lint not run separately: the 10th success closed the queue, so this is the one full lint
- Patched primary reverse links and three pre-existing duplicate `last_updated` keys

## [2026-10-09] ingest | Batch 1 — 5D PBHs, Earth/Mars mix, Enceladus salts, Tesla skin, Sgr A* PeVatron

### Papers created
- [[primordial-black-holes-are-5d]] — from `2026-10-05_arxiv-2506.14874_primordial-black-holes-are-5d.md`
- [[volatile-depletion-hybrid-accretion]] — from `2026-10-05_doi-10.1038-s41550-026-02984-6_volatile-depletion-hybrid-accretion-earth-mars.md`
- [[enceladus-ice-grain-salt-segregation]] — from `2026-10-05_doi-10.1126-sciadv.aee7256_enceladus-ice-grain-salt-segregation-cassini-cda.md`
- [[tesla-thermoformed-tactile-sensor]] — from `2026-10-08_tesla-patent-US20260310299A1_thermoformed-3d-tactile-sensor-robot-hand.md`
- [[sgr-a-pevatron-magnetic-penrose]] — from `2026-10-09_arxiv-2609.04051_sgr-a-pevatron-magnetic-penrose-process.md`

### Hubs touched
- Concepts: [[primordial-black-holes]]
- Synthesis: [[modified-speculative-gravity]], [[dark-matter-detection-channels]], [[high-energy-astrophysics-multimessenger]], [[smbh-stellar-encounters]]

### Catalog
- Papers **250 → 255** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining after this batch: 5.

## [2026-10-09] ingest | Batch 2 — LM scaling, GRB 220706A, ReLU ensemble, z=4.95 radio galaxy, MUSE lenses

### Papers created
- [[model-growth-looping-scaling-exponents]] — from `2026-10-09_arxiv-2609.19107_model-growth-looping-scaling-exponents.md`
- [[grb-220706a-month-long-engine]] — from `2026-10-09_arxiv-2609.22426_grb-220706a-month-long-engine-luminous-supernova.md`
- [[deep-relu-statmech-realization]] — from `2026-10-09_arxiv-2609.22965_deep-relu-exact-statistical-mechanics-realization.md`
- [[radio-galaxy-z4946]] — from `2026-10-09_arxiv-2609.28632_most-powerful-radio-galaxy-z4946.md`
- [[muse-desi-lens-confirmation]] — from `2026-10-09_lin-2026-apjs-286-9_muse-confirmation-desi-lens-candidates.md`

### Hubs touched
- Concepts: [[strong-gravitational-lensing]], [[time-delay-cosmography]]
- Synthesis: [[cosmology-expansion-history-and-structure]], [[high-energy-astrophysics-multimessenger]], [[black-hole-feedback-and-changing-look-agn]]

### Islands
- Planetary shelf now 4 papers (chondrite, 3I/ATLAS, Earth/Mars mix, Enceladus) — **graduation candidate**, not moved this run.
- New ML/computation Islands subsection (scaling exponents + ReLU ensemble). Tesla patent stays under instrumentation.

### Catalog
- Papers **255 → 260** · Concepts 62 · Synthesis 18
- Successes this run: 10. Queue remaining: 0.

## [2026-10-09] lint | Full AGENTS lint after headless ingest (10 papers)

- Report: `LINT_REPORT_2026-10-09.md`
- Catalog: **260 papers · 62 concepts · 18 synthesis** (+ companion refresher on disk)
- Index complete for every paper file; **0** unresolved page targets
- Light lint not run separately: the 10th success closed the queue, so this is the one full lint
- Patched primary reverse links; no duplicate `last_updated` keys
- Planetary Islands (4 papers) flagged as a graduation candidate; not migrated

## [2026-10-31] ingest | 10 analyses

- [[quantised-inertia-failed-derivation]] — card applied; pass test PASS on the written page (status, title, five reads, no concept page, hub denies the abstract)
- [[coleoid-3d-genome-architecture]] · [[coexisting-spin-vibrational-orbital-excitations]] · [[gravity-stretched-light-solidified-fibers]]
- [[quantum-birthmarks-ergodicity-breaking]] · [[nonlinear-circular-dichroism-berry-curvature]]
- [[sign-changing-dark-energy-teleparallel]] · [[xuv-stimulated-raman-phase-control-helium]]
- [[star-oxygen-jet-quenching]] · [[super-chandrasekhar-magnetized-white-dwarfs]]

No new synthesis hub. [[modified-speculative-gravity]] states the 2016 QI derivation fails on recomputation.

## [2026-11-15] ingest | Batch 1 — local DCBH weather, hypersoft X-rays, LVK silence, one positron, auroral rulers

### Papers created
- [[direct-collapse-black-holes-local-lw]] — from `2026-09-22_doi-10.1093-mnras-stag1230_hunting-first-cosmic-giants-direct-collapse-black-holes.md`
- [[hypersoft-x-ray-sources]] — from `2026-09-24_doi-10.1038-s41550-026-02959-7_hypersoft-x-ray-sources-low-energy-cosmic-emitters.md`
- [[lvk-o4a-cosmological-gwb]] — from `2026-10-24_doi-10.1103-dlfv-z6m2_lvk-o1-o4a-cosmological-gwb-implications.md`
- [[one-positron-quantum-cyclotron]] — from `2026-10-24_doi-10.1103-gbkc-6nlj_one-positron-quantum-cyclotron.md`
- [[alfvenic-modulation-auroral-potential]] — from `2026-10-26_doi-10.1029-2026JA035658_alfvenic-modulation-quasi-static-potential-optical.md` (Islands; cited figures were missing at copy)

### Skipped
- `2026-10-05_doi-10.1103-g12h-93th_primordial-black-holes-five-dimensional.md` — skipped_duplicate of [[primordial-black-holes-are-5d]] (same DOI 10.1103/g12h-93th; no Deep Dive block to fold)

### Hubs touched
- Concepts: [[stochastic-gw-background]], [[type-ia-supernovae]]
- Synthesis: [[black-hole-feedback-and-changing-look-agn]], [[cosmology-expansion-history-and-structure]], [[gravitational-wave-strong-field-probes]], [[high-energy-astrophysics-multimessenger]], [[dark-matter-detection-channels]], [[amo-quantum-state-control]]
- Also linked [[early-universe-popiii-flash-ionization]] (different heavy-seed channel)

### Catalog
- Papers **270 → 275** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining: 14 pending.

## [2026-11-15] ingest | Remainder — cluster gas motion, Yang–Mills existence, reconnection, spin ice, atmospheres, heavy quarks, Lean, LHCb, LIGO squeeze, gluons, eml, RF limits

Pauses after each batch and after the light lint were waived (`continue and no need to ask again`). Twelve new paper pages. The Yang–Mills deep dive and the 10 Nov assessment are folded into [[yang-mills-existence-mass-gap]], not extra catalog papers.

### Papers created
- [[rotational-ksz-cluster-motions]] — Goldstein & Hill; internal gas motion, not the pairwise force law
- [[yang-mills-existence-mass-gap]] — primer + deep dive + YMGroup assessment-1; Wightman limit certified, mass gap open
- [[gravitational-field-reconnection]] — slippage test; no worked spacetime
- [[particle-anti-spin-ice]] — pentaheptite plateau; square crystal is simulation only
- [[giant-impact-atmosphere-retention]] — Islands; valley exists in the no-impact control
- [[heavy-quark-non-gaussian-transport]] — lopsided kick tails; no collider shift
- [[lean-proof-assistant]] — Islands; Nov 7 primer status points at the Nov 10 verdict
- [[lhcb-b0-mumu-run3]] — 3.0σ evidence; rates match the Standard Model
- [[ligo-frequency-dependent-squeezing]] — one index row, under quantum metrology
- [[gluon-production-cgc-bcfw]] — re-derives the known dilute–dense amplitude
- [[eml-single-operator]] — Islands, Formal mathematics; completeness is a sketch
- [[icbe-emf-whole-body-limits]] — Islands, RF exposure; not merged with HRV

### Hubs touched
- Concepts: [[frozen-in-gravity]], [[ksz-effect]], [[parton-jets]]
- Synthesis: [[nuclear-dense-matter-precision]], [[condensed-matter-topology-fractionalization]], [[gravitational-wave-strong-field-probes]], [[amo-quantum-state-control]], [[cosmology-expansion-history-and-structure]]
- [[modified-speculative-gravity]] left unchanged. The reconnection page points there only to say the rewrite is ordinary GR.

### Catalog
- Papers **275 → 287** · Concepts 62 · Synthesis 18
- Successes this run: 5 + 12 = 17. Queue remaining: 0 pending.
- Inbox leftovers not ingested: lunar-tidal frame degeneracy; Lieb–Robinson 1d continuum fermions.

## [2026-11-15] lint | Full lint after empty queue

Light lint (due at success 10) folded into `LINT_REPORT_2026-11-15.md`. The intermediate pause was waived. Catalog matches disk: 287 papers, 62 concepts, 19 synthesis files (18 hubs + companion). Verdict PASS. One intentional one-way link remains: reconnection → [[modified-speculative-gravity]].

## [2026-11-22] ingest | NVIDIA board memo — step aside, then lock the door

One pending row. Deep Truth memo, not a Framework paper. No matching directive. No twin. No existing DOI or title page.

### Papers created
- [[nvidia-board-jensen-huang-exit]] — from `2026-11-21_deep-truth_nvidia-board-jensen-huang-exit.md`. Islands shelf (tech industry and corporate governance). Verdict filed as the memo’s split: 11 Nov resignation defensible; 17 Nov no-return call premature on the public record (52 / 30 / 18).

### Hubs touched
- Synthesis: [[multi-agent-collective-ai]] — one out-of-scope sentence so the memo is not filed as an agent-population paper. No concept page.

### Catalog
- Papers **287 → 288** · Concepts 62 · Synthesis 18
- Successes this run: 1. Queue remaining: 0 pending.

## [2026-11-22] lint | Full lint after empty queue

One success, so no separate light lint. Catalog matches disk: 288 papers, 62 concepts, 19 synthesis files (18 hubs + companion). Verdict PASS. Report: `LINT_REPORT_2026-11-22.md`.

## [2026-11-28] ingest | Batch 1 — lunar-tide degeneracy, continuum Lieb–Robinson, water core hole, NV tunneling, modular slope

Headless run (`INGEST_HEADLESS.md`): no triage stop, no batch pause. No matching ingest-directive card. No twins. No existing DOI or title page for any of the five.

### Papers created
- [[lunar-tidal-frame-degeneracy]] — from `2026-11-08_doi-10.3847-1538-4357-aeacd5_lunar-tidal-frame-degeneracy-sine-quadrature.md`. Islands, geodesy. Cross coefficient ≡ Moon tilt / 3. No data, no detection.
- [[lieb-robinson-1d-continuum-fermions]] — from `2026-11-13_arxiv-2611.11655_lieb-robinson-bound-1d-continuum-fermions.md`. State-weighted, 1D only, exponentially bent cone.
- [[water-ultrafast-double-dissociation]] — from `2026-11-19_doi-10.1103-c1hm-82p2_water-ultrafast-double-dissociation.md`. Singlet atomic oxygen, not OH. Two H atoms not coincidence-confirmed.
- [[nv-charge-equilibration-tunneling]] — from `2026-11-19_doi-10.1103-l3yf-k48t_nv-charge-equilibration-tunneling.md`. Temperature-flat tunnel from nitrogen. Absolute times are a fit.
- [[spinless-modular-bootstrap-large-c]] — from `2026-11-20_hexagon-2611.00174v1_spinless-modular-bootstrap-large-c.md`. Large-$c$ slope 9.1266. Deep dive folded into the page. Does not reach $c/12$.

### Hubs touched
- Concepts: [[color-centers]] (NV charge clock added; no new concept stub)
- Synthesis: [[chemistry-biotech-methods]] (Thread E), [[ultrafast-optics-and-solid-state-emitters]] (Thread B)
- No new synthesis hub. Lunar tide stays an Islands singleton. Lieb–Robinson and the modular slope do not get concept stubs.

### Catalog
- Papers **288 → 293** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining: 5 pending.

## [2026-11-28] ingest | Batch 2 — weak-coupling Hawking–Page, null-cone gravity, Euclid J1504, ATLAS instantons, Cas A dust

Headless run continued with no pause. No matching ingest-directive card. No twins. No existing DOI or title page for any of the five. Deep dives stay inside the paper pages.

### Papers created
- [[hawking-page-weak-coupling]] — from `2026-11-20_hexagon-2611.00175v1_hawking-page-transition-weak-coupling.md`. $\mathcal{N}=4$ quartic coefficient negative. Computation, not a proof that the line stays first order at all couplings.
- [[algebraic-quantization-gravity-null-cone]] — from `2026-11-25_arxiv-2611.34924_algebraic-quantization-gravity-null-cone_rev3.md`. $A/4$ and $106/45$ check. Finite diamond states are conditional on trace gluing.
- [[euclid-quasar-z8-j1504]] — from `2026-11-25_doi-10.1051-0004-6361-202662243_euclid-quasar-z8-j1504.md`. $z=8.129$. Mass is a calibration range around $3.6\times10^8\,M_\odot$. Not the 31-quasar census.
- [[atlas-qcd-instanton-search]] — from `2026-11-27_arxiv-2611.22092_atlas-qcd-instanton-search-low-mass-isotropic.md`. 3.5σ systematic-limited shape excess. Not an instanton discovery.
- [[cas-a-jwst-dust-clumps]] — from `2026-11-28_doi-10.3847-2041-8213-aea901_cas-a-jwst-dust-clumps-shell-merger.md`. One grain family per clump. Shell merger is a qualitative consistency check.

### Hubs touched
- Concepts: [[black-hole-thermodynamics]] (weak-coupling sign; area law is weighting, not a microstate count)
- Synthesis: [[black-hole-evaporation-energy-conditions]], [[entropic-information-gravity]], [[black-hole-feedback-and-changing-look-agn]], [[nuclear-dense-matter-precision]], [[high-energy-astrophysics-multimessenger]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **293 → 298** · Concepts 62 · Synthesis 18
- Successes this run: 10. Queue remaining: 0 pending.

## [2026-11-28] lint | Full lint after empty queue

Ten successes, so the light lint is the full lint. Catalog matches disk: 298 papers, 62 concepts, 19 synthesis files (18 hubs + companion). Verdict PASS. Report: `LINT_REPORT_2026-11-28.md`.

## [2026-11-28] ingest | ATLAS instantons — re-source to DD-1 deep-dive version

One-time exception to “raw/ is immutable,” this file only. The 2026-11-28 ingest used the pre-dive analysis while DD-1 was still running. The old raw and archive copies (191,313 bytes, sha256 `1256aa46d0c2eaf5…`) were moved to `_to_delete\raw-analyses\` and `_to_delete\incoming-md-archive\`. Nothing was deleted. The deep-dive file (203,466 bytes, sha256 `ff9d311ee6fcd408…`) is the old file plus `## Appendix — Deep-Dive Discussion Log, DD-1 (2026-11-28)`; the first 191,313 bytes match. It now sits in `raw/analyses/` and `incoming/md/archive/` under the same basename. The `incoming/md` root no longer holds it.

[[atlas-qcd-instanton-search]] keeps the existing claims and adds **Deep-dive clarifications**: rates are calculable only where instantons are rare (exponential in 1/coupling, collision energy as a size filter, factor-of-about-20 band); soft QCD is simulated because tuning the signal corner is circular; the 10–20 GeV track-sum window is a partial mass cut whose shape is theory-insensitive, and the harder-window nulls do not probe that corner; ABCD is a data prediction plus a simulation-averaged non-closure correction (Epos uncorrected miss up to 20% against a ~14% signal). No new result. [[eta-prime-mesic-nucleus]], [[nuclear-dense-matter-precision]], and the index row were left unchanged.

## [2026-11-28] ingest | Gluon CGC/BCFW — re-source to deep-dive version

One-time exception to “raw/ is immutable,” this file only. The 2026-11-15 ingest used the pre-dive analysis. The old raw and archive copies (50,555 bytes, sha256 `0b9dc752fbfadd6c…`) were moved to `_to_delete\raw-analyses\` and `_to_delete\incoming-md-archive\`. Nothing was deleted. The deep-dive file (61,774 bytes, sha256 `1a775364833a9926…`) is the old file plus `## Appendix — Deep-Dive Discussion Log (2026-11-08)` (Q1–Q7); the first 50,555 bytes match. It now sits in `raw/analyses/` and `incoming/md/archive/` under the same basename. The `incoming/md` root no longer holds it. The leftover `…_deepdive-pending.md` (13,482 bytes, sha256 `b12f44a93125d487…`) was moved to `_to_delete\incoming-md\`. The copy already in `incoming/md/_to_delete/` was left in place. Figure links and both PNGs were left as they were.

[[gluon-production-cgc-bcfw]] keeps the existing claims and adds **Deep-dive clarifications**: BCFW is a complex dial on two momenta, rebuilt from the blowups, and valid only if the amplitude dies at large dial (Appendix C falloff); each blowup is two smaller physical amplitudes; the §4.2 transverse coordinates keep a nucleus gluon attached to the source; the two new poles are an on-shell nucleus gluon (§5 bootstrap) and an eikonal split of the fast source line (§7), and the shifted legs choose which poles appear. No new result. The index row, [[parton-jets]], [[alice-jpsi-gluon-saturation]], [[cms-jet-diffusion-wake]], [[yang-mills-existence-mass-gap]], and [[atlas-qcd-instanton-search]] were left unchanged.

## [2026-12-22] ingest | Batch 1 — Swingle MERA, axion tutorial, Kokotajlo podcast, optical time reflection, HWO imager

`ingest all`. No matching ingest-directive card. No `g_` twins. No existing DOI or title page for any of the five. The Swingle source includes a 2026-12-05 deep-dive appendix; those clarifications are folded into the paper page.

### Pages created
- [[swingle-large-n-mera-holography]] — from `2026-11-30_arxiv-1209.3304_swingle-large-n-mera-holographic-spacetimes.md`. Large-N scrambled MERA turns the 2009 entropy bound into a discrete Ryu–Takayanagi equality. MERA-as-AdS stays contested. DD-1 appendix folded.
- [[qcd-axion-strong-cp-tutorial]] — from `2026-12-02_deep-dive_dark-matter-axions.md`. Tutorial through Baudis, not a paper and not a detection. Suggested concept stubs were not created.
- [[kokotajlo-superintelligent-ai-podcast]] — from `2026-12-05_podcast_lex-fridman-506-kokotajlo-superintelligent-ai.md`. Podcast summary in the multi-agent cluster. Credences, not measurements. No operational incident detail.
- [[optical-time-refraction-reflection]] — from `2026-12-06_arxiv-2601.05566-2605.15632_part1of1_optical-time-refraction-and-reflection.md`. Combined preprint analysis of an ~8 fs ENZ switch. Opposite-helicity control missing in the preprint.
- [[hwo-high-resolution-imager]] — from `2026-12-06_arxiv-2610.29957_hwo-high-resolution-imager-design.md`. Islands instrumentation next to Life 2.0. Quoted 9.35 mas pixel and radiator story fail a check of the paper’s own numbers.

### Hubs touched
- Concepts: [[epsilon-near-zero]], [[fieldoscopy]]
- Synthesis: [[dark-matter-detection-channels]], [[ultrafast-optics-and-solid-state-emitters]], [[multi-agent-collective-ai]], [[black-hole-evaporation-energy-conditions]], [[entropic-information-gravity]], [[nuclear-dense-matter-precision]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **298 → 303** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining: 7 pending.

## [2026-12-22] ingest | Batch 2 — EUV silicon craters, perfect monitor, MoS₂ 2p, MG B2016 dual AGN, LEDA 4014647

`continue` after batch 1. No matching ingest-directive card. No `g_` twins. No existing DOI or title page for any of the five. No deep-dive companions in `raw/analyses/` for this batch.

### Pages created
- [[euv-ldw-silicon-craters]] — from `2026-12-06_doi-10.1038-s41598-026-74550-z_euv-ldw-silicon-craters.md`. SACLA 13.5 nm single shots drill repeatable silicon craters. MD depths miss by 2.5–3×. Lite analysis; supplement unread. Defocus claim sits awkwardly with the dose rule.
- [[perfect-monitor-surface-sensing]] — from `2026-12-06_doi-10.1103-3f8l-5ykv_perfect-monitor-surface-sensing.md`. Islands sensing theory. Optimal monitor counts only the skin. Sphere variance 5/6 for concentration and 7/10 for gradients. Monitor is exactly twice as noisy as an absorber.
- [[bilayer-mos2-2p-interlayer-exciton]] — from `2026-12-09_doi-10.21203-rs.3.rs-6734783-v1_2p-interlayer-exciton-bilayer-mos2.md`. Unreviewed preprint. Interlayer 2p identified most strongly by a g-factor sign flip. Anticrossing evidence is weaker.
- [[mg-b2016-compact-dual-agn]] — from `2026-12-10_doi-10.3847-1538-4357-aeaed4-2041-8213-aec41d_part1of1_mg-b2016-112-compact-dual-agn.md`. Two papers, one wiki page. Dual-engine reading at about 3σ. Masses unsettled; consistent recipe gives about 1:18.
- [[leda-4014647-rogue-one]] — from `2026-12-11_doi-10.1093-mnras-stag1895_leda-4014647-rogue-one.md`. Dark-matter-rich dwarf on the NGC 1052 trail. Not trail-born. Interloper versus progenitor stays open.

### Hubs touched
- Concepts: [[dual-agn]], [[supermassive-black-hole-binaries]], [[strong-gravitational-lensing]]
- Synthesis: [[black-hole-feedback-and-changing-look-agn]], [[dark-matter-detection-channels]], [[cosmology-expansion-history-and-structure]], [[ultrafast-optics-and-solid-state-emitters]], [[condensed-matter-topology-fractionalization]]
- No new concept stub. No new synthesis hub. Perfect-monitor page stays Islands.

### Catalog
- Papers **303 → 308** · Concepts 62 · Synthesis 18
- Successes this run: 10. Queue remaining: 2 pending. Next `continue` triggers light lint.

## [2026-12-22] lint | Light lint after 10 successes

Catalog matched disk: 308 papers, 62 concepts, 19 synthesis files (18 hubs + companion). No true orphans. No broken wikilinks on the ten pages ingested this run. Reverse-links added for cousins of the new pages, including [[dynamical-friction]] → [[mg-b2016-compact-dual-agn]]. [[perfect-monitor-surface-sensing]] gained an outbound link to [[index]]. Pre-existing `quantum-jamming` paper/concept slug pair left as-is.

## [2026-12-22] ingest | Batch 3 — magic-angle TBG; mechanistic indicators of LLM understanding

`continue` after light lint. No matching ingest-directive card. No `g_` twins. No existing DOI or title page for either source. No deep-dive companions in `raw/analyses/`. The TBG analysis mentions DD-1; those companions were not staged into `raw/`.

### Pages created
- [[magic-angle-tbg-insulator-superconductivity]] — from `2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity.md`. Two 2018 Nature papers, one wiki page. Half-filling insulators and hole-side superconductivity near 1.1°. Phenomena reproduced; Mott and pairing labels contested.
- [[mechanistic-indicators-llm-understanding]] — from `2026-12-18_arxiv-2507.08017v5_mechanistic-indicators-understanding-llms.md`. Islands ML shelf. Three tiers of understanding plus a motley mix of mechanisms. Lite digest. Not a multi-agent paper. Graduation of the ML shelf not proposed.

### Hubs touched
- Synthesis: [[condensed-matter-topology-fractionalization]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **308 → 310** · Concepts 62 · Synthesis 18
- Successes this run: 12. Queue remaining: 0 pending. Next `continue` triggers full AGENTS lint.

## [2026-12-22] lint | Full AGENTS lint after queue empty

Catalog matched disk: 310 papers, 62 concepts, 19 synthesis files (18 hubs + companion). No index orphans. No broken wikilinks on the twelve pages ingested this run. Wiki-wide unresolved targets remain the historical `[[wikilinks]]` tokens in this log. [[mg-b2016-compact-dual-agn]] one-liner now keeps the dual-engine reading at about 3σ, matching [[dual-agn]] and [[black-hole-feedback-and-changing-look-agn]]. [[swingle-large-n-mera-holography]] and [[entropic-information-gravity]] `related_papers` now match links already in the body. Inbox `incoming/md/` still holds unstaged DD companions and the 2026-12-21 de Sitter M-theory analysis; none of those files is in `raw/`. Report: `LINT_REPORT_2026-12-22.md`. Verdict: PASS.

## [2026-12-25] ingest | Batch 1 — five legacy primers: AC circuits, generators, rail power, inflation, QC talk

`ingest all`, including the three 2025-07-31 engineering primers. Legacy-notebooklm-import card applied to all five. No `g_` twins. No existing wiki pages for these sources. No deep-dive companions.

### Pages created
- [[ac-circuits-from-qft-view]] — primer. Hot/neutral/ground loop. Neutral treated as live. Household fields classical. Legacy card pass.
- [[generators-and-magnetism]] — primer. Faraday induction. Station generators about 10–25 kV. Virtual photons do not push. Legacy card pass.
- [[streetcar-and-high-speed-rail-power]] — primer. DC tram loop and 25 kV Shinkansen. Rails and overhead not safe to touch. Unverified rail-electrocution, braking-recovery, and wildlife claims left unverified. Legacy card pass.
- [[inflation-modes-and-horizons]] — primer. Horizon exit freezes $\phi$ and $\zeta$. Inflation supported, not proven. GWs unseen. Density ripples do not explain baryon asymmetry. Legacy card pass.
- [[elementary-quantum-computing-talk]] — primer. Not a record of the ACM talk. Interference, not free parallelism. Legacy card pass.

### Hubs touched
- Concepts: [[baryon-acoustic-oscillations]], [[magnons]], [[no-signaling]]
- Synthesis: [[cosmology-expansion-history-and-structure]]
- No new concept stub. No new synthesis hub.
- Islands: new electrical-engineering / power shelf with the three 2025-07-31 primers. Graduation proposed, not applied.

### Catalog
- Papers **310 → 315** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining: 20 pending. Next `continue` takes batch 2.

## [2026-12-25] ingest | Batch 2 — CMB, Rubin/JWST cooler, excitons, OAM, running couplings

`ingest all, no need to pause`. Legacy-notebooklm-import card applied to all five primers. No `g_` twins. No existing wiki pages. No deep-dive companions.

### Pages created
- [[cosmic-microwave-background-primer]] — primer. 2.725 K, $10^{-5}$ ripples; denser large-scale regions look colder. SPT $H_0$ 66.66. Radio-galaxy dipole is in the counts. Missing-matter item unverified. Legacy card pass.
- [[rubin-optics-jwst-cryocoolers]] — primer. Rubin TMA, images only. JWST MIRI: three-stage PTC plus J-T, two helium loops. Cooler power numbers unverified. Islands instrumentation. Legacy card pass.
- [[excitons-phonons-virtual-particles]] — primer. Acoustic phonons Goldstone; optical not. Cooper pairs conventional SC only. Screening ≠ effective mass. Legacy card pass.
- [[orbital-vs-spin-angular-momentum]] — primer. Plane wave has linear momentum, not OAM. Left/right convention differs. Legacy card pass.
- [[running-couplings]] — primer. $\alpha$ 1/137→1/128 at $Z$. QCD asymptotic freedom. SM couplings do not quite meet. Legacy card pass.

### Hubs touched
- Concepts: [[baryon-acoustic-oscillations]], [[hubble-tension]]
- Synthesis: [[cosmology-expansion-history-and-structure]], [[nuclear-dense-matter-precision]], [[condensed-matter-topology-fractionalization]], [[ultrafast-optics-and-solid-state-emitters]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **315 → 320** · Concepts 62 · Synthesis 18
- Successes this run: 10. Queue remaining: 15 pending.

## [2026-12-25] lint | Light lint after 10 successes

Catalog matched disk at that point: 320 papers, 62 concepts, 19 synthesis files. No index orphans among pages then on disk. No broken wikilinks on the ten new primer pages. Reverse links present for pages touched in batches 1–2. User override: no pause.

## [2026-12-25] ingest | Batch 3 — spin foams, strings, entangled atom, nanocavity polaritons, dwarf runaway

Legacy card on the three primers and the dwarf paper. Nanocavity is a normal v3.17 analysis. Spin-foam and entangled-atom pages written as proposals.

### Pages created
- [[spin-foams-matter-coupling]] — primer; proposal. LQG unconfirmed. Bounce and white holes stay hopes of simplified models. Legacy card pass.
- [[string-theory-points-to-vibrations]] — primer. Graviton mode automatic. No experimental confirmation. Legacy card pass.
- [[atomic-wave-function-entangled-fields]] — primer; proposal. Atom as Fock-space fields. Entanglement cannot signal. AdS/CFT is not our universe. Legacy card pass.
- [[nanocavity-exciton-polaritons]] — DOI 10.1103/gc15-qsvf. ~4 fJ switch estimate; classical polariton crowd; 4 K; slow brightness recovery. No legacy card.
- [[isolated-early-type-dwarf-galaxy]] — dE01+09 ~1 Mpc from NGC 524. Group quench plus possible runaway. Legacy card pass.

### Hubs touched
- Concepts: [[loop-quantum-cosmology]], [[no-signaling]], [[bell-tests]]
- Synthesis: [[cosmology-expansion-history-and-structure]], [[condensed-matter-topology-fractionalization]], [[measurement-problem-threads]]
- No new concept stub.

### Catalog
- Papers **320 → 325** · Concepts 62 · Synthesis 18
- Successes this run: 15. Queue remaining: 10 pending.

## [2026-12-25] ingest | Batch 4 — GWTC-4, graphene Dirac fluid, librational cooling, Floquet Kitaev, under-barrier tunneling

Legacy card on all five.

### Pages created
- [[gwtc-4-catalog]] — 128 new candidates, 218 total. GW230814 Livingston alone. Relativity tests in companion paper. Legacy card pass.
- [[quantum-critical-flow-graphene]] — $\sigma_Q \approx (4\pm1)\,e^2/h$. WF violation $>200$. High-T return to $L_0$ unverified. Legacy card pass.
- [[librational-cooling-nanoparticle]] — $n=0.04$, purity 92%, room temperature. Torque and GHz-spin remarks unverified. Legacy card pass.
- [[non-equilibrium-topological-order]] — 26/27 and up to 58 qubits. No quantum-advantage claim. Legacy card pass.
- [[under-the-barrier-electron-dynamics]] — under-barrier recollision. $I^{-3/2}$ scalings unverified. Legacy card pass.

### Hubs touched
- Synthesis: [[gravitational-wave-strong-field-probes]], [[amo-quantum-state-control]], [[condensed-matter-topology-fractionalization]], [[ultrafast-optics-and-solid-state-emitters]]
- No new concept stub.

### Catalog
- Papers **325 → 330** · Concepts 62 · Synthesis 18
- Successes this run: 20. Queue remaining: 5 pending.

## [2026-12-25] ingest | Batch 5 — Rényi CFT, fluid of light, Riess JWST H0, ODIN LAEs, Sgr B2

Legacy card on all five. Queue then empty.

### Pages created
- [[renyi-entropy-cft-universality]] — form universal; $f$ theory-dependent. Hot spots fail above 2D. Legacy card pass.
- [[binary-fluid-of-light]] — PRL DOI 10.1103/s58b-3mmx. Saturation crosses spin and density branches. Legacy card pass.
- [[hubble-constant-hst-jwst-riess]] — JWST matches HST Cepheids to ~0.03 mag. Full HST $H_0=73.2\pm0.9$. Legacy card pass.
- [[odin-lyman-alpha-emitter-clustering]] — bias rises with $z$; occupation 3–7%. COSMOS +10% unverified, left out. Legacy card pass.
- [[jwst-sagittarius-b2]] — unreviewed preprint. Hidden massive stars, escaping radiation, no widespread YSOs. Legacy card pass.

### Hubs touched
- Concepts: [[hubble-tension]], [[type-ia-supernovae]], [[cosmic-web]]
- Synthesis: [[cosmology-expansion-history-and-structure]], [[high-energy-astrophysics-multimessenger]], [[condensed-matter-topology-fractionalization]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **330 → 335** · Concepts 62 · Synthesis 18
- Successes this run: 25. Queue remaining: 0 pending.

## [2026-12-25] lint | Full AGENTS lint after queue empty

Catalog matched disk: 335 papers, 62 concepts, 19 synthesis files (18 hubs + companion). No index orphans. No broken wikilinks on the 25 pages ingested this run. Wiki-wide unresolved targets: 0 outside the historical `[[wikilinks]]` token in this log. [[loop-quantum-cosmology]] now states the bounce as a simplified-model proposal. [[hubble-tension]] records the Riess JWST cross-check and the SPT 2025 CMB value without closing the mismatch. Inbox `incoming/md/` still holds unstaged analyses and DD companions; none of those files is in this queue. Report: `LINT_REPORT_2026-12-25.md`. Verdict: PASS. User override: no pause after lint.

## [2026-12-26] correction | Five NotebookLM-import pages checked against full papers

- [[odin-lyman-alpha-emitter-clustering]] — occupation by redshift corrected to about 6.7%, 4.7%, and 3.2%; LAE phase to 40–180 Myr; contamination to 23%, 12%, and 15%; unsupported 0.2 dex assembly-bias remark removed.
- [[librational-cooling-nanoparticle]] — active laser phase-noise cancellation added as the step that made the purity possible.
- [[quantum-critical-flow-graphene]] — the peak Wiedemann–Franz violation now carries its low-temperature condition.
- [[isolated-early-type-dwarf-galaxy]] — imaging credited to Legacy Survey and CFHT, not SDSS.
- [[jwst-sagittarius-b2]] — $A_V$ of 100 no longer attached to young stellar objects.

No pages added or removed. `raw/` unchanged; where a legacy analysis disagrees, the page's Sources line says so.

## [2026-12-26] ingest | Bell interference, black-phosphorus metric map, Solar-System DE/DM tests

Normal v3.17 analyses. Legacy card did not apply. No copy. incoming/md untouched.

### Pages created
- [[bell-violation-unentangled-photons]] — four-photon interference stands; Bell violation disputed, not established.
- [[quantum-metric-tensor-black-phosphorus]] — supplement unread; three tensor components from two slopes; separate from [[quantum-metric-spin-momentum-locking]].
- [[solar-system-dark-energy-dark-matter-tests]] — arXiv version; chameleon objections kept: screened Earth and 2012 range theorem.

### Hubs touched
- Concepts: [[bell-tests]], [[no-signaling]], [[dark-energy-equation-of-state]]
- Synthesis: [[measurement-problem-threads]], [[condensed-matter-topology-fractionalization]], [[cosmology-expansion-history-and-structure]], [[dark-matter-detection-channels]], [[modified-speculative-gravity]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **335 → 338** · Concepts 62 · Synthesis 18
- Successes this run: 3. Queue remaining: 0 pending.

## [2026-12-26] ingest | Five repaired NotebookLM imports — GW250114 area law, exploding PBH toy model, fractional skyrmions, algebraic skin effect, randomized-measurement metrology

Legacy-notebooklm-import card applied. Source note on each page: legacy AI analysis, rewritten from the arXiv text (2026-12-26); journal version not compared. No copy. incoming/md untouched. 995s-wxl7 left pending.

### Pages created
- [[gw250114-area-law]] — 4.4 sigma main analysis, at least 3.4 sigma every cut; ~60% area rise is Claude arithmetic; overtone Kerr match only about 30%; separate from [[horizon-direct-wave-gw250114]], linked both ways.
- [[exploding-primordial-black-hole]] — toy model with assumed dark charge; over 90% in 10 years is a best case, not a forecast; no such explosion seen.
- [[singular-fractional-skyrmions]] — charge about one half, not exactly; stable means long-lived, decay time about 0.5 s, some still seen at 2 s; QI uses are suggestions only.
- [[algebraic-non-hermitian-skin-effect]] — theory and simulation, no experiment; reciprocity guarantees the power law for nearly every state but is not required; appendix proofs not checked.
- [[randomized-measurement-metrology]] — theory plus one simulation; factor of 4 for pure states; fails for some mixed states; appendix proofs not checked.

### Hubs touched
- Concepts: [[black-hole-thermodynamics]], [[hawking-radiation]], [[primordial-black-holes]], [[magnons]]
- Synthesis: [[gravitational-wave-strong-field-probes]], [[dark-matter-detection-channels]], [[condensed-matter-topology-fractionalization]], [[amo-quantum-state-control]], [[black-hole-evaporation-energy-conditions]]
- Also reverse-linked [[horizon-direct-wave-gw250114]], [[magnetic-heliknoton-electric-write]], [[gamma-glow-pbh-detector]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **338 → 343** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining: 1 pending (995s-wxl7).

## [2026-12-26] ingest | Electrodynamic spacetime collisions — exact GR rewrite, no new prediction

Legacy-notebooklm-import card applied. Source note: legacy AI analysis, rewritten from the arXiv text (2026-12-26); journal version not compared. No copy. incoming/md untouched.

### Pages created
- [[electrodynamic-spacetime-collisions]] — exact rewriting of general relativity, with no new prediction. Fields depend on the chosen frames. No real electric charge is involved, and the black holes do not repel each other.

### Hubs touched
- Concepts: [[frozen-in-gravity]]
- Synthesis: [[gravitational-wave-strong-field-probes]]
- Also reverse-linked [[gravitational-field-reconnection]], [[frozen-in-gravitational-fields]]
- No new concept stub. No new synthesis hub.

### Catalog
- Papers **343 → 344** · Concepts 62 · Synthesis 18
- Successes this run: 6. Queue remaining: 0 pending.

## [2026-12-31] ingest | Swingle large-N MERA DD-2 — Step 3 entropy equality folded

Folded `raw/analyses/2026-11-30_arxiv-1209.3304_swingle-large-n-mera-holographic-spacetimes_DD-2_2026-12-05.md` into [[swingle-large-n-mera-holography]]. No new paper page. Scrambling saturates each min-cut link; the discrete Ryu–Takayanagi equality stays a leading-order heuristic. Steps 4–5 were not covered. Seed `tensor-networks-holography` not created.

## [2026-12-31] ingest | Optical time refraction DD-1 — frequency rule and ENZ lever folded

Folded `raw/analyses/2026-12-06_arxiv-2601.05566-2605.15632_part1of1_optical-time-refraction-and-reflection_DD-1_2026-12-06.md` into [[optical-time-refraction-reflection]]. No new paper page. Index-ratio frequency rule fails on the dispersive film; flash-ionization stiffness rule matches the filter near 3.4 µm if the index drop is about 0.65.

## [2026-12-31] ingest | MG B2016+112 DD-1 — caustic fold and jet-knot absorption folded

Folded `raw/analyses/2026-12-10_doi-10.3847-1538-4357-aeaed4-2041-8213-aec41d_part1of1_mg-b2016-112-compact-dual-agn_DD-1_2026-12-10.md` into [[mg-b2016-compact-dual-agn]]. No new paper page. Caustic versus critical curve, why C is a merged 350-times copy, and why a knot should look unabsorbed. Source 1’s ordinary extra copies remain unverified. Seeds `gravitational-lens-caustics` and `agn-jets-and-knots` not created.

## [2026-12-31] ingest | Magic-angle TBG DD-1 — flattening, Mott challenge, later SC folded

Folded `raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity_DD-1_2026-12-12.md` into [[magic-angle-tbg-insulator-superconductivity]]. No new paper page. Bistritzer–MacDonald flattening, flavour cascades, screening results that disagree, and 2025 stiffness from quantum geometry. Pairing mechanism stays unsettled.

## [2026-12-31] ingest | Magic-angle TBG DD-2 — Thread 1 moiré tutorial folded

Folded `raw/analyses/2026-12-12_doi-10.1038-nature26154-nature26160_part1of1_magic-angle-tbg-insulator-superconductivity_DD-2_2026-12-12.md` into [[magic-angle-tbg-insulator-superconductivity]]. No new paper page. Level 1 moiré geometry only: 13 nm period, filling ruler, commensurate versus incommensurate. Threads 2–6 were not covered.

### Catalog
- Papers **344** · Concepts 62 · Synthesis 18
- Successes this run: 5. Queue remaining: 9 pending.

## [2026-12-31] ingest | Explicit de Sitter vacuum in M theory — existence proof, not our universe

Created [[frontier-de-sitter-m-theory]] from `raw/analyses/2026-12-21_arxiv-2612.30255_frontier-de-sitter-m-theory.md`. Vacuum energy about $7 \times 10^{-35}$ in Planck units, about $10^{85}$ times ours. Stability is conditional on OM5 interiors. Unreviewed preprint. No new concept stub.

## [2026-12-31] ingest | de Sitter M-theory DD-1 — ingredients and two balances folded

Folded `raw/analyses/2026-12-21_arxiv-2612.30255_frontier-de-sitter-m-theory_DD-1_2026-12-21.md` into [[frontier-de-sitter-m-theory]]. No new paper page. Twisted torus, OM5 planes, lone-plane matching, the near-perfect square, and the 2% window. Casimir budget and AI work log stay from the parent analysis.

## [2026-12-31] ingest | Milky Way superbubbles and the Radcliffe Wave — census exploratory, Wave reading contested

Created [[milky-way-superbubbles-radcliffe-wave]] from `raw/analyses/2026-12-22_arxiv-2509.07640-2612.23162_part1of1_milky-way-superbubbles-radcliffe-wave.md`. Two papers, one wiki page. Preprint lists 33 bubbles; *Nature* lists 30. Size slope $-1.3$ is likely per-log-bin. No new concept stub.

## [2026-12-31] ingest | Superbubbles DD-1 — template fit, checks, and overhead view folded

Folded `raw/analyses/2026-12-22_arxiv-2509.07640-2612.23162_part1of1_milky-way-superbubbles-radcliffe-wave_DD-1_2026-12-22.md` into [[milky-way-superbubbles-radcliffe-wave]]. No new paper page. Fixed sightline template, three validation checks, and the overhead view. Radcliffe slice and claim checks stay from the parent analysis.

## [2026-12-31] ingest | Bell unentangled photons DD-1 — ceiling, scoring rules, and production knobs folded

Folded `raw/analyses/2026-12-26_doi-10.1126-sciadv.adr1794_bell-violation-unentangled-photons_DD-1_2026-12-29.md` into [[bell-violation-unentangled-photons]]. No new paper page. Bell ceiling from logic; this setup strains rules 2 and 3; knobs change production rather than a finished measurement. Interference stands; the violation stays disputed.

## [2026-12-31] ingest | Primordial magnetic fields and the Hubble tension — hint depends on SH0ES

Created [[primordial-magnetic-fields-hubble-tension]] from `raw/analyses/2026-12-28_doi-10.1038-s41550-025-02737-x_primordial-magnetic-fields-hubble-tension.md`. Without SH0ES about 2σ and zero allowed. With SH0ES about 3σ and $H_0$ near 70, not 73. Cluster match conditional. No new concept stub.

## [2026-12-31] ingest | Magnetic fields DD-1 — cosmic ruler and small-scale clumping folded

Folded `raw/analyses/2026-12-28_doi-10.1038-s41550-025-02737-x_primordial-magnetic-fields-hubble-tension_DD-1_2026-12-28.md` into [[primordial-magnetic-fields-hubble-tension]]. No new paper page. Planck measures an angle; a weak field clumps gas once light leaks out on small scales. Fit tables stay from the parent analysis.

## [2026-12-31] ingest | Fock-space lenses — existing photon-number page rewritten

Updated [[photon-number-optical-analogy-control]] from `raw/analyses/2026-12-30_doi-10.1103-plv9-bn9t_doi-10.1038-s41567-026-03370-9_fock-space-lenses.md`. User asked to update the old page rather than skip. Identifiers corrected: Nature Physics experiment is s41567-026-03370-9 / 2601.10325; PRL theory is plv9-bn9t / 2601.05118. 150 photons measured at 17%; 10,000 is a lossless simulation.

## [2026-12-31] ingest | Fock-space lenses DD-1 — Kerr wait, phase tilt, and blends folded

Folded `raw/analyses/2026-12-30_doi-10.1103-plv9-bn9t_doi-10.1038-s41567-026-03370-9_fock-space-lenses_DD-1_2026-12-30.md` into [[photon-number-optical-analogy-control]]. No new paper page. Kerr wait writes the lens; neighbor-only hopping makes number act like position; double-slit fringes test a blend. Loss simulation stays from the parent analysis.

### Catalog
- Papers **344 → 347** · Concepts 62 · Synthesis 18
- Successes this run: 14. Queue remaining: 0 pending.
