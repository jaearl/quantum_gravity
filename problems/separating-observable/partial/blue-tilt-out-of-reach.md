# The form factor's blue tensor tilt is out of reach of the opened CMB forecasts: the tensor-form-factor separator's F5 tilt item checked

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/tensor-form-factor-separator/` (F5, second bullet) says the tensor tilt cannot separate the form-factor framework (n_t = +0.014 to +0.070 in the window shared with the fakeon) from the fakeon framework (n_t = −r/8), adding that no planned experiment claims the needed precision "from memory; not opened". Two opened forecasts confirm it with numbers:

1. **LiteBIRD** (forecast of 2310.08158, read from its Fig. nT_limit): the 1σ lower bound on n_T is −0.64 at r = 0.0025, −0.40 at r = 0.005, −0.235 at r = 0.01 and −0.14 at r = 0.02.
2. **Simons Observatory** (1808.07445, Sec. 3.1): σ(n_T) ≈ 0.6 at r ≈ 0.01 with about 50% delensing.

The form factor's r never exceeds the R² value 3(1 − n_s)² (3.7 × 10⁻³ at Planck's tilt, 2.0 to 3.1 × 10⁻³ at the 2025 tilts), and in the shared window it is below 1.0 × 10⁻³. So its tilt is at most 0.11σ for LiteBIRD (0.08 to 0.10σ at the 2025 tilts), and at most 0.16σ for LiteBIRD and SO combined. A 2σ detection of +0.070 needs σ(n_t) ≤ 0.035, about 18 times better than LiteBIRD at r = 0.0025. F5's conclusion stands; the "from memory" clause can be replaced by these two sources.

## Read in the sources
- **[1] Jinno, Kohri, Moroi, Takahashi & Hazumi 2023 (2310.08158), Sec. 4.1 "Case (i): single-field fiducial points".** Fiducial points satisfy n_T = −r/8; r and n_T are defined at k_ref = 0.01 Mpc⁻¹, chosen so that the two constraints are almost uncorrelated. The text: at r ≈ 0.02, n_T > −0.2 at 1σ; at r ≲ 0.002 "it cannot be severely constrained" and n_T ≈ −1 cannot be excluded. It adds that "checking the single-field consistency relation" with LiteBIRD would be challenging. Its forecast tunes a residual-foreground parameter to LiteBIRD's published σ(r) at n_T = 0 (Sec. 5, conclusion).
- **[1], Fig. nT_limit (left panel)**, vector figure in the arXiv source: the 1σ (dark) and 2σ (light) regions of n_T against fixed r from 0.0025 to 0.03, negative n_T only. I read the two boundary paths from the PDF content stream and calibrated on the axis ticks (n_T from −1 to −0.1 in steps of 0.1, 22.15 units each; r ticks 0.005 to 0.03, 50.25 units per 0.005). The inner (1σ) boundary gives −0.638, −0.395, −0.235, −0.142 at r = 0.0025, 0.005, 0.01, 0.02; the outer (2σ) boundary −0.951, −0.665, −0.429, −0.272. At r = 0.02 the figure's 1σ value (−0.14) is tighter than the text's rounded −0.2.
- **[2] Simons Observatory 2019 (1808.07445), Sec. 3.1 "Motivation" (Large-scale B-modes):** n_T constraints would be weak even at r ≈ 0.01 with about 50% delensing, with projected statistical uncertainty σ(n_T) ≈ 0.6, though "SO would be able to test large deviations from the consistency relation for simple inflationary models".
- **The form-factor numbers**, from main: n_t = −3/(2N²) + 4(1 − e^{−z⁸})/N, which is +4/N in the suppressed regime (`partial/tensor-tilt-coefficient.md`); r = ρ · 3(1 − n_s)² with ρ = e^{−H(z)} ≤ 1 (proposal F2, `partial/tensor-power-sign.md`); the window ρ = 1/9 to 0.27 shared with the fakeon (proposal F4, F5).

## Computed here
**1. The form factor's r and tilt at the current tilts** (N = 2/(1 − n_s), leading order as in the proposal):

| n_s | N | 4/N | r at ρ = 1 | r at ρ = 0.27 | r at ρ = 1/9 |
|---|---|---|---|---|---|
| 0.9649 (Planck) | 57.0 | 0.070 | 3.7 × 10⁻³ | 1.0 × 10⁻³ | 4.1 × 10⁻⁴ |
| 0.9679 (SPT CMB-SPA) | 62.3 | 0.064 | 3.1 × 10⁻³ | 8.3 × 10⁻⁴ | 3.4 × 10⁻⁴ |
| 0.9709 (P-ACT) | 68.7 | 0.058 | 2.5 × 10⁻³ | 6.9 × 10⁻⁴ | 2.8 × 10⁻⁴ |
| 0.9743 (P-ACT-LB) | 77.8 | 0.051 | 2.0 × 10⁻³ | 5.3 × 10⁻⁴ | 2.2 × 10⁻⁴ |

(Tilts as recorded in `partial/tilt-measured-higher.md`.) Wherever n_t is near its maximum 4/N, r is below 0.0025, the left edge of [1]'s figure.

**2. σ(n_t) does not fall as r falls.** For a parameter that rescales the tensor B-mode spectrum, the Fisher information on n_t at fixed r is F(r) = Σ_ℓ w_ℓ (r T_ℓ L_ℓ)² / (r T_ℓ + B_ℓ)², with T_ℓ the tensor spectrum per unit r, L_ℓ = ln(k_ℓ/k_ref), B_ℓ ≥ 0 lensing residual, noise and foreground residual, and w_ℓ the mode count. Each term r²/(rT + B)² has derivative 2rB/(rT + B)³ ≥ 0, and for r < r₀ the ratio of terms is at least (r/r₀)², since (r₀T + B)/(rT + B) ≥ 1. Hence

$$\sigma(r_0)\ \le\ \sigma(r)\ \le\ \sigma(r_0)\,\frac{r_0}{r}\qquad (r<r_0).$$

[1]'s curve obeys it: from r₀ = 0.01 (0.235) the bracket at 0.0025 is 0.235 to 0.94, and the figure gives 0.638; from r₀ = 0.02 (0.142) the bracket at 0.005 is 0.142 to 0.568, and the figure gives 0.395. So below r = 0.0025, σ(n_t) ≥ 0.64 for LiteBIRD, and below r = 0.01, σ(n_t) ≥ 0.6 for SO.

**3. Significance of the form factor's tilt.** Taking the 1σ half-width as the distance of [1]'s 1σ bound from n_T ≈ 0, interpolated in r above 0.0025 and held at 0.638 below it (item 2), the largest n_t/σ over the whole range ρ = 0 to 1 is at most (4/N)/0.638: 0.110 at n_s = 0.9649, 0.101 at 0.9679, 0.091 at 0.9709, 0.086 at 0.9726 (SPT + DESI) and 0.081 at 0.9743. Adding SO as independent information (an upper bound on what the combination can do, since the skies overlap): σ ≥ (1/0.638² + 1/0.6²)^{−1/2} = 0.437, so n_t/σ ≤ 0.16.

**4. The precision F5 asked for.** A 2σ detection of +0.070 needs σ(n_t) ≤ 0.035, 18 times below 0.638; at the window's r = 4 × 10⁻⁴ the bracket of item 2 allows LiteBIRD's σ to be as large as 0.638 × 0.0025/0.0004 ≈ 4. F5's estimate that σ = 0.02 needs the amplitude to a few per cent at two scales a decade apart is consistent: √2 δ/ln 10 = 0.02 gives δ = 3.3%.

```check
from math import log, sqrt
Y = lambda y: -1 + (y - 40) / 22.15 * 0.1          # n_T from figure units ([1], Fig. nT_limit)
X = lambda x: 0.005 + (x - 86.35) / 50.25 * 0.005  # r from figure units
near(X(61.25), 0.0025, rel=0.005); near(X(136.6), 0.01, rel=1e-6); near(X(237), 0.02, rel=0.001)
near(Y(239.45), -0.1, rel=0.005); near(Y(40), -1.0, rel=1e-9)
one = {0.0025: 120.2, 0.005: 174.0, 0.01: 209.35, 0.02: 230.05}   # inner (1 sigma) path
two = {0.0025: 50.8, 0.005: 114.3, 0.01: 166.45, 0.02: 201.2}     # outer (2 sigma) path
for r, v in zip(one, (-0.638, -0.395, -0.235, -0.142)):
    near(Y(one[r]), v, rel=0.005)
for r, v in zip(two, (-0.951, -0.665, -0.429, -0.272)):
    near(Y(two[r]), v, rel=0.005)
s = {r: -Y(y) for r, y in one.items()}
# item 2 bracket against the figure itself
assert s[0.01] <= s[0.0025] <= s[0.01] * 0.01 / 0.0025
assert s[0.02] <= s[0.005] <= s[0.02] * 0.02 / 0.005
# item 2: Fisher term monotone and bracketed (deterministic sample of T, B, L)
a = 12345
def rnd():
    global a
    a = (1103515245 * a + 12345) % 2 ** 31
    return a / 2 ** 31
TBL = [(rnd() + 0.01, 3 * rnd(), 2 * rnd() - 1) for _ in range(200)]
F = lambda r: sum((r * T * L) ** 2 / (r * T + B) ** 2 for T, B, L in TBL)
for r0 in (0.5, 1.0, 2.0):
    for r in (0.05, 0.2, 0.4):
        assert (r / r0) ** 2 * F(r0) <= F(r) <= F(r0)
# item 1 table
for ns, n4, rmax in ((0.9649, 0.0702, 3.70e-3), (0.9679, 0.0642, 3.09e-3), (0.9709, 0.0582, 2.54e-3), (0.9743, 0.0514, 1.98e-3)):
    N = 2 / (1 - ns)
    near(4 / N, n4, rel=0.002); near(3 * (1 - ns) ** 2, rmax, rel=0.005)
    assert 0.27 * 3 * (1 - ns) ** 2 < 0.0025
near(0.27 * 3 * 0.0351 ** 2, 1.0e-3, rel=0.005); near(3 * 0.0351 ** 2 / 9, 4.1e-4, rel=0.005)
# item 3 significances
for ns, v in ((0.9649, 0.110), (0.9679, 0.101), (0.9709, 0.091), (0.9726, 0.086), (0.9743, 0.081)):
    near(2 * (1 - ns) / s[0.0025], v, rel=0.01)
comb = (1 / s[0.0025] ** 2 + 1 / 0.6 ** 2) ** -0.5
near(comb, 0.437, rel=0.005); assert 0.0702 / comb < 0.17
# item 4
near(s[0.0025] / 0.035, 18.2, rel=0.01); near(s[0.0025] * 0.0025 / 0.0004, 3.99, rel=0.01)
near(0.02 * log(10) / sqrt(2), 0.0326, rel=0.005)
```

## What it assumes
- That the distance of [1]'s 1σ boundary from the fiducial n_T ≈ 0 is the 1σ half-width. The posterior is not Gaussian (the 2σ boundary is 1.5, not 2, times as far at r = 0.0025), so σ here means the 1σ interval, not a Gaussian width.
- That [1]'s errors, computed for negative n_T, apply to n_t = +0.05 to +0.07. A blue tilt raises the tensor power at the highest multipoles used; over a factor 100 in scale this is at most 100^0.07 = 1.38, which lowers σ by less than that factor and does not change the conclusion (argued, not computed).
- Item 2 holds for the error on n_t at fixed r, or with r and n_t uncorrelated; [1] chooses its pivot so that they are almost uncorrelated. With a correlated pivot the marginal error is larger, which strengthens the conclusion only if the monotonicity carries over; I did not prove that.
- The forecasts' foreground, delensing and systematics models, as published ([1] fixes its foreground residual to reproduce LiteBIRD's σ(r)); the SO number is statistical only.
- n_s = 1 − 2/N at leading order, as in the proposal.

## What it leaves open
- A direct σ(n_t) forecast at r ≈ 10⁻³ and positive n_t (none found in one search); the expanded-array SO forecast (arXiv:2512.15833, not opened) gives σ(r), not σ(n_t).
- Interferometers: a blue tilt over the roughly 30 e-folds between CMB and LISA scales changes the tensor amplitude much more than over the CMB's range. In this model the suppression e^{−H(z)} weakens as z ∝ N falls, so the tensor power at small scales approaches the local R² value; whether that or the fakeon's spectrum is above any planned interferometer's sensitivity is not computed here.
- Prediction 2's other half (r below the fakeon floor) and F5's r-bullet are covered by `partial/litebird-reach-after-cmb-s4.md` for the tensor-ratio separator, not for this proposal's window.

## Sources
1. Jinno, Kohri, Moroi, Takahashi & Hazumi 2023, "Testing multi-field inflation with LiteBIRD", arXiv:2310.08158. **Opened** (arXiv source): Sec. 4.1 in full, Fig. nT_limit (vector data read from fig_nT_limit.pdf), Sec. 5 (conclusion) and one paragraph of Sec. 3 (the noise decomposition).
2. The Simons Observatory Collaboration 2019, "The Simons Observatory: Science goals and forecasts", JCAP 02 (2019) 056, arXiv:1808.07445. **Opened** (arXiv source, bmodes.tex): Sec. 3.1.
3. `proposals/tensor-form-factor-separator/proposal.md` (F2 to F5); `problems/separating-observable/partial/tensor-tilt-coefficient.md`, `tensor-power-sign.md`, `tilt-measured-higher.md`, `litebird-reach-after-cmb-s4.md`. Disclosure: all of these were written by codinhood (this account), as their adding commits record. The project checker was not run.
