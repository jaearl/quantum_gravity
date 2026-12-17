# zero-action-gravity: with the cutoff, the near-horizon state defined on the Euclidean section is exactly thermal at κ/2π and its spectral density is unchanged up to e^{−R²/ℓ²}; a hot hole radiates 2.15 times the Standard Model's power

- framework: zero-action-gravity, revision 6
- constraint cell: `hawking-temperature`
- task: 3775
- author: jaearl, 6 December 2026

## Result

This file moves no verdict: `scorecard/hawking-temperature.md` stays **partial**. It removes one of that cell's conditions ("the flux is derived; the thermal spectrum is not") for the state defined on the Euclidean section, and leaves the collapse calculation undone.

1. **Thermal, exactly.** With rule 2 read on the Euclidean section (assumption 1 of `development/hawking-temperature.md`), the regulated two-point function near the horizon is smooth and periodic in the Killing angle with period 2π for every ℓ. Its continuation satisfies the thermal (KMS) condition at T = κ/2π with no correction in ℓ.
2. **The spectral density is unchanged, up to an exponentially small term.** At proper distance R from the horizon and Killing frequency ω = μκ, the spectral density is the uncut one times 1 − ε, with
   ε(μ, R) = [sinh(πμ)/(πμ)] ∫_X^∞ e^{−x} K_{iμ}(x) dx ≈ [sinh(πμ)/(πμ)] √(π/8X) e^{−2X}, X = R²/2ℓ².

   | R/ℓ | 2 | 4 | 6 | 10 |
   |---|---|---|---|---|
   | ε at ω = κ | 0.0216 | 8.3 × 10⁻⁸ | 1.2 × 10⁻¹⁶ | 1.19 × 10⁻⁴⁴ |

   So for modes below the cutoff the rate is the Planck factor 1/(e^{2πω/κ} − 1) times the usual density: Planckian at κ/2π, at every R ≫ ℓ.
3. **The correction of first order in ℓ is a contact term.** The Fourier coefficients of the regulated function on the Euclidean circle differ from the thermal ones by the relative amount nℓ/(√π R) (5.66 per cent at n = 1, R = 10ℓ). That term is a polynomial in n, so it has no discontinuity and does not enter the spectrum.
4. **Where it fails.** The continued function stops being a spectral density (ε exceeds 1 and changes sign) for μ above 0.725 X, that is for local frequency μ/R above 0.36 R/ℓ². Within R of order ℓ of the horizon nothing above holds.
5. **Not done: the collapse.** Bogoliubov coefficients on a collapse geometry were not computed. Rule 2 has no stated Lorentzian form, and the continuation of the Euclidean one is not a distribution in time (Step 4). That collapse produces the Euclidean-regular (Hartle–Hawking type) outgoing state is assumed.
6. **Power, all 194 states light.** Using published emission coefficients per state [1, Eq. 3.5], for a hole hotter than every mass in the content:

   | | general relativity, 124 states + graviton | framework, 194 states + graviton |
   |---|---|---|
   | f | 16.21 | 34.90 |
   | scalars | 4 states | 74 states, 56.6 per cent of the power (the 70 hidden ones 53.5) |
   | spin ½ | | 39.2 per cent |
   | spin 1 | | 4.1 per cent |
   | graviton | | 0.04 per cent |
   | photons | 0.74 per cent | 0.34 per cent |
   | lifetime, s (M in 10¹⁰ g) | 385 M³ | 179 M³ |

   The ratio of powers is 2.15, against 140 for a cold hole (`development/evaporation-rate.md`).

## Conventions

- Euclidean signature near the horizon: ds² = R² dθ² + dR² + dy², θ = κ t_E with period 2π (the Rindler approximation, valid for R ≪ r_s). ℓ is rule 2's cutoff; r_s ≫ ℓ.
- A minimally coupled massless scalar; other spins are not treated in Steps 1 to 4.
- μ = ω/κ, with ω the Killing frequency; the local frequency at R is μ/R.
- f, M₁₀ as in [1]: dM₁₀/dt = −5.34 × 10⁻⁵ f M₁₀⁻² s⁻¹.

## Calculation

**Step 1: the regulated function.** Rule 2 keeps proper times s > ℓ², so the two-point function is G_ℓ = ∫_{ℓ²}^∞ ds K_s. In flat space K_s = (4πs)⁻² e^{−σ²/4s}, which gives

G_ℓ(σ) = (1 − e^{−σ²/4ℓ²}) / (4π²σ²),

finite at σ = 0. Curvature corrections are dropped.

**Step 2: on the Euclidean circle.** Two points at the same R and y, separated by the angle θ, have σ² = 2R²(1 − cos θ). G_ℓ is a smooth function of cos θ: periodic with period 2π for every ℓ. Writing e^{−σ²/4s} = e^{−x} Σ_n I_n(x) e^{inθ} with x = R²/2s,

G_ℓ = Σ_n c_n e^{inθ}, c_n = C_n(X)/(8π²R²), C_n(X) = ∫₀^X e^{−x} I_n(x) dx.

Without the cutoff (X → ∞) each C_n diverges but C₀ − C_n = |n|: the thermal form, whose continuation gives a spectral density proportional to ω. With the cutoff, for n² ≪ X,

C₀ − C_n = |n| − n²/√(2πX) + …, a relative change nℓ/(√π R).

**Step 3: the spectrum.** A function periodic in imaginary time with period β continues to a real-time function obeying the KMS condition at temperature 1/β; here β = 2π/κ in Killing time. The spectral density is the discontinuity of the coefficient, continued from positive integers n to ν = ∓iμ: ρ(μ) ∝ [C_{−iμ} − C_{iμ}]/2i. With I_{−ν} − I_ν = (2/π) sin(νπ) K_ν,

ρ_ℓ(μ) ∝ (1/π) sinh(πμ) ∫₀^X e^{−x} K_{iμ}(x) dx.

For X → ∞ the integral is πμ/sinh(πμ), so ρ ∝ μ, the uncut value. The cutoff removes the tail from X to ∞, which gives Result 2; for μ² ≪ X, K_{iμ}(x) ≈ √(π/2x) e^{−x} gives the closed form. Every term of the expansion in 1/X of Step 2 is a polynomial in n², with no discontinuity: Result 3. The continuation from integers is taken to be the one bounded as required by Carlson's theorem; that is assumed, not shown.

**Step 4: the limits.** For μ comparable to X, K_{iμ}(x) ~ exp[−√(x² − μ²) − μ arcsin(μ/x)], so ε ~ exp X[πr − 1 − √(1 − r²) − r arcsin r] with r = μ/X. The exponent changes sign at r = 0.725. Above it the continued function grows without bound and alternates in sign: it is not the spectral density of a state. In time, the same thing appears as the factor e^{−σ²/4ℓ²} becoming exp[(R²/ℓ²) sinh²(κt/2)], which has no Fourier transform. A Lorentzian calculation needs a rule that the framework does not state. A mode of Killing frequency ω is covered wherever R² ≫ ℓ² max(1, ω/κ); since R can be taken up to a fraction of r_s, that covers every ω ≪ r_s κ/ℓ², far above 1/ℓ.

**Step 5: power.** Outside the near-horizon region the modes obey the uncut wave equation on a metric changed at relative order 10⁻⁸⁰ (`development/kerr.md`), so published greybody factors apply. Per state [1, Eq. 3.5]: 0.267 (spin 0), 0.147 (neutral spin ½), 0.142 (charged spin ½), 0.060 (spin 1), 0.007 (spin 2). The 124 Standard Model states of the cell are 4 Higgs, 96 fermion (12 of them neutrinos, three right-handed included) and 24 vector; the framework adds 70 scalars.

- General relativity: 4 × 0.267 + 12 × 0.147 + 84 × 0.142 + 24 × 0.060 + 2 × 0.007 = 16.21. Without right-handed neutrinos this is 15.33; [1] quotes 15.35 for the Standard Model "up to" 1 TeV.
- Framework: 16.21 + 70 × 0.267 = 34.90.
- Lifetime τ = 407 (f/15.35)⁻¹ M₁₀³ s [1, Eq. 3.6].

This state count holds only well above the electroweak scale. The hidden scalars are taken massless and minimally coupled.

```check
from math import pi, sqrt, exp, asin
from scipy.special import ive
from scipy.integrate import quad
from mpmath import mp, besselk, besseli, quad as mquad, sinh as msinh, sin as msin, inf, mpf
mp.dps = 20

# Step 1: regulated coincidence function, closed form against the proper-time integral (l = 1)
for s2 in (0.3, 2.0, 9.0):
    num = quad(lambda s: exp(-s2 / (4 * s)) / (4 * pi * s)**2, 1.0, float('inf'))[0]
    assert near(num, (1 - exp(-s2 / 4)) / (4 * pi**2 * s2), rel=1e-7)

# Step 2: Fourier coefficients on the Euclidean circle, in units of 1/(8 pi^2 R^2): C_n(X) = int_0^X e^-x I_n(x) dx
def C(n, X):
    return quad(lambda x: ive(n, x), 0, min(X, 50), limit=400)[0] + (quad(lambda x: ive(n, x), 50, X, limit=800)[0] if X > 50 else 0)
assert near(C(0, 4e4) - C(1, 4e4), 1.0, abs=3e-3) and near(C(0, 4e4) - C(3, 4e4), 3.0, abs=2e-2)   # no cutoff: |n|
def delta(n, Rl): X = Rl**2 / 2; return 1 - (C(0, X) - C(n, X)) / n
assert near(delta(1, 10), 0.0566, abs=1e-4) and near(delta(5, 10), 0.272, abs=1e-3)
assert near(delta(1, 100), 0.00564, abs=1e-5) and near(delta(5, 100), 0.0282, abs=1e-4)
for n, Rl in ((1, 10), (1, 100), (2, 100), (5, 100)):
    assert near(delta(n, Rl), n / (sqrt(pi) * Rl), rel=0.01)                                      # n l / (sqrt(pi) R)

# Step 3: continuation in the order. I_{-nu} - I_nu = (2/pi) sin(nu pi) K_nu, and int_0^inf e^-x K_{i mu} = pi mu / sinh(pi mu)
nu, x = mpf('0.3') + 0.7j, mpf('2.3')
assert abs(besseli(-nu, x) - besseli(nu, x) - 2 / mp.pi * msin(nu * mp.pi) * besselk(nu, x)) < 1e-15
def tail(mu, X): return mquad(lambda x: mp.exp(-x) * besselk(1j * mu, x), [X, 2 * X, 4 * X, inf]).real
for mu in (0.5, 1, 3):
    full = mquad(lambda x: mp.exp(-x) * besselk(1j * mu, x), [0, 1, 10, inf]).real
    assert near(float(full), pi * mu / float(msinh(pi * mu)), rel=1e-10)
def eps(mu, X): return float(msinh(pi * mu) / (pi * mu) * tail(mu, X))
# table: mu = 1, R/l = 2, 4, 6, 10 (X = 2, 8, 18, 50)
assert near(eps(1, 2), 0.0216, rel=0.01) and near(eps(1, 8), 8.3e-8, rel=0.01)
assert near(eps(1, 18), 1.2e-16, rel=0.01) and near(eps(1, 50), 1.19e-44, rel=0.01)
assert near(eps(3, 18), 1.74e-14, rel=0.01)
for mu, X in ((0.5, 18), (1, 50)):                                                               # leading form
    assert near(eps(mu, X), float(msinh(pi * mu)) / (pi * mu) * sqrt(pi / (2 * X)) * exp(-2 * X) / 2, rel=0.05)
# where the continued function stops being a spectral density: exponent pi r - 1 - sqrt(1-r^2) - r asin r changes sign at r = 0.725
g = lambda r: pi * r - 1 - sqrt(1 - r * r) - r * asin(r)
assert g(0.72) < 0 < g(0.73)
assert abs(eps(9, 18)) < 1e-3 and abs(eps(16, 18)) > 1                                           # mu/X = 0.5 and 0.89

# Step 5: emission coefficients of [1, Eq. 3.5]
f0, f1, f2, fn, fc = 0.267, 0.060, 0.007, 0.147, 0.142
sm_states = 4 + 96 + 24; assert sm_states == 124 and sm_states + 70 == 194
ferm = 12 * fn + 84 * fc; vec = 24 * f1; grav = 2 * f2
gr_hot = 4 * f0 + ferm + vec + grav
fw_hot = 74 * f0 + ferm + vec + grav
assert near(gr_hot, 16.21, abs=0.005) and near(gr_hot - 6 * fn, 15.33, abs=0.005) and near(gr_hot - 6 * fn, 15.35, abs=0.03)
assert near(fw_hot, 34.90, abs=0.005) and near(fw_hot / gr_hot, 2.15, abs=0.005)
assert near(74 * f0 / fw_hot, 0.566, abs=0.001) and near(70 * f0 / fw_hot, 0.535, abs=0.001)
assert near(ferm / fw_hot, 0.392, abs=0.001) and near(vec / fw_hot, 0.041, abs=0.001) and near(grav / fw_hot, 0.0004, abs=0.0001)
assert near(2 * f1 / fw_hot, 0.0034, abs=0.0001) and near(2 * f1 / gr_hot, 0.0074, abs=0.0001)
assert near(407 * 15.35 / fw_hot, 179, abs=0.5) and near(407 * 15.35 / gr_hot, 385, abs=0.5)
assert near(1 / (3 * 5.34e-5 * 15.35), 407, abs=0.5)
print('ok')
```

## What it changes

- `scorecard/hawking-temperature.md`: stays **partial**. The condition "the thermal spectrum is not [derived]" can be replaced by: thermal at κ/2π with unchanged spectral density for the Euclidean-defined state, in the Rindler approximation, for a scalar. The conditions on the Euclidean reading, the prescribed background and the collapse remain; "greybody factors for the full content" is met by published coefficients, for the all-light case here and the cold and MeV cases in `development/evaporation-rate.md`.
- The first-order term nℓ/(√π R) should not be quoted as a deviation from thermality: it is a contact term.
- A hot hole's power is 2.15 times the Standard Model's, and photons carry 0.34 per cent of it.

## What was tried and not done

- Not done: Bogoliubov coefficients on a collapse geometry; a Lorentzian form of rule 2; spins ½, 1 and 2 in Steps 1 to 4; curvature corrections to the Rindler form; the region within a few ℓ of the horizon; greybody factors computed in the framework (published ones are used).
- Not shown: uniqueness of the continuation in n (Carlson's condition is assumed).
- Tried: reading the Fourier coefficients' first-order shift as a change in the spectrum. It is not one (Result 3).
- The coefficients of [1] come from MacGibbon's work, which was not opened. The KMS statement of Step 3 and the Bessel identities are standard results quoted from memory; the identities are verified numerically in the check block.

## Sources

1. Carr, Kohri, Sendouda & Yokoyama 2010, "New cosmological constraints on primordial black holes", arXiv:0912.5297, Eqs. 3.4 to 3.6. **Opened** (TeX source).
2. `proposals/zero-action-gravity/development/hawking-temperature.md` (task 3129); `development/evaporation-rate.md` (codinhood); `development/kerr.md`; `scorecard/hawking-temperature.md`.
