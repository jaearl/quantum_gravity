# The exterior field of a mass and the size of the ringdown shift, for zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3134

## Result

1. **The exterior of a star is not Schwarzschild, already at first order in the mass.** (For an eternal hole see review note 1.) Local curvature-squared terms leave the exterior of a mass untouched; the logarithm in the induced kernel does not. For massless matter the static potential outside a mass M becomes

$$
\Phi(r) = -\frac{GM}{r}\left[1 + \left(\frac{N_2}{45} + \frac{N_s(1-6\xi)^2}{36}\right)\frac{G}{\pi r^2}\right],\qquad G = \frac{12\pi\ell^2}{N_1 - g}
$$

The first term is the spin-2 (Weyl) kernel, derived from the proposal's D₂. The second is the spin-0 (R²) kernel, and holds only **if** the scalar mode propagates as in f(R) gravity (attack 4's assumption; not derived under the unimodular rule).

2. **Size, outside a star.** For the Standard Model with three right-handed neutrinos and 70 minimal scalars at g = 16, all taken massless: δΦ/Φ = 3.21 (ℓ_P/r)² = 2.09 (ℓ/r)². At r = 191.96 km from a star of 65 solar masses (the horizon radius r_s of a hole of that mass) that is 2.3 × 10⁻⁸⁰; at 1.5 r_s, 1.0 × 10⁻⁸⁰. An old hole has no such tail (`development/collapse-exterior.md`, Result 4).

3. **With real masses it is smaller (again outside a star).** A species of mass m stops contributing beyond r ≈ 1/(2m) (half decoupled at mr = 0.37 to 0.87, by spin: `development/decoupling.md`, Result 1). At r_s that is m ≈ 5 × 10⁻¹³ eV, so of the known fields only the photon counts: coefficient 0.085 (ℓ_P/r)², or 1.20 with 70 massless hidden scalars. Range at that radius: 6 × 10⁻⁸² to 2.3 × 10⁻⁸⁰.

4. **The 220 mode: estimated, not computed.** δω/ω = κ N₂ᴸ (ℓ_P/GM)²/(120π), that is 9 × 10⁻⁸² κ to 6 × 10⁻⁸¹ κ for a 65 solar-mass hole, with κ an order-one number not derived (`development/ringdown-220.md`, Result 4). The measured bound is 0.02 ± 0.02. An inner reflecting surface (`proposals/kerr-surface-return`) would instead change the late signal at order one after 0.28 s; the induced kernels do nothing of that kind.

## Conventions

- ħ = c = 1; Euclidean momentum Q; q = Q²ℓ². ℓ_P² = G.
- N₁ = N_s(1 − 6ξ) + N_w − 4N_v, N₂ = N_s + 3N_w + 12N_v (proposal). g is the metric loop's share of 1/G (16, attack 5).
- Proposal's spin-2 factor: D₂ = 1 − (N₂GQ²/120π) L(q), L = ln(1/q) + κ̄ + O(q).
- Attack 4's spin-0 factor: D₀ = 1 − 96πGβQ², with β the R² kernel; its logarithm is β = −N_s(ξ − 1/6)² ln(1/q)/(64π²) (only non-conformal scalars have one).
- Matter loops only, flat background, one loop; the metric's own kernels are not in D₂ or D₀ (as attack 4 notes).

## Calculation

**Step 1: the exchange.** Between conserved sources the tree-level exchange splits into a spin-2 and a spin-0 part:

$$
T_{\mu\nu}T'^{\mu\nu} - \tfrac12 TT' = \left(T_{\mu\nu}T'^{\mu\nu} - \tfrac13 TT'\right) - \tfrac16 TT'
$$

For two static masses both T·T' and TT' equal Mm, so the parts weigh 2/3 and −1/6, that is 4/3 and −1/3 of the Newtonian result. Dressing each with its factor:

$$
V(Q) = -\frac{4\pi GMm}{Q^2}\left[\frac{4}{3D_2(Q^2)} - \frac{1}{3D_0(Q^2)}\right]
$$

**Step 2: local terms do nothing outside.** At small Q, 1/D₂ = 1 + (N₂G/120π)Q²(ln(1/q) + κ̄). The κ̄ term, and any polynomial in Q², multiplies 1/Q² into a polynomial: its transform is δ³(x) and derivatives, zero for r > 0. This is the weak-field form of the textbook statement that Ricci-flat metrics solve local quadratic gravity (Bach tensor and the R² terms vanish; not opened).

**Step 3: the logarithm does not.** For r > 0,

$$
\int\!\frac{d^3Q}{(2\pi)^3}\,e^{iQ\cdot x}\,\ln Q^2 = -\frac{1}{2\pi r^3}
$$

(checked below from the regulated radial integral). So ln(1/q) gives +1/(2πr³): a tail outside the source. Hence

$$
\frac{\delta V_2}{V} = \frac{8}{3}\cdot\frac{N_2}{120\pi}\cdot\frac{G}{r^2} = \frac{N_2 G}{45\pi r^2},\qquad \frac{\delta V_0}{V} = \frac{N_s(\xi-\tfrac16)^2 G}{\pi r^2}
$$

The argument that fails is "∇^ρ C_{μρνσ} = 0 on a Ricci-flat metric, so the Weyl term's equation vanishes": ln(−□) is singular at □ → 0 and does not commute with the divergence up to small terms. In the weak field its kernel reaches the source, where R_μν ≠ 0.

**Step 4: known results reproduced.**
- Spin-2 part: N₂/(45π) with N₂ = N₀ + 3N_½ + 12N₁ is [1, Eq. 5], stated there for conformal scalars.
- One minimal scalar: 1/45 + 1/36 = 1/20, which is [1, Eq. 55], h₀₀ = (2GM/r)(1 + G/(20πr²)).
- General minimal content: (9/4)N₀ + 3N_½ + 12N₁ over 45π, which is [2, Eq. I.1].

**Step 5: massive species.** A field of mass m contributes a cut starting at Q² = −4m², so its tail carries e^{−qr} with q ≥ 2m [2, Eq. V.38, for the Higgs]. Beyond r ≈ 1/(2m) its logarithm is frozen at ln(1/(m²ℓ²)), a local term (step 2); `development/decoupling.md` derives the factor F(mr) from the massive form factors. The proposal's kernels are massless; this step is an addition.

**Step 6: the mode.** Assumed, not derived: the fractional shift of a quasinormal frequency is of the order of the fractional change of the exterior metric at the light ring, r = 1.5 r_s. A derivation needs the strong-field solution and the perturbation equation with the non-local kernel, including the terms cubic in curvature, which the proposal does not have.

```check
import math, cmath
# Step 3: Fourier transform of ln Q^2 in three dimensions, regulated by exp(-eps Q)
r, eps = 1.7, 1e-9
z = complex(eps, -r)                                   # int_0^inf Q^s exp(-zQ) dQ = Gamma(s+1)/z^(s+1)
dgam2 = 1 - 0.5772156649015329                         # Gamma'(2)
I = ((dgam2 - cmath.log(z)) / z**2).imag               # int_0^inf Q sin(Qr) ln Q exp(-eps Q) dQ
ft = 2 * I / (2 * math.pi**2 * r)                      # transform of ln Q^2
assert abs(ft / (-1 / (2 * math.pi * r**3)) - 1) < 1e-6
# Step 1: weights
assert abs((2/3) / (1/2) - 4/3) < 1e-12 and abs((-1/6) / (1/2) + 1/3) < 1e-12
# Step 3: coefficients of G/(pi r^2); 4 pi G * c * G / (2 pi r^3) = 2 c G^2 / r^3
c2 = lambda N2: 2 * (4/3) * N2 / 120                   # spin 2
c0 = lambda Ns, xi: 2 * (1/3) * (96 * math.pi) * Ns * (xi - 1/6)**2 / (64 * math.pi**2) * math.pi
assert abs(c2(1) - 1/45) < 1e-12 and abs(c0(1, 0) - 1/36) < 1e-12
# Step 4: published cases
assert abs(c2(1) + c0(1, 0) - 1/20) < 1e-12            # Park & Woodard Eq. 55
assert abs(c2(1) + c0(1, 0) - (9/4) / 45) < 1e-12      # Burns & Pilaftsis Eq. I.1, scalar weight
assert abs(c2(3) - 3/45) < 1e-12 and abs(c2(12) - 12/45) < 1e-12
# Result 2: SM + 3 nu_R + 70 minimal scalars, g = 16
Ns, Nw, Nv, g = 74, 48, 12, 16
N1, N2 = Ns + Nw - 4 * Nv, Ns + 3 * Nw + 12 * Nv
assert (N1, N2, N1 - g) == (74, 362, 58)
cP = (c2(N2) + c0(Ns, 0)) / math.pi                    # in units of (l_P / r)^2
cl = cP * 12 * math.pi / (N1 - g)                      # in units of (l / r)^2
assert abs(cP - 3.215) < 1e-3 and abs(cl - 2.090) < 1e-3
lP, rs = 1.616255e-35, 2 * 1476.625 * 65
assert abs(rs - 191961.25) < 0.01
x = (lP / rs)**2
assert abs(cP * x / 2.279e-80 - 1) < 1e-3 and abs(cP * x / 1.5**2 / 1.013e-80 - 1) < 1e-3
assert abs(math.sqrt((N1 - g) / (12 * math.pi)) - 1.2404) < 1e-4      # l / l_P
# Result 3: what is massless at r_s
hbarc = 1.973270e-7                                    # eV m
assert abs(hbarc / (2 * rs) / 5.14e-13 - 1) < 1e-2     # eV
c_photon = c2(12) / math.pi
c_hidden = (c2(12 + 70) + c0(70, 0)) / math.pi
assert abs(c_photon - 0.0849) < 1e-4 and abs(c_hidden - 1.199) < 1e-3
assert abs(c_photon * x / 6.02e-82 - 1) < 1e-2
```

## What it changes

- The proposal says nothing about black holes ("The rest: not yet checked"). It can now say: "Outside a mass the induced kernels add a 1/r³ tail to the potential, (N₂/45 + N_s(1 − 6ξ)²/36) G/(πr²) for massless content, the second term if the scalar mode propagates. An eternal hole is uncorrected through quadratic order (`development/ringdown-220.md`)."
- Prediction 3 ("no free curvature-squared parameter … unmeasurably small") is confirmed for this observable: κ̄ drops out of the exterior altogether.
- **Scorecard.** `scorecard/kerr-ringdown.md` is not-addressed. This file supplies what "consistent" asks for: an ingredient in the repository (the exterior correction at first order in M) and no conflict with δf = 0.02 ± 0.02. It does not reach "partial": no mode frequency is derived, and `constraints/kerr-ringdown.md` calls predictions without a computed spectrum vacuous. Whether an estimate 78 orders below the bound suffices for "consistent" is the coordinator's call. Horizon area in mergers stays unaddressed.
- The result is the standard matter-loop correction with the framework's content and its G(ℓ). It does not distinguish the framework from general relativity with the same fields.

## Review notes

1. (Task 3338, after `development/ringdown-220.md`.) Results 1 to 3 treat the source at first order in the mass, so they describe the field outside a star. They were read, in Result 4 and in the scorecard cell, as the correction to a black hole. Calmet & El-Menoufi 2017 (arXiv:1704.00261, Sec. 3; opened for `ringdown-220.md`) show an eternal Schwarzschild hole stays an exact solution through quadratic order in curvature, ln □ terms included, so the hole's modes first shift at cubic order. Result 4's range was δΦ/Φ at the light ring, 10⁻⁸² to 10⁻⁸⁰; it is now the scaling of `ringdown-220.md`, whose top value counts only the photon and light hidden scalars (N₂ᴸ = 82), not every field as massless. Steps 1 to 6 and both check blocks are unchanged; step 6's order-of-magnitude argument is superseded by that file.
2. (Task 3374, 6 December 2026; wording only, after `development/decoupling.md` and `development/collapse-exterior.md`.) Result 2 named "the horizon of a 65 solar-mass hole"; it now names the same radius outside a star, since `collapse-exterior.md` (Result 4) finds that an old hole keeps no 1/r³ tail. Result 3 and Step 5 cite `decoupling.md` for the 1/(2m) rule, which that file confirms to a factor 1.7 in distance. Review note 1 (task 3338) had already labelled Results 2 and 3 "outside a star" and replaced Result 4; that is not repeated. No number changed.

## What was tried and not done

- Done: the three published cases of step 4; the transform of step 3 by a regulated integral.
- Not done: the strong-field solution; the spin-dependent (Kerr) part of the correction; the h_ij potential; the metric's own loop (in general relativity, +41/(10π) G/r² [2, Eq. I.1]); the spin-0 sector under the unimodular rule; the perturbation equation and its order-one factor; time-dependent (retarded) effects in a collapse.

## Sources

1. Park & Woodard 2010, "Solving the Effective Field Equations for the Newtonian Potential", arXiv:1007.2662, Eqs. 5, 55. **Opened** in part (ar5iv; introduction and Eqs. 53–56).
2. Burns & Pilaftsis 2015, "Matter Quantum Corrections to the Graviton Self-Energy and the Newtonian Potential", arXiv:1412.6021, Eqs. I.1, V.38. **Opened** in part (ar5iv; those equations and their surrounding text).
3. `proposals/zero-action-gravity/proposal.md` (revision 3), "The propagator", prediction 3; `attacks/codinhood-4.md`, Sec. 4; `attacks/codinhood-5.md`, Sec. 1; `scorecard/kerr-ringdown.md`; `constraints/kerr-ringdown.md`.

Disclosure: I wrote the seven attacks and the scorecard cell.
