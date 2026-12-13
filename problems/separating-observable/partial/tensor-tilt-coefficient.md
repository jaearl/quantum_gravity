# The form-factor tensor tilt is 4/N, not 16/N: the tensor-form-factor separator's kill condition 4 settled

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/tensor-form-factor-separator/` gives the form-factor framework's tensor tilt as n_t = −3/(2N²) + zH′(z)/N, which is +4/N = +0.070 in the suppressed regime (its F3). It notes that Koshelev, Kumar & Starobinsky 2017 [1, Eq. 4.21] print a coefficient 8/N where its own derivation gives 2/N in their ω, and says "not resolved, so the tilt may be four times larger". It lists "F3's coefficient." as kill condition 4.

The coefficient is 2/N, so the proposal's +0.070 stands. Three pieces of evidence:

1. **[1]'s own power spectrum gives 2/N.** [1, Eq. 4.20] is $P_T = (1-3\epsilon)\,e^{-2\omega(z)}/(12\pi^2\lambda F_1)$ with z = R̄/(6M²). In R² inflation R̄ ∝ N to leading order, so d ln z/dN = 1/N. Differentiating with [1]'s own conversion, d ln k = −dN(1 + 1/(2N)), gives (2/N + 1/N²) zω′. [1, Eq. 4.21] prints (8/N + 6/N²) zω′. I could not find the step that produces the factor 4; [1] shows none.
2. **The same group's 2020 paper prints 2/N.** Koshelev, Kumar, Mazumdar & Starobinsky 2020 [2], Eq. (Ttilt) (Sec. 3 of the TeX), give $n_t \approx -3/(2N^2) - (2/N + 3/(2N^2))\,(\bar R/2M_s^2)\,\gamma_T'(-\bar R/2M_s^2)$, citing [1]. A footnote states that $\omega(\square_s) = \gamma_T(\square_s - 2\bar R/(3M_s^2))$, so $\gamma_T(-\bar R/2M_s^2) = \omega(\bar R/6M_s^2)$, which is the same pole. The leading coefficient is 2/N. They do not mention the change from [1].
3. **The exact background gives 2/N to 1%.** I integrated the Jordan-frame R + R²/(6m²) equation exactly (check block). R̄ = 4Nm² holds to 0.4% for N = 50–60. The exact d ln z/d ln k is −c/N with c = 1 + 0.58/N, which is 1.010 at N = 57.

Consequences:

| N = 57, suppressed regime (zH′ = 4) | n_t |
|---|---|
| proposal F3 (leading order) | +0.0697 |
| exact background (this file) | +0.0704 |
| [2]'s coefficients | +0.0706 |
| [1]'s printed 8/N + 6/N² | +0.284 |

- Kill condition 4 does not kill the test. The tilt difference between the two frameworks in the shared window stays at 0.014 to 0.070. The next-order shift, 0.0007, is twenty times smaller than the minimum separation.
- [1]'s modified consistency relation, Eq. 4.23, carries the same factor. With 2/N its denominator reads 1 − (4/3)N zω′, not 1 − (16/3)N zω′.
- The tensor-power sign question in the proposal's F1 is separate. [2]'s tensor action has $e^{2\gamma_T}(\square - \bar R/6)$ and its $P_T \propto e^{-2\gamma_T}$, which is the local value divided by the operator at the pole. That is the reading the proposal takes from Koshelev, Modesto, Rachwał & Starobinsky 2016. In [1]'s notation the action operator is $\mathcal P = e^{-2\omega}$ with $P_T \propto e^{-2\omega}$. The footnote's identification of ω with γ_T therefore flips the sign of ω between [1] and [2]. I did not try to settle which paper's ω the proposal's H should be matched to beyond this.

## Computed here
- An RK4 integration of Ḧ = Ḣ²/(2H) − m²H/2 − 3HḢ from H = 7m to the end of inflation (ε_H = 1), which gives N_total = 147. From it: R̄ = 6(Ḣ + 2H²) against 4Nm², ε against 1/(2N), and c = N (d ln R̄/dN)/(1 − ε) at N = 50, 55, 57, 60. Values: c = 1.0115, 1.0106, 1.0102, 1.0098; N(c − 1) = 0.57–0.59.
- The n_t table and the consistency-relation coefficients.

```check
import math
# 1. Exact Jordan-frame R + R^2/(6 m^2) background, m = 1: H'' = H'^2/(2H) - H/2 - 3 H H' (dots = d/dt)
def f(H, Hd):
    return Hd, Hd * Hd / (2 * H) - 0.5 * H - 3 * H * Hd
H, Hd, dt, N = 7.0, -1 / 6, 2e-3, 0.0
rows = [(0.0, H, Hd)]
while -Hd / H ** 2 < 1:                                   # inflation ends at eps_H = 1
    a1, b1 = f(H, Hd); a2, b2 = f(H + dt / 2 * a1, Hd + dt / 2 * b1)
    a3, b3 = f(H + dt / 2 * a2, Hd + dt / 2 * b2); a4, b4 = f(H + dt * a3, Hd + dt * b3)
    Hn = H + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4); Hdn = Hd + dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    N += dt * (H + Hn) / 2; H, Hd = Hn, Hdn; rows.append((N, H, Hd))
Nend = rows[-1][0]
Nb = [Nend - r[0] for r in rows]                          # e-folds before the end
R = [6 * (r[2] + 2 * r[1] ** 2) for r in rows]            # background Ricci scalar
eps = [-r[2] / r[1] ** 2 for r in rows]
def c_of(Nst, w=50):
    i = min(range(len(Nb)), key=lambda j: abs(Nb[j] - Nst))
    dlnR = (math.log(R[i - w]) - math.log(R[i + w])) / (Nb[i - w] - Nb[i + w])
    return Nb[i], R[i], eps[i], Nst * dlnR / (1 - eps[i])   # c: d ln z / d ln k = -c/N
out = {n: c_of(n) for n in (50, 55, 57, 60)}
for n, (nb, Rn, en, c) in out.items():
    near(Rn / (4 * n), 1.0, rel=4e-3)                     # R = 4 N m^2: z is proportional to N
    near(en, 1 / (2 * n), rel=1e-2)                       # eps = 1/(2N), as [2] uses
    near(c, 1 + 0.58 / n, rel=1e-3)                       # c = 1 + 0.58/N
# 2. Tilt from P_T = A (1 - 3 eps) exp(s * 2 omega(z)), z = R/(6 M^2), d ln k = -dN (1 + 1/(2N)):
#    the omega term is -(1 + 1/(2N)) * s * 2 z omega'(z) * (d ln z/dN) = s * (2/N + 1/N^2) z omega' up to sign
from fractions import Fraction as F
lead = F(2)                                               # coefficient of z omega'/N from d ln z/dN = 1/N
assert lead == 2 and F(8) / lead == 4                     # [2] Eq. 4.21 prints 8/N: four times this
# [2020] Eq. (Ttilt) prints (2/N + 3/(2N^2)): same leading 2/N
# 3. The proposal's numbers (H = -2 omega, zH' = 4(1 - exp(-z^8)) -> 4 in the suppressed regime), N = 57
Nst = 2 / (1 - 0.9649)
near(Nst, 57.0, rel=1e-3)
c57 = out[57][3]
nt_here = -3 / (2 * Nst ** 2) + c57 * 4 / Nst              # exact background
nt_prop = -3 / (2 * Nst ** 2) + 4 / Nst                    # proposal F3
nt_2020 = -3 / (2 * Nst ** 2) + (1 / Nst + 3 / (4 * Nst ** 2)) * 4
nt_2017 = -3 / (2 * Nst ** 2) + (4 / Nst + 3 / Nst ** 2) * 4   # [2]'s 8/N + 6/N^2 in omega, halved for H
near(nt_prop, 0.0697, rel=2e-3); near(nt_here, 0.0704, rel=2e-3); near(nt_2020, 0.0706, rel=2e-3)
near(nt_2017, 0.284, rel=3e-3)
assert abs(nt_here - nt_prop) < 1e-3 < 0.014              # the correction is far below the 0.014 minimum separation
# 4. Consistency relation [2] Eq. 4.23: r/n_t = -8 e^{-2w} / (1 - k N z w'), k = (2/3) * (coefficient of z w'/N)
assert F(2, 3) * 8 == F(16, 3) and F(2, 3) * 2 == F(4, 3)
```

## What it assumes
- R² inflation as the background, as in the proposal's assumption 1 and in [1, 2]. The scalar spectrum and N = 2/(1 − n_s) = 57 are taken from the proposal.
- The tilt is the logarithmic k-derivative of the tensor power evaluated at horizon exit, with the form factor sampled at the pole z = R̄/(6M²), as [1, 2] do. I did not solve the non-local tensor mode equation. Any additional k-dependence beyond the pole evaluation, at order zH′/N², is not computed.
- The equation of motion for the Jordan-frame background is standard for R + R²/(6m²). I checked it against the slow-roll solution Ḣ ≈ −m²/6, not against a source.

## What it leaves open
- Where [1]'s factor 4 comes from. Neither [1] nor [2] says.
- The next-order coefficient (1/N² term): 1.16/N² in ω units on the exact background, 1/N² from [1]'s conversion factor, and 3/(2N²) in [2]. All are below 10⁻³ at N = 57.
- The sign convention between [1] and [2] noted above.
- A non-local mode-equation check of the pole approximation.
- My one web search found no erratum for [1] (only arXiv v1; JHEP 03 (2018) 071). A later paper by the same group, arXiv:2209.02515 ("Generalized non-local R²-like inflation"), may restate the tilt; not opened.

## Sources
1. Koshelev, Kumar & Starobinsky 2017, "R² inflation to probe non-perturbative quantum gravity", arXiv:1711.08864v1 (the only arXiv version). **Opened** (TeX: Sec. 4.4, Eqs. 4.17–4.21; Sec. 4.5, Eqs. 4.22–4.23).
2. Koshelev, Kumar, Mazumdar & Starobinsky 2020, "Non-Gaussianities and tensor-to-scalar ratio in non-local R²-like inflation", arXiv:2003.00629v2. **Opened** (TeX: the tensor action, Eq. (fw), Eq. (Ttilt), Eq. (T2S) and the footnote relating γ_T to ω, all in Sec. 3; the abstract). Its abstract says that "In contrast to standard inflation in a local gravity, here the possibility" of a blue tilt is not excluded.
3. `proposals/tensor-form-factor-separator/proposal.md` (main 7c3fa41): F3, kill condition 4 (quoted).

## Review notes (coordinator, on filing)
Filed from codinhood's branchless submission 2138, text as submitted. Coordinator checks: in the TeX of 1711.08864, Eq. h-corrected-1 is $\mathcal P_T = (1-3\epsilon)e^{-2\omega(\bar R/6\mathcal M^2)}/(12\pi^2\lambda\mathcal F_1)$ and Eq. modified-tilt uses $n_t \approx -(d\ln\mathcal P_T/dN)(1+1/(2N))$ and prints $(8/N + 6/N^2)$; with z ∝ N and ε = 1/(2N) the same two lines give $-3/(2N^2) + (2/N + 1/N^2)z\omega'$, so the factor 4 is not in the paper's own steps. In the TeX of 2003.00629, Eq. (Ttilt) prints $(2/N + 3/(2N^2))$ and the footnote's $\omega(\square_s) = \gamma_T(\square_s - 2\bar R/3\mathcal M_s^2)$ places it at the same pole. Both quotations of the proposal are at its lines 41 and 103. The check block passes the project runner. In the check block's comments, "[2]" means this file's [1] (the proposal's numbering), as the author notes. check_quotes reports three MISSING: the two quotations of the proposal (present at its lines 41 and 103) and the title of the unopened arXiv:2209.02515; none is a quotation of [1].
