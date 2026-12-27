---
tags: [papers, cft, renyi-entropy, entanglement, holography]
last_updated: 2026-12-25
status: analysis-ingest
related_papers: [cft-spectra-rydberg-simulator, spinless-modular-bootstrap-large-c, swingle-large-n-mera-holography]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.1103-fsg7-bs7q_renyi-entropy-cft-universality.md"
---

# Universality of Rényi Entropy in Conformal Field Theory

**One-line summary:** Kusuki, Ooguri, and Pal (*Phys. Rev. Lett.* 135, 061603, 2025; DOI 10.1103/fsg7-bs7q; arXiv:2503.24353) derive universal Rényi-entropy formulas for spherical regions as $n \to 0$ in any dimension, and a 2D formula for any positive $n$. The form is universal; the constant $f$ depends on the theory. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** theoretical CFT Letter. Legacy import; checked against arXiv versions 1 and 2, not the final journal text.
- **Thermal effective theory.** Small Rényi index $n$ is a high-temperature limit on a hyperbolic space. Heavy modes gap out. The leftover action is a cosmological constant $f$ times volume.
- **Any dimension, $n \to 0$, spherical $A$.** The entropy scales as $1/n^{d-1}$ times an area term. Boundary corrections sit at $O(1/n^{d-2})$. Bulk curvature corrections sit at $O(1/n^{d-3})$, not at the size of the leading term. The authors conjecture the formula for other connected shapes.
- **The constant $f$.** In 2D, $f = 2\pi c/12$. For holographic CFTs, $f$ is set by the AdS radius and Newton’s constant.
- **2D, any $n > 0$.** A hot-spot argument recovers the usual interval formula, including boundary entropies. Hot spots work in 2D because factors of $(d-2)$ switch off higher-order terms. Above 2D those terms become as large as the leading one near the hot spot, so the approximation fails.
- **Uses.** Asymptotic entanglement spectrum and a higher-dimensional Cardy-like density of boundary states (Section VI).

## Physical intuition

Rényi entropy of order $n$ is a replica trick: sew $n$ copies of the theory along the region. As $n$ shrinks, the effective temperature soars, and the entropy piles up on the region’s boundary. Geometry and a single theory-dependent constant then fix the leading answer.

## Limitations and assumptions

- Legacy analysis, spot-checked. Journal text unread.
- Proof assumes a spherical region and small $n$ in higher dimensions.
- Hot-spot method is 2D.

## Connections

- Rydberg-array measurement of CFT level towers: [[cft-spectra-rydberg-simulator]]
- Large-$c$ modular bootstrap, a different CFT constraint: [[spinless-modular-bootstrap-large-c]]
- Tensor-network holography, a neighboring entanglement-geometry thread: [[swingle-large-n-mera-holography]]
- Information / holography deep dive: [[qg-deep-dive-2-info-holography]]
- No new concept page.

## Open questions

- Does the spherical $n \to 0$ formula survive for a generic connected region?
- Can a lattice or holographic calculation check the $O(1/n^{d-3})$ bulk correction?

## Sources

- `raw/analyses/g_2025-09-15_doi-10.1103-fsg7-bs7q_renyi-entropy-cft-universality.md` — legacy AI analysis, corrected and spot-checked
