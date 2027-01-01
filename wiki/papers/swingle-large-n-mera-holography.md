---
tags: [papers, holography, mera, tensor-networks, quantum-gravity, entanglement]
last_updated: 2026-12-31
status: analysis-ingest
related_papers: [qg-deep-dive-2-info-holography, qg-deep-dive-3-holographic-codes, qg-deep-dive-4-de-sitter, geodesic-tessellation-schwarzschild-holography, algebraic-quantization-gravity-null-cone, entanglement-islands-page-curves-kerr-ads, spinless-modular-bootstrap-large-c, cft-spectra-rydberg-simulator]
source_analysis: "raw/analyses/2026-11-30_arxiv-1209.3304_swingle-large-n-mera-holographic-spacetimes.md; raw/analyses/2026-11-30_arxiv-1209.3304_swingle-large-n-mera-holographic-spacetimes_DD-2_2026-12-05.md"
---

# Large-N MERA as a Holographic Spacetime

**One-line summary:** Swingle (arXiv:1209.3304, 2012, apparently never journal-published) argues that a large-N, strongly mixed MERA looks scrambled, so the 2009 “entropy ≤ links cut” bound becomes a discrete Ryu–Takayanagi equality; later random-tensor work made the mechanism rigorous, while the stronger claim that MERA *is* the AdS geometry stayed contested.

## Key claims and results

- **Paper:** Brian Swingle, *Constructing holographic spacetimes using entanglement renormalization*, arXiv:1209.3304v1 (hep-th, 14 Sep 2012). Single-author conceptual argument. No journal reference found. The 2009 predecessor (arXiv:0905.1317) was published as *Phys. Rev. D* 86, 065007 (2012).
- **The 2009 starting point.** A MERA is a layered tensor network that builds a critical quantum state by stripping short-range entanglement (disentanglers) and then coarse-graining (isometries). Drawn on paper it looks like a hyperbolic tiling. A region’s entanglement is at most the number of network links you must cut to isolate it, times the most entropy one link can carry. That is an *upper bound*.
- **The 2012 move.** In the limit where holography gives smooth classical gravity — many degrees of freedom per site (large $N$) *and* strong mixing — Swingle assumes the tensors look generic, like random reversible operations, except where symmetry forces structure. Randomness is then calculable.
- **Three hallmarks follow from that one assumption.**
  1. **Sparse spectrum.** A random block crushes a typical local operator by about $e^{-N}$ per layer, so typical scaling dimensions sit near $N/\ln k$. Symmetry protects a few light operators (energy density, conserved currents), plus their descendants and simple composites. Holography needs exactly that: a few light fields and a gap to everything else.
  2. **Definite entropy per link.** A scrambling disentangler adds a nearly fixed entropy of order $N$. The bound becomes $S(A) \approx \delta S_U \times$ (fewest links cut), with $\delta S_U \sim N$. That is a discrete Ryu–Takayanagi formula. DD-2 spells the three moves: a scrambling disentangler acts like a quantum expander and adds about one link’s full capacity; a merge-three block has room to take that share when the merge factor exceeds twice the spatial dimension; with every min-cut link saturated, entropy equals links times $N$, with errors of order one rather than order $N$.
  3. **Sharp mutual-information switch-off.** Two regions share order-$N$ information when close and only order-one information past a critical gap. The analysis’s link count puts the one-dimensional switch-off near a gap of about $0.41$ times the region size, matching holography. Past that point the printed formula goes negative and should be read as “the larger of this and zero.”
- **Coarse versus sharp geometry.** Any MERA has a skeleton at the scale of one AdS radius. Locality *below* that radius would have to live *inside* the giant tensors. Large $N$ without mixing is not enough: vector models stay nearly factorized, so they get only the coarse skeleton.
- **Sketched extensions, not derivations.** Confinement caps the network off. Finite temperature ends it in a maximally mixed layer that acts like a horizon; the layer count matches the distance to a planar AdS black-hole horizon. Fermi surfaces want a branching MERA. Continuous MERA recovers the textbook one-dimensional entanglement growth. Traversable wormholes are argued to be forbidden by no-signaling; later work opened them briefly only with extra classical communication, which is consistent with that point.
- **What later work did with it.** Random tensor networks (Hayden and collaborators, 2016) proved the min-cut entropy rule for large random tensors. Holographic codes (Pastawski–Yoshida–Harlow–Preskill, 2015) built exact toy models. Bao and collaborators (2015) showed a MERA cannot describe physics below the AdS radius, and cannot fully capture bulk physics even above it. Whether the network’s geometry is AdS, de Sitter, or a space of intervals is still argued.

## Physical intuition

Think of a fat-tree network: leaf servers at the bottom, switches above, each layer half as wide. To isolate a group of leaves you can cut every leaf-to-leaf link along the group’s edge, or cut a few uplinks higher in the tree. The cheapest cut is the bisection bandwidth. At large $N$, Swingle’s claim is that every uplink runs at line rate, so the traffic across that cheapest cut is capacity times the number of links. That is entanglement equal to area.

The extra assumption is scrambling. A good hash destroys structure: flip one input bit and about half the output bits flip. A random MERA block does the quantum version, and it also *adds* entropy because coarse-graining throws part of the block away. Most operators look like structured payload fed through that stack and disappear in one layer. A few symmetry channels are the bypass headers that survive. Those survivors are the light particles of the would-be gravity theory.

The analogy breaks when you try to reroute around a cut. Network traffic can find another path. Entanglement across a cut is a property of the state, not a flow. A second break: classical max-flow equals min-cut as a theorem. A tensor network of unentangled tensors has the same min-cut “capacity” and carries zero entanglement. The equality has to be earned from scrambling, which is why Step 3 depends on Step 1.

Through the holographic dictionary, each saturated link stands for a patch of bulk surface about one AdS radius across. The network is geometry only at that resolution. Anything finer has to live inside each tensor.

## Limitations and assumptions

- The tensors cannot really be random. Symmetry and the stress tensor force structure into exactly the operators that matter most. The real claim is “random except for a small number of protected channels,” and the paper never says how small that number must be.
- The heavy-dimension estimate ties the gap to $N$. In the flagship example, four-dimensional supersymmetric gauge theory, string-state dimensions grow with the *coupling* and do not grow with $N$. The argument explains *why* mixing gives sparseness. It does not explain *how much* sparseness a given theory has. The analysis flags this as a control-parameter mismatch; a specialist might treat the $e^{-N}$ factor as a crude ceiling.
- “Smooth geometry inside the tensors” is asserted, not built. The paper says so.
- Everything sits on one time slice. There is no covariant, dynamical version.
- The Fermi-surface and continuous-MERA metrics are labeled preliminary by the author.
- No numerical test exists: optimizing a MERA whose local dimension is $e^{-N}$ is out of reach. The formulas the paper reproduces (power-law correlations, one-dimensional entanglement, holographic mutual information, black-hole depth) are kinematic checks that many scale-invariant networks would pass.
- Deep-dive clarifications (2026-12-05), folded here: the area law is halo-exchange bookkeeping, not a hard cutoff; holography’s extra dimension is length scale, which is why MERA’s vertical axis looks like it; large $N$ and strong mixing are two different knobs; the SerDes-scrambler picture of protected channels is useful and breaks because coarse-graining actually discards the crushed operators.
- DD-2 (Step 3): the expander property is assumed for Swingle’s tensors, not derived. Protected channels may spoil saturation, and the paper gives no bound. When two cuts cost the same, the link count alone does not settle the entropy. The argument controls only the leading term in $N$. Pairwise merging in one dimension sits on the headroom boundary, not safely above it; that last point is an analyst reading of the merge-factor condition. Converting “$N$ per link” into “$1/4G$ per unit area” still comes from the holographic dictionary, so the calibration moves rather than disappears.

## Connections

- Holographic dictionary and information paradox: [[qg-deep-dive-2-info-holography]]
- Bulk reconstruction as error correction, the later exact toy-model branch: [[qg-deep-dive-3-holographic-codes]]
- de Sitter holography, a competing reading of MERA geometry: [[qg-deep-dive-4-de-sitter]]
- Area-law calibrations that recover $A/4$ by assignment rather than by a tensor-network min-cut: [[geodesic-tessellation-schwarzschild-holography]], [[algebraic-quantization-gravity-null-cone]]
- Page-curve / island cousin, not this geometry claim: [[entanglement-islands-page-curves-kerr-ads]]
- Large-$c$ bootstrap gap, a different large-$N$ holographic constraint: [[spinless-modular-bootstrap-large-c]]
- Universal Rényi entropy in CFTs, a neighboring entanglement formula: [[renyi-entropy-cft-universality]]
- No-signaling, used in the paper’s closing wormhole remark: [[no-signaling]]
- Critical-state neighbor; a large-$N$ MERA test on a quantum simulator is speculative: [[cft-spectra-rydberg-simulator]]
- No new concept page. MERA, Ryu–Takayanagi, and sparse spectra stay on this page and the existing holography pages until a second paper changes a conclusion. DD-2’s seed `tensor-networks-holography` stays uncreated: this is still one paper’s geometry claim.

## Open questions

- Can a large-N, strongly coupled lattice MERA be optimized far enough to test the scrambled-tensor predictions?
- Which geometry does a MERA actually discretize: AdS, de Sitter, or a space of intervals?
- How does the coupling, rather than $N$, set the heavy-operator gap in the flagship holographic example?

## Deep dives

- DD-1, 2026-11-30 to 2026-12-05: area law, holography dictionary, scrambled blocks, criticality, large $N$ versus mixing, operator crushing, and the sketched extensions. Steps 3–5 of the analysis (entropy equality, mutual-information switch-off, geodesic-like correlators) were not covered in that session. The clarifications are folded above. The deep-dive log lives in the source analysis appendix.
- DD-2, 2026-12-05: wiki context for this paper, then §4 Step 3 — how a definite entropy per link turns the min-cut bound into a discrete Ryu–Takayanagi equality. Steps 4 and 5 (mutual-information switch-off near 0.41, geodesic-like correlators) were planned and not covered. Clarifications folded above.

## Sources

- `raw/analyses/2026-11-30_arxiv-1209.3304_swingle-large-n-mera-holographic-spacetimes.md`
- `raw/analyses/2026-11-30_arxiv-1209.3304_swingle-large-n-mera-holographic-spacetimes_DD-2_2026-12-05.md`
