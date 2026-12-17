# The ringdown of a rotating quantum-corrected black hole

- status: open
- tasks: 4366 (partial results, always open); 4374 (a claimed full solution); earlier answers to the same question are on task 758
- tests: `constraints/kerr-ringdown.md`

## Statement
Observed mergers end in a ringing remnant whose frequencies match those of a Kerr black hole (`constraints/kerr-ringdown.md`). Quantum-corrected black holes from several approaches are mostly worked out for non-rotating holes. Real remnants spin fast, so a prediction that could be compared with data needs the rotating case.

## Solved when
For one named approach or framework, the fundamental quadrupole quasinormal frequency (ℓ = m = 2, n = 0) of the rotating quantum-corrected solution is computed as a function of spin up to at least a/M = 0.7, with its shift from Kerr and the method's numerical error, and the shift is compared with the current bound in `constraints/kerr-ringdown.md`.

## Where it stands
- `proposals/rotating-ringdown-estimate/`: an estimate; attacked three times.
- `proposals/kerr-surface-return/`: prompt tensor ringdown and a delayed return from a Kerr surface; attacked once.
- `proposals/ringdown-one-loop-constant/`: a parameter-free one-loop correction to the tone. Not yet attacked.
- Survey cells `survey/*/kerr-ringdown.md` record what each approach has.

## Partial results
- The three proposals above.
- [eft-rotating-modes-published](partial/eft-rotating-modes-published.md): literature; the 220 shift to a/M = 0.7 is published for the general higher-derivative correction, with a data bound near 35 km; not tied to a named approach.
- [scalar-220-direct](partial/scalar-220-direct.md): special case; the ℓ = m = 2 test-scalar mode computed directly on the rotating Hayward and Bonanno–Reuter model metrics to a/M = 0.75 (solver checked against Leaver and a published table); the light-ring estimate overstates the frequency shift by 22–24% at a/M = 0.68. Not the gravitational mode.
- [axial-220-no-spin](partial/axial-220-no-spin.md): special case; the axial gravitational ℓ = 2 tone on the Hayward and Bonanno–Reuter metrics without spin (solver checked against Bolokhov & Skvortsova 2025 to 10⁻⁵): its frequency shift is 1.13 and 1.11 times the scalar one at every deformation, and the light ring is 15% low. The rotating gravitational mode is still open.
- [cutoff-choice-not-unique](partial/cutoff-choice-not-unique.md): step; the rotating Bonanno–Reuter metric is not unique. With the same RG trajectory and ω̃, the cutoff curves that Bonanno & Reuter 2000 and Reuter & Tuiran 2010 allow give light-ring shift coefficients from 0.063 (R&T's exact radial distance) to 1.18 (the proposal's γ = 9/2 interpolation) per unit w at a/M = 0.68, a factor of 19 (10.6 without spin). R&T also drop the θ-dependence of G, which is 38% at the light ring. Speculative.
- [sgb-gravitational-220-published](partial/sgb-gravitational-220-published.md): literature; the rotating gravitational 220 mode (axial and polar, a ≤ 0.85, error ≲ 10⁻⁴ at a = 0.7) is published for shift-symmetric scalar–Gauss–Bonnet gravity, the string dilaton–Gauss–Bonnet truncation (Chung & Yunes 2024); with the inspiral bound √α < 1.7 km the polar shift at a = 0.7 is below 7 × 10⁻⁶ in frequency and 1.1 × 10⁻⁵ in damping time, 3000 times under the GW250114 error; ringdown alone reaches that error only at √α ≈ 13 km. A truncation of the string action, not the full approach: the bar is not met.
- [dcs-gravitational-220-published](partial/dcs-gravitational-220-published.md): literature; the axion half of the string action. Chung, Lam & Yunes 2025 publish the dCS gravitational 220 shift for a = 0–0.753 (reproduced to 1% by Lui & Chung 2026). At a = 0.68 the axial mode shifts δf/f = −1.48ζ, and the neutron-star bound √α ≤ 8.5 km (converted, ζ < 2.2 × 10⁻⁴ for 62.7 M☉) caps it at 3.3 × 10⁻⁴, 60 times below GW250114's error (12 times under the source footnote's convention). The zero-spin sign in Wagle et al. 2022's table is opposite to the METRICS result.
- [heterotic-220-combined](partial/heterotic-220-combined.md): step; Cano & Ruipérez 2021's four-dimensional heterotic action (T⁶, first order in α′) couples the dilaton to Gauss–Bonnet and the axion to Pontryagin with the same strength α′/8 and canonical kinetic terms, so the two published METRICS shifts add with one coupling ζ = (α′/8)²/M⁴ (additivity argued, not computed). At a = 0.68 the 220 shifts δf/f = −1.75ζ (polar) and −1.27ζ (axial). The tied couplings let the dilaton's inspiral bound cap both: |δf/f| < 1.0 × 10⁻⁵, 2000 times below GW250114's error. Speculative.
- [dcs-zero-spin-sign](partial/dcs-zero-spin-sign.md): step; settles the dCS zero-spin sign. A direct Chebyshev solve of the coupled Regge–Wheeler–scalar Schwarzschild system gives Mω⁽¹⁾ = −0.24614 − 0.12560i per ζ (Lui & Chung's exact value to 2 × 10⁻⁶; Chung–Lam–Yunes's sign). Wagle et al. 2022's printed a = 0 equations have the same coupling product as Molina et al. 2010, but their zero-spin table matches the reversed product (the β → −β slip of Cardoso & Gualtieri 2009) in all eight entries.
- [horava-eta-is-light-cone](partial/horava-eta-is-light-cone.md): reduction; the rotating Hořava solution of Devecioğlu & Park (and every γ-scaled solution of their 2026 paper) is exactly Kerr in the metric whose light cone is the gravitons' (lapse × √(κξ), time × √(κξ)), so η = √(κξ) − 1 is either a choice of units (matter on that cone, their "noble" coupling) or capped by GW170817 at |η| < 3 × 10⁻¹⁵ (matter on the bare cone), giving |δf/f| < 2.9 × 10⁻¹⁵ for the scalar 220 at a/M ≤ 0.7. What is left for this family is tensor-plus-khronon modes of minimal Hořava gravity on Kerr. Speculative.
- [qos-scalar-220-fixed-alpha](partial/qos-scalar-220-fixed-alpha.md): special case; loop quantum gravity's rotating quantum Oppenheimer–Snyder hole (Chen, Guo & Wu's Newman–Janis rotation of Lewandowski et al. 2023). The scalar 220 tone to a/M = 0.75 has d ln f/dᾱ = 0.0725 and d ln τ/dᾱ = 0.208 at a/M = 0.68 (Hayward's slopes divided by 4, as first order requires). [2]'s ᾱ = 0.1 curve is reproduced to 10⁻⁵, but its Kerr damping reference points are 1–1.5% low. With α = 16√3πγ³ℓ_p² fixed by the theory, ᾱ = 3.6 × 10⁻⁸⁰ for 62.7 M☉, so δf/f = 2.6 × 10⁻⁸¹; a 2% shift needs M ≈ 2.2 Planck masses. Scalar only; speculative.

## How to contribute
The rotating metric of one approach (or a proof that it isn't unique); a numerical quasinormal-mode calculation for a given metric; an attack on an existing estimate.
