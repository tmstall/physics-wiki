---
tags: [papers, ultrafast, water, auger, core-hole, chemical-physics]
last_updated: 2026-11-28
status: analysis-ingest
related_papers: [electron-hole-migrate-molecule, ultrafast-chemical-shifts, two-lasers-one-reaction, water-double-life-nanoconfinement, correlated-electrons-xray-hhg]
source_analysis: "raw/analyses/2026-11-19_doi-10.1103-c1hm-82p2_water-ultrafast-double-dissociation.md"
---

# Water Can Shed Both Hydrogens Before the Core Hole Heals

**One-line summary:** X-rays about 10 eV above water’s oxygen 1s edge produce sharp Auger lines of a free singlet oxygen atom, overturning a 2005 assignment to OH; both hydrogens leaving as atoms within about 4 fs is energetically open but not directly seen. Trinter et al., *Phys. Rev. Lett.* (2026).

## Key claims and results

- **Paper:** Florian Trinter, Stephan Thürmer, Qi Zhou, Uwe Hergenhahn, Bernd Winter, Olle Björneholm, Maxim Tchaplyguine, Ludger Inhester, and Gunnar Öhrwall, “Ultrafast Dissociation of Water Producing Atomic Oxygen following Excitation above the O 1s Threshold,” *Phys. Rev. Lett.* **137**, 193002 (5 Nov 2026). DOI [10.1103/c1hm-82p2](https://doi.org/10.1103/c1hm-82p2). Open access. Data: Zenodo 10.5281/zenodo.17866759. The analysis read the main text; the supplemental PDF was not available.
- At PETRA III, electron spectra on a photon-energy grid from 547 to 552.5 eV separate two vertical streaks (decay) from the diagonal inner-valence photoemission stripe. The streaks sit at 511.4 and 513.1 eV, about 0.3 eV wide after the spectrometer blur is removed, and are fed by a resonance centered at 550.2 eV and about 4.5 eV wide. MAX IV FlexPES repeats the measurement. No 0.4 eV vibrational comb appears, which is what core-excited OH$^+$ would add.
- The 1.68 eV spacing matches the two lowest ion states of atomic oxygen (Caldwell et al. 1994). The whole pattern sits about 3 eV higher than the triplet lines that an atomic oxygen beam can make. Adding the known ion energies puts the decaying state 530.04 eV above the ground-state atom, 2.78 eV above the measured triplet — inside the older theoretical singlet–triplet window (2.71–3.01 eV). Water starts as a singlet, so the fragment can be a singlet. An atomic beam cannot reach that state without a spin flip. That is the birth certificate.
- Difference spectra (550 minus 545 eV) uncover two weaker lines at about 490.1 and 477.4 eV. Spacings and relative intensities match a calculated singlet decay within the errors, except the deepest line, where theory sits 0.7 eV low. The absolute calculated position of the strongest line is aligned to experiment; only spacings and intensities are independent.
- A one-dimensional symmetric-stretch model: a rare shakeup puts two electrons in an O–H antibonding orbital, both bonds fly apart, early decays smear across a steep energy gap, and late decays pile up at the atomic line. Complete breakup costs about 539.6 eV, almost exactly the oxygen 1s threshold (539.8 eV). A 550.2 eV photon therefore leaves about 10.6 eV of kinetic energy — each hydrogen near 5 eV (about 30 km/s, ~1.2 Å in 4 fs) and the oxygen near 0.5 eV. The core-hole lifetime is about 4 fs. The paper gives no yield.
- The strongest line has an anisotropy near −0.5 (electrons prefer to leave perpendicular to the polarization). Most other lines are nearly isotropic. Details of that memory sit in the unread supplement.

## Physical intuition

The core hole is a stopwatch of a few femtoseconds. The Auger electron is the log line written when the stopwatch fires, and its energy names the machine that was still running. If the hydrogens are already gone, the log names a free oxygen atom, not a water molecule. Early decays, while the bonds are still stretching, are smeared into a low hump. The sharp lines are only the runners that finished.

The spin of that atom is a provenance tag. You cannot stamp a singlet core hole onto a ground-state oxygen atom with one photon. Seeing the singlet means the atom was torn out of a singlet molecule.

## Limitations and assumptions

- Line positions identify a neutral singlet oxygen atom. They do not see the hydrogens. Two H atoms and one H$_2$ molecule put the oxygen lines in the same place. The symmetric-stretch calculation cannot produce H$_2$ because it never leaves that coordinate. No fragment coincidence was measured.
- A recoil of about 0.5 eV Doppler-shifts a 513 eV electron by up to about ±0.18 eV, comparable to the excess line width. The main text reads the high-energy tail as decay during flight and does not mention Doppler broadening. An H$_2$ channel would recoil the oxygen harder (about ±0.35 eV) and looks too wide for the measured lines — so a Doppler fit would likely *help* the two-atom claim. The unread supplement may already treat this.
- The two weaker lines sit on an imperfectly cancelled molecular Auger background. Intensities carry uncertainties near ±0.10.
- No branching ratio. The channel is a weak shakeup in a narrow window around 550 eV. Liquid-water and upper-atmosphere relevance is speculation the paper itself does not quantify.
- The conclusion’s phrase “near-threshold” is easy to misread: 550 eV is about 10 eV *above* the ionization edge. What sits near a threshold is the energy cost of complete breakup. The “±4.55 eV” on 550.2 eV is the resonance width, not an uncertainty.

## Connections

- A different ultrafast movie of a hole moving inside a molecule: [[electron-hole-migrate-molecule]]
- Clocks and path control on molecules, not this core-hole race: [[ultrafast-chemical-shifts]], [[two-lasers-one-reaction]]
- Confined water is a different question: [[water-double-life-nanoconfinement]]
- Soft x-rays from a correlated atomic source, not a water target: [[correlated-electrons-xray-hhg]]
- Synthesis: [[chemistry-biotech-methods]] (Thread E). Neighbor, not a solid-state emitter: [[ultrafast-optics-and-solid-state-emitters]]

## Open questions

- Does an electron–ion coincidence on the 513.1 eV line show a bare oxygen ion and no OH$^+$?
- Does heavy water weaken the atomic lines, as slower deuterium would?
- Do the lines carry a direction-dependent Doppler width of about ±0.18 eV (two H atoms) rather than ±0.35 eV (H$_2$)?

## Source

- `raw/analyses/2026-11-19_doi-10.1103-c1hm-82p2_water-ultrafast-double-dissociation.md`
