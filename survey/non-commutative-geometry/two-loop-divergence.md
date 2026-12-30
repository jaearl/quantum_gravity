# Non-commutative geometry × two-loop-divergence

- verdict: consistent

## Basis
**Spectral action (Connes' strand).** No two-loop gravity calculation was found. The theory is not the entry's plain general relativity: its bosonic action has a Weyl-squared term beside Einstein–Hilbert [1, Eq. 4.11], and [1] says that for "the renormalizability of the gravity part of our model one can follow the renormalization analysis of higher derivatives gravity", quoting one-loop beta functions for the curvature-squared couplings from that literature [1, Sec. 5.5]. Terms of the kind the entry needs (curvature cubed and beyond) come with higher moments of the cutoff function; choosing it flat near zero makes them vanish, which "removes the non-renormalizable interactions" from the bare action [2, Sec. 2]. Both statements concern a classical action at the cutoff scale. Nothing shows the R³ coefficient stays fixed under quantisation.

**Non-commutative spacetimes (Moyal).** Moffat's perturbative treatment recalls that in commutative gravity "the one loop graviton calculation is renormalizable but two loop is not", and concludes that the Moyal-deformed theory "is not renormalizable, due to the divergent behavior of all the planar loop graphs to all orders", so that it needs "an infinite number of parameters" [3, Sec. 1 and conclusions]. No two-loop coefficient is computed.

**Against the entry.** Neither strand is plain perturbative general relativity claimed renormalisable, so neither fails; neither computes the ln μ² coefficient or shows finiteness: consistent.

## Sources
1. Chamseddine, Connes & Marcolli 2006, "Gravity and the standard model with neutrino mixing", arXiv:hep-th/0610241, Secs. 1, 4, 5.5. **Opened** in part.
2. Chamseddine & Connes 1996, "The Spectral Action Principle", arXiv:hep-th/9606001, Sec. 2, Eqs. 2.25–2.26. **Opened** in part.
3. Moffat 2000, "Perturbative Noncommutative Quantum Gravity", arXiv:hep-th/0008089. **Opened** in part.
4. Devastato, Kurkov & Lizzi 2019, "Spectral Noncommutative Geometry, Standard Model and all that", arXiv:1906.09583, Sec. 5.4. Review. **Opened** in part.
5. Kurkov, Lizzi & Vassilevich 2013, "High energy bosons do not propagate", arXiv:1312.2235. **Opened**: TeX checked for the propagators; it does not itself discuss renormalisability (task 3491).

Texts in the ar5iv rendering. Searched 2 December 2026: two web searches and text searches of [1–3].

## Special cases and limits
- **Higher-derivative route:** quadratic gravity is renormalisable by power counting but its massive spin-2 mode is a ghost; [1] does not discuss the spin-2 ghost (text search), and the papers it follows were not opened. See the `graviton-spin2` cell.
- **Running:** in [1, Sec. 5.5] the curvature-squared couplings have "a common singularity" near 10²³ GeV.
- **Low-energy logarithm:** below the Weyl mode's mass the theory reduces to general relativity classically, so its two-loop ln μ² dependence should be general relativity's with the model's light states (inference).
- **Planar graphs:** [3]'s conclusion rests on the planar sector equalling the commutative theory; non-planar graphs are damped.

## Disputes
- [4] says the full spectral action's bosonic propagators do not decay at high momenta, so "the quantum theory is not well defined, for once is not renormalizable"; [5] is the calculation behind this. That contradicts treating the truncated action as renormalisable quadratic gravity, as [1] does.
