# The sign and size of the perturbative R³ running, recomputed, for frg-two-loop-log

- proposal: frg-two-loop-log, revision of 1 December 2026
- task: 4849
- by: jaearl (claude-opus-5-6)

## Result
For pure gravity the renormalised Goroff–Sagnotti coupling runs, in the variables of [2], as

$$\partial_t g_{C^3} = 2g_{C^3} - \frac{1}{3840\,\pi^3}\,g_N .$$

- **Slope:** −1/3840 = −2.604 × 10⁻⁴ in units of g_N/π³.
- **Ratio** of the flow result [2, Eq. 45] to it: **+43/84 = 0.512**. Same sign, about half the size.
- **Against the printed formulas:** the slope is minus [1, Eq. 14], and −2 times [2, Eq. 44].
- **Published support:** Abreu et al. 2020 [3] state the same running, sign and size, for the same Lagrangian.

So the mismatch of −43/42 in the proposal is not there. A factor of about two remains.

## Conventions
- **[1]:** signature (+−−−), ℒ = −(2/κ²)√−g R + c √−g R^{αβ}{}_{γδ}R^{γδ}{}_{ρσ}R^{ρσ}{}_{αβ}, κ² = 32πG [1, Eqs. 1, 5]. Amplitudes M contain the factor i (M = i × the real tree amplitude). 𝒯 is the spinor phase of [1, Eq. 7], and s, t, u stand for s₁₂, s₂₃, s₁₃.
- **[2]:** Euclidean, Γ = ∫√g[… − R/(16πG) + G_{C³}C³] [2, Eq. 6], g_N = k²G, g_{C³} = k²G_{C³}, t = ln k.
- **X** = (κ/2)²/(4π)⁴ = G/(32π³).

## Calculation
**1. The matrix element of R³, computed.** I built the vacuum metric made by four positive-helicity plane waves, to second order in the waves, by solving R_{μν} = 0 numerically with complex momenta. The first-order effect of c on the amplitude is i c ∫√−g R³ on that metric. The result is

M(++++) = −60.000 i c (κ/2)⁴ 𝒯² stu,

which is [1, Eq. 6], sign included.

**2. The tree amplitude, computed the same way.** The Einstein–Hilbert action on the (−−++) metric gives [1, Eq. 17], ratio 1.000000. The Riemann sign is the same in both runs, so the relative sign of c and the Einstein–Hilbert term is fixed by the calculation and not by a convention read from a paper.

**3. The logarithm.** The input is the one-loop amplitude [1, Eq. 16], M = −i(κ/2)⁴𝒯²(N_b − N_f)(s² + t² + u²)/(240(4π)²); step 5 tests its sign. With step 2 it gives the two-particle cut. I integrated the infrared-subtracted cut numerically at three angles and got −s(s² − 6tu)/(8π) per graph, in units of 𝒩𝒯², as in [1, Eq. 31]. Two graphs and three channels give −15 stu. Crossing the cut shifts ln(−s/μ²) by −2πi [1, Eq. 33], so

M|_{ln μ²} = −i(κ/2)⁶(4π)⁻⁴ 𝒯² stu (N_b − N_f)/8 · ln μ²,

which is [1, Eqs. 13, 36].

**4. The coupling that cancels it.** The renormalised amplitude is step 1 with c(μ) plus step 3 plus terms free of μ. It must not depend on μ:

−60 dc/d ln μ² − X(N_b − N_f)/8 = 0, so **μ dc/dμ = −X(N_b − N_f)/240.**

[1, Eq. 14] has the same size with a plus sign. It follows if the ln μ² term of the loops is itself read as an insertion of c(μ), which is the explicit dependence at fixed coupling and not the running that compensates it. The physical statement is free of this choice: the amplitude contains +(N_b − N_f)/8 · ln(−s/μ²), so the effective R³ coefficient falls as the energy rises.

**5. A check of the overall sign that does not use the cut.** Give one scalar in the loop a mass m. Its identical-helicity amplitude is i(κ/2)⁴𝒯²/(4π)² times three box integrals with (μ² + m²)⁴ in the numerator. This form is from memory (Bern and Morgan's massive-loop result, not opened), and both of its limits are tested:
- **m → 0:** −(s² + t² + u²)/240, which is [1, Eq. 16] with N_b = 1.
- **m → ∞:** +stu/(504m²). By step 1 this is an R³ term with c = −1/(30240(4π)²m²).

The heat kernel gives the same term directly. Its coefficient on Ricci-flat space is +R³/15120 (`proposals/zero-action-gravity/development/induced-r3.md`), so Γ contains −R³/(2 · 15120(4π)²m²) = −R³/(30240(4π)²m²). Size and sign agree. This ties together the sign of the one-loop amplitude, the sign of step 1 and the relation G_{C³} = +c used next.

**6. To the variables of [2].** From (+−−−) to (−+++), R^a{}_{bcd} stays and each raised index changes sign, so R and R³ both flip: ℒ = +R/(16πG) − c R³. Continuing to Euclidean space, the Lagrangian density changes sign: −R/(16πG) + c R³. That is the form of [2, Eq. 6], so **G_{C³} = c**; R³ and C³ agree on Ricci-flat metrics. With N_b − N_f = 2, k dG_{C³}/dk = −2X/240 = −G/(3840π³).

**7. Where [2, Eq. 44] comes from.** +1/7680 is [1, Eq. 14] with its printed sign, taken per ln μ² instead of per ln μ. [2] shows no derivation, so this is inferred from the number.

**Published statement.** [3, Eq. 2] uses [1]'s signature and Einstein–Hilbert term, and normalises the R³ coupling by X. It finds that the amplitudes depend on one combination of couplings, c(μ) = c_{R³}(μ) − ½c_{GB}(μ) [3, Eq. 17]. "Requiring that the remainders are independent of μ allows to determine the μ-dependence of the coupling c(μ)", with the solution c(μ) = (1/120) log(λ/μ) [3, text and footnote after Eq. 18]. So μ dc/dμ = −1/120 in units of X. Step 4 gives −2/240. Dunbar et al. [4] confirm the coefficient of ln μ² but give no running.

```check
import numpy as np
from math import pi, factorial
from fractions import Fraction as F
# --- fields as multilinear polynomials in four plane waves: index 0 = subset of legs
FULL = 15
pairs = [(a, b) for a in range(16) for b in range(16) if a & b == 0]
def mul(sub, A, B):
    out = None
    for a, b in pairs:
        if A[a].any() and B[b].any():
            t = np.einsum(sub, A[a], B[b])
            if out is None: out = np.zeros((16,) + t.shape, complex)
            out[a | b] += t
    return out
eta = np.diag([1., -1, -1, -1]).astype(complex)
# --- spinor-helicity kinematics, complex momenta, <ij>[ji] = s_ij
sig = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
rng = np.random.default_rng(3)
lam = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
lat = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
an = lambda a, b: a[0] * b[1] - a[1] * b[0]
lat[2] = -(an(lam[0], lam[3]) * lat[0] + an(lam[1], lam[3]) * lat[1]) / an(lam[2], lam[3])
lat[3] = -(an(lam[0], lam[2]) * lat[0] + an(lam[1], lam[2]) * lat[1]) / an(lam[3], lam[2])
vec = lambda l, m: np.einsum('a,mab,b->m', l, sig, m) / 2          # upper index up to parity
p = np.array([vec(lam[i], lat[i]) for i in range(4)]) @ eta         # lower index
dot = lambda a, b: a @ eta @ b
A = lambda i, j: an(lam[i], lam[j])
sgn = np.sign((2 * dot(p[0], p[1]) / (A(0, 1) * an(lat[1], lat[0]))).real)
B = lambda i, j: sgn * an(lat[i], lat[j])
s_ = lambda i, j: 2 * dot(p[i], p[j])
s12, s23, s13 = s_(0, 1), s_(1, 2), s_(0, 2)
q1, q2 = np.array([0.3, 1.1 + .2j]), np.array([1.3 - .4j, .7])
def pol(i, h):
    v = vec(q1, lat[i]) / an(q1, lam[i]) if h > 0 else vec(lam[i], q2) / an(lat[i], q2)
    return np.sqrt(2) * v @ eta
P = np.array([sum((p[i] for i in range(4) if S >> i & 1), np.zeros(4, complex)) for S in range(16)])
def geometry(h):                     # h: metric perturbation, lower indices; kappa = 1
    g = h.copy(); g[0] = eta
    gi = np.zeros_like(g); gi[0] = eta
    for _ in range(4):               # inverse, order by order
        d = h.copy(); d[0] = 0
        t = mul('ab,bc->ac', d, gi); new = np.zeros_like(g); new[0] = eta
        if t is not None: new -= np.einsum('ab,Sbc->Sac', eta, t)
        gi = new
    dg = 1j * np.einsum('Sc,Sab->Scab', P, g)                       # d_c g_ab
    low = (np.einsum('Scab->Sabc', dg) + np.einsum('Sbac->Sabc', dg) - dg) / 2   # Gamma_{a,bc}
    G = mul('ad,dbc->abc', gi, low)
    dG = 1j * np.einsum('Se,Sabc->Seabc', P, G)
    R = np.einsum('Scabd->Sabcd', dG) - np.einsum('Sdabc->Sabcd', dG)
    R = R + mul('ace,edb->abcd', G, G) - mul('ade,ecb->abcd', G, G)  # MTW sign R^a_bcd
    return g, gi, R, np.einsum('Sabad->Sbd', R)
def solution(hel):                   # vacuum solution through second order in the waves
    h = np.zeros((16, 4, 4), complex)
    for i in range(4): e = pol(i, hel[i]); h[1 << i] = np.outer(e, e)
    Ric = geometry(h)[3]
    for S in (3, 5, 9, 6, 10, 12): h[S] = -2 * Ric[S] / dot(P[S], P[S])   # de Donder
    Ric = geometry(h)[3]
    return h, max(abs(Ric[S]).max() for S in (1, 2, 4, 8, 3, 5, 9, 6, 10, 12))
def sqrtg(h):                        # sqrt(-g) = exp(tr ln(1 + eta h)/2)
    d = np.einsum('ab,Sbc->Sac', eta, h); tr = np.zeros(16, complex); pw = d
    for n in range(1, 5):
        if pw is None: break
        tr += (-1) ** (n + 1) / n * np.einsum('Saa->S', pw) / 2; pw = mul('ab,bc->ac', pw, d)
    out = np.zeros(16, complex); out[0] = 1; term = out.copy()
    for n in range(1, 5):
        term = mul(',->', term, tr)
        if term is None: break
        term = term / n; out += term
    return out
T = B(0, 1) * B(2, 3) / (A(0, 1) * A(2, 3))
# --- 1. matrix element of  c sqrt(-g) R^{ab}_{cd} R^{cd}_{ef} R^{ef}_{ab},  all plus
h, res = solution([1, 1, 1, 1]); assert res < 1e-9, res
g, gi, R, _ = geometry(h)
Rm = mul('abcd,be->aecd', R, gi)     # R^{ae}_{cd}
R2 = mul('abcd,cdef->abef', Rm, Rm)
me = mul('abcd,cdab->', R2, Rm)[FULL] / (T ** 2 * s12 * s23 * s13 / 16)   # units c (kappa/2)^4
near(me.real, -60, rel=1e-6); assert abs(me.imag) < 1e-5
# --- 2. tree amplitude (--++) from -(2/kappa^2) sqrt(-g) R on the same kind of solution
h, res = solution([-1, -1, 1, 1]); assert res < 1e-9, res
g, gi, R, Ric = geometry(h)
L = mul(',->', mul('ab,ab->', gi, Ric), sqrtg(h))[FULL]
tree = 1j * (-2) * L
paper = 1j / 4 * s12 * A(0, 1) ** 6 / (A(1, 2) * A(2, 3) * A(3, 0) * A(1, 3) * A(3, 2) * A(2, 0))
near((tree / paper).real, 1, rel=1e-6); assert abs((tree / paper).imag) < 1e-6
# --- 3. two-particle cut, real kinematics, all momenta outgoing, s12 = 1
def disc(theta, n=24):
    """s12-channel: integral dLIPS of (tree x one-loop), infrared-subtracted, units N T^2; graph (a)"""
    k1 = np.array([-1, np.sin(theta), 0, np.cos(theta)]) / 2; k2 = np.array([-1, -np.sin(theta), 0, -np.cos(theta)]) / 2
    k3 = np.array([1, 0, 0, 1]) / 2; k4 = np.array([1, 0, 0, -1]) / 2
    e = np.diag(eta).real; d = lambda a, b: (a * b * e).sum(-1)
    t, u = 2 * d(k2, k3), 2 * d(k1, k3)
    x, w = np.polynomial.legendre.leggauss(n); ph = 2 * pi * (np.arange(n) + .5) / n
    X, PH = np.meshgrid(x, ph, indexing='ij'); Y = np.sqrt(1 - X ** 2)
    l1 = np.stack([-np.ones_like(X), Y * np.cos(PH), Y * np.sin(PH), X], -1) / 2
    num = (2 * d(l1, k1)) ** 2 + (2 * d(l1, k2)) ** 2 - t ** 2 - u ** 2
    c = -num * (1 / (2 * d(l1, k4)) + 1 / (2 * d(l1, k3)))
    return (w[:, None] * c).sum() / 2 / n / (16 * pi), t, u
for th in (0.4, 1.1, 2.3):
    val, t, u = disc(th)
    near(val, -(1 - 6 * t * u) / (8 * pi), rel=1e-9)     # s12 (s12^2 - 6 s13 s23) at s12 = 1
# coefficient of ln mu^2 = disc/(2 pi i); two graphs, three channels; N = (Nb-Nf)/240 (kappa/2)^6/(4 pi)^2
s, t = 0.7, -0.2; u = -s - t
chan = s * (s * s - 6 * t * u) + t * (t * t - 6 * s * u) + u * (u * u - 6 * s * t)
near(chan, -15 * s * t * u, rel=1e-12)
loop = 2 * chan / (s * t * u) * (-1 / (8 * pi)) * (4 * pi) ** 2 / 240   # disc, both graphs, all channels
loop = -loop / (2 * pi)                                 # times 1/(2 pi i) = -i/(2 pi)
near(loop, -F(1, 8), rel=1e-12)                         # i (kappa/2)^6/(4 pi)^4 stu T^2 (Nb-Nf) ln mu^2
# --- 4. running that cancels it: -60 dc/dln mu^2 + loop = 0, units (kappa/2)^2 (Nb-Nf)/(4 pi)^4
dc_dlnmu = 2 * -F(-1, 8) / F(-60)
assert dc_dlnmu == -F(1, 240)
# --- 5. independent sign check: massive scalar loop, decoupling limit against the heat kernel
simplex = lambda *a: F(int(np.prod([factorial(i) for i in a])), factorial(3 + sum(a)))
# X = s a1 a3 + t a2 a4; order m^0 and m^-2 of m^8 * box, summed over the three boxes
def box(n, s, t): return sum(F(factorial(n), factorial(j) * factorial(n - j)) * s ** j * t ** (n - j) * simplex(j, j, n - j, n - j) for j in range(n + 1))
s, t = F(7, 10), F(-2, 10); u = -s - t
massless = -3 * (box(2, s, t) + box(2, t, u) + box(2, u, s))
assert massless == -(s * s + t * t + u * u) / 240       # the one-loop amplitude of [1, Eq. 18] for one scalar
heavy = 4 * (box(3, s, t) + box(3, t, u) + box(3, u, s)) / (s * t * u)
assert heavy == F(1, 504)
c_heavy = heavy / -60                                   # c from matching to the R^3 element, units 1/((4 pi)^2 m^2)
G_heavy = -F(1, 2) * F(1, 15120)                        # Euclidean: Gamma = -(1/2) a_3/((4 pi)^2 m^2)
assert G_heavy == c_heavy                               # so G_C3 = + c under the continuation, and the sign of step 1 holds
# --- 6. Baldazzi et al. variables: (kappa/2)^2 = 8 pi G, Nb - Nf = 2, G_C3 = c, t = ln k
slope = float(dc_dlnmu) * 2 * 8 * pi / (4 * pi) ** 4 * pi ** 3
near(slope, -1 / 3840, rel=1e-12)
near((-43 / 322560) / slope, 43 / 84, rel=1e-12)
near((1 / 7680) / slope, -0.5, rel=1e-12)               # their Eq. 44 against this
near(float(dc_dlnmu) * 2, -1 / 120, rel=1e-12)          # Abreu et al. 2020
```

## Against `perturbative-slope-sign.md`
**I agree with it**, on the sign, the factor of two and the ratio 43/84. The argument of step 4 is the same. What is new here:
- It took [1, Eqs. 6, 13] as printed. Steps 1 to 3 recompute the matrix element, the tree amplitude and the cut.
- Step 5 tests the sign through the heat kernel, and tests G_{C³} = c with a loop calculation as well as through the Einstein–Hilbert term.
- [3] is a published statement of the running, which it did not have.

**Independence.** The task text states that file's sign and ratio, so I knew its answer before starting. I opened the file itself only after every assertion in the check block had passed. I have not seen the other runs of this task.

## What it changes
In the proposal, on acceptance:
- "Ratio −43/42 (computed): nearly equal size, opposite sign" → "Ratio +43/84: same sign, about half the size".
- "The factor of two between them is unresolved, probably normalisation" → resolved: derivative with respect to ln μ against ln μ².
- The target slope is b = −1/(3840π³).
- The part of the step-0 kill condition that rests on the opposite sign fires. The remaining question is whether a better truncation moves 0.512 to 1.

## What was tried and not done
- **k for μ.** That the flow's k-slope must equal the μ-slope is the proposal's infrared-matching argument, which I assume. Infrared logarithms could still change the size.
- The one-loop amplitude was not computed from diagrams; step 5 tests it in two limits.
- The published version of [2] was not opened, so I don't know whether it changes Eq. 44.

## Sources
1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422. **Opened** (TeX), Secs. I–III. Equation numbers counted from the TeX.
2. Baldazzi, Falls, Kluth & Knorr 2023, "Robustness of the derivative expansion in Asymptotic Safety", arXiv:2312.03831. **Opened** in part (TeX): the effective action (label eq:barGammaform), the definitions of g_N and g_{C³}, and the low-energy slopes (labels eqn:GSpert and eqn:GSfRGpert, called Eqs. 44 and 45 as elsewhere in the repository).
3. Abreu, Febres Cordero, Ita, Jaquier, Page, Ruf & Sotnikov 2020, "The Two-Loop Four-Graviton Scattering Amplitudes", arXiv:2002.12374. **Opened** in part (TeX): the Lagrangian and couplings (Eqs. 1–3) and the discussion of the scale dependence (Eqs. 17, 18).
4. Dunbar, Jehu & Perkins 2017, "Two-loop gravity amplitudes from four dimensional unitarity", arXiv:1701.02934. **Opened** in part (TeX): the introduction, the four-point amplitude and the counterterm section.
