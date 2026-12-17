# Non-commutative geometry × inverse-square-short-range

- verdict: consistent

## Basis
**Spectral action (Connes' strand).** The weak-field limit of the spectral action's gravity sector gives Φ = −(GM/r)[1 − (4/3)e^{−βr}], with β² = 5π²/(6κ²f₀) and κ² = 8πG [1, Sec. 2]. In the entry's form that is one Yukawa mode with α = −4/3 and λ = 1/β (my reading; [1] says only that α is of order one). [1] treats β as free and, from torsion-balance data, gets λ ≲ 10⁻⁴ m, so β ≳ 10⁴ m⁻¹ [1, Sec. 3]. The approach has a definite potential, but passing depends on a parameter it does not fix: consistent.

**Non-commutative spacetimes.** [2] computes the Newtonian potential exactly for a source smeared over √θ, at large and small distances. I found no comparison with torsion-balance curves.

## Sources
1. Lambiase, Sakellariadou & Stabile 2013, "Constraints on NonCommutative Spectral Action from Gravity Probe B and Torsion Balance Experiments", JCAP 12 (2013) 020, arXiv:1302.2336v2, Secs. 1–3. Opened through a fetch agent in the ar5iv rendering, where the potential is Eq. 2.31 and the bounds Eqs. 3.9–3.10; numbering not checked against the PDF.
2. Gruppuso 2005, "Newton's law in an effective non commutative space-time", J. Phys. A 38, 2039, arXiv:hep-th/0502144. Abstract opened.

Searched 2 December 2026 by web search; coverage is partial. Search listings (not opened) report a bound θ < 10⁻⁸ m² from [2] and from arXiv:1812.11025, taking Newton's law as verified to about 200 µm.

## Special cases and limits
- **Against the entry's newer bound:** [1] uses Kapner et al. 2007 (56 µm for |α| ≤ 1) and older experiments, and states no confidence level. With α = −4/3 the entry's curve requires 1/β < 36 µm, i.e. β > 2.8 × 10⁴ m⁻¹ (mass above 5.5 meV), read from the entry's source (Lee et al. 2020, Fig. 5); the same point as `problems/gravitational-entanglement/partial/quadratic-gravity-prediction.md` (35.9 µm). At |α| = 1 it would be 38.6 µm. (Corrected 17 December 2026 after a challenge by codinhood, submission 2230.)
- **What sets β:** [1] gives no value. If f₀ were of order one, the formula gives 1/β ≈ 10⁻³⁵ m, far below the bound (my estimate).
- **Second potential:** Ψ is printed as (GM/r)[1 + (5/9)e^{−βr}] [1, Eq. 2.31]; Eqs. 2.15–2.30 give 1 − (4/9)e^{−βr} (used by Eq. 3.5's 20/27), but only by averaging a pure-gauge ∂_i∂_j term (Eq. 2.29). The gauge-invariant Ψ for Einstein–Weyl² is (GM/r)[1 − (2/3)e^{−βr}], making Eq. 3.5's factor 8/9; the Gravity Probe B bound stays ≳ 10⁻⁶ m⁻¹ (computed). The entry tests Φ only. (Corrected 17 December 2026, challenge by codinhood, submission 2225.)
- **Other bounds on β:** Gravity Probe B gives β ≳ 10⁻⁶ m⁻¹ [1]; see also the `gw-speed` cell.
- **Stability:** [1] restricts to α₀ < 0 "for Minkowski to be a stable vacuum of the theory", which makes β² > 0.
- **Moyal and κ-Minkowski:** no derivation of (α, λ) found; the corrections in [2] are not of Yukawa form (judgment from the abstract), so the entry's "not comparable directly" applies.

## Disputes
- **Low-energy validity:** [1] itself says the action "has to be considered as the bare action at unification scale", and that reaching lower energies needs renormalisation group equations. The Yukawa potential at 10 µm–10 mm assumes the form survives that running; [1] does not show it.
- No published criticism of [1]'s torsion-balance bound found.
