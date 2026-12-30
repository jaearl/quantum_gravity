# zero-action-gravity: the induced R² term cannot drive Starobinsky-type inflation

- proposal: zero-action-gravity, revision 6
- task: 3771
- supports: `scorecard/tensor-modes.md`, not-addressed (not moved); closes the one route to "partial or reproduces" that the cell names

## Result

1. **The scalaron mass is fixed, and it is at the cutoff.** With the framework's G, the R² term's mass scale of `development/de-sitter-scalar.md` is

$$\frac{M^2}{\bar M_{\rm Pl}^2}=\frac{192\pi^2}{S\,L},\qquad M^2\ell^2=\frac{2(N_1-g)}{S\,L},\qquad L=\ln\frac{1}{H^2\ell^2},$$

with S = Σ(1 − 6ξ)² over scalars. N₁ − g drops out of the first form. For the two contents: M = 5.1 M̄_Pl/√L (74 minimal scalars, S = 74) and 1.6 M̄_Pl/√L (Higgs with ξ = −2.15, S = 773).
2. **Starobinsky inflation needs M = 1.3 × 10⁻⁵ M̄_Pl.** The measured amplitude fixes M²/M̄_Pl² = 24π²A_s/N² = 1.6 × 10⁻¹⁰ at N = 55. In the framework's terms that is S·L = 8N²/A_s = 1.2 × 10¹³. The contents have S = 74 and 773: **short by ten to eleven orders of magnitude**, with nothing to adjust.
3. **No such inflation exists below the cutoff.** Slow roll on the R² term has H² = NM²/3, which with Result 1 reads x ln(1/x) = 2N(N₁ − g)/(3S) for x = H²ℓ². The left side is at most 1/e. The right side is 28.7 and 1.88 at N = 55. The most e-folds available, at Hℓ = 0.61 where the expansion in Hℓ has already failed, are 0.70 and 10.8.
4. **If it did happen**, n_s = 0.9650 and r = 0.0035 at N = 55 (slow roll, computed below), which fit; the amplitude would be A_s = 8N²/(S L) = 330/L and 31/L against 2.1 × 10⁻⁹.

So the framework's own R² term is not its inflation model. This is not a kill: the proposal claims no inflation from it. It removes the option the cell raised, and leaves the framework with no early-universe model.

## Conventions

- Lorentzian f(R) form of `de-sitter-scalar.md`, Step 4: f = R − 2Λ + R²/(6M²), 1/M² = aℓ²L, a = S/(2(N₁ − g)); the action is (M̄_Pl²/2)∫√−g f.
- 1/G = (N₁ − g)/(12πℓ²) (`development/kernel-poles-g16.md`, Step 1), M̄_Pl² = 1/(8πG), so ℓ² = (N₁ − g)/(96π²M̄_Pl²).
- Contents (N_s, N_Weyl, N_v, ξ, N₁ − g): (74, 48, 12, 0, 58) and (4, 48, 12, −2.15, 39.6), as in `de-sitter-scalar.md`'s check block.
- A_s = 2.1 × 10⁻⁹ and n_s = 0.9649 ± 0.0042: [1], opened. N is the number of e-folds before the end of inflation at which the 0.05 Mpc⁻¹ mode leaves; 55 is assumed (50 and 60 in the block).
- Λ is neglected during inflation.

## Calculation

**Step 1: the mass in Planck units.** M² = 1/(aℓ²L) = 2(N₁ − g)/(Sℓ²L). Insert ℓ²: M² = 192π²M̄_Pl²/(S L). Cross-check with `de-sitter-scalar.md`: for today's H, L = 280 and Mℓ = 0.075 and 0.019, its Result 2.

**Step 2: slow roll on R + R²/(6M²).** The Einstein-frame potential is V = ¾M²M̄_Pl²(1 − e^{−y})², y = √(2/3)φ/M̄_Pl (**from memory, not opened**; the standard conformal transformation). Then ε = (4/3)/(e^y − 1)², η = (4/3)(2 − e^y)/(e^y − 1)², and N = ¾[(e^y − y)]ʸ_{y_end} with ε(y_end) = 1. The block solves for y at N = 50, 55, 60:

| N | n_s = 1 − 6ε + 2η | r = 16ε | A_s M̄_Pl²/M² = V/(24π²ε M̄_Pl²M²) | leading-order N²/(24π²) |
|---|---|---|---|---|
| 50 | 0.9616 | 0.0042 | 11.8 | 10.6 |
| 55 | 0.9650 | 0.0035 | 14.1 | 12.8 |
| 60 | 0.9678 | 0.0030 | 16.7 | 15.2 |

Results 2 to 4 use the leading-order forms A_s = N²M²/(24π²M̄_Pl²), H² = NM²/3 (from Ḣ = −M²/6 in the Jordan frame); the slow-roll amplitude is 10 to 11% larger, which changes no conclusion.

**Step 3: what the amplitude needs.** M²/M̄_Pl² = 24π²A_s/N² = 1.64 × 10⁻¹⁰, M = 1.28 × 10⁻⁵ M̄_Pl. With Step 1, S·L = 192π²N²/(24π²A_s) = 8N²/A_s = 1.15 × 10¹³. Since L cannot be large when H is near M (Step 4), this asks for of order 10¹³ non-conformal scalars, or |ξ| of order 10⁵ for the Higgs alone (4 · 36ξ² L = 1.15 × 10¹³ gives |ξ| = 2.8 × 10⁵/√L). The framework's ξ option has −2.15.

**Step 4: self-consistency.** H² = NM²/3 and M²ℓ² = 2(N₁ − g)/(S L) give x ln(1/x) = c, c = 2N(N₁ − g)/(3S), x = H²ℓ². The function x ln(1/x) has its maximum 1/e at x = 1/e. c = 28.7 and 1.88: no solution. Solutions exist only for N ≤ 3S/(2e(N₁ − g)) = 0.70 and 10.8. For N = 55 with Hℓ ≤ 0.1 one would need S/(N₁ − g) ≥ 796, against 1.28 and 19.5.

**Step 5: the reason in one line.** Written as a pure number times R² in the action, the induced coefficient is M̄_Pl²/(12M²) = S·L/(2304π²): 0.0033 L and 0.034 L for the two contents. Starobinsky's is 5.1 × 10⁸. Loops of a few hundred fields give a coefficient of order one or less, and the logarithm cannot make up 10¹⁰.

```check
from math import pi, log, exp, sqrt, e
from scipy.optimize import brentq
As = 2.1e-9
for (S, Ng, M_over, c55, Nmax) in ((74, 58, 5.06, 28.7, 0.70), (4 * (1 + 6 * 2.15) ** 2, 39.6, 1.57, 1.88, 10.8)):
    assert abs(sqrt(192 * pi ** 2 / S) / M_over - 1) < 0.01                    # M sqrt(L) / M_Pl
    Mell2 = lambda L: 2 * Ng / (S * L)
    L0 = 280.0                                                                 # ln(1/H0^2 l^2), de-sitter-scalar.md
    assert abs(sqrt(Mell2(L0)) / (0.0748 if S == 74 else 0.0191) - 1) < 0.02
    c = 2 * 55 * Ng / (3 * S)
    assert abs(c / c55 - 1) < 0.01 and c > 1 / e                               # no solution of x ln(1/x) = c
    assert abs(3 * S / (2 * e * Ng) / Nmax - 1) < 0.01
    assert abs(8 * 55 ** 2 / S / (330 if S == 74 else 31.3) - 1) < 0.02        # A_s L if it happened
assert abs(4 * (1 + 6 * 2.15) ** 2 - 773) < 0.5 and abs(sqrt(1 / e) - 0.61) < 0.005
assert abs(74 / 58 - 1.28) < 0.005 and abs(773 / 39.6 - 19.5) < 0.05
M2 = 24 * pi ** 2 * As / 55 ** 2
assert abs(M2 / 1.64e-10 - 1) < 0.01 and abs(sqrt(M2) / 1.28e-5 - 1) < 0.01
assert abs(8 * 55 ** 2 / As / 1.15e13 - 1) < 0.01 and abs(192 * pi ** 2 / M2 / 1.15e13 - 1) < 0.01
assert abs(sqrt(1.15e13 / 144) / 2.8e5 - 1) < 0.02                             # |xi| sqrt(L) for the Higgs alone
assert abs(2 * 55 / (3 * 0.01 * log(100)) / 796 - 1) < 0.01                    # S/(N1 - g) needed at H l = 0.1
assert abs(1 / (12 * M2) / 5.1e8 - 1) < 0.02                                   # Starobinsky's R^2 coefficient
assert abs(74 / (2304 * pi ** 2) - 0.0033) < 1e-4 and abs(773 / (2304 * pi ** 2) - 0.034) < 5e-4 and abs(exp(3.044) * 1e-10 / 2.10e-9 - 1) < 0.002
# slow roll with the Einstein-frame potential
eps = lambda y: 4 / 3 / (exp(y) - 1) ** 2
eta = lambda y: 4 / 3 * (2 - exp(y)) / (exp(y) - 1) ** 2
yend = brentq(lambda y: eps(y) - 1, 0.1, 3)
Nof = lambda y: 0.75 * ((exp(y) - y) - (exp(yend) - yend))
for N, ns, r, amp, lead in ((50, 0.9616, 0.0042, 11.8, 10.6), (55, 0.9650, 0.0035, 14.1, 12.8), (60, 0.9678, 0.0030, 16.7, 15.2)):
    y = brentq(lambda y: Nof(y) - N, yend, 20)
    assert abs(1 - 6 * eps(y) + 2 * eta(y) - ns) < 2e-4 and abs(16 * eps(y) - r) < 1e-4
    a = 0.75 * (1 - exp(-y)) ** 2 / (24 * pi ** 2 * eps(y))
    assert abs(a / amp - 1) < 0.01 and abs(N ** 2 / (24 * pi ** 2) / lead - 1) < 0.01
    if N == 55: assert abs(a / (N ** 2 / (24 * pi ** 2)) - 1.105) < 0.01 and abs(ns - 0.9649) < 0.0042
```

## What it changes

- **`scorecard/tensor-modes.md`**: verdict stays **not-addressed**. Its paragraph "One thing in its files could become a model" is answered: the induced R² term at its content-fixed coefficient gives no inflation below the cutoff, and would give an amplitude 10¹⁰ to 10¹¹ times too large. The line "To partial or reproduces: the scalar amplitude, tilt and r from the induced R² term" should be replaced by a model the framework has yet to name. Whether the cell's "in-tension" line applies is for its next revision; my reading is that it does not, because without inflation from this term the framework predicts no spectrum, which is the test's "not applicable".
- **`proposal.md`**, prediction 3 ("No free curvature-squared parameter") stands, and now has a cost: the framework cannot use the R² term for inflation, so an inflaton must be among its fields. Kill condition 7 and attack 7's bound H ≲ 10⁸ GeV for the ξ option are untouched.
- **Requirement rows**: none moves. Row 5 stays "partly".

## What was tried and not done

- Known case reproduced first: Starobinsky's n_s and r at N = 50 to 60, and the leading-order amplitude N²M²/(24π²M̄_Pl²) within 11% of the slow-roll value.
- Not computed: the flow at H of order 1/ℓ, where the local R² form fails and the full kernel F_R decides (`de-sitter-scalar.md`, Step 2, finds no spin-0 mode there for k ≫ H); the metric's own contribution to the R² kernel (order one against S, per `kernel-poles-g16.md`'s caveat); the initial state; inflation driven by one of the content's scalars.
- The constant inside the logarithm L is not fixed by `de-sitter-scalar.md` ("up to a constant of order one"); no conclusion here depends on it.
- Reheating, which sets N, is not modelled; N = 50 to 60 changes S·L by a factor 1.4.

## Sources

1. Planck Collaboration 2018, "Planck 2018 results. VI. Cosmological parameters", arXiv:1807.06209. **Opened** (TeX source): the base-ΛCDM line with n_s = 0.9649 ± 0.0042 and ln(10¹⁰A_s) = 3.044 ± 0.014, which is A_s = 2.10 × 10⁻⁹.
2. In this repository: `proposals/zero-action-gravity/development/de-sitter-scalar.md` (Result 2, Steps 4 to 6), `development/kernel-poles-g16.md` (Step 1, the contents), `proposals/zero-action-gravity/scorecard/tensor-modes.md`, `proposals/zero-action-gravity/proposal.md` (revision 6).

No paper on Starobinsky inflation was opened; the Einstein-frame potential is from memory and the slow-roll numbers are computed from it in the block.
