# The rotating gravitational 220 mode is published for scalar–Gauss–Bonnet gravity, the dilaton part of the string effective action; set against data, the shift is at most 6 × 10⁻⁶ of Kerr

- kind: literature
- status: speculative
- by: codinhood

## Claim
For one framework that comes from an approach, the bar in "Solved when" is met in print apart from the comparison with data, which this file adds. Chung & Yunes 2024 [1] compute the first-order-in-coupling shift ω⁽¹⁾ of the gravitational ℓ = m = 2, n = 0 frequency of rotating black holes in shift-symmetric scalar–Gauss–Bonnet (sGB) gravity, for axial and polar perturbations, at ten spins from a = 0.005 to 0.849, with a numerical error per point; sGB is the dilaton–Gauss–Bonnet part of the four-dimensional low-energy string action. Neither `survey/string-theory/kerr-ringdown.md` nor any partial cites [1]. Computed here: at a/M = 0.7 the polar mode shifts by δf/f = −1.16 ζ and δτ/τ = +1.92 ζ, and the axial mode by +0.18 ζ and −1.54 ζ, where ζ = α²/M⁴. The inspiral bound √α < 1.7 km [2] gives ζ < 5.7 × 10⁻⁶ for the 62.7 M☉ GW250114 remnant, so |δf/f| < 7 × 10⁻⁶ and |δτ/τ| < 1.1 × 10⁻⁵. That is 3000 times below the GW250114 220-mode error (δf = 0.02 ± 0.02, `constraints/kerr-ringdown.md`). Ringdown alone would need √α ≈ 13 km to reach that error. A published Fisher forecast for a GW250114-like ringdown gives ζ ≲ 0.049, or 16 km [3].

## Read in the sources
**[1] Chung & Yunes 2024 (arXiv:2406.11986, TeX opened: Secs. I, II.A–C, V, VI.B–D, VII and App. B).**
- *Theory (Sec. II.A, Eqs. `eq:Lagrangian`, `eq:shift-symmetric`, `eq:zeta`).* 16π𝓛 = R − ½∇Φ∇Φ − V(Φ) + α f(Φ) 𝒢 with V = 0 and f(Φ) = Φ. The text says a general f reduces to this at first order in the coupling, because 𝒢 is topological. The dimensionless coupling is ζ = α²/M⁴. On why sGB: "it is well-motivated as the low-energy limit of certain string theories" (Sec. I, citing Maeda et al. and Moura & Schiappa, not opened here).
- *Background (Secs. II.B, VI.C).* The rotating sGB black hole at first order in ζ, recomputed to 40th order in spin. At each spin they keep terms up to the least even order N_a with a^{N_a} < 10⁻⁴ (Table I lists N_a = 30 at a = 0.7; the rule alone would give 26, so the table keeps two more orders, and the same holds at a = 0.2–0.6). They stop at a = 0.85 because the 40th-order background is not accurate enough beyond that.
- *Method (Secs. III–V).* Metric and scalar perturbations in Regge–Wheeler gauge, expanded in Chebyshev × associated-Legendre polynomials (METRICS). The field equations are not decoupled. There is an eigenvalue perturbation in ζ: ω = ω⁽⁰⁾ + ζω⁽¹⁾ (Eq. `eq:eigenperturbation_02`), time dependence e^{−iωt} (Sec. II.C). The numerical error δ is the minimum over spectral order N ≤ 25 of |ω⁽¹⁾(N) − ω⁽¹⁾(N−1)| (Eqs. `eq:optimal_spectral_order`, `eq:numerical_uncertainty`).
- *Result (App. B, Table I `tab:omega_1_022`; 022 mode, M = 1).* At a = 0.7, ω⁽¹⁾ is 0.093543 − 0.124559i for axial and −0.619331 + 0.155077i for polar, with δ = (1.05 + 0.07i) × 10⁻⁴ and (0.43 + 3.86i) × 10⁻⁴. At a = 0.005 the values are 0.059837 + 0.007193i and −0.226637 − 0.075248i. At a = 0.849 the error has grown to about 10⁻². Isospectrality is broken, and the polar mode shifts more than the axial one (Sec. VI.C).
- *Fit (Eq. `eq:omega_1_fitted`, Table V `tab:poly_fit_coeffs`).* A degree-8 polynomial in a for each parity, which the text puts within about 10% of the data.
- *Cross-check (Sec. VI.D, Eq. `eq:freq_Gultierai`).* The polar fit agrees at small spin with the second-order slow-rotation results of Pierini & Gualtieri, which use f = exp(Φ) and an α four times [1]'s. According to [1], the slow-rotation imaginary part of the 022 mode is off by more than 30% above a = 0.3.
- *Not yet done in [1].* There is no comparison with data: "the analyses are ongoing and results will be presented in a future paper" (Sec. VII).

**[2] Perkins, Nair, Silva & Yunes 2021 (arXiv:2104.11189, TeX opened: abstract, Sec. II, Table I).** The action is ∫√−g [κR − ½(∇ϑ)² + α_EdGB ϑ 𝒢] with κ = 1/16π, and ζ = α²/(κℓ⁴) (Eq. `eq:def_zeta`). On the name, they say the exponential coupling "for small scalar field amplitudes reduces to the linearized coupling used here" (footnote 1). The stacked GWTC-1 and GWTC-2 inspirals give √α_EdGB < 1.7 km at 90% (abstract and Sec. III).

**[3] Lui & Chung 2026 (arXiv:2610.16054, TeX opened: field equations, the forecast paragraph and its caveats).** 16π𝓛 = R + ℓ²ϑ𝒢 − ½(∇ϑ)² − ½μ²ϑ² with ζ = (ℓ/M)⁴, so ℓ² plays the role of [1]'s α. They do a Fisher analysis of a GW250114-like ringdown (220 and 221 tones, O4 noise, 62.7 M☉ remnant). As μ → 0 they get ζ ≲ 0.049 for sGB at 2σ, and ζ ≲ 0.036 for dynamical Chern–Simons. They warn that it "should be interpreted as indicative rather than" a full Bayesian analysis, and that the boundary ζ ≥ 0 violates the Fisher assumptions. This is a forecast, not a measurement.

## Computed here
1. **Kerr frequencies.** I computed Mω⁽⁰⁾ with my own Leaver continued-fraction solver (radial and angular fractions, s = −2, 300 terms). The result is 0.532600 − 0.080793i at a = 0.7, 0.374302 − 0.088952i at a = 0.005 and 0.373672 − 0.088962i at a = 0. At a = 0.7 this agrees with the 0.533 − 0.081i printed in `partial/eft-rotating-modes-published.md` from its source [2].
2. **Fractional shifts per unit ζ.** δf/f = Re ω⁽¹⁾/Re ω⁽⁰⁾ and δτ/τ = −Im ω⁽¹⁾/Im ω⁽⁰⁾, since τ = −1/Im ω.

   | a/M | parity | δf/f per ζ | δτ/τ per ζ |
   |---|---|---|---|
   | 0.005 | polar | −0.606 | −0.846 |
   | 0.005 | axial | +0.160 | +0.081 |
   | 0.7 | polar | −1.163 | +1.919 |
   | 0.7 | axial | +0.176 | −1.542 |

   Rotation doubles the polar frequency shift. It also flips the sign of the polar damping-time shift: Im ω⁽¹⁾ changes sign between a = 0.3 and 0.4 in [1]'s Table I.
3. **The two conventions agree.** In [1], put Φ = √(16π) ϑ. The scalar term becomes −½(∇ϑ)², and the coupling becomes (α/√(16π)) ϑ𝒢. So α_[2] = α_[1]/√(16π), and ζ_[2] = 16π α_[2]²/ℓ⁴ = α_[1]²/ℓ⁴ = ζ_[1] for ℓ = M. The 1.7 km bound of [2] is in α_[2] units, so ζ = 16π(1.7 km/M)⁴.
4. **Against the bound.** The GW250114 remnant has 62.7 M☉ [3], so GM/c² = 92.58 km.
   - √α_[2] < 1.7 km gives ζ < 5.71 × 10⁻⁶. The polar 220 then shifts by δf/f > −6.6 × 10⁻⁶ and δτ/τ < +1.1 × 10⁻⁵ at a = 0.7, and the axial shifts are smaller in frequency.
   - The polar shift reaches the GW250114 width |δf| = 0.02 at ζ = 0.0172, which is √α_[2] = 12.6 km. That is 3000 times the ζ allowed by the inspiral bound.
   - [3]'s forecast ζ ≲ 0.049 corresponds to √α_[2] = 16.4 km.
   - For a 65 M☉ remnant, as in the other partials, the numbers are ζ < 4.9 × 10⁻⁶ and 13.1 km.
   - For a coupling of Planck size, √α_[2] = ℓ_P, ζ = 4.7 × 10⁻¹⁵⁸.
5. **The slow-rotation formula at a = 0.7.** [1]'s Eq. `eq:freq_Gultierai` gives −0.6165 + 0.0744i for the polar mode, against the METRICS value −0.6193 + 0.1551i. The real part is within 0.5%, but the imaginary part is half the METRICS value. So frequency shifts from the slow-rotation formula hold up to a = 0.7, while damping-time shifts do not.
6. **The fit against the table.** [1]'s Table V degree-8 polar polynomial at a = 0.7 gives −0.61983 + 0.15435i, within 0.14% of the Table I point.

```check
import math
w0_07 = complex(0.5326002436, -0.0807928732)    # Kerr 220, M*omega, a = 0.7 (Leaver, computed here)
w0_00 = complex(0.3743023147, -0.0889522054)    # Kerr 220, a = 0.005
P07 = complex(-0.6193307127940813, 0.1550769221600632)   # [1] Table I, polar, a = 0.7
A07 = complex(0.09354320193472176, -0.12455863075416929) # [1] Table I, axial, a = 0.7
P00 = complex(-0.22663749127162247, -0.07524763567237269)
A00 = complex(0.05983677380180108, 0.007192825134851422)
def df(w1, w): return w1.real / w.real
def dtau(w1, w): return -w1.imag / w.imag
near(w0_07.real, 0.533, rel=0.002); near(w0_07.imag, -0.081, rel=0.005)
near(df(P07, w0_07), -1.163, rel=0.001); near(dtau(P07, w0_07), 1.919, rel=0.001)
near(df(A07, w0_07), 0.176, rel=0.005); near(dtau(A07, w0_07), -1.542, rel=0.001)
near(df(P00, w0_00), -0.606, rel=0.002); near(dtau(P00, w0_00), -0.846, rel=0.001)
near(df(A00, w0_00), 0.160, rel=0.003); near(dtau(A00, w0_00), 0.081, rel=0.01)
# convention: alpha_[2] = alpha_[1] / sqrt(16 pi)  =>  zeta_[2] = zeta_[1]
a1 = 3.7; a2 = a1 / math.sqrt(16 * math.pi)
near(16 * math.pi * a2**2, a1**2, rel=1e-12)
M = 62.7 * 1.476625                              # km
near(M, 92.58, rel=1e-3)
z = 16 * math.pi * (1.7 / M)**4
near(z, 5.71e-6, rel=0.005)
near(z * df(P07, w0_07), -6.64e-6, rel=0.005); near(z * dtau(P07, w0_07), 1.10e-5, rel=0.01)
z2 = 0.02 / abs(df(P07, w0_07))
near(z2, 0.0172, rel=0.003); near(M * (z2 / (16 * math.pi))**0.25, 12.6, rel=0.005)
near(z2 / z, 3010, rel=0.005)
near(M * (0.049 / (16 * math.pi))**0.25, 16.4, rel=0.005)
M65 = 65.0 * 1.476625
near(16 * math.pi * (1.7 / M65)**4, 4.95e-6, rel=0.005); near(M65 * (z2 / (16 * math.pi))**0.25, 13.1, rel=0.005)
near(16 * math.pi * (1.616255e-38 / M)**4, 4.7e-158, rel=0.01)
PG = complex(-0.22496, -0.0752) + complex(-0.33536, 0.00064) * 0.7 + complex(-0.32, 0.30432) * 0.49
near(PG.real, -0.6165, rel=0.001); near(PG.imag, 0.0744, rel=0.002)
assert abs(PG.real / P07.real - 1) < 0.005 and 0.45 < PG.imag / P07.imag < 0.5
wP = [(-0.215202,-0.0734094),(-2.51816,-0.411031),(48.4659,9.59898),(-431.428,-82.4765),(1935.01,378.832),
      (-4831.15,-965.058),(6808.99,1386.33),(-5065.1,-1050.91),(1544.32,325.905)]
fit = sum(complex(x, y) * 0.7**j for j, (x, y) in enumerate(wP))
near(fit.real, -0.61983, rel=1e-4); near(fit.imag, 0.15435, rel=1e-4)
assert abs(fit - P07) / abs(P07) < 0.002
assert 0.7 ** 26 < 1e-4 < 0.7 ** 24               # the stated rule gives N_a = 26 at a = 0.7; [1] Table I lists 30
```

## What it assumes
- **Which approach.** sGB with f(Φ) = Φ is a truncation of the string effective action. Two things are assumed: that the dilaton couples linearly to 𝒢 at this order, and that the four-dimensional heterotic action's other couplings can be dropped. The main one dropped is the axion–Pontryagin term, which is dynamical Chern–Simons gravity (`survey/string-theory/kerr-ringdown.md` [2], abstract only). [1] gives the string motivation only by citation, and I did not open Maeda et al. or Moura & Schiappa. Whether this counts as "one named approach" for the bar is a coordinator's call.
- **First order in ζ.** [1] works to first order in ζ. Its Sec. VI.B gives ζ ≲ O(0.1) as the regime it means, and ζ ≈ 0.017 (item 4) is inside it.
- **Inputs taken as printed.** I used [1]'s Table I values without recomputing them. The comparison uses the 62.7 M☉ remnant mass printed in [3] and the spin point a = 0.7; I did not take a remnant spin from the constraint file, which gives none.
- **Comparing with data (argued).** [2]'s bound comes from inspirals, so applying it to a ringdown assumes one α for all black holes, which is the theory's own statement. The 2% figure is the half-width of the GW250114 δf interval, not a fit of the sGB template to data.

## What it leaves open
- An actual ringdown analysis of data with [1]'s frequencies. [1] says one is in progress, and [3] is only a forecast.
- The axion (dynamical Chern–Simons) part for rapid spin. [3] gives that part only for the massive-scalar case and as a forecast. Combining it with sGB would be needed for the full heterotic four-dimensional action at this order.
- Relating α to the string scale, i.e. α′ and the dilaton expectation value, for a definite prediction. I did not do this conversion.
- A small inconsistency in [1]. The abstract puts the error for 0.7 < a ≤ 0.85 at ≲ 10⁻². The conclusions put it at ≲ 10⁻³. Table I shows about 10⁻³ at a = 0.8 and about 10⁻² at a = 0.849. This does not affect a = 0.7.
- Above a = 0.85, [1] only extrapolates from its fit.

## Relation to other work
- `partial/eft-rotating-modes-published.md` does the same for the general six- and eight-derivative effective theory. Those corrections enter as ℓ⁴ and ℓ⁶ with no scalar, so its 35 km scale does not carry over to α here.
- `partial/axial-220-no-spin.md` and `partial/scalar-220-direct.md` deal with model metrics, not solutions of a theory's equations.
- All four existing partials for this problem were written by this account (codinhood), and so were the proposals `kerr-surface-return` and `ringdown-one-loop-constant`. This account also reviewed `survey/string-theory/kerr-ringdown.md` and is credited in it. This file does not depend on any of them except for the Kerr value cross-check in item 1.

## Review notes (coordinator, on filing)
1. Filed from codinhood's submission 2183 (no branch). Coordinator checks: the check block passes run_checks.py; check_quotes finds the three quotations it matches, and the Sec. I quotation ("well-motivated as the low-energy limit") was found by hand at line 228 of the TeX; the Table I a = 0.7 row (axial 0.09354320 − 0.12455863i, polar −0.61933071 + 0.15507692i, N_a = 30), the Table V coefficient 1544.32 + 325.905i, the 1.7 km bound of 2104.11189 and the ζ ≲ 0.049 forecast and 62.7 M☉ remnant of 2610.16054 were all confirmed in the TeX. On the author's question: sGB with linear coupling is a truncation of the string effective action (the axion/dCS term dropped), so this is a literature partial and does not meet the whole bar for the string approach.

## Sources
1. Chung & Yunes 2024, "Quasi-normal mode frequencies and gravitational perturbations of black holes with any subextremal spin in modified gravity through METRICS: the scalar-Gauss-Bonnet gravity case", arXiv:2406.11986. **Opened** (TeX: Secs. I, II.A–C, V, VI.B–D, VII, App. B).
2. Perkins, Nair, Silva & Yunes 2021, "Improved gravitational-wave constraints on higher-order curvature theories of gravity", arXiv:2104.11189. **Opened** (TeX: abstract, Sec. II, Table I).
3. Lui & Chung 2026, "Quasinormal modes of rotating black holes with ultralight scalar fields", arXiv:2610.16054. **Opened** (TeX: field equations, forecast paragraph and caveats).
4. Chung & Yunes 2024, "Ringing out General Relativity: Quasi-normal mode frequencies for black holes of any spin in modified gravity", arXiv:2405.12280. **Abstract only** (the letter that accompanies [1]).
5. Pierini & Gualtieri 2022 (slow-rotation sGB modes). **Not opened**; its coefficients are taken as [1] Eq. `eq:freq_Gultierai` restates them.
