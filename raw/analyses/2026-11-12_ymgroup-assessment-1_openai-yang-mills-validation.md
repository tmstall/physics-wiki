---
type: paper analysis
title: "Validation of the OpenAI Yang–Mills construction (assessment-1)"
authors: Michael R. Douglas, Arthur Jaffe, Ron Nissim, Fred Rajasekaran, for the Yang–Mills group (Gross, chair; Douglas, Jaffe, Klebanov, Nekrasov)
date_of_source: 2026-11-10
date_analyzed: 2026-11-12
source: assessment-1.pdf, 35 pp, repository yang-mills-group/YM (docs/assessment-1.pdf)
framework: Academic Paper Analysis Framework v3.17 (full analysis)
posture: adversarial toward the underlying claim (AI-produced, not peer reviewed); the assessment itself is read as expert evidence, not as a refereed paper
follows: 2026-10-30_primer_yang-mills-existence-mass-gap; 2026-11-07_deep-dive_yang-mills-existence-mass-gap
suggested_pages: concepts/yang-mills-existence, concepts/mass-gap, concepts/osterwalder-schrader-axioms, concepts/infinite-volume-limit, concepts/phase-decomposition, concepts/trace-anomaly, concepts/lean-proof-assistant, concepts/statement-fidelity
---

Analyzing | Framework v3.17

v3.17

> **Access Status** — Full paper: uploaded by the user (35 pp, read in full: Part I, Part II, Appendix A glossary) · Abstract: n/a (validation report, no abstract) · Supplementary material: KITP third committee statement of 9 Nov 2026 (retrieved); press coverage (kingy.ai, retrieved) for dates and the Advisory Group on Mathematics and AI objection · Not read: the Lean source itself, the group's adapter files, and OpenAI's informal proof manuscript (which the group also did not use) · Analysis basis: full text of the assessment. **This is a follow-on** to the Oct 30 primer and the Nov 5–7 deep dive; Section 4 scores the release against the deep dive's 13 pre-registered tests.

---

## 1. The referees checked the build, the spec, and the fine print — and found existence, not uniqueness

**Hook:** Five physicists who include the man who wrote the Millennium Problem's official statement now say a machine-produced Lean proof really does construct an interacting four-dimensional quantum Yang–Mills theory — but they had to write a stronger test than the one OpenAI submitted to be sure, and what they certify is a theory pulled out of an infinite sequence by compactness, possibly one of many, with no mass gap in sight.

---

## 2. Big-Picture Context

**Paper type and stakes.** This is not a physics paper in the usual sense. It is an independent verification-and-validation report: a review group's account of what a submitted formal proof establishes, how they checked it, and what remains open. The stakes are unusual. If the assessment is right, the existence half of one of the most famous open problems in mathematical physics — whether four-dimensional quantum Yang–Mills theory exists as a mathematically well-defined object — has been settled in a strong but not complete sense, by an AI system, in machine-checked form.

Two weeks ago, when the deep dive closed, the state of play was a press announcement and a committee promise. OpenAI said its models had produced an existence proof for pure Yang–Mills (and, in prose only, for QCD and a simple grand unified theory), formalized the Yang–Mills part in Lean by mid-October, and handed it to a shepherding committee chaired by David Gross. Nothing was public. The deep dive's closing ledger put "existence of four-dimensional Yang–Mills in infinite volume" at confidence (C) — claimed, unverified — and listed 13 tests that a release could pass or fail, ordered from mechanical (hours) to mathematical (months).

This document is the release. It came out on 10 November alongside the submitted Lean code. It has two parts. Part I translates what the Lean theorems say into ordinary mathematical language: a lattice construction, a short-distance limit at fixed box size, a large-box limit taken only along a subsequence, a split of the result into "pure phases," and a reconstruction of a real-time quantum field theory from one selected phase, followed by the evidence that this theory is Yang–Mills and not something else. Part II describes the checking: a clean rebuild, an axiom audit, a frozen-reference comparison tool, and a set of "adapters" — new Lean proofs written by the group showing that the submitted objects satisfy requirements written down independently, before the submission existed.

What makes the document worth reading closely is its candor about the gap between what the code proves and what the Clay problem asks. The group states plainly that no mass gap is claimed, that the infinite-volume limit is not shown to be unique, and that the Jaffe–Witten problem statement itself regards a subsequential limit obtained by compactness as insufficient. Then it adopts a slightly weaker existence criterion of its own and judges the construction to pass it. That move is the hinge of the whole assessment, and much of this analysis is about whether it holds.

**Prior Belief Check.** This result contradicts the field's working expectation, and experts are right to be surprised. For roughly 40 years the consensus was that Balaban's rigorous renormalization program for four-dimensional lattice gauge theory controlled the short-distance problem in a finite box but stopped short of a full continuum, infinite-volume construction, and that finishing it would take a major human effort. A complete, machine-checked existence construction appearing in weeks would have been rated very unlikely by most constructive field theorists a year ago. At the same time, the assessment is careful to stop exactly where the hard physics begins: uniqueness, the vacuum structure at long distances, and the mass gap. On those, the result is confirmatory of consensus — still open.

**Replication & Convergence Note.** This is a single submission reviewed by a single group, and the group openly says it does not fully understand the proof and used OpenAI's own model to digest the code. Independent confirmation would look like: a rebuild by an unrelated team with an independent kernel checker, a human-readable account of the argument that constructive field theorists outside the committee can follow, and other groups writing their own statements of the problem and showing the submission meets them. Until then, the mechanical part is about as solid as it gets, and the interpretive part rests on five people's judgment.

---

## 3. Necessary Background Crash-Course

The deep dive built most of the needed background: the axioms as a contract (Thread 1), gauge fields living on the links of a grid (Thread 2), Balaban's coarse-graining (Thread 3), and why asymptotic freedom keeps the theory alive at short distances (Thread 4). This section adds only the four ideas the assessment leans on that the deep dive did not cover: taking a limit along a subsequence, splitting a mixed state into pure phases, the trace anomaly as a fingerprint, and checking a formal proof against a frozen reference.

### Origins and big picture: how this problem came to be, and who is checking it

The object under study is not a material or a star but a mathematical problem, so this subsection traces how the problem arose and where this release sits in its history.

Yang and Mills wrote down their theory in 1954 as a generalization of electromagnetism in which the "charges" carried by the field also feel the field — gluons interact with gluons. For two decades it was a beautiful equation without a clear physical home. Two discoveries changed that. In 1973 Gross, Wilczek and Politzer showed that the theory's effective strength shrinks at short distances — asymptotic freedom — which explained why quarks inside protons behave almost freely when struck hard. In 1974 Wilson put the theory on a four-dimensional grid with gauge fields on the links, which made it computable and showed, on a coarse grid, why quarks stay confined. Gross now chairs the committee that commissioned this assessment.

In parallel, mathematicians and mathematical physicists asked a different question: does the theory exist at all as a mathematical object, not just as a recipe for perturbative calculations? Wightman in the 1950s wrote axioms a real-time quantum field theory must satisfy. Osterwalder and Schrader in 1973–75 wrote the imaginary-time version and proved a reconstruction theorem: build correlations that obey their axioms and a real-time theory follows. Glimm and Jaffe — the same Arthur Jaffe who co-signs this document — then constructed interacting theories satisfying these axioms in two and three spacetime dimensions. Four dimensions resisted, because the short-distance infinities are only logarithmically tamed there, and because gauge symmetry complicates every step.

Balaban attacked the four-dimensional lattice gauge problem in a long series of papers in the 1980s. He built a rigorous coarse-graining procedure and proved it controlled short-distance behavior in a finite box, but he never assembled a full continuum, infinite-volume theory satisfying the axioms. In 2000 the Clay Mathematics Institute made "Yang–Mills existence and mass gap" one of its seven Millennium Problems, with the official statement written by Jaffe and Witten. That statement asks for two things: a theory satisfying axioms at least as strong as Wightman's or Osterwalder–Schrader's, with the local fields and short-distance behavior Yang–Mills should have; and a proof that the lightest excitation has strictly positive energy — the mass gap.

The present release is the first claimed completion of the existence half's core, by an AI system building explicitly on Balaban's approach, delivered as roughly ten thousand Lean files. The review group is unusual in two ways. Its members include the author of the problem statement (Jaffe) and the author of two of the independent reference formalizations used as yardsticks (Douglas, of the lattice gauge library and of the Douglas–Mei–Yin axiom formalization). That gives the group unmatched knowledge of what the problem was meant to require, and it also means the yardsticks and the judges overlap. The group says it has no connection to the Clay Institute, and the prize itself would need journal publication, a two-year wait, and broad acceptance — none of which this document claims.

Where this sits: existence of an interacting four-dimensional gauge theory is the foundation; uniqueness of the large-volume limit, the mass gap, and continuum confinement are the floors above it. This release claims the foundation, minus one load-bearing element — uniqueness — and makes no claim on the floors above.

### Taking the limit along a subsequence

The construction makes a sequence of better and better approximations — finer grids, then bigger boxes — and needs them to settle on a single answer. For the fine-grid limit at fixed box size it proves exactly that: the correlations converge. For the big-box limit it proves something weaker: the correlations stay bounded and smooth uniformly, so by a classical compactness argument some subsequence of box sizes converges. Different subsequences could, in principle, converge to different answers.

**Analogy:** You benchmark a system at growing problem sizes and the measured latency keeps oscillating inside a fixed band without settling. You can always pick a subset of runs whose results converge — the band guarantees it — but a different subset might converge to a different value, and you have not shown the system has one asymptotic latency.

**Breaks when:** you treat the oscillation as noise you could average away. Here the different possible limits, if they exist, would be genuinely different theories — different vacuum structure — not measurement scatter around one true value. The physics expectation is that there is only one limit; the proof just doesn't show it.

The assessment's own number: the large-box limit is taken along a subsequence, and the review notes Jaffe–Witten explicitly regard compactness alone as insufficient "unless additional arguments establish the requisite properties of the limit."

### Pure phases and mixed states

This is the hardest new concept, and it carries real internal structure, so it gets the split format.

**Concept:** A large-box limit of a field theory can, in principle, be a statistical blend of several distinct "pure phases," each with its own vacuum. In a pure phase, correlations between far-separated regions factor into independent pieces — the property called clustering — and the real-time theory has exactly one vacuum. In a blend, far-apart regions stay correlated, because both "remember" which phase the sample is in, and the reconstructed theory has several vacuum states. The construction cannot prove its limit is pure. It proves instead that the limit is an average over a whole space of pure phases, each of which clusters and each of which reconstructs to a proper real-time theory with a unique vacuum. It then selects one pure phase and certifies that one as the quantum field theory.

**Vehicle:** A racemic mixture. Each pure enantiomer of a chiral compound has a definite optical rotation. A 50/50 mixture shows zero rotation, a bulk average over two pure species. Measure the mixture alone and you can't tell whether it's one achiral compound or two chiral ones blended; you have to resolve it into its components to see each one's real properties.

**Analogy:** The mixed large-box limit ↔ the racemic sample. Each pure phase ↔ one enantiomer. Clustering ↔ the property of a pure substance whose measured properties don't depend on which sample you happen to draw. The measure on phase space ↔ the mixing ratio. Selecting one phase ↔ resolving the mixture and keeping one enantiomer.

**Breaks when:** you lean on what a chemist knows in advance. For enantiomers, you know there are exactly two and that a mirror symmetry relates them. Here nobody knows whether the space of phases has one point or a continuum, nothing relates them, and the strong expectation for Yang–Mills is that there is only one — the blend is likely an artifact of what could be proved, not a feature of the theory.

### The trace anomaly as a fingerprint

Classically, Yang–Mills theory in four dimensions has no built-in length scale, and the trace of its stress tensor — roughly, the response to uniformly stretching space — is exactly zero. Quantum mechanically, the running of the coupling breaks that scale-freedom and the trace becomes nonzero. This is the trace anomaly, and its two-point correlation has a distinctive short-distance shape: it falls like the inverse eighth power of the separation, divided by the square of the logarithm of the inverse separation. The logarithm is the signature of asymptotic freedom; a free field has no such logarithm.

This is the result the construction rests its "nontrivial" and "it is Yang–Mills" claims on most heavily, so it is one of the equations that carry the headline:

$$
\lim_{r\to 0}\; r^{8}\,\log^{2}\!\left(\frac{1}{r}\right)\,\big\langle \Theta(x)\,\Theta(0)\big\rangle \;=\; \frac{3\,\dim\mathfrak{g}}{\pi^{4}}
$$

**Symbol definitions:**
$r$ : distance between the two points (in the construction's fixed reference units)
$\Theta$ : the trace of the stress tensor, with its vacuum value subtracted ("centered trace")
$\langle\cdots\rangle$ : the vacuum correlation in the selected phase
$\dim\mathfrak{g}$ : number of independent gluon fields (8 for the group SU(3))
$\log$ : natural logarithm

**What this actually means:** Multiply the trace–trace correlation by the eighth power of the distance and by the squared logarithm, and as the points approach each other the product settles on a fixed positive number that depends only on how many gluon types there are. Think of it as a performance counter with a known asymptotic signature: a slowly drifting correction that no finite sum of simple (free-field) counters can imitate.

*Analyst-built illustration (not from the paper):* how slowly the logarithm moves, which is why it is a clean fingerprint and also why no simulation could measure it directly.

```
 separation r     log(1/r)^2     free field: r^8 x corr     Yang-Mills: r^8 x corr
 (ref. units)                    (constant)                 (falls like 1/log^2)
 ------------    -----------     ---------------------     ----------------------
   0.01              21              same                    1/21  of scale
   0.0001            85              same                    1/85
   0.000001         191              same                    1/191
 -> a factor of 10,000 in distance changes the YM curve by only ~9x,
    but the free field never changes at all. No finite blend of
    free-field kernels reproduces that drift.
```
*What to look at:* the right column keeps sliding while the middle column is flat; that slide is asymptotic freedom, made visible.

### Formal proof, frozen reference, and adapters

This part is tier 1 — familiar engineering in new clothes. A Lean proof is checked by a small trusted kernel; that settles whether the stated theorem follows from the definitions and permitted axioms. It does not settle whether the theorem states the right thing. The review uses three layers: (1) a clean rebuild plus an axiom audit; (2) "Comparator," which checks a solution against a separately frozen copy of the target statement and its definitions, so a submission can't quietly redefine the problem; and (3) adapters — new proofs that the submitted objects satisfy requirements written down by others, earlier.

**Analogy:** Signoff on a chip from a foreign design team: rerun the full flow from clean sources; formally equivalence-check the netlist against a golden reference model that the design team can't touch; then run your own testbenches written against an independent spec.

**Breaks when:** you assume the golden model and testbenches are fully independent. Here the independent specifications were written by members of the reviewing group, and the adapters' analytic inputs — the hard estimates — still come from the submission. Independence holds against the submitter, not against the reviewers' own framing.

```
Analyst-built concept diagram (not from the paper)

 Wilson lattice gauge theory (grid spacing a, box side L)
   | fine-grid limit at fixed L: PROVED, converges
   v
 Continuum correlations in a finite box
   | big-box limit: SUBSEQUENCE only (compactness)
   v
 Mixed infinite-volume theory  (vacuum may not be unique)
   | split into pure phases (Gelfand/Riesz-Markov)
   v
 Pure phases: each clusters, each reconstructs (OS -> Wightman)
   | pick one "selected" phase
   v
 Real-time QFT, unique vacuum  ==> evidence it is Yang-Mills:
   stress tensor + Ward identity, trace law 3 dim g / pi^4,
   running coupling, OPE, free-field exclusion
```
How to read it: every downward arrow is proved in Lean; the word "SUBSEQUENCE" and the "pick one" step are where the construction is weaker than the Clay statement.

**Central analogy for this paper:** independent signoff on a chip nobody can read.

---

## 4. Core Technical Explanation

### Step 1 — Build the lattice and make its observables mean something

**Failure it prevents:** a grid calculation whose "observables" have no clear relation to the continuum quantities physicists talk about. **What they do:** the construction starts from Wilson's standard lattice theory for any compact gauge group with a simple Lie algebra — this covers SU(2), SU(3), and every other compact simple group, the full set the Clay problem asks for. Local observables are labeled abstractly by gauge-invariant polynomials in the curvature and its derivatives, graded by a "degree" (curvature counts two, each derivative one more). Each label is assigned a lattice polynomial built from the link matrices near a site, chosen so that, for smooth fields, its expansion in the grid spacing matches the continuum polynomial. Then renormalization coefficients are attached, which may blow up as the grid refines. **What it buys:** a dictionary from "the field the physicist means" to "a number computed on the grid," fixed before any limit is taken. The assessment notes the renormalization coefficients exist by proof but have no explicit formula.

### Step 2 — Remove the grid at fixed box size

**Failure it prevents:** correlations that drift or blow up as the grid refines, which would mean there is no continuum theory at all. **What they do:** along a chosen sequence of ever-finer grids, with the bare coupling tuned so that after the right number of coarse-graining steps it lands on a fixed reference value, they prove the smeared correlations form a convergent sequence. The machinery follows Balaban's approach with improvements, notably a gauge fixing that respects the lattice's own symmetries, and parametric bounds on the "irrelevant" terms that coarse-graining generates. The bare coupling's growth rate with the grid is pinned to the one-loop asymptotic-freedom value. **What it buys:** a genuine continuum limit in each finite box. Two caveats the assessment states: convergence is along the chosen grid sequence only (no universality over all ways of shrinking the grid), and only for test functions that avoid points where two fields coincide.

### Step 3 — Grow the box, but only along a subsequence

**Failure it prevents:** a theory that exists only inside a box, which would carry boundary artifacts and could not be relativistic. **What they do:** they prove the finite-box correlations are bounded and equicontinuous uniformly in the box size, using reflection positivity, chessboard estimates and transfer-matrix arguments — general tools — fed by the uniform control from Step 2. Compactness then yields a convergent subsequence of boxes; one subsequence works for all correlations at once. **What it buys:** an infinite-volume theory. What it does not buy: a proof that every subsequence gives the same theory. The group calls this unresolved and says the uniform-in-volume control here is "not specific to Yang–Mills" — the hard Yang–Mills input is entirely in Step 2.

### Step 4 — Split the mixture and reconstruct each pure phase

**Failure it prevents:** applying the reconstruction theorem to a theory whose vacuum might not be unique, which would deliver a Hilbert space with several vacua and no clean particle interpretation. **What they do:** this is the most original step. Inside the imaginary-time Hilbert space of the mixed theory, they project time-translated products of fields onto the zero-energy subspace, show the resulting operators commute, and use the classical correspondence between commutative operator algebras and spaces of points to read off a compact "phase space." Each point defines a component theory; the mixed theory is a probability-weighted average of them. Each component is proved to cluster, and the submission's own version of the Osterwalder–Schrader reconstruction theorem turns each into a real-time theory with a unique vacuum, positive energy, Poincaré covariance, and local commutativity. **What it buys:** a bona fide Wightman theory — one for each phase. It also exposes a quiet nonconstructive step: the selected phase is chosen from a set that has full weight, not singled out explicitly.

### Step 5 — Restore rotation invariance

**Failure it prevents:** a limit that keeps the grid's preferred directions, which would not be a relativistic theory. **What they do:** the gauge fixing averages over symmetry-breaking choices so it never picks a direction; a conserved stress tensor gives local Ward identities; and an argument using reflection positivity in several orthogonal planes shows the flux of stress-energy dies off fast enough at infinity that full Euclidean symmetry can't be spontaneously broken. **What it buys:** full four-dimensional rotation and translation invariance, the precondition for Lorentz invariance after reconstruction. The deep dive flagged missing rotation symmetry as a way the theorem could quietly be weaker; it isn't.

### Step 6 — Show it is Yang–Mills, not just some theory

**Failure it prevents:** a valid but wrong theory — a free field, or a different interacting model — satisfying the axioms. This was test 7–8 territory in the deep dive. **What they do:** five lines of evidence. (a) A stress tensor is uniquely identified in the degree-four field space and normalized by the translation Ward identity: "stress flux around a point generates translation." (b) The centered trace obeys the logarithmic short-distance law above with the perturbative coefficient. (c) A formal exclusion: no finite combination of free-field kernels with finitely many masses can match that law near zero. (d) The running coupling, defined both from the effective action and from separated correlations, goes to zero at short distance at the one-loop Yang–Mills rate, and the two definitions agree. (e) At short distances, stress-tensor correlations converge to those of the right number of free Maxwell fields, and an operator product expansion with error bounds holds. **What it buys:** strong leading-order evidence of the correct short-distance physics. What it doesn't: agreement with perturbation theory beyond leading order, and exclusion of every Gaussian-composite description — both stated plainly in the document.

### Step 7 — The checking itself

The clean build rebuilt about 9,500 modules in about three hours with zero errors. The inventory found no custom axioms, no unproved placeholders in the solution, nothing marked unsafe; the main results depend only on Lean's three standard foundational axioms. This is the single most important mechanical fact: **Balaban-style estimates were proved, not assumed** — the deep dive's test 2 named "existence, assuming Balaban is correct" as the likely failure, and it didn't happen.

Then the twist. OpenAI's own public target theorem turned out to omit some of the links between the lattice construction and the final theory — a weaker statement than the prose claims. OpenAI told the group; the group wrote a stronger combined target that retains the construction certificates tying the lattice fields, both limits, the phase split and the reconstructed fields together, and ran Comparator on that. Four control runs behaved as expected: a valid proof accepted; a changed statement, a forbidden axiom, and a changed definition all rejected.

The group's records, trimmed to the rows that carry the verdict:

| Check | What it establishes | Record |
| :-- | :-- | :-- |
| M1: build and audits | clean rebuild, axiom and declaration audit, kernel replay | 29 Oct clean build |
| M2: Comparator | public theorem; reviewers' stronger combined theorem; OPE theorem, each against a frozen reference | 30 Oct, 3 Nov, 5 Nov |
| A1: scalar OS axioms | the centered trace in the selected phase satisfies an independently written set of OS axioms | 5 Nov audit |
| A3: finite lattice law | the submitted Wilson measure equals an independent lattice library's measure | 5 Nov audit |
| A4: leading trace law | the logarithmic short-distance law for the same centered trace | combined theorem |
| A7: combined acceptance | binds all checks to one lattice family and one selected phase | 3 Nov Comparator |

*Table (from the paper, p. 20, trimmed to 6 of 10 rows): verification records. What to look at:* A1 and A4 are both about the single scalar field "centered trace"; A7 is what ties every check to the same object, and it exists only because the reviewers wrote it.

### Scoring the release against the deep dive's 13 tests

| # | Test | Outcome |
| :-- | :-- | :-- |
| 1 | It builds | **Pass** (one platform; no second kernel implementation) |
| 2 | Axiom audit | **Pass** — standard axioms only; Balaban proved, not assumed |
| 3 | Formalized scope | **As expected** — pure Yang–Mills only; QCD and the unified theory absent |
| 4 | Gauge groups | **Pass** — all compact simple groups |
| 5 | Full contract | **Mostly** — full axioms per phase, rotation invariance proved; mixed theory's vacuum not unique |
| 6 | Bespoke definitions | **Better than expected** — cross-checked against prior formalizations |
| 7 | Sanity theorems | **Partial** — negative controls and free-field exclusion present; no stated positive control |
| 8 | Nontriviality | **Pass with caveat** — finite free-field descriptions excluded, not all Gaussian composites |
| 9 | Unique limit | **Fail, as predicted** — subsequence only |
| 10 | Infinite-distance consistency | **Answered** — large-volume control is qualitative compactness, too weak for decay rates |
| 11 | Quarks | **Not in scope** |
| 12 | Independent understanding | **Not yet** — reviewers say they don't fully understand it |
| 13 | No gap claimed | **Confirmed** |

Test 10 deserves a sentence: the deep dive asked why a method that controls the theory at infinite distance wouldn't also bound how fast correlations decay. The document's answer is the "acceptable" one: the infinite-distance control is compactness, which gives existence of a limit and nothing quantitative about decay. That is consistent, and it is also why uniqueness and the gap remain out of reach.

### Claim check

Done in code (sympy; script `check_ym.py` in the session scratchpad), plus hand arithmetic for the tallies.

**Trace-law coefficient — Reproduced.** I computed the free Maxwell two-point function of curvature-squared, inserted the one-loop trace-anomaly relation and the one-loop running coupling, and got exactly three times the number of gluon types over pi to the fourth, as claimed. The asymptotic-freedom coefficient cancels out of the answer, matching the document's remark. This matters because it is the headline evidence for both "nontrivial" and "Yang–Mills."

**Running-coupling slope — Reproduced.** With the document's Wilson-action normalization, the bare inverse coupling's growth rate it quotes is exactly twice the standard one-loop coefficient, and the effective-coupling limit in its short-distance theorem is the reciprocal of that same factor. Internally consistent and standard.

**Build tallies — Reproduced.** The warning categories sum to the stated 2,453. Of about 250,000 project declarations, about 100,000 — roughly 40% — are in the dependency tree of the main theorems; the rest is dead weight for reviewers.

**Sensitivity: the existence criterion.** The verdict "a Yang–Mills QFT exists" depends almost entirely on accepting a subsequential large-volume limit plus a selected pure phase. Under the Jaffe–Witten text's own stricter reading — compactness insufficient without further properties — the verdict flips to "not yet." The group argues the field-content, stress-tensor and short-distance theorems supply those further properties. That is a judgment, explicitly "subject to wider scrutiny," and it is the single break point of the assessment.

**Robustness (theoretical, limiting cases).** The construction recovers the right known limits: at short distance, stress-tensor correlations become those of the correct number of free Maxwell fields; the running coupling and trace law match one-loop perturbation theory. What is not reported is a positive control showing a free theory satisfies the "QFT" definition while failing the "Yang–Mills" checks — the cheap vacuity test the deep dive proposed. The free-field exclusion theorem covers the negative half.

**Significant findings.**

1. **The publicly stated theorem is weaker than the result.** OpenAI's public target, which passed Comparator on 30 October, omits connections between the lattice construction and the final theory. The group's positive verdict rests on its own stronger combined target, not the public one. Anyone citing "the public theorem passed" is citing the weaker object. *(main text §9 and §9.2 vs. Appendix A's displayed public statement)*

2. **"Independent verification of the OS axioms" covers one field.** The section title reads as if the whole theory was checked against an independent axiom set. Its scope is the single scalar centered-trace hierarchy in the selected phase, tested only against functions that vanish to all orders where points coincide (so contact terms are invisible), with every hard analytic estimate supplied by the submission. The full multi-field axioms rest on the submission's own definitions, reviewed by humans "extensively but not exhaustively." *(§10 heading vs. §10.1 text)*

3. **The Comparator runs lacked process isolation.** On macOS they ran without the sandbox that would isolate hostile build code, and no second, independent kernel implementation was used. The separate clean rebuild and kernel replay mitigate this, but the strongest available mechanical check was not run. *(§9.2)*

### Assumption audit

> **Watch:** Reader likely assumes "existence proved" means the existence half of the Clay problem is done. The paper actually says the construction meets an existence criterion the group adopted, which is weaker than Jaffe–Witten's on the large-volume limit, and that the mass gap is untouched.

> **Watch:** Reader likely assumes there is now one theory called "quantum Yang–Mills." The paper actually says each subsequence, and each pure phase within it, could in principle give a different theory, and none is shown to equal the others.

> **Watch:** Reader likely assumes "nontrivial" means "provably not a free field in any disguise." The paper actually says it excludes free-field descriptions with finitely many masses, and explicitly does not rule out every description built from composites of Gaussian fields.

> **Watch:** Reader likely assumes Lean-verified means the reviewers understand the proof. The paper actually says they do not claim to fully understand it, used OpenAI's model to digest the code, and did not read the informal manuscript.

---

## 5. What's Genuinely New or Clever

**The phase-split workaround.** The classical route needs clustering before reconstruction, and clustering is exactly what large-volume compactness can't deliver. Instead of proving the vacuum unique, the construction resolves the possibly-mixed limit into its pure components through the commutative algebra of ground-state-projected operators, proves each component clusters, and reconstructs each one. This is new to the field as a route through four-dimensional gauge theory, although the decomposition tools themselves are classical; it converts an unsolved problem (uniqueness) into a deferred one without faking it.

**Verification methodology as a contribution.** Less a mathematical idea than an engineering one, but new to the field: a frozen-reference checker with negative controls, adapters against specifications written before the submission, and — when the submitter's own target proved weak — a reviewer-authored stronger target that binds every check to one object. For tier-1 eyes this is standard signoff discipline; for mathematical physics, it's the first time it has been applied to a construction of this size.

New to the reader versus new to the field: the trace anomaly, asymptotic freedom and the reconstruction theorem are textbook; their combination into a machine-checked four-dimensional construction is new to the field.

### Predictive content check

**Falsifiable handle.** The result predicts no new physics; lattice simulations would look the same if the proof were wrong. Its handle is mathematical and concrete: an independent rebuild with a second kernel implementation could fail; a statement-fidelity review by outside experts could find a definition that does not mean what the prose says; the leading coefficients (the trace law and running-coupling slope) could disagree with perturbation theory — they don't, as checked above. "Relabels rather than predicts" is the right verdict for the physics; "sharply checkable" is the right verdict for the mathematics.

**Formalism load.** This half fires for one reason: about 60% of project declarations aren't used by the main theorems, and the code uses names like "Farewell.dead," "Cake," "cookie" and "anxiety" that the group itself flags. None of that undermines correctness — the kernel doesn't care — but it is decorative weight that makes the human-review step, the one Lean can't do, much harder. The formalism carries the result; the codebase obscures it.

---

## 6. Limitations & Open Questions

**Uniqueness of the large-volume limit is open.** Different subsequences may give different theories. **(A) Consensus** — the assessment states it, and the Jaffe–Witten text treats it as essential. **(paper §5, §8)**

**No mass gap, no area law, no single-particle states.** **(A) Consensus** — explicitly listed as open questions in the document and long regarded as the deep half of the problem. **(paper §2, §8)**

**The existence verdict depends on a criterion the group chose.** The group judges the construction satisfies existence under a criterion that relaxes the problem statement's demand on the limit. **(B) Contested** — the group argues its field-content results supply what compactness lacks; a stricter reader of the Jaffe–Witten text can reasonably disagree, and the press objection from the Advisory Group on Mathematics and AI shows the community has not settled it. **(paper §5; broader literature)**

**Independent checks share analytic input with the submission.** The adapters prove that submitted objects meet independently written specifications, but their hard estimates come from the submitted proof. **(A) Consensus** — the paper says so directly. **(paper §10.1, §11)**

**Reviewer–yardstick overlap.** The reference formalizations were written by people on the reviewing side, and the problem statement's author is a reviewer. **(C) Speculative** — this is my assessment of an independence weakness, not a claim of error; the group states the reference axioms predate the submission, which limits the concern. **(analyst inference)**

**Nontriviality is leading-order only.** Free fields with finitely many masses are excluded, Gaussian composites are not, and perturbative agreement beyond the leading coefficients is unproved. **(A) Consensus** — stated in the paper. **(paper §7.3, §7.5)**

**No human-readable proof is in public view.** The group did not use the informal manuscript, and the press reports criticism of restricted access. **(B) Contested** — reasonable people disagree on whether a machine-checked proof needs a human-readable companion to count as accepted mathematics. **(broader literature)**

**Mechanical checks were strong but not maximal.** One platform, no sandboxing on the Comparator runs, no second kernel implementation. **(C) Speculative** — I judge the residual risk small given the clean rebuild and kernel replay; a formal-methods specialist might weigh it differently. **(analyst inference, from paper §9.2)**

**Convergence along a chosen grid sequence only.** No universality over other ways of shrinking the grid or other lattice actions. **(A) Consensus** — stated in the paper; universality is a standard open question. **(paper §4.3)**

What to watch over the next 12–24 months: independent rebuilds with a second kernel; outside constructive-QFT experts publishing readable accounts of Steps 2 and 4; any attempt at uniqueness (most likely via stronger large-volume control in the selected phase); and whether the QCD and unified-theory claims ever get formalized.

---

## 7. Detailed Summary & Explanation

The Yang–Mills group's first assessment examines the Lean code OpenAI submitted on 28 October and concludes that it constructs a relativistic quantum field theory satisfying the Wightman axioms as a scaling limit of four-dimensional Wilson lattice gauge theory, for every compact simple gauge group. The construction removes the grid at fixed box size by proving convergence, grows the box along a subsequence by compactness, splits the possibly-mixed result into pure phases that each cluster, and reconstructs a real-time theory from a selected phase. Rotation invariance is restored rather than assumed. The theory is identified as Yang–Mills through a uniquely normalized stress tensor, a logarithmic short-distance law for the trace anomaly with the perturbative coefficient, a formal exclusion of simple free-field descriptions, a running coupling with the correct one-loop rate, and an operator product expansion.

Mechanically the code is clean: it rebuilds without errors and depends only on Lean's standard axioms, so the hard Balaban-style estimates are proved, not assumed. The group caught that OpenAI's public target theorem was weaker than the result and checked a stronger target it wrote itself. It also cross-checked the lattice measure and one scalar field's axioms against prior, independent formalizations. What is not established: uniqueness of the large-volume limit, uniqueness of the mixed theory's vacuum, the mass gap, continuum confinement, and perturbative agreement beyond leading order. The group adopts an existence criterion it judges reasonable and says its verdict is subject to wider scrutiny.

The framing here follows the deep dive's pre-registered tests deliberately. Scoring a release against tests written before it appeared protects against reading a careful document as more decisive than it is. Seven of the tests pass or do better than expected, three are partial or out of scope, one is not yet met (independent understanding), and one fails exactly as predicted (uniqueness). The reader should come away with two separate verdicts: the mechanics are about as strong as formal verification gets, and the interpretation — "this is the Yang–Mills theory the Clay problem asks for" — is a credible but contestable expert judgment.

**Where I'm least confident in this analysis:** whether the uniqueness gap is a technical loose end or a deep obstruction — I cannot judge how far the selected-phase control is from a uniqueness proof, and everything I say about what the Lean code proves is secondhand through the assessment, since I did not read the code. One disclosure: the document thanks an Anthropic model for feedback on it, and I am also an Anthropic model; I don't think that shaped this reading, but you should know.

**Revision notes:** referee pass added the reviewer–yardstick independence limitation, the 13-test scorecard, the "selected phase is chosen nonconstructively" point, and cut a second displayed equation (the running-coupling law) to words.

---

## 8. Three Crystallized Takeaways

1. **The machine-checked proof is clean — it builds, it assumes nothing extra, and the hard lattice estimates are proved rather than assumed — so if the definitions mean what the reviewers say, four-dimensional Yang–Mills exists.**

2. **"Exists" here means "a convergent subsequence exists," and the reviewers had to resolve a possibly-mixed result into pure phases and pick one; nobody has shown there is only one such theory.**

3. **The Millennium Prize is not won: no mass gap is claimed, and even the existence verdict rests on a criterion the reviewers chose and openly put up for wider scrutiny.**

---

## 9. Shorter Summary

In late October OpenAI announced that its AI had proved quantum Yang–Mills theory exists in four dimensions, and handed the Lean code to a review group chaired by David Gross. On 10 November the group published its 35-page assessment.

Their verdict: the code really does build a relativistic quantum field theory from Wilson's lattice gauge theory, for every compact simple gauge group. It removes the grid in a finite box by proving the calculations converge, then grows the box to infinity. The theory has a conserved stress tensor, the right short-distance behavior — including the slow logarithmic weakening called asymptotic freedom — and provably isn't one of the simple free theories. The code compiles cleanly and relies only on Lean's standard axioms, so the hard estimates are proved, not assumed. The reviewers even caught that OpenAI's own stated theorem was weaker than the actual result and wrote a stronger test.

The limits are spelled out honestly. Growing the box works only along a chosen subsequence, so different choices might give different theories. The result might be a blend of several "phases," so the reviewers split it into pure pieces and certified one. The official problem statement treats a limit like this as insufficient on its own; the reviewers judge the extra evidence makes up for it, and invite scrutiny. There is no mass gap — the deeper half of the Millennium Problem — and the reviewers say they don't yet fully understand the proof.

Bottom line: an important, mechanically solid step, accepted with caveats by serious experts, but not a solved Millennium Problem.

---

## Appendix — Deep-Dive Discussion Log (2026-11-15)

*User-led deep dive, 2026-11-12 to 2026-11-15, in the same chat as the analysis. Each entry answers a passage or step the reader asked about. The aim was teaching, not critique; nothing in the analysis above was changed. Every symbol is defined where it appears.*

### 1. Pure phases, blends, and why a blend has several vacua

**Pure versus blended, using a magnet.** Below its Curie temperature, a magnet has two pure phases: "+" (average spin 0.8) and "−" (average spin −0.8). A finite box whose boundary favors neither direction gives, in the large-box limit, a 50/50 blend of the two. Compare two spins far apart:

| | Average spin at x | Average spin at y | Product of the averages | Average of the product, far apart |
|---|---|---|---|---|
| Pure "+" phase | 0.8 | 0.8 | 0.64 | 0.64 |
| Pure "−" phase | −0.8 | −0.8 | 0.64 | 0.64 |
| 50/50 blend | 0 | 0 | **0** | **0.64** |

In a pure phase the last two columns agree: distant regions are independent. That is **clustering**. In the blend they disagree, because both spins share one hidden fact: which phase this sample is in. A **state** is the full list of averages a theory assigns to every observable. A **pure** state can't be written as a weighted average of two different states; a **mixed** state (a blend) can. Failure of clustering is the observable signature of a blend.

**Clustering and a unique vacuum are the same property.** The Osterwalder–Schrader (OS) reconstruction turns imaginary-time correlations into a real-time theory with a Hilbert space, a Hamiltonian H (the energy operator, never negative) and a vacuum (a zero-energy state). Long imaginary-time evolution keeps only the zero-energy part:

$$
e^{-TH} \;\longrightarrow\; P_0 \quad \text{as } T \to \infty
$$

**Symbol definitions:**
$H$ : the Hamiltonian (energy operator)
$T$ : elapsed imaginary time
$e^{-TH}$ : imaginary-time evolution, which suppresses each energy level by the factor e^(−T × energy)
$P_0$ : the projector onto the zero-energy (vacuum) states

**What this actually means:** correlate A at time 0 with B at a very late time, and P₀ sits between them. If there is one vacuum Ω, then P₀ = |Ω⟩⟨Ω| (bra-ket notation for "project onto Ω"), and the correlation factors into ⟨A⟩ × ⟨B⟩: clustering. If there are several vacua, extra terms survive and it doesn't factor. A blend reconstructs to one vacuum per phase.

**Analogy:** a Markov chain run for many steps. An irreducible chain forgets its start (one vacuum, clustering). A reducible chain with two closed classes remembers which class it started in (a blend). **Breaks when:** in a Markov chain the class is visible in the setup. In the field theory, no local observable can detect or change the phase (the phases are superselection sectors), and the space of phases can be a continuum.

**Why the construction needs the split.** Compactness gives bounds uniform in box size, which guarantee a limit exists but say nothing about behavior at infinite separation. Clustering is a statement about infinite separation, so the limit can't be proved pure.

**Two separate layers of possible non-uniqueness:** (1) which subsequence of box sizes (test 9, open); (2) which phase within one limit (handled by the phase split, which extracts a clean theory without removing the blend).

### 2. The trace anomaly and its short-distance shape

**Stress tensor and trace.** The stress tensor $T_{\mu\nu}$ records energy density, pressure and momentum flow; μ and ν each run over the four spacetime directions. Its trace Θ is the sum of its diagonal entries (in real time, energy density minus three times pressure). Θ is the action's local response to stretching all lengths uniformly. A photon gas has pressure equal to one third of its energy density, so its trace is zero: light has no built-in size.

**The running coupling.** Defining the quantum theory needs a cutoff (the lattice spacing). Removing it forces the coupling to depend on the probing distance:

$$
\frac{1}{g^{2}(r)} \;\approx\; 2\,b_{0}\,\ln\!\left(\frac{1}{r\,\Lambda}\right)
$$

**Symbol definitions:**
$g(r)$ : effective coupling at separation $r$
$b_0$ : one-loop running coefficient, $11N/(48\pi^2)$ for SU(N)
$N$ : number of colors (3 for real gluons)
$\Lambda$ : the scale the quantum theory generates (absent from the classical equation)
$\ln$ : natural logarithm

**What this actually means:** the coupling shrinks at short distance (asymptotic freedom), but only like 1 over a logarithm. Λ appears by dimensional transmutation. The trace becomes proportional to the beta function β(g), the rate at which g changes with the logarithm of the probing scale (β = −b₀g³ at one loop): schematically, Θ ∝ (running rate) × (field strength squared). Lattice QCD sees this directly as the nonzero "interaction measure" (energy density − 3 × pressure)/T⁴ of the quark–gluon plasma, where T is the temperature.

**Why 1/r⁸ times 1/ln².** Θ carries four units of inverse length, so a correlation of two Θs carries eight: 1/r⁸. The logarithm comes from the running coupling squared riding on the free-field correlation:

```
<Theta Theta>  ~  (b0 g^2(r))^2  x  <F F, F F>_free
               ~  b0^2 x [ 1 / (2 b0 ln(1/(r Lambda))) ]^2  x  (const / r^8)
               ~        const / ( 4 ln^2(1/(r Lambda)) r^8 )
```

b₀ cancels, so the coefficient depends only on the number of gluon fields, dim 𝔤 (8 for SU(3), 3 for SU(2)), hence 3 dim 𝔤/π⁴. A massless free field has Θ = 0. A massive free field has a leading pure power law, with logarithms only in subleading terms carrying extra powers of (mass × r). So no finite set of free fields puts a logarithm on the leading term, which is the content of the free-field exclusion theorem.

**Analogy:** a miss-rate-vs-cache-size curve on log–log axes. A scale-free workload gives a straight line; a slow bend reveals a hidden size (Λ). **Breaks when:** the cache's hidden size is a real workload feature; Λ is in no classical input and appears only through quantization.

### 3. Why classical Yang–Mills has no scale

In natural units (ħ = c = 1, where ħ is Planck's constant over 2π and c the speed of light), every quantity is a power of length, and the action S must be a pure number. The gauge field A enters the covariant derivative D = ∂ − iA (∂ a derivative, i the imaginary unit), so A has units of 1/length. The field strength F = ∂A − ∂A + [A, A] then has units of 1/length² in every term. Stretch all lengths by λ: F × F scales as 1/λ⁴, and the four-dimensional volume d⁴x as λ⁴. They cancel only in four dimensions:

| Spacetime dimensions | Volume | F × F | g² must carry units of |
|---|---|---|---|
| 3 | λ³ | 1/λ⁴ | 1/length (a built-in scale) |
| **4** | **λ⁴** | **1/λ⁴** | **nothing: g is a pure number** |
| 5 | λ⁵ | 1/λ⁴ | length (a built-in scale) |

A mass term m²A² (m a mass) would scale as λ², so a mass acts as a built-in ruler; pure Yang–Mills has none. Instantons show this concretely: their action 8π²/g² doesn't depend on their size. Direct check of the trace: the stress tensor is $T_{\mu\nu} = F_{\mu\alpha}F_{\nu}{}^{\alpha} - \tfrac14 g_{\mu\nu}\,(F\cdot F)$, where $g_{\mu\nu}$ is the metric (not the coupling). Its trace is F·F − ¼ × 4 × F·F = 0. In d dimensions it is (1 − d/4) F·F, which vanishes only in d = 4.

**Analogy:** scaling a whole chip's clock leaves instructions per cycle (IPC) unchanged, like a dimensionless g; a fixed 80 ns DRAM latency is an absolute ruler, like a mass term. **Breaks when:** clock scaling stretches only time, and DRAM is a physical part; the quantum scale comes from a cutoff that doesn't stretch.

### 4. Step 1 — Building the lattice and its observables

- **The grid.** Gauge fields live on links between neighboring grid points as group matrices U (3×3 unitary, determinant 1 for SU(3)). Under a gauge transformation, with G_x the rotation at point x, a link changes as U_xy → G_x U_xy G_y⁻¹, so the trace (tr) of a closed-loop product is gauge invariant. The smallest loop, the plaquette U_p, measures curvature. Wilson's action sums (1 − Re tr U_p) over plaquettes, weighted by 1/g²; Re means real part.
- **Which groups.** *Compact* (closed and bounded, so every link integral is finite) with a *simple* Lie algebra (not splittable into independent pieces, which rules out U(1) and products of groups). The Clay problem asks for this whole class.
- **Labels and degree.** Observables are labeled by gauge-invariant polynomials in F and its derivatives. Degree counts F as 2 and each derivative as 1, which is exactly the length dimension. The constant is degree 0; tr(F F), the stress tensor and Θ are degree 4.
- **Lattice formulas.** Each label gets a grid formula matching the continuum polynomial for smooth fields, like a finite difference matching a derivative. For the plaquette:

$$
U_p \approx e^{\,i\,a^{2} F_{\mu\nu}}
\quad\Longrightarrow\quad
\mathrm{Re}\,\mathrm{tr}\,(1 - U_p) \approx \frac{a^{4}}{2}\,\mathrm{tr}\,\big(F_{\mu\nu}F_{\mu\nu}\big)
$$

**Symbol definitions:**
$U_p$ : product of the four link matrices around a plaquette in the μν plane
$a$ : lattice spacing
$i$ : imaginary unit
$F_{\mu\nu}$ : continuum field strength in that plane
$\mathrm{tr}$, $\mathrm{Re}$ : matrix trace, real part
$1$ : identity matrix

**What this actually means:** a plaquette is a field-strength sensor of area a²; its leading term is F × F times the cell volume a⁴.
- **Renormalization coefficients.** Quantum fields are rough at the grid scale. A lattice observable mixes with lower-degree ones, with coefficients scaling like 1/a raised to the degree gap (the vacuum value of the plaquette goes like 1/a⁴, which is why the key field is the *centered* trace), and is also rescaled logarithmically. Correction coefficients, some divergent, cancel these. They are proved to exist with no explicit formula. **Analogy:** subtracting timer overhead from per-operation timings, which diverges as batches shrink. **Breaks when:** overhead can be measured separately; these coefficients are defined only by requiring the limit to exist.

### 5. Step 4 — Splitting the mixture (simple version)

**Why.** Reconstructing a blend gives several vacua and no single "empty space." Proving uniqueness needs clustering, which compactness can't supply, so the construction separates the blend and keeps one piece. **How:** (1) build phase labels: field products pushed infinitely far away in imaginary time, keeping only their zero-energy part (like a magnet's far-region average spin, ±0.8); (2) prove the labels commute, so they can be diagonalized together; (3) the Gelfand correspondence turns them into a space of points, one per pure phase, and the Riesz–Markov theorem turns the blended vacuum into a probability distribution over them; (4) prove each phase clusters, so the OS reconstruction gives a Wightman theory with one vacuum, then pick one phase from a set with full probability. The choice is proved to exist but not named. **What it leaves open:** whether there was ever more than one phase (expected not, but proving it needs infinite-distance control, the same kind of estimate the mass gap needs).

### 6. Step 5 — Restoring rotation invariance (simple version)

**Why.** A grid only allows 90° rotations and whole-step shifts. The theory needs full four-dimensional rotation and translation symmetry, because after reconstruction the imaginary-time rotations become Lorentz boosts (relativity). Risks: a leftover grid direction, spontaneous breaking in the infinite-volume limit, and a gauge fixing that picks a direction. **How:** (1) average the gauge fixing over equivalent choices; (2) use the conserved stress tensor (Ward identities) as the generator of translations, and its moments as generators of rotations; (3) a conservation law gives a symmetry only if nothing leaks through a huge enclosing sphere, and reflection-positivity bounds in several perpendicular planes show the stress-energy flow there dies off, so the symmetry can't break spontaneously. **Result:** the selected phase is fully relativistic, and the "weaker theorem via missing rotation symmetry" risk from the deep dive does not apply.

### 7. Step 6 — Showing it is Yang–Mills (simple version)

**Why.** The axioms alone allow a free field. Triviality (interactions fading in the limit) is known to happen for some other four-dimensional theories, so "which theory?" needs proof. **Five lines of evidence:**

| Evidence | What it rules out |
|---|---|
| Unique stress tensor, normalized by the translation Ward identity | the test object being chosen to fit |
| Trace law 1/r⁸ × 1/ln² with coefficient 3 dim 𝔤/π⁴ | a free or wrong-group theory |
| Free-field exclusion theorem | free-field impostors with finitely many masses |
| Running coupling defined two ways, both at the one-loop rate, agreeing | no asymptotic freedom, or an artifact |
| Short-distance limit = one free Maxwell field per gluon type, plus an operator product expansion (OPE) with error bounds | wrong number or kind of short-distance fields |

An OPE replaces two nearby fields by a sum of single fields at one point with computable coefficients. **Limits:** leading order only (no proof of higher-order agreement), and Gaussian composites (theories built from functions of free fields) are not excluded in full generality.
