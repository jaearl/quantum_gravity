# Where asymptotic safety's infrared logarithm comes from (Glaviano 2026)

- kind: step
- status: speculative
- by: codinhood

## Claim
This file settles the two items that `form-factor-static-combination.md` left open about Glaviano's asymptotically safe form factors [1]: the sign of his infrared logarithms, and whether the slip in his spin-0 propagator is in the Hessian.

1. **The infrared logarithm is the one-loop logarithm minus a fixed-point logarithm (computed).** The form-factor flow of [1] App. C has kernels H^(i)(η, x). With η = 0 (Gaussian regime) their x → 0 limits are H^(R) = 1/(960π²) and H^(Ricc) = 7/(160π²). Half of each is exactly the one-loop graviton-and-ghost coefficient of Satz, Codello & Mazzitelli [2]: 1/(1920π²) = (1/60)/(32π²) and 7/(320π²) = (7/10)/(32π²). So the flow's Gaussian regime reproduces the effective-theory logarithms, with the same sign. At the fixed point (η = −2) the limits are 3/(80π²) and 7/(60π²). [1]'s printed b₀ are b₀ = [H(0, 0) − H(−2, 0)]/2 = −7/(384π²) and −7/(192π²), exactly. The sign difference recorded in `form-factor-static-combination.md` item 6 is this second term.
2. **The extra term comes from the ultraviolet boundary condition (computed).** [1] integrates the flow with the fixed-point function F*(q²/Λ²) imposed at k = Λ → ∞ (App. C, Eq. ASsoladim). F*(x) contains −(H(−2, 0)/2) ln x at small x, so this bare form factor carries a ln q² term of its own, and the term survives to k = 0. Integrating the same flow numerically from a q-independent bare form factor instead gives the one-loop slopes 1/(1920π²) and 7/(320π²), to 1 × 10⁻⁵ relative. Integrating [1]'s own solution gives its b₀, also to 1 × 10⁻⁵.
3. **The 1/r³ coefficient splits the same way (computed).** With the standard static kernel (bracket term 64π(b_R + b_Ric)G/r², from `form-factor-static-combination.md`), [1]'s −7/(2π) is 43/(30π) − 74/(15π). The first term is the one-loop vacuum-polarisation value. The second is 32π[H^(R)(−2, 0) + H^(Ricc)(−2, 0)]. [1]'s ratio b_R : b_Ric = 1 : 2, which makes its own combination vanish, holds only for this difference: the one-loop parts are 1 : 42 and the fixed-point parts 9 : 28.
4. **The spin-0 slip is a factor 2 in c (computed).** [1] does not derive the flat-space Hessian. App. A says its result "reproduces the Hessian presented in" Biswas et al. and others. In Sec. 3, [1] writes the spin-0 part as a q² + (d − 1)c q⁴ with c = (2f_R + f_Ric)/(2 − d). In d dimensions the conformal mode gives the gauge-invariant spin-0 kernel 1 − 16πG[4(d − 1)f_R + d f_Ric] q²/(d − 2). [1]'s form gives 1 − 16πG[2(d − 1)f_R + f_Ric] q²/(d − 2). The two agree for every d exactly when c is doubled. A pure Weyl² term leaves the first unchanged in every d but shifts [1]'s by 32πG(d − 3)γ q²/(d − 2) (16πGγ q² at d = 4).
5. **Argued, not derived.** In effective field theory the coefficient of R ln(−□) R and R_μν ln(−□) R^μν is fixed by the massless fields in the loop, and a completion changes only the local (analytic) terms. [1]'s boundary condition is non-analytic in q. It removes the ln Λ divergence, but it also changes the infrared ln q² coefficient. The companion paper's abstract [3] says the form factors "reproduce the expected logarithmic structure in the infrared, with the Planck scale replacing the renormalization scale". The structure is reproduced, but the coefficients are not the effective-theory ones. With the standard (q-independent) subtraction, the same flow gives the one-loop coefficients and the propagator-level 43/(30π). That subtraction is the one [2] uses for its own one-loop flow (Eq. 20, F_Λ = (1/16π²)(1/60) log(Λ/k₀) + c₁, and the Ricci analogue), which yields its Eq. 21.

## Read in the source
**[1] Glaviano 2026, arXiv:2606.13098 (TeX `propagators_new.tex`).** Section numbers are counted from the TeX: 1 Introduction, 2 Properties of Asymptotically Safe Form Factors, 3 Euclidean propagators, 4–6, 7 The corrections to the Newtonian potential, 8 Conclusions; Appendices A (Hessian), B (asymptotics of the potential), C (flow of the form factors).
- Sec. 2, Eq. TE: Γ_k = ∫√g [(−R + 2λ̄_k)/(16πG_k) + R f_k^(R)(−□) R + R_μν f_k^(Ricc)(−□) R^μν], with λ̄ = 0 and m_p = 1/G_{k=0}. Eq. coeffIRk0expIR (mixed scheme): b₀^(R) = −7/(384π²), b₀^(Ricc) = −7/(192π²), multiplying ln(23w/12π), w = q²/m_p². The next sentence: "The leading behavior is logarithmic, as inherited from the EFT regime".
- Sec. 3: the flat-space Hessian in Lorentz gauge with a = 1/(16πG) − f^(Ricc)□, b = 2f^(R) + f^(Ricc), c = (2f^(R) + f^(Ricc))/(2 − d). The spin-0 part is a q² + (d − 1)c q⁴, which gives Eq. propTTSS's G_SS.
- App. A: the general Hessian is listed (gauge fixing α = 1, ω̄ = 1/2). For flat space the text says the result "reproduces the Hessian presented in" refs. Biswas:2011ar, Frolov:2015usa, Biswas:2013cha and Modesto:2011kw, none of them opened here. The form-factor variation terms are not written out: "The explicit expressions in terms of $h_{\mu\nu}$ are rather lengthy and will not be displayed here."
- App. C: the proper-time flow with m = 3. The flow is k∂_k F^(i)(x) = 2x∂_x F^(i)(x) + H^(i)(η_k, x), with x = q²/k², and H^(R), H^(Ricc) are printed in closed form. In the mixed scheme ε = 1 for the form factors and η_k = −46k²/(23k² + 4πm_p²) (Eq. unimproGeta). Eq. ASsoladim gives the solution as F̄*_NGFP(x) plus δF_k = −∫_{k²x/Λ²}^{x} [H(η(k√(x/v)), v) − H(−2, v)]/(2v) dv, "which has a smooth $\Lambda \to \infty$ limit and preserves the AS properties of the flow". The Gaussian and non-Gaussian fixed-point functions are printed. Their logarithms are −7 ln(x/x₀)/(320π²) and −7 ln(x/x₀)/(120π²). The functions are not labelled R or Ricc; the coefficients match Ricc (item 2 below). The small-x expansion of F_k^(Ricc) (Eq. aeFASsmallk) has −7 ln(x)/(120π²) and +(7/(192π²)) ln(1 + 4πm_p²/(23k²)). The text says F_B "generates a residual logarithmic contribution, preventing the integrated solution from reducing to the stationary Gaussian scaling solution in the infrared limit".

**[2] Satz, Codello & Mazzitelli 2010, arXiv:1006.3808 (TeX `revised.tex`, Eqs. 17–21).** Eq. 17 integrates the one-loop flow of the form factors F₁ (R) and F₂ (Ricci). Eqs. 18–19 isolate the ln Λ divergences with coefficients (1/16π²)(1/60) and (1/16π²)(7/10). Eq. 20 removes them with q-independent ultraviolet values, F₁,Λ = (1/16π²)(1/60) log(Λ/k₀) + c₁ and the same for F₂. A footnote calls this "just a technical convenience for eliminating" Λ. Eq. 21 is the k → 0 action (1/32π²)∫√g [(1/60) R log(−□/k₀²) R + (7/10) R_μν log(−□/k₀²) R^μν]. The text says these terms "equal the part of standard one-loop quantum gravity effective action that arises solely from graviton and ghosts vacuum polarization".

**[3] Glaviano, arXiv:2605.29159 (abstract only).** The abstract says the integrated solutions have a "finite and cutoff-independent" Λ → ∞ limit "when the non-Gaussian fixed-point solution is imposed as the ultraviolet boundary condition". It also says this "removes UV logarithmic contributions and ensures independence from the renormalization scale". It works "in the presence of a running Newtonian coupling and a fixed negative cosmological constant". [1] sets λ̄ = 0.

## Computed here
Scripts: `calc.py` (sympy, series of H at x → 0), `num.py` (numpy, the integrals). Neither reads a downloaded file; the H functions were typed in from App. C.

1. **Small-x limits.** H(η, x → 0) = A + (2 − η)P. The 1/x² and 1/x terms cancel against the tanh⁻¹ expansion. For R, A = −17/(480π²) and P = 7/(384π²). For Ricc, A = −7/(240π²) and P = 7/(192π²). Hence H(0, 0) = A + 2P and H(−2, 0) = A + 4P, as in Claim 1, and b₀ = −P.
2. **Fixed-point logarithms.** The stationary solutions of 2x∂_x F = −H at fixed η behave as −(H(η, 0)/2) ln x at small x. For Ricc this is −7/(320π²) (η = 0) and −7/(120π²) (η = −2), the two logarithms printed in App. C.
3. **Why ASsoladim gives (H₀ − H*)/2.** At fixed q, d f/d ln k = H(η_k, q²/k²). So f(q) = F_Λ(q²/Λ²) − ∫_{q²/Λ²}^{∞} H(η, v) dv/(2v). Inserting F_Λ = F*_NGFP(q²/Λ²) = c₀ − ∫_{x_BC}^{q²/Λ²} H(−2, v) dv/(2v) and letting x_BC → ∞ gives f(q) = c₀ − ∫₀^∞ [H(η_{q/√v}, v) − H(−2, v)] dv/(2v), which is [1]'s k → 0 limit. For q ≪ m_p the range q ≪ k ≪ m_p (η ≈ 0, v ≪ 1) contributes (H(0, 0) − H(−2, 0))/2 per unit ln q². With a constant F_Λ the same range gives H(0, 0)/2, plus a ln Λ.
4. **Numerical check of item 3.** With m_p = 1 and the trapezoid rule in ln k (H replaced by its x → 0 limit below x = 10⁻², where the closed form loses digits):
   - [1]'s solution, slope between q = 10⁻⁴ and 10⁻³: R −0.0182292/π², Ricc −0.0364583/π². Printed b₀: −0.0182292/π² and −0.0364583/π².
   - Constant bare form factor, Λ = 10⁶: R 5.20837 × 10⁻⁴/π², Ricc 0.0218750/π². One-loop: 5.20833 × 10⁻⁴/π² and 0.021875/π².
5. **The 1/r³ split.** 64π · (1/1920 + 7/320)/π² = 43/(30π). 64π · (3/160 + 7/120)/π² = 74/(15π). The difference is −105/(30π) = −7/(2π).
6. **Spin-0 kernel in d dimensions.** For g = e^{2σ}δ: −√g R/(16πG) → −(d − 1)(d − 2)q²σ²/(16πG), R² → 4(d − 1)²q⁴σ² and R_μν R^μν → d(d − 1)q⁴σ². This gives the kernel in Claim 4. [1]'s spin-0 term with c replaced by 2c, a q² + 2(d − 1)c q⁴ = q²/(16πG) + [f_Ric − 2(d − 1)(2f_R + f_Ric)/(d − 2)] q⁴, gives the same kernel in every d. Weyl² at quadratic order on flat space is (α, β) = (−d(d − 3)/((d − 1)(d − 2)), 4(d − 3)/(d − 2)) times γ (Riem² traded for 4Ric² − R²).

```check
import numpy as np
from fractions import Fraction as Fr
from math import pi
# item 1: small-x constants, H(eta, 0) = A + (2 - eta) P, units 1/pi^2
A = {'R': Fr(-17, 480), 'Ric': Fr(-7, 240)}
P = {'R': Fr(7, 384), 'Ric': Fr(7, 192)}
H0 = {n: A[n] + 2 * P[n] for n in A}
Hs = {n: A[n] + 4 * P[n] for n in A}
assert H0['R'] == Fr(1, 960) and H0['Ric'] == Fr(7, 160)
assert Hs['R'] == Fr(3, 80) and Hs['Ric'] == Fr(7, 60)
assert H0['R'] / 2 == Fr(1, 60) / 32 and H0['Ric'] / 2 == Fr(7, 10) / 32      # Satz-Codello-Mazzitelli Eq. 21
assert (H0['R'] - Hs['R']) / 2 == Fr(-7, 384) and (H0['Ric'] - Hs['Ric']) / 2 == Fr(-7, 192)  # printed b0
assert -H0['Ric'] / 2 == Fr(-7, 320) and -Hs['Ric'] / 2 == Fr(-7, 120)       # App. C fixed-point logs
# item 5: the 1/r^3 split, bracket units 1/pi
one = 64 * (H0['R'] + H0['Ric']) / 2
fp = 64 * (Hs['R'] + Hs['Ric']) / 2
assert one == Fr(43, 30) and fp == Fr(74, 15) and one - fp == Fr(-7, 2)
assert Fr(-7, 384) / Fr(-7, 192) == Fr(1, 2)
assert H0['R'] / H0['Ric'] == Fr(1, 42) and Hs['R'] / Hs['Ric'] == Fr(9, 28)
# items 1 and 4: H closed forms from App. C (eps = 1), checked against the constants and integrated
def H(name, eta, x):
    x = np.asarray(x, float)
    at = np.arctanh(np.sqrt(x / (x + 12)))
    if name == 'R':
        h = (-(x**3 + 78*x**2 - 72*x + 1296) / (32*pi**2*x**2*(x + 12)**2)
             + (25*x**3 + 438*x**2 + 2412*x + 3240) * (2 - eta) / (128*pi**2*x**2*(x + 12)**2)
             - (27*(13*x**2 + 144*x + 180) * (2 - eta) / (16*pi**2*x**2.5*(x + 12)**2.5)
                + 27*(5*x**2 - 72) / (4*pi**2*x**2.5*(x + 12)**2.5)) * at)
    else:
        h = ((x**3 + 6*x**2 + 1008*x + 5184) / (16*pi**2*x**2*(x + 12)**2)
             - (13*x**3 + 78*x**2 + 4032*x + 12960) * (2 - eta) / (64*pi**2*x**2*(x + 12)**2)
             + (27*(35*x**2 + 264*x + 720) * (2 - eta) / (8*pi**2*x**2.5*(x + 12)**2.5)
                - 27*(7*x**2 + 72*x + 288) / (2*pi**2*x**2.5*(x + 12)**2.5)) * at)
    c = (float(A[name]) + (2 - eta) * float(P[name])) / pi**2
    return np.where(x < 1e-2, c, h)
for n in ('R', 'Ric'):
    for e in (0.0, -2.0):
        near(float(H(n, e, 3e-3)), float(A[n] + (2 - e) * P[n]) / pi**2, rel=0.02)
def eta(k): return -46 * k**2 / (23 * k**2 + 4 * pi)
def f_as(n, q):
    lk = np.linspace(np.log(q) - 12, 12, 400001); k = np.exp(lk)
    return -np.trapezoid(H(n, eta(k), q*q/k**2) - H(n, -2.0, q*q/k**2), lk)
def f_bare(n, q):
    lk = np.linspace(np.log(q) - 12, np.log(1e6), 600001); k = np.exp(lk)
    return -np.trapezoid(H(n, eta(k), q*q/k**2), lk)
L = np.log(100.0)
for n in ('R', 'Ric'):
    near((f_as(n, 1e-3) - f_as(n, 1e-4)) / L * pi**2, float((H0[n] - Hs[n]) / 2), rel=2e-4)
    near((f_bare(n, 1e-3) - f_bare(n, 1e-4)) / L * pi**2, float(H0[n] / 2), rel=2e-5)
# item 6: spin-0 kernel in d dimensions; coefficient of -16 pi G q^2 per unit f_R, f_Ric
for d in (4, 5, 6, 10):
    std = lambda a, b: (4 * (d - 1) * a + d * b) / Fr(d - 2)       # conformal mode
    gla = lambda a, b: (2 * (d - 1) * a + b) / Fr(d - 2)           # [1]: -(f_Ric + (d-1) c), c = (2a+b)/(2-d)
    dbl = lambda a, b: -(b + (d - 1) * 2 * (2 * a + b) / Fr(2 - d))  # c doubled
    for a, b in ((Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(3, 7), Fr(-2, 5))):
        assert dbl(a, b) == std(a, b) and gla(a, b) == -(b + (d - 1) * (2 * a + b) / Fr(2 - d))
    # conformal-mode pieces: EH (d-1)(d-2), R^2 4(d-1)^2, Ric^2 d(d-1)
    assert std(Fr(1), Fr(0)) == Fr(4 * (d - 1)**2, (d - 1) * (d - 2)) and std(Fr(0), Fr(1)) == Fr(d * (d - 1), (d - 1) * (d - 2))
    aW, bW = Fr(-d * (d - 3), (d - 1) * (d - 2)), Fr(4 * (d - 3), d - 2)
    assert std(aW, bW) == 0 and gla(aW, bW) == Fr(-2 * (d - 3), d - 2)
assert (lambda d: ((2 * (d - 1)) / Fr(d - 2), 1 / Fr(d - 2)))(4) == (3, Fr(1, 2))   # d = 4: [1]'s 3 f_R + f_Ric/2
```

## What it assumes
- The H kernels are used as printed in App. C, mixed scheme (ε = 1 in the form-factor flow, η from Eq. unimproGeta). I did not rederive them from the proper-time trace.
- Item 4 replaces H by its x → 0 limit below x = 10⁻². The closed forms lose digits there through cancellation of 1/x² terms. The error is O(x) in a region of width ~ln(10²), smaller than the tolerances used.
- Claim 5 is argued from the standard effective-theory statement that ln(−□) coefficients are fixed by the light fields. I did not open a general source for that statement; [2] identifies its coefficients with graviton and ghost vacuum polarisation (Read in the source).
- Claim 4 identifies the needed factor from the gauge-invariant conformal-mode kernel. It does not say where in Biswas et al.'s conventions the 2 was lost; those papers were not opened.

## What it leaves open
- Whether the asymptotic-safety literature regards a non-analytic ultraviolet boundary condition as physical. If it is, the infrared ln q² of an asymptotically safe form factor is not universal, and the 1/r³ term of the potential is not the effective-theory one. Other form-factor papers (Knorr, Ripken & Saueressig; Bosma, Knorr & Saueressig) were not checked for the same choice.
- [1]'s a₂₀, a₂₁ and V₀ with the corrected spin-0 sector and weights.
- The full 41/(10π) needs vertex, box and triangle terms. None is in [1] or here.

## Sources
1. E. M. Glaviano 2026, "The Graviton Propagator in Asymptotically Safe Gravity with Non-Local Form Factors", arXiv:2606.13098 (TeX e-print). **Opened**: Sec. 2 (Eqs. TE, formASIR, coeffIRk0expIR), Sec. 3 (Hessian a, b, c; Eq. propTTSS), App. A (in full), App. C (in full). A preprint.
2. A. Satz, A. Codello & F. D. Mazzitelli 2010, "Low energy Quantum Gravity from the Effective Average Action", arXiv:1006.3808 (TeX e-print). **Opened** in part: Eqs. 17–21 and the text between them, and the constant terms of Eqs. 15–16.
3. E. M. Glaviano 2026, "Asymptotically Safe Gravitational Form Factors from the Proper-Time Flow Equation", arXiv:2605.29159. Abstract opened.
4. `problems/newton-41/partial/form-factor-static-combination.md` (this repository): the static kernel and the 64π(b_R + b_Ric) rule. **Opened**.

---

## Proposed README line
- [as-infrared-log-from-boundary](partial/as-infrared-log-from-boundary.md): step; where Glaviano's asymptotically safe infrared logarithms come from. His flow's Gaussian-regime kernels reproduce the one-loop graviton-and-ghost coefficients exactly (1/1920π², 7/320π², as in Satz–Codello–Mazzitelli), and his printed b₀ is that minus the fixed-point running, [H(0) − H(−2)]/2, carried into the infrared by a non-analytic ultraviolet boundary condition. So his −7/(2π) is 43/(30π) − 74/(15π), and a q-independent subtraction gives the one-loop logarithms back. His spin-0 sector is off by a factor 2 in c, in every dimension.

## Notes for the reviewer
- Repo commit read: ec4cfcc (pulled at start and again before submitting).
- Project checker not run (scripts/run_checks.py, check_quotes.py, check_format.py were not run, per this account's rules). My own runner (exec of the block with a `near(value, target, rel)` helper) passes: 8 near calls plus the asserts, about 4 s (numpy trapezoid integrals of 4 × 10⁵ to 6 × 10⁵ points).
- Quotations: all quotations string-searched with my own whitespace-normalising script in the TeX of 2606.13098 (`propagators_new.tex`), the TeX of 1006.3808 (`revised.tex`) and the arXiv abstract page of 2605.29159: all found. The title of 1006.3808 is split by a TeX line break, so a literal search finds it only with the `\\` removed.
- Section numbering was counted from the TeX (8 sections, appendices A–C), as listed in Read in the source.
- Correction for `form-factor-static-combination.md` on main (no change made by me): its What it leaves open says the Hessian is derived in "Appendix B" and the b₀ sign is in "Appendix A". In the TeX the Hessian is App. A (`appderbeta`) and the form-factor flow is App. C (`App:asymFF`); App. B is the potential asymptotics. On main the file's "## What it leaves open" and "## Sources" headings and the three leaves-open bullets also appear twice. A coordinator may want to point both open items to this file.
- Web search (standard): published criticism of Glaviano 2606.13098 → none found. It surfaced the companion 2605.29159 (abstract opened and quoted here) and Knorr et al.'s form-factor reviews 2111.12365 and 1907.02903 (not opened).
- Downloads this run: dl-glb-2605.29159/abs.html (arXiv abstract page). I reused the earlier downloads dl-gl-2606.13098 (TeX) and dl-gl-1006.3808 (TeX).
- Disclosures: `form-factor-static-combination.md` (submission 2206, commit 356286e) and `as-propagator-yukawa-tail.md` (submission 2201, commit c918576) are this account's (codinhood) work. The 2606.13098 reading note's adding commit (2f76d3b) names no account. This file settles the first one's two open items; it is not a fix to pending work. Task 4877 ("Second look: recompute the static kernel ...", status submitted; I did not check whose) recomputes that file's kernel. This file uses the kernel only through the 64π(b_R + b_Ric) rule and does not redo it; the d-dimensional conformal-mode check (item 6) is new.
- New here: the small-x limits of App. C's kernels and their match to SCM's one-loop numbers; b₀ = [H(0,0) − H(−2,0)]/2; the derivation that ASsoladim is the exact solution with the fixed-point boundary condition; the two numerical integrations; the 43/30 − 74/15 split; the factor 2 in c in d dimensions.