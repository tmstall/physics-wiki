---
tags: [papers, primer, quantum-computing, qubits, algorithms]
last_updated: 2026-12-25
status: primer-ingest
related_papers: [shor-algorithm-budget, noise-driven-qubit-entanglement]
source_analysis: "raw/analyses/2025-09-15_primer_elementary-quantum-computing-talk.md"
---

# An Elementary Approach to Quantum Computing (ACM TechTalk)

**One-line summary:** Primer, not a journal paper and not a record of the talk. A qubit is a two-level system with complex amplitudes; $n$ qubits need $2^n$ amplitudes to describe, but a measurement returns only $n$ bits. The gain, when there is one, comes from interference. Legacy AI analysis, corrected and spot-checked.

## Key claims and results

- **Source:** 15 Sep 2025 learning chat around an ACM TechTalk by Charlee Stefanski and Constantin Gonciulea (17 Jul 2025), authors of *Building Quantum Software with Python* (Manning, April 2025). The analyst had slides, not the talk. Lines about what the slides show are guesses. Treat this page as general background.
- **Checked facts.** Both speakers worked at Wells Fargo. The date and the book title were checked online.
- **Qubit.** $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ with $|\alpha|^2 + |\beta|^2 = 1$. Superposition is not a spinning coin: a qubit also has a phase, and phases let paths cancel or reinforce. Vacuum fluctuations do not explain qubits.
- **Not free parallelism.** Describing $n$ qubits takes $2^n$ amplitudes. A 50-qubit state is near the limit of the largest supercomputers, not flatly impossible. Measurement returns $n$ bits. An algorithm has to use interference to make the right answer likely.
- **Gates.** The X gate swaps the two amplitudes. Hadamard builds equal superposition. CNOT entangles. Bell tests rule out the idea that entangled results were simply fixed in advance. Entanglement cannot send a signal.
- **Algorithms named.** Grover search in about $\sqrt{N}$ steps by amplitude amplification. Shor factors exponentially faster than the best known classical method; a large error-corrected machine running it would break RSA. Deutsch’s problem separates constant from balanced functions in one query.
- **Hardware now.** Today’s machines are noisy intermediate-scale devices. Simulating quantum systems is the clearest near-term case. Speedups for optimization and machine learning are still being studied, not established in general.
- **Field-theory analogies.** Comparisons of qubits with virtual particles are loose pictures. They do not explain how qubits work. Quantum field theory is not required for this primer.

## Physical intuition

A classical bit is a switch. A qubit is a two-component complex vector that a gate rotates. The rotation is reversible until measurement. Interference is the resource: wrong answers cancel, right answers add. Without that cancellation, a superposition is just an expensive random-number generator.

Shor’s algorithm is the sharpest named threat to RSA. Resource estimates for actually running it live on [[shor-algorithm-budget]], not on this teaching page.

## Limitations and assumptions

- Not a transcript. The original chat guessed talk content from a synopsis.
- Teaching primer. No new algorithm and no hardware result.
- “Quantum advantage” is problem-specific. This page does not claim a general speedup.
- Suggested concept pages in the source were not created.

## Connections

- Cryptographically relevant Shor resource estimates: [[shor-algorithm-budget]]
- Hardware qubits that entangle through correlated noise, a different experiment: [[noise-driven-qubit-entanglement]]
- No-signaling, the limit entanglement does not break: [[no-signaling]]
- Entangled-atom primer, including the same no-signaling limit: [[atomic-wave-function-entangled-fields]]
- Driven Kitaev simulation on a superconducting processor: [[non-equilibrium-topological-order]]
- Quantum foundations cluster. No new concept page.

## Open questions

- What the talk itself actually claimed, once a recording or transcript is available.
- Which NISQ demonstrations survive error bars without being recast as error-corrected algorithms.

## Sources

- `raw/analyses/2025-09-15_primer_elementary-quantum-computing-talk.md` — legacy AI analysis, corrected and spot-checked
