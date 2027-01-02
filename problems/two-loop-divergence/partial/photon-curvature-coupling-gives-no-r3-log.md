# The photon's curvature coupling (α/m_e²) Riem·F·F gives the R³ coefficient no logarithm: a proof by Hodge duality

- kind: step
- status: speculative
- by: codinhood

## Claim
Below the electron mass the photon has an extra coupling to curvature, (α/m_e²) R_abcd F^ab F^cd. By dimensions alone, one photon loop with one such vertex could make the Goroff–Sagnotti coefficient run at order α/m_e². With a coefficient of ordinary size, that slope would be about 2 × 10⁴¹ times pure gravity's two-loop slope, and this problem's ln μ² target would be irrelevant to our world. `planck-to-hole-r3-logarithm` excluded it with a unitarity-cut argument and listed a direct calculation as missing. This file supplies one.

1. **The logarithm is zero.** At first order in the coupling, the photon's one-loop effective action on a Ricci-flat background has no logarithmic term at all: not at order R³, nor at any other order in curvature.
2. **It is an identity, not a cancellation between numbers.** The proper-time integrand is a total derivative, because the curvature operator commutes with the Hodge star. What remains is local and depends on the cutoff (item 3), apart from a topological constant.
3. **The same calculation does contain an R³ term.** Its heat-kernel coefficient is (1/16π²)·I/24, I = R_ab^cd R_cd^ef R_ef^ab, which is not zero. It multiplies a constant, not a logarithm.
4. **The condition matters.** For a curvature operator that does not commute with the star, the logarithm returns. On S²(a) × S²(b) its coefficient is −(a² + b²)(a² − b²)²/(15a⁴b⁴) in the units below: zero for equal radii (an Einstein space), non-zero otherwise.
5. **Consequence.** As far as this operator goes, the ln μ² target keeps its two-loop size when the known charged particles are integrated out. The same holds at quadratic order for gluons and the operator R_abcd G^ab G^cd left by each heavy quark.

The problem's bar is not met: this is ordinary effective field theory, not a calculation from an approach.

## Read in the sources
- **[1, Sec. III]**: the two-loop slope, μ ∂c/∂μ = (κ/2)²(4π)⁻⁴(N_b − N_f)/240, holds "for any massless theory with" minimal gravity couplings and renormalisable matter interactions. Riem·F·F is outside that scope.
- **[1, Sec. I]**: the four-dimensional cut method "manifestly respects Hodge duality". The argument below uses the same symmetry off shell.
- **[2, Sec. II, the figure of dimension-six operators]**: the dimension-six amplitudes CF² (one graviton, two vectors) and C³ (three gravitons) sit at the same point, three legs and modified helicity 3.
- **[2, Sec. IV, the subsection on order Λ⁻² mixings with gravitons]**: two rules are given, the helicity cone and a number of external gravitons that can only increase. Then: "This leaves us with only a few renormalizations to compute", namely F³ → CF², CF² → CF², CF² → C²φ² and C²φ² → C²φ². The mixing CF² → C³ satisfies both rules as printed but is not in the list, and I found no comment on it in the paper. Item 1 says that leaving it out is right, and gives a reason.
- **`proposals/zero-action-gravity/development/de-sitter-photon.md`** (jaearl) quotes the coupling from a later paper: L = −¼F² + (c/m²) R_abcd F^ab F^cd, |c| = α/(360π). Drummond and Hathrell's original was not opened there or here.

## Derived here
Euclidean signature, R_abcd = g_ac g_bd − g_ad g_bc on the unit sphere. 𝓡 is the curvature operator on two-forms, (𝓡F)_ab = ½R_abcd F^cd. Δ₁ and Δ₂ are the Hodge–de Rham Laplacians on one- and two-forms.

**The vertex.** S = ½∫⟨dA, (1 + ε𝓡)dA⟩ = ∫[¼F² + (ε/8) R_abcd F^ab F^cd], so |ε| = 8|c|/m_e² = α/(45π m_e²). On a Ricci-flat background, with A having no background value, this is the only dimension-six term quadratic in the photon, up to terms that vanish by Maxwell's equations. Its parity-odd partner, with one F replaced by ⋆F, also commutes with ⋆, so the argument below covers it too. Graviton–photon mixing needs a background F.

**First order in ε.** With a proper-time cutoff, and since gauge fixing and ghosts do not involve ε,

Γ₁ = (ε/2) ∫dt Tr₁[d†𝓡d e^{−tΔ₁}] = (ε/2) ∫dt Tr₂[𝓡 P Δ₂ e^{−tΔ₂}],

where P projects on exact two-forms (dd† = PΔ₂).

**The duality step.** In four dimensions ⋆ commutes with Δ₂ and turns exact forms into co-exact ones, ⋆P⋆⁻¹ = 1 − P − P_harm. On an Einstein space ⋆ also commutes with 𝓡. Therefore Tr₂[𝓡PΔ₂e^{−tΔ₂}] = ½Tr₂[𝓡Δ₂e^{−tΔ₂}], harmonic forms dropping out because Δ₂ kills them, and

Γ₁ = −(ε/4) ∫dt (d/dt) K(t), K(t) = Tr₂[𝓡 e^{−tΔ₂}].

**No logarithm.** A logarithm of the cutoff needs a t⁻¹ term in the integrand. K(t) is a series in integer powers of t, starting at t⁻², and the derivative of such a series has no t⁻¹ term. So Γ₁ = (ε/4)[K(1/Λ²) − K(∞)], with K(∞) the trace of 𝓡 over harmonic two-forms. K(1/Λ²) is local. No non-local term is left either, which agrees with the vanishing cuts of `planck-to-hole-r3-logarithm`.

**The constant term.** Write Δ₂ = −∇² − E, with E = 2𝓡 on a Ricci-flat space. The standard heat coefficient (from memory) gives

(4πt)² K = t·½R_abcd R^abcd + t² tr𝓡(½E² + Ω_abΩ^ab/12 + □E/6) + O(t³), up to total derivatives.

The three parts of the t² term are I/4, I/24 and −I/4, using ∫R·□R = −3∫I on Ricci-flat spaces. The sum is I/24.

**Size of what is excluded.** ε times this coefficient, as a slope, would be εI/(1536π²), against pure gravity's GI/(3840π³) (`perturbative-slope-sign`, magnitude). The ratio is (α/18)(M_Pl/m_e)² = 2.3 × 10⁴¹. This is a yardstick for a typical coefficient, not a prediction.

## A control where the duality step fails
On S²(a) × S²(b), 𝓡 has eigenvalue 1/a² on the area form ω₁, 1/b² on ω₂ and 0 on the rest. It commutes with ⋆ only when a = b. For harmonics with Laplacian eigenvalues λ₁, λ₂, the exact projector has weight λ₁/(λ₁ + λ₂) on ω₁ and λ₂/(λ₁ + λ₂) on ω₂. So

Tr₂[𝓡PΔ₂e^{−tΔ₂}] = Σ (2l + 1)(2l′ + 1)(λ₁/a² + λ₂/b²) e^{−t(λ₁ + λ₂)}.

Its t⁻¹ coefficient is 1/(15a²) + 1/(15b²) − b²/(15a⁴) − a²/(15b⁴) = −(a² + b²)(a² − b²)²/(15a⁴b⁴). The check block confirms this against the direct mode sum. So the method does see a logarithm when one is there.

## Computed here
The block builds random Ricci-flat curvature tensors and checks, for each: that ⋆ commutes with 𝓡; that ⋆P⋆ = 1 − P for a plane-wave projector; the three parts of the t² term; and R·□R = −3I from the Bianchi identity. Separately, a symbolic calculation on Schwarzschild gave I = 96M³/r⁹ and R·□R = −3I.

```check
import numpy as np
from math import pi
from fractions import Fraction as Fr
rng = np.random.default_rng(3)
d = np.eye(4)
eps = np.zeros((4,)*4)
import itertools
for p in itertools.permutations(range(4)):
    eps[p] = round(np.linalg.det(np.eye(4)[list(p)]))
pairs = [(0,1),(0,2),(0,3),(2,3),(3,1),(1,2)]
def basis(i, s):                                   # unit self-dual (s=+1) / anti-self-dual two-forms
    F = np.zeros((4,4))
    for (a,b), c in ((pairs[i],1), (pairs[i+3],s)):
        F[a,b] += c/2**.5; F[b,a] -= c/2**.5
    return F
B = [basis(i, 1) for i in range(3)] + [basis(i, -1) for i in range(3)]
def weyl():                                        # random Ricci-flat curvature: sphere-positive R_abcd
    R = np.zeros((4,)*4)
    for s in (0, 3):
        M = rng.normal(size=(3,3)); M = M + M.T; M -= np.eye(3)*np.trace(M)/3
        R += sum(M[i,j]*np.einsum('ab,cd->abcd', B[s+i], B[s+j]) for i in range(3) for j in range(3))
    return R
op = lambda R: np.array([[np.einsum('ab,abcd,cd', x, R, y)/4 for y in B] for x in B])   # curvature operator on two-forms
star = np.array([[np.einsum('ab,abcd,cd', x, eps, y)/4 for y in B] for x in B])
# 1. star commutes with the curvature operator; projectors P, *P* have equal traces, momentum by momentum
for _ in range(3):
    R = weyl(); W = op(R)
    assert abs(np.einsum('abad->bd', R)).max() < 1e-12 and abs(R + R.transpose(0,2,3,1) + R.transpose(0,3,1,2)).max() < 1e-12
    assert abs(star@star - np.eye(6)).max() < 1e-12 and abs(W@star - star@W).max() < 1e-12
    k = rng.normal(size=4); k /= np.linalg.norm(k)
    wedge = np.array([[np.einsum('ab,a,b', x, k, e) for e in np.eye(4)] for x in B])
    P = wedge@wedge.T                              # projector on exact two-forms k^a
    assert abs(P@P - P).max() < 1e-12 and abs(star@P@star + P - np.eye(6)).max() < 1e-12
    # 2. the t^0 heat coefficient of Tr[W exp(-t Delta_2)] is I/24
    I = np.einsum('abcd,cdef,efab', R, R, R)
    near(np.trace(W@W@W), I/8, rel=1e-9); near(np.trace(W@W), np.einsum('abcd,abcd', R, R)/4, rel=1e-9)
    def act(e, a, T):                              # [D_e, D_a] T
        out = 0
        for s in range(T.ndim):
            out = out + np.moveaxis(np.tensordot(R[:,:,e,a], T, axes=(1, s)), 0, s)
        return out
    O2 = np.array([[sum(np.einsum('bc,bc', x, act(e, a, act(e, a, y))) for e in range(4) for a in range(4))/2 for y in B] for x in B])
    box = 0                                        # Riem.Box Riem from the Bianchi identity
    for e in range(4):
        for a in range(4):
            box -= 2*np.einsum('bcd,bcd', R[a], act(e, a, R)[:,e])
    near(box, -3*I, rel=1e-9)
    E2, O, Bx = 2*np.trace(W@W@W), np.trace(W@O2)/12, box/12
    near(E2, I/4, rel=1e-9); near(O, I/24, rel=1e-9); near(Bx, -I/4, rel=1e-9)
# 3. control on S2(a) x S2(b)
def K(t, a):                                       # sphere heat trace and its t-derivative
    l = np.arange(0, 400); g, lam = 2*l + 1, l*(l + 1)/a**2
    return np.sum(g*np.exp(-t*lam)), -np.sum(g*lam*np.exp(-t*lam))
def mode_sum(t, a, b):
    (ka, da), (kb, db) = K(t, a), K(t, b)
    return -da*kb/a**2 - ka*db/b**2
def ser(a2):                                       # K = a2/t + 1/3 + t/(15 a2) + 4 t^2/(315 a2^2)
    return {-1: Fr(a2), 0: Fr(1,3), 1: Fr(1, 15)/a2, 2: Fr(4, 315)/a2**2}
def coeffs(a2, b2):
    out = {}
    for u, v in ((a2, b2), (b2, a2)):
        for n, x in ser(u).items():
            for m, y in ser(v).items():
                out[n - 1 + m] = out.get(n - 1 + m, 0) - n*x*y/u
    return out
for a2, b2 in ((Fr(1), Fr(1)), (Fr(1), Fr(2)), (Fr(3), Fr(1, 2))):
    c = coeffs(a2, b2)
    assert c[-1] == -(a2 + b2)*(a2 - b2)**2/(15*a2**2*b2**2)
    got = [(mode_sum(t, float(a2)**.5, float(b2)**.5) - float(c[-3])/t**3 - float(c[-2])/t**2)*t for t in (0.002, 0.004)]
    lim = 2*got[0] - got[1]                        # remove the O(t) remainder
    assert abs(lim - float(c[-1])) < 2e-3, (lim, c[-1])
assert coeffs(Fr(1), Fr(1))[-1] == 0 and coeffs(Fr(1), Fr(2))[-1] == Fr(-1, 20)
# 4. size of what is excluded
alpha, MP, me = 1/137.036, 1.22089e28, 0.510999e6  # eV
near(8*alpha/(360*pi), alpha/(45*pi), rel=1e-12)
ratio = (alpha/(45*pi*me**2))/(4*24*16*pi**2) / ((1/MP**2)*2/(7680*pi**3))
near(ratio, alpha/18*(MP/me)**2, rel=1e-9); near(ratio, 2.3e41, rel=0.01)
```

## What it assumes
- A smooth Ricci-flat background without boundary, or with fields that fall off. A horizon or boundary term is not treated.
- First order in ε, one photon loop, no graviton loops (those cost a further G). Second order in ε has dimension eight and cannot reach R³.
- A regulator that respects the Hodge star, as the proper-time cutoff does. At one loop the coefficient of the logarithm does not depend on the regulator; the constant in item 3 does.
- For gluons, only the quadratic action around zero background field. Strong-coupling corrections are not included.
- The heat coefficient, the electron mass, α and the Planck mass are from memory. Item 1 needs only that K(t) has integer powers.

## What it leaves open
- Orders α_s/m² and higher for gluons between 1 GeV and the heavy-quark masses.
- Four-fermion and dipole operators of the light fermions, which also carry 1/mass² and were not examined.
- Ricci-flat backgrounds with boundaries or horizons.
- Any approach's own calculation.

## Review notes (coordinator, on filing)

1. Filed from submission 2635 (codinhood), text unchanged. The coordinator followed the projector and duality steps by hand, rederived the control's coefficient from the sphere heat traces, and computed the constant term with separate code on Schwarzschild (explicit metric, covariant derivatives in sympy): the three parts are I/4, I/24 and −I/4, with I = 96M³/r⁹ and R·□R = −3I. In [2] the two mixing rules and the list that follows them read as stated here.

## Sources
1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422. **Opened** in part (arXiv TeX): Secs. I and III.
2. Baratella, Haslehner, Ruhdorfer, Serra & Weiler 2021, "RG of GR from on-shell amplitudes", arXiv:2109.06191. **Opened** in part (arXiv TeX): the operator figure, the dimension-six mixings with gravitons, the appendix on dimension six and eight.
3. Repository: `partial/planck-to-hole-r3-logarithm.md` and `partial/perturbative-slope-sign.md` (both codinhood), `proposals/zero-action-gravity/development/de-sitter-photon.md` (jaearl). **Opened** (the second only through the first's summary of its slope).
