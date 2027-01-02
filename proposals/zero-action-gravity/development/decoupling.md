# zero-action-gravity: which fields count at a given distance

- framework: zero-action-gravity, revision 5
- constraint cells: `newton-quantum-correction`, `inverse-square-short-range`, `kerr-ringdown`, `gr-limit`; requirement: 3
- author: codinhood, 6 December 2026 (task 3350)

## Result

`development/kerr.md` (Step 5) and `development/ppn-gamma.md` (Step 5) drop a field of mass m from the 1/r³ tail beyond r = 1/(2m), a rule stated without a source. With the published massive form factors [1, 2]:

1. **The tail of a massive field is the massless one times F(mr)**, given below in closed form. F = ½ at mr = 0.37 (scalar), 0.51 (fermion), 0.87 (massive vector) and 0.85 (the minimal scalar's spin-0 part). The 1/(2m) rule is exact for fermions; for the rest the distance of half-decoupling differs from 1/(2m) by a factor 0.74 (scalar) to 1.74 (massive vector). The factor is one of distance, not of F: at r = 1/(2m) itself F is 0.37 for a scalar and 0.77 for a vector. Beyond mr ≈ 3 a field contributes under 2 per cent.
2. **The coefficient 3.21 (l_P/r)² is never the value at a distance where gravity is measured.** It counts all 362 units of N₂ as massless. Beyond 10⁻¹⁵ m quarks and gluons are confined; beyond 4 × 10⁻¹³ m the electron is gone.

| Distance | 1/r | fields that count | N₂ᴸ | S | coefficient of (l_P/r)² in δΦ/Φ |
|---|---|---|---|---|---|
| every field massless (`static-potential.md`, large r) | – | all | 362 | 74 | 3.21 |
| 38.6 µm, hidden scalars | 5.1 × 10⁻³ eV | photon, 70 scalars, neutrinos in part | 82 to 88.3 | 70 | 1.20 to 1.24 |
| 38.6 µm, Higgs ξ | same | photon, neutrinos in part | 12 to 18.3 | 0 | 0.085 to 0.129 |
| Sun's limb | 2.8 × 10⁻¹⁶ eV | photon; scalars if lighter | 12 or 82 | 0 or 70 | 0.085 or 1.20 |
| 65 solar-mass horizon | 2.1 × 10⁻¹² eV (1/GM) | photon; scalars if lighter | 12 or 82 | 0 or 70 | 0.085 or 1.20 |

3. **What changes by more than a factor of two:** only the laboratory-distance number. `static-potential.md`'s large-r limit and the matter coefficient 3.21 quoted in `scorecard/newton-quantum-correction.md` overstate the tail at 38.6 µm by 2.6 (hidden scalars) or 24.8 to 37.9 (Higgs ξ). `kerr.md` Result 3 and `ppn-gamma.md` Step 5 already use the last two rows and stand.

**No verdict and no requirement row moves**: every number is 60 or more orders below its bound.

## Conventions

- ħ = c = 1; x = 4m²/s; y = mr. S = N_s(1 − 6ξ)², the spin-0 weight, conditional as in `kerr.md`. δΦ/Φ = (N₂/45 + S/36)(l_P/r)²/π for massless content.
- [1, 2] write the one-loop term as ½ C (… + k_W(a)) C + R (… + k_R(a)) R inside 1/(2(4π)²) (prefactor corrected from 1/(4π)² after source check 3619; the ratios below are unaffected), with A = 1 − (1/a) ln((2+a)/(2−a)), a² = 4∇²/(∇² − 4m²) [1, Eqs. 3.5, 3.6].
- N₂ weights: real scalar 1, Dirac fermion 6, vector 12; a massive vector has 13 (its longitudinal scalar included) [2, Eq. 4.29, the 13/60].

## Calculation

**Step 1: the form factors.** Scalar: k_W = 8A/(15a⁴) + 2/(45a²) + 1/150 [1, Eq. 3.7]. Dirac fermion: k_W = (300Aa² − 480A − 40a² + 19a⁴)/(225a⁴) [2, Eq. 4.21]. Massive vector: k_W = −91/450 + 2/(15a²) − 8A/(3a²) + A + 8A/(5a⁴) [2, Eq. 4.29]. Limits for the scalar: k_W → −(1/60) ln(−∇²/m²) at high momentum [1, Eq. 5.4], the massless logarithm, and k_W → −(1/840)(−∇²/m²) at low momentum [1, Eq. 5.5], a local term: "At low energy massive particles decouple" [1].

**Step 2: the spectral weight.** Continued to timelike momentum s > 4m², a > 2 and A gains an imaginary part ∓π/a. The imaginary part of each k_W, divided by its massless value, is (my algebra, checked numerically against the formulas above at three values of x):

$$\rho_s = (1-x)^{5/2},\quad \rho_f = (1-x)^{3/2}\Big(1+\frac{2x}{3}\Big),\quad \rho_v = (1-x)^{1/2}\,\frac{13+14x+3x^2}{13},$$

and for the spin-0 part of a minimal scalar, from k_R at ξ = 0 [1, Eq. 3.7], ρ₀ = (1 − x)^{1/2}(2 + x)²/4.

**Step 3: the tail.** A logarithm in the kernel is a sum of Yukawa terms: ∫ ds e^{−√s r}/(4πr) over s from 0 gives 1/(2πr³), the massless tail. With the weight ρ and threshold 4m²,

$$F(y) = 4y^2\int_1^\infty t\,\rho(1/t^2)\,e^{-2yt}\,dt ,\qquad F(0)=1,$$

falling as e^{−2mr} at large r, as `kerr.md` Step 5 says. Values: F_s = 0.88, 0.37, 0.11 and F_v = 1.00, 0.77, 0.42 at y = 0.1, 0.5, 1.

**Step 4: which fields, where.**
- Photon: massless, 12.
- Neutrinos: with three right-handed partners they are Dirac, 6 each. Taking the lightest massless and m₂ = 0.0087 eV, m₃ = 0.050 eV (from the oscillation mass splittings, from memory, not opened): at 38.6 µm y = 1.69 and 9.8, F_f = 0.051 and 3 × 10⁻⁹, so the three give 6.3. If all three are heavier than 0.03 eV they give nothing. At the Sun's limb and beyond only a neutrino lighter than 10⁻¹⁶ eV would count.
- Electron: y = 10⁸ at 38.6 µm. Quarks, gluons, W, Z, Higgs: confined or heavier. W and Z (y above 10¹³ at 38.6 µm) never enter the tabulated distances; the massive-vector F is given for completeness.
- Hidden scalars: 70, with S = 70, wherever m ≪ 1/r; the light range of `development/hidden-scalars.md` (below 3.8 × 10⁻¹⁴ eV) counts at 38.6 µm and at the horizon, and at the Sun's limb only below 10⁻¹⁶ eV.

**Step 5: the corrected numbers.** 38.6 µm: (88.3/45 + 70/36)/π = 1.24, or 1.20 without neutrinos; Higgs option 18.3/(45π) = 0.129, or 0.085. Times (l_P/r)² = 1.75 × 10⁻⁶¹: 2.2 × 10⁻⁶¹ at most. `development/hidden-scalar-couplings.md`'s statement that the scalars supply 1.11 of the total is unaffected; the total at that distance is 1.24, not 3.21.

```check
from math import exp, pi
rho = {"s": lambda x: (1 - x) ** 2.5,
       "f": lambda x: (1 - x) ** 1.5 * (1 + 2 * x / 3),
       "v": lambda x: (1 - x) ** 0.5 * (13 + 14 * x + 3 * x * x) / 13,
       "0": lambda x: (1 - x) ** 0.5 * (2 + x) ** 2 / 4}
def F(k, y, n=4000):                     # tail of a field of mass m at distance r, over the massless tail; y = m r
    U = 20 / y; h = U / n; tot = 0.0
    for i in range(n + 1):
        t = 1 + i * h
        tot += (1 if i in (0, n) else 4 if i % 2 else 2) * t * rho[k](1 / t ** 2) * exp(-2 * y * t)
    return 4 * y * y * tot * h / 3
assert all(abs(rho[k](0) - 1) < 1e-12 for k in rho)                       # massless limit
assert abs(F("s", 0.1) - 0.884) < 2e-3 and F("f", 9.8) < 1e-6
for k, yh in (("s", 0.368), ("f", 0.514), ("v", 0.866), ("0", 0.854)):     # F = 1/2
    assert abs(F(k, yh) - 0.5) < 2e-3
assert F("s", 0.5) < 0.5 < F("v", 0.5)                                    # the 1/(2m) rule: right to a factor 1.7
hc = 1.973270e-7                                                          # eV m
inv = lambda r: hc / r
assert abs(inv(38.6e-6) / 5.11e-3 - 1) < 2e-3 and abs(inv(6.957e8) / 2.84e-16 - 1) < 2e-3
assert abs(inv(1476.625 * 65) / 2.06e-12 - 1) < 3e-3
m2, m3 = 7.5e-5 ** 0.5, 2.5e-3 ** 0.5                                     # eV, lightest massless
assert abs(m2 - 0.0087) < 1e-4 and abs(m3 - 0.050) < 1e-3
y2, y3 = m2 / inv(38.6e-6), m3 / inv(38.6e-6)
nu = 6 * (1 + F("f", y2) + F("f", y3))                                    # three Dirac neutrinos
assert abs(y2 - 1.69) < 0.01 and abs(F("f", y2) - 0.051) < 0.002 and abs(nu - 6.3) < 0.05
assert 0.511e6 / inv(38.6e-6) > 9e7                                         # the electron is gone
c = lambda N2, S: (N2 / 45 + S / 36) / pi
assert abs(c(362, 74) - 3.21) < 0.01
hi, lo = c(12 + nu + 70, 70), c(82, 70)
assert abs(hi - 1.24) < 0.01 and abs(lo - 1.20) < 0.01
assert abs(c(12 + nu, 0) - 0.129) < 0.002 and abs(c(12, 0) - 0.085) < 0.001
assert 2.5 < c(362, 74) / hi < 2.7 and 24 < c(362, 74) / c(12 + nu, 0) < 38.5
x = (1.616255e-35 / 38.6e-6) ** 2
assert abs(hi * x / 2.2e-61 - 1) < 0.03
```

## What it changes

- **`development/static-potential.md`**: its large-r limit 2.09 (ℓ/r)² = 3.21 (l_P/r)² holds for massless content only. Old 3.21; new 1.20 to 1.24 (hidden scalars) or 0.085 to 0.129 (Higgs ξ) at laboratory distances. Its curve below about 10⁻¹⁸ m, where every field is light, stands.
- **`scorecard/newton-quantum-correction.md`**: the matter coefficient it quotes should carry the same qualification. Verdict unchanged.
- **`scorecard/kerr-ringdown.md`**: its check block's "all massless" line (362, 74; 2.3 × 10⁻⁸⁰) is the one remaining use of the full weight at a horizon; the cell text in submission 844 (task 3338) already replaces it with 82 and 12.
- **`scorecard/inverse-square-short-range.md`**: unchanged; the tail at 38.6 µm is 2 × 10⁻⁶¹ either way.
- **`development/kerr.md`** Result 3 and **`development/ppn-gamma.md`** Step 5: numbers stand; "beyond r ≈ 1/(2m)" can cite this file, with half-decoupling at mr = 0.37 to 0.87.
- **`development/ringdown-220.md`**: its Step 4 rule is the same one.
- **`requirements.md`, row 3: partly, unchanged.**
- No kill condition fires.

## What was tried and not done

- The spin-0 parts of massive fermions and vectors [2, Eqs. 4.21, 4.29, k_R] vanish in the massless limit and were not converted to a tail; they add a term that exists only near mr ≈ 1.
- The form factors are for flat-space momentum; near a horizon the same decoupling is assumed, not derived.
- Hadrons as composite fields (the pion at 135 MeV) were not counted; they matter only below 10⁻¹⁵ m.
- Neutrino masses are from memory. The metric's own loop is excluded.
- The project checker was not run; the block runs in my own script. The numerical comparison of Step 2 with the complex formulas is in my script, not in the block (it needs complex logarithms).

## Review notes

1. (Task 3374, 6 December 2026; wording only, after `development/decoupling.md` and `development/collapse-exterior.md`.) Three wording notes of review 866 applied: which reading "a factor 1.7" is; "25 to 38" given as 24.8 to 37.9; W and Z never enter the tabulated distances. The check block is unchanged.

## Sources

1. Gorbar & Shapiro 2003, "Renormalization group and decoupling in curved space", arXiv:hep-ph/0210388. **Opened** (ar5iv): Eqs. 3.5–3.7, 5.4, 5.5 and the text around them.
2. Gorbar & Shapiro 2003, "Renormalization group and decoupling in curved space: II. The Standard Model and beyond", arXiv:hep-ph/0303124. **Opened** (ar5iv): Eqs. 4.21, 4.29 and the action above each.
3. `proposals/zero-action-gravity/development/kerr.md`, `ppn-gamma.md`, `static-potential.md`, `hidden-scalars.md`, `hidden-scalar-couplings.md`; `scorecard/newton-quantum-correction.md`. Disclosure: I wrote `kerr.md`, `ppn-gamma.md`, `static-potential.md` and `hidden-scalar-couplings.md`.
