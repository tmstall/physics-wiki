---
tags: [papers, qcd, instantons, atlas, lhc, soft-qcd]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [eta-prime-mesic-nucleus, x2370-pseudoscalar-glueball, yang-mills-existence-mass-gap, gluon-production-cgc-bcfw, qcd-axion-strong-cp-tutorial]
source_analysis: "raw/analyses/2026-11-27_arxiv-2611.22092_atlas-qcd-instanton-search-low-mass-isotropic.md"
---

# ATLAS Sees a Soft Excess That Might Be Instantons

**One-line summary:** In a low-pileup 2015 run, ATLAS finds a 3.5σ excess of compact low-energy events with an instanton-like shape; the significance is a 4% background systematic, the rate does not test the theory, and strange or charm hadrons are the missing discriminant. arXiv:2611.22092 (2026), submitted to *Phys. Rev. Lett.*

## Key claims and results

- **Paper:** ATLAS Collaboration, arXiv:2611.22092v1, CERN-EP-2026-284, submitted to *Phys. Rev. Lett.* Unrefereed preprint; the collaboration’s internal review is not a journal review. The analysis read the full PDF, including the end matter.
- QCD instantons are tunneling events between vacua that differ by a topological integer. They are why the $\eta'$ is heavy, and they sit behind the strong CP problem. No experiment has caught one event. Earlier searches were in electron–proton scattering at HERA. H1 in 2002 saw an excess the size of the spread between background models and did not claim it; later tighter data did not confirm a signal.
- Dataset: a 2015 LHC run at 13 TeV with almost empty crossings (about three in a hundred had any collision). Exactly one reconstructed vertex. Integrated luminosity 1.6 nb$^{-1}$, of order $10^8$ minimum-bias collisions. The window is 10–20 GeV of summed track transverse momentum, where the signal *shape* is nearly independent of the uncertain mass spectrum. That cut keeps about 7% of simulated signal and 27% of background. The generator is not trusted below about 20 GeV of instanton mass.
- Five track inputs. The pair pseudorapidity gap carries the most separation (signal peaks near 1, data near 1.6). Track count and total momentum are reweighted so every background generator matches data. Those two variables can no longer expose mismodeling. In the shape tails, Sherpa 3 misses data by up to 50%.
- A small two-output network (~18,000 parameters) is trained on Epos LHC as background and Sherpa instantons as signal, with an independence penalty on background only. Each output ranks a random signal event above a random background event about five times in six. Background in signal-like bins is predicted from data by the ABCD rule, then multiplied by a non-closure factor averaged over three simulations. On Epos alone the uncorrected rule misses by up to 20% in the signal region, larger than the whole excess. The signal region (signal at least 4% of background) stayed blind until the strategy was frozen.
- Post-fit: about 29,000 background events and 3,900 signal events, against 32,800 observed. Observed significance 3.5σ where 1.5σ was expected if the nominal rate were right. Visible cross-section about 2.4 µb, which is $2.3 \pm 0.6$ times the nominal prediction. The 95% upper limit on extra events of this kind is about 3.5 µb. Counting noise on 29,000 events is only about 170 events, so a purely statistical excess would be over 20σ. The 3.5σ is how many *background-uncertainty* units the excess spans (about 3.8% in the signal region).
- Higher windows (20–30 and 30–40 GeV), where the instanton fraction should be at least thirty times smaller, fit a signal compatible with zero. Using only Epos for the non-closure correction gives $1.9 \pm 0.8$ at 3.0σ. Projected onto sphericity, which was *not* a selection variable, the data-to-background ratio rises from about 1.1 to about 1.5 toward the roundest events. The least-round bin is also about 25% high, inside the model envelope. Background trouble is not confined to the signal-like end.
- Scale variations move the predicted cross-section up by about 24 and down by about 20. A strength of 2.3 is neither agreement nor tension. Only the shape can support an instanton reading.

## Physical intuition

An instanton, if it fires in a soft gluon collision, is a compact burst of about ten particles, roughly spherical, parked at a random place along the beam, and it must include one quark–antiquark pair of every light flavor. Ordinary minimum-bias collisions look similar, and the simulations that describe them disagree with each other exactly in the tails where the burst would hide.

The analysis tries not to trust one simulation. It asks data in the boring bins to predict the interesting bins, then patches the prediction with how badly that trick fails in simulation. That patch is the result. A 14% excess on top of a method that can miss by 20% before the patch is a hint with a named systematic, not a discovery. The flavor tag is the lock: every instanton emits strangeness, and charm when the instanton is small. Ordinary soft QCD does not. This analysis never counts those hadrons.

## Limitations and assumptions

- The authors say the interpretation is limited by background modeling. A 13.5% upward shift of the signal-region background erases the excess. If the true uncertainty is 4.5% rather than 3.8%, the significance falls below 3σ. Those thresholds are a first-order reading of the quoted yields, not a rerun of the profile likelihood.
- “Data-driven” still trains the decorrelation on Epos and takes the non-closure from the spread of three generators. An unmodeled soft-QCD population of compact, forward-shifted bursts could fill the same bins.
- Isotropy is inferred. Sphericity is a post-fit projection that borrows correlations from the mean simulation.
- The higher-energy nulls are reassuring and probe a harder corner than the one where the generators fail worst.
- Single dataset, one experiment. Heavy flavor and the mass spectrum are unmeasured. Nothing below 20 GeV is under theoretical control, and that is where most of the predicted rate sits.

## Deep-dive clarifications

The DD-1 appendix (2026-11-28) explains the design. It does not add a measurement.

- **Rates are calculable only where instantons are rare.** The tunneling rate is exponential in one over the strong coupling. The coupling is weak for a small instanton and strong for a large one, so the calculation is trustworthy exactly where the rate has fallen off a cliff. A proton collision supplies a size filter: the energy available to the burst (its mass) cuts off the largest lumps. The search sits in the middle, instanton masses of a few tens of GeV, where a small ambiguity in which scale sets the coupling becomes the quoted factor-of-about-20 theory band. That is why a rate 2.3 times nominal is neither a confirmation nor a rejection.
- **Soft QCD is simulated, not calculated.** Ordinary gentle collisions have no first-principles rate. Generators mix theory with knobs fitted to older data. They disagree with each other, and with the data, in the round, few-track corner where an instanton would hide. Tuning a generator to that corner could swallow a real signal into the background, so the fit would be circular. Simulations are kept as a correction, not as the background answer.
- **The 10–20 GeV window is a partial mass cut.** ATLAS sums the transverse momentum of charged tracks and keeps that band. The sum misses neutrals, particles near the beam, and motion along the beam, so it is only part of the instanton mass and is fed mainly by events at the bottom of the generator’s above-20 GeV range. Inside the slice the signal *shape* barely depends on the shaky rate, which is what the classifier uses. The higher windows (20–30 and 30–40 GeV) come back empty, and they should: instantons are much rarer there. Those nulls do not vouch for the background in the soft corner, which is where the generators miss the data most.
- **ABCD is data, then a simulation patch.** Two nearly independent scores cut the sample into four boxes. The background in the “both high” box is predicted from the other three using real data. Independence fails at high scores, so the same prediction is run on simulated background, the miss is averaged over three generators, and that factor corrects the data prediction bin by bin. On Epos alone the uncorrected rule misses by up to 20% in the signal region, while the claimed signal is about 14% of the background. The patch is larger than the effect it is asked to reveal.

## Connections

- The $\eta'$ mass is the classic instanton *consequence*, not this search: [[eta-prime-mesic-nucleus]]
- A glueball candidate is a different QCD exotic: [[x2370-pseudoscalar-glueball]]
- The mass gap is a different nonperturbative question: [[yang-mills-existence-mass-gap]]
- A known dilute–dense amplitude, not a vacuum-tunneling search: [[gluon-production-cgc-bcfw]]
- Synthesis: [[nuclear-dense-matter-precision]]
- Strong CP problem and the axion as the proposed dynamical fix (tutorial): [[qcd-axion-strong-cp-tutorial]]
- Teaching primer: QCD coupling runs weaker at high energy: [[running-couplings]]

## Open questions

- Are the excess events enriched in neutral kaons, lambdas, or charm mesons relative to kinematics-matched control events?
- Does Run 3 low-pileup data, or an ALFA-tagged diffractive sample, repeat the excess?
- Can a soft-QCD generator reproduce the shape tails with no instanton component?

## Source

- `raw/analyses/2026-11-27_arxiv-2611.22092_atlas-qcd-instanton-search-low-mass-isotropic.md` (re-sourced 2026-11-28; file now includes the DD-1 appendix)
