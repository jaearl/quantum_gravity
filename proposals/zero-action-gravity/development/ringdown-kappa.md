# zero-action-gravity: why κ, the 220 shift's coefficient, cannot be taken from the cubic form factors

- framework: zero-action-gravity, revision 4
- requirement: 3; constraint cell: `kerr-ringdown`
- author: codinhood, 6 December 2026 (task 3337)

## Result

**κ is not computed, and the task's route (cubic form factors, then a perturbation equation) does not lead to it.** Three things block it, in order.

1. **The cubic form factors exist but are defined only with sources.** Barvinsky, Gusev, Vilkovisky and Zhytnikov give the one-loop action to third order as 29 non-local structures with form factors Γ_i(□₁, □₂, □₃) [1, Eq. 2.32 and the text after it; 2]. Their basis has no Riemann tensor: it is eliminated in favour of the Ricci tensor through the Green function 1/□ with zero boundary conditions at infinity [1, Eq. 2.3], on a Euclidean asymptotically flat manifold [1; 2, introduction]. A Ricci-flat hole has every field strength of that basis equal to zero, so the expansion returns nothing for it at any order. It applies to a hole only as the end state of a collapsing source.
2. **For massless fields the cubic order is not the leading one: every order from the third up contributes at (l_P/GM)².** With no mass in the loop the n-th order term carries n − 2 inverse powers of □, so on a geometry with the single scale GM all orders are the same size; the expansion parameter for a source of radius R is GM/R, which is ½ at a horizon and ⅓ at the light ring. `development/ringdown-220.md` said the modes "first shift at cubic order"; the scaling it gave stands, but **κ is a sum over all orders, not a cubic coefficient**.
3. **The non-perturbative route needs a quantity nobody has computed.** Summed to all orders, the effect is the semiclassical equation G_ab = 8πG⟨T_ab⟩ [3, Eq. 1]. Then κ = κ_static + κ_response: the shift from the static change of the background, and the shift from the change of ⟨T_ab⟩ induced by the gravitational wave itself. The first is within reach of published numerics for a scalar in the Hartle–Hawking state [3]; the second, the linear response of the renormalised stress tensor on Schwarzschild, I did not find anywhere.

What can be said:

| Item | Value | Status |
|---|---|---|
| scaling | δω/ω = (l_P/GM)² Σ_species n_s k_s | derived (dimensional, one loop, fields lighter than 1/GM) |
| factorisation Σ n_s k_s = κ N₂ᴸ/(120π) | a normalisation only | N₂ weights are those of the quadratic term; nothing fixes the ratios k_s beyond it |
| static part, one conformal scalar, Hartle–Hawking state | 8πG ρ r² at the light ring = 7 × 10⁻⁴ (l_P/GM)², that is κ_static ≈ 0.3 in the units of `ringdown-220.md` | estimate, order of magnitude (0.02 to 0.7, Step 5); Page's formula as reprinted in [7, 8] |
| response part | not available | blocking |
| photon | not available | blocking (no opened source for a vector's stress tensor) |
| local Riemann³ term (heavy fields, counterterm) | (l_P/GM)⁴: metric and test-field modes published [4, Eqs. 14–16; 5] | a different, smaller effect |

**Gauge independence.** With matter loops only there is no graviton gauge to choose, and a mode frequency is coordinate independent. The ambiguity is the quantum state instead: Hartle–Hawking (a hole in a heat bath; its back-reaction grows without bound at large r and has to be cut off [3]) or Unruh (a hole formed by collapse, which is the physical one and is not static).

**Verdicts: `kerr-ringdown` stays consistent; requirement 3 stays partly.** κ of order one remains an assumption, now with one rough number behind it.

## Conventions

- ħ = c = 1, l_P² = G. Hole of mass M; light ring at r = 3GM. T_H = 1/(8πGM).
- Unit of `ringdown-220.md`: δω/ω = κ N₂ᴸ (l_P/GM)²/(120π); a real scalar has N₂ = 1, so its unit is (l_P/GM)²/(120π) = 2.65 × 10⁻³ (l_P/GM)².

## Calculation

**Step 1: what the third-order action is.** For the operator □ − P̂ + R/6 on any bundle, [1] expands the action in the field strengths ℜ = (R_μν, the commutator curvature, P̂) [1, Eq. 2.4]. Scalars, Weyl fermions and vectors are cases of it. The explicit third-order form factors "take pages and are manageable only in the format of the computer algebra program Mathematica" and are not printed in [1]; [2] is the full report (opened at its introduction only).

**Step 2: why a Ricci-flat hole is outside it.** Eq. 2.3 of [1] writes the Riemann tensor as 1/□ acting on second derivatives of the Ricci tensor, plus higher orders, with the Green function vanishing at infinity. On an asymptotically flat Euclidean manifold of trivial topology that is an identity. The Euclidean hole has a different topology and R_μν = 0 with Riemann ≠ 0, so the identity fails there: the hole is not a configuration the expansion describes. This is the same fact as the non-local Gauss–Bonnet identity holding only up to O(R³) and boundary terms [4, Eq. 4], which is what makes the quadratic terms vanish on the hole (`ringdown-220.md`, Result 1).

**Step 3: counting orders for a collapsed source.** For a source of mass M and radius R the n-th order term of the one-loop action is, by dimensions, ħ times a function of GM/R that starts at (GM/R)ⁿ. The Einstein action of the same configuration is of order (GM)²/G times a function of GM/R. So each order corrects the exterior at relative size (l_P/GM)² × (GM/R)^{n−2} × (number). For a star GM/R ≪ 1 and the second order dominates: that is `development/kerr.md`'s 1/r³ tail. For a hole GM/R → ½ and nothing orders the series. [2] itself notes that the Hawking flux is contained in the third-order form factors, so the third order is where a hole's quantum effects begin, not where they end.

**Step 4: the semiclassical form.** The sum of all orders, varied with respect to the metric, is ⟨T_ab⟩ of the fields on the hole. [3] computes it for a scalar of any mass and coupling in the Hartle–Hawking state and solves the linearised back-reaction g_tt = Ψ²(1 − 2𝓜/r) with Ψ = 1 + ħρ(r), 𝓜 = M(1 + ħζ(r)) [3, Eq. 24], confirming York's earlier solution built on Page's approximation.

**Step 5: a rough κ_static.** Page's approximation for a conformal scalar in the Hartle–Hawking state (Page 1982, as reprinted in [7, Sec. 3] and [8, Eqs. 4–6]; the 1982 paper itself not opened): ⟨T^μ_ν⟩ = (π²/90) T_H⁴ {A(x)(δ^μ_ν − 4δ^μ_0δ^0_ν) + 24x⁶(3δ^μ_0δ^0_ν + δ^μ_1δ^1_ν)}, x = 2GM/r, A = [1 − (4 − 3x)²x⁶]/(1 − x)². At the light ring A = 5.84 and the energy density is ρ = 11.2 (π²/90) T_H⁴ = 3.1 × 10⁻⁶/(G⁴M⁴). The fractional change of the metric there is of order 8πGρr² = 7.0 × 10⁻⁴ (l_P/GM)², which is 0.26 of the scalar's unit. York's linearised solution with this source, as reprinted in [8, Eqs. 12–20], gives at the light ring a fractional change of the mass function of 6.3 × 10⁻⁵ (l_P/GM)² and a redshift term of 1.9 × 10⁻³ (l_P/GM)², up to a constant fixed by the box around the hole; the dimensional estimate lies between. So κ_static is of order 0.3 (0.02 to 0.7 from those two terms), with the sign and the exact factor needing the perturbed potential. (Source check 3784.)

**Step 6: what is missing for κ_response.** A wave h_ab of frequency ω ≈ 0.37/GM changes ⟨T_ab⟩ at first order in h. That change is non-local in time over ~GM, the wave's own period, so it is not a small or adiabatic effect and is of the same order as Step 5. It needs the retarded two-point function of the stress tensor on Schwarzschild. I found no computation of it. Without it κ has no value and no rigorous bound.

```check
from math import pi
unit = 1 / (120 * pi)                      # per real scalar, in (l_P/GM)^2
assert abs(unit - 2.65e-3) < 1e-5
Tinf = pi ** 2 / 90 / (8 * pi) ** 4        # (pi^2/90) T_H^4 in 1/(G^4 M^4)
assert abs(Tinf / 2.75e-7 - 1) < 0.01
x = 2 / 3                                  # light ring
A = (1 - (4 - 3 * x) ** 2 * x ** 6) / (1 - x) ** 2
assert abs(A - 5.84) < 0.01
rho = (3 * A - 72 * x ** 6) * Tinf         # energy density, Page's form
assert abs((3 * A - 72 * x ** 6) - 11.2) < 0.05 and abs(rho / 3.1e-6 - 1) < 0.02
dg = 8 * pi * rho * 9                      # 8 pi G rho r^2 at r = 3GM
assert abs(dg / 7.0e-4 - 1) < 0.02 and abs(dg / unit - 0.26) < 0.01
from math import log
w = 2 / 3                                  # York's solution at the light ring, K = 3840 pi
Kmu = (2 / 3 / w ** 3 + 2 / w ** 2 + 6 / w - 8 * log(w) - 10 * w - 6 * w ** 2 + 22 * w ** 3 - 44 / 3) / 2
Krho = (2 / 3 / w ** 2 + 4 / w - 8 * log(w) - 40 / 3 * w - 10 * w ** 2 - 28 / 3 * w ** 3 + 28) / 2
mass, red = Kmu / (3840 * pi), 2 * Krho / (3840 * pi)
assert abs(mass / 6.3e-5 - 1) < 0.01 and abs(red / 1.9e-3 - 1) < 0.02
assert abs(mass / unit - 0.02) < 0.005 and abs(red / unit - 0.7) < 0.02
for n, R in ((3, 3.0), (4, 3.0), (5, 3.0)):
    assert (1 / R) ** (n - 2) > 0.03       # orders 3 to 5 at the light ring: within a factor 30 of each other
lP, GM = 1.616255e-35, 1476.625 * 65
assert abs((lP / GM) ** 2 * dg / 2.0e-83 - 1) < 0.02   # one scalar, 65 solar masses
assert (lP / GM) ** 4 < 1e-158             # the local Riemann^3 effect, per unit coefficient
```

## What it changes

- **`scorecard/kerr-ringdown.md`: consistent, unchanged.** Its route to partial should read: the 220 shift from the one-loop stress tensor of the light fields on Schwarzschild, static part and linear response, in the Unruh state; not "the cubic form factors".
- **`requirements.md`, row 3: partly, unchanged.**
- **`development/ringdown-220.md`**: "the first effect comes from terms cubic in curvature" should be "from all orders from the third up, which are the same size on a hole"; N₂ᴸ in its formula is a normalisation, exact only if every species has the same k_s per unit of N₂, which nothing shows. Its numbers are unchanged as orders of magnitude. I wrote that file; this is a correction to my own statement.
- **Task 3338's cell text** (submission 844) names "the non-local form factors cubic in curvature" in its route to partial; the same rewording applies.
- No kill condition fires.

## What was tried and not done

- Not done: κ_response; the photon's and the Weyl fermion's stress tensors (Jensen & Ottewill and others computed them; not opened); the Unruh state; the sign of κ_static.
- Not opened: [2] beyond its introduction; the bodies of Page 1982 and York 1985 (their formulas are taken from the reprints [7, 8]). Step 5 is an estimate.
- Searched for the 220 shift from the semiclassical stress tensor of a neutral hole: found only test-field modes on corrected metrics [5] and charged cases (arXiv:0902.1487, 1006.3802, seen in results, not opened).
- The project checker was not run; the block runs in my own script.

## Sources

1. Barvinsky, Gusev, Vilkovisky & Zhytnikov 1994, "The one-loop effective action and trace anomaly in four dimensions", arXiv:hep-th/9404187. **Opened** (ar5iv): Sec. 2, Eqs. 2.3–2.5, 2.20–2.22, 2.32.
2. Barvinsky, Gusev, Zhytnikov & Vilkovisky 1993/2009, "Covariant perturbation theory (IV). Third order in the curvature", arXiv:0911.1168. **Opened** in part (ar5iv): introduction only.
3. Taylor, Breen & Ottewill 2022, "A mode-sum prescription for the renormalized stress energy tensor on black hole spacetimes", arXiv:2201.05174. **Opened** in part (ar5iv): Eq. 1, Eq. 24 and the back-reaction paragraph.
4. Calmet & Kuipers 2021, "Quantum gravitational corrections to the entropy of a Schwarzschild black hole", arXiv:2108.06824. **Opened** (ar5iv): Eqs. 2–4, 14–16.
5. Dubinsky 2024, "Quantum gravitational corrections to the Schwarzschild spacetime and quasinormal frequencies", arXiv:2405.13552. **Opened** in part (ar5iv): abstract, Tables I, II, VI (test fields of spin 0 and 1 only).
6. `proposals/zero-action-gravity/development/ringdown-220.md`, `development/kerr.md`, `scorecard/kerr-ringdown.md`, `requirements.md`. Disclosure: I wrote all four and the proposal.
7. Visser 1996, "Gravitational vacuum polarization I: Energy conditions in the Hartle–Hawking vacuum", arXiv:gr-qc/9604007, Sec. 3. **Opened** in part (source check 3784).
8. Hochberg, Kephart & York 1993, "Positivity of Entropy in the Semi-Classical Theory of Black Holes and Radiation", arXiv:gr-qc/9211009, Secs. II–III, Eqs. 2–20. **Opened** in part (source check 3784).
