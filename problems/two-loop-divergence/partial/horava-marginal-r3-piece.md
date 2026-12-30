# Hořava gravity: only the time-symmetric piece of the Goroff–Sagnotti density, ν₃ tr(Ric³), is a marginal coupling

- kind: reduction
- status: speculative
- by: codinhood

## Claim
In projectable Hořava gravity in 3+1 dimensions (z = 3), the Goroff–Sagnotti invariant splits into foliation-invariant pieces that are renormalised separately. Exactly one of these pieces is a marginal operator, and so exactly one is among the couplings whose one-loop running Barvinsky, Kurov & Sibiryakov computed [1, 2]: the coefficient ν₃ of R^i_jR^j_kR^k_i in the potential.

1. **Reduction (computed here).** For four-dimensional vacuum, write the Weyl tensor through its electric and magnetic parts on a slice. Then C_{ab}{}^{cd}C_{cd}{}^{ef}C_{ef}{}^{ab} = −16 tr E³ + 48 tr(EB²), with E_{ij} = C_{0i0j} in an orthonormal frame, η = diag(−1, 1, 1, 1). The vacuum constraint equations give E_{ij} = R_{ij} + K K_{ij} − K_{ik}K^k{}_j and B ∝ curl K, where R_{ij} is the slice's Ricci tensor. On time-symmetric data (K_{ij} = 0, so R = 0) this leaves **Riem³ = −16 tr(Ric₃³)**. Schwarzschild checks it: Riem³ = 96m³/r⁹ and tr Ric₃³ = −6m³/r⁹.
2. **Power counting (computed here).** With z = 3 the scaling dimensions are [∂_i] = 1, [∂_t] = 3, [K] = 3 and [Ric₃] = 2, and marginal means dimension 6. The tr Ric₃³ term has dimension 6. Every K-dependent piece of tr E³ and of tr(EB²) has dimension 10 or more, so it is irrelevant at the ultraviolet fixed points and is not among the seven marginal couplings of [1].
3. **The other slicing of the same black hole (computed here).** In Painlevé–Gullstrand form (N = 1, which is allowed in the projectable theory, with flat slices), Schwarzschild has Ric₃ = 0, so every cubic potential term ν₁…ν₅ vanishes. E_{ij} = KK_{ij} − K_{ik}K^k{}_j alone still gives diag(−2, 1, 1)m/r³. On that configuration the whole Goroff–Sagnotti density sits in irrelevant K-operators.
4. **What the sources give for ν₃ (read).** The essential coupling is v₃ = ν₃/ν₅, and its one-loop β-function is computed [1]. At the asymptotically free fixed point A it is v₃ = 1.855, and v₃ = 2.967 at point B, the point the trajectories from A to λ → 1⁺ pass near [2]. The Cotton-squared point has v₃ = 3 [1]. Towards λ → 1⁺, v₃ ≃ (1/28)/(λ − 1), which diverges [2].
5. **Target (conditional).** If general relativity's counterterm c_{R³} [3] is matched on time-symmetric data in time units with η = λ = 1, keeping ν₅'s operator separate, then ν₃ = −32 G c_{R³} = −256π G_N c_{R³}. With the perturbative running μ ∂c/∂μ = −G_N/(3840π³) (pure gravity, `perturbative-slope-sign`), the low-energy theory would have to give **μ ∂ν₃/∂μ = +G_N²/(15π²)**. No source computes this. The one-loop ultraviolet flow of [1, 2] does not apply there: it is a flow of z = 3 couplings, and the relevant terms ηR and μ₁,₂ dominate at low energy.

So the approach does determine one coupling of the Goroff–Sagnotti structure in the ultraviolet, at a fixed point. That coupling covers only the K = 0 piece, it is measured in units of the graviton's k⁶ coefficient ν₅, and it runs to infinity as the kinetic term approaches general relativity's. The bar's comparison with the ln μ² coefficient would need a two-loop (or matched one-loop) computation in the λ → 1 regime. That regime is where the projectable theory's scalar mode loses perturbative control (`survey/horava-lifshitz/gr-limit.md`).

## Read in the sources
- [1, Sec. 1.1, Eq. label pot31]: in d = 3 the potential is 𝒱 = 2Λ − ηR + μ₁R² + μ₂R_{ij}R^{ij} + ν₁R³ + ν₂RR_{ij}R^{ij} + ν₃R^i_jR^j_kR^k_i + ν₄∇_iR∇^iR + ν₅∇_iR_{jk}∇^iR^{jk}, and "This expression includes all relevant and marginal terms that cannot be reduced to each other upon integration by parts and use of Bianchi identities."
- [1, Sec. 1.1, Eq. label Sgen]: S = (1/2G)∫dt d³x √γ (K_{ij}K^{ij} − λK² − 𝒱), with N = 1 in the projectable theory, and K_{ij} = ½(γ̇_{ij} − ∇_iN_j − ∇_jN_i).
- [1, Sec. 1.1, Eq. labels disp1, nus, new_couplings]: ω_tt² = ηk² + μ₂k⁴ + ν₅k⁶. Of the seven marginal couplings (G, λ, ν₁…ν₅), six are essential, the ones that "enter into the on-shell effective action": 𝒢 = G/√ν₅, λ, u_s = √(ν_s/ν₅) and v_a = ν_a/ν₅ for a = 1, 2, 3.
- [1, Sec. 1.2, Eq. label beta_chi; App. A.2]: β_{v₃} has prefactor A_{v₃} = 2 times polynomials 𝒫^{v₃}_n in λ and v_a, printed in the appendix (one loop; [1, Sec. 5] checks that the essential β-functions are gauge independent).
- [1, Sec. 7, Eq. label crit_point]: v₁ = 1/2, v₂ = −5/2, v₃ = 3 with u_s → 0 makes the β-functions regular, and this point "corresponds to the version of HG, in which the potential term is a square of the Cotton tensor".
- [2, Sec. 3.2, Table tabFP2] (fixed points at λ = ∞): point 5 (A): u_s = 21.60, v₁ = −17.22, v₂ = −11.43, v₃ = 1.855, asymptotically free. Point 6 (B): u_s = 440.4, v₁ = −13566, v₂ = −2.467, v₃ = 2.967, not asymptotically free. Eight points in all, with v₃ between −18.25 and 3.064.
- [2, Sec. 3.1]: at the large-u_s fixed points, "Presence of very large couplings puts in question the validity of the one-loop approximation".
- [2, App. C, Eq. labels asymptva, va_sol]: near λ = 1⁺, β_{v_a}/β_λ ≃ −α_{v_a}(1 + u_s)/(λ − 1)², with α_{v₁} = 1/224, α_{v₂} = 3/112 and α_{v₃} = 1/28. So v_a ≃ α_{v_a}/(λ − 1)·(1 + …), and the paper says the v_a diverge there. It reports agreement with the numerical flow for (λ − 1) below about 0.01.

Equation numbers are not given because the TeX uses subequations, which my count of the environments does not reproduce. Labels and sections are exact.

## Computed here
**Weyl identity.** I built random four-dimensional Weyl tensors (algebraic curvature tensors with the traces removed in η), took E_{ij} = C_{0i0j} and B_{ij} = ½ε_{ipq}C_{pq0j}, and fitted C³ = a tr E³ + b tr(EB²). This gives a = −16, b = +48, with zero residual over six samples (check block).

**Electric part from slice data.** Take vacuum with N = 1 (the projectable gauge). Contracting Gauss' equation with the four-dimensional Ricci-flat condition gives E_{ij} = R_{ij} + KK_{ij} − K_{ik}K^k{}_j, and the Hamiltonian constraint gives R = K_{ij}K^{ij} − K². Overall signs of K drop out, since E is quadratic in K. I checked this formula on Schwarzschild in two slicings with sympy (the script is not part of the check block):
| Slicing | γ_{ij} | K^i{}_j | Ric₃ (mixed) | E (mixed) |
|---|---|---|---|---|
| static, t = const (time-symmetric) | dr²/(1 − 2m/r) + r²dΩ² | 0 | diag(−2, 1, 1)m/r³, R = 0 | = Ric₃ |
| Painlevé–Gullstrand, N = 1, β^r = √(2m/r) | flat | √(2m)/r^{3/2} · diag(−½, 1, 1) | 0 | KK − K·K = diag(−2, 1, 1)m/r³ |

The four-dimensional invariant computed directly from the Schwarzschild metric is Riem³ = 96m³/r⁹ (sympy). It equals −16 tr E³ = −16(−6m³/r⁹) in both slicings. Here B = 0 because K is spherically symmetric. The ratio −16 does not change when both the four- and three-dimensional metrics change sign together.

**Power counting at z = 3.**
| Piece of C³ | Example term | Dimension |
|---|---|---|
| tr E³ at K = 0 | tr Ric₃³ (ν₃) | 6 (marginal) |
| tr E³, next | Ric₃²·K² | 10 |
| tr E³, highest | K⁶ | 18 |
| tr(EB²) | Ric₃·(∇K)² | 10 |

[1]'s kinetic term has only K_{ij}K^{ij} and K², of dimension 6, so none of the K-pieces can be absorbed into a marginal coupling.

**Matching normalisation (conditional).** In mostly-plus signature, general relativity with [3]'s counterterm reads ∫√−g [R/(16πG_N) − c_{R³} Riem³], the signature conversion done in `perturbative-slope-sign`. In ADM form with N = 1, its Einstein–Hilbert part is (1/16πG_N)∫√γ(K_{ij}K^{ij} − K² + R₃). Comparing with [1]'s S at λ = 1, η = 1 gives 1/(2G) = 1/(16πG_N), so G = 8πG_N. On time-symmetric data, −c_{R³}Riem³ = +16 c_{R³} tr Ric₃³, while [1] has −ν₃ tr Ric₃³/(2G). Equating the two gives ν₃ = −32 G c_{R³} = −256π G_N c_{R³}. The dimensions agree: ν₃ is mass⁻⁴, and G and c_{R³} are each mass⁻². With μ ∂c/∂μ = −G_N/(3840π³) this gives μ ∂ν₃/∂μ = 256π G_N · G_N/(3840π³) = G_N²/(15π²).

**Ratios near λ → 1⁺.** From [2]'s α's, v₁ : v₂ : v₃ → 1 : 6 : 8, so the cubic potential approaches (ν₅/(224(λ − 1)))(R³ + 6RR_{ij}R^{ij} + 8 tr Ric³). On time-symmetric vacuum data (R = 0) only (ν₅/(28(λ − 1))) tr Ric³ survives.

```check
import numpy as np
from fractions import Fraction as F
rng = np.random.default_rng(3)
eta = np.diag([-1.0, 1, 1, 1]); ei = np.linalg.inv(eta)
def weyl_random():
    R = np.zeros((4, 4, 4, 4))
    for _ in range(4):
        A = rng.normal(size=(4, 4)); A = A + A.T; s = rng.choice([-1, 1])
        R += s * (np.einsum('ac,bd->abcd', A, A) - np.einsum('ad,bc->abcd', A, A))
    Ric = np.einsum('ac,abcd->bd', ei, R); Rs = np.einsum('bd,bd->', ei, Ric); g = eta
    return (R - 0.5 * (np.einsum('ac,bd->abcd', g, Ric) - np.einsum('ad,bc->abcd', g, Ric)
            - np.einsum('bc,ad->abcd', g, Ric) + np.einsum('bd,ac->abcd', g, Ric))
            + Rs / 6 * (np.einsum('ac,bd->abcd', g, g) - np.einsum('ad,bc->abcd', g, g)))
eps = np.zeros((3, 3, 3))
for (i, j, k), s in {(0,1,2): 1, (1,2,0): 1, (2,0,1): 1, (0,2,1): -1, (2,1,0): -1, (1,0,2): -1}.items():
    eps[i, j, k] = s
rows, rhs = [], []
for _ in range(6):
    C = weyl_random()
    assert np.abs(np.einsum('ac,abcd->bd', ei, C)).max() < 1e-9
    E = C[0, 1:, 0, 1:]; B = 0.5 * np.einsum('ipq,pqj->ij', eps, C[1:, 1:, 0, 1:])
    Cu = np.einsum('ae,bf,efcd->abcd', ei, ei, C)
    rows.append([np.trace(E @ E @ E), np.trace(E @ B @ B)])
    rhs.append(np.einsum('abcd,cdef,efab->', Cu, Cu, Cu))
(a, b), res = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[:2]
near(a, -16.0, rel=1e-9); near(b, 48.0, rel=1e-9)
assert np.allclose(np.array(rows) @ np.array([-16.0, 48.0]), np.array(rhs), rtol=1e-9)
# Schwarzschild, m = r = 1: static slice Ric3 = diag(-2,1,1), R = 0; PG slice K = sqrt(2) diag(-1/2,1,1)
Ric3 = np.diag([-2.0, 1, 1]); assert np.trace(Ric3) == 0
near(np.trace(Ric3 @ Ric3 @ Ric3), -6.0, rel=1e-12)
near(-16 * np.trace(Ric3 @ Ric3 @ Ric3), 96.0, rel=1e-12)       # = Riem^3 (sympy, 96 m^3/r^9)
K = np.sqrt(2.0) * np.diag([-0.5, 1, 1]); trK = np.trace(K)
near(trK**2 - np.trace(K @ K) + 1.0, 1.0, rel=1e-12)              # Hamiltonian constraint on flat slices: R3 = 0
E_pg = trK * K - K @ K
assert np.allclose(E_pg, Ric3)
# z = 3 power counting: [d_i]=1, [d_t]=3, [K]=3, [Ric]=2, marginal = 6
dK, dRic = 3, 2
assert 3 * dRic == 6
assert 2 * dRic + 2 * dK == 10 and 6 * dK == 18 and dRic + 2 * (dK + 1) == 10
# matching: G = 8 pi G_N, nu3 = -32 G c; mu dc/dmu = -G_N/(3840 pi^3)  ->  mu dnu3/dmu = G_N^2/(15 pi^2)
assert F(32 * 8, 3840) == F(1, 15)
near(32 * 8 * np.pi / (3840 * np.pi**3), 1 / (15 * np.pi**2), rel=1e-12)
# [2] App. C: alpha ratios and the time-symmetric survivor
al = [F(1, 224), F(3, 112), F(1, 28)]
assert [x / al[0] for x in al] == [1, 6, 8]
assert al[2] == F(8, 224)
# [2] Table tabFP2 values quoted: v3 at A and B, the Cotton point
for v in (1.855, 2.967, 3.0):
    assert 1.8 < v <= 3.0
```

## What it assumes
- **Projectable theory, one loop, as computed in [1, 2].** The fixed-point values and the λ → 1⁺ asymptotics are taken from those papers, not recomputed. [2] warns that its analytic λ → 1⁺ form keeps only leading Laurent terms (its footnote in App. C).
- **The Weyl identity's normalisation** follows from my definitions (E = C_{0i0j}, B = ½εC). Other papers write E with the opposite sign, which turns −16 tr E³ into +16 tr E³. The ratio Riem³/tr Ric₃³ = −16 does not depend on this.
- **The matching formula (item 5)** assumes [3]'s Riemann sign convention is the one used here (MTW). It also takes the time-symmetric piece alone, with ν₅'s operator (∇Ric)² held separate. On time-symmetric data (∇_iR_{jk})² is not zero, and whether field redefinitions in the λ → 1 theory move part of it into tr Ric³ is not settled here. That makes it a target, not a derivation.
- **k ↔ μ**, as in `perturbative-slope-sign`, for reading a running coupling against the ln μ² coefficient.

## What it leaves open
- **The low-energy computation.** A two-loop (or matched) calculation of the tr Ric₃³ and K-piece coefficients in the λ → 1, z = 1 regime of Hořava gravity, compared with μ ∂ν₃/∂μ = G_N²/(15π²) and with the K-pieces that would restore C³.
- **Whether v₃ → ∞ is physical.** v₃ is a ratio to ν₅. Near λ → 1⁺ the low-energy dispersion is dominated by ηk², and [2]'s one-loop ultraviolet flow loses control there, so the divergence does not by itself fix a low-energy value.
- **The non-projectable theory.** It has extra potential terms built from the lapse gradient a_i = ∂_i ln N, and its renormalisation (claimed in `survey/horava-lifshitz/two-loop-divergence.md`, source [3] there) is not covered here.
- **The (∇Ric)² mixing** named under the assumptions.

## Sources
1. Barvinsky, Kurov & Sibiryakov 2021, "Beta functions of (3+1)-dimensional projectable Hořava gravity", arXiv:2110.14688. **Opened** (arXiv TeX e-print): Sec. 1.1 (Eq. labels Sgen, K, pot31, disp1, nus, new_couplings), Sec. 1.2 (beta_chi), Sec. 5 (gauge check), Sec. 7 (crit_point), App. A.2 (searched for v₃).
2. Barvinsky, Kurov & Sibiryakov 2024, "Renormalization group flow of projectable Hořava gravity in (3+1) dimensions", arXiv:2411.13574. **Opened** (arXiv TeX e-print): Secs. 3.1–3.2 (Tables tabFP1, tabFP2), App. C (asymptva, va_sol).
3. Bern, Chi, Dixon & Edison 2017, arXiv:1701.02422, Eqs. 5 and 14. **Not opened in this run.** Taken through `problems/two-loop-divergence/partial/perturbative-slope-sign.md`, which opened it.
4. Barvinsky, Kurov & Sibiryakov 2023, arXiv:2310.07841. **Downloaded, not used** (the 2024 paper supersedes its fixed-point list).
