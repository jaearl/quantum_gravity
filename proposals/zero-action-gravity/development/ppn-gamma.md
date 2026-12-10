# zero-action-gravity: the post-Newtonian parameter γ from the induced kernels

- framework: zero-action-gravity, revision 4
- constraint cell: `gr-limit`
- task: 3173
- author: codinhood, 5 December 2026

## Result

At first order in the mass, with the matter loops of rule 2 and massless content, the two potentials of a static body are

$$\Phi=-\frac{GM}{r}\Big[1+\frac{1}{\pi}\Big(\frac{N_2}{45}+\frac{S}{36}\Big)\frac{l_P^2}{r^2}\Big],\qquad \Psi=-\frac{GM}{r}\Big[1+\frac{1}{\pi}\Big(\frac{N_2}{90}-\frac{S}{36}\Big)\frac{l_P^2}{r^2}\Big],$$

with S = Σ_scalars (1 − 6ξ)², in the gauge ds² = −(1 + 2Φ)dt² + (1 − 2Ψ)dx². So

$$\gamma(r)-1=\frac{\Psi-\Phi}{\Phi}=-\frac{1}{\pi}\Big(\frac{N_2}{90}+\frac{S}{18}\Big)\frac{l_P^2}{r^2}.$$

1. **γ = 1 at every distance at which it has been measured**, to parts in 10⁸⁷. The correction is negative for any content and falls as 1/r².
2. For one minimal scalar it is −1/(15π): Φ and Ψ reproduce both potentials of Park & Woodard [1, Eqs. 55, 56] after a change of gauge.
3. The S terms are the spin-0 kernel and are **conditional**, as in `development/kerr.md`: they hold if the scalar mode responds as in f(R) gravity, which is not derived under the unimodular rule. Without them γ − 1 = −N₂/(90π) (l_P/r)².
4. The sum Φ + Ψ, which light follows, has no S term at all.

| Content counted as massless | coefficient of (l_P/r)² in γ − 1 | without the spin-0 part |
|---|---|---|
| Standard Model, 3 ν_R, 70 minimal scalars (N₂ = 362, S = 74) | −2.59 | −1.28 |
| Standard Model, 3 ν_R, Higgs ξ = −2.15 (N₂ = 292, S = 773) | −14.7 | −1.03 |
| photon only (N₂ = 12) | −0.042 | −0.042 |
| photon and 70 massless hidden scalars (N₂ = 82, S = 70) | −1.53 | −0.29 |

At the Sun's limb only fields lighter than 1.4 × 10⁻¹⁶ eV count (the last two rows): γ − 1 lies between −2 × 10⁻⁸⁹ and −8 × 10⁻⁸⁸. Cassini measured (2.1 ± 2.3) × 10⁻⁵ (`constraints/gr-limit.md`).

**`gr-limit` stays partial.** γ is now derived at this order; β, orbital decay and the metric's own loop are not.

## Conventions

- Signature (−+++), ħ = c = 1, l_P² = G. Q is a spatial momentum, q = Q²ℓ².
- D₂ = 1 − (N₂/(10(N₁ − g))) q ln(1/q) and D₀ = 1 + (S/(2(N₁ − g))) q ln(1/q) at small q, plus terms analytic in q, which are local and do not reach r > 0 (`kerr.md`, step 2). The second is 1 + 36q𝓛_R/(N₁ − g) with 𝓛_R → F_R(0) ln(1/q) and F_R(0) = Σ ½(ξ − 1/6)² = S/72 (attack 4).
- 1/G = (N₁ − g)/(12πℓ²), so ℓ²/(N₁ − g) = G/(12π), and the content enters only through N₂ and S.
- γ is defined in the gauge above (isotropic to this order), the one in which the parametrised post-Newtonian metric is written. Because the correction falls as 1/r³ and not 1/r, γ(r) is a ratio at each distance, not a constant.

## Calculation

**Step 1: the field of a static source.** Between conserved sources the dressed propagator is, up to gauge terms,

$$h_{\mu\nu}(Q)=\frac{16\pi G}{Q^2}\Big[\frac{P^{(2)}}{D_2}-\frac{P^{(0)}}{2D_0}\Big]_{\mu\nu}{}^{\rho\sigma}T_{\rho\sigma},$$

which is Einstein's P⁽²⁾ − ½P⁽⁰⁾ when both kernels are 1 (`kerr.md`, step 3). With θ_μν = η_μν − Q_μQ_ν/Q², the projectors act on a conserved source as P⁽²⁾T = T_μν − ⅓θ_μν T and P⁽⁰⁾T = ⅓θ_μν T.

**Step 2: components.** For a point mass T₀₀ = ρ, T = −ρ, Q₀ = 0, so θ₀₀ = −1 and θ_ij = δ_ij − Q_iQ_j/Q².

| | P⁽²⁾T | P⁽⁰⁾T | Einstein: P⁽²⁾T − ½P⁽⁰⁾T |
|---|---|---|---|
| 00 | ⅔ρ | ⅓ρ | ½ρ |
| ij | ⅓θ_ij ρ | −⅓θ_ij ρ | ½θ_ij ρ |

The Q_iQ_j part of θ_ij is a static gauge transformation of the spatial coordinates, which leaves h₀₀ alone. Dropping it gives h_ij ∝ δ_ij, the gauge of the Conventions. Dividing by Einstein's ½:

$$\Phi(Q)=-\frac{4\pi GM}{Q^2}\Big[\frac{4/3}{D_2}-\frac{1/3}{D_0}\Big],\qquad \Psi(Q)=-\frac{4\pi GM}{Q^2}\Big[\frac{2/3}{D_2}+\frac{1/3}{D_0}\Big].$$

The first is `kerr.md`'s. Both brackets are 1 when D₂ = D₀ = 1, so γ = 1 in Einstein's theory. The spin-2 part of the correction is traceless (−⅔ + 2 × ⅓ = 0), as it must be for a Weyl² term.

**Step 3: to position space.** Expanding, 1/D₂ = 1 + a q ln(1/q) and 1/D₀ = 1 − b q ln(1/q), with a = N₂/(10(N₁ − g)) and b = S/(2(N₁ − g)). Each correction is −cℓ² ln Q², and the transform of ln Q² is −1/(2πr³) (`kerr.md`, step 3, checked numerically there), against 1/(4πr) for 1/Q². So a weight c gives a relative correction 2cℓ²/r²:

- Φ: c = (4/3)a + (1/3)b, giving (N₂/45 + S/36) G/(πr²), as in `kerr.md`.
- Ψ: c = (2/3)a − (1/3)b, giving (N₂/90 − S/36) G/(πr²).

**Step 4: against the literature.** For one massless minimal scalar (N₂ = 1, S = 1): Φ gets +1/(20π) and Ψ gets −1/(60π). Park & Woodard solve the effective field equations for that case and find h₀₀ = (2GM/r)(1 + G/(20πr²)) and h_ij = (2GM/r)(1 − G/(20πr²)) r̂_i r̂_j [1, Eqs. 55, 56], "up to a linearized gauge transformation" [1, before Eq. 4]. Their gauge has h_ij ∝ r̂_i r̂_j. The shift x_i → x_i + r u(r) r̂_i removes that in favour of δ_ij when u′ = B/(2r), B the coefficient of r̂_i r̂_j, and leaves h_ij = −2u δ_ij. For B = 2GM/r this gives 2GM/r; for B = −2GMk/r³ it gives −(2GM/r) k/(3r²). With k = G/(20π) that is −G/(60πr²): the same Ψ. So the weights of step 2 are confirmed by an independent calculation, for the case with both kernels present.

**Step 5: which fields count.** A species of mass m stops contributing beyond r ≈ 1/(2m) (`kerr.md`, step 5; half decoupled at mr = 0.37 to 0.87, by spin: `development/decoupling.md`, Result 1). At the Sun's radius that is m = 1.4 × 10⁻¹⁶ eV: the photon, and the hidden scalars if they are lighter, which the framework does not say.

**Step 6: what is measured.** Light follows Φ + Ψ ∝ 2/D₂: the spin-0 part cancels, because light's stress tensor is traceless. A time-delay measurement compares that with the mass found from orbits, which follow Φ, so the conditional S term enters γ only through Φ. The Cassini signal integrates along a path with closest approach near 1.6 solar radii (from memory); the size is that of the limb value, with an order-one factor not computed.

```check
from fractions import Fraction as F
from math import pi
w2 = {"00": F(2, 3), "ij": F(1, 3)}; w0 = {"00": F(1, 3), "ij": F(-1, 3)}
gr = {k: w2[k] - w0[k] / 2 for k in w2}
assert gr == {"00": F(1, 2), "ij": F(1, 2)}                      # Einstein: gamma = 1
phi2, phi0 = w2["00"] / gr["00"], -w0["00"] / 2 / gr["00"]
psi2, psi0 = w2["ij"] / gr["ij"], -w0["ij"] / 2 / gr["ij"]
assert (phi2, phi0, psi2, psi0) == (F(4, 3), F(-1, 3), F(2, 3), F(1, 3))
assert -w2["00"] + 3 * w2["ij"] - w2["ij"] == 0                  # spin-2 part traceless (theta_ii = 2)
# relative correction 2 c l^2/r^2, l^2/(N1-g) = G/(12 pi); a = N2/10, b = S/2 per (N1-g)
coef = lambda x2, x0, N2, S: 2 * (x2 * F(N2, 10) - x0 * F(S, 2)) / 12
cphi = lambda N2, S: coef(phi2, phi0, N2, S); cpsi = lambda N2, S: coef(psi2, psi0, N2, S)
assert cphi(1, 0) == F(1, 45) and cphi(0, 1) == F(1, 36)          # kerr.md
assert cpsi(1, 0) == F(1, 90) and cpsi(0, 1) == F(-1, 36)
assert cphi(1, 1) == F(1, 20) and cpsi(1, 1) == F(-1, 60)         # Park & Woodard, one minimal scalar
assert F(1, 3) * F(1, 20) == F(1, 60)                             # their Eq. 56 moved to the delta_ij gauge
dg = lambda N2, S: cpsi(N2, S) - cphi(N2, S)
assert dg(7, 5) == -(F(7, 90) + F(5, 18)) and dg(1, 1) == F(-1, 15)
# Stelle's massive-mode potentials carry the same weights: Phi 1 + e0/3 - 4 e2/3, Psi 1 - e0/3 - 2 e2/3
assert (1 - phi2 - phi0, 1 - psi2 - psi0) == (0, 0) and (-phi0, -psi0) == (F(1, 3), F(-1, 3))
S_xi = 4 * (1 + 6 * 2.15) ** 2
assert abs(S_xi - 772.84) < 0.01
for N2, S, full, spin2 in ((362, 74, -2.59, -1.28), (292, S_xi, -14.7, -1.03), (12, 0, -0.042, -0.042), (82, 70, -1.53, -0.29)):
    assert abs(-(N2 / 90 + S / 18) / pi - full) < 0.006 * abs(full) + 0.0005
    assert abs(-(N2 / 90) / pi - spin2) < 0.006 * abs(spin2) + 0.0005
lp, R, hbarc = 1.616255e-35, 6.957e8, 1.973269804e-7              # m, m, eV m
x = (lp / R) ** 2
assert abs(x / 5.40e-88 - 1) < 0.01 and abs(hbarc / (2 * R) / 1.4e-16 - 1) < 0.02
assert 2e-89 < 0.0424 * x < 3e-89 and 8e-88 < 1.528 * x < 9e-88
assert 1.528 * x / 2.3e-5 < 1e-82                                 # against Cassini's uncertainty
```

## What it changes

- **`scorecard/gr-limit.md`: partial, unchanged.** "Not derived: γ" can become "γ derived at first order in the mass with matter loops: 1 − (N₂/90 + S/18)(l_P/r)²/π, the S term conditional". The route up also needs β, orbital decay and the classical-space-time demonstration. The route down, "a value of γ outside the Cassini bound", is closed at this order by 82 orders of magnitude.
- **`development/kerr.md`** lists "the h_ij potential" as not done; this is it, at the same order.
- The two contents differ by a factor 5.7 in the coefficient if every field were massless, and not at all at the Sun, where neither's extra ingredient is light unless the hidden scalars are.
- No kill condition fires.

## What was tried and not done

- **β.** It is second order in the mass and needs the cubic vertices of the induced action. Not attempted.
- **The metric's own loop.** In general relativity it adds terms of the same form and order (`kerr.md` quotes +41/(10π) for Φ); its Ψ part under the unimodular rule is not derived, so the coefficients above are the matter part only.
- **The spin-0 response at fixed volume** (Result 3).
- The path-integrated time delay (step 6); non-zero masses beyond the cut-off rule of step 5; time-dependent sources, for which [1] gives the equation.
- [1] is for the minimal scalar only; it says conformal scalars, fermions and vectors were done earlier in its refs. 5 and 6, which I did not open. The N₂ weights for those species rest on `kerr.md` and the projector argument.

## Review notes (coordinator, on filing)

The check block passes the project checker. A second route for the step-2 weights: Stelle's linearised potentials for quadratic gravity with massive spin-2 and spin-0 modes (from memory, not opened) are Φ ∝ 1 + ⅓e^{−m₀r} − ⁴⁄₃e^{−m₂r} and Ψ ∝ 1 − ⅓e^{−m₀r} − ⅔e^{−m₂r}: the same weights 4/3, −1/3 and 2/3, +1/3, now asserted in the block. With superradiance (`development/superradiance.md`) the hidden scalars cannot sit between 3.8 × 10⁻¹⁴ and 2 × 10⁻¹¹ eV, so at the Sun (cut at 1.4 × 10⁻¹⁶ eV) the last row needs them below that mass; either row gives γ − 1 far below Cassini.

(Task 3374, 6 December 2026; wording only, after `development/decoupling.md` and `development/collapse-exterior.md`.) Step 5 now cites `decoupling.md` for the 1/(2m) rule. The Sun is a matter source, so `collapse-exterior.md` leaves this file as it is. No number changed.

## Sources

1. Park & Woodard 2010, "Solving the Effective Field Equations for the Newtonian Potential", arXiv:1007.2662. **Opened** (ar5iv): abstract, Eqs. 3, 4, 51–56 and Sec. 4.
2. `proposals/zero-action-gravity/development/kerr.md` (steps 2, 3, 5), `attacks/codinhood-4.md`, `proposal.md` (revision 4), `scorecard/gr-limit.md`, `constraints/gr-limit.md` (the Cassini value; its source not reopened). Disclosure: I wrote the proposal, the attack, the cell and `kerr.md`.
