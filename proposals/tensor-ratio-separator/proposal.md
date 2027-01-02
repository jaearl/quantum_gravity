# The tensor ratio against the scalar tilt: an observable that separates a light purely-virtual spin-2 particle from R² inflation without one

- id: tensor-ratio-separator
- kind: note
- status: speculative
- task: 757 (open question: an observable on which two approaches give different numbers)

## The idea
`birefringence-separator` set the tensor-to-scalar ratio r aside: the surveyed approaches' values overlap, and each is the value of the inflation model put in. Since then the repository has a framework, `quadratic-gravity-fakeon`, whose published prediction is not one value but a window below the value of R² inflation, and the ratio of the two does not depend on the number of e-folds at leading order. The combination ρ = r / [3(1 − n_s)²] is 1 for R² (Starobinsky) inflation, which is what asymptotic safety's and loop quantum cosmology's cells quote; it lies between 1/9 and 1 in the fakeon framework; and it is above 1 for the other numbers in the cells. CMB-S4's stated goal is enough to tell ρ = 1 from the lower three quarters of the fakeon window.

## Assumptions
1. Inflation is driven by the R² scalar, at leading order in 1/N, with n_s − 1 = −2/N [1, Eq. 7.3]. All approaches compared here are used with that or with their own stated model.
2. The fakeon framework's condition m_χ > m_φ/4 [1, Eq. 4.9], which sets the lower edge. [1, Eq. 4.15] is a stricter alternative, m_χ ≥ 0.312 m_φ, which would raise the edge to ρ ≥ 0.163. It is under attack in task 3411.
3. The measured tilt is 0.9649 ± 0.0042, the value quoted in [1].
4. Each survey cell's number is what its source says; I took them from the cells and did not reopen those sources.

## Mathematical structure
With x = m_χ²/m_φ², m_φ the mass of the R² scalar and m_χ that of the purely-virtual spin-2 particle [1, Eq. 7.3]:

$$ r = \frac{12}{N^2}\,\frac{2x}{1+2x}, \qquad n_s - 1 = -\frac{2}{N}, \qquad n_T = -\frac{r}{8}. $$

Eliminating N,

$$ \rho \equiv \frac{r}{3(1-n_s)^2} = \frac{2x}{1+2x}, \qquad \tfrac19 < \rho < 1 , $$

the lower edge from x > 1/16 and the upper from x → ∞ [1, Eq. 7.5]. ρ is a function of the mass ratio alone: measuring r and n_s measures m_χ/m_φ = [ρ/(2(1 − ρ))]^{1/2}.

**The numbers** (computed in the check block from the cells' values):

| Approach, model | r | ρ | Source of the number |
|---|---|---|---|
| quadratic-gravity-fakeon | 4.1 × 10⁻⁴ to 3.7 × 10⁻³ | 1/9 (0.163 under [1, Eq. 4.15]) to 1 | [1, Eq. 7.5]; its N = 60 example is 0.4 to 3 × 10⁻³ |
| asymptotic safety, flow to Starobinsky | 12/N²: 3.7 × 10⁻³ | 1 | `survey/asymptotic-safety/tensor-modes.md`, its refs. 1, 4 |
| loop quantum cosmology, Starobinsky potential | 4.3 × 10⁻³ | 1 (the cell: "the standard inflationary value") | `survey/loop-quantum-gravity/tensor-modes.md`, its ref. 1 |
| asymptotic safety, Bonanno & Platania | 0.0050 to 0.0076 for N = 60 to 50 | 1.5 to 1.6 (as N²r/12) | same cell, its ref. 2 |
| string theory, fibre inflation | 0.005 to 0.007, n_s ≈ 0.970 | 1.9 to 2.6 | `survey/string-theory/tensor-modes.md`, its refs. 1, 3 |

The r column uses n_s = 0.9649 for the first two rows. The tilt's error moves the ρ = 1 value between 2.9 and 4.6 × 10⁻³.

**Against the data.**
- Today: r < 0.036 (`constraints/tensor-modes.md`). Every row passes; nothing is separated.
- CMB-S4's design goal: "detecting primordial gravitational waves for r > 0.003 at greater than 5σ, or, in the absence of a detection, of reaching an upper limit of r < 0.001 at 95% CL" [2]. So its error is about 6 × 10⁻⁴.
- **If no signal is found at that level:** every row with ρ ≥ 1 is excluded, since the smallest ρ = 1 value with the tilt two standard deviations high is 2.1 × 10⁻³, twice the limit. The fakeon framework survives with ρ < 0.27 to 0.35, that is m_χ between 0.25 and 0.43 m_φ: with the proposal's m_φ = 2.9 × 10¹³ GeV, between 7.2 × 10¹² and 1.3 × 10¹³ GeV. A null result would fix the fakeon mass to within a factor 1.7.
- **If r = 3.7 × 10⁻³ is found:** it is measured to 16 per cent, but the tilt's error on 3(1 − n_s)² is 24 per cent, so ρ = 1.0 ± 0.3. The two cannot be told apart near the top of the window; the fakeon framework is then limited to x > 1.2 (ρ > 0.7).
- **If r = 0.005 or more is found:** the fakeon framework needs ρ > 1, which it cannot give. With today's error on the tilt that is only 1.2 standard deviations at 0.005 and 3.1 at 0.007.

```check
ns, dns = 0.9649, 0.0042
rS = lambda n: 3 * (1 - n) ** 2
assert abs(rS(ns) - 3.70e-3) < 1e-5 and abs(rS(ns + dns) - 2.86e-3) < 1e-5 and abs(rS(ns - dns) - 4.63e-3) < 1e-5
N = 2 / (1 - ns)
assert abs(N - 57.0) < 0.05 and abs(12 / N ** 2 - rS(ns)) < 1e-12        # r = 12/N^2 with N from the tilt
rho = lambda x: 2 * x / (1 + 2 * x)
assert abs(rho(1 / 16) - 1 / 9) < 1e-12 and abs(rS(ns) / 9 - 4.1e-4) < 1e-5
assert abs(12 / 3600 / 9 - 3.7e-4) < 1e-5 and abs(12 / 3600 - 3.3e-3) < 1e-4   # [1]: 0.4 to 3 per mille at N = 60
# other rows
assert abs(0.0050 * 3600 / 12 - 1.5) < 1e-9 and abs(0.0076 * 2500 / 12 - 1.58) < 0.005
assert abs(0.005 / rS(0.970) - 1.85) < 0.01 and abs(0.007 / rS(0.970) - 2.59) < 0.01
# CMB-S4 [2]: 5 sigma at 0.003, or r < 0.001 (95%)
sig = 0.003 / 5
assert abs(sig - 6e-4) < 1e-12
assert abs(rS(ns + 2 * dns) - 2.14e-3) < 1e-5 and rS(ns + 2 * dns) > 2 * 0.001
x_of = lambda p: p / (2 * (1 - p))
p_c, p_hi = 0.001 / rS(ns), 0.001 / rS(ns + dns)
assert abs(p_c - 0.27) < 0.005 and abs(p_hi - 0.35) < 0.005
assert abs(x_of(p_c) ** 0.5 - 0.43) < 0.005 and abs(x_of(p_hi) ** 0.5 - 0.52) < 0.005
assert abs(0.25 * 2.9e13 / 7.2e12 - 1) < 0.01 and abs(0.43 * 2.9e13 / 1.25e13 - 1) < 0.01 and abs(0.43 / 0.25 - 1.72) < 0.01
# detection cases
frac_r, frac_t = sig / rS(ns), 2 * dns / (1 - ns)
assert abs(frac_r - 0.16) < 0.005 and abs(frac_t - 0.24) < 0.005 and abs((frac_r ** 2 + frac_t ** 2) ** 0.5 - 0.29) < 0.005
assert abs(x_of(0.7) - 1.17) < 0.01
dS = rS(ns) * frac_t
z = lambda r: (r - rS(ns)) / (sig ** 2 + dS ** 2) ** 0.5
assert abs(z(0.005) - 1.2) < 0.05 and abs(z(0.007) - 3.1) < 0.05
```

(With the tilt one standard deviation high the null-result bound on m_χ is 0.52 m_φ and not 0.43; the text's "0.25 to 0.43" is at the central tilt.)

## What it has been checked against
- `tensor-modes`: all rows pass today. Computed here.
- `proposals/quadratic-gravity-fakeon/scorecard/tensor-modes.md`: same formula and window (3.2 × 10⁻⁴ to 4.6 × 10⁻³ over the tilt's range).
- Other entries: not applicable.

## How it differs from existing work
The window is Anselmi, Bianchi and Piva's [1]; they also plot r against N. The repository's cells are the other rows. What is added: the N-free ratio ρ as the thing to compare, the side-by-side table, and the reading of a CMB-S4 null as a measurement of m_χ/m_φ. I did not search for an earlier use of ρ.

## What it predicts
1. ρ ≤ 1 in the fakeon framework, whatever N is; ρ > 1 at more than the tilt's error contradicts it.
2. A CMB-S4 null (r < 0.001) contradicts every surveyed number above and leaves m_χ = 0.25 to 0.43 m_φ.
3. It does not separate asymptotic safety from loop quantum cosmology: both rows are the same inflaton.

## What would kill it as a test
1. **The other rows are models, not approaches.** Asymptotic safety and loop quantum cosmology do not derive the R² inflaton; a different potential gives them any r (the supergravity cell: attractors reach r → 0 as 12α/N²). The test separates the fakeon framework from R² inflation without a light spin-2 fakeon, in whatever approach.
2. Corrections of order 1/N to n_s − 1 = −2/N, and the dependence of N on reheating: ρ = 1 becomes a band about 2/N ≈ 4 per cent wide (estimate, not computed).
3. The bound x > 1/16 failing (task 3411): the lower edge would move and prediction 2's mass range with it.
4. CMB-S4 not reaching its goal. LiteBIRD's target for r is of the same order (from memory; only its abstract was opened [3], and it gives no number).
5. A tilt measured to ± 0.002 would halve the error on ρ; without it the upper end of the window is not separable.

## Sources
1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part: Eqs. 4.9, 7.3, 7.5 and the text after them.
2. CMB-S4 Collaboration 2020, "CMB-S4: Forecasting Constraints on Primordial Gravitational Waves", arXiv:2008.12619. **Abstract opened.**
3. LiteBIRD Collaboration 2022, "Probing Cosmic Inflation with the LiteBIRD Cosmic Microwave Background Polarization Survey", arXiv:2202.02773. **Abstract opened.**
4. In this repository: `survey/asymptotic-safety/tensor-modes.md`, `survey/loop-quantum-gravity/tensor-modes.md`, `survey/string-theory/tensor-modes.md`, `survey/supergravity/tensor-modes.md`, `constraints/tensor-modes.md`, `proposals/quadratic-gravity-fakeon/proposal.md` and its `scorecard/tensor-modes.md`, `proposals/birefringence-separator/proposal.md`. Disclosure: I wrote the fakeon proposal, its cell and `birefringence-separator`. The project checker was not run.
