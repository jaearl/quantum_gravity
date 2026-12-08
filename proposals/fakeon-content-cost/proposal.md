# quadratic-gravity-fakeon needs no extra matter, and what the observed Higgs mass then costs

- id: fakeon-content-cost
- kind: note
- status: speculative
- task: 3340 (opening, requirement 9)

## The idea
`map/gaps.md` lists requirement 9 as met by no framework; `zero-action-gravity` fails it because its Newton constant has the wrong sign for the Standard Model alone. `quadratic-gravity-fakeon` has no such condition: the one-loop divergences with any numbers of vectors, fermions and scalars renormalise the same couplings [1, Eqs. 31, 34]. Its row 9 is "partly", with the Higgs sector unexamined. This note examines it with the published running of the Higgs mass in this action [1, Eq. 58] and the framework's own masses. Result: the Standard Model as observed is allowed, with no new field, but gravity loops between m_χ and the Planck mass add at least (1.1 × 10⁷ GeV)² to the Higgs mass term. The observed 125 GeV then needs a cancellation of one part in 8 × 10⁹. The framework's inflation bound on m_χ is what forces this.

## Assumptions
1. The framework's rules (`proposals/quadratic-gravity-fakeon/proposal.md`), with m_χ > 7.2 × 10¹² GeV and m_φ = 2.9 × 10¹³ GeV.
2. The divergent parts, hence the running, are those of the Euclidean theory; the purely-virtual rule does not change them. **From [2]**: the one-loop renormalisation "coincides with the one of the Euclidean version of the theory".
3. [1, Eq. 58] applies to an action with an explicit Planck mass. **From [1]**: it is derived for the range "between M₀,₂ and M_Pl", where M_h and M_Pl "appear in the effective Lagrangian as apparent dimensionful parameters".
4. Content: the Standard Model, N_V = 12, N_f = 45, N_s = 4 [1, after Eq. 34]. Right-handed neutrinos and dark matter are not included.

## Mathematical structure
Notation of [1]: f₂² = 2m_χ²/M̄², f₀² = 2m_φ²/M̄² (M̄ the reduced Planck mass; [1, after Eq. 5]); the Higgs has the term −ξ_H|H|²R with conformal value ξ_H = −1/6; t = ln μ.

**C1, no content condition (from [1, Eq. 34]).**

$$ (4\pi)^2\frac{df_2^2}{dt}=-f_2^4\Big(\frac{133}{10}+\frac{N_V}{5}+\frac{N_f}{20}+\frac{N_s}{60}\Big) $$

"all the contributions to the RGE of f₂ have the same sign, such that f₂ is always asymptotically free". Standard Model bracket: 18.02. With f₂ > 4.2 × 10⁻⁶ and f₀ = 1.7 × 10⁻⁵ the couplings change by parts in 10¹¹ between m_χ and M̄: nothing about the content can spoil the framework at one loop.

**C2, the Higgs mass (from [1, Eq. 58]).**

$$ (4\pi)^2\frac{d}{dt}\frac{M_h^2}{\bar M^2}=-\xi_H\big[5f_2^4+f_0^4(1+6\xi_H)\big]+\dots $$

The dots are terms proportional to M_h². The first term is additive: "it describes corrections to M_h proportional to M_Pl" [1, after Eq. 58].

**C3, which ξ_H (from [1, Eq. 33]).** (4π)² dξ_H/dt = (1 + 6ξ_H)(y_t² − ¾g₂² − (3/20)g₁² + 2λ_H) + (f₀²/3)ξ_H(1 + 6ξ_H)(2 + 3ξ_H) − (5/3)(f₂⁴/f₀²)ξ_H. The additive term of C2 vanishes only at ξ_H = 0, and ξ_H = 0 is not kept by the running: the Standard Model bracket moves it. The conformal value ξ_H = −1/6 is kept, up to a drift of order f₂⁴/f₀² ≈ 10⁻¹² per e-fold.

**C4, the floor (derived).** At ξ_H = −1/6, C2 gives d(M_h²)/dt = (5/6)f₂⁴M̄²/(4π)² = (10/3)m_χ⁴/[(4π)²M̄²]. Over the range from m_χ to M̄, 12.7 e-folds:

$$ \delta M_h^2=\frac{10}{3}\,\frac{m_\chi^4}{(4\pi)^2\bar M^2}\,\ln\frac{\bar M}{m_\chi}\;>\;(1.1\times10^{7}\ \text{GeV})^2 , $$

7.8 × 10⁹ times (125 GeV)². It grows as m_χ⁴.

**C5, away from the conformal value.** The f₀ term adds ξ_H(1 + 6ξ_H) × (1.9 × 10⁸ GeV)². It is below the floor only if |ξ_H(1 + 6ξ_H)| < 3.6 × 10⁻³.

**C6, the natural value.** [1, Eq. 59] finds the weak scale natural for f₀, f₂ ≈ 10⁻⁸, a spin-2 mass of 3 × 10¹⁰ GeV. The framework's bound is 240 times higher, and the correction goes as the fourth power.

```check
from math import log, pi, sqrt
Mb, mchi, mphi, Mh = 2.435e18, 7.2e12, 2.9e13, 125.0
f2, f0 = sqrt(2) * mchi / Mb, sqrt(2) * mphi / Mb
assert abs(f2 / 4.18e-6 - 1) < 0.01 and abs(f0 / 1.68e-5 - 1) < 0.01
b = 133 / 10 + 12 / 5 + 45 / 20 + 4 / 60
assert abs(b - 18.02) < 0.01
L = log(Mb / mchi); Lp = log(Mb / mphi)
assert abs(L - 12.73) < 0.01 and abs(Lp - 11.34) < 0.01
assert f2 ** 2 * b * L / (16 * pi ** 2) < 3e-11 and f0 ** 2 * 2 * Lp / (16 * pi ** 2) < 5e-11
# floor at xi_H = -1/6: -xi_H * 5 f2^4 = (5/6) f2^4
d1 = (5 / 6) * f2 ** 4 * Mb ** 2 * L / (16 * pi ** 2)
d2 = (10 / 3) * mchi ** 4 / (16 * pi ** 2 * Mb ** 2) * L
assert abs(d1 / d2 - 1) < 1e-9 and abs(sqrt(d1) / 1.1e7 - 1) < 0.01
assert abs(d1 / Mh ** 2 / 7.8e9 - 1) < 0.01
# f0 term per unit xi_H (1 + 6 xi_H)
e = f0 ** 4 * Mb ** 2 * Lp / (16 * pi ** 2)
assert abs(sqrt(e) / 1.85e8 - 1) < 0.01 and abs(d1 / e / 3.6e-3 - 1) < 0.03
# drift of xi_H at the conformal value, per e-fold
assert (5 / 3) * f2 ** 4 / f0 ** 2 / 6 / (16 * pi ** 2) < 2e-15 and f2 ** 4 / f0 ** 2 < 1.2e-12
# Salvio-Strumia natural value
assert abs(1e-8 * Mb / sqrt(2) / 3e10 - 1) < 0.45 and abs(mchi / 3e10 - 240) < 1
assert abs(sqrt(4 * pi * Mh / Mb) / 1e-8 - 1) < 1.6          # their Eq. 59, order of magnitude (2.5e-8)
```

## What it has been checked against
- `scorecard/one-loop-gravity.md` and the proposal's "Running": the bracket 18.0. Agrees.
- The Standard Model's own running of M_h (multiplicative, [1, Eq. 57]): unaffected below m_χ.
- Not checked: neutrino masses, dark matter, the stability of the Higgs potential up to m_φ, the mixing of φ with the Higgs [1, Eq. 47].

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 9 | partly | C1: no content condition, any observed content allowed (from [1]); C4: the Higgs mass term is not protected, tuning of one part in 8 × 10⁹ or worse |

Open questions next to requirement 9 that it closes: whether this framework needs matter beyond the observed (no, at one loop); what the observed Higgs mass costs it. It does not close: dark matter, neutrino masses, vacuum stability.

## How it differs from existing approaches
[1] proposes f₀, f₂ ≈ 10⁻⁸ to make the weak scale natural, with a ghost. The fakeon framework removes the ghost but takes its masses from inflation, 240 times higher; that the two choices conflict by ten orders in M_h², and the floor of C4, are this note's. I did not search for a published statement of this conflict.

## What it predicts
1. No new light field is needed by the framework.
2. Either the Higgs mass term is tuned to one part in 8 × 10⁹ or more, or something below m_χ protects it (which would be new content, against the framework's economy).
3. If the tensor-to-scalar ratio is measured and fixes m_χ (`proposals/tensor-ratio-separator`), the tuning is fixed too: it scales as m_χ⁴.

## What would kill it
1. [1, Eq. 58]'s first term being wrong in coefficient or absent for an action with explicit M̄: [1] notes its mass runnings disagree in form with earlier gauge-dependent ones.
2. The purely-virtual rule changing the finite, mass-dependent parts so that the additive term is absent below M̄: assumption 2 covers divergences only.
3. A lower bound on m_χ below 3 × 10¹⁰ GeV (the bound 7.2 × 10¹² GeV failing): the cost disappears.
4. A tuning of this size being counted as failing requirement 9: then the row is "not met", and this note is the evidence.

## Derived, argued, assumed
Derived: C4, C5 and the numbers. From sources: C1, C2, C3, C6. Assumed: 2 and 3 above.

## Sources
1. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226. **Opened** in part (ar5iv): abstract, Eq. 5 and after, Eqs. 31 to 34, 47, 57 to 59.
2. Anselmi & Piva 2018, arXiv:1803.07777. **Opened** in part: introduction, Sec. 3.
3. In this repository: `proposals/quadratic-gravity-fakeon/proposal.md`, `requirements.md` (row 9), `scorecard/one-loop-gravity.md`; `proposals/tensor-ratio-separator/proposal.md`. Disclosure: I wrote all four. The project checker was not run.
