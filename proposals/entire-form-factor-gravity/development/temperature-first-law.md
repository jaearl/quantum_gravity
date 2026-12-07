# Temperature and first law for a hole with GmM ≫ 1 in the effective-source metric, for entire-form-factor-gravity

- proposal: entire-form-factor-gravity, revision 2
- task: 3778
- author: codinhood, 6 December 2026

## Result

`requirements.md`, row 8, is "partly", with the basis "Entropy only: no temperature, flux or first law". This file supplies them in the approximation of `development/horizon-threshold.md`: Einstein's equations with the form factor's smeared source.

1. **Temperature.** T = κ/2π, with

   T = (1/8πGm)·[1 − (4x³/√π) e^{−x²}/P(x)]/P(x), x = Mr₊/2, GmM = x/P(x).

   For GmM ≫ 1, x → GmM and T → 1/(8πGm).
2. **Leading correction.** There is **no term in powers of 1/(GmM)**. The leading correction is −(4x³/√π)e^{−x²}: 7.5 × 10⁻³ at x = 3, 1.6 × 10⁻⁵ at 4, 3.9 × 10⁻⁹ at 5. With the factor 1/P included, T·8πGm departs from 1 by 7.1 × 10⁻³, 1.6 × 10⁻⁵ and 3.8 × 10⁻⁹.
3. **Small holes.** T has a maximum, 0.0149 M at GmM = 2.41, and falls to zero at the threshold GmM = 1.904. In this approximation evaporation ends in a cold remnant of mass 1.904 M_Pl²/M.
4. **First law.** dm/T = d(A/4G)/P(x₊), exactly, in this metric. Since P = 1 − O(xe^{−x²}), dS = dm/T holds with S = A/4G up to exponentially small terms.
5. **At the exponentially small order the two entropies differ.** Relative to A/4G, the thermodynamic entropy is lower by 2 erfc(x) and the Wald entropy of `form-factor-horizon-entropy` with F₃ = 0 by 4 erfc(x) (leading behaviour; ratio 1.73, 1.83, 1.89 at x = 3, 4, 5). The approximation is not good to that order, so this is not a contradiction; it is where a full solution is needed.
6. **Why κ/2π, and the flux (argued).** See Step 4.

## Conventions

- c = ħ = k_B = 1; areal radius r; x = Mr/2; P(x) = erf(x) − (2x/√π)e^{−x²}; P′ = (4x²/√π)e^{−x²}.
- Metric: ds² = −f dt² + dr²/f + r²dΩ², f = 1 − (2Gm/r)P(Mr/2); exponential form factor.
- Outer horizon r₊: the larger root of f. κ = f′(r₊)/2. A = 4πr₊².
- Wald entropy with F₃ = 0 and a = c: S_W/(A/4G) = 1 − 4αF₁(□)G^t_t at the horizon (`proposals/form-factor-horizon-entropy`, S1), with αF₁(□) = (e^{−□/M²} − 1)/□.

## Calculation

**Step 1: surface gravity.** f′ = (2Gm/r²)P − (GmM/r)P′. At the horizon 2GmP = r₊, so f′(r₊) = (1/r₊)[1 − GmM·P′(x₊)] and, with GmM = x₊/P,

T = f′(r₊)/4π = (1/4πr₊)[1 − (4x₊³/√π)e^{−x₊²}/P(x₊)].

Using r₊ = 2GmP: T·8πGm = [1 − …]/P, which is 0.9929 at x = 3 and 1 − 4 × 10⁻⁹ at x = 5. Every departure from 1/(8πGm) carries e^{−x²}: the Gaussian source has no power-law tail, so neither has the metric.

**Step 2: extremes.** The bracket vanishes where P = xP′, the double root of f: x₀ = 1.511, GmM = 1.904 (the threshold of `horizon-threshold.md`). Numerically T is largest at x = 2.382, T_max = 0.01494 M. Between threshold and maximum the heat capacity is positive.

**Step 3: first law.** Differentiating r₊ = 2Gm·P(Mr₊/2): dm/dr₊ = [1 − GmM·P′]/(2GP). Dividing by T, the bracket cancels:

dm/T = (2πr₊/GP) dr₊ = d(A/4G)/P(x₊).

Integrating down from large x with S → A/4G: S_th = A/4G − ∫(1/P − 1)d(A/4G), relative correction −(1/x²)∫ₓ^∞(1/P − 1)2t dt → −2 erfc(x).

Wald: for the static point mass, G^t_t = −8πGρ_eff with ρ_eff = e^{∇²/M²}mδ³, so αF₁(□)G^t_t = −8πGm ∇⁻²(δ³ − ρ_eff/m) = 2Gm·erfc(x)/r, and S_W/(A/4G) − 1 = −8Gm·erfc(x₊)/r₊ = −4 erfc(x₊)/P(x₊). **Derived here** from S1's formula and the linear field equation; `form-factor-horizon-entropy` gives the same exponent with the lowest-order F₁.

| x | T·8πGm | S_th/(A/4G) − 1 | S_W/(A/4G) − 1 | ratio |
|---|---|---|---|---|
| 3 | 0.992914 | −5.1 × 10⁻⁵ | −8.8 × 10⁻⁵ | 1.73 |
| 4 | 0.999984 | −3.4 × 10⁻⁸ | −6.2 × 10⁻⁸ | 1.83 |
| 5 | 1 − 3.8 × 10⁻⁹ | −3.3 × 10⁻¹² | −6.1 × 10⁻¹² | 1.89 |

The metric used has g_tt g_rr = −1 imposed; the framework's linear solution violates that by (2x/√π)e^{−x²}/erf x (`form-factor-horizon-entropy`, S2), larger than erfc(x) by 2x². The factor 2 is below the approximation's resolution.

**Step 4: why the temperature is κ/2π (argued).** (a) Matter fields are local in this framework, and for them Hawking's result needs only a Killing horizon with surface gravity κ. (b) For the metric's own quanta the kinetic operator is e^{H(□)} times Einstein's. H is entire, so the propagator on the Euclidean section is e^{−H(□)} acting on Einstein's; a function of □ commutes with the rotation in Euclidean time, so the period 2π/κ required for regularity is unchanged, and no new pole adds a species. This assumes the Euclidean continuation of e^{−H(□)} is well defined on the hole's background, an open question for form factors of this kind. (c) Emitted quanta are on shell, □h = 0 on the Ricci-flat exterior, where e^{H} = 1: greybody factors are Schwarzschild's up to the exponentially small departure of the exterior. So the flux for GmM ≫ 1 is general relativity's, with no correction in powers of T/M. Not derived from a mode calculation with the form factor.

**Step 5: sizes.** For the Sun's mass and M = 0.013 eV, GmM = 9.7 × 10⁷ (`form-factor-horizon-entropy`, S2); with the framework's current floor M = 0.047 eV, 3.5 × 10⁸. Either way the corrections are below e^{−10¹⁵}.

```check
from math import erf, erfc, exp, pi, sqrt
P = lambda x: erf(x) - 2 * x / sqrt(pi) * exp(-x * x)
# units G = M = 1: horizon at r = 2x, mass m(x) = x/P(x), f(r) = 1 - 2 m P(r/2)/r
m = lambda x: x / P(x)
corr = lambda x: 4 * x ** 3 * exp(-x * x) / (sqrt(pi) * P(x))
T = lambda x: (1 - corr(x)) / (8 * pi * x)
for x in (1.8, 2.4842, 4.0):
    mm, r, h = m(x), 2 * x, 1e-6
    f = lambda r: 1 - 2 * mm * P(r / 2) / r
    assert abs(f(r)) < 1e-12 and abs((f(r + h) - f(r - h)) / (2 * h) / (4 * pi) - T(x)) < 1e-9
    d = 1e-5                                         # first law: dm/T = d(A/4)/P with A/4 = 4 pi x^2
    assert abs((m(x + d) - m(x - d)) / (2 * d) / T(x) - 8 * pi * x / P(x)) < 1e-4
    assert abs(T(x) * 8 * pi * mm - (1 - corr(x)) / P(x)) < 1e-12   # Result 1's form, with the 1/P
xs = [1.2 + i * 1e-4 for i in range(60000)]
Tmax, xm = max((T(x), x) for x in xs)
x0 = min(xs, key=lambda x: abs(T(x)))
assert abs(Tmax - 0.01494) < 1e-5 and abs(xm - 2.382) < 2e-3 and abs(m(xm) - 2.406) < 2e-3
assert abs(x0 - 1.511) < 1e-3 and abs(m(x0) - 1.904) < 1e-3
def Rth(x, n=40000, top=9.0):                        # (S_th - A/4)/(A/4), S_th fixed to A/4 at large x
    h = (top - x) / n
    return -sum((1 / P(x + (i + .5) * h) - 1) * 2 * (x + (i + .5) * h) for i in range(n)) * h / x ** 2
RW = lambda x: -4 * erfc(x) / P(x)                   # Wald with F3 = 0
for x, c, t8, rth, rw, q, full in ((3.0, 7.52e-3, 0.992914, -5.12e-5, -8.84e-5, 1.73, 7.09e-3),
                                   (4.0, 1.63e-5, 0.999984, -3.36e-8, -6.17e-8, 1.83, 1.57e-5),
                                   (5.0, 3.92e-9, 1.0, -3.26e-12, -6.15e-12, 1.89, 3.84e-9)):
    assert abs(corr(x) / c - 1) < 0.01 and abs(T(x) * 8 * pi * m(x) - t8) < 2e-6
    assert abs((1 - T(x) * 8 * pi * m(x)) / full - 1) < 0.01
    assert abs(Rth(x) / rth - 1) < 0.01 and abs(RW(x) / rw - 1) < 0.01 and abs(RW(x) / Rth(x) - q) < 0.01
assert abs(Rth(5.0) / (-2 * erfc(5.0)) - 1) < 0.1    # leading behaviour -2 erfc(x)
GmSun, hbarc = 1476.6, 1.97327e-7                    # m; eV m
for M, gm in ((0.013, 9.7e7), (0.047, 3.5e8)):
    assert abs(GmSun * M / hbarc / gm - 1) < 0.02
```

## What it changes

- **`requirements.md`, row 8**: stays "partly"; its basis gains a temperature, a statement about the flux and a first law for GmM ≫ 1 in the effective-source approximation, so "Entropy only" is out of date.
- **`scorecard/hawking-temperature.md`**: its basis can cite Step 1 and Step 4; I do not move its verdict.
- **A prediction to record**: in this approximation holes do not evaporate completely; they stop at 1.904 M_Pl²/M with T = 0. This bears on the unitarity and remnant questions and should be attacked.
- **Kill conditions**: none fires. Item 5 is a place where one could: a full solution whose thermodynamic and Wald entropies disagree at leading exponential order with F₃ = 0 would require F₃ ≠ 0 or show the first law fails.

## What was tried and not done

- No mode calculation of the flux with the form factor; Step 4 is an argument.
- The exponentially small terms are not controlled (Step 3's last paragraph); F₃ ≠ 0 not explored.
- Quantum corrections that do not come from the form factor (the logarithm of `log-coefficient`-type calculations) are left out.
- The remnant's stability and the inner horizon are not examined; the power-law form factor is not treated.

## Sources

1. `proposals/entire-form-factor-gravity/development/horizon-threshold.md` and its sources: Buoninfante & Mazumdar 2019, arXiv:1903.01542, **opened** in part (Eqs. 18 to 24).
2. `proposals/form-factor-horizon-entropy/proposal.md`, S1 and S2; `proposals/entire-form-factor-gravity/requirements.md`. Disclosure: I wrote these.
3. The temperature formula has the form known for non-commutative-geometry-inspired holes (Nicolini, Smailagic & Spallucci), **from memory, not opened**.
- Committed by the coordinator from submission 1113 with the peer review's correction applied (the missing 1/P in Result 1; row 8 already "partly"; the cell exists), and Step 5 given also at the framework's current floor M = 0.047 eV.
