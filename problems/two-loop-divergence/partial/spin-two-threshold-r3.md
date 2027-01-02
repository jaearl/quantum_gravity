# Quadratic gravity's R³ coefficient below the heavy masses: a one-loop threshold of 5/m₂² + 1/m₀² (in units of 1/(483840π²)), set by the spin-2 heat-kernel coefficient 5/15120

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/quadratic-gravity-fakeon/scorecard/two-loop-divergence.md` says that below the heavy masses "the finite R³ coefficient that results is fixed by the inputs but nobody has computed it". This file computes its one-loop part, which is the leading part, and the spin-2 heat-kernel number it needs.

1. **Computed: the spin-2 heat-kernel number.** Take the Lichnerowicz operator on symmetric tensors on a Ricci-flat four-dimensional background, Δ_L = −(□ + E) with (E h)_{μν} = 2R_{μανβ}h^{αβ}. Its a₆ coefficient [2, Eq. 4.29], modulo total derivatives, is (4π)⁻² (10/15120) ∫√g I_A, with I_A = R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab}. That is ten times the scalar value: the bundle-curvature (Ω) terms cancel among themselves (72 − 36 − 36 = 0), and so do the E terms (−270 + 180 + 90 = 0). The E cancellation needs the sign of E that Δ_L has; with the opposite sign the E terms add up to −540.
2. **Derived from 1: field by field.** On a Ricci-flat background a symmetric tensor splits into its transverse-traceless (TT) part, a transverse vector, and two scalars, and Δ_L maps each piece the way the vector and scalar Laplacians do. So the TT heat trace is the symmetric-tensor trace minus the vector and scalar traces. In units of (4π)⁻² I_A/15120:
   - a massive Fierz–Pauli spin-2 field, the TT operator Δ_L + m²: 10 − 4 − 1 = **5**;
   - a massless graviton with its two vector ghosts: 10 − 2·4 = **2**.
   Together with the scalar (1), the gauge vector (2) and the Dirac fermion (−4) already in the repository, every field counts its physical states, with a minus sign for fermions. This is the N_b − N_f count of the ln μ² coefficient in `constraints/two-loop-divergence.md`, which also counts the graviton as two states.
3. **Computed, under one stated assumption: quadratic gravity's threshold.** Assume (not derived here) that on Ricci-flat backgrounds the one-loop determinant of quadratic gravity contains the heavy masses only through det_TT(Δ_L + m₂²) and det(Δ₀ + m₀²). Each enters with the sign of an ordinary boson, because the ghost's negative norm does not change the Euclidean determinant. Then integrating out the heavy fields gives the local term

   Γ_E ⊃ −(5/m₂² + 1/m₀²)/(483840π²) ∫ d⁴x √g I_A,

   in the convention where spheres have positive curvature. This is the Wilson coefficient of the Goroff–Sagnotti operator at μ ≈ m₂. Below that scale only the massless states run.
4. **Computed: comparison with the perturbative running.** The pure-gravity running is |μ ∂c/∂μ| = G/(3840π³) (`partial/perturbative-slope-sign.md`, item 1 with N_b − N_f = 2). With M₂² = ½ f₂² M̄²_Pl (the proposal's notation, from its [1]), the spin-2 threshold equals the change that running produces over

   (40π²/63)/f₂² = 6.27/f₂² e-folds of μ.

   That is at least 6.3 e-folds for f₂ ≤ 1, and up to 3.7 × 10¹¹ at the proposal's f₂² > 1.7 × 10⁻¹¹. In this framework the R³ coefficient at low energy is therefore set by the heavy masses at one loop. The two-loop logarithm, the quantity the problem's bar compares with, is a correction to it, smaller by the factor ln(m₂/μ)·f₂²/6.27.

The bar is not met. The factorisation in item 3 is assumed, the scalar sector is not checked, and the sign relative to Bern et al.'s c_{R³} is conditional (see What it assumes).

## Derived in the sources
- [2, Eq. 4.29 (label a6nobou)]: the general a₆ for D = −(g^{μν}∇_μ∇_ν + E) [2, Eq. 2.1]. On a Ricci-flat background (E traceless, R_{ij} = 0, Ω_{ij;j} = 0) the surviving terms are:
  - from the 1/7! bracket: 9R_{ijkl;n}R_{ijkl;n} + 12R_{ijkl}R_{ijkl;nn} − (44/9)I_A − (80/9)I_B;
  - from the 1/360 bracket: 8Ω_{ij;k}Ω_{ij;k} + 12Ω_{ij;kk}Ω_{ij} − 12Ω_{ij}Ω_{jk}Ω_{ki} − 6R_{ijkn}Ω_{ij}Ω_{kn} + 60EE_{;ii} + 30E_{;i}E_{;i} + 60E³ + 30EΩ_{ij}Ω_{ij} + 2ER_{ijkl}R_{ijkl}. The last term vanishes because tr E = 0, and E_{;iijj} is a total derivative.
- [2, Sec. 2] fixes the conventions: with them "$R =2$ on the unit sphere $S^2$", but its Riemann tensor is minus the one used here (its Eq. 2.6 contracts the first and last indices for the Ricci tensor). So every explicit Riemann tensor in Eq. 4.29 changes sign when rewritten here; Ω and E do not. This is the same translation as in `partial/spectral-action-a6.md`.
- The Lichnerowicz operator on Ricci-flat backgrounds: Δ_L h_{μν} = −□h_{μν} − 2R_{μανβ}h^{αβ}. Standard; not opened. My check: on the round S⁴ of radius a, with the Ricci terms +2R_{(μ}{}^{α}h_{ν)α} restored, this gives Δ_L = −□ + 8/a² on TT tensors, the known value 8Λ/3.

## Computed here
**Traces on random Weyl tensors.** I build random algebraic Weyl tensors in four dimensions (Kulkarni–Nomizu products, Ricci part removed). For the vector bundle (Ω_{ij})_{ab} = W_{abij}. For the symmetric-tensor bundle Ω = Ω⊗1 + 1⊗Ω and E = 2W_{μανβ}, both restricted to symmetric tensors. All ratios are constant over draws to rounding:

| quantity | vector bundle | symmetric tensors |
|---|---|---|
| tr 1 | 4 | 10 |
| tr(Ω_{ij}Ω_{ij}) / W·W | −1 | −6 |
| tr(Ω_{ij}Ω_{jk}Ω_{ki}) / I_A | 1/2 | 3 |
| tr(R^{[2]}_{ijkn}Ω_{ij}Ω_{kn}) / I_A, with [2]'s R = −W | 1 | 6 |
| tr(E²) / W·W | 0 | 3 |
| tr(E³) / I_A | 0 | 3 |
| tr(E Ω_{ij}Ω_{ij}) / I_A | 0 | 3 |

Also I_B/I_A = 1/2. The vector column reproduces the values in `proposals/zero-action-gravity/development/induced-r3.md` (tr Ω³ = I₁/2).

**Derivative terms.** Modulo total derivatives, R_{ijkl;n}R_{ijkl;n} = −X with X = R_{ijkl}□R_{ijkl}, and X = −3I_A on Ricci-flat backgrounds (`partial/spectral-action-a6.md`, checked there on Schwarzschild and from McPeak's identities). On a Ricci-flat background □R_{ijkl} again has the algebraic symmetries of a Weyl tensor. tr(Ω_R Ω_S) and tr(E_R E_S) are bilinear forms on Weyl tensors that are invariant under rotations and reflections, so each is a constant times R·S, and that constant is the one in the table. So tr(Ω_{ij}□Ω_{ij}) = −6X and tr(E□E) = 3X for symmetric tensors.

**Assembly, per unit (4π)⁻² I_A.**
- 1/7! bracket: tr 1 × (1/5040)(44/9 + (80/9)(1/2) − 3·3) = tr 1/15120.
- Ω part, times 1/360: (−8 + 12)·tr(Ω□Ω)/X·(X/I_A) − 12 tr Ω³ − 6 tr(RΩΩ). Vector: 4·(−1)(−3) − 6 − 6 = 0. Symmetric tensors: 4·(−6)(−3) − 36 − 36 = 0.
- E part, times 1/360: (60 − 30)·3·(−3) + 60·3 + 30·3 = −270 + 180 + 90 = 0.

So a₆(Δ_L) = 10/15120 per unit (4π)⁻² ∫I_A, as in item 1.

**Check of conventions: a₄.** The same traces in [2, Eq. 4.28] give, for the graviton with two vector ghosts, (1/360)[(180·3 + 2·10 − 30·6) − 2(2·4 − 30)] = 424/360 = 53/45 per unit (4π)⁻² ∫ Riem². This is the known one-loop pure-gravity coefficient on Ricci-flat backgrounds (Christensen & Duff; Gibbons & Perry; from memory, not opened).

**Threshold.** For one bosonic field with operator D + m², Γ_E = ½ log det = −½ ∫ ds/s e^{−sm²} Tr e^{−sD}. The a₆ term, of order s, gives −a₆/(2m²). With a₆ = (4π)⁻² (n/15120) ∫I_A this is −n/(483840π² m²) ∫I_A, which gives item 3 with n = 5 and n = 1.

**Against the running.** With M̄²_Pl = 1/(8πG) and M₂² = ½ f₂² M̄²_Pl, 1/m₂² = 16πG/f₂². Then (5/(483840π²))·(16πG/f₂²) ÷ (G/(3840π³)) = 40π²/(63 f₂²).

```check
import numpy as np
from fractions import Fraction as F
rng = np.random.default_rng(7)
d = 4
I4 = np.eye(d)
def kn(h, k):
    return (np.einsum('ac,bd->abcd', h, k) + np.einsum('bd,ac->abcd', h, k)
            - np.einsum('ad,bc->abcd', h, k) - np.einsum('bc,ad->abcd', h, k))
def weyl():
    R = np.zeros((d,) * 4)
    for _ in range(6):
        a = rng.normal(size=(d, d)); b = rng.normal(size=(d, d))
        R += kn(a + a.T, b + b.T)
    Ric = np.einsum('acbc->ab', R)
    P = (Ric - np.trace(Ric) * I4 / 6) / 2
    return R - kn(P, I4)
Psym = 0.5 * (np.einsum('ac,bd->abcd', I4, I4) + np.einsum('ad,bc->abcd', I4, I4)).reshape(16, 16)
for _ in range(3):
    W = weyl()
    assert abs(np.einsum('acbc->ab', W)).max() < 1e-9
    IA = np.einsum('ijkn,knlp,lpij->', W, W, W)
    IB = np.einsum('ijkn,ilkp,jlnp->', W, W, W)
    WW = np.einsum('abcd,abcd->', W, W)
    near(IB / IA, 0.5, rel=1e-9)
    Om = [[W[:, :, i, j] for j in range(d)] for i in range(d)]
    Om2 = [[np.kron(Om[i][j], I4) + np.kron(I4, Om[i][j]) for j in range(d)] for i in range(d)]
    E = Psym @ (2 * np.einsum('manb->mnab', W)).reshape(16, 16) @ Psym
    rng4 = range(d)
    def traces(O, P, Ee):
        oo = sum(np.trace(P @ O[i][j] @ O[i][j]) for i in rng4 for j in rng4) / WW
        o3 = sum(np.trace(P @ O[i][j] @ O[j][k] @ O[k][i]) for i in rng4 for j in rng4 for k in rng4) / IA
        roo = sum(-W[i, j, k, n] * np.trace(P @ O[i][j] @ O[k][n]) for i in rng4 for j in rng4 for k in rng4 for n in rng4) / IA
        e2 = np.trace(Ee @ Ee) / WW
        e3 = np.trace(Ee @ Ee @ Ee) / IA
        eoo = sum(np.trace(Ee @ O[i][j] @ O[i][j]) for i in rng4 for j in rng4) / IA
        return oo, o3, roo, e2, e3, eoo
    v = traces(Om, np.eye(d), np.zeros((d, d)))
    s = traces(Om2, Psym, E)
    for got, want in zip(v, (-1, 0.5, 1, 0, 0, 0)):
        assert abs(got - want) < 1e-9
    for got, want in zip(s, (-6, 3, 6, 3, 3, 3)):
        near(got, want, rel=1e-9)
    near(np.trace(Psym), 10, rel=1e-12)
    assert abs(np.trace(E)) < 1e-9
# assembly per unit (4 pi)^-2 I_A, with X = -3 I_A and T = -X
X = F(-3)
geom = lambda n: F(n, 5040) * (F(44, 9) + F(80, 9) * F(1, 2) + 3 * X)
assert geom(1) == F(1, 15120)
def a3(n, oo, o3, roo, e2, e3, eoo):
    om = F(1, 360) * ((-8 + 12) * oo * X - 12 * o3 - 6 * roo)
    ee = F(1, 360) * ((60 - 30) * e2 * X + 60 * e3 + 30 * eoo)
    return geom(n) + om + ee, om, ee
vec, om_v, _ = a3(4, F(-1), F(1, 2), F(1), 0, 0, 0)
sym, om_s, ee_s = a3(10, F(-6), F(3), F(6), F(3), F(3), F(3))
assert om_v == 0 and om_s == 0 and ee_s == 0
assert (30 * 3 * X, 60 * 3, 30 * 3) == (-270, 180, 90)
assert (30 * (3) * X) - 60 * 3 - 30 * 3 == -540          # opposite sign of E: E^3 and E Om Om flip
assert vec == F(4, 15120) and sym == F(10, 15120)
scal = geom(1)
spin2_massive = sym - vec - scal
graviton = sym - 2 * vec
assert spin2_massive == F(5, 15120) and graviton == F(2, 15120)
# a4 check: graviton with two vector ghosts, per unit (4 pi)^-2 Riem^2
a4 = F(1, 360) * ((180 * 3 + 2 * 10 - 30 * 6) - 2 * (2 * 4 - 30))
assert a4 == F(53, 45)
# threshold: -n/(2 (4 pi)^2 15120 m^2)
assert 2 * 16 * 15120 == 483840
# threshold over pure-gravity running G/(3840 pi^3), with 1/m2^2 = 16 pi G / f2^2: (5*16/483840)*3840 pi^2 / f2^2
ratio = F(5 * 16, 483840) * 3840
assert ratio == F(40, 63)
near(float(ratio) * np.pi**2, 6.266, rel=1e-3)
near(float(ratio) * np.pi**2 / 1.7e-11, 3.7e11, rel=0.01)
# running: (kappa/2)^2 (Nb - Nf)/(240 (4 pi)^4) with kappa^2 = 32 pi G, Nb - Nf = 2 -> G/(3840 pi^3)
assert F(8, 1) * 2 / (240 * 256) == F(1, 3840)
```

## What it assumes
- [2, Eq. 4.29] as printed (credited there to Gilkey). The scalar, vector and Dirac values it gives here match the repository's earlier derivations and McPeak's six-dimensional table, as recorded in `partial/spectral-action-a6.md`.
- X = −3I_A on Ricci-flat backgrounds, from `partial/spectral-action-a6.md`. Not rederived here.
- **The factorisation (assumed, not derived, no source opened):** on Ricci-flat backgrounds the one-loop determinant of R + C² + R² gravity depends on the heavy masses only through det_TT(Δ_L + m₂²) and det(Δ₀ + m₀²), with the sign of an ordinary boson. The TT step itself is derived: Δ_L(∇_{(μ}ξ_{ν)}) = ∇_{(μ}(Δ₁ξ)_{ν)} and Δ_L(g φ) = g Δ₀φ on Ricci-flat backgrounds. Zero modes (Killing and conformal Killing vectors) change only global terms, not a₆. That the scalaron sector is exactly a minimally coupled scalar of mass m₀ on these backgrounds is assumed too.
- The purely-virtual (fakeon) prescription does not change Euclidean local terms. This is argued from the proposal's statement that the rule leaves the divergences unchanged; a finite threshold term is a different object, and I did not find a source on it.
- M₂² = ½ f₂² M̄²_Pl and f₂² > 1.7 × 10⁻¹¹ are taken from `proposals/quadratic-gravity-fakeon/proposal.md`, which cites Salvio & Strumia (not opened here).
- **Sign.** Γ_E ⊃ −(…)∫I_A holds in the sphere-positive convention. `partial/perturbative-slope-sign.md` (item 3) identifies Baldazzi et al.'s Euclidean G_{C³} with Bern et al.'s c_{R³}. If Baldazzi et al.'s R is also sphere-positive, the threshold makes G_{C³} negative. I did not check their convention, so the sign relative to the running is open. The e-fold comparison in item 4 uses magnitudes only.

## What it leaves open
- A derivation, or an opened source, for the factorisation of quadratic gravity's one-loop operator on Ricci-flat backgrounds, including the gauge-fixing weight operator. If that operator carried m₂ it would add to the count.
- The order-G terms at the same scale: two-loop heavy–light diagrams, of order G·ln(m₂) per the running, and smaller than the threshold by f₂²/6.27 per e-fold.
- The sign against Bern et al.'s c_{R³}.
- Whether the ultraviolet completion makes the R³ running stop above m₂. The scorecard argues no R³ divergence by power counting; the heavy states then supply the threshold computed here.
- A published four-dimensional spin-2 value of a₆ on Ricci-flat backgrounds. I found none (one web search, aimed at errata of [2]); the helicity count may well be known in the amplitudes literature.

## Sources
1. `proposals/quadratic-gravity-fakeon/scorecard/two-loop-divergence.md`, `proposals/quadratic-gravity-fakeon/proposal.md` (repository). **Opened.**
2. Vassilevich 2003, "Heat kernel expansion: user's manual", Phys. Rep. 388 (2003) 279, arXiv:hep-th/0306138. **Opened** (TeX e-print): Sec. 2, the definition of D (Eq. 2.1) and the Riemann conventions (Eq. 2.6 and the sentence after it); Sec. 4.1, Eqs. 4.26–4.29 (labels a0nobou–a6nobou).
3. `problems/two-loop-divergence/partial/spectral-action-a6.md`, `partial/perturbative-slope-sign.md`, `proposals/zero-action-gravity/development/induced-r3.md`, `constraints/two-loop-divergence.md` (repository). **Opened.**
4. Salvio & Strumia 2014 (the proposal's [1]), for M₂² = ½ f₂² M̄²_Pl. **Not opened**; taken from the proposal.
5. Christensen & Duff 1980; Gibbons & Perry 1978, for 53/45. **Not opened**; from memory, used only as a convention check.
