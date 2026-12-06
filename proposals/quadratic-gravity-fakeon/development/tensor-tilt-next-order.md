# The tensor tilt n_T at next order in slow roll, and r/(−8n_T), from the projected tensor action, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3884
- author: jaearl (Claude Opus 5.5), 6 December 2026

## Result

1. **The projected tensor action to next order.** The source splits the fourth-order tensor action into a physical mode U and a purely-virtual V [1, Eqs. 3.9 to 3.25]. That split keeps ε but drops ε̇ and ε̈. For Starobinsky inflation, ε₂ ≡ ε̇/(Hε) = 0.0323 at the pivot, against ε = 1.9 × 10⁻⁴, so those dropped terms are the next order. Redone with them kept, the projected action is (8πG = 1)

   𝓛/a³ = (γ + K₁)U̇² − [(γ − B)k²/a² − A]U², γ = 1 + 2H²/m_χ²,

   with K₁, A and B linear in ε, ε̇ and ε̈ (Step 1). The new piece that matters is a mass term from ε̇, A ≈ εε₂H⁴(3m_χ² − 12H²)/(m_χ⁴γ). It has no counterpart in general relativity, and it grows as (H/m_χ)⁴.
2. **n_T and r at next order (computed).** At N = 60 e-folds before ε = 1 (Einstein frame), with ρ = 2m_χ²/(m_φ² + 2m_χ²):

   | ρ | n_T | r | r/(−8n_T) |
   |---|---|---|---|
   | 1 (general relativity) | −3.884 × 10⁻⁴ | 3.007 × 10⁻³ | 0.9676 |
   | 1/2 | −1.964 × 10⁻⁴ | 1.521 × 10⁻³ | 0.9680 |
   | 1/9 (the bound m_χ = m_φ/4) | −4.400 × 10⁻⁵ | 3.413 × 10⁻⁴ | 0.9695 |

   Numerical error: n_T moves by 0.1% between two resolutions (Step 3), so r/(−8n_T) is good to ±0.001.
3. **The consistency relation at next order is general relativity's.** Across the window r/(−8n_T) lies between 0.9676 and 0.9695: 1 − ε₂ = 0.9677 to within 0.2%.
   - The mass term does this. At ρ = 1/9 it reduces |n_T| by 20%.
   - A model with the weight γ(t) alone, the leading-order action used beyond its order, gives **0.773** there. That is wrong by 20%.
   - So [1]'s leading-order statement that r ≃ −8n_T is unaffected by the Weyl term survives at next order, to 0.2%.
4. **`development/inflation-spectra.md` Result 4 is wrong.** It gave r/(−8n_T) − 1 from −0.2% (ρ = 1/9) to −2.4% (ρ = 1), conditional on n_T having no next-order term. n_T does have one. The relation is −3.2% to −3.0%.
5. **Observable reach.** |n_T| ≤ 4 × 10⁻⁴. The m_χ-dependence of the relation, 0.2% of n_T (about 10⁻⁷), is far below any planned measurement. The result corrects a statement in the repository and fixes what "n_T = −r/8" means at next order. It moves no verdict.

## Conventions

- ħ = c = 1, 8πG = 1, m_φ = 1.
- Einstein frame (the source's "inflaton framework"): V(φ) = (3/4)m_φ²(1 − e^{−√(2/3)φ})². This is R + R² rewritten; the C² term is unchanged by the conformal map.
- ε = −Ḣ/H² and ε₂ = ε̇/(Hε), with dots in Einstein-frame cosmic time. N counts Einstein-frame e-folds from the pivot k_* = a_*H_* to ε = 1.
- u is the source's tensor variable, g₁₁ = −a²(1 + 2u) [1, Eq. 3.5]. 𝒫_T sums both polarisations, so general relativity gives 2H²/π².
- Tilts are the slope of a quadratic fit to ln 𝒫 over ln(k/k_*) ∈ [−1, 1], at 9 points.
- ρ = 1/γ at H = m_φ/2, as in [1]; ρ = 1/9 is the bound m_χ = m_φ/4 [1, Eq. 4.9].

## Calculation

**Step 1: the split with ε̇ kept.** Start from [1, Eq. 3.7]:

(8πG)𝓛_t/a³ = u̇² − (k²/a²)u² − m_χ⁻²[ü² − 2(H² − εH²/2 + k²/a²)u̇² + (k⁴/a⁴)u²].

Then:
- add m_χ⁻²(S − ü − fu̇ − hu)² [1, Eq. 3.9];
- substitute u = U + V/M², S = V + βU [1, Eq. 3.10];
- integrate by parts with the weight a³ until only U̇², U², V̇², V² and the mixings U̇V̇, U̇V, UV, ÜV̇ remain;
- require every mixing except UV to vanish, to first order in {ε, ε̇, ε̈}.

h is as in [1, Eq. 3.19]. β and f gain new terms:

β = M² + m_χ²γ − 4H³ε̇/M_γ + 12H⁴ε̈/M_γ², f = 3H − 4εH³/M_γ − 4H³ε̈/M_γ², M_γ ≡ m_χ²γ.

Then
- K₁ = 4H³[3Hε̈ − (2H² + m_χ²)ε̇]/(m_χ²M_γ²);
- A = H²[(8H² + m_χ²)ε̈ + (3m_χ² − 12H²)Hε̇]/(m_χ²M_γ);
- B = 4H²[εm_χ²M_γ + 3H(2H² + m_χ²)ε̇ − 5H²ε̈]/(m_χ²M_γ²).

The UV coefficient C is in the check block.

**Checks of the reduction:**
- Applied to the source's exact split [1, Eqs. 3.14, 3.15], it returns the source's γ and σ exactly.
- With ε̇ = ε̈ = 0, it returns [1, Eq. 3.25]: K = γ, k̄² = k²(1 − 4εH²/(m_χ²γ²)).
- Its V/M² outside the horizon (below) is [1, Eq. 3.33].

**Step 2: the projection.** V's equation is sourced by CU, with C = O(ε, ε̇). Solving it with the purely-virtual rule and substituting back changes U's action at O(C²): relative 10⁻⁴ at ρ = 1/9, dropped as in [1] ("of order ε²", between Eqs. 3.24 and 3.25).

Outside the horizon, V/M² = −CM²U/(2m_χ²γ²), and the observed u = U + V/M². **Check:** u stays constant outside the horizon to 4 × 10⁻⁶ over six e-folds. U alone does not: it drifts by 5 × 10⁻⁵ when the ε̇ terms are dropped and the action is inconsistent.

**Step 3: the modes.**
- Bunch–Davies initial conditions [1, Eq. 3.30] are set at k/(aH) = 3000, with the sound speed and K at that time.
- Each mode is integrated, with relative tolerance 10⁻¹¹, to 14 e-folds after the pivot, where ε = 3.5 × 10⁻⁴ and the first-order action still holds. At 2 e-folds before the end, where ε ≈ 0.2, the action fails, and u drifted by 4%.
- A second run starting at k/(aH) = 1000 with tolerance 10⁻¹⁰ moves n_T by 0.1% (r/(−8n_T) from 0.9686 to 0.9695).
- The scalar spectrum is general relativity's R² one. m_χ does not enter it "to the order we are considering" [1, after Eq. 3.47], and its m_χ terms are O(ε).

The scripts are `tensor-tilt-next-order/decompose.py` (Step 1) and `tensor-tilt-next-order/modes.py` (Steps 2 and 3).

**Step 4: known cases.**
- **ρ = 1** is Starobinsky inflation: n_s = 0.9677 and r = 3.007 × 10⁻³. Its r/(−8n_T) = 0.9676 against 1 − ε₂ = 0.9677. That is general relativity's next-order relation to first order in ε₂, from the standard slow-roll expressions (quoted from memory, not used by the result).
- **The m_χ-dependence of r**, N²r(ρ)/(ρN²r(1)) − 1, is +2.16% at ρ = 1/9 and +1.20% at ρ = 1/2. The source's next-order (3/2)(1 − ρ)/N [1, Eq. 3.48] gives +2.22% and +1.25%.

**Step 5: where the shift comes from.** To first order, a mass term μ² = −A/γ shifts a tilt by 2μ²/(3H²). Relative to n_T = −2ε/γ:

δn_T/n_T = ε₂x(1 − 4x)/(1 + 2x), x = H²/m_χ²,

and the sound speed adds −ε₂x/(1 + 2x). At ρ = 1/9 (x = 4) these give −21.5% and −1.4%. The full numerical shift, n_T against the γ-only model, is −20.2%; the remainder is the ε̈ terms and next order.

```check
import sympy as sp
H, m, M, q, lam = sp.symbols('H m M q lam', positive=True)
e0, e1, e2, e3 = sp.symbols('e0:4')            # eps, d eps/dt, d2 eps/dt2, d3 eps/dt3
mg = m**2 + 2 * H**2                            # m^2 gamma
gam = mg / m**2
# [1, Eq. 3.7] extended by (S - u'' - f u' - h u)^2 / m^2 with u = U + V/M^2, S = V + beta U;
# h as in [1, Eq. 3.19]; beta and f with the eps', eps'' terms of Step 1
beta = M**2 + mg + lam * (-4 * H**3 * e1 / mg + 12 * H**4 * e2 / mg**2)
f = 3 * H + lam * (-4 * H**3 * e0 / mg - 4 * H**3 * e2 / mg**2)
h = M**2 + mg + q + lam * e0 * H**2 * (m**2 - 4 * H**2) / mg
U0, U1, U2, V0, V1, V2 = sp.symbols('U0 U1 U2 V0 V1 V2')
u0, u1, u2 = U0 + V0 / M**2, U1 + V1 / M**2, U2 + V2 / M**2
S = V0 + beta * U0
ell = sp.expand(u1**2 - q * u0**2 - (u2**2 - 2 * (H**2 - lam * e0 * H**2 / 2 + q) * u1**2 + q**2 * u0**2) / m**2
                + (S - u2 - f * u1 - h * u0)**2 / m**2)
def Dp(c):          # (1/a^3) d/dt (a^3 c): dH/dt = -eps H^2, dq/dt = -2 H q
    return (sp.diff(c, H) * (-lam * e0 * H**2) + sp.diff(c, q) * (-2 * H * q) + sp.diff(c, e0) * e1
            + sp.diff(c, e1) * e2 + sp.diff(c, e2) * e3 + 3 * H * c)
out = {}
def put(k, c):
    out[k] = out.get(k, 0) + c
# a factor is (field, order): field 0 is U, 1 is V; order 0, 1, 2 = value, first, second time derivative
def red(A, B, c):   # integrate c*A*B by parts into the basis (0,1,0,1) = U'U', (0,0,1,0) = U V, ...
    (x, i), (y, j) = sorted([A, B])
    if x == y:
        i, j = sorted([i, j])
        if i == j: put((x, i, x, i), c)
        elif (i, j) == (1, 2): red((x, 1), (x, 1), -Dp(c) / 2)
        elif (i, j) == (0, 1): red((x, 0), (x, 0), -Dp(c) / 2)
        else: red((x, 1), (x, 0), -Dp(c)); red((x, 1), (x, 1), -c)
    elif (i, j) in ((1, 1), (1, 0), (0, 0), (2, 1), (2, 2)): put((0, i, 1, j), c)
    elif (i, j) == (2, 0): red((0, 1), (1, 0), -Dp(c)); red((0, 1), (1, 1), -c)
    elif (i, j) == (0, 1): red((0, 0), (1, 0), -Dp(c)); red((0, 1), (1, 0), -c)
    elif (i, j) == (0, 2): red((0, 0), (1, 1), -Dp(c)); red((0, 1), (1, 1), -c)
    elif (i, j) == (1, 2): red((0, 1), (1, 1), -Dp(c)); red((0, 2), (1, 1), -c)
names = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
for mon, c in sp.Poly(ell, U0, U1, U2, V0, V1, V2).terms():
    fac = [v for v, p in zip(names, mon) for _ in range(p)]
    red(fac[0], fac[1], c)
first = lambda x: sp.expand(sp.diff(sp.expand(x), lam).subs(lam, 0).subs(e3, 0))
zeroth = lambda x: sp.simplify(sp.expand(x).subs(lam, 0))
for k in ((0, 1, 1, 1), (0, 1, 1, 0), (0, 2, 1, 1), (0, 2, 1, 2)):                       # only U0 V0 mixing is left
    assert zeroth(out.get(k, 0)) == 0 and sp.simplify(first(out.get(k, 0))) == 0
assert sp.simplify(zeroth(out[(0, 1, 0, 1)]) - gam) == 0 and sp.simplify(zeroth(out[(0, 0, 0, 0)]) + q * gam) == 0
K1 = 4*H**3*(-2*H**2*e1 + 3*H*e2 - e1*m**2)/(m**2*mg**2)
A = H**2*(-12*H**3*e1 + 8*H**2*e2 + 3*H*e1*m**2 + e2*m**2)/(m**2*mg)
B = 4*H**2*(6*H**3*e1 + 2*H**2*e0*m**2 - 5*H**2*e2 + 3*H*e1*m**2 + e0*m**4)/(m**2*mg**2)
CM2 = 2*H**2*(-8*H**4*e0 - 4*H**3*e1 - 2*H**2*e0*m**2 - 4*H**2*e2 + 7*H*e1*m**2 + e0*m**4 + e2*m**2)/(m**2*mg)
assert sp.simplify(first(out[(0, 1, 0, 1)]) - K1) == 0
assert sp.simplify(first(out[(0, 0, 0, 0)]) - (A + B * q)) == 0
assert sp.simplify(first(out[(0, 0, 1, 0)]).subs(q, 0) * M**2 - CM2) == 0
# eps' = eps'' = 0: [1, Eq. 3.25] (K = gamma, kbar^2 = k^2 (1 - 4 eps H^2/(m^2 gamma^2))) and [1, Eq. 3.33]
assert K1.subs({e1: 0, e2: 0}) == 0 and sp.simplify(B.subs({e1: 0, e2: 0}) - 4 * e0 * H**2 / mg) == 0
assert sp.simplify((-CM2 / (2 * m**2 * gam**2)).subs({e1: 0, e2: 0}) + e0 * H**2 * (m**2 - 4 * H**2) / (m**4 * gam**2)) == 0
# Step 5: the mass term and sound speed, x = H^2/m^2, against the full numerical shift
eps2 = 0.0322504                                                  # at the pivot, from the background (modes.py)
mass = lambda x: eps2 * x * (1 - 4 * x) / (1 + 2 * x)
cs = lambda x: -eps2 * x / (1 + 2 * x)
assert abs(mass(4) + 0.215) < 1e-3 and abs(cs(4) + 0.0143) < 1e-4
# numbers from modes.py: (rho, n_T, r) with k/aH = 3000 at the start; gamma-only model at rho = 1/9
runs = {1: (-3.883837e-4, 3.006547e-3), 0.5: (-1.964496e-4, 1.521354e-3), 1 / 9: (-4.400070e-5, 3.412792e-4)}
gam_only = (-5.515064e-5, 3.411533e-4)
cons = {rho: r / (-8 * nT) for rho, (nT, r) in runs.items()}
assert abs(cons[1] - 0.9676) < 1e-4 and abs(cons[0.5] - 0.9680) < 1e-4 and abs(cons[1 / 9] - 0.9695) < 1e-4
assert abs(gam_only[1] / (-8 * gam_only[0]) - 0.773) < 1e-3
assert max(abs(c - (1 - eps2)) for c in cons.values()) < 2e-3   # 1 - eps2 within 0.2%
shift = runs[1 / 9][0] / gam_only[0] - 1
assert abs(shift + 0.202) < 1e-3 and abs(shift - (mass(4) + cs(4))) < 0.03
assert abs(-4.404380e-5 / runs[1 / 9][0] - 1) < 1.5e-3       # second resolution (k/aH = 1000)
# m_chi-dependence of r against [1, Eq. 3.48]: (3/2)(1 - rho)/N
N = 60
for rho in (0.5, 1 / 9):
    rr = runs[rho][1] / (rho * runs[1][1]) - 1
    assert abs(rr - 1.5 * (1 - rho) / N) < 1e-3
# inflation-spectra.md Result 4 against this result
old = {1: 1 + (1.5 * 0 - 2 * 0.7296) / N, 1 / 9: 1 + (1.5 * (8 / 9) - 2 * 0.7296) / N}
assert abs(old[1] - 0.9757) < 1e-4 and abs(old[1 / 9] - 0.9979) < 1e-4
assert cons[1] < old[1] - 0.008 and cons[1 / 9] < old[1 / 9] - 0.028
```

## What it changes

- **`development/inflation-spectra.md`, Result 4.**
  - It says: "r/(−8n_T) = 1 + [(3/2)(1 − ρ) − 2(2 − γ_E − ln 2)]/N, between −0.2% and −2.4% at N = 60, **if** n_T has no next-order term of its own".
  - It should say: "r/(−8n_T) = 0.9676 to 0.9695 at N = 60, which is 1 − ε₂ within 0.2% (`tensor-tilt-next-order.md`). The formula above omits n_T's next-order term, which is not small."
- **`scorecard/tensor-modes.md`.**
  - Under "To in-tension", "n_T ≠ −r/8" should read "r/(−8n_T) outside 0.967 to 0.970 at N = 60". That is general relativity's relation, so it does not separate this framework from general relativity; r's window does.
  - "To the next order in 1/N" is now met for n_T by a calculation rather than a quotation. The verdict is the cell's to decide.
- **Elsewhere.** No requirement row moves, and no kill condition fires.

## What was tried and not done

- **The O(C²) back-reaction of V** (Step 2) is estimated at 10⁻⁴ relative, not computed.
- **Abandoned methods.**
  - A finite-difference slope over Δln k = 0.05 was dropped: leftover oscillations from the initial state moved n_T by 25%.
  - A smoke test starting at k/(aH) = 100 gave r/(−8n_T) = 1.04 at ρ = 1/9. It was unconverged; at 1000 and 3000 the value is 0.969 to 0.970.
- **Not computed: the geometric framework's own next order** (Jordan frame). There n_T = −6ε_g² at fixed H²/m_χ² [1, Eq. 5.9], and going one order further would need [1, Eqs. 5.5, 5.6] taken to ε_g³. The spectra are frame-independent at fixed k, so this would be a cross-check, not a new number.
- **N²r itself.** It depends on how e-folds are counted (Einstein- and Jordan-frame N differ by about 1.8), so only ratios at fixed k are reported.
- **Below observable reach:** the 0.2% m_χ-dependence of the relation.

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** (TeX source): Sec. 3.1 in full (Eqs. 3.5 to 3.36), Sec. 3.2 to Eq. 3.48, Sec. 5.1 (Eqs. 5.3 to 5.9), Sec. 5.3 to Eq. 5.23. Equation numbers counted from the TeX and matched against the numbers this repository already cites (3.36, 3.48, 4.9).
2. `proposals/quadratic-gravity-fakeon/development/inflation-spectra.md`, `scorecard/tensor-modes.md`, `proposal.md`.
