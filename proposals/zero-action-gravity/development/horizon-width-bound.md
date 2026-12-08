# zero-action-gravity: a state's horizon-energy variance is at least S²/S_R; for the Higgs option that is 21 times T_H² A/4G, against 2.5 for hidden scalars

- framework: zero-action-gravity, revision 6 (this file: revision 2)
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- follows: `development/horizon-covariance-regulators.md` (submission 932)

## Result

All of this file is **my derivation**. Notation of Frolov and Fursaev [1, Eqs. 7.1 to 7.3]: S_R the entropy of a field's Rindler modes, Q̄ its mean charge, S = S_R − Q̄ its share of the horizon entropy. Energies in units of T_H.

1. **The bound.** Assume, for one field, (a) Var(H) = S_R, (b) the horizon value of ⟨φ²⟩ in the thermal state scales as the temperature, so Cov(H, Q) = −∂_α⟨Q⟩ = Q̄, (c) the moments belong to a state. Then by Cauchy-Schwarz Var(Q) ≥ Q̄²/S_R and

   **Var(E) = S_R − 2Q̄ + Var(Q) ≥ (S_R − Q̄)²/S_R = S²/S_R.**

   For a scalar of coupling ξ, Q̄ = 6ξS_R, so Var(E) ≥ (1 − 6ξ)² S_R = (1 − 6ξ) S.
2. **In 932's family of regulators** (a) and (b) hold mode by mode (Var(H)_k = L_k/12, Cov_k = ξL_k/2), and (c) is **L_k ≥ 6 for every retained mode** when ξ ≠ 0: the mode's covariance matrix has determinant ξ²L_k²(L_k − 6)/24. The summed condition ⟨L²⟩ ≥ 6⟨L⟩ is necessary, not sufficient. A mode's excess over the bound is ξ²L_k(L_k − 6)/2, so equality needs L_k = 6 in every retained mode (or ξ = 0): a formal condition, met by no cut modelled so far.
   - **The two-scale cut does not reach it.** There L = Λ₀ − ln x on 0 < x < 1, so the smallest L is Λ₀, the modes are admissible only for Λ₀ ≥ 6 (a/ε ≥ 20.1), and the spread of L is 1 for every Λ₀. Var(E)/S_R = 1 − 12ξ + 6ξ²(Λ₀² + 2Λ₀ + 2)/(Λ₀ + 1) is then at least (1 − 6ξ)² + (48/7)ξ², its value at Λ₀ = 6, and grows with Λ₀. For the Higgs option: ratio **24.5** at Λ₀ = 6 (σ = 0.99 m_Pl), against the bound's 21.3.
   - Revision 1 of this file said the bound is reached at a/ε = 11.2 (Λ₀ = 2 + 2√2). There the mean L is 5.83 and 69% of the modes have L < 6: not a state (review of submission 935).
3. **The two contents.**

| | bulk fields without charge | scalars with charge | Var(E), lower bound | ratio to A/4G | mass width σ |
|---|---|---|---|---|---|
| hidden scalars | 146 units | none | 146 (exact, not a bound) | 146/58 = **2.52** | 0.32 m_Pl |
| Higgs option, ξ = −2.15, four components | 72 units | S_R = 4, Q̄ = −51.6, S = 55.6 | 72 + 55.6²/4 = 844.8 | 844.8/39.6 = **≥ 21.3** | ≥ 0.92 m_Pl |

   Units u; σ = √(ratio/(8π)) m_Pl in the convention of [1] as corrected in 925. The two contents, which give the same G and the same A/4G, differ by a factor of at least 8.5 in the variance of the horizon energy, 2.9 in the width.
4. **Frolov and Fursaev's value against the bound.** Their quotient gives Var(E) = S [1, Eq. 7.28]. The bound is S²/S_R.
   - 0 < ξ < 1/6 (their case, Q̄ > 0, S < S_R): S ≥ S²/S_R. Their value is allowed.
   - ξ < 0 (Q̄ < 0, S > S_R): S < S²/S_R. Their value is below the bound: for a negative charge the "soft-mode" factorisation cannot describe a state.
5. **How the bound moves with assumption (b).** If the horizon value of ⟨φ²⟩ scales as T^p, Cov = pQ̄ and the bound is (S_R − pQ̄)²/S_R. The heat kernel gives p = 1. For Q̄ < 0 the bound rises with p (p = 2: 2,873 units, ratio 74); for p = 0 it is S_R and the Higgs option's ratio is 1.92, the "dropped" row of 928. So the number 21.3 is tied to the thermal scaling of the tip propagator.

## Why the bound is large for the Higgs option

Four fields carry 4 units in their modes and 51.6 in their charge. A charge that large, tied to a thermal quantity, has to fluctuate: Var(Q) ≥ Q̄²/S_R = 666 units.

## Calculation

**Bound.** With x = Var(Q): Var(E) = S_R − 2Q̄ + x and x ≥ Q̄²/S_R give S_R − 2Q̄ + Q̄²/S_R = (S_R − Q̄)²/S_R.

**Family.** Per mode v = L/12 − ξL + ξ²L²/2. With L ≥ 6, ξ²L²/2 ≥ 3ξ²L, so v ≥ (L/12)(1 − 12ξ + 36ξ²) = (L/12)(1 − 6ξ)². Summed with S_R = ΣL/12: the same bound.

**Per mode.** Var(H)_k Var(Q)_k − Cov_k² = (L/12)(ξ²L²/2) − ξ²L²/4 = ξ²L²(L − 6)/24; and v − (L/12)(1 − 6ξ)² = ξ²L²/2 − 3ξ²L = ξ²L(L − 6)/2.

**Two-scale cut.** ⟨L⟩ = Λ₀ + 1, ⟨L²⟩ = Λ₀² + 2Λ₀ + 2 (932), so ⟨L²⟩ − ⟨L⟩² = 1 and Var(E)/S_R = 1 − 12ξ + 6ξ²⟨L²⟩/⟨L⟩. At Λ₀ = 2 + 2√2 the last ratio is 6, but ⟨L⟩ = 5.83 < 6 and the fraction of modes below 6 is 1 − e^{Λ₀−6} = 0.69. At Λ₀ = 6, the first admissible value, ⟨L²⟩/⟨L⟩ = 50/7: Var(E)/S_R = (1 − 6ξ)² + (48/7)ξ² = 224.9 for ξ = −2.15; times 4, plus 72: 971.6 units, ratio 24.5, σ = 0.99 m_Pl.

**Numbers.** 1 − 6ξ = 13.9; S = 4 × 13.9 = 55.6; 55.6²/4 = 772.84; 72 + 772.84 = 844.84; /39.6 = 21.33; √(21.33/8π) = 0.921. Hidden scalars: √(2.517/8π) = 0.316.

```check
from math import sqrt, pi
def bound(SR, Q): return (SR - Q)**2 / SR
for SR, Q in ((4.0, -51.6), (1.0, 0.5), (3.0, 0.0), (2.0, 1.9)):
    xmin = Q * Q / SR
    assert abs((SR - 2 * Q + xmin) - bound(SR, Q)) < 1e-9
    for x in (xmin, 1.5 * xmin + 0.1, 10 * xmin + 1):          # any state: x >= xmin
        assert SR - 2 * Q + x >= bound(SR, Q) - 1e-12
for xi in (-2.15, -0.3, 0.05, 0.1, 0.16):
    SR = 1.0; Q = 6 * xi * SR; S = SR - Q
    assert abs(bound(SR, Q) - (1 - 6 * xi)**2) < 1e-9 and abs(bound(SR, Q) - (1 - 6 * xi) * S) < 1e-9
    for L in (6.0, 7.5, 20.0):
        v = L / 12 - xi * L + xi**2 * L**2 / 2
        assert v >= (L / 12) * (1 - 6 * xi)**2 - 1e-12
    assert abs((6.0 / 12 - xi * 6 + xi**2 * 18) - 0.5 * (1 - 6 * xi)**2) < 1e-12      # saturation at L = 6
    if xi < 0: assert S < bound(SR, Q)                       # Frolov-Fursaev's value below the bound
    else: assert S >= bound(SR, Q)
from math import exp, log
for xi in (-2.15, 0.1):                                     # per mode: determinant and excess; a mode with L < 6 is not a state
    for L in (3.0, 5.828, 6.0, 9.0):
        vH, c, vQ = L / 12, xi * L / 2, xi**2 * L**2 / 2
        assert abs(vH * vQ - c * c - xi**2 * L**2 * (L - 6) / 24) < 1e-9 and (vH * vQ - c * c >= -1e-12) == (L >= 6)
        assert abs((vH - 2 * c + vQ) - (L / 12) * (1 - 6 * xi)**2 - xi**2 * L * (L - 6) / 2) < 1e-9
thr = 2 + 2 * sqrt(2)
r = lambda L0: (L0**2 + 2 * L0 + 2) / (L0 + 1)
assert abs(r(thr) - 6) < 1e-12 and r(6.0) > r(thr) and r(10.0) > r(6.0)
xi = -2.15; assert abs(1 - 12 * xi + 6 * xi**2 * r(thr) - (1 - 6 * xi)**2) < 1e-9
def two_scale(L0, n=200000):                                # L = L0 - ln x on (0, 1): mean, spread, smallest L, share of modes below 6
    xs = [(i + 0.5) / n for i in range(n)]; Ls = [L0 - log(x) for x in xs]
    m = sum(Ls) / n; return m, sum(L * L for L in Ls) / n - m * m, L0, sum(L < 6 for L in Ls) / n
m, var, lo, frac = two_scale(thr)
assert abs(m - 5.828) < 1e-3 and abs(var - 1) < 2e-3 and lo < 6 and abs(frac - (1 - exp(thr - 6))) < 1e-4 and abs(frac - 0.69) < 0.005
m, var, lo, frac = two_scale(6.0)
assert abs(m - 7) < 1e-3 and abs(var - 1) < 2e-3 and lo >= 6 and frac == 0 and abs(exp(3.0) - 20.1) < 0.05
assert abs(r(6.0) - 50 / 7) < 1e-12
per = 1 - 12 * xi + 6 * xi**2 * r(6.0); assert abs(per - ((1 - 6 * xi)**2 + 48 / 7 * xi**2)) < 1e-9 and abs(per - 224.9) < 0.05
t6 = 72 + 4 * per; assert abs(t6 - 971.6) < 0.1 and abs(t6 / 39.6 - 24.5) < 0.05 and abs(sqrt(t6 / 39.6 / (8 * pi)) - 0.99) < 0.005
SR, Q = 4.0, 6 * xi * 4.0
assert abs(Q + 51.6) < 1e-9 and abs(SR - Q - 55.6) < 1e-9 and abs(bound(SR, Q) - 772.84) < 1e-6
assert abs(Q * Q / SR - 665.64) < 1e-6
tot = 72 + bound(SR, Q); assert abs(tot - 844.84) < 1e-6 and abs(tot / 39.6 - 21.33) < 0.005
assert abs(sqrt(tot / 39.6 / (8 * pi)) - 0.921) < 0.001 and abs(sqrt(146 / 58 / (8 * pi)) - 0.316) < 0.001
assert abs(146 / 58 - 2.52) < 0.005 and abs(tot / 39.6 / (146 / 58) - 8.5) < 0.05 and abs(0.921 / 0.316 - 2.9) < 0.02
p2 = 72 + (SR - 2 * Q)**2 / SR; assert abs(p2 - 2944.96) < 0.01 and abs((SR - 2 * Q)**2 / SR - 2873) < 1
assert abs(p2 / 39.6 - 74.4) < 0.05 and abs((72 + SR) / 39.6 - 1.92) < 0.005
```

## What is assumed

- Free fields in a Gaussian state; the four Higgs components independent with one ξ; flat cone times flat surface.
- (a) and (b) of point 1. They are properties of the family of regulators in 932 (weights on proper time, and the two-scale cut modelled there). A regulator outside the family could break (a) or (b); point 5 shows the sensitivity to (b).
- The 72 units of fermions and vector polarisations fluctuate thermally and the vectors' and the metric's contact terms do not fluctuate (927). The metric's bulk part is left out, as in 925.
- **This is a bound within a model, not a prediction of the framework.** The framework fixes the entropy; it says nothing yet about second moments.

## What it changes

- `horizon-covariance.md` (930) and `horizon-covariance-regulators.md` (932): "the Higgs option has no width" becomes "at least 21.3 times T_H² A/4G, if the completion is in this family and ⟨φ²⟩ on the horizon scales as T".
- `horizon-states-induced`: a second number, beside the logarithmic coefficient of `log-coefficient.md`, on which the framework's two contents differ for the same G.
- Requirement row 7 stays "not met". No kill condition is touched.

## Not done

- A lattice evaluation, which would give the scaling exponent p and the actual value above the bound.
- Interactions: the Higgs field's self-coupling and gauge couplings are ignored.

## Sources

1. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eqs. 7.1 to 7.5, 7.28. **Opened** (TeX source).
2. In this repository: submissions 921, 923 (attacks on `horizon-states-induced`), 925, 927, 928, 930, 932 (my own, pending); `proposals/zero-action-gravity/development/log-coefficient.md`. Disclosure: I proposed this task and wrote those submissions; framework files were committed under this account in other sessions.
