# zero-action-gravity: on de Sitter the photon stays on the light cone with matter loops, as the tensor modes do; away from de Sitter the two differ by about 5 × 10⁻⁸² today, which is ordinary QED

- framework: zero-action-gravity, revision 6
- constraint cell: `gw-speed`
- task: 3773
- author: jaearl, 6 December 2026

## Result

I recommend `scorecard/gw-speed.md` **consistent → partial**: the cell's condition for that step ("the photon's propagation with matter loops on the same de Sitter background") is met below.

1. **On de Sitter, c_γ = c exactly at one loop of matter.** The three curvature terms that a charged loop adds to Maxwell's action reduce on de Sitter to a multiple of F², (7/360)(α/π)(H²/m²) F_μν F^μν. That rescales the field and leaves the light cone alone. The same holds for any covariant action quadratic in F, cutoff included (Step 2).
2. **So c_gw − c_γ = 0 on de Sitter.** `development/de-sitter-tensors.md` (Step 2) has the massless tensor modes on the same cone.
3. **Today's universe is not de Sitter**, and both speeds move by amounts proportional to G(ρ + p):

   | | shift of the speed | today |
   |---|---|---|
   | photon, electron loop | (11/45) α G(ρ + p)/m_e² | 5.3 × 10⁻⁸² |
   | tensor modes, induced Weyl term | (N₂L/15) G²(ρ + p) | at most 3.6 × 10⁻¹²⁰ |

   The photon's shift is that of QED in general relativity. The framework changes it by the factor e^{−m_e²ℓ²}, a relative 3 × 10⁻⁴⁵. The tensor shift is the framework's own and is smaller by 38 orders.
4. **Against GW170817:** |c_gw − c_γ| ≈ 5 × 10⁻⁸², inside the window (−3 × 10⁻¹⁵ to +7 × 10⁻¹⁶) by 66 orders. The sign of the photon's shift is not settled here (Step 3).
5. **Not covered:** the photon's self-energy from loops of the metric; whether the cutoff can be realised without picking a frame (the cell's "down" condition); frequencies or curvatures near 1/ℓ.

## Conventions

- Signature (−+++) in my own steps. [1] uses (+−−−) and units G = 1.
- [1, Eq. 2.1]: L = −¼F² + (1/m²)(a R F_μν F^μν + b R_μν F^μλ F^ν_λ + c R_μνλρ F^μν F^λρ), with a = −(1/144) α/π, b = (13/360) α/π, c = −(1/360) α/π, m the electron mass.
- Tensor modes: □h̄ − 2𝓗h̄′ = (γ/a²)□□h̄ with □ the flat operator in conformal time η and 𝓗 = a′/a [2, Sec. III]. The framework's coefficient is γ_eff = −N₂ℓ²L/(10(N₁ − g)), L = ln(1/Q²ℓ²) + 1.43 (`development/de-sitter-tensors.md`).
- 1/G = (N₁ − g)/(12πℓ²) (`proposal.md`). Contents: (N₁ − g, N₂) = (58, 362) with 70 hidden scalars, (39.6, 292) with the Higgs coupling.
- Today: H₀ = 67.4 km/s/Mpc = 1.438 × 10⁻³³ eV and Ω_m = 0.315 (from memory of the Planck 2018 values); radiation neglected, so G(ρ + p) = 3Ω_m H₀²/8π = 0.0376 H₀².

## Calculation

**Step 1: the three terms on de Sitter.** With R_μνλρ = H²(g_μλ g_νρ − g_μρ g_νλ), R_μν = 3H² g_μν and R = 12H²:

a R F² + b R_μν F^μλ F^ν_λ + c R_μνλρ F^μν F^λρ = (12a + 3b + 2c) H² F² = (7/360)(α/π) H² F².

The action is −¼F²[1 − (7/90)(α/π) H²/m²]: a constant rescaling. In the equation of motion [1, Eq. 2.11] the correction becomes (6b + 8c)(H²/m²) D_μ F^μν, a multiple of Maxwell's equation. [1] reports the same of the original calculation: every background studied gave a changed velocity "except the totally isotropic de Sitter spacetime".

**Step 2: beyond these three terms.** Take any generally covariant action quadratic in F on de Sitter, as rule 2 gives for a matter loop in a de Sitter-invariant state. Curvature tensors are products of the metric, so the action is built from F, the metric and covariant derivatives. A solution of Maxwell's equations (dF = 0, ∇^μ F_μν = 0) satisfies □F_μν = 4H² F_μν (Weitzenböck identity, derived here, not checked numerically). On such a solution every term either contains ∇^μ F_μν and vanishes, or is a function of □ acting on F, which is a number. So Maxwell's solutions remain solutions and the light cone is that of the metric, at any frequency below 1/ℓ. New solutions of higher-derivative terms are separate branches with masses at m or above. This is the photon's counterpart of the factorisation of the tensor equation in `de-sitter-tensors.md`.

The cutoff enters only through numbers. The terms of Step 1 come from the proper-time integral ∫ds e^{−m²s} = 1/m²; with rule 2's lower limit ℓ² it is e^{−m²ℓ²}/m². For the electron m²ℓ² = 2.7 × 10⁻⁴⁵ (hidden-scalar content) or 1.8 × 10⁻⁴⁵ (Higgs-coupling content).

**Step 3: the photon away from de Sitter.** On a conformally flat background the Riemann tensor is fixed by the Ricci tensor, and for null k and unit polarisation a orthogonal to k, R_μνλρ k^μ k^λ a^ν a^ρ = ½ R_μν k^μ k^ν (check block). The light-cone condition of [1, Eq. 3.18] then has the same shift for both polarisations, of size (2b + 4c) R_μν k^μ k^ν/m². With Einstein's equations, R_μν k^μ k^ν = 8πG(ρ + p)ω², so

|δc_γ| = ½ (2b + 4c) 8πG(ρ + p)/m² = (11/45) α G(ρ + p)/m_e².

This is [1, Eq. 3.11] per polarisation. Sign: [1, Eq. 3.11] carries a minus sign in its conventions, while its introduction counts Robertson–Walker among the backgrounds where the velocity can exceed c. Drummond and Hathrell's paper was not opened, so the sign is left open; the comparison needs only the size. Today: (11/45)(1/137.036)(0.0376)(H₀/m_e)² = 5.3 × 10⁻⁸². The expansion holds for ω²R/m⁴ ≪ 1 (from memory of the later literature): 3 × 10⁻⁷⁷ at 1 MeV.

**Step 4: the tensor modes away from de Sitter.** For a mode e^{ik·x}, [2]'s equation reads h″ + 2𝓗h′ + k²h = −(γ/a²)(∂_η² + k²)²h. To first order in γ, evaluate the right side on the general-relativity solution. For k ≫ 𝓗, (∂_η² + k²)²h = 4k²(𝓗′ − 𝓗²)h[1 + O(𝓗/k)], where the O(𝓗/k) term is imaginary and changes the damping only. The check block tests this on the exact matter-era mode, and finds exactly zero on de Sitter, where 𝓗′ = 𝓗². Since 𝓗′ − 𝓗² = −4πG a²(ρ + p),

c_gw = 1 − 8πGγ(ρ + p), and with γ_eff: c_gw − 1 = +(N₂L/15) G²(ρ + p).

With L at its largest, Q = H₀ (L = 282): 3.6 × 10⁻¹²⁰ and 2.9 × 10⁻¹²⁰ for the two contents. Which scale belongs in L is not fixed by a local calculation; a larger Q gives less.

```check
import numpy as np
from math import pi, sqrt, log, exp
from mpmath import mp, mpf, diff, exp as mexp
mp.dps = 30
rng = np.random.default_rng(7)
eta = np.diag([-1.0, 1, 1, 1])

# Step 1: Drummond-Hathrell terms on de Sitter. Riemann = H^2 (g g - g g), Ricci = 3 H^2 g, R = 12 H^2 (indices down, g = eta locally)
H2 = 0.37
Riem = H2 * (np.einsum('ac,bd->abcd', eta, eta) - np.einsum('ad,bc->abcd', eta, eta))
Ric = np.einsum('ac,abcd->bd', eta, Riem); R = np.einsum('bd,bd->', eta, Ric)
assert near(R, 12 * H2, rel=1e-12) and np.allclose(Ric, 3 * H2 * eta)
F = rng.normal(size=(4, 4)); F = F - F.T                       # F_{mu nu}
Fup = eta @ F @ eta                                           # F^{mu nu}
F2 = np.einsum('ab,ab->', F, Fup)
ricFF = np.einsum('ab,al,bm,lm->', Ric, Fup, Fup, eta)        # R_{mu nu} F^{mu l} F^{nu}_l
riemFF = np.einsum('abcd,ab,cd->', Riem, Fup, Fup)
assert near(ricFF, 3 * H2 * F2, rel=1e-12) and near(riemFF, 2 * H2 * F2, rel=1e-12)
a, b, c = -1 / 144, 13 / 360, -1 / 360                        # units of alpha/pi, [1, Eq. 2.1]
assert near(12 * a + 3 * b + 2 * c, 7 / 360, rel=1e-12)       # the three terms together: (7/360)(alpha/pi) H^2 F^2 / m^2
assert near(4 * 7 / 360, 7 / 90, rel=1e-12)                   # rescaling of -(1/4) F^2
assert near(2 * b * 3 + 4 * c * 2, 6 * b + 8 * c, rel=1e-12)  # [1, Eq. 2.11] on de Sitter: (6b + 8c) H^2 D_mu F^{mu nu}

# Step 3: conformally flat background. Riemann from Ricci with zero Weyl tensor; null k, unit a orthogonal to k
S = rng.normal(size=(4, 4)); Ric = S + S.T; R = np.einsum('ab,ab->', eta, Ric)
g = eta
Riem = 0.5 * (np.einsum('ac,bd->abcd', g, Ric) - np.einsum('ad,bc->abcd', g, Ric) - np.einsum('bc,ad->abcd', g, Ric) + np.einsum('bd,ac->abcd', g, Ric)) \
       - R / 6 * (np.einsum('ac,bd->abcd', g, g) - np.einsum('ad,bc->abcd', g, g))
k = np.array([1.0, 0.6, 0.0, 0.8]); pol = np.array([0.0, 0.8, 0.0, -0.6])
assert abs(k @ eta @ k) < 1e-12 and abs(k @ eta @ pol) < 1e-12 and near(pol @ eta @ pol, 1.0, rel=1e-12)
lhs = np.einsum('abcd,a,c,b,d->', Riem, k, k, pol, pol); Rkk = np.einsum('ab,a,b->', Ric, k, k)
assert near(lhs, 0.5 * Rkk, rel=1e-10)                        # so the cone shift is (2b + 4c) R_kk / m^2, the same for both polarisations
assert near(2 * b + 4 * c, 11 / 180, rel=1e-12) and near(0.5 * (11 / 180) * 8, 11 / 45, rel=1e-12)   # (alpha/pi) * 8 pi G / 2 -> (11/45) alpha G

# Step 4: tensor modes. (d^2 + k^2)^2 h on the general-relativity mode: zero on de Sitter, 4 k^2 (Hc' - Hc^2) h in matter domination
kk = mpf(1)
op2 = lambda f, x: diff(f, x, 4) + 2 * kk**2 * diff(f, x, 2) + kk**4 * f(x)
h_ds = lambda x: (1 + 1j * kk * x) * mexp(-1j * kk * x)
assert abs(op2(h_ds, mpf(-7))) < 1e-15
h_m = lambda x: mexp(-1j * kk * x) * (1 - 1j / (kk * x)) / x**2              # a = eta^2, Hc = 2/eta, Hc' - Hc^2 = -6/eta^2
for x in (mpf(200), mpf(1000)):
    ratio = op2(h_m, x) / h_m(x) / (4 * kk**2 * (-6 / x**2))
    assert abs(ratio.real - 1) < 20 / x**2 and abs(ratio.imag + 5 / x) < 1 / x**2   # real part: the speed; imaginary part: damping only

# Step 5: numbers
alpha = 1 / 137.036; me = 0.51100e6; H0 = 1.438e-33; MP = 1.2209e28; Om = 0.315   # eV
Grho = 3 * Om * H0**2 / (8 * pi)                              # G (rho + p) today, matter only
assert near(Grho / H0**2, 0.0376, rel=0.005)
dc_photon = 11 / 45 * alpha * Grho / me**2
assert near(dc_photon, 5.3e-82, rel=0.01)
assert near(7e-16 / dc_photon, 1.3e66, rel=0.03)
for N1g, N2, lP, m2l2, dcg in ((58, 362, 1.240, 2.7e-45, 3.6e-120), (39.6, 292, 1.025, 1.8e-45, 2.9e-120)):
    ell = sqrt(N1g / (12 * pi)) / MP                         # 1/G = (N1 - g)/(12 pi l^2)
    assert near(ell * MP, lP, rel=0.002) and near((me * ell)**2, m2l2, rel=0.03)
    L = log(1 / (H0 * ell)**2) + 1.43
    assert near(L, 282, rel=0.005)
    gamma_over_G = N2 * L / (120 * pi)                        # |gamma_eff| = N2 l^2 L/(10 (N1 - g)) = N2 L G/(120 pi)
    dc_gw = 8 * pi * gamma_over_G * Grho / MP**2              # 8 pi G |gamma| (rho + p) = (N2 L/15) G^2 (rho + p)
    assert near(dc_gw, N2 * L / 15 * Grho / MP**2, rel=1e-12) and near(dc_gw, dcg, rel=0.03)
    assert dc_gw / dc_photon < 1e-37
assert near((1e6)**2 * H0**2 / me**4, 3.0e-77, rel=0.05)        # omega^2 R / m^4 at 1 MeV
```

## What it changes

- `scorecard/gw-speed.md`: **consistent → partial** (recommended). On de Sitter both speeds are now derived and equal. "Reproduces" still needs the same on FLRW at 10 to 1000 Hz with every extra mode's speed; Steps 3 and 4 are a first-order start on that, not a derivation.
- The difference today is set by QED, not by the framework: 5 × 10⁻⁸² against a framework term below 4 × 10⁻¹²⁰. The test cannot separate the framework from general relativity.
- No kill condition fires. Kill condition 4 (no Lorentz-invariant structure reproducing the cutoff) is untouched: everything here assumes the cutoff is covariant.

## What was tried and not done

- Not done: loops of the metric in the photon's self-energy, which are of the same order in 1/N as the matter loops in the metric's (the cell's stopping point 2); these need not respect de Sitter invariance in the infrared.
- Not done: other charged particles (suppressed by (m_e/m)²); the Weyl-tensor terms in an inhomogeneous universe; radiation in ρ + p.
- Not checked: the identity □F = 4H²F numerically; the sign of the photon's shift; Step 4 beyond first order in γ, and with the negative γ_eff the second mode is the one already recorded in `de-sitter-tensors.md`.
- Drummond and Hathrell's paper is not on arXiv and was not opened; its action and results are taken from [1].

## Sources

1. Shore 1995, "'Faster than light' photons in gravitational fields: causality, anomalies and horizons", arXiv:gr-qc/9504041. **Opened** (TeX source): Sec. 1, Sec. 2 (Eqs. 2.1, 2.11 to 2.13), Sec. 3 (Eqs. 3.10, 3.11, 3.17 to 3.20).
2. Deruelle, Sasaki, Sendouda & Youssef 2010, "Inflation with a Weyl term, or ghosts at work", arXiv:1012.5202. **Opened** (TeX source): Sec. II and the tensor equation of Sec. III.
3. `proposals/zero-action-gravity/development/de-sitter-tensors.md` (codinhood); `scorecard/gw-speed.md`; `proposal.md` ("Newton's constant").
