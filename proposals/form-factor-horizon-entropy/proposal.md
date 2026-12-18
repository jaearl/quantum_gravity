# A horizon in entire-form-factor-gravity: when there is one, and what its Wald entropy is

- id: form-factor-horizon-entropy
- kind: note
- status: speculative
- task: 3339 (opening, requirement 7; bears on 8)

## The idea
`entire-form-factor-gravity` scores requirements 7 and 8 "not met"; its table asks for "a Wald-type formula with the form factor". One is published: Conroy, Mazumdar and Teimouri give the Wald entropy of this class of actions and conclude it is the area law exactly [1, Eqs. 9, 10, 17]. This note applies their formula to the framework and finds three things.

1. Their general formula [1, Eq. 9] is usable, but the step to their Eq. 10 rests on an identity that fails on the Schwarzschild metric. Redone, the entropy is A/4G plus two terms.
2. One term is the Einstein tensor at the horizon; for the framework's solution it is of order e^{−(GmM)²}. The other involves a function F₃ that the propagator does not see: a new input.
3. In the framework's variables a black hole is an object whose Schwarzschild radius exceeds √π/M. With M at its floor, 0.013 eV, that is a mass of 1.8 × 10²² kg, a quarter of the Moon's.

## Assumptions
1. Rules 1 to 3 of `proposals/entire-form-factor-gravity/proposal.md`, exponential form factor. **Assumed.**
2. The action written as in [1, Eq. 2]: (1/16πG)[R + α(R F₁ R + R_μν F₂ R^μν + R_μνλσ F₃ R^μνλσ)], with a = 1 − ½F₂□ − 2F₃□ and c = 1 + 2F₁□ + ½F₂□ [1, Eqs. 12, 13] and the framework's a = c. **From [1].**
3. A horizon of the form ds² = −f dt² + dr²/f + r²dΩ² [1, Eq. 4]. **Assumed**; S2 says when the framework's solution has this form.
4. Wald's formula for a non-local action, with the form factors acting on the background curvature. **From [1]**, not rederived.

## Mathematical structure
**S1, the formula, redone.** [1, Eq. 9]:

$$S_W=\frac{1}{4G}\oint\Big[1+\alpha\big\{2F_1R-F_2\,(g^{rr}R^{tt}+g^{tt}R^{rr})-4F_3R^{rtrt}\big\}\Big]\,q\,d\Omega^2 .$$

[1] then uses (g^{rr}R^{tt} + g^{tt}R^{rr}) = −R and −2R^{rtrt} = R to reach A/4G[1 + α(2F₁ + F₂ + 2F₃)R] [1, Eq. 10]. For the metric of assumption 3 the left sides are f″ + 2f′/r and −f″, while R = −f″ − 4f′/r + 2(1 − f)/r². On Schwarzschild the second identity reads 4Gm/r³ = 0. With the correct components and a = c (F₂ = −2F₁ − 2F₃):

$$\frac{S_W}{A/4G}=1+\alpha\Big\{-4F_1(\Box)\,G^t{}_t+4F_3(\Box)\,\frac{f'}{r}\Big\}_{\rm horizon},\qquad G^t{}_t=\frac{rf'+f-1}{r^2}.$$

- The F₃ term at lowest order, F₃ = f₃₀, on Schwarzschild: 4αf₃₀/r_H², a constant shift 4παf₃₀/G of the entropy, as a Gauss-Bonnet term gives. Higher orders act on 2Gm/r³ and do not vanish.
- The propagator fixes a only: one relation among F₁, F₂, F₃. So F₃ is free at tree level and enters the entropy. The simplest choice, F₃ = 0, leaves the first term alone; it is this note's choice (as in `entire-form-factor-gravity`), not [2]'s: [2] keeps F₁…F₆ general (Eq. 27) and gives a, b, c, d, f in terms of F₁, F₂, F₃ (Eqs. 29–33) without setting F₃ to zero.

**S2, the framework's solution.** Φ = Ψ = −(Gm/r) erf(Mr/2) in the Newtonian gauge. In the areal radius, g_tt g_rr = −1 fails by the fraction δ(y) = (2y/√π)e^{−y²}/erf(y) of the potential, y = Mr/2: 0.49 at y = 1, 4 × 10⁻⁴ at y = 3, 8 × 10⁻¹¹ at y = 5. With f = 1 + 2Φ, −2G^t_t r_H² = (4y/√π)e^{−y²} at the horizon, y = GmM. So assumption 3 and the area law hold together, to e^{−(GmM)²}, for holes with GmM ≫ 1. For the Sun's mass and M = 0.013 eV, GmM = 9.7 × 10⁷.

**S3, when there is a horizon.** erf(y)/y falls monotonically from 2/√π, so 1 + 2Φ = 0 has one root if m > (√π/2)M_Pl²/M (the proposal's 0.89 M_Pl²/M) and none otherwise. Equivalently 2Gm > √π/M. There is no inner horizon in the linear solution. At the threshold the linear solution is not valid (|2Φ| = 1), so the number is an estimate.

| M | threshold mass | 2Gm at threshold |
|---|---|---|
| 0.013 eV | 1.8 × 10²² kg (0.25 Moon) | 27 μm |
| 3 TeV (the bound if matter shares the form factor, `form-factor-matter-loops`) | 7.9 × 10⁷ kg | 1.2 × 10⁻¹⁹ m |
| M_Pl | 19 μg | 2.9 × 10⁻³⁵ m |

```check
from math import pi, sqrt, exp, erf
# sectional curvatures of -f dt^2 + dr^2/f + r^2 dOmega^2: K_tr = -f''/2, K_ta = K_ra = -f'/(2r), K_ab = (1-f)/r^2
Gm, r = 1.0, 3.7
f, fp, fpp = 1 - 2 * Gm / r, 2 * Gm / r ** 2, -4 * Gm / r ** 3
Ktr, Kta, Kab = -fpp / 2, -fp / (2 * r), (1 - f) / r ** 2
assert abs(4 * (Ktr ** 2 + 4 * Kta ** 2 + Kab ** 2) - 48 * Gm ** 2 / r ** 6) < 1e-12     # Kretschmann
R = 2 * (Ktr + 4 * Kta + Kab)
assert abs(R - (-fpp - 4 * fp / r + 2 * (1 - f) / r ** 2)) < 1e-12 and abs(R) < 1e-12
m2Rrtrt = -fpp                                  # -2 R^{rtrt} = 2 K_tr
assert abs(m2Rrtrt - 4 * Gm / r ** 3) < 1e-12 and abs(m2Rrtrt - R) > 0.05               # the identity of [1] fails
lhs1 = fpp + 2 * fp / r                         # g^rr R^tt + g^tt R^rr = -(R^t_t + R^r_r)
assert abs(lhs1 + 2 * (Ktr + 2 * Kta)) < 1e-12 and abs(lhs1) < 1e-12
# S1 with a = c: 2F1 R - F2 lhs1 - 2 F3 f'' = 2F1 (R + lhs1) + 4 F3 f'/r, and R + lhs1 = -2 G^t_t
F1, F3 = 0.37, -0.21; F2 = -2 * F1 - 2 * F3
Gtt = (r * fp + f - 1) / r ** 2
for (ff, ffp, ffpp) in [(f, fp, fpp), (0.4, 0.9, -1.3)]:
    RR = -ffpp - 4 * ffp / r + 2 * (1 - ff) / r ** 2
    G = (r * ffp + ff - 1) / r ** 2
    a = 2 * F1 * RR - F2 * (ffpp + 2 * ffp / r) - 2 * F3 * ffpp
    assert abs(a - (-4 * F1 * G + 4 * F3 * ffp / r)) < 1e-12
rH = 2 * Gm
assert abs(4 * (2 * Gm / rH ** 2) / rH - 4 / rH ** 2) < 1e-12          # 4 f'/r at the horizon = 4/r_H^2
assert abs(pi * rH ** 2 * 4 / rH ** 2 - 4 * pi) < 1e-12                # shift 4 pi alpha f30 / G
# S2
d = lambda y: 2 * y / sqrt(pi) * exp(-y * y) / erf(y)
assert abs(d(1) - 0.49) < 0.005 and abs(d(3) / 4.2e-4 - 1) < 0.02 and abs(d(5) / 7.8e-11 - 1) < 0.02
hbarc = 1.97327e-7                              # eV m
assert abs(1476.6 * 0.013 / hbarc / 9.7e7 - 1) < 0.01
# S3
assert all(erf(y + 0.01) / (y + 0.01) < erf(y) / y for y in [i / 50 for i in range(1, 400)])
MPl, kg = 1.2209e28, 1.7827e-36                 # eV; kg per eV
thr = lambda M: sqrt(pi) / 2 * MPl ** 2 / M * kg
assert abs(thr(0.013) / 1.81e22 - 1) < 0.01 and abs(thr(0.013) / 7.35e22 - 0.25) < 0.01
assert abs(sqrt(pi) * hbarc / 0.013 / 2.7e-5 - 1) < 0.01
assert abs(thr(3e12) / 7.9e7 - 1) < 0.01 and abs(sqrt(pi) * hbarc / 3e12 / 1.2e-19 - 1) < 0.03
assert abs(thr(MPl) / 1.93e-8 - 1) < 0.01 and abs(sqrt(pi) * hbarc / MPl / 2.9e-35 - 1) < 0.02
```

## What it has been checked against
- The curvature components were also computed by finite differences of the metric in a separate script of mine, for Schwarzschild and a generic f: they agree with the forms above and not with the two identities of [1].
- F₁ = f₁₀, F₂ = −4f₁₀, F₃ = f₁₀ (Gauss-Bonnet) satisfies a = c and gives the known constant shift.
- Not checked: Wald's formula for non-local actions itself; the first law; rotation; a non-linear solution.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 7 | not met | S3 says what a hole is and when there is one; no states are named |
| 8 | partly | S1, S2: entropy from the action, A/4G to e^{−(GmM)²} when F₃ = 0; temperature and first law not derived |

Open question closed: row 8's "a Wald-type formula with the form factor". Row 1 gains F₃ if the entropy is to be definite.

## How it differs from existing approaches
[1] concludes "the Wald's entropy for any spherically symmetric blackhole within an infinite derivative theory of gravity is determined solely by the area law". Here: the corrected reduction, the F₃ term, the condition under which the framework's own solution has the assumed form, and the threshold masses. I did not search for a published correction of [1, Eq. 10].

## What it predicts
1. With M at its floor, nothing lighter than a quarter of the Moon has a horizon: primordial holes of asteroid mass would be horizonless lumps 30 μm across, without Hawking radiation as usually derived.
2. For astrophysical holes the entropy is A/4G with corrections beyond any measurement, unless F₃ ≠ 0.

## What would kill it
1. The identities of [1] holding in a sense I have misread (the check is components of the metric of [1, Eq. 4]).
2. A non-linear solution with a horizon below the threshold of S3.
3. Wald's formula failing for non-local actions.
4. A consistency condition fixing F₃ from a.

## Derived, argued, assumed
Derived: S1's reduction, S2, S3. From [1]: Eq. 9 and the action. Argued: prediction 1. Assumed: 3 and 4 above.

## Sources
1. Conroy, Mazumdar & Teimouri 2015, "Wald's gravitational entropy for ghost-free, infinite derivative theories of Gravity", arXiv:1503.05568. **Opened** (ar5iv), whole text.
2. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Opened** for the proposal; appendix Eqs. 27–33 reread (source check 3605): the paper does not set F₃ = 0.
3. `proposals/entire-form-factor-gravity/proposal.md`, `requirements.md`; `proposals/form-factor-matter-loops/proposal.md` (commit 6d60a06). Disclosure: I wrote all three. The project checker was not run.
