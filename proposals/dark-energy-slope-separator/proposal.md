# The slope of the dark-energy potential: string theory's published lower bounds against a constant Λ, with DESI's 2025 numbers

- id: dark-energy-slope-separator
- kind: note
- status: speculative
- task: 757 (open question: an observable on which two approaches give different numbers)

## The idea
`birefringence-separator` set dark energy aside because "Everpresent Λ has no fixed number". That is the causal-set side only. On the string side there are published numbers: a lower bound on the slope λ = |V′|/V of any positive potential, which forces the equation of state away from −1 today by a computable amount. Every other surveyed approach, and all three frameworks in this repository, carry Λ as a constant: w = −1 exactly. The data that separate them exist (DESI DR2, 2025).

1. Bound λ ≥ 2/√6 (the asymptotic bound of [2] for four dimensions) gives w₀ ≥ −0.90 and w = −0.93 at the best-measured redshift, against −1.
2. DESI + CMB + DES-Y5 supernovae measure w there to ± 0.024. By a two-number Gaussian reading of DESI's result, λ = 0.82 fits better than a constant Λ by Δχ² = 8.0, and both fit worse than DESI's free w₀, w_a by 12 and 20.
3. The stronger published bound, λ ≥ √2, is excluded at more than 4 standard deviations without supernovae.

## Assumptions
1. Dark energy on the string side is one canonically normalised scalar with V ∝ e^(−λφ), frozen by Hubble friction until recently (thawing). [1] argues constant λ is the least constrained case for a given lower bound.
2. Flat universe, matter and the scalar only after z = 1000; Ω_m = 0.31 today (0.30 and 0.32 tried).
3. DESI's posterior in (w₀, w_a) is Gaussian in (w_p, w_a), the pivot value and the slope, which are uncorrelated by construction. A model is compared through its w at the pivot and the slope between z = 0 and the pivot. **A rough reading**: no distance is fitted. It reproduces DESI's Δχ² for a constant Λ (19.7 against 21.0).
4. Units 8πG = 1.

## Mathematical structure
**S1, the string-side bounds (from sources).** [1]: with |V′| ≥ cV, "(1 + w) ≳ 0.15 c²" today, and the 2018 data gave "c < 0.6". [2], in the asymptotic region of field space: (|V′|/V)_∞ ≥ 2/√((d−1)(d−2)), which is 2/√6 = 0.816 for d = 4; its summary also states, "for cosmologies driven by scalar fields", c_asymptotic = 2/√(d−2) = √2. In the interior [2] bounds only the average fall of V. So the numbers apply if the scalar is in the asymptotic region: **assumed**, and the main weakness.

**S2, the equation of state (computed).** With x = φ′/√6, y = √(V/3)/H and N = ln a: x′ = −3x + √(3/2) λy² + (3/2)x(1 + x² − y²), y′ = −√(3/2) λxy + (3/2)y(1 + x² − y²), w = (x² − y²)/(x² + y²). Starting frozen and shooting on Ω_m:

| λ | 0 | 0.6 | 0.816 | 1 | √2 |
|---|---|---|---|---|---|
| 1 + w₀ | 0 | 0.054 | 0.101 | 0.153 | 0.316 |
| w at z = 0.31 | −1 | −0.965 | −0.934 | −0.898 | −0.774 |
| w at z = 0.53 | −1 | −0.975 | −0.951 | −0.924 | −0.824 |
| slope w_a between 0 and 0.31 | 0 | −0.08 | −0.15 | −0.21 | −0.38 |
| χ² (assumption 3) | 19.7 | 13.3 | 11.7 | 14.5 | 60.9 |

1 + w₀ = 0.150 to 0.158 λ² across the table: [1]'s coefficient, recomputed.

**S3, the data [3].** DESI + CMB + DES-Y5: w₀ = −0.752 ± 0.057, w_a = −0.86 (+0.23, −0.20); pivot z = 0.31, w_p = −0.954 ± 0.024. DESI + CMB alone: pivot z = 0.53, w_p = −1.024 ± 0.043. The free fit is preferred to a constant Λ at 4.2σ and 3.1σ.

**S4, the comparison.**
- λ = 0.816 against Λ, at the pivot: −0.934 against −1, a difference of 2.8 of today's errors. The data sit between: 0.8σ from the first, 1.9σ from the second.
- Slope: both miss. The measured w_a is 3.3σ from λ = 0.816 and 4.0σ from Λ. DESI: the favoured w(z) has "a phantom crossing to w < −1 above redshifts z ≃ 0.4", which no scalar of this kind does.
- λ = √2: w = −0.824 at z = 0.53 against −1.024 ± 0.043 (4.6σ); χ² = 61 with supernovae.
- A full fit of this model to DESI's first-year data [4] found λ = 0.60 (+0.38, −0.27), better than Λ by Δχ² = 2.6 only and worse than free w₀, w_a by 10.9; "both models are poorer fits". So assumption 3's 8.0 is an upper estimate until someone fits DR2.

```check
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def run(lam, lny):
    def rhs(N, u):
        x, y = u; s = 1.5 * (1 + x * x - y * y)
        return [-3 * x + np.sqrt(1.5) * lam * y * y + x * s, -np.sqrt(1.5) * lam * x * y + y * s]
    return solve_ivp(rhs, [-7.0, 0], [0.0, np.exp(lny)], rtol=1e-10, atol=1e-13, dense_output=True)
def model(lam, Om=0.31):
    g = lambda q: (lambda u: u[0] ** 2 + u[1] ** 2)(run(lam, q).y[:, -1]) - (1 - Om)
    s = run(lam, brentq(g, -14, -9))
    return lambda z: (lambda u: (u[0] ** 2 - u[1] ** 2) / (u[0] ** 2 + u[1] ** 2))(s.sol(-np.log(1 + z)))
ap = 1 - 1 / 1.31
assert abs(-0.752 - 0.86 * ap + 0.954) < 0.003                       # DESI's pivot value from its w0, wa
assert abs(np.sqrt(0.024 ** 2 + (ap * 0.215) ** 2) - 0.057) < 0.002  # and its error on w0
chi = lambda wp, wa: ((wp + 0.954) / 0.024) ** 2 + ((wa + 0.86) / 0.215) ** 2
rows = {0.0: (0, -1, -1, 0, 19.7), 0.6: (0.054, -0.965, -0.975, -0.08, 13.3), 2 / np.sqrt(6): (0.101, -0.934, -0.951, -0.15, 11.7),
        1.0: (0.153, -0.898, -0.924, -0.21, 14.5), np.sqrt(2): (0.316, -0.774, -0.824, -0.38, 60.9)}
for lam, (d0, w31, w53, wa, c2) in rows.items():
    w = model(lam); a = (w(0.31) - w(0)) / ap
    assert abs(1 + w(0) - d0) < 6e-4 and abs(w(0.31) - w31) < 6e-4 and abs(w(0.53) - w53) < 6e-4 and abs(a - wa) < 6e-3
    assert abs(chi(w(0.31), a) / c2 - 1) < 0.02
    if lam: assert 0.150 < (1 + w(0)) / lam ** 2 < 0.159
for Om in (0.30, 0.32):
    assert abs(model(2 / np.sqrt(6), Om)(0.31) + 0.934) < 0.003
assert abs(19.7 - 11.7 - 8.0) < 0.05 and abs((1 - 0.934) / 0.024 - 2.8) < 0.1
assert abs((0.954 - 0.934) / 0.024 - 0.8) < 0.05 and abs((1 - 0.954) / 0.024 - 1.9) < 0.05
assert abs((0.86 - 0.15) / 0.215 - 3.3) < 0.05 and abs(0.86 / 0.215 - 4.0) < 0.05
assert abs((1.024 - 0.824) / 0.043 - 4.6) < 0.1
assert abs(13.5 - 2.58 - 10.9) < 0.05 and abs((np.sqrt(2) - 0.60) / 0.38 - 2.1) < 0.05
assert abs(2 / np.sqrt(6) - 0.816) < 1e-3 and abs(2 / np.sqrt(2) - np.sqrt(2)) < 1e-12
```

## What it has been checked against
- `constraints/cosmological-constant.md`: uses the same DESI paper for Λ's value; the equation of state is not a test there.
- `survey/string-theory/cosmological-constant.md` (contested): this note puts numbers on its "evolving dark energy" line. `survey/asymptotic-safety/cosmological-constant.md`: Λ a free constant; evolving dark energy "would need, for example, a scalar".
- The repository's frameworks: Λ an input in all three; none has a light scalar.
- Not checked: any fit to distances; curvature; coupling of the scalar to matter.

## How it differs from existing approaches
[1] and [2] give the bounds; [4] fits the model to earlier data. Added: the table for [2]'s two numbers, their comparison with DESI DR2's pivot values, and the reading as a separator between surveyed approaches. Not searched: fits of exponential quintessence to DR2.

## What it predicts
1. String theory with the scalar in the asymptotic region and [2]'s weaker bound: w ≥ −0.934 at z = 0.31, 1 + w₀ ≥ 0.10. Constant-Λ approaches: −1 and 0.
2. [2]'s stronger number √2 is already excluded as a description of today's acceleration (4.6σ).
3. If the phantom crossing is confirmed, both sides fail: neither a constant nor a single canonical scalar crosses w = −1.

## What would kill it as a test
1. **String theory does not commit to the asymptotic region.** In the interior [2] bounds only an average, [1]'s c is a constant of order one with no stated value, and if metastable de Sitter vacua exist (the cell's refs. 1, 3, 6) the string value is w = −1 too.
2. A distance-level fit of λ = 0.82 to DR2 giving no gain over Λ, as [4] found for the first-year data: then today's data do not separate.
3. The supernova calibration at z < 0.1, which DESI names as driving the significance.
4. The scalar coupling to matter or being several fields: w(z) is then not S2's.

## Derived, argued, assumed
Computed: S2, S4's numbers. From sources: S1, S3, [4]'s fit. Assumed: 1 to 3; that the bounds apply to our position in field space.

## Sources
1. Agrawal, Obied, Steinhardt & Vafa 2018, arXiv:1806.09718. **Opened** (TeX source): abstract, the passages on c < 0.6 and on the least constrained trajectory.
2. Bedroya & Vafa 2019, arXiv:1909.11063. **Opened** (TeX source): abstract, the summary of bounds in the introduction, and the asymptotic bound in the section deriving it.
3. DESI Collaboration 2025, arXiv:2503.14738. **Opened** (TeX source): the w₀, w_a results for each data combination, the table of Δχ², the pivot paragraph and the paragraph on phantom crossing.
4. Ramadan, Sakstein & Rubin 2024, arXiv:2405.18747. **Opened** (TeX source): abstract, the table of marginalised parameters.
5. In this repository: `proposals/birefringence-separator/proposal.md`; the survey cells named above.
