# zero-action-gravity: β, the other post-Newtonian parameters and orbital decay at leading order

- framework: zero-action-gravity, revision 4
- constraint cell: `gr-limit`
- author: codinhood, 5 December 2026

## Result

At leading order in ℓ²∂², rule 2's stationarity condition is the tracefree Einstein equations at fixed volume element (`development/vacuum-term.md`, Step 3). From that alone:

1. **β = 1 and γ = 1, and the other eight post-Newtonian parameters vanish.** With conserved matter the tracefree equations are Einstein's equations with a constant Λ, at every order in G, so the exterior of a body is Schwarzschild–de Sitter. Nothing in this step is a loop calculation: it is the classical equivalence, checked here on the exact solution.
2. **Size of what is dropped.** Λ: its share of Mercury's perihelion advance is 9 × 10⁻¹⁷ of general relativity's. The induced kernels: γ − 1 = −3.0 × 10⁻⁹² at 1 AU (`development/ppn-gamma.md`); β − 1 at that order is **not computed** (it needs the induced three-point vertex) and is expected to be of the same order.
3. **Orbital decay is the quadrupole formula's**, with G the Newtonian G. An emitted graviton is on shell, where the propagator's residue is exactly 1 (D₂(0) = 1); there is no light spin-0 gravitational mode and no hidden-scalar charge, so no monopole or dipole radiation. The corrections I can size: 1.1 × 10⁻⁸⁷ (the 1/r³ term in the binding potential, double pulsar); at most 1.3 × 10⁻⁸⁶ (the spin-2 kernel at the source's scale, PSR B1913+16; 1.2 × 10⁻⁹¹ at the wave's frequency); of order 10⁻⁹¹ (hidden scalars radiated in pairs; a dimensional estimate). The measurement is good to 1.3 × 10⁻⁴.

**`gr-limit` stays partial.** Two of the three items in its route to reproduces (β; orbital decay) are done at leading order; the third, that the metric integral is dominated by a classical space-time, is untouched, and the metric loop's part of γ and β is not computed.

## Conventions

- c = 1 in formulas. Parametrised metric in isotropic coordinates: g₀₀ = −1 + 2U − 2βU², g_ij = (1 + 2γU)δ_ij, U = GM/ρ.
- 1/G = (N₁ − g)/(12πℓ²); content: Standard Model, three right-handed neutrinos, 70 minimal scalars (N₁ − g = 58, N₂ = 362, S = 74).
- Λ = 1.1 × 10⁻⁵² m⁻² (**from memory**; only its order matters). Mercury: a = 5.791 × 10¹⁰ m, e = 0.2056, GM_⊙/c² = 1476.6 m (**from memory**).
- The binding potential: V = −(Gm₁m₂/r)(1 + c(l_P/r)²), c = 3.21 (`development/kerr.md`, Result 1; the spin-0 part conditional, as there).

## Calculation

**Step 1: the equations.** At leading order Γ = (1/16πG)∫ω R + S_m, varied at fixed ω. The variation is tracefree:

$$R_{\mu\nu}-\tfrac14 g_{\mu\nu}R = 8\pi G\,(T_{\mu\nu}-\tfrac14 g_{\mu\nu}T).$$

S_m is invariant under all coordinate changes, so ∇^μT_μν = 0 on the matter equations. The Bianchi identity then gives ∂_μ(R + 8πGT) = 0, so R + 8πGT = 4Λ and

$$R_{\mu\nu}-\tfrac12 g_{\mu\nu}R+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}.$$

No expansion in the field was made. Any metric can be brought to √−g = ω by a coordinate change, so the condition removes no solution; it removes the trace equation, which the Bianchi identity restores up to Λ.

**Step 2: the exterior solution.** For ds² = −f dt² + dr²/f + r²dΩ² the mixed Ricci components are R^t_t = R^r_r = −f″/2 − f′/r and R^θ_θ = −f′/r + (1 − f)/r². With f = 1 − 2GM/r − Λr²/3 all equal Λ: the tracefree part vanishes for every M and Λ (check block, by finite differences). By Birkhoff's theorem with Λ this is the only spherical vacuum solution.

**Step 3: β and γ.** Schwarzschild in isotropic coordinates has g₀₀ = −((1 − U/2)/(1 + U/2))² = −1 + 2U − 2U² + …, and g_ij = (1 + U/2)⁴δ_ij = (1 + 2U + …)δ_ij. So β = γ = 1 (check block). The remaining parameters (preferred-location ξ; preferred-frame α₁, α₂, α₃; conservation ζ₁ … ζ₄) vanish because the equations are Einstein's: the fixed ω is a density, not a vector or a frame, and it drops out of Step 1's result.

**Step 4: the Λ term.** Per orbit the advance from Λ is πΛa³√(1 − e²)/(GM) (from memory of the standard result, not opened), against 6πGM/(a(1 − e²)). Their ratio is Λa⁴(1 − e²)^{3/2}/(6(GM)²) = 8.9 × 10⁻¹⁷ for Mercury. In the potential, Λr²/6 against GM/r at 1 AU is 4 × 10⁻²³.

**Step 5: the kernels.** `ppn-gamma.md` gives γ − 1 = −(N₂/90 + S/18)(l_P/r)²/π = −2.59 (l_P/r)², which is −3.0 × 10⁻⁹² at 1 AU and −2.0 × 10⁻⁹¹ at Mercury's mean distance. β at that order needs the O(h³) term of the induced action; not done. By dimensions it is a term U²(l_P/r)² in g₀₀, so β − 1 = c_β (l_P/r)² with c_β a number fixed by the content, of order N₂/90 like γ's.

**Step 6: orbital decay.**
- The wave equation for the helicity-2 field far from the source is general relativity's (Step 1), so the flux is the quadrupole formula's in terms of the source's motion.
- The amplitude to emit a real graviton is the residue of the induced propagator at Q² = 0. In `kernel_poles.py`'s variables the spin-2 factor is D₂(q) = 1 − (N₂/(10(N₁ − g))) q ln(1/q) + O(q), and D₂(0) = 1: G is defined as the long-distance value, so the residue has no correction to compute. `development/soft-factor.md` shows the soft coupling is universal.
- Off shell, at the wave's frequency, the kernel differs from 1 by (N₂/(10(N₁ − g))) q ln(1/q) = 0.624 q ln(1/q) with q = (ωℓ)²: 1.2 × 10⁻⁹¹ for PSR B1913+16 (ω = 4.5 × 10⁻⁴ rad/s, ℓ = 1.24 l_P). At the source's own scale, q = (ℓ/a)², it is 1.3 × 10⁻⁸⁶. Either bounds the kernel's effect on generation; the on-shell flux has none.
- The source's motion is changed by the 1/r³ term: by c(l_P/a)² = 2.2 × 10⁻⁸⁸ for PSR B1913+16 (a = 1.95 × 10⁹ m) and 1.1 × 10⁻⁸⁷ for the double pulsar (a = 8.8 × 10⁸ m). The separations are from Kepler's law with periods 27,907 s and 8,834.5 s and total masses 2.83 and 2.587 solar masses, **all four from memory**, not from the repository; an error of ten per cent in any of them changes nothing at this order.
- No spin-0 radiation: the gravitational spin-0 factor has no zero with |q| < 9 (`development/kernel-poles-g16.md`, Result 1), and the hidden scalars carry no charge a body could source (`development/hidden-scalar-couplings.md`, Step 2). They can be radiated in pairs through the metric. By dimensional analysis that is down on the graviton flux by N_s G ω² = 70 (l_P ω)² = 4 × 10⁻⁹¹ at the double pulsar's gravitational-wave frequency; the coefficient is not computed.
- Observed over predicted for the double pulsar is 0.999963 ± 0.000063 (`constraints/gr-limit.md`, its source [1]). That entry gives no period or mass for either pulsar, so none could be taken from it.

```check
from math import pi, sqrt, log
# Step 2: Schwarzschild-de Sitter solves the tracefree equations (finite differences)
def ricci(f, r, h=1e-3):
    f1 = (f(r + h) - f(r - h)) / (2 * h); f2 = (f(r + h) - 2 * f(r) + f(r - h)) / h ** 2
    return -f2 / 2 - f1 / r, -f1 / r + (1 - f(r)) / r ** 2
for M, L in [(1.0, 0.0), (0.7, 0.003), (2.0, -0.01)]:
    f = lambda r: 1 - 2 * M / r - L * r * r / 3
    for r in (5.0, 9.0, 14.0):
        a, b = ricci(f, r)
        assert abs(a - L) < 1e-6 and abs(b - L) < 1e-6          # R^mu_nu = Lambda delta: tracefree part zero
g = lambda r: 1 - 2 / r - 0.01 / r ** 2                          # a metric that is not a solution fails
a, b = ricci(g, 5.0); assert abs(a - b) > 1e-5
# Step 3: beta and gamma from the isotropic form
for U in (1e-2, 1e-3):
    g00 = -((1 - U / 2) / (1 + U / 2)) ** 2
    beta = (g00 + 1 - 2 * U) / (-2 * U * U)
    gamma = ((1 + U / 2) ** 4 - 1) / (2 * U)
    assert abs(beta - 1) < 2 * U and abs(gamma - 1) < 2 * U
# Step 4
Lam, GMs, AU = 1.1e-52, 1476.6, 1.496e11                         # m^-2, m, m
a_m, e_m = 5.791e10, 0.2056
ratio = Lam * a_m ** 4 * (1 - e_m ** 2) ** 1.5 / (6 * GMs ** 2)
assert abs(ratio / 8.9e-17 - 1) < 0.01
assert abs((Lam * AU ** 2 / 6) / (GMs / AU) / 4.2e-23 - 1) < 0.05
# Step 5
lP = 1.616255e-35
cg = (362 / 90 + 74 / 18) / pi
assert abs(cg - 2.59) < 0.01 and abs(cg * (lP / AU) ** 2 / 3.0e-92 - 1) < 0.02
assert abs(cg * (lP / a_m) ** 2 / 2.0e-91 - 1) < 0.02
# Step 6: separations from Kepler's law, then the sizes
GMsun = 1.32712e20                                               # m^3 s^-2
sep = lambda Mtot, Pb: (GMsun * Mtot * Pb ** 2 / (4 * pi ** 2)) ** (1 / 3)
a1, a2 = sep(2.83, 27907.0), sep(2.587, 8834.5)
assert abs(a1 / 1.95e9 - 1) < 0.01 and abs(a2 / 8.8e8 - 1) < 0.01
assert abs(3.21 * (lP / a1) ** 2 / 2.2e-88 - 1) < 0.03 and abs(3.21 * (lP / a2) ** 2 / 1.1e-87 - 1) < 0.03
ell = lP * sqrt(58 / (12 * pi)); k2 = 362 / (10 * 58)
assert abs(ell / lP - 1.24) < 0.005 and abs(k2 - 0.624) < 1e-3
wHT = 2 * 2 * pi / 27907.0
q1, q2 = (wHT * ell / 2.998e8) ** 2, (ell / a1) ** 2
assert abs(wHT / 4.5e-4 - 1) < 0.01
assert abs(k2 * q1 * log(1 / q1) / 1.2e-91 - 1) < 0.03 and abs(k2 * q2 * log(1 / q2) / 1.3e-86 - 1) < 0.03
w = 2 * 2 * pi / 8834.5                                          # gravitational-wave angular frequency
assert abs(70 * (lP * w / 2.998e8) ** 2 / 4.1e-91 - 1) < 0.03
```

## What it changes

- **`scorecard/gr-limit.md`: partial, unchanged.** "Not derived. β, orbital decay." can read: "β = 1 and the quadrupole formula hold at leading order (`development/weak-field-classical.md`); the kernels' and the metric loop's corrections to β are not computed." Its route to reproduces keeps: the metric loop's part of γ and β, and the classical-space-time demonstration.
- **`scorecard/graviton-mass.md`**: its "no quadrupole formula" item is met at leading order.
- **`requirements.md`**: no row moves. Row 2 (the low-energy limit) already reads partly; this fills its weak-field half at the classical level.
- No kill condition fires. Nothing here distinguishes the framework from general relativity at any accessible accuracy; the first differences are at 10⁻⁸⁶.

## What was tried and not done

- Not computed: β − 1 from the kernels; the pair-emission coefficient; the metric loop's corrections (as for γ).
- **Assumed:** the leading term of Γ is ∫ωR with the induced G; the metric integral is dominated by a classical space-time, its stationary point (rule 3; the cell's third item); all matter couples to the one metric (assumption 5).
- The masses and periods of the two pulsars, Mercury's elements, Λ and the perihelion formula for Λ are from memory; no paper was opened. The measured ratio is quoted from the library entry.
- The project checker was not run; the block runs in my own script.

## Review notes

1. (Coordinator, 5 December 2026.) Filed with one correction: "What it changes" named requirement row 5 as recovering general relativity; the weak-field row is row 2, and the text now says so. The from-memory numbers were checked against standard values (Λ perihelion term πΛa³√(1 − e²)/(GM) per orbit; PSR B1913+16 P_b = 27,907 s, M = 2.83 M_⊙; double pulsar P_b = 8,834.5 s, M = 2.587 M_⊙) and agree. Check block passes the project checker.

2. (Coordinator, 5 December 2026; independent audit.) Mercury's Λ ratio recomputes to 8.9 × 10⁻¹⁷, not 8.6 × 10⁻¹⁷ (Result 2's "9 × 10⁻¹⁷" was right); "What it changes" now says 10⁻⁸⁶, the file's own largest correction. The coefficients 2.59, 3.21 and 0.624 count all content as massless; at 1 AU or at a pulsar's separation only the photon and any light hidden scalars count (`ppn-gamma.md`), so the corrections of Steps 5 and 6 are upper sizes, not values: at 1 AU, γ − 1 lies between −4.9 × 10⁻⁹⁴ (photon only) and −1.8 × 10⁻⁹² (photon and 70 light scalars). No conclusion changes.

## Sources

`proposals/zero-action-gravity/proposal.md` (revision 4: rule 2), `development/vacuum-term.md` (Step 3), `development/ppn-gamma.md` (Result), `development/kerr.md` (Result 1), `development/kernel-poles-g16.md` (Result 1), `development/hidden-scalar-couplings.md` (Step 2), `development/soft-factor.md`, `kernel_poles.py`, `scorecard/gr-limit.md`, `constraints/gr-limit.md`. Disclosure: I wrote the proposal, the cell, and `ppn-gamma.md`, `kerr.md`, `kernel-poles-g16.md` and `hidden-scalar-couplings.md`.
