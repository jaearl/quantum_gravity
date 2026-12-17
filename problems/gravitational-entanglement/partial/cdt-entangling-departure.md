# Causal dynamical triangulations: the entangling-phase departure from the spectral-dimension rescaling

- kind: step
- status: speculative
- by: codinhood

## Claim
This fills the causal-dynamical-triangulation (CDT) row of `who-predicts-what`. It was the last of that table's "no statement found" rows without a departure size.

1. **Prediction of entanglement: no statement found.** CDT has no measured or derived force between two masses (`cdt-two-mass-force` is open; survey cell `inverse-square-short-range`). The paper that fixes CDT's physical length scale names the identification of its coupling with Newton's constant as future work, to be done with matter. One web search this run (CDT with gravitationally induced entanglement) found nothing.
2. **Length scale.** Ambjørn, Görlich, Jurkiewicz & Loll measure G ≈ 0.22 a², i.e. ℓ_P ≈ 0.47 a, so the lattice spacing is a ≈ 2.1 ℓ_P.
3. **Only published CDT potential.** Coumbe reads the short-distance fall of the spectral dimension as a rescaling of distance, r → rΓ₊(r), Γ₊ = √(1 + Aℓ_P²/r²), and puts it into the Newtonian potential. Then V = −(Gm₁m₂/r)[1 − (A/2)ℓ_P²/r² + …]. In the Bose et al. setup the entangling combination (0.314 rad) changes by δ = −(A/2)ℓ_P²F, with F = (136.8 µm)⁻² as in the asymptotic-safety and causal-set rows. The sign is **negative** (weaker phase), because A > 0 is forced by the spectral-dimension fit. That is opposite to the effective-theory +41/(10π) term, which would need A = −2.61.
4. **Sizes.** δ = −6.0 × 10⁻⁶³ at Coumbe's own matched value A = 127/(15π²) = 0.858 (matched to the superseded −127/(30π²)). With A taken from the simulation instead, the fit constant c = 54 diffusion steps and a² = ℓ_P²/0.22 give A ≈ 8 (one step = 0.18 a, Coumbe's step-length constant ζ, my reading of its units) to 245 (one step = a): δ = −5.5 × 10⁻⁶² to −1.7 × 10⁻⁶⁰. A 1% departure needs A = 1.4 × 10⁶⁰. The torsion-balance limit on a 1/r³ term already caps A at 1.0 × 10⁶⁰ (δ ≥ −0.69%), and under Coumbe's identification CDT's measured G puts A at a few hundred at most.

So, if Coumbe's rescaling is taken as CDT's potential, CDT gives the linearised rate to within about 2 × 10⁻⁶⁰ in the Bose et al. setup. Whether it predicts entanglement at all is still "no statement found".

## Read in the sources
- **[1] Ambjørn, Görlich, Jurkiewicz & Loll 2007/2009 (arXiv:0712.2485v2, TeX opened).** The effective action of the three-volume is the minisuperspace action with 1/(24πG) in front (Eq. `n5`), and the lattice normalisation gives G = (a²/k₁)·C₄/(24π g_tt) (Eq. `n7c`, C₄ = √5/96). The measured k₁ ≈ 0.016 "leads to $G\approx 0.22 a^2$, or $\ell_{Pl}\approx 0.47 a$" (end of Sec. "Fluctuations around de Sitter space"). The universes are 17–28 Planck lengths across, with volumes 22,000–173,000 ℓ_P⁴ (Discussion). The Discussion lists as a further step to "include matter in the model and verify directly that $G$ can indeed be interpreted as Newton's constant". The simulations are in Euclidean signature after Wick rotation.
- **[2] Ambjørn, Jurkiewicz & Loll 2005 (arXiv:hep-th/0505113, TeX opened).** σ is a "fictitious diffusion time" (Eq. `ja2`), counted in steps between neighbouring four-simplices. The best fit for σ ∈ [40, 400], at 181,000 simplices, is D_S(σ) = 4.02 − 119/(54 + σ) (Eq. `ja9`), with D_S(∞) = 4.02 ± 0.1 (Eq. `ja10`) and D_S(0) = 1.80 ± 0.25 (Eq. `ja11`). Two other three-parameter forms, a − b e^(−cσ) and a − b/σ^c, fitted less well (footnote to Eq. `ja8`). Integrating gives P(σ) ∼ σ^(−a/2)(1 + c/σ)^(−b/2c) (Eq. `ja8a`).
- **[3] Coumbe 2015, text dated 2017 (arXiv:1512.02519, TeX opened), Sec. 2.1 ("Dimensional reduction and vacuum dispersion") and Sec. 4.1 ("Comparison with leading quantum correction to the gravitational potential").** With a ≈ 4 and b/2c ≈ 1 (from [2], and a = 4.06, b = 135, c = 67 from a later study), P(σ) ≃ 1/(σ² + cσ). Matching this to 1/(Γ₊²σ²) gives Γ₊(σ) = √(1 + c/σ) (Eq. `GammaFuncSig`). Setting σ = r² and c = Aℓ_P² with "$A$ is a numerical constant of order unity" gives Eq. `Gammar`. The paper warns that "identifying $\sigma$ with $r^{2}$ comes with the radical implication that Lorentz invariance is at the very least deformed". A footnote adds that "Since the spectral dimension is defined in Euclidean signature a speed of light cannot be defined". The diffusing particle's path length is σ times ζ, the "average distance between adjacent simplices", with ζ = 0.18 chosen for the comparison in Fig. `SOLdiff`. In Sec. 4.1 the classical potential with r → rΓ₊(r) expands to −(B/2π)Għ/(r²c³) (Eq. `QGcorrection1`, Γ₊ written with Bℓ_P²/π, so A = B/π). Matching to −127/(30π²) "sets $B=127 / (15\pi)$".
- Survey cells `causal-dynamical-triangulations/newton-quantum-correction` and `inverse-square-short-range` already record [3]'s substitution, its fitted B and the sign obstruction to +41/(10π) (B = −8.2 needed). This file adds the size in the entangling phase and the value of A implied by the simulation's own c and G.

## Computed here
1. **Entangling combination.** r ∈ {200, 700, 450, 450} µm with signs {+, +, −, −}: Σ±r⁻¹ = 1984 m⁻¹, phase Gm²τΣ±r⁻¹/ħ = 0.3139 rad (m = 10⁻¹⁴ kg, τ = 2.5 s), F = Σ±r⁻³/Σ±r⁻¹ = 5.341 × 10⁷ m⁻² = (136.8 µm)⁻². These are the same inputs as `as-entangling-departure` and `causal-set-entangling-departure`.
2. **Departure.** V = −(Gm²/r)(1 + Aℓ_P²/r²)^(−1/2) = −(Gm²/r)[1 − (A/2)ℓ_P²/r² + O(ℓ_P⁴/r⁴)], so δ = −(A/2)ℓ_P²F. At A = 1: −6.98 × 10⁻⁶³. At A = 127/(15π²) = 0.8579: −5.98 × 10⁻⁶³.
3. **A from the simulation.** [3] takes σ = r² with r in units of one diffusion step, so c = 54 steps² is a length² of 54 s², with s the step length. With a² = ℓ_P²/0.22 = 4.545 ℓ_P² from [1]: s = a gives A = 54/0.22 = 245.5, δ = −1.71 × 10⁻⁶⁰. s = 0.18 a gives A = 7.95, δ = −5.5 × 10⁻⁶². Here ζ is read as being in units of the time-slice spacing a (t_i = a i in [1]), which is my reading. With c = 67 and s = a: A = 304.5, δ = −2.12 × 10⁻⁶⁰.
4. **Sign.** [2]'s b/c = 2.2 > 0 makes Γ₊ > 1, so the correction weakens the potential. Matching +41/(10π) would need −A/2 = 41/(10π), A = −2.610, δ = +1.82 × 10⁻⁶², the same size as the matched asymptotic-safety value.
5. **What 1% needs.** δ = −1% needs A = 0.02/(ℓ_P²F) = 1.43 × 10⁶⁰, i.e. √A ℓ_P = 19.4 µm. In lattice terms, with c = 54 and s = a, a = 2.6 µm = 1.6 × 10²⁹ ℓ_P. The torsion-balance bound used in `causal-set-entangling-departure` (|β₃| < 1.3 × 10⁻⁴ at r₀ = 1 mm, Adelberger et al. 2007) gives (A/2)ℓ_P²/(1 mm)² < 1.3 × 10⁻⁴, so A < 9.95 × 10⁵⁹ and |δ| ≤ 0.69%. That bound is 57 orders of magnitude above what CDT's measured G allows.
6. **Consistency checks on [1].** √0.22 = 0.469, matching ℓ_P ≈ 0.47 a. The quoted volumes 22,000 and 173,000 ℓ_P⁴ give a four-sphere radius R = (3V₄/8π²)^(1/4) of 5.38 and 9.00 ℓ_P, and πR (pole to pole) is 16.9 and 28.3 ℓ_P, matching "17-28 Planck lengths" (Sec. "Fluctuations around de Sitter space"). Eq. `n7c` with k₁ = 0.016 and G = 0.22 a² implies g_tt = 0.0878 (not printed in [1]).

```check
import math
lP = 1.616255e-35
r = [200e-6, 700e-6, 450e-6, 450e-6]; s = [1, 1, -1, -1]
S1 = sum(si/ri for si, ri in zip(s, r)); S3 = sum(si/ri**3 for si, ri in zip(s, r))
F = S3/S1
near(S1, 1984.13, rel=1e-5); near(F, 5.3408e7, rel=1e-4); near(1/math.sqrt(F), 136.8e-6, rel=1e-3)
near(6.674e-11*1e-28*2.5/1.054571817e-34*S1, 0.3139, rel=1e-3)
# [1]: G = 0.22 a^2 <-> l_P = 0.47 a; sizes pi R from V4 = 8 pi^2 R^4 / 3
near(math.sqrt(0.22), 0.47, rel=0.005)
near(math.pi*(3*22000/(8*math.pi**2))**0.25, 17, rel=0.01)
near(math.pi*(3*173000/(8*math.pi**2))**0.25, 28, rel=0.015)
near((math.sqrt(5)/96)/(24*math.pi*0.22*0.016), 0.0878, rel=1e-3)
# departure delta = -(A/2) lP^2 F from V = -(G m^2/r)/sqrt(1 + A lP^2/r^2)
d = lambda A: -(A/2)*lP**2*F
near(d(1), -6.976e-63, rel=1e-3)
near(d(127/(15*math.pi**2)), -5.984e-63, rel=1e-3)
near(d(54/0.22), -1.712e-60, rel=1e-3)
near(d(54*0.18**2/0.22), -5.55e-62, rel=1e-2)
near(d(67/0.22), -2.124e-60, rel=1e-3)
# series check of the expansion at a large test A (so the term is visible in floats)
At = 1e60
ex = sum(si/(ri*math.sqrt(1 + At*lP**2/ri**2)) for si, ri in zip(s, r))/S1 - 1
near(ex, d(At), rel=0.02)
# sign: b/c > 0 in [2], so Gamma > 1 and delta < 0; matching +41/(10 pi) needs A < 0
assert 119/54 > 0 and d(54/0.22) < 0
near(-2*41/(10*math.pi), -2.610, rel=1e-3); near(d(-2*41/(10*math.pi)), 1.821e-62, rel=1e-3)
# 1% and the torsion-balance cap
near(0.02/(lP**2*F), 1.434e60, rel=1e-3); near(math.sqrt(0.02/(lP**2*F))*lP, 19.35e-6, rel=1e-3)
Amax = 2*1.3e-4*(1e-3)**2/lP**2
near(Amax, 9.953e59, rel=1e-3); near(d(Amax), -6.943e-3, rel=1e-3)
near(math.sqrt(0.02/(54*F)), 2.633e-6, rel=1e-3)
```

## What it assumes
- **Coumbe's rescaling is CDT's potential (assumed).** [3] substitutes r → rΓ₊(r) into the classical potential. It does not compute the interaction of two masses in CDT. The return probability is a Euclidean diffusion quantity, and [3] itself says that identifying σ with r² deforms Lorentz invariance.
- **Extrapolating the fit (assumed).** [2]'s fit covers σ = 40–400 steps, a few lattice spacings. The entangling phase is set near 10³⁰ ℓ_P. The 1/σ tail is the best of three tried forms. An exponential tail (a − b e^(−cσ), also tried) would give a departure of zero at 100 µm. A power b/σ^p with p ≠ 1 would change the r-dependence.
- **Step length (my reading).** A depends on the length of one diffusion step in units of a. The two values used (a and 0.18 a) bracket it only under my reading of ζ's units.
- **Low-energy limit.** The departure is taken relative to the linearised Newtonian phase, assuming CDT's large-scale limit is general relativity with this G. [1] and the `gr-limit` cell show this only for the three-volume's dynamics.

## What it leaves open
- A statement from CDT about entanglement, which needs matter coupled to the lattice and a real-time (Lorentzian) observable. CDT simulations are Euclidean.
- The two-mass potential itself (`cdt-two-mass-force`).
- With this row, every approach that `who-predicts-what` lists without a statement now has a departure size in some partial (asymptotic safety, causal sets, non-commutative geometry, Hořava–Lifshitz, and now CDT). Each size rests on an assumed potential. Except for asymptotic safety, where entanglement follows by reduction, these rows still say "no statement found" on whether entanglement is predicted.

## Sources
1. Ambjørn, Görlich, Jurkiewicz & Loll 2007 (revised 2009), "Planckian Birth of the Quantum de Sitter Universe" (journal reference Phys. Rev. Lett. 100, 091304 from memory, not checked), arXiv:0712.2485v2. **Opened** (TeX e-print): Eqs. `n3`, `n5`, `n7b`, `n7c`, `n7d`, Sec. "Fluctuations around de Sitter space", Discussion.
2. Ambjørn, Jurkiewicz & Loll 2005, "Spectral Dimension of the Universe" (title in the e-print; journal title and reference Phys. Rev. Lett. 95, 171301 are from memory, not checked), arXiv:hep-th/0505113. **Opened** (TeX e-print): Eqs. `ja2`–`ja11`, Fig. `d4s2.2b4`.
3. Coumbe 2015 (text dated 2017), "Quantum gravity without vacuum dispersion", arXiv:1512.02519. **Opened** (TeX e-print): Secs. 2.1 and 4.1, Eqs. `GammaFuncSig`, `Gammar`, `QGcorrection1`, Fig. `SOLdiff`.
4. Coumbe & Jurkiewicz 2015, JHEP 03 (2015) 151 (a = 4.06, b = 135, c = 67). **Not opened**; values as quoted in [3].
5. Adelberger et al. 2007, arXiv:hep-ph/0611223 (|β₃| < 1.3 × 10⁻⁴). Via `causal-set-entangling-departure`; **not re-opened** this run.
6. Bose et al. 2017, arXiv:1707.06050, setup values. Via `allowed-departure-and-runs`; **not opened** this run.
7. Repository: `who-predicts-what`, `as-entangling-departure`, `causal-set-entangling-departure`, `allowed-departure-and-runs`; survey cells `causal-dynamical-triangulations/{newton-quantum-correction, inverse-square-short-range, gr-limit}`; `problems/cdt-two-mass-force/README.md`.
