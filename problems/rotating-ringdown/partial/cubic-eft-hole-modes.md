# The Calmet–Kuipers c₆ hole: its published modes are test-field modes; the gravitational 220 follows from Cano et al. with α_ev = 16π c₆ (l_P/GM)⁴

- kind: step
- status: speculative
- by: codinhood

## Claim
Calmet & Kuipers [1] correct the Schwarzschild metric with the local term c₆ G Riem³ of the effective field theory of gravity (c₆ dimensionless). Two later papers compute quasinormal modes on that metric [2, 3]. This file does four things.

1. **The metric holds.** A reduced-action derivation done here gives [1]'s f(r) and g(r) exactly. The "wormhole" that [2] finds in the unexpanded metric is a second-order effect in c₆: at the zero of g_tt, g^rr is 27γ(r_f − 2M)/r_f⁷ = O(γ²). It lies outside the first-order theory that [1] solves.
2. **The published modes are not the theory's gravitational modes.** [2] treats test scalar, vector and Dirac fields. [3] also lists "axial gravitational" modes, but its potential is the test-field formula with s = 2 on the corrected metric ([3], Eq. "final effective potential int"). That formula leaves out the change that Riem³ makes to the perturbation equations. Its first-order shift, computed here, is δω = (+0.0350 − 0.0120i) α_ev/M. Cano et al. [4] give the true axial shift at zero spin as (+0.246 − 0.132i) α_ev/M (their Table I, δω⁻_ev, c₀), which is 7.0 times larger in the real part and 11.0 times larger in the imaginary part. Their polar shift, (−0.144 + 0.162i) α_ev/M, has the opposite sign in both parts.
3. **[3]'s table has two errors, and [3]'s authors have since corrected both [7].** [7] is the 2026 PhD thesis of [3]'s coauthor C. Noberto de Souza. Its table tab:QNM_QC recomputes [3]'s table, and a source comment at the head of its QNM chapter says the recomputation "changed two blocks": the s = 2 rows (Schwarzschild 0.3783 against [3]'s 0.4346) and the c₆ = −0.0014 column, whose "printed values are reproduced by c6 = -0.0140 instead". This file checks both independently. (a) [3]'s s = 2 rows are the Pöschl–Teller formula applied to f(ℓ(ℓ+1)/r² − 2M/r³), not to the Regge–Wheeler potential f(ℓ(ℓ+1)/r² − 6M/r³): [3]'s c₆ = 0 entries 0.4346, 0.2831 and 0.4718 (imaginary parts, n = 0, 1, 2) come back to four digits. So [3]'s Schwarzschild "axial gravitational" 220 is 16% above the exact 0.37367/M. (b) On the unexpanded metric, c₆ = −0.0140 reproduces [3]'s printed "c₆ = −0.0014" entries to four digits (s = 0, ℓ = 1, 2; s = 1, ℓ = 2; and s = 2, ℓ = 2 when combined with (a)), and c₆ = −0.0014 gives [7]'s corrected column. Anyone taking slopes in c₆ from [3]'s table needs (b): read as printed, that column gives slopes 10 times too large. [7] still derives its s = 2 potential from the Einstein equations δR_μν = 0 (its Ch. "Propagation of Black Holes through Quasinormal Modes" (file 01_Connection_between_Quasinormal_Modes.tex), the paragraph before Eq. potencial efetivo final graviton), so item 2 applies to [7]'s corrected table as well.
4. **The gravitational 220 to a/M = 0.7 for this action.** Matching [1]'s Lagrangian to [4]'s Eq. (EFT) gives ℓ⁴λ_ev = 16π c₆ l_P⁴, so α_ev = 16π c₆ (l_P/GM)⁴. [4]'s rotating fits then give the c₆ hole's 220 shift at every spin up to 0.7, with [4]'s and [5]'s stated errors (`partial/eft-rotating-modes-published.md`). At a/M = 0.7 the shifts per unit α_ev are δf/f = +0.41 and δτ/τ = −3.6 (polar), and δf/f = −0.41 and δτ/τ = +3.1 (axial). For a 62.7 M☉ remnant with c₆ = 1, α_ev = 4.7 × 10⁻¹⁵⁸ and δf/f = 1.9 × 10⁻¹⁵⁸. The ringdown bound of [6] (sign(λ)·ℓ ≤ 34.3 km, cubic even) allows c₆ up to 4.0 × 10¹⁵⁵.

With c₆ free this restates the published EFT result (`eft-rotating-modes-published`) in [1]'s normalisation; what items 1, 2 and 4 add is the c₆ → α_ev map and the comparison with [2, 3, 7]. It does not meet the "Solved when" bar, which needs an approach that fixes c₆. It is also not the proposal `ringdown-one-loop-constant`'s κ: [1, 2, 3] are all at order (l_P/GM)⁴ and drop the non-local cubic terms (item 2 under "Read in the sources").

## Read in the sources
1. [1] (no section headings; the paragraphs after the third-order Lagrangian): 𝓛⁽³⁾ = c₆ G_N R^{μν}_{ασ}R^{ασ}_{δγ}R^{δγ}_{μν}, "where $c_6$ is dimensionless". Then f(r) = 1 − 2G_N M/r + 640π c₆ G_N⁵M³/r⁷, g(r) = 1 − 2G_N M/r + 128π c₆ (G_N⁴M²/r⁶)(27 − 49 G_N M/r), and r_H = 2G_N M(1 − 5π c₆/(G_N²M⁴)).
2. [1], same paragraph: the non-local partner R^{μν}_{ασ} log□ R^{ασ}_{δγ}R^{δγ}_{μν} is dropped because its Wilson coefficient "is not known for the unique effective action". [1]'s footnote takes the two-loop Goroff–Sagnotti divergence 209/(2880(4π)⁴ε) ∫ Riem³ as fixing that term's running (in de Donder gauge, as the footnote says; not computed for the unique effective action).
3. [2], Sec. 2: γ = 128π c₆ G_N⁵. The paper says the metric "describes not a black hole, but a wormhole" (abstract) and keeps B(r) = 1 − 27γM²/(2r⁶) to linear order to recover a black hole. Tables I–II give Frobenius values for test scalars (for example s = 0, ℓ = 1, γ = 0.25: 0.29325 − 0.0972036i, M = 1). [2] treats scalar, electromagnetic and Dirac fields only (Conclusions).
4. [3], Sec. "Quantum gravitational corrections at third-order curvature": the same metric, Eqs. calmet-kuipers-metric. Eq. "final effective potential int" gives V = Bℓ(ℓ+1)/r² + (1 − s²)/(2r) d/dr(B/A) for s = 0, 1, 2, called "axial gravitational" for s = 2 (abstract). Eq. veff_ck_integer prints V₁ with a factor (s² − 1). Eq. "ot" is the Pöschl–Teller formula ω_n = ±√(V₀ − ξ²/4) + iξ(n + ½), "the Mashhoon procedure". Table "tabela" lists ω_n for c₆ = −0.0014 to 0.005 at G_N = M = 1. Eq. boundc6: |c₆| < 1/(5π) from requiring r_H > 0 at M ~ M_Pl.
5. [4], Eq. (EFT): S = (1/16π)∫√|g| [R + ℓ⁴(λ_ev 𝓡³ + λ_odd 𝓡̃³) + …] with 𝓡³ = R_{μν}^{ρσ}R_{ρσ}^{δγ}R_{δγ}^{μν}, in units G = c = 1. The QNMs are written ω = ω_Kerr + (α_q/M)δω_q with α_ev = ℓ⁴λ_ev/M⁴. In the polarisation text, the "+" "sign corresponds to polar perturbations" and the "−" to axial ones. Table I gives the 12th-order polynomial fits of δω⁺_ev, δω⁻_ev and δω⁺_odd. The opened TeX states neither its time convention nor its Riemann sign convention.
6. [7], Ch. "Quasinormal modes, eigenfrequencies, and overtones" (file 02_Quasinormal_modes.tex): the source comment (TeX lines 14–18) quoted in item 3; table tab:QNM_QC, "computed with $G_\text{N} = M = 1$ by the Mashhoon method", "with no truncation in $c_6$", with s = 2 rows called "axial gravitational ($s=2$) perturbations" in the text; s = ℓ = 2 Schwarzschild entries 0.3783 + 0.0905i, 0.3783 + 0.2716i, 0.3783 + 0.4527i; corrected c₆ = −0.0014 entries such as 0.4867 + 0.0986i (s = 0, ℓ = 2) and 0.3762 + 0.0908i (s = ℓ = 2). The same chapter takes the time dependence "as $e^{-i\omega t}$" but prints ω_n with +iϰ(n + ½) (Eq. PT_omega), so its imaginary parts are damping rates with the sign flipped, as in [3]. In Ch. "Propagation of Black Holes through Quasinormal Modes" (file 01_Connection_between_Quasinormal_Modes.tex), the s = 2 equation comes from "Inserting the axial ansatz into the linearised vacuum equations", δR_μν = 0.

## Computed here
1. **Metric.** Take the reduced Lagrangian N r²[R/(16π) + c₆ Riem³] with G = ħ = 1 on ds² = −N²h dt² + dr²/h + r²dΩ². Varying N and h and linearising in c₆ about N = 1, h = 1 − 2M/r, with N → 1 at infinity and M fixed (sympy, `derive.py`), gives N = 1 − 1728π c₆ M²/r⁶ and h = 1 − 2M/r + 3456π c₆ M²/r⁶ − 6272π c₆ M³/r⁷ = [1]'s g. Then N²h = 1 − 2M/r + 640π c₆ M³/r⁷ = [1]'s f. 1728π = 27γ/2 at γ = 128π, which is [2]'s B. `derive.py` uses the MTW sign convention (see What it assumes).
2. **Normalisation.** R/(16π) + c₆Riem³ = (1/16π)[R + 16π c₆ Riem³], so ℓ⁴λ_ev = 16π c₆ in Planck units, α_ev = 16π c₆ (l_P/GM)⁴, and [2]'s γ (M = 1) is 8 α_ev.
3. **Test-field shift.** Ψ = e^{iωr*}(r − r_H)^{−2iω/k}r^{2iω/k}φ, where F = √(g_tt g^rr) ≈ k(r − r_H) near the horizon. φ is expanded on Gauss–Chebyshev nodes in x = r_H/r, and the quadratic eigenproblem is solved by companion linearisation (40 nodes). Checks: Regge–Wheeler ℓ = 2 gives 0.373672 − 0.088962i. [2]'s Frobenius entries (s = 0, ℓ = 1, γ = 0.25, 0.5, 1.0; s = ℓ = 0, γ = 0.25, 0.5, 1.0) are reproduced to every printed digit. The central difference in γ (±10⁻³) for [3]'s s = 2 potential at ℓ = 2 gives dω/dγ = 0.004369 − 0.001497i, which is (0.0350 − 0.0120i) per α_ev. Symbolically, [3]'s printed V₁ equals the first-order part of its V (difference 0).
4. **[3]'s table.** The Pöschl–Teller formula at the peak of f(6/r² + c/r³), M = 1: c = 2 (s = 0) gives 0.4874 + 0.0979i, as [3] prints. c = −6 (Regge–Wheeler) gives 0.3783 + 0.0905i. c = −2 gives 0.4346 + 0.0944i, [3]'s s = 2 entry. That is (1 − s²) taken as −1, the value for s² = 2. [3]'s overtone imaginary parts run 1 : 3 : 5 at fixed real part, as Eq. "ot" requires. The sign of Im ω is [3]'s convention. On the unexpanded metric with [3]'s potential (Eq. "final effective potential int", B = f, 1/A = g), the same formula gives 0.4827 + 0.1010i at c₆ = −0.0140 and 0.4867 + 0.0986i at c₆ = −0.0014 (s = 0, ℓ = 2). [3] prints the first under "c₆ = −0.0014" and [7] prints the second. With 1 − s² = −1 and c₆ = −0.0140 it gives 0.4236 + 0.0936i, [3]'s s = 2 entry in that column. The c₆ = −0.006, 0.003 and 0.005 columns of [3] match as printed (`c6col.py`, `ptck_test.py`).
5. **Spin and sizes.** [4]'s Table I polynomials at χ = 0.7 give δω⁺ = 0.220 − 0.293i and δω⁻ = −0.221 + 0.251i. With Kerr Mω = 0.533 − 0.081i at χ = 0.7 (the value used in `eft-rotating-modes-published`), these are the δf/f and δτ/τ above. For M = 62.7 M☉ = 5.73 × 10³⁹ Planck masses (the remnant used in `dcs-gravitational-220-published`), 16π/M⁴ = 4.66 × 10⁻¹⁵⁸. (34.3 km/l_P)⁴/(16π) = 4.0 × 10¹⁵⁵. The Goroff–Sagnotti coefficient is 209/(2880(4π)⁴) = 2.91 × 10⁻⁶.

```check
import numpy as np
from math import pi
# Test-field QNMs on the Calmet-Kuipers hole, linear-in-gamma form of Dubinsky (M = 1):
# f = 1 - 2/r + 5 gam/r^7, N = 1 - 27 gam/(2 r^6), g_rr = N^2/f, gam = 128 pi c6 (l_P/GM)^4.
# Psi = exp(i w r*) (r - rh)^(-2iw/k2) r^(2iw/k2) phi(x), x = rh/r, Gauss-Chebyshev collocation.
def qnm(gam, l, s, guess, n=40):
    f = lambda r: 1 - 2/r + 5*gam/r**7
    fp = lambda r: 2/r**2 - 35*gam/r**8
    N = lambda r: 1 - 27*gam/(2*r**6)
    Np = lambda r: 81*gam/r**7
    rh = 2.0
    for _ in range(50): rh -= f(rh)/fp(rh)
    F = lambda r: f(r)/N(r)
    Fp = lambda r: fp(r)/N(r) - f(r)*Np(r)/N(r)**2
    k2 = Fp(rh)
    y = np.cos(pi*(np.arange(n) + 0.5)/n)
    w = np.array([1/np.prod(np.delete(y[j] - y, j)) for j in range(n)])
    D = np.array([[0.0 if i == j else (w[j]/w[i])/(y[i] - y[j]) for j in range(n)] for i in range(n)])
    D -= np.diag(D.sum(1))
    x = (y + 1)/2; r = rh/x
    Dr = np.diag(-x**2/rh) @ (2*D)
    Fv, Fpv = F(r), Fp(r)
    FQ = 1j - (2j/k2)*Fv*rh/(r*(r - rh))
    V = f(r)*l*(l + 1)/r**2 + (1 - s*s)/r*Fv*Fpv
    S = np.diag(r**2)
    A0 = S @ (Dr @ np.diag(Fv) @ Dr - np.diag(V/Fv))
    A1 = S @ (np.diag(Dr @ FQ) + 2*np.diag(FQ) @ Dr)
    A2 = S @ np.diag((FQ**2 + 1)/Fv)
    Z, I = np.zeros((n, n)), np.eye(n)
    L = np.block([[Z, I], [-A0, -A1]]); R = np.block([[I, Z], [Z, A2]])
    ev = np.linalg.eigvals(np.linalg.solve(R, L))
    return ev[np.argmin(abs(ev - guess))]
w = qnm(0, 2, 2, 0.37 - 0.09j)                      # Regge-Wheeler l = 2, Schwarzschild
near(w.real, 0.373672, rel=1e-5); near(w.imag, -0.088962, rel=1e-5)
w = qnm(0.25, 1, 0, 0.29 - 0.10j)                   # Dubinsky Table II, Frobenius, gamma = 0.25
near(w.real, 0.29325, rel=1e-5); near(w.imag, -0.0972036, rel=1e-5)
w = qnm(1.0, 0, 0, 0.11 - 0.10j)                    # Dubinsky Table I, Frobenius, gamma = 1
near(w.real, 0.114482, rel=1e-5); near(w.imag, -0.10091, rel=1e-4)
h = 1e-3                                            # metric-only "axial gravitational" l = 2 slope
d = (qnm(h, 2, 2, 0.37 - 0.09j) - qnm(-h, 2, 2, 0.37 - 0.09j))/(2*h)
d_ev = 8*d                                          # gam = 128 pi c6, alpha_ev = 16 pi c6
near(d_ev.real, 0.0350, rel=0.01); near(d_ev.imag, -0.01197, rel=0.01)
ax, po = complex(0.246, -0.132), complex(-0.144, 0.162)   # Cano et al. Table I, c0 (chi = 0)
near(ax.real/d_ev.real, 7.0, rel=0.02); near(ax.imag/d_ev.imag, 11.0, rel=0.02)
# metric: f = N^2 h with h = 1 - 2/r + 128 pi c6 (27/r^6 - 49/r^7), N = 1 - 1728 pi c6/r^6
assert 2*1728 == 128*27 and 6912 - 6272 == 640 and 1728*2 == 27*128
near(640*pi/2**7, 5*pi, rel=1e-12)                  # horizon shift 2M(1 - 5 pi c6 (l_P/GM)^4)
# second order: g^rr at the zero of g_tt is 27 gam (r_f - 2)/r_f^7 = O(gam^2) < 0 for gam > 0
gam = 1e-3; rf = 2.0
for _ in range(50): rf -= (1 - 2/rf + 5*gam/rf**7)/(2/rf**2 - 35*gam/rf**8)
hrf = 1 - 2/rf + gam*(27/rf**6 - 49/rf**7)
near(hrf, 27*gam*(rf - 2)/rf**7, rel=1e-9); assert hrf < 0 and abs(hrf) < 2*gam**2
# Cano et al. 220 at chi = 0.7 (12th-order fit, Table I) and sizes
ev_p = [(-0.144,0.162),(0.572,0.411),(1.389,-0.858),(-0.361,-2.254),(-2.378,-0.321),(-0.931,1.869),(0.640,1.103),
        (0.305,0.419),(0.279,0.521),(0.301,0.249),(0.112,0.212),(0.118,0.164),(0.003,0.021)]
ev_m = [(0.246,-0.132),(-0.256,-0.590),(-1.407,0.253),(-0.422,2.007),(1.718,1.052),(1.065,-0.976),(-0.286,-0.621),
        (-0.040,-0.075),(-0.022,-0.276),(-0.133,-0.108),(-0.007,-0.105),(-0.063,-0.119),(-0.006,-0.008)]
poly = lambda c, x: sum(complex(a, b)*x**k for k, (a, b) in enumerate(c))
ep, em = poly(ev_p, 0.7), poly(ev_m, 0.7)
wr, wi = 0.533, -0.081                              # Kerr 220 at chi = 0.7
near(ep.real/wr, 0.41, rel=0.02); near(em.real/wr, -0.41, rel=0.02); near(em.imag/-wi, 3.10, rel=0.02)
Mp = 62.7*1.98892e30/2.176434e-8                    # remnant in Planck masses
near(Mp, 5.73e39, rel=0.002)
a_ev = 16*pi/Mp**4                                  # per unit c6
near(a_ev, 4.67e-158, rel=0.01)
near(a_ev*ep.real/wr, 1.9e-158, rel=0.03)
lP = 1.616255e-35
near((34.3e3/lP)**4/(16*pi), 4.0e155, rel=0.01)     # c6 allowed by the 34.3 km ringdown bound
near(209/(2880*(4*pi)**4), 2.91e-6, rel=0.01)       # Goroff-Sagnotti coefficient in c6's running
# Casadio et al. Table "tabela" (c6 = 0 column) is the Poschl-Teller formula; s = 2 rows use 2M(1 - s^2)/r^3 -> -2M/r^3
def pt(l, c):                                       # V = f (l(l+1)/r^2 + c/r^3), M = 1
    r = np.linspace(2.5, 4.5, 200001); f = 1 - 2/r
    V = f*(l*(l + 1)/r**2 + c/r**3); i = np.argmax(V); r0, hh = r[i], 1e-3
    Vf = lambda q: (1 - 2/q)*(l*(l + 1)/q**2 + c/q**3)
    g = lambda q: (1 - 2/q)*(Vf(q + hh) - Vf(q - hh))/(2*hh)
    d2 = (1 - 2/r0)*(g(r0 + hh) - g(r0 - hh))/(2*hh); xi = (-d2/(2*V[i]))**0.5
    return complex((V[i] - xi**2/4)**0.5, xi/2)
w = pt(2, -2.0)                                     # their s = l = 2, n = 0: 0.4346 + 0.0944i
near(w.real, 0.4346, rel=2e-4); near(w.imag, 0.0944, rel=1e-3)
w = pt(2, 2.0)                                      # their s = 0, l = 2: 0.4874 + 0.0979i (correct potential)
near(w.real, 0.4874, rel=2e-4); near(w.imag, 0.0979, rel=1e-3)
w = pt(2, -6.0)                                     # Regge-Wheeler (s = 2) in the same approximation
near(w.real, 0.3783, rel=2e-4); near(w.imag, 0.0905, rel=1e-3)
near(0.4346/0.373672 - 1, 0.163, rel=0.01)          # their axial "gravitational" Schwarzschild limit, 16% high
# [3]'s "c6 = -0.0014" column is c6 = -0.0140 (as [7] says); unexpanded metric, [3]'s potential, B = f, 1/A = g
def ptck(c6, l, oms2):                              # oms2 = the factor used for (1 - s^2)
    B = lambda r: 1 - 2/r + 640*pi*c6/r**7
    BA = lambda r: B(r)*(1 - 2/r + 3456*pi*c6/r**6*(1 - 49/(27*r)))
    dBA = lambda r: (BA(r + 1e-5) - BA(r - 1e-5))/2e-5
    V = lambda r: B(r)*l*(l + 1)/r**2 + oms2/(2*r)*dBA(r)
    r = np.linspace(2.5, 4.5, 200001); Vr = V(r); i = int(np.argmax(Vr))
    a, b, c = Vr[i-1], Vr[i], Vr[i+1]
    r0 = r[i] + 0.5*(r[1] - r[0])*(a - c)/(a - 2*b + c)
    F = lambda q: np.sqrt(BA(q)); hh = 1e-3
    gg = lambda q: F(q)*(V(q + hh) - V(q - hh))/(2*hh)
    d2 = F(r0)*(gg(r0 + hh) - gg(r0 - hh))/(2*hh); V0 = V(r0); xi = (-d2/(2*V0))**0.5
    return complex((V0 - xi**2/4)**0.5, xi/2)
w = ptck(-0.0140, 2, 1)                             # [3] prints 0.4827 + 0.1010i under c6 = -0.0014 (s = 0, l = 2)
near(w.real, 0.4827, rel=2e-4); near(w.imag, 0.1010, rel=1e-3)
w = ptck(-0.0014, 2, 1)                             # [7] tab:QNM_QC, c6 = -0.0014: 0.4867 + 0.0986i
near(w.real, 0.4867, rel=2e-4); near(w.imag, 0.0986, rel=1e-3)
w = ptck(-0.0014, 2, -3)                            # [7] s = l = 2 (Regge-Wheeler form), c6 = -0.0014: 0.3762 + 0.0908i
near(w.real, 0.3762, rel=2e-4); near(w.imag, 0.0908, rel=1e-3)
w = ptck(-0.0140, 2, -1)                            # [3] s = l = 2 under c6 = -0.0014: 0.4236 + 0.0936i (both slips)
near(w.real, 0.4236, rel=2e-4); near(w.imag, 0.0936, rel=1e-3)
w = ptck(-0.006, 2, -1)                             # [3] s = l = 2, c6 = -0.006 as printed: 0.4293 + 0.0945i
near(w.real, 0.4293, rel=2e-4); near(w.imag, 0.0945, rel=1e-3)
```

## What it assumes
- [4]'s fits and its table, as `eft-rotating-modes-published` uses them: the 12th- and 14th-order fits differ by up to 3.8% at χ = 0.7, and [5] finds [4]'s method incomplete, with the two within 9%. [4]'s Teukolsky appendix was not opened, so the zero-spin values δω^±_ev are taken as printed and not recomputed.
- Riemann sign: `derive.py` uses R^a_{bcd} = ∂_c Γ^a_{bd} − ∂_d Γ^a_{bc} + … with signature (−+++), the MTW convention, and with it [1]'s metric comes out with +c₆ (the reviewer of the earlier version found the same with an independent sympy run). So [1]'s sign is MTW's. The matching in item 2 then assumes only that [4] also uses MTW, which its opened TeX does not state. If it does not, α_ev = −16π c₆, and the magnitudes and ratios above are unchanged.
- Time convention: the comparisons of imaginary parts (the ratio 11.0, "opposite sign in both parts", δτ/τ = −3.6 and +3.1) assume [4]'s ω has Im ω < 0 for a decaying mode, like the solver here. [4] does not state it; its Kerr 0.533 − 0.081i at χ = 0.7, as used in `eft-rotating-modes-published`, is consistent with it.
- First order in c₆ throughout, as in [1] and [4].
- [3]'s table errors are not assumed: [7], by two of [3]'s authors, replaces the s = 2 rows and the c₆ = −0.0014 column, and the four-digit matches above agree with its statement of what went wrong. [3] itself (arXiv v2, the latest) is uncorrected.

## What it leaves open
- κ of `proposals/ringdown-one-loop-constant` (order (l_P/GM)², non-local cubic one-loop terms) is still not computed or found. [1] drops the non-local cubic term, and [2, 3] inherit that. Kill condition 1 of that proposal does not fire on these three papers.
- The value of c₆: [1] and [3] take it as free, and its running is fixed by the two-loop coefficient (item 5). No approach surveyed here supplies the finite part. (Corrected 20 December 2026 by codinhood, submission 2500: asymptotic safety predicts it; see `as-cubic-220`.)
- A direct check of [4]'s zero-spin δω^±_ev with the Riem³-modified Regge–Wheeler and Zerilli equations (for example from de Rham, Francfort & Zhang 2020, arXiv:2005.13923, not opened). Cardoso, Kimura, Maselli & Senatore 2018 (arXiv:1808.08962) are not a second source for [4]'s c₀: their action starts at Riemann⁴ (their Eq. 1), with no cubic term. (Corrected 30 December 2026 by the coordinator, review 2591.)

## Disclosures
- `proposals/ringdown-one-loop-constant/proposal.md` (admitted from submission 843) and `proposals/zero-action-gravity/development/ringdown-kappa.md` (submission 846) are by codinhood. `ringdown-kappa.md` already cites [1] and [2], the latter for test fields of spin 0 and 1 only. It does not cite [3], derive the metric, give the c₆ to λ_ev map, or note that [3]'s s = 2 modes are test-field modes.
- `partial/eft-rotating-modes-published.md` (codinhood) supplies [4]'s fits and the 34.3 km bound. This file adds the c₆ map and the comparison with [2, 3, 7].

## Sources
1. Calmet & Kuipers 2021, "Quantum gravitational corrections to the entropy of a Schwarzschild black hole", Phys. Rev. D 104, 066012, arXiv:2108.06824. **Opened** (arXiv TeX): third-order Lagrangian, metric, horizon, footnote on the Goroff–Sagnotti term.
2. Dubinsky 2024, "Quantum gravitational corrections to the Schwarzschild spacetime and quasinormal frequencies", arXiv:2405.13552. **Opened** (arXiv TeX): abstract, Sec. 2, Tables I–II, Conclusions.
3. Casadio, Noberto Souza & da Rocha 2025, "Quantum gravitational corrections at third-order curvature, acoustic analog black holes and their quasinormal modes", arXiv:2506.10847v2 (the latest version; TeX file cubic2_v3.tex). **Opened** (arXiv TeX): abstract; Secs. 2–3; Eqs. calmet-kuipers-metric, final effective potential int, veff_ck_integer, ot, boundc6; Table tabela.
4. Cano, Fransen, Hertog & Maenaut 2023, "Quasinormal modes of rotating black holes in higher-derivative gravity", arXiv:2307.07431. **Opened** (arXiv TeX): Eq. EFT, the polarisation paragraph, Eq. deltaomegaqdef, Table I.
5. Cano, Capuano, Franchini, Maenaut & Völkel 2024, arXiv:2409.04517. **Not opened** in this file; its 9% statement is taken from `eft-rotating-modes-published`.
6. Maenaut et al. 2024, arXiv:2411.17893, Table I (cubic even, 95%: [−32.2, +34.3] km). **Not opened** in this file; taken from `eft-rotating-modes-published`.
7. C. Noberto de Souza 2026, "Quantum-Corrected and Hairy Black Holes via Analogue Gravity" (PhD thesis, supervisor R. da Rocha), arXiv:2610.20996v1. **Opened** (arXiv TeX): 02_Quasinormal_modes.tex (source comment lines 14–18, Eq. PT_omega, time convention, table tab:QNM_QC); 01_Connection_between_Quasinormal_Modes.tex (axial graviton reduction, Eq. final effective potential int).
