---
tags: [papers, cft, bootstrap, holography, quantum-gravity, ai-assisted-math]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [cft-spectra-rydberg-simulator, entanglement-islands-page-curves-kerr-ads, qg-deep-dive-2-info-holography, qg-deep-dive-4-de-sitter, black-hole-thermodynamics]
source_analysis: "raw/analyses/2026-11-20_hexagon-2611.00174v1_spinless-modular-bootstrap-large-c.md"
---

# The Spinless Modular Bootstrap Slope Is Exactly About 9.1266

**One-line summary:** At large central charge, the simplest modular-bootstrap argument forces a primary lighter than $c/9.1266\ldots$, a closed form set by where $\sinh(\pi x_*)=1$; the bound does not reach the black-hole line at $c/12$ and is not a finite-$c$ theorem. Hexagon 2611.00174v1 (2026), primarily written by Claude, unreviewed.

## Key claims and results

- **Paper:** Hexagon 2611.00174v1, 131 pp., PDF author field “Claude (Anthropic).” Posted as primarily AI-generated mathematics, with human understanding of some parts and a check by one unnamed physicist whose method is not stated. Not peer reviewed. No Lean formalization. A deep-dive log (2026-11-20) is in the source analysis; it clarifies terms and does not add a second result.
- Question: in a two-dimensional conformal theory, how heavy can the lightest non-vacuum primary be? Hellerman (2009) got a slope near 6 from modular invariance on a torus (swap which cycle is time). Analytic functionals later reached 8.503. Numerics through $c$ near 1,800 (Afkhami-Jeddi, Hartman, Tajdini 2019) suggested about 9.08, quoted as $c/9.1$. The black-hole (BTZ) threshold in three-dimensional gravity is $c/12$.
- The exact large-$c$ slope of this spinless, zero-spin-swap problem is
  $$\frac{1}{\Lambda_V} = \frac{1}{12} + \frac{x_*^2}{3}, \qquad \sinh(\pi x_*) = 1,$$
  which is $12\pi^2 / (\pi^2 + 4\,\mathrm{arcsinh}^2 1) \approx 9.1266$. The gap is at most $c/\Lambda_V$ plus a correction that grows like $c^{1/3}$. The contact point $x_* \approx 0.2805$ is where a charge-free electrostatic ceiling first kisses the straight line demanded by Cardy’s state count.
- Two arms. No test in the stated class can turn positive earlier than that contact (Theorems 3 and 4, by hand). An explicit “comb” of zeros, detuned off the axis, does reach it for large enough $c$, with positivity reduced to 11 interval-arithmetic certificates (Arb, 80–200 bits). Three rows were re-certified by independent code. Theorem 2 turns a valid test into a light state in every admissible theory for $c \ge 40$, by hand. Theorem 7: near-optimal tests must share one zero density (none before the contact, then a square-root “Airy” rise).
- The proven correction is $0.483\,c^{1/3}$. A conjecture, fed by a labelled heuristic Part II that no proof uses, says the optimal coefficient is about 0.277. Numerics from $c=24$ to $2048$, two solvers, extrapolate to $9.1263 \pm 0.002$.
- The 2019 slope 9.08 is a fitting artifact. A pure exponential in the number of derivatives biases low; fitting the paper’s own two-term law over the 2019 window ($c$ from 300 to 700) returns 9.085. Moving the window moves the fake slope, as the paper says.
- The optimality argument’s architecture follows an OpenAI proof of the related U(1) / sphere-packing problem. The paper says its theorems do not logically depend on that source. What is new is the strip through the vacuum, the slits, the Cardy weight, and the closed form.

## Physical intuition

Modular invariance is a consistency check: the same theory on a doughnut must not care which loop you call time. A test functional is a filter that would read positive on every allowed spectrum. If you can build a filter that is negative on the vacuum’s share and positive everywhere past some weight, then some state must sit before that weight — otherwise the books would not balance.

The log of such a filter is an electrostatic potential, with charges at the filter’s zeros. A potential cannot beat a charge-free ceiling. That ceiling touches Cardy’s line at one point. The best filter this method can write therefore turns positive a fixed distance past the black-hole threshold, and that distance is “where hyperbolic sine equals one.” You cannot push the bound down to $c/12$ with spinless swap tests alone. The window from one-twelfth to about one-ninth of $c$ stays open. Pure three-dimensional gravity is neither supported nor threatened.

## Limitations and assumptions

- Exact *in the large-$c$ limit*, inside one method: spinless, one swap, tests in a stated class. The abstract’s “exactly” is not a bound at a named central charge. Thresholds are called explicit in principle and are not computed. The optimality rate is empty below about $c = 415$. At $c = 256$ the explicit test only certifies a gap below 32.3, worse than the numerical optimum 29.7.
- Spin, integrality, or other symmetries can do better. The paper does not even check that the 2019 analytic functionals sit inside its class.
- Attainment rests on 11 machine certificates. Interval arithmetic is a real proof method; nobody outside the authors has re-run the full set. About 70 pages of appendix proofs were not read line by line in the analysis.
- Part II (spectral curve, mean-field story) rests on four uncontrolled hypotheses. Treat it as an explanation with testable fine structure, not as a theorem.
- Provenance is thin: primarily AI-generated, unreviewed, one human check of unstated scope. Recomputed constants (the closed form, the 9.08 forensic, the Airy spacing) match. That is not a substitute for an independent reading of the estimates.

## Connections

- A laboratory CFT spectrum (Ising / tricritical Ising on a Rydberg chain), not this asymptotic bound: [[cft-spectra-rydberg-simulator]]
- Holographic information and de Sitter, different questions: [[qg-deep-dive-2-info-holography]], [[qg-deep-dive-4-de-sitter]], [[entanglement-islands-page-curves-kerr-ads]]
- Horizon thermodynamics is a different ledger: [[black-hole-thermodynamics]] does not gain a new area law from this slope
- Companion Hexagon paper: the Hawking–Page switch at weak coupling still has a first-order jump, [[hawking-page-weak-coupling]]
- Large-$N$ tensor-network geometry, a different holographic constraint: [[swingle-large-n-mera-holography]]
- Universal Rényi entropy in CFTs: [[renyi-entropy-cft-universality]]

## Open questions

- Can the cube-root coefficient 0.277 be proved, and can the large-$c$ thresholds be computed so the theorem applies at a named $c$?
- Does an independent group, or a Lean pass, re-certify the 11 inequalities?
- Does the same electrostatic ceiling survive once spin is restored — the step that might actually approach $c/12$?

## Source

- `raw/analyses/2026-11-20_hexagon-2611.00174v1_spinless-modular-bootstrap-large-c.md`
