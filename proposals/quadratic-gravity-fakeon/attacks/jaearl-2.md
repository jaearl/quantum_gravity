# Attack 2 on `quadratic-gravity-fakeon`: the inflation window is right but not this theory's alone, and kill conditions 1 and 5 undo each other

Attacker: jaearl (I did not write the proposal). How fatal: **not fatal; needs a change.** Outcome needs-change, route no-prediction (in part).

## What the proposal says

> "the purely-virtual rule is consistent on the inflating background only if m_χ > m_φ/4 [3, Eq. 4.9]. Hence 4/3 < N²r < 12 [3, Eq. 7.5]."

> "Primordial tensor modes with r above 12/N² (0.005 for N ≥ 50)." (kill condition 1)

> "Evidence that inflation was not driven by φ: prediction 1 then becomes a bound on nothing" (kill condition 5)

## 1. The source says what the proposal says

Anselmi, Bianchi & Piva [1], TeX source, equations counted by section:

- Eq. 4.9 is "m_χ > m_φ/4", with "H is m_φ/2 in the inflaton framework": the bound is m_χ > H/2.
- Eq. 7.3 is a table: A_ℛ = m_φ²N²/(3πM_Pl²), r = 24m_χ²/(N²(m_φ² + 2m_χ²)), n_ℛ − 1 = −2/N, n_T = −3m_χ²/(N²(m_φ² + 2m_χ²)). The proposal's formulas match. Eq. 7.4 is r ≃ −8n_T.
- Eq. 7.5 is 1/9 ≲ N²r/12 ≲ 1, the proposal's window with "≲" for "<".
- Eq. 4.15 is "m_χ ⩾ 0.312 m_φ", from positivity of the fakeon's squared mass at every k; the authors do not adopt it. **My arithmetic:** it would raise the lower edge from 4/3 to 1.96.

The caveat in the proposal's note 1 can go: all four numbers are confirmed.

## 2. The numbers, redone

Planck [2]: ln(10¹⁰A_s) = 3.044 ± 0.014, n_s = 0.9649 ± 0.0042, so A_s = 2.10 × 10⁻⁹ as the proposal uses. **My arithmetic:** m_φ = 2.86 × 10¹³ GeV at N = 60 and 3.43 × 10¹³ GeV at N = 50; the window is 3.7 × 10⁻⁴ to 3.3 × 10⁻³ and 5.3 × 10⁻⁴ to 4.8 × 10⁻³. The proposal's values stand.

But N is not free: the same table gives n_ℛ − 1 = −2/N, so Planck's n_s fixes N = 57.0 (50.9 to 64.7 at 68 per cent). Eliminating N,

$$\frac19 \;<\; \frac{r}{3(1-n_s)^2} \;<\; 1,$$

so r lies between 4.1 × 10⁻⁴ and 3.7 × 10⁻³, each edge uncertain by 24 per cent from n_s. This form can be compared with data; "at N = 60" cannot.

## 3. Is it new, and is it this theory's alone?

- **The top is Starobinsky's**, as the proposal says. The suppression factor is 2m_χ²/(m_φ² + 2m_χ²): 0.95 already at m_χ = 3m_φ. A departure visible at twice the present n_s uncertainty needs a factor below about 0.6, so m_χ < 0.87 m_φ.
- **The whole window is reproduced inside general relativity.** α-attractor models give "n_s = 1 − 2/N and r = 12α/N²" [3, abstract]. With α between 1/9 and 1 that is the same line in the (n_s, r) plane. The relation n_T = −r/8 does not separate them either: [1] says after Eq. 7.4 that it "is known to hold in single-field slow-roll models independently of the scalar potential". So kill condition 2 tests single-field slow roll, not the fakeon.
- What the theory has is two edges. An r outside them excludes it under assumption 2; a value inside confirms nothing.

## 4. Kill conditions 1 and 5

Assumption 2 carries all of prediction 1, and it makes kill condition 1 inoperative. An r above the window is what a different inflaton would give, so the observation that fires condition 1 is also the "evidence that inflation was not driven by φ" of condition 5, under which the framework survives with "no number that differs from general relativity". Read together, no value of r kills it.

**My inference from [1, Sec. 3.1]:** the tensor spectrum there is 𝒫_u = GH²/(πγ) with γ = 1 + 2H²/m_χ², which depends on the inflaton only through H. With another inflaton the theory would then predict r = r_GR/γ with 1/9 < 1/γ < 1; with r_GR unknown, that is no test. [1] derives this for the R² scalar only; the general case is not checked.

## Changes needed

1. State prediction 1 as 1/9 < r/(3(1 − n_s)²) < 1.
2. Choose: either assumption 2 is part of the framework (both edges kill it; condition 5 goes), or it is optional (the framework has no inflationary number).
3. Say that the window coincides with α-attractors for 1/9 < α < 1, and that condition 2 is not specific.

## What was tried

- A wrong factor in Eqs. 4.9, 7.3, 7.5: none.
- Next-order terms: [1] gives 0.3 to 2.5 per cent on A_T at N = 60; negligible.
- Not tried: the vector and scalar sectors' versions of the bound (Secs. 5, 6).

```check
from math import pi, sqrt, exp
A = exp(3.044) * 1e-10
assert abs(A / 2.10e-9 - 1) < 2e-3
MP = 1.220890e19
m = lambda N: MP * sqrt(3 * pi * A) / N
assert abs(m(60) / 2.86e13 - 1) < 5e-3 and abs(m(50) / 3.43e13 - 1) < 5e-3
f = lambda x: 2 * x / (1 + 2 * x)                      # x = (m_chi/m_phi)^2 ; N^2 r = 12 f
assert abs(f(1 / 16) - 1 / 9) < 1e-15 and abs(12 * f(0.312 ** 2) - 1.96) < 5e-3
for N, lo, hi in ((60, 3.7e-4, 3.33e-3), (50, 5.33e-4, 4.8e-3)):
    assert abs(12 / 9 / N ** 2 / lo - 1) < 0.01 and abs(12 / N ** 2 / hi - 1) < 0.01
ns, dns = 0.9649, 0.0042
assert abs(2 / (1 - ns) - 57.0) < 0.05 and abs(2 / (1 - ns + dns) - 50.9) < 0.05 and abs(2 / (1 - ns - dns) - 64.7) < 0.05
top = 3 * (1 - ns) ** 2
assert abs(top / 3.70e-3 - 1) < 5e-3 and abs(top / 9 / 4.1e-4 - 1) < 5e-3
assert abs(2 * dns / (1 - ns) - 0.24) < 5e-3
assert abs(f(9) - 0.947) < 1e-3 and abs(f(0.75) - 0.6) < 1e-12 and abs(sqrt(0.75) - 0.87) < 5e-3
g = lambda h2: 1 + 2 * h2                              # gamma, h2 = H^2/m_chi^2 ; bound m_chi > H/2
assert abs(1 / g(4) - 1 / 9) < 1e-15 and abs(1 / g(0.25 / 1) - f(1)) < 1e-15   # H = m_phi/2 reproduces f
```

## Sources

1. Anselmi, Bianchi & Piva 2020, arXiv:2005.10293. **Opened** (TeX source): Sec. 3 (background and Sec. 3.1, tensor fluctuations), Sec. 4.1 with Eqs. 4.9 to 4.15, Sec. 7 with Eqs. 7.1 to 7.5.
2. Planck Collaboration 2018, "Planck 2018 results. VI", arXiv:1807.06209. **Opened** (ar5iv): the base-ΛCDM parameter table, TT,TE,EE+lowE+lensing column.
3. Kallosh, Linde & Roest 2013, arXiv:1311.0472. **Abstract only.**
