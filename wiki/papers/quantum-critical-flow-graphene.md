---
tags: [papers, graphene, dirac-fluid, hydrodynamics, wiedemann-franz]
last_updated: 2026-12-26
status: analysis-ingest
related_papers: [magic-angle-tbg-insulator-superconductivity, supermoire-trilayer-graphene-sc, positronium-diffraction-graphene]
source_analysis: "raw/analyses/g_2025-09-15_doi-10.1038-s41567-025-02972-z_quantum-critical-flow-graphene.md"
---

# Universality in Quantum Critical Flow of Charge and Heat in Ultraclean Graphene

**One-line summary:** Majumdar et al. (*Nature Physics*, 2025; DOI 10.1038/s41567-025-02972-z; arXiv:2501.03193) measure ultraclean graphene near the Dirac point and find a quantum-critical conductivity of $(4 \pm 1)\,e^2/h$, an inverse link between heat and charge flow, and a Wiedemann–Franz violation of more than 200. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Paper:** transport experiment on hBN-encapsulated graphene. Legacy import; spot-checked against a digest of the arXiv version.
- **Dirac fluid.** Near charge neutrality, electrons and holes collide with each other over distances shorter than the device width. Hydrodynamic flow needs that condition. Measurements run from about 19 K to 300 K.
- **Universal conductivity.** The minimum conductivity itself varies from device to device. The quantum-critical piece $\sigma_Q$ is about $(4 \pm 1)\,e^2/h$ in every device. Theory gives $4e^2/h$ times a factor of order one. The digest does not say whether the reported number is a total or a value per electron type. This regime appears above roughly 80 K; below that, leftover charge puddles dominate.
- **Inverse link.** At a fixed temperature, thermal conductivity $\kappa$ falls as $1/\sigma$. An ordinary metal does the opposite. That matches relativistic hydrodynamics for a Dirac fluid.
- **Wiedemann–Franz.** Heat flow is more than 200 times what the law predicts from the electrical conductivity (nearly 300 in the main text). That peak appears at low temperature, close to charge neutrality, and not in the regime above roughly 80 K where $\sigma_Q$ is universal. The cause: electrons and holes drift the same way under a temperature difference, so they carry heat while their charges cancel. Charge puddles weaken the effect. Whether $L$ returns to the ordinary ratio at high temperature is unverified.
- **Viscosity.** In the cleanest device near room temperature, $\eta/s$ comes within about a factor of four of the holographic bound $\hbar/4\pi k_B$, or roughly $0.3\,\hbar/k_B$. That estimate assumes a Planckian scattering rate. The viscosity bound is a conjecture from string theory, not a proven law.
- **Entropy.** In this regime the entropy of the heat-excited carriers grows as $T^2$.

## Physical intuition

A metal usually carries heat and charge on the same electrons. In the Dirac fluid, a temperature gradient pushes electrons and holes together. Their charges cancel, so almost no current flows, while their energies add, so heat still moves. An electric field pushes them opposite ways, they collide, and the current stays small. Heat and charge therefore come apart.

## Limitations and assumptions

- Legacy analysis, spot-checked. Device layout, gate material, and density range stay unconfirmed where the source marks them unverified.
- Viscosity is inferred, not measured in a flow geometry.
- The paper digest gives no $T^{4/3}$ or $T^{2/3}$ power laws.

## Connections

- Magic-angle graphene insulators and superconductivity, a different graphene question: [[magic-angle-tbg-insulator-superconductivity]]
- Supermoiré graphene cascade: [[supermoire-trilayer-graphene-sc]]
- Graphene as a matter-wave grating, unrelated transport: [[positronium-diffraction-graphene]]
- Condensed-matter map: [[condensed-matter-topology-fractionalization]]
- No new concept page.

## Open questions

- Can a flow geometry measure viscosity directly, without assuming a scattering rate?
- Does the same inverse $\kappa$–$\sigma$ link appear in other 2D Dirac materials?

## Sources

- `raw/analyses/g_2025-09-15_doi-10.1038-s41567-025-02972-z_quantum-critical-flow-graphene.md` — legacy AI analysis, corrected and spot-checked
