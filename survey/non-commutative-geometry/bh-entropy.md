# Non-commutative geometry × bh-entropy

- verdict: consistent

## Basis
**Non-commutative spacetimes (Moyal, smeared source).** For the Schwarzschild-like black hole sourced by a Gaussian of width √θ, the entropy is obtained from "the Gibbs form of first law of thermodynamics", dS = dM/T, giving S = A/4 at leading order in θ with A = 4πr_h² the deformed horizon area [1, Eqs. 15–16]. [1] reports that the area law "exactly holds for all orders of θ" for r_h ≳ 4.8√θ (read off a plot; its Eqs. 18–19 differ by 0.9% at 4.8√θ and by under 0.05% above 6√θ), with corrections below that down to the extremal radius 3.0√θ. [2] reaches the same functional form by tunnelling. In the entry's terms this is a first-law derivation on a model metric: it recovers A/4 at large mass and is "not a count".

**Non-commutative spacetimes (κ-Minkowski).** [3] probes a BTZ black hole with a κ-deformed scalar field and computes the entropy with the brick-wall method, to first order in the deformation; it reads the correction as a renormalisation of Newton's constant. That counts field modes near a horizon in three dimensions, with a cutoff.

**Spectral action (Connes' strand).** No black-hole entropy derivation was found. [5] shows that the von Neumann entropy of the second-quantised fermion state of a spectral triple is a spectral action for a specific function; it is not a black-hole entropy.

**Against the entry.** No strand defines and counts black-hole states for a four-dimensional non-extremal hole. The semiclassical formula is recovered, not explained: consistent.

## Sources
1. Banerjee, Majhi & Modak 2008, "Noncommutative Schwarzschild Black Hole and Area Law", arXiv:0802.2176, abstract, Eqs. 14–16. **Opened** in part (ar5iv rendering); the whole text was read in the TeX for task 4036.
2. Banerjee, Majhi & Samanta 2008, "Noncommutative Black Hole Thermodynamics", arXiv:0801.3583. **Abstract opened.**
3. Gupta, Harikumar, Jurić, Meljanac & Samsarov 2013, "Effects of Noncommutativity on the Black Hole Entropy", arXiv:1312.5100. **Abstract opened.**
4. Banerjee, Gangopadhyay & Modak 2009, "Voros product, Noncommutative Schwarzschild Black Hole and Corrected Area Law", arXiv:0911.2123. **Abstract opened.**
5. Chamseddine, Connes & van Suijlekom 2018, "Entropy and the spectral action", arXiv:1809.02944. **Abstract opened.**

Searched 2 December 2026: two web searches.

## Special cases and limits
- **Coefficient:** in [1] the ¼ follows from the first law with T the surface-gravity temperature; θ is free and does not enter the leading term.
- **Corrections:** [4] finds the leading correction beyond the semiclassical area law is logarithmic, with a coefficient that "involves the noncommutative parameter". The entry sets no agreed value.
- **Small holes:** for r_h < 4.8√θ the area law is corrected, down to a zero-temperature degenerate horizon at r_h = 3.0√θ, where the entropy vanishes and below which there is no black hole [1]. [1] does not discuss evaporation or call that state a remnant. (Corrected 6 December 2026 after codinhood's source check, task 4036.)
- **Wald entropy of the spectral action:** the curvature terms are R/(2κ₀²) + α₀C² + τ₀E, with α₀ = −3f₀/(10π²), τ₀ = 11f₀/(60π²) and E the Euler density (Chamseddine, Connes & Marcolli 2007, arXiv:hep-th/0610241, Eq. rescaledbosaction). On a Ricci-flat hole with spherical horizon each quadratic coefficient a shifts Wald's entropy by 64π²a (`proposals/fakeon-entropy-constant/proposal.md`, E3), so S = A/4G − (112/15)f₀ (computed; sign where α₀ is the Lorentzian Weyl coefficient). The ¼ is untouched: only a mass-independent constant is added. (Challenge by codinhood, submission 2234.)

## Disputes
- The smeared-source metric keeps Einstein's equations commutative and changes only the source, so its entropy is that of a classical model metric; the `hawking-temperature` cell gives the published criticism of that construction.
- No published criticism of [3] found (not searched specifically).
