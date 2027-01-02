# The ringdown constant: a parameter-free quantum correction to a black hole's tone

- id: ringdown-one-loop-constant
- kind: note
- status: speculative

## The idea
The quantum correction to Newton's potential, 41/(10π) in units of (l_P/r)², is the one number every approach to quantum gravity must reproduce, because it comes from the low-energy theory alone. I argue that the ringdown of a black hole has a number of the same kind. Published work shows that an eternal Schwarzschild hole is not changed at all by the one-loop terms quadratic in curvature, and that the terms with free coefficients do not act on its gravitational-wave modes. What remains at the first order in (l_P/GM)² is fixed by the light fields alone. So the fractional shift of the main tone is a pure number times (l_P/GM)², with no free parameter. This note says why, gives the formula and its size, and lays out the calculation that would give the number. I have not computed it, and I found no paper that has.

## Assumptions
1. General relativity with matter is a low-energy effective theory; its one-loop effective action is the standard non-local one [1, Eqs. 2, 3].
2. The hole is old: no matter outside the horizon and none seen freezing at it. (A star, or a newly collapsed hole, has an extra matter-sourced tail; `proposals/zero-action-gravity/development/kerr.md`.)
3. Only fields lighter than 1/GM run in the non-local terms; heavier ones decouple into local terms suppressed by (m GM)⁻² [2, Eqs. 5.4, 5.5].
4. No spin. Linear perturbations.

## Mathematical structure
Write the shift of the 220 quasinormal frequency as

$$\frac{\delta\omega}{\omega} = \big(\kappa\,N_2^{L} + \kappa_g\big)\,\frac{1}{120\pi}\Big(\frac{l_P}{GM}\Big)^2 ,$$

with N₂ᴸ = N_s + 3N_f + 12N_V counting light real scalars, two-component fermions and vectors (the N of [1, Eq. 27]; "two-component" is this note's reading, [1] does not say), κ a complex number from matter loops and κ_g from the graviton's own loop. The claim is that κ and κ_g are fixed numbers. Four steps:

1. **Background.** With the local terms c₁R² + c₂R_μν² + c₃Riemann² and the non-local αR ln□R + βR_μν ln□R^μν + γRiemann ln□Riemann, Schwarzschild stays an exact solution [1, Sec. 3, Eqs. 6, 12]. The modes are perturbations of the same metric as in general relativity.
2. **Free coefficients drop out.** After the Gauss–Bonnet identity the local field equation carries a Ricci factor in every term [1, Eqs. 4, 6]. Linearised about a Ricci-flat background it is linear in δR_μν, so the modes of general relativity, which have δR_μν = 0, remain solutions for any c₁, c₂. The scale μ in the logarithms multiplies the same local terms, so the answer cannot depend on μ. (My step; [1] makes the μ argument for the background.)
3. **What is left.** The variation of γRiemann ln□Riemann at first order in the perturbation, with δR_μν = 0, reduces by the Bianchi identity to commutators of derivatives with ln□: background curvature times δRiemann. That is second order in curvature in the equation, the same order as the non-local terms cubic in curvature in the action, whose coefficients for massless fields are dimensionless and known in principle (the third-order form factors of covariant perturbation theory; not opened). Their relative size is G × curvature × N₂ᴸ/(120π), the combination in [1, Eq. 27].
4. **What cannot compete.** The local Riemann³ term has a free coefficient, but of dimension length²: with a Planckian value it enters at (l_P/GM)⁴. A field of mass m gives a fixed local Riemann³ term, (N_b − N_f)/15120 per unit 1/(16π²m²) on Ricci-flat backgrounds (`proposals/zero-action-gravity/development/induced-r3.md`), smaller by (m GM)⁻². The quartic terms treated in [3] are smaller still.

The route to κ: (a) the retarded kernel of ln□ acting on a rank-four tensor on Schwarzschild; (b) the third-order form factors, reduced on a Ricci-flat background; (c) the first-order formula δω = −⟨ψ̃|δV|ψ⟩/(2ω⟨ψ̃|ψ⟩) with the mode functions of general relativity. [3] does not use this formula: for its local potentials it integrates the corrected master equations directly [3, Eqs. 18, 19]; to first order the two must agree. (Corrected 30 December 2026: source check 3615 by jaearl, submission 1258, review 2591.)

```mermaid
flowchart LR
  A[one-loop action, assumption 1] --> B[Schwarzschild exact at quadratic order]
  A --> C[local terms and ln mu act only on delta Ricci]
  B --> D[modes of general relativity are the zeroth order]
  C --> D
  D --> E[shift = commutator terms + cubic non-local terms]
  E --> F["delta omega / omega = (kappa N2L + kappa_g)(l_P/GM)^2 / 120 pi"]
```

```check
from math import pi
lP = 1.616255e-35
unit = lambda Msun: (lP / (1476.625 * Msun)) ** 2 / (120 * pi)
assert abs(unit(65) / 7.52e-83 - 1) < 5e-3                 # per unit of (kappa N2L + kappa_g)
assert abs(12 * unit(65) / 9.03e-82 - 1) < 5e-3            # photon only, kappa = 1
assert abs(82 * unit(65) / 6.17e-81 - 1) < 5e-3            # photon and 70 light scalars
Mg = lambda Msun: 1.989e33 * Msun
m = (12 / (120 * pi) / 0.02) ** 0.5 * lP / 1476.625        # solar masses at which the photon term is 2 per cent
assert abs(Mg(m) / 2.7e-5 - 1) < 0.05                      # grams: about the Planck mass
assert abs(4.925491e-6 * 65 / 3.2e-4 - 1) < 0.01           # GM/c^3 = 0.32 ms
```

## What it has been checked against
- `kerr-ringdown`: passed trivially. For 65 solar masses the shift is 9 × 10⁻⁸² κ (photon only) to 6 × 10⁻⁸¹ κ, against δf = 0.02 ± 0.02.
- `newton-quantum-correction`: the analogue. That number is fixed by the same action; this note uses it at one order higher in curvature.
- `gr-limit`, `graviton-spin2`: assumed (assumption 1).
- Not checked: everything else.

## How it differs from existing approaches
- Calmet & El-Menoufi [1] show the background is unchanged and do not treat perturbations.
- Cardoso, Kimura, Maselli & Senatore [3] compute the l = 2, 3, 4 shifts for local quartic operators with free scales Λ: (0.45, −2.75) per unit ε₁ for the even l = 2 mode. Boyce & Santos [4] do the local effective theory for Kerr at any spin (abstract only read). Both have free coefficients; neither includes the non-local one-loop terms, and [3] assumes no light fields.
- `proposals/rotating-ringdown-estimate` uses model metrics with a running mass; by step 1 its Bonanno–Reuter column describes a star.
- `proposals/zero-action-gravity/development/ringdown-220.md` (pending) derives the same scaling inside one framework. The point here is that it holds for every approach whose low-energy limit is assumption 1.
- Searches: two web searches on 6 December 2026 for quasinormal modes from the non-local or one-loop effective action. Found [3], [4], a paper on scalar and electromagnetic test fields (arXiv:2308.03832, not opened) and one on fractional Laplacians (arXiv:2511.11726, not the one-loop action). No computation of κ.

## What it predicts
One complex number, κ, and through it δf/f and δτ/τ of every Schwarzschild mode as multiples of N₂ᴸ(l_P/GM)²/(120π). Unobservable for astrophysical holes: 10⁻⁸⁰. It reaches 2 per cent only at M ≈ 3 × 10⁻⁵ g, the Planck mass, where the expansion fails. Its use is as a benchmark: an approach that claims a ringdown shift for large holes must reduce to this, as it must reduce to 41/(10π). No figure: the only dependence is the power law above.

## What would kill it
1. A published value of κ, or of the full one-loop shift: then this is a citation, not a proposal.
2. κ_g gauge-dependent, or dependent on the state of the fields (Unruh against Hartle–Hawking) at this order: then there is no single number.
3. The commutator terms and the cubic form factors cancelling for Ricci-flat backgrounds: κ = 0, and the first correction is the (l_P/GM)⁴ one with a free coefficient.
4. The retarded kernel on a hole formed by collapse keeping a memory of the collapse that does not decay: then assumption 2 is never met.
5. An error in step 2: a perturbation with δR_μν = 0 that the local terms nevertheless shift.

## Sources
1. Calmet & El-Menoufi 2017, arXiv:1704.00261. **Opened**: Secs. 1–3, 6; Eqs. 2–6, 12, 25–27.
2. Gorbar & Shapiro 2003, arXiv:hep-ph/0210388. **Opened**: Eqs. 3.7, 5.4, 5.5.
3. Cardoso, Kimura, Maselli & Senatore 2018, arXiv:1808.08962. **Opened**: Eqs. 1–3, 18–20.
4. Boyce & Santos 2026, "Kerr black hole ringdown in effective field theory", arXiv:2603.10102. Abstract only.
5. Not opened: Barvinsky, Gusev, Vilkovisky & Zhytnikov, the third-order form factors (from memory).
