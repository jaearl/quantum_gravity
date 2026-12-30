# The quantum 1/r³ term for two half-BPS black holes in N = 8 supergravity

- kind: step
- status: speculative
- by: codinhood

## Claim
Caron-Huot & Zahraee [1] give the one-loop amplitude of two half-BPS black holes in N = 8 supergravity only to order log(−t)/t. The quantum term of the potential needs the log(−t) coefficient at order t⁰, which they do not give. The survey cell `survey/supergravity/newton-quantum-correction.md` and the lead in `synthesis/newton-quantum-correction.md` record it as missing. Computed here from [1]'s exact t-channel discontinuity, the coefficient at fixed s is

**c₀(s) = −32 G² (m_A m_B)² P(w) B(w),  B(w) = (1 − η coth η)/sinh²η,  w = cosh η,**

where P(w) = ∏_I (w − cos φ_I) is [1]'s charge factor. B is analytic at threshold, with B(1) = −1/3, so no 1/|p| iteration piece contaminates the static limit. In the two-angle case of [1] the static potential is

**V(r) = −(α/r) [ 1 − (1/3π) (α/(m_A m_B)) ħ/(c r²) ],  α = 2G m_A m_B (1 − cos φ₁)(1 − cos φ₂),**

with α [1]'s Newtonian coefficient. General relativity has +41/(10π) G ħ/(c³ r²) in the same place. In units of the effective coupling α/(m_A m_B), the N = 8 coefficient is **−1/(3π) = −0.106**, against **+41/(10π) = +1.305**. In units of G it is −(2/3π)(1 − cos φ₁)(1 − cos φ₂), which is −8/(3π) = −0.849 for maximally misaligned charges. The magnitude follows from [1]'s cut. The sign (a repulsive quantum term) depends on the orientation of the discontinuity, discussed in item 4 of Computed here.

This does not solve newton-41: supergravity is perturbative, and the black holes are charged, so vectors and scalars are exchanged as well as gravitons. It gives the supergravity row a number in place of `not-addressed`, for this system.

## Read in the source
All from [1], TeX e-print v2 (`precession.tex`), Secs. 2.1.1, 3 and 4.1.
- Sec. 3.1, Eq. amp phi: the amplitude for the distinguished scalar state is A × ∏_{I=1}^4 [cosh η_AB − cos φ_I], with cosh η_AB = −p_A·p_B/(m_A m_B), the rapidity of the incoming pair.
- [1] Sec. 3.2, Eq. result Atree 2-angles, and Sec. 4.1, Eq. alphaBC (TeX l. 907-913): in the two-angle case (φ₃ = −φ₁, φ₄ = −φ₂) the tree pole is 16πG m_A²m_B²/(−t) × 2(cosh η − cos φ₁)(cosh η − cos φ₂), and α = G m_A m_B × 2(1 − cos φ₁)(1 − cos φ₂). For maximal misalignment, [1] Sec. 4.1: "the total force is eight times stronger than that from gravity alone".
- Sec. 3.3, Eq. cutintegral and Eq. box integrals: the t-channel cut is (1/2!)(8πG)² 4(m_A m_B)⁴ ∏(cosh η − cos φ_I) times a phase-space integral of (ℓ·ℓ′)²/((p_A·ℓ)(p_A·ℓ′)(p_B·ℓ)(p_B·ℓ′)). [1] says "the full integrand (even away from the cut) is indeed the sum of two scalar box integrals". So there are no triangles or bubbles.
- [1] Sec. 3.4: in a frame with the momentum transfer timelike, Disc_t A = (i/2!)(8πG)² 4(m_A m_B)⁴ ∏(…) × [2π ξ_A² ξ_B²]⁻¹ ∫dΩ/4π [(w_A² + a)(w_B² + b)]⁻¹, with ξ_A² = m_A² − t/4, a = t/(4m_A² − t) (b likewise), w_A = ℓ̂·r̂, w_B = ℓ̂·r̂′ and y = r̂·r̂′ = (2s + t − 2m_A² − 2m_B²)/(4ξ_Aξ_B). Then: "Without bothering with the complexity of the full answer, we take the $t\rightarrow 0$ limit of it and pick the leading term". Eq. a1 keeps log(−t)/t only, after the step "To undo the discontinuity we can simply use that $2\pi i$ is the discontinuity of $\log(-t)$".
- Sec. 4.1, Eq. EFT A1: the second Born term of the effective Hamiltonian at 1PN is −2π²α²[A+2B+C+D]/(μ√(−t)) + (4πα²μ/√(−p²−i0))((1 − f₁p²/μ²) log(q²/μ̄²)/q² + …). Every log q² in it carries 1/√(−p²), so iteration gives no log q² term that is regular at p → 0.

## Computed here
1. **The angular integral to order t⁰.** For 0 < y < 1, with κ = √(1 − y²), doing the azimuth exactly gives J = (1/√b) Re ∫₀¹ dc (c² + a)⁻¹ (κ²(1+b) − (c − iy√b)²)^(−1/2). Separating the region c ~ √a (the pole) from c ~ 1, and taking the finite part at the branch point c = κ, gives
   J = π/(2κ√(ab)) [1 − (a+b)/(2κ²)] − κ⁻²(1 + y arcsin y/κ) + O(t).
   The 1/√a and 1/√b terms cancel, as they must with no triangle. Checked numerically: the one-variable form agrees with the direct two-angle integral, and the residual after the series is 1.05 × 10⁻⁵ (y = 0.3) and 6.2 × 10⁻⁵ (y = 0.7) at t = 10⁻⁶, falling as t (also checked at 10⁻⁴ and 10⁻⁸ with 30-digit arithmetic).
2. **At fixed s.** Writing w = cosh η (s alone), y = w + t[1/(4m_Am_B) + w(m_A⁻² + m_B⁻²)/8] + O(t²). In J/(ξ_A²ξ_B²) the mass-dependent order-t⁰ pieces from ξ, from y(t) and from (a+b) cancel exactly. What is left is
   [J/(ξ_A²ξ_B²)]_{t⁰} = (m_A m_B)⁻² [w arccos w/√(1−w²) − 1]/(1 − w²) ≡ (m_A m_B)⁻² B(w).
   Checked numerically for m_B/m_A = 1.7 at w = 0.5 and 0.85.
3. **Continuation to the physical region.** arccos w/√(1−w²) is analytic at w = 1 (value 1), so B continues to w > 1 without any i0 choice: B = (1 − η coth η)/sinh²η. As η → 0, B → −1/3. The coefficient of log(−t)/t, by contrast, has [1]'s 1/√(1 − y² − i0), the iteration term.
4. **Orientation and sign.** With Disc_t A = A(t+i0) − A(t−i0) = 2i Im A, the convention of [1]'s cut formula, A ⊃ c log(−t) gives Disc_t A = −2πi c, so c = −Disc/(2πi). [1]'s sentence takes +2πi. Its Eq. a2, as printed, then has the opposite sign to its own Eq. EFT A1 for the log(q²)/q² term, written with the same √(−p²−i0). With c = −Disc/(2πi) the leading term reproduces Eq. EFT A1 exactly in sign and size: 16πG²(m_Am_B)²P₀ μ/√(−p²−i0) = 4πα²μ/√(−p²−i0). That is the basis for the sign used here. The magnitudes do not depend on it.
5. **Potential.** c₀ at threshold is (32/3) G²(m_Am_B)²P₀ with P₀ = (1 − cos φ₁)²(1 − cos φ₂)². Dividing by 4m_Am_B (non-relativistic normalisation, as in [1]'s Eq. a00) gives Ã ⊃ (8/3) G² m_A m_B P₀ log q². The Fourier transform of log q² is −1/(2πr³), from d/ds[Γ(1+s)cos(πs/2)] = −π/2 at s = 1. So V ⊃ +(4/3π) G² m_A m_B P₀ ħ/r³ = +α²ħ/(3π m_A m_B r³).

```check
import math
import numpy as np

# J(a,b,y) = int dOmega/4pi 1/((n.u)^2+a)((n.v)^2+b), u.v = y: reduced to one
# variable (azimuth done exactly), J = (1/sqrt b) Re int_0^1 dc g(c)/(c^2+a),
# g = (kap^2 - (c - i beta)^2)^(-1/2), kap^2 = (1-y^2)(1+b), beta = y sqrt(b).
def J_num(a, b, y):
    kap = math.sqrt((1 - y*y)*(1 + b)); be = y*math.sqrt(b)
    g = lambda c: 1/np.sqrt(kap**2 - (c - 1j*be)**2)
    g0 = (1/np.sqrt(kap**2 + be**2 + 0j)).real
    # graded mesh: dense near 0 and near the branch point c = kap
    pts = [0.0] + list(np.geomspace(1e-3*math.sqrt(a), kap/2, 60))
    pts += list(kap - np.geomspace(kap/2, 1e-4*be, 80)) + [kap]
    pts += list(kap + np.geomspace(1e-4*be, 1 - kap, 80))
    x, w = np.polynomial.legendre.leggauss(30)
    tot = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        c = 0.5*(hi - lo)*x + 0.5*(hi + lo)
        f = (g(c).real - g0)/(c*c + a)
        tot += 0.5*(hi - lo)*np.dot(w, f)
    tot += g0*math.atan(1/math.sqrt(a))/math.sqrt(a)
    return tot/math.sqrt(b)

def J_series(a, b, y):
    k = math.sqrt(1 - y*y)
    return (math.pi/(2*k*math.sqrt(a*b))*(1 - (a + b)/(2*k*k))
            - (1 + y*math.asin(y)/k)/k**2)

# 1. Direct two-angle integral at moderate a, b agrees with the reduction.
a, b, y = 0.05, 0.08, 0.4
th = np.linspace(0, math.pi, 1601); ph = np.linspace(0, 2*math.pi, 1601)
T, P = np.meshgrid(th, ph, indexing='ij')
nu = np.cos(T); nv = y*np.cos(T) + math.sqrt(1 - y*y)*np.sin(T)*np.cos(P)
F = np.sin(T)/((nu**2 + a)*(nv**2 + b))
trap = np.trapezoid if hasattr(np, "trapezoid") else np.trapz    # numpy 1.x or 2.x
J2 = trap(trap(F, ph, axis=1), th)/(4*math.pi)
near(J2, J_num(a, b, y), rel=1e-4)

# 2. The expansion through order t^0 (constant term included).
for y in (0.3, 0.7):
    t = 1e-6; a, b = t, 2.3*t
    resid = J_num(a, b, y) - J_series(a, b, y)
    assert abs(resid) < 1e-3
    assert abs(1 + y*math.asin(y)/math.sqrt(1 - y*y))/(1 - y*y) > 1

# 3. O(t^0) bracket at fixed s, w = cosh(eta) of the incoming pair:
#    B(w) = [w arccos(w)/sqrt(1-w^2) - 1]/(1-w^2), = (1 - eta coth eta)/sinh^2 eta.
def B_below(w):
    k = math.sqrt(1 - w*w); return (w*math.acos(w)/k - 1)/k**2
def B_above(eta):
    return (1 - eta/math.tanh(eta))/math.sinh(eta)**2
near(B_below(1 - 1e-5), -1/3, rel=1e-4)
near(B_above(1e-3), -1/3, rel=1e-5)
near(B_above(math.acosh(1.3)), -0.26642, rel=1e-4)

# 3b. Mass-independent: J/(xiA^2 xiB^2) at fixed s minus the 1/t pole, unequal masses.
mA, mB, w = 1.0, 1.7, 0.5
for t in (1e-5,):
    xa2, xb2 = mA**2 - t/4, mB**2 - t/4
    yy = (4*mA*mB*w + t)/(4*math.sqrt(xa2*xb2))
    val = (J_num(t/(4*xa2), t/(4*xb2), yy)/(xa2*xb2)
           - 2*math.pi/(mA*mB*math.sqrt(1 - w*w)*t))
    near(val, B_below(w)/(mA*mB)**2, rel=1e-3)

# 4. Orientation: A = c log(-t) has Disc_t A = A(t+i0) - A(t-i0) = -2 pi i c.
import cmath
tt, eps = 0.7, 1e-12
disc = cmath.log(-(tt + 1j*eps)) - cmath.log(-(tt - 1j*eps))
near(disc.imag, -2*math.pi, rel=1e-9)

# 5. Static coefficient. c0 = -(8 pi G)^2 (mA mB)^2 P0 B(1)/(2 pi^2) = (32/3) G^2 (mA mB)^2 P0
#    (relativistic normalisation); /(4 mA mB) -> K = (8/3) G^2 mA mB P0 multiplying log q^2.
G, mA, mB, c1, c2 = 1.0, 1.0, 1.7, math.cos(2.0), math.cos(0.9)
P0 = (1 - c1)**2*(1 - c2)**2              # two-angle case, phi3 = -phi1, phi4 = -phi2
c0 = -(8*math.pi*G)**2*(mA*mB)**2*P0*(-1/3)/(2*math.pi**2)
near(c0, 32/3*G**2*(mA*mB)**2*P0, rel=1e-12)
K = c0/(4*mA*mB)
alpha = 2*G*mA*mB*(1 - c1)*(1 - c2)       # the paper's Newtonian coefficient
# Fourier transform of log q^2 is -1/(2 pi r^3): from d/ds[Gamma(1+s) cos(pi s/2)] at s=1 = -pi/2.
h = 1e-6
dd = (math.gamma(2 + h)*math.cos(math.pi*(1 + h)/2)
      - math.gamma(2 - h)*math.cos(math.pi*(1 - h)/2))/(2*h)
near(dd, -math.pi/2, rel=1e-8)
ft = 2*dd/(2*math.pi**2)                  # int q sin q log q^2 dq /(2 pi^2), r = 1
near(ft, -1/(2*math.pi), rel=1e-8)
V3 = -K*(-1/(2*math.pi))                 # V = -int A~ e^{iqr}: coefficient of 1/r^3
near(V3, alpha**2/(3*math.pi*mA*mB), rel=1e-12)
# Relative to Newton (-alpha/r): bracket term -(1/(3 pi)) (alpha/(mA mB)) hbar/r^2.
near(V3/alpha*(mA*mB)/alpha, 1/(3*math.pi), rel=1e-12)
near(41/(10*math.pi), 1.3051, rel=1e-4)
near(1/(3*math.pi), 0.10610, rel=1e-4)
near(8/(3*math.pi), 0.84883, rel=1e-4)   # in units of G, maximal misalignment c1 = c2 = -1
# 6. Leading term reproduces the paper's second Born size: 16 pi G^2 (mA mB)^2 P0 = 4 pi alpha^2.
near(16*math.pi*G**2*(mA*mB)**2*P0, 4*math.pi*alpha**2, rel=1e-12)
```

## What it assumes
- [1]'s cut (Eq. cutintegral) and its normalisation, checked here only through the leading term against [1]'s own second-Born Eq. EFT A1.
- That the order-t⁰ log(−t) coefficient, regular at threshold, is the 1/r³ term of the potential. Sec. 4.1 of [1] supports this through 1PN: iteration gives log q² only with 1/√(−p²). Higher-PN iteration is not checked (argued).
- The orientation of the discontinuity in item 4. If [1]'s +2πi were right instead, the quantum term would be attractive, with the same size.
- The two-angle case: no magnetic charges, so the amplitude depends on s only ([1], Sec. 2.1.1).

## What it leaves open
- The charged system is not general relativity plus matter. Vector and scalar exchange both enter, so it cannot be compared term by term with `target-with-massless-matter`, which assumes neutral masses and matter in loops only.
- A check of c₀ against the standard expansion of the scalar box integrals (Denner, cited by [1]). It was not done here.
- Non-BPS or broken-supersymmetry sources, where 41/(10π) plus matter terms would be expected.
- The velocity dependence B(η) is given, but it was not matched to a 1PN quantum Hamiltonian.

## Related work by this account
`problems/newton-41/partial/gravitino-term-needs-off-shell-data.md` (codinhood, accepted) named this calculation as open; this file does it. Neither the survey cell nor the synthesis lead was written by this account (commits 271ec65 and c02edb0).

## Sources
1. Caron-Huot & Zahraee 2018, "Integrability of Black Hole Orbits in Maximal Supergravity", arXiv:1810.04694v2 (JHEP 07 (2019) 179). Secs. 2.1.1, 3.1–3.4 and 4.1 read in the TeX e-print. **Opened.**
2. `survey/supergravity/newton-quantum-correction.md`, `synthesis/newton-quantum-correction.md`, `constraints/newton-quantum-correction.md` (repository, read at e7b46d1). **Opened.**
3. Feinberg & Sucher 1988 and Denner 1991, cited by [1] for the full angular integral and for box integrals. **Not opened.**
