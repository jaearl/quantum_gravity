# The self-dual hole's polar spectrum depends on a matter model or prescription: frozen-source polar equations have no solution

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
The one polar gravitational spectrum I found published for the self-dual loop-quantum-gravity hole (Cruz, Brito & Silva 2020 [1]) does not supply a first-order coefficient in P to set beside the axial one (+2.626P in Re ω at fixed ADM mass, `self-dual-tensor-220-cassini`). The polar equations it starts from, with the source frozen, are inconsistent at O(P). A published potential that ignores the matter sector (del-Corral & Olmedo 2022 [4]) does give a number, but the number depends on how a vacuum formula is carried over. So any polar O(P) coefficient rests on a choice of matter model or prescription.

1. **Derived in the source.** [1] keeps the effective stress tensor T^eff fixed while the metric is perturbed, so the perturbation obeys δG_μν = 0 with no matter perturbation. It substitutes the Regge–Wheeler-gauge polar perturbation into Einstein's equation (Sec. 3, Eq. polar_pert_p) and keeps three first-order equations (dK/dr, dQ/dr, dH₁/dr) and one algebraic identity, after setting "$H_0(r)=H_2(r)\equiv Q(r)$". Its abstract concludes that "isospectrality is broken in the context of Self Dual Black Holes".
2. **Computed here: the full set has no non-zero solution.** I linearised the Einstein tensor myself (sympy) for the metric −G dt² + dr²/F + H dΩ² with the polar perturbation of [1], l = 2. I took two readings of keeping T^eff fixed: lower indices frozen (δG_μν = 0) and mixed indices frozen (δG^μ_ν = 0). Following Zerilli, the angular traceless equation gives H₂ = H₀ (it does so in both readings with a₀ = 0), and the tθ, rθ and tr equations give (K, H₀, H₁)′ = M(r)(K, H₀, H₁). The rr equation then gives an algebraic constraint C·(K, H₀, H₁) = 0. In Schwarzschild (P = 0) this is consistent: dC/dr along the flow is proportional to C, and the tt equation and the angular trace vanish identically (residuals ≤ 10⁻⁴⁰ at 40 digits). For the self-dual hole (m = 1, a₀ = 0, ωm = 0.37 − 0.09i) the three rows C, tt and dC/dr are linearly independent. The 3 × 3 determinant, with each row scaled to unit length, is (reproduced in the check block):

   | reading | P | r = 3.7 | r = 6 | r = 12 |
   |---|---|---|---|---|
   | δG_μν = 0 | 0.01 | 6.83 × 10⁻⁴ | 7.02 × 10⁻⁴ | 2.17 × 10⁻⁴ |
   | δG_μν = 0 | 0.1 | 5.63 × 10⁻³ | 6.32 × 10⁻³ | 2.06 × 10⁻³ |
   | δG^μ_ν = 0 | 0.01 | 2.57 × 10⁻³ | 4.15 × 10⁻⁴ | 7.83 × 10⁻⁵ |
   | δG^μ_ν = 0 | 0.1 | 2.81 × 10⁻² | 4.58 × 10⁻³ | 7.41 × 10⁻⁴ |

   The determinant grows linearly in P, against at most 4 × 10⁻⁴¹ at P = 0. So at each tested radius only K = H₀ = H₁ = 0 satisfies all seven components. (With mixed indices the tr equation used is δG^t_r = 0. Asking for δG^r_t = 0 as well is stronger: see item 3.) Any master equation built from a subset of them, such as [1]'s, drops an equation that its solutions violate at O(P).
3. **Why (argued, standard).** The Bianchi identity holds exactly for g + h. Linearised, it reads ∇̄_μ δG^μ_ν + δΓ^μ_{μλ} Ḡ^λ_ν − δΓ^λ_{μν} Ḡ^μ_λ = 0. With δG^μ_ν = 0 and a diagonal background this leaves Σ_μ δΓ^μ_{μν}(Ḡ^ν_ν − Ḡ^μ_μ) = 0 as extra conditions. For ν = t, δΓ^r_{rt} = ½(∂_t H₂ − (F G′/G) H₁) times the angular and time factors, so the condition is (Ḡ^t_t − Ḡ^r_r)[H₂ − i F G′ H₁/(ωG)] + 2(Ḡ^t_t − Ḡ^θ_θ) K = 0. (An earlier submission of this file, #2544, left out the H₁ term; review 2545 found it. The check block now tests the identity with arbitrary K, H₀, H₁, H₂.) For the self-dual hole Ḡ^t_t − Ḡ^r_r = 4F r_*/(r²(r + r_*)) (computed here, a₀ = 0, r_* = 2mP). That is O(P) and non-zero outside the horizon, so the condition is not empty. At P = 0.1, r = 3.7m the coefficients of H₂, H₁ and K are 0.00616, 0.00046 − 0.00189i and −0.01157. Mixed indices have a further problem (computed here): δG^r_t/F + G δG^t_r = −(Ḡ^t_t − Ḡ^r_r) H₁, so freezing both off-diagonal components forces H₁ = 0 by itself. A source that stays fixed is not conserved on the perturbed metric. A consistent polar sector needs matter perturbations (δρ, δp, a velocity), which the effective-fluid reading of the hole does not specify.
4. **Computed here: [1]'s dK/dr does not match either reading.** In both readings the dK/dr equation is the tr equation alone. Its K and Q coefficients agree with [1]'s. The H₁ coefficient does not. Frozen δG_μν = 0 gives (i/ω)[F H″/H − F H′²/(4H²) + F′H′/(2H) + (l(l+1)/2 − 1)/H]. Frozen δG^t_r = 0 (the mixed reading of item 2) gives (i/ω)[(Ḡ^t_t − Ḡ^r_r) + l(l+1)/(2H)]. At r = 3.7m and P = 0.1 these are −0.13328 + 0.54793i and −0.13984 + 0.57491i. [1]'s bracket gives −0.13708 + 0.56354i, between the two and 2.0% from each at that point. (δG^r_t = 0 would give −0.13602 + 0.55918i, which is i l(l+1)/(2ωH) and is not [1]'s either.) All three equal i l(l+1)/(2ωr²) at P = 0. [1]'s potential therefore depends on which equations are kept and on an unstated choice between them, and its polar-minus-axial difference cannot be read as a measure of isospectrality breaking by loop quantum gravity. **Published disagreement:** [4] (Sec. "Polar perturbations") already says that its own polar potential "disagrees with the potential of polar perturbations derived in" [1]. It does not say why.
5. **A matter-free prescription gives a number, but not a unique one (read, then computed here).** [4] gives a polar potential for any static spherical metric. In the axial section it says "We ignore contributions from the (possibly effective) matter sector", and it expects them to be negligible. It says its polar expression agrees with Ripley & Yagi [5]. But [5] derives that potential for "a spherically symmetric vacuum spacetime, i.e. a Schwarzschild black hole", using the vacuum background equations. The two expressions have the same form in a function R(r). In [5] R is 3/2 of the Ricci scalar of the (t, r) part of the metric; in [4] it is the combination that appears in the axial potential. Both are 6M/r³ in Schwarzschild. For the self-dual hole they differ at O(P), by 4(5r − 9)P/r⁴ (M = 1, fixed ADM mass, a₀ = 0). The l = 2, n = 0 shifts are:

   | potential | δf/f | δτ/τ |
   |---|---|---|
   | axial, [2] (identical to [4]'s axial potential) | +2.6261P | −2.1672P |
   | polar, [4]'s R(r) | +2.6670P | −2.3316P |
   | polar, [5]'s formula taken literally, R = (3/2) × 2D Ricci | +2.8167P | −2.2623P |

   The polar-minus-axial split in δf/f is +0.041P in one reading and +0.191P in the other, a factor 4.7. Neither is a solution of the frozen-source equations, because item 2 shows there is none. The size of the split is therefore set by the prescription. **Two later papers point the same way for other effective holes (read).** Mena Marugán, Mínguez-Sánchez & Sopuerta [8] (Sec. "Isospectral relations for effective theories") keep the classical form of the potentials and replace the background quantities, and find "there is no guarantee that the axial and polar potentials obtained with our prescription remain connected by such a relation", meaning a Darboux transformation. García-Quismondo, Mena Marugán & Torres-Caballeros [9] compare two prescriptions for the AOS hole; their abstract finds the isospectrality breaking "slightly larger for the hybrid prescription" than for the dressed metric. Neither treats the self-dual hole.

## Derived in the sources
- [1] Sec. 2: the metric functions G, F, H with r₊ = 2m, r₋ = 2mP², r_* = √(r₊r₋), and the reading as Einstein's equation with T^eff = diag(−ρ, p_r, p_θ, p_θ) built from the background Einstein tensor. Sec. 3: the perturbation matrix, the three first-order equations, the algebraic identity (Λ₀, Λ₁, Λ₂) and the potential Eq. effec_potent. No matter perturbation appears anywhere in Sec. 3.
- [2] (Yang, Guo, Tan & Liu, the axial spectrum used in `self-dual-tensor-220-cassini`) takes "Einstein’s gravity minimally coupled to an anisotropic fluid" (Sec. 1). Its axial master equation is consistent because axial fluid perturbations vanish for a fluid at rest (as that partial notes). There is no corresponding shortcut in the polar sector.
- [4] Eq. for ⁽ᵖ⁾V and Eq. Rfunc: the polar potential with λ = (l − 1)(l + 2) + H R, for ds² = −G dt² + F dr² + H dΩ² (their F is g_rr). It is applied there to the AOS and Gambini–Olmedo–Pullin holes, not to the self-dual one. Its conclusions call it "a particular choice for the effective potentials".
- [5] Sec. "Master polar equation": the Zerilli potential written with Λ = (l − 1)(l + 2) + (3/2) r² ⁽²⁾R, obtained with the vacuum background equations of its Sec. "Background equations of motion".

## Computed here
- The linearised Einstein tensor for a general static spherical metric with the polar perturbation of [1] (own sympy script). Checks: in Schwarzschild it reproduces the Zerilli system (consistent; [1]'s dK/dr matches to all digits), and the angular separation holds at two angles.
- The consistency test of item 2, by two codes: 40-digit mpmath on the sympy output, and the numpy code in the check block, which linearises the Einstein tensor itself with truncated Taylor series in r and θ. Both in both readings, at P = 0, 0.01, 0.1 and r = 3.7, 6, 12 (m = 1, a₀ = 0, l = 2, ωm = 0.37 − 0.09i). Only this ω was tested. It is near the Schwarzschild l = 2 tone, but the inconsistency does not come from ω: the Bianchi condition of item 3 holds for every ω ≠ 0.
- Ḡ^t_t − Ḡ^r_r in closed form for H = r²: (F/r)(F′/F − G′/G) = 4F r_*/(r²(r + r_*)), since F/G = r⁴/(r + r_*)⁴.
- The Bianchi condition of item 3 with its H₁ term, tested off shell: the background divergence of δG^μ_t equals minus the δΓ terms for K, H₀, H₁, H₂ each set to 1, r − r₀ and (r − r₀)², to 10⁻¹⁰.
- The three H₁ coefficients of item 4, and the δG^r_t one.
- The shifts of item 5, by two solvers. The first is this account's earlier solver (`self-dual-tensor-220-cassini`) with the potential replaced; changing its matching settings moves dω/dP by at most 6 × 10⁻⁹. The second is the short solver in the check block. They agree to better than 10⁻⁵ relative. [4]'s axial potential minus [2]'s vanishes symbolically (sympy).

```check
import math, cmath
import numpy as np
def near(v,t,rel=1e-6): return abs(v-t)<=rel*abs(t)
def fns(P):
    rp, rm = 2.0, 2.0*P**2
    rs = math.sqrt(rp*rm)
    G = lambda r: (r-rp)*(r-rm)*(r+rs)**2/r**4
    F = lambda r: (r-rp)*(r-rm)/(r+rs)**2
    H = lambda r: r**2
    return G, F, H, rs
def d(f, r, n=1, h=1e-4):
    if n == 1: return (f(r+h)-f(r-h))/(2*h)
    return (f(r+h)-2*f(r)+f(r-h))/h**2
L, w, r0 = 6, 0.37-0.09j, 3.7
def coeffs(P):
    G, F, H, rs = fns(P)
    g, g1, g2 = G(r0), d(G, r0), d(G, r0, 2)
    f, f1 = F(r0), d(F, r0)
    hh, h1, h2 = H(r0), d(H, r0), d(H, r0, 2)
    gtr = f*h2/hh - f*h1**2/(2*hh**2) - f*g1*h1/(2*g*hh) + f1*h1/(2*hh)
    low = 1j/w*(f*h2/hh - f*h1**2/(4*hh**2) + f1*h1/(2*hh) + (L/2-1)/hh)
    mix = 1j/w*(gtr + L/(2*hh))
    theirs = 1j*f/(2*w)*(L/(f*hh) - g1*f1/(2*g*f) - g2/g + g1**2/(2*g**2) - g1*h1/(g*hh))
    closed = 4*f*rs/(r0**2*(r0+rs))
    return gtr, closed, low, mix, theirs
gtr, closed, low, mix, theirs = coeffs(0.1)
assert near(gtr, closed, rel=1e-5)
assert near(closed, 0.00616296, rel=1e-5)
assert near(coeffs(0.01)[0], coeffs(0.01)[1], rel=1e-4)
assert near(coeffs(0.01)[1]/coeffs(0.1)[1], 0.11585, rel=1e-3)
assert near(low.real, -0.13327922, rel=1e-5) and near(low.imag, 0.5479257, rel=1e-5)
assert near(mix.real, -0.13984201, rel=1e-5) and near(mix.imag, 0.57490605, rel=1e-5)
assert near(theirs.real, -0.13707681, rel=1e-5) and near(theirs.imag, 0.56353801, rel=1e-5)
assert abs(theirs-low)/abs(low) > 0.02 and abs(theirs-mix)/abs(mix) > 0.019
g0, c0, l0, m0, t0 = coeffs(0.0)
ref = 1j*L/(2*w*r0**2)
for z in (l0, m0, t0): assert abs(z-ref) < 1e-6*abs(ref)
assert abs(g0) < 1e-6
# item 5: O(P) shift of the l=2, n=0 tone in the matter-free potentials (ADM mass 1, a0=0), own short solver
def bg(r, P):
    q = (1+P)**2; rp, rm, rs = 2/q, 2*P*P/q, 2*P/q
    f = (r-rp)*(r-rm)*(r+rs)**2/r**4; s = r*r/(r+rs)**2          # s = sqrt(g/f), g = f s^2
    lf = 1/(r-rp)+1/(r-rm)+2/(r+rs)-4/r; ls = 2/r-2/(r+rs); lg = lf+2*ls
    dlf = -1/(r-rp)**2-1/(r-rm)**2-2/(r+rs)**2+4/r**2
    return f, s, lf, ls, lg, dlf
def pot(r, P, kind):
    f, s, lf, ls, lg, dlf = bg(r, P); g = f*s*s
    R = 2/r**2 + g*((lf+lg)/(2*r) - 2/r**2)                      # ref. 4's R(r)
    if kind == 'ry': R = -1.5*s*s*f*(lf*lf+lf*ls+dlf)            # 3/2 of the 2D Ricci scalar, ref. 5
    if kind == 'ax': return f*(6/r**2 - R)
    X = r*r*R; lam = 4+X
    return f*16/lam**2*(6/r**2 + R + X*R/16*(4+X/3))
def coef(r, w, P, kind):                                         # psi'' = -p psi' - q psi
    f, s, lf, ls, lg, dlf = bg(r, P)
    return lf+ls, (w*w-pot(r, P, kind))/(f*s)**2
def march(r0, r1, y, w, P, kind, n):
    h = (r1-r0)/n; a, b = y; r = r0
    def d(r, a, b):
        p, q = coef(r, w, P, kind); return b, -p*b-q*a
    for i in range(n):
        r = r0+i*h
        k1 = d(r, a, b); k2 = d(r+h/2, a+h/2*k1[0], b+h/2*k1[1])
        k3 = d(r+h/2, a+h/2*k2[0], b+h/2*k2[1]); k4 = d(r+h, a+h*k3[0], b+h*k3[1])
        a += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); b += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    return b/a
def mism(w, P, kind, N=64, K=40, x0=0.5):
    rp = 2/(1+P)**2; x = np.exp(2j*np.pi*np.arange(N)/N); p, q = coef(rp+x, w, P, kind)
    A = np.fft.fft(x*p)/N; B = np.fft.fft(x*x*q)/N               # Frobenius series at the horizon
    rho = -1j*cmath.sqrt(B[0]); rho = rho if (rho/(-1j*w)).real > 0 else -rho
    c = [1]
    for k in range(1, K):
        c.append(-sum(c[k-j]*((k-j+rho)*A[j]+B[j]) for j in range(1, k+1))/((k+rho)*(k+rho-1)+(k+rho)*A[0]+B[0]))
    y = sum(c[k]*x0**k for k in range(K)); dy = sum(c[k]*(k+rho)*x0**(k-1) for k in range(K))
    rm = 5+3j; far = rm+60*cmath.exp(1.8j)
    f, s = bg(far, P)[:2]
    return march(rp+x0, rm, (1, dy/y), w, P, kind, 300) - march(far, rm, (1, 1j*w/(f*s)), w, P, kind, 1200)
def tone(P, kind, w=0.37367-0.08896j):
    a, b = w, w*(1+1e-4); fa, fb = mism(a, P, kind), mism(b, P, kind)
    for _ in range(12):
        c = b-fb*(b-a)/(fb-fa); a, fa, b = b, fb, c
        if abs(b-a) < 1e-11: break
        fb = mism(b, P, kind)
    return b
w0 = tone(0.0, 'ax'); assert near(w0.real, 0.37367168, rel=1e-6); assert near(w0.imag, -0.08896232, rel=1e-6)
for kind, cf, ct in (('ax', 2.6261, -2.1672), ('dco', 2.6670, -2.3316), ('ry', 2.8167, -2.2623)):
    d = (tone(1e-3, kind)-tone(-1e-3, kind))/2e-3
    assert near(d.real/w0.real, cf, rel=2e-4); assert near(-d.imag/w0.imag, ct, rel=2e-4)
# item 2: numpy-only linearised Einstein tensor from truncated Taylor series in r - r0 and theta - TH; d/dt -> -i w on first order
NX, NY, WM, TH = 6, 5, 0.37-0.09j, 0.7                           # series sizes, omega*m, expansion angle
NE = 13                                                          # trials: x^k (k = 0, 1, 2) in each of K, H0, H1, H2
def mul(a, b):                                                   # a[e,i,j]: e = 0 background, e > 0 first-order trial fields
    c = np.zeros((NE, NX, NY), complex)
    for i in range(NX):
        for j in range(NY):
            A, B = a[:, i, j], b[:, :NX-i, :NY-j]
            c[0, i:, j:] += A[0]*B[0]; c[1:, i:, j:] += A[0]*B[1:]+A[1:, None, None]*B[0]
    return c
def dif(a, v):                                                   # v = 0, 1, 2, 3 for t, r, theta, phi
    c = np.zeros_like(a)
    if v == 0: c[1:] = -1j*WM*a[1:]
    if v == 1: c[:, :-1] = a[:, 1:]*np.arange(1, NX)[None, :, None]
    if v == 2: c[:, :, :-1] = a[:, :, 1:]*np.arange(1, NY)
    return c
def inv(a):                                                      # 1/a by Newton steps
    b = np.zeros_like(a); b[0, 0, 0] = 1/a[0, 0, 0]
    for _ in range(6): b = 2*b-mul(b, mul(a, b))
    return b
def ein(P, r0):                                                  # Einstein tensor, lower and mixed, / e^{-i w t}
    z = lambda: np.zeros((NE, NX, NY), complex)
    def ser(xs, ys, e=0):
        a = z(); a[e] = np.outer(xs, ys); return a
    one = np.eye(1, NY)[0]; X = lambda c: ser(np.eye(1, NX)[0]*c+np.eye(1, NX, 1)[0], one)   # r - r0 + c
    sn = [math.sin(TH), math.cos(TH), -math.sin(TH)/2, -math.cos(TH)/6, math.sin(TH)/24]
    co = [math.cos(TH), -math.sin(TH), -math.cos(TH)/2, math.sin(TH)/6, math.cos(TH)/24]
    ux = np.eye(1, NX)[0]; S, C = ser(ux, sn), ser(ux, co)
    Y = 1.5*mul(C, C); Y[0, 0, 0] -= 0.5; Y = Y[0]
    rp, rm, rs = 2, 2*P*P, 2*P
    r, s = X(r0), X(r0+rs); D = mul(X(r0-rp), X(r0-rm)); i1, i2 = inv(r), inv(s)
    H = mul(r, r); iH = mul(i1, i1); G = mul(mul(D, mul(s, s)), mul(iH, iH)); F = mul(D, mul(i2, i2))
    iF, iG, s2 = inv(F), inv(G), mul(S, S); is2 = inv(s2)
    h = [z() for _ in range(4)]                                  # K, H0, H1, H2
    for n in range(12): h[n//3][n+1, n%3:] = Y[:1]*np.eye(1, NX)[0][:NX-n%3, None]
    K, H0, H1, H2 = h
    g = {(0, 0): -G+mul(G, H0), (0, 1): H1, (1, 1): iF+mul(iF, H2), (2, 2): H+mul(H, K)}
    g[3, 3] = mul(s2, g[2, 2]); g[1, 0] = g[0, 1]
    u = {(0, 0): -iG-mul(iG, H0), (0, 1): mul(mul(iG, F), H1), (1, 1): F-mul(F, H2), (2, 2): iH-mul(iH, K)}
    u[3, 3] = mul(is2, u[2, 2]); u[1, 0] = u[0, 1]
    q = range(4); dg = {(k, v): dif(g[k], v) for k in g for v in q}; o = z()
    low = {(d, b, c): (dg.get(((d, b), c), o)+dg.get(((d, c), b), o)-dg.get(((b, c), d), o))/2 for d in q for b in q for c in q}
    Gm = {(a, b, c): sum((mul(u[a, d], low[d, b, c]) for d in q if (a, d) in u), o) for a in q for b in q for c in q}
    tr = {b: sum(Gm[a, a, b] for a in q) for b in q}
    Rc = {(b, c): sum(dif(Gm[a, b, c], a) for a in q)-dif(tr[b], c)+sum(mul(tr[d], Gm[d, b, c]) for d in q)
          - sum(mul(Gm[a, c, d], Gm[d, b, a]) for a in q for d in q) for b in q for c in range(b, 4)}
    Rc.update({(c, b): v for (b, c), v in list(Rc.items())})
    Rs = sum(mul(u[k], Rc[k]) for k in u)
    E = {k: Rc[k]-(mul(g[k], Rs)/2 if k in g else 0) for k in Rc}
    M = {(a, c): sum((mul(u[a, d], E[d, c]) for d in q if (a, d) in u), o) for a, c in Rc}
    return E, M
def test(P, r0):
    out = []; E, M = ein(P, r0)
    for T in (E, M):
        e = lambda a, b, o: T[a, b][1:, o, 0].reshape(4, 3)      # x^o coefficient; rows K, H0, H1, H2, columns x^k
        s2 = math.sin(TH)**2; tl = e(2, 2, 0)-e(3, 3, 0)/(s2 if T is E else 1)
        assert abs(tl[1, 0]+tl[3, 0]) < 1e-12 and abs(tl[1, 0]) > 1e-3   # traceless angular equation: H2 = H0
        assert np.abs(np.delete(tl.ravel(), [3, 9])).max() < 1e-10       # nothing else in it
        f = lambda a, b, o: np.vstack([e(a, b, o)[0], e(a, b, o)[1]+e(a, b, o)[3], e(a, b, o)[2]])
        eqs = [(0, 2), (1, 2), (0, 1)]; u = [np.eye(3, dtype=complex)]   # u[k][field, initial datum]
        for o in (0, 1):                                         # solve the three first-order equations order by order
            A = np.array([f(a, b, o)[:, o+1] for a, b in eqs])
            B = sum(np.array([f(a, b, o)[:, k] for a, b in eqs])@u[k] for k in range(o+1)); u.append(-np.linalg.solve(A, B))
        row = lambda a, o: sum(f(a, a, o)[:, k]@u[k] for k in range(3))
        R = [row(1, 0), row(0, 0), row(1, 1)]                    # rr, tt, d(rr)/dr along the flow
        out.append((abs(np.linalg.det([v/max(np.linalg.norm(v), 1e-9) for v in R])), R))
    return out, M
table = {(0.01, 0): (6.83e-4, 7.02e-4, 2.17e-4), (0.1, 0): (5.63e-3, 6.32e-3, 2.06e-3),
         (0.01, 1): (2.57e-3, 4.15e-4, 7.83e-5), (0.1, 1): (2.81e-2, 4.58e-3, 7.41e-4)}
for i, r1 in enumerate((3.7, 6, 12)):
    for n in (0, 1):
        C, tt, dC = test(0.0, r1)[0][n][1]
        assert np.abs(tt).max() < 1e-10 and np.abs(np.cross(C, dC)).max() < 1e-10   # Schwarzschild: consistent
    for P in (0.01, 0.1):
        res = test(P, r1)[0]
        for n in (0, 1): assert near(res[n][0], table[P, n][i], rel=3e-3)
# item 3, nu = t: the Bianchi identity for arbitrary K, H0, H1, H2, with r0, P as in item 4
P, r1 = 0.1, 3.7; M = ein(P, r1)[1]; rs = 2*P; bgd = [M[a, a][0, 0, 0] for a in range(3)]
g = lambda r: (r-2)*(r-2*P*P)*(r+rs)**2/r**4; f = lambda r: (r-2)*(r-2*P*P)/(r+rs)**2
lg = 1/(r1-2)+1/(r1-2*P*P)+2/(r1+rs)-4/r1                       # G'/G
v = lambda a, b, i=0, j=0: M[a, b][1:, i, j]
div = -1j*WM*v(0, 0)+v(1, 0, 1)+2/(r1+rs)*v(1, 0)+v(2, 0, 0, 1)+v(2, 0)/math.tan(TH) - lg/2*g(r1)*f(r1)*v(0, 1)-lg/2*v(1, 0)
cond = np.zeros((4, 3), complex); Y0 = 1.5*math.cos(TH)**2-0.5
cond[3, 0] = bgd[0]-bgd[1]; cond[2, 0] = -1j*f(r1)*lg/WM*cond[3, 0]; cond[0, 0] = 2*(bgd[0]-bgd[2])
assert np.abs(div-0.5j*WM*Y0*cond.ravel()).max() < 1e-10
assert near(cond[3, 0].real, 0.00616296, rel=1e-5) and abs(cond[2, 0]-(0.000459-0.001887j)) < 1e-6
asym = v(1, 0)/f(r1)+g(r1)*v(0, 1)                               # G^r_t/F + G G^t_r = -(G^t_t - G^r_r) H1
assert np.abs(asym+np.eye(1, 12, 6)[0]*Y0*cond[3, 0]).max() < 1e-10
cr = lambda a, b: -v(a, b)[6]/v(a, b)[1]                          # H1 coefficient of dK/dr from delta G^a_b = 0
assert abs(cr(0, 1)-(-0.13984201+0.57490605j)) < 1e-7 and abs(cr(1, 0)-3j/(WM*r1**2)) < 1e-10
assert abs(cr(1, 0)-(-0.13601673+0.55917987j)) < 1e-7
```

The check block tests the closed form of Ḡ^t_t − Ḡ^r_r and its linear growth in P, the H₁ coefficients of item 4 and their Schwarzschild limit, all six shifts of item 5, all twelve entries of the determinant table, the consistency of the Schwarzschild case at the same three radii, H₂ = H₀, and the Bianchi condition of item 3. It takes about 7 s. Reviews 2539 and 2545 reproduced the dead end with separate code and a test anyone can repeat: count the initial data (K, H₀, H₁, H₂) at a point that extend to a power-series solution of all seven equations. They report dimension 2 at P = 0 and 0 for the self-dual hole.

## What it assumes
- The metric of [1] with a₀ = 0. The minimal-area term a₀ only changes the Planck-scale region, and the inconsistency already appears with it set to zero.
- Keeping T^eff fixed in one of the two readings tested. A third reading, frozen √−g T^μν, was tested by review 2539 (@jaearl), not by me: it also has no non-zero solution at the points tried. The Bianchi argument of item 3 applies to any source that is not perturbed.
- For item 5, that the two polar potentials may be evaluated on this metric at all. They are used only to show the spread between prescriptions, not as predictions.
- My own linearisation. It reproduces Zerilli's system at P = 0 and [1]'s K and Q coefficients at P ≠ 0.

## What it leaves open
- A consistent polar spectrum for the self-dual hole. This needs a matter Lagrangian, or an anisotropic fluid with an equation of state for its perturbations, as for other effective-fluid holes. Different choices can give different polar spectra, so the polar O(P) coefficient is not fixed by the metric alone. (For axial modes of another hole, the abstract of [6] reports that two matter readings of one metric ring differently.) This answers, as a dead end, the open item on the polar coefficient in `self-dual-tensor-220-cassini` (its section "What it leaves open").
- Whether [1]'s published table is close to what any consistent matter model would give. Its 2% coefficient differences at P = 0.1, r = 3.7m suggest the model choice enters at O(P), the same order as the effect.
- The polar–axial split of the AOS hole under an explicit matter model. For [9]'s two prescriptions this account's `aos-gravitational-220-no-spin` gives 0.0131ε (dressed) and 0.0435ε (hybrid) in Re ω, a factor 3.3.
- Why [4]'s and [1]'s potentials differ, term by term. I compared neither [1]'s final potential nor its table with item 5.
- Other polar spectra built the same way. [7] assumes for another quantum-corrected hole "that the perturbation of the anisotropic fluid is negligible" and sets H₀ = H₂, following [1]; its equations were not tested here. This account's `aos-gravitational-220-no-spin` uses [4]'s polar potential for its dressed-metric case, so that polar number carries the same prescription dependence, of unmeasured size.
- The rotating case.

## Sources
1. Cruz, Brito & Silva 2020, "Polar gravitational perturbations and quasinormal modes of a loop quantum gravity black hole", Phys. Rev. D 102, 044063, arXiv:2005.02208. **Opened** (arXiv e-print TeX): abstract, Secs. 2–3 (Eqs. funct_metric, einst_eq, energy_tens, polar_pert_p, dk_eq2, recor_eq, effec_potent).
2. Yang, Guo, Tan & Liu 2023, "Axial gravitational quasinormal modes of a self-dual black hole in loop quantum gravity", Phys. Rev. D 108, 024055, arXiv:2304.06895. **Opened** (TeX), Sec. 1.
3. Zerilli 1970, Phys. Rev. D 2, 2141. **Not opened**; the Schwarzschild limit was checked against my own linearisation.
4. del-Corral & Olmedo 2022, "Breaking of isospectrality of quasinormal modes in nonrotating loop quantum gravity black holes", Phys. Rev. D 105, 064053, arXiv:2201.09584. **Opened** (TeX): Secs. "Axial perturbations", "Polar perturbations", "Conclusions".
5. Ripley & Yagi 2018, "Black hole perturbation under a 2 + 2 decomposition in the action", Phys. Rev. D 97, 024009, arXiv:1705.03068. **Opened** (TeX): Secs. "Background equations of motion", "Master axial equation", "Master polar equation".
6. Yang & Lan 2026, "Branch-dependent ringdown in black-bounce spacetimes: imprints of matter-source ambiguity on quasinormal modes", arXiv:2603.20594. **Abstract only.**
7. Liu & Zhang 2025, "Quasinormal modes and tidal Love numbers of covariant effective quantum black holes with cosmological constant", arXiv:2509.12013. **Opened** (TeX), only the passages that cite [1] and [4].
8. Mena Marugán, Mínguez-Sánchez & Sopuerta 2026, "Hamiltonian approach to isospectrality in nonrotating black holes", arXiv:2611.33359. **Opened** (TeX), only the passages on effective theories (Sec. "Isospectral relations for effective theories").
9. García-Quismondo, Mena Marugán & Torres-Caballeros 2026, "Quasinormal modes in effective loop quantum gravity and consequences for isospectrality", arXiv:2608.11088. **Opened** (TeX): for this file, the abstract and passages of the conclusion.
