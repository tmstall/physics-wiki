---
tags: [papers, many-body, locality, fermions, mathematical-physics]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [fractional-fermi-sea-1d-bosons, 1d-anyons-momentum-tails, quantum-birthmarks-ergodicity-breaking]
source_analysis: "raw/analyses/2026-11-13_arxiv-2611.11655_lieb-robinson-bound-1d-continuum-fermions.md"
---

# A Lieb–Robinson Bound for 1D Continuum Fermions

**One-line summary:** Interacting spinless fermions on a ring have a state-weighted light cone — influence falls faster than any power of distance and grows at most exponentially in time — but only in one dimension, only for smooth short-range repulsion, and with a cone that free fermions do not need. Lemm, Lu & Singh, arXiv:2611.11655 (2026).

## Key claims and results

- **Paper:** Marius Lemm, Hailun Lu, and Harman Preet Singh, *Lieb–Robinson bound for one-dimensional continuum fermions*. arXiv:2611.11655v1 [math-ph], 8 Nov 2026, 40 pp. Unrefereed. The authors say ChatGPT helped find and check arguments and write parts of the text. No journal version yet.
- The Hamiltonian is the usual kinetic energy plus a pair potential that is smooth, repulsive or zero, symmetric, and exactly zero past a fixed range. No Coulomb, no hard core, no attraction, no spin. The system is a ring (periodic box), any particle number.
- The initial state must have bounded local moments of energy and particle number: no hidden spikes. Smooth Slater determinants, free thermal states, and the filled Fermi sea qualify. Interacting thermal states are not shown to qualify.
- Theorem: the state-weighted anticommutator of two smeared fermion operators a distance $|x-y|$ apart, after time $t$, is at most a constant times the state’s local moment, times $e^{c|t|}$, times a power-law tail $(1+|x-y|^2)^{-k/2}$. You may pick any positive integer $k$; a faster tail demands a higher moment. Constants do not depend on ring length. An extension covers polynomials in smeared fields.
- The “light cone” is exponentially bent: to hold the influence fixed, distance must outrun an exponential in time. That is weaker than a fixed speed. It is still uniform in system size, which is what simulation and correlation proofs need.
- The proof cuts the line into overlapping windows (pseudosites) with infinitely many modes, using the IMS localization formula so the continuum dynamics are reproduced exactly. A new observable, the momentum-adapted localization observable, discounts slow distant particles and counts fast ones. Its growth is at most exponential (Grönwall). One-dimensional Pauli exclusion turns “particle number squared” into one power of kinetic energy, which is exactly the spare power in the weight. Truncation to finite modes then lets a known lattice-fermion bound (Nachtergaele–Sims–Young) finish the argument.
- In two or more dimensions the same counting is short by $d-1$ powers. The proof does not extend by a tweak. A free-fermion wave packet, evolved as a check, spreads with an ordinary linear front, so the exponential bend is not forced by the non-interacting physics.

## Physical intuition

On a lattice each site has a maximum energy, so a disturbance cannot recruit an arbitrarily fast carrier. In the continuum a single electron can be as fast as its momentum. The theorem does not repeal that. It says: if the gas is not hiding huge energy spikes, the *typical* influence still dies with distance. Think of a network that ignores distant low-rate traffic and still watches distant high-rate traffic, because only the fast packets can arrive before the next sample.

The Pauli principle is the toll booth, and only on a one-dimensional road. Crowding fermions into a 1D window shoves them up an energy ladder steep enough to pay the interaction’s bookkeeping cost. In 2D or 3D the ladder is too shallow and the inequality does not close.

## Limitations and assumptions

- State-weighted root-mean-square bound, not a worst-case bound over every state. No state-independent continuum bound can exist. Applications that need uniform control do not follow for free.
- The cone is probably far from sharp. Constants are unspecified and likely enormous. Decay rate $k$ needs a moment of order $2k+6$.
- “Realistic” here means smooth, bounded, short-range, spinless, and one-dimensional. Coulomb and contact interactions are out.
- No applications (simulation cost, gap stability, adiabatic theorems) and no infinite-volume dynamics are built. The authors postpone them.
- Unrefereed, single group, AI-assisted checking. The counting steps that were recomputed hold. The long commutator and form-domain estimates were not re-derived.

## Connections

- Other one-dimensional quantum gases, different questions (holonomy and tails, not a speed limit): [[fractional-fermi-sea-1d-bosons]], [[1d-anyons-momentum-tails]]
- Quantum dynamics that remember their start, a different ergodicity question: [[quantum-birthmarks-ergodicity-breaking]]
- Cold-atom platforms where a linear front is what experiments actually see: [[quantum-droplets-bose-fermi]]

## Open questions

- Can the cone be straightened to linear or polynomial for interacting 1D fermions?
- Is there a weight or exclusion estimate that survives in two dimensions?
- Does the interacting Gibbs state have the local moments the theorem assumes, uniformly in system size?

## Source

- `raw/analyses/2026-11-13_arxiv-2611.11655_lieb-robinson-bound-1d-continuum-fermions.md`
