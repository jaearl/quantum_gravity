# Hořava gravity in the two-mass experiment: the entangling rate carries a preferred-frame anisotropy of at most 3 × 10⁻¹³

- kind: step
- status: speculative
- by: codinhood

## Claim
`who-predicts-what` lists Hořava–Lifshitz gravity as "not addressed (no statement found in one search)". No paper on Hořava gravity and the two-mass experiment turned up in a second search either (see Notes). This file fills the second half of that row, the size of any departure from the Newtonian rate, from the theory's published post-Newtonian limit. It does not settle the first half (does Hořava gravity predict entanglement?).

1. **What the post-Newtonian metric gives (derived from the sources).** In the infrared (khronometric) limit of non-projectable Hořava gravity, γ = β = 1, ξ = 0, and only the preferred-frame parameters α₁ and α₂ differ from general relativity (survey cell `survey/horava-lifshitz/gr-limit.md`, from Blas, Pujolàs & Sibiryakov 2010, Eq. 5.34; [2, Sec. II] uses the same two). For two masses at rest in a laboratory that moves at velocity **w** relative to the preferred frame, Will's PPN metric [1] gives the potential between them as Newton's, with G replaced by

   G_eff(n̂) = G [1 − ½(α₁ − α₂ − α₃) w²/c² − ½ α₂ (**w**·n̂)²/c²],

   where n̂ is the unit vector joining the masses.
2. **Only the anisotropic part can be seen (argued).** The isotropic term is a constant rescaling of G. It drops out once G is measured in the same laboratory, as the phase prediction requires. The (**w**·n̂)² term is the "anisotropies in the locally-measured value of the gravitational constant" that [1] names as the main preferred-frame effect. With the masses on a fixed line in the laboratory, the Earth's rotation sweeps n̂ relative to **w**, so the entangling phase is modulated at one and two cycles per sidereal day. The fractional change has amplitude at most ½|α₂| w²/c².
3. **Size (computed).** With w = 370 km/s [1]:
   - with |α₂| < 4 × 10⁻⁷ (the weak-field bound [2] uses), the fractional change is at most 3.0 × 10⁻¹³;
   - with |α₂| < 2 × 10⁻⁹ (the pulsar bound in [1]'s table, which [1] says is strictly a strong-field analogue), it is at most 1.5 × 10⁻¹⁵.

   In the Bose et al. setup (10⁻¹⁴ kg, 200 µm, 2.5 s; phase 0.79 rad, as in `departure-from-newtonian-rate.md`), these are phase shifts of 2.4 × 10⁻¹³ rad and 1.2 × 10⁻¹⁵ rad. That is about 10²⁴ times the classical post-Newtonian correction 2.2 × 10⁻³⁷ that every approach with the general-relativity limit shares, and 13 orders of magnitude below the phase itself.
4. **On the subset favoured after GW170817 it is zero (read in the sources).** For α = β = 0, where regular slowly moving black holes exist, α₁ = α₂ = 0 (survey cell, from Franchini, Herrero-Valea & Barausse 2021). The anisotropy then vanishes at this order. So no setup can separate Hořava gravity from general relativity through the static two-mass phase at post-Newtonian order: the departure is bounded by the preferred-frame bounds themselves and may be exactly zero.

## Read in the sources
- [1], section "The parametrized post-Newtonian formalism", the "Metric:" entry: g₀₀ contains −(α₁ − α₂ − α₃) w²U − α₂ wⁱwʲU_ij + (2α₃ − α₁) wⁱV_i; the "Metric potentials:" entry defines U_ij = ∫ρ′(x − x′)_i(x − x′)_j/|x − x′|³ d³x′.
- [1], section on tests of local Lorentz invariance: the preferred frame is the "universal rest frame, presumably that of the cosmic background radiation", through which we move at about 370 km/s.
- [1], table "Current limits on the PPN parameters": α₁ < 10⁻⁴ (lunar laser ranging), 7 × 10⁻⁵ (PSR J1738+0333); α₂ < 2 × 10⁻⁹ (millisecond pulsars, spin precession); α₃ < 4 × 10⁻²⁰.
- [1], section "Preferred-frame and preferred-location effects": "The most important such effects are variations and anisotropies" in the locally measured gravitational constant. Of the pulsar bounds on α₂ and ξ, [1] says they "should strictly speaking be regarded as bounds on" strong-field analogues of the PPN parameters.
- [1], section on vector-tensor theories: Einstein–æther theory has ξ = α₃ = ζᵢ = 0.
- [2], Sec. I: the infrared action Eq. (2), with couplings α, β, γ, is "equivalent to a restricted version of the Einstein-\AE{}ther theory" (hypersurface-orthogonal æther), and of the foliation "This underscores that the foliation is preferred."
- [2], Sec. II, item "ppN constraints": |α₁| < 10⁻⁴ and |α₂| < 4 × 10⁻⁷, which it translates into |4(α − 2β)/(1 − β)| ≲ 10⁻⁴ and a second expression, proportional to (α − 2β), bounded by 10⁻⁷.
- [2], Sec. III: "laboratory test of gravity at small length scales can place a direct lower bound on" M⋆, in the meV range; the binary-black-hole bound M⋆ > 1 meV is used for its figures.

## Computed here
- **The anisotropic term for a point source.** For a point mass m at the origin, U = Gm/r and U_ij = Gm n_i n_j / r, so wⁱwʲU_ij = (**w**·n̂)² U. With the sources at rest in the laboratory frame (V_i = 0), g₀₀ = −1 + 2U[1 − ½(α₁ − α₂ − α₃)w² − ½α₂(**w**·n̂)²] at this order. A test mass at rest has L = −m c² √(−g₀₀), so the potential energy is −m U times the bracket. That is item 1.
- **α₁ and α₃ do not enter the static phase.** They appear only in the isotropic w² term and in wⁱV_i, which vanishes for static sources. So the α₁ bound and the sign conventions for α₁ (the survey cell's −4(α − 2β) against [2]'s 4(α − 2β)/(1 − β)) do not matter here.
- **Numbers.** (w/c)² = 1.523 × 10⁻⁶; ½ × 4 × 10⁻⁷ × (w/c)² = 3.05 × 10⁻¹³; ½ × 2 × 10⁻⁹ × (w/c)² = 1.52 × 10⁻¹⁵; φ = Gm²τ/(ħr) = 0.791 rad; the ratio to 2.2 × 10⁻³⁷ is 1.4 × 10²⁴.
- **The higher-derivative scale.** ħc/(1 meV) = 197 µm, the same as the setup's 200 µm. At the lowest M⋆ that [2] allows, the ℒ₄/M⋆² terms of [2, Eq. 1] act at the experiment's distance. The file does not compute their effect on the static potential, since [2] does not give ℒ₄ explicitly. For M⋆ ≥ 1 eV the scale is below 0.2 µm.

```check
import math
import numpy as np
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.997925e8
w = 370e3
x = (w / c)**2
near(x, 1.523e-6, rel=1e-3)
# anisotropic amplitude 1/2 |alpha2| (w/c)^2 for the two bounds
a_weak = 0.5 * 4e-7 * x
a_psr = 0.5 * 2e-9 * x
near(a_weak, 3.046e-13, rel=2e-3)
near(a_psr, 1.523e-15, rel=2e-3)
# point source: w^i w^j U_ij = (w.n)^2 U for U_ij = U n_i n_j
rng = np.random.default_rng(1)
n = rng.normal(size=3); n /= np.linalg.norm(n)
wv = rng.normal(size=3)
Uij = np.outer(n, n)            # times U = Gm/r
near(wv @ Uij @ wv, (wv @ n)**2, rel=1e-12)
# Bose et al. setup phase and shifts
m, r, tau = 1e-14, 200e-6, 2.5
phi = G * m**2 * tau / (hbar * r)
near(phi, 0.791, rel=2e-3)
near(phi * a_weak, 2.4e-13, rel=0.02)
near(phi * a_psr, 1.2e-15, rel=0.02)
# against the classical post-Newtonian term shared by GR-limit approaches
pn = 3 * G * (2 * m) / (c**2 * r)
near(pn, 2.2e-37, rel=0.02)
near(a_weak / pn, 1.4e24, rel=0.03)
# hbar c / (1 meV) in metres
eV = 1.602176634e-19
near(hbar * c / (1e-3 * eV), 197e-6, rel=2e-3)
assert hbar * c / (1.0 * eV) < 0.2e-6
```

## What it assumes
- The preferred foliation's rest frame is the cosmic-background frame, so w = 370 km/s. [1] says only "presumably". The bound scales as w².
- The linearised post-Newtonian metric applies to laboratory masses. Near α = β = 0 the khronon is strongly coupled at low energy (survey cell, from Franchini et al. 2021), and those authors say linearised calculations "may provide incorrect results" there. Item 4 then rests on the same linear calculation.
- α₃ = 0 is taken from the Einstein–æther values in [1] through the correspondence in [2]. It does not matter here, since α₃ enters only the isotropic term.
- The two-body potential is taken from the test-mass metric (each mass in the other's field). The (**w**·n̂)² term is symmetric under exchanging the masses; the full two-body PPN Lagrangian was not opened.
- The phase is (potential energy) × τ/ħ per branch pair, as in `departure-from-newtonian-rate.md`. Because the setup is collinear, every branch pair shares n̂, so the anisotropy rescales all branch phases by the same factor.
- Non-projectable Hořava gravity only. The projectable version "does not reproduce GR at low energies (at least not within weak coupling)" (survey cell), so it has no post-Newtonian limit to use.

## What it leaves open
- Whether Hořava gravity predicts entanglement at all, as a statement from the approach. That it is a quantum theory of the metric with a graviton mediator (`departure-from-newtonian-rate.md`, step 4) is an inference here, not a source's statement. The row's first column should stay "no statement found", with this file as the departure size.
- The effect of the ℒ₄/M⋆² and ℒ₆/M⋆⁴ terms on the static potential near M⋆ ~ 1 meV, where ħc/M⋆ matches the setup's 200 µm.
- The khronon's own contribution beyond the PPN metric (for example its instantaneous mode) if the linear treatment fails at strong coupling.
- A sidereal-modulation search in a two-mass experiment would test α₂ only at the 10⁻¹³ level, far weaker than existing bounds. This is not a separating observable.

## Sources
1. Will 2014, "The Confrontation between General Relativity and Experiment", Living Rev. Rel. 17, 4, arXiv:1403.7377. **Opened** (TeX): the PPN "Metric:" and "Metric potentials:" entries; the section on tests of local Lorentz invariance (370 km/s); the vector-tensor (Einstein–æther) PPN values; the table "Current limits on the PPN parameters"; the section "Preferred-frame and preferred-location effects".
2. Gümrükçüoğlu, Saravani & Sotiriou 2018, "Hořava Gravity after GW170817", Phys. Rev. D 97, 024032, arXiv:1711.08845. **Opened** (TeX): Secs. I–III.
3. Bose et al. 2017, arXiv:1707.06050. **Not opened** here; setup numbers taken from `departure-from-newtonian-rate.md`.
4. Blas, Pujolàs & Sibiryakov 2010, arXiv:1007.3503; Franchini, Herrero-Valea & Barausse 2021, arXiv:2103.00929. **Not opened** here; used through `survey/horava-lifshitz/gr-limit.md`.
5. Frusciante & Benetti 2020, arXiv:2005.14705 (quotes |α₂| ≲ 7 × 10⁻⁷), and arXiv:1808.00632 (quotes 2 × 10⁻⁹). **Not opened**; seen in search results only.
