# The fakeon bound m_χ ≥ 0.312 m_φ reproduced from the printed de Sitter Lagrangian: 0.3116, failing first at k/(aH) ≈ 1.9 for under half an e-fold

- kind: step
- status: speculative
- by: codinhood

## Claim
`partial/fakeon-window-lower-edge.md` brought Anselmi, Bianchi & Piva's stricter bound m_χ ≥ 0.312 m_φ [1, Eq. 4.15, label notas] into the repository and moved the tensor-ratio separator's lower edge from ρ = 0.109 to 0.160 under it. It did not recompute the bound, and lists as open that "Reproducing the 0.312 needs [1]'s scalar m(t)², which it does not print". [1] obtains the bound numerically from an "involved rational function" that it indeed does not print, but the function follows from the de Sitter Lagrangian it does print. This file derives it from there.

1. **The rational function.** [1]'s de Sitter scalar Lagrangian for the fakeon V (Eq. lv) and its change of variables V = √υ a^{−3/2} W (Eq. fw) give, with u = k̂² = k²/(m_χ a)² and h = H/m_χ (units m_χ = 1),
   m(t)² = [4u⁵ + 4u⁴ − 25h²u⁴ + 24h²u³ + (72h² + 198h⁴)u² − 108h⁴u + 324h⁴ − 81h⁶] / [4(9h² + u²)²].
   It tends to 1 − h²/4 as u → 0, which is [1]'s superhorizon value (4m_χ² − H²)/4, and to u = k²/a² as u → ∞.
2. **The bound.** m(t)² > 0 for every k exactly when h < 1.604378, i.e. with H = m_φ/2 [1, Eq. ah], **m_χ > 0.311647 m_φ**. [1]'s 0.312 is this number rounded. At the threshold the numerator has a double root at k̂² = 9.46, i.e. **k/(aH) = 1.917**: the modes that fail first are just inside the horizon, not superhorizon.
3. **Where and for how long it fails.** For m_φ/4 < m_χ < 0.3116 m_φ, m(t)² < 0 in a band of k/(aH) around horizon crossing (1.71–2.10 at m_χ = 0.30 m_φ, 1.45–2.26 at 0.26 m_φ). Since k/(aH) ∝ 1/a for a fixed mode, that band lasts 0.20 and 0.44 e-folds; it stays below 0.49 e-folds over the whole range. Below m_χ = 0.25533 m_φ (the second positive root of the resultant) a second band opens at superhorizon k/(aH) < 0.35, and only it grows without bound as m_χ → m_φ/4 (2.66 e-folds at 0.2501 m_φ, about ½ ln 10 more per decade of m_χ/m_φ − 1/4).
4. **For the separator.** With the exact 0.31165 the lower edge is ρ = 0.1595/0.1598/0.1600 at N = 50/55/60 and the CMB-S4-null mass range is 0.3116–0.437 m_φ (a factor 1.40). The 0.160 and 1.40 in `fakeon-window-lower-edge.md` stand.

New here: the closed form of m(t)², the reproduction of 0.312, the location of the first failure (k/(aH) ≈ 1.9) and the length of the tachyonic stretch per mode. [1] says that between Eq. 4.9 and Eq. 4.15 there is a time interval Δt ∼ ln(k/m_φ)/m_φ, "comparable with the duration of inflation", where the fakeon Green function is tachyonic. In this de Sitter calculation the stretch is under half an e-fold (Δt < 1/m_φ) except within about 2% of m_χ = m_φ/4. I could not tell what [1]'s estimate measures, so this is a difference I record, not an error I claim.

## Derived in the sources
- [1, subsection Scalar fluctuations of the inflaton framework (label scalarocm), Eq. lv]: in the de Sitter limit, (24πG m_χ² υ) L_s^(V)/a³ = −V̇² + [18H⁴ + 3H²m_χ²(3 − k̂² + 2k̂⁴) + k̂⁴m_χ⁴(1 + k̂²)] V²/(9υH²), with υ = 1 + k̂⁴m_χ²/(9H²) and k̂ = k/(m_χ a).
- [1, Eq. fw and Eq. ww]: V = √υ W/a^{3/2} gives Ẅ + m(t)²W = O(√ε), with m(t)² equal to (4m_χ² − H²)/4 in the superhorizon limit.
- [1, Eq. notas and the paragraphs around it]: the coefficient, studied numerically, is positive for all k if m_χ ≥ 0.312 m_φ; [1] keeps m_χ > m_φ/4 (Eq. 4.9, label notachyon) "because it is universal and reparametrization independent".
- [1, Eq. ah]: H = (m_φ/2)(1 − √(3ε)/2 + …).

## Computed here
- m(t)² in closed form (Claim item 1). Writing L = −½AV̇² + ½BV² with A ∝ a³/υ and V = W/√A gives m² = B/A − (√A)¨/√A; with a = e^{Ht}, k̂² ∝ e^{−2Ht}. Done symbolically, and checked in the block against a finite-difference evaluation built directly from Eq. lv (15 points).
- The threshold h = 1.604378 (bisection on whether the quintic numerator has a positive root), m_χ/m_φ = 0.311647. The resultant of the numerator and its u-derivative is h¹⁶ times a sextic in x = h²: 140625x⁶ − 276456x⁵ − 1907984x⁴ + 1659136x³ + 6798080x² + 292864x + 4096. Its two positive roots are x = 2.57403 (m_χ/m_φ = 0.311647) and x = 3.83482 (m_χ/m_φ = 0.255327).
- The negative bands and their length in e-folds (Claim item 3); the separator numbers (item 4) from `fakeon-window-lower-edge.md`'s formulas.

```check
import math
import numpy as np
# Units m_chi = 1; h = H/m_chi; U = khat^2 = k^2/(m_chi a)^2; de Sitter a = e^{h t} so dU/dt = -2 h U.
# [1, Eq. lv]: (24 pi G m^2 ups) L/a^3 = -Vdot^2 + C V^2/(9 ups H^2), ups = 1 + U^2/(9 h^2)
C = lambda U, h: 18 * h**4 + 3 * h**2 * (3 - U + 2 * U**2) + U**2 * (1 + U)
ups = lambda U, h: 1 + U**2 / (9 * h**2)
def m2_direct(U0, h, dt=1e-4):
    # L = -(1/2) A Vdot^2 + (1/2) B V^2, A ~ a^3/ups, V = W/sqrt(A) [1, Eq. fw]: m^2 = B/A - s''/s, s = sqrt(A)
    lns = lambda t: 1.5 * h * t - 0.5 * math.log(ups(U0 * math.exp(-2 * h * t), h))
    d1 = (lns(dt) - lns(-dt)) / (2 * dt); d2 = (lns(dt) - 2 * lns(0) + lns(-dt)) / dt**2
    return C(U0, h) / (9 * ups(U0, h) * h**2) - (d1**2 + d2)
def num(U, h):
    return (4*U**5 + 4*U**4 - 25*h**2*U**4 + 24*h**2*U**3 + (72*h**2 + 198*h**4)*U**2
            - 108*h**4*U + 324*h**4 - 81*h**6)
m2 = lambda U, h: num(U, h) / (4 * (9 * h**2 + U**2)**2)
for h in (0.7, 1.6, 2.0):
    for U in (0.01, 0.5, 3.0, 9.5, 40.0):
        near(m2_direct(U, h), m2(U, h), rel=1e-5)
# limits: superhorizon m^2 = m_chi^2 - H^2/4 (the paper's (4 m_chi^2 - H^2)/4); subhorizon m^2 -> k^2/a^2
for h in (0.5, 1.6):
    near(m2(1e-9, h), 1 - h**2 / 4, rel=1e-6)
near(m2(1e5, 1.6) / 1e5, 1.0, rel=1e-3)
def pos_roots(h):
    c = [4, 4 - 25*h**2, 24*h**2, 72*h**2 + 198*h**4, -108*h**4, 324*h**4 - 81*h**6]
    return sorted(r.real for r in np.roots(c) if abs(r.imag) < 1e-9 and r.real > 0)
# critical h: positive for every U iff no positive real root (and h < 2)
lo, hi = 1.0, 1.99
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if not pos_roots(mid) else (lo, mid)
hc = lo
near(hc, 1.604378, rel=1e-6); near(1 / (2 * hc), 0.311647, rel=1e-5)   # H = m_phi/2 [1, Eq. ah]
near(1 / (2 * hc), 0.312, rel=2e-3)                                     # [1, Eq. notas]
x = hc**2   # double root also solves the resultant sextic in x = H^2/m_chi^2
P = lambda x: (140625*x**6 - 276456*x**5 - 1907984*x**4 + 1659136*x**3 + 6798080*x**2 + 292864*x + 4096)
assert abs(P(x)) / (140625 * x**6) < 1e-6
Uc = sum(pos_roots(hc + 1e-6)) / 2
near(Uc, 9.46, rel=5e-3); near(math.sqrt(Uc) / hc, 1.917, rel=2e-3)    # k/(aH) where it first fails
# windows where m^2 < 0, in k/(aH) = sqrt(U)/h, and their length in e-folds for a fixed mode
def window(mr):
    h = 1 / (2 * mr); r = pos_roots(h)
    return [math.sqrt(u) / h for u in r]
w = window(0.30); near(w[0], 1.712, rel=1e-3); near(w[1], 2.096, rel=1e-3); near(math.log(w[1] / w[0]), 0.202, rel=5e-3)
w = window(0.26); near(w[0], 1.452, rel=1e-3); near(w[1], 2.262, rel=1e-3); near(math.log(w[1] / w[0]), 0.443, rel=5e-3)
assert len(window(0.2556)) == 2 and len(window(0.2552)) == 4          # second window opens at 0.2553
# second root of the sextic: x = 3.8348 -> m_chi/m_phi = 0.25533
lo, hi = 3.7, 3.9
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if P(lo) * P(mid) > 0 else (lo, mid)
near(1 / (2 * math.sqrt(lo)), 0.25533, rel=1e-4)
w = window(0.2501); near(w[0], 0.02456, rel=2e-3); near(w[1], 0.3516, rel=1e-3)
near(math.log(w[1] / w[0]), 2.661, rel=2e-3)
w = window(0.251); near(math.log(w[1] / w[0]), 1.465, rel=3e-3)
# the main window never exceeds about half an e-fold
assert max(math.log(window(m)[-1] / window(m)[-2]) for m in (0.2501, 0.26, 0.28, 0.30, 0.31)) < 0.49
# consequence for the separator (fakeon-window-lower-edge's formulas)
f = lambda r0, N: r0 * (1 + 1.5 * (1 - r0) / N); r0 = lambda x: 2 * x / (1 + 2 * x)
rhoR = {50: 0.9566, 55: 0.9603, 60: 0.9634}
mc = 1 / (2 * hc)
near(r0(mc**2), 0.16265, rel=1e-4)
for N, e in ((50, 0.1595), (55, 0.1598), (60, 0.1600)):
    near(rhoR[N] * f(r0(mc**2), N), e, rel=1e-3)
near(0.437 / mc, 1.40, rel=2e-3)
```

## What it assumes
- The de Sitter limit ε → 0 of [1]'s Eq. lv with H = m_φ/2, i.e. leading order in √ε. That [1] used the same limit is inferred, not stated: 0.3116 rounds to its 0.312. Near m_χ = m_φ/4 the superhorizon m² is close to zero, so the O(√ε) terms [1] drops may move the second band's edge.
- That the condition is positivity of m(t)² in cosmological time, for the variable W of Eq. fw. [1] itself shows (Eq. masstr) that the sign of a time-dependent squared mass changes under reparametrisations of t; this file inherits that choice and does not argue for it.
- Eq. lv as printed; I did not rederive it from the R + R² + C² action.

## What it leaves open
- Whether a tachyonic stretch of under half an e-fold near horizon crossing changes the power spectra. Argued only: it is short compared with inflation, which suggests the stricter bound may matter less than [1]'s wording implies; that has not been computed.
- What [1]'s Δt ∼ ln(k/m_φ)/m_φ estimate refers to.
- The O(√ε) corrections to the bound, and the vector sector (which [1] says gives the same superhorizon bound) at finite k.

## Review notes (coordinator, on filing)

1. Filed by the coordinator from submission 2205 (task 4365), text as submitted. Checked in the TeX e-print of 2005.10293: Eq. lv (with upsilon and k-hat as defined below it), Eq. fw, Eq. ww and Eq. notas are as transcribed, and the paragraph after notas carries the Delta t estimate quoted. Independent symbolic rederivation (sympy, m^2 = C/(9 upsilon h^2) - s''/s with s = a^{3/2}/sqrt(upsilon)) reproduces the closed form exactly, and bisection gives h = 1.604378, m_chi/m_phi = 0.311647. Disclosure noted: the sibling partial and the proposal are the author's own.

## Sources
1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293 (JHEP 07 (2020) 211). **Opened** (TeX e-print, file CMBfin.tex: Eq. ah; Sec. 4 labels lV, masstr, consistency, fw, ww, notachyon, notas and the text after them; scalar fluctuations Eqs. mets, lsMD, uU2, lv, lve).
2. `problems/separating-observable/partial/fakeon-window-lower-edge.md` and `proposals/tensor-ratio-separator/proposal.md`, on main.
3. arXiv:2306.04687 (by the search summary, quadratic inflation with a fakeon; authors not checked). **Not opened**; surfaced by the web search.
