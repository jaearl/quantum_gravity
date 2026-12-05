# zero-action-gravity: poles of the induced kernels at g = 16

- framework: zero-action-gravity, revision 4
- requirement: 4 (light modes besides the graviton); constraint cells: `inverse-square-short-range`, `graviton-mass`
- author: codinhood, 5 December 2026

## Result

With N₁ replaced by N₁ − 16 in both denominators:

1. **Spin 0: no zero below the cutoff for any content tried, and none with |q| < 25 for the hidden-scalar contents.** With the Higgs coupling ξ ≤ −2.14 there is one complex pair near q = −0.34 ± 17.2i, far above the cutoff. On the Euclidean axis D₀ > 1 and rises.
2. **Spin 2: the thresholds are 70 minimal scalars and ξ < −2.147, both as in revision 4** (its check block has −2.147; its text says "below about −2.15"). The value ξ = −2.14 with N₁ − g = 39.36, which the scorecard README, several cells and the development files still use for "the ξ option", is on the wrong side: it has a real Euclidean zero at q = 0.989, just below the cutoff. ξ = −2.15 (N₁ − g = 39.60) has none below q = 1.
3. **Every content has a spin-2 zero just above the cutoff**, at q between 1.00 and 2.6, as attack 4 found at g = 0.

Requirement 4 is unchanged ("not met"): this closes the one item of its row that was a calculation in the gravitational sector, and leaves the hidden species' masses and couplings. No verdict moves. Files that use ξ = −2.14 and 39.36 should read ξ = −2.15 and 39.60; the changes are below 1 per cent.

## Conventions

- q = Q²ℓ², Q Euclidean; q > 0 real is a growing mode (tachyon), q < 0 is timelike and lies on the cut of the logarithm.
- Kernels as in attack 4: 𝓛(q) = ∫_q^∞ dx/x F(x), with F the non-local heat-kernel form factors summed over species; D₂ = 1 − 12q𝓛_C(q)/(N₁ − g), D₀ = 1 + 36q𝓛_R(q)/(N₁ − g), g = 16 (attack 5). The form factors are those of Codello & Zanusso (arXiv:1203.2034, Eq. 5.2), taken from attack 4 and the proposal's `kernel_poles.py`; the paper was not reopened.
- Per real scalar the R² form factor is f_R + f_Ric/3 + ξ f_RU + ξ² f_U; per Weyl fermion and per vector as in the check block.
- Contents: Standard Model with three right-handed neutrinos (N_s = 4, N_w = 48, N_v = 12) plus n minimal scalars, or with the Higgs doublet at coupling ξ.

## Calculation

**Step 1: the denominators.** 1/G = (N₁ − g)/(12πℓ²), so the induced Weyl² and R² terms enter the propagators divided by N₁ − g instead of N₁. Nothing else in attack 4's formulas changes. The metric's own contribution to the kernels is not included (attack 5, item 3); see the last section.

**Step 2: zeros on the first sheet.** For each content I counted zeros inside |q| < R by the winding number of D on a keyhole contour around the cut, and located them by Newton iteration from a grid of starting points (my script from attack 4, double precision, series for the entire parts). Roots are listed with Im q ≥ 0; complex ones come in conjugate pairs.

| Content | N₁ − g | spin 2, \|q\| < 1 | spin 2, \|q\| < 25 | spin 0, \|q\| < 25 |
|---|---|---|---|---|
| 67 scalars | 55 | 0.938 | 0.938; 4.53 ± 18.1i | none |
| 69 scalars | 57 | 0.993 | 0.993; 4.57 ± 18.1i | none |
| 70 scalars | 58 | none | 1.021; 4.59 ± 18.0i | none |
| 110 scalars | 98 | none | 2.576; 5.28 ± 16.5i | none |
| ξ = −2.14 | 39.36 | 0.989 | 0.989; 7.145 | −0.34 ± 17.2i |
| ξ = −2.15 | 39.60 | none | 1.004; 7.062 | −0.34 ± 17.2i |
| ξ = −2.5 | 48 | none | 1.981; 4.081 | −0.42 ± 17.1i |
| ξ = −5 | 108 | none | −0.43 ± 3.82i | −0.64 ± 17.1i |

The winding numbers agree with the number of roots found in every row. No row has a spin-0 zero with |q| < 9.

**Step 3: the Euclidean axis.**

| Content | D₂ at q = 0.1, 0.5, 1 | D₀ at q = 0.1, 0.5, 1 |
|---|---|---|
| 70 scalars | 0.766, 0.313, 0.0096 | 1.197, 1.498, 1.622 |
| ξ = −2.14 | 0.741, 0.273, −0.0044 | 4.60, 11.5, 16.0 |
| ξ = −2.15 | 0.742, 0.278, +0.0017 | 4.61, 11.5, 16.1 |

D₂ falls to nearly zero at the cutoff for the threshold contents; that is what the content condition means. D₀ rises, so exchange of the spin-0 part is suppressed, by a factor 16 at the cutoff in the ξ option, where the ξ² f_U term dominates.

**Step 4: the thresholds.** D₂(1) = 0 when N₁ − g = 12𝓛_C(1). For the Standard Model with three right-handed neutrinos 12𝓛_C(1) = 39.533, and each minimal scalar adds 0.2559 to it (attack 4's coefficient 0.256).

- Hidden scalars: n(1 − 0.2559) > 39.533 + 12, so n > 69.26: **70**, as the proposal says.
- Higgs coupling: 4(1 − 6ξ) − 16 > 39.533, so **ξ < −2.147**, agreeing with revision 4's check block. The linear condition with coefficients rounded to three figures gives −2.145; either way ξ = −2.14 is on the wrong side and ξ = −2.15 is the nearest two-decimal value that passes.

**Step 5: what a light mode would have been.** A zero of D₀ at small negative q would be a scalar of mass √(−q)/ℓ coupled with gravitational strength, the Yukawa term that `inverse-square-short-range` tests. There is none with |q| < 25, so the gravitational sector adds no force of range longer than about ℓ/5, about 31 orders of magnitude below 38.6 µm. A zero of D₂ at small q would be a second spin-2 state; the only ones are at |q| ≥ 1.

```check
from math import factorial
NT = 150
a = [(-1) ** n * factorial(n) / factorial(2 * n + 1) for n in range(NT + 3)]
def f(x):                                   # int_0^1 exp(-x t (1 - t)) dt: series, then asymptotic
    if x < 60:
        return sum(a[n] * x ** n for n in range(NT))
    return sum(2 * factorial(2 * k) / factorial(k) / x ** (k + 1) for k in range(12))
def kernels(x, Ns, Nw, Nv, xi):             # summed Weyl^2 and R^2 form factors
    v = f(x)
    fRic = 1 / (6 * x) + (v - 1) / x ** 2
    fR = v / 32 + v / (8 * x) - 7 / (48 * x) - (v - 1) / (8 * x ** 2)
    fRU = -v / 4 - (v - 1) / (2 * x); fU = v / 2; fO = -(v - 1) / (2 * x)
    C = Ns * fRic / 2 - 0.5 * Nw * (2 * fRic - fO) + Nv * (fRic + v / 4 - 2 * fO)
    R = (Ns * (fR + fRic / 3 + xi * fRU + xi * xi * fU)
         - 0.5 * Nw * (4 * fR + 4 * fRic / 3 + fRU + fU / 4 - fO / 6)
         + Nv * (2 * fR + 2 * fRic / 3 + fRU + fU / 3 - fO / 3))
    return C, R
def simpson(h, lo, hi, n):
    d = (hi - lo) / n
    return d / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * h(lo + k * d) for k in range(n + 1))
def LL(q, *c):                              # int_q^inf dx/x of both kernels
    out = []
    for i in (0, 1):
        h = lambda x: kernels(x, *c)[i] / x
        out.append(simpson(h, q, 60, 2000) + simpson(lambda u: h(1 / u) / u ** 2, 1e-9, 1 / 60, 200))
    return out
def D(q, Ns, Nw, Nv, xi, N):
    LC, LR = LL(q, Ns, Nw, Nv, xi)
    return 1 - 12 * q * LC / N, 1 + 36 * q * LR / N
A, B, B2 = (74, 48, 12, 0.0, 58), (4, 48, 12, -2.14, 39.36), (4, 48, 12, -2.15, 39.6)
for c, d2, d0 in ((A, 0.0096, 1.6223), (B, -0.0044, 16.018), (B2, 0.0017, 16.058)):
    v = D(1.0, *c)
    assert abs(v[0] - d2) < 2e-4 and abs(v[1] / d0 - 1) < 2e-4
assert abs(D(1.021, *A)[0]) < 2e-4 and abs(D(0.9888, *B)[0]) < 2e-4      # the two real roots
sm = 12 * LL(1.0, 4, 48, 12, 0.0)[0]
one = 12 * LL(1.0, 1, 0, 0, 0.0)[0]
assert abs(sm - 39.533) < 0.005 and abs(one - 0.2559) < 2e-4
n_min = (sm + 12) / (1 - one)
assert 69 < n_min < 70
xi_max = (4 - 16 - sm) / 24
assert abs(xi_max + 2.1472) < 3e-4 and -2.15 < xi_max < -2.14
assert abs(4 * (1 + 6 * 2.15) - 16 - 39.6) < 1e-9
```

The block is a second implementation (closed forms and Simpson's rule) of the kernels; the table's roots come from the series-based script, and the two agree to four decimals at the points compared. The block cannot check the complex zeros or their absence.

## What it changes

- **`requirements.md`, row 4.** "The spin-0 check for content meeting the g = 16 condition" is done: no zero with |q| < 9 in any row, none with |q| < 25 for hidden scalars. The row's status stays **not met**, because the hidden scalars' masses and couplings, and the scalar mode's coupling under the unimodular rule, are still not derived.
- **Files that quote the ξ option as "ξ = −2.14, N₁ − g = 39.36"** should read "ξ ≤ −2.15, N₁ − g ≥ 39.60"; `proposal.md` (revision 4) already does. Affected, all below 1 per cent: `scorecard/README.md` ("a Higgs ξ below −2.14"); the ℓ-to-Planck-length ratio for that content; `development/light-sheet-entropy.md` (76/39.36 = 1.93 becomes 1.92); `development/cone-entropy.md`, pending (+51.36 and 39.36 become +51.6 and 39.6); `scorecard/bh-entropy.md`. N_b − N_f = −68 and the logarithmic coefficient do not depend on ξ.
- **`scorecard/inverse-square-short-range.md` and `graviton-mass.md`:** the statement that the gravitational sector has no light extra mode now holds at g = 16; verdicts unchanged.
- **Kill conditions:** none fires. The zero just above the cutoff (q = 1.02 for 70 scalars, growth rate 1.01/ℓ) is the same issue attack 4 raised: the proposal must say what a pole at Q ≳ 1/ℓ means.

## What was tried and not done

- Contents and radii in the table; ξ from −5 to −2.14; n from 67 to 110.
- Not done: the metric's own kernels (attack 5, item 3: "perhaps a few units of g"), which would move both thresholds; masses for the hidden scalars; |q| > 25; smooth cutoffs; the scalar mode's coupling to matter at fixed volume (attack 4 assumed it propagates as in f(R) gravity).
- The project checker, `qg.seeley_dewitt` and `kernel_poles.py` were not run; the block runs in my own script (about one second).

## Sources

1. `proposals/zero-action-gravity/attacks/codinhood-4.md` (Secs. 2–4), `attacks/codinhood-5.md`, `kernel_poles.py` (read, not run), `proposal.md` (revision 4), `requirements.md`. Disclosure: I wrote these.
2. Codello & Zanusso 2012, arXiv:1203.2034, Eq. 5.2: **not reopened**; form factors as transcribed in the files above.
