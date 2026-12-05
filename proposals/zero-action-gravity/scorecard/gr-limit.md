# zero-action-gravity x gr-limit

- verdict: partial
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` says "`gr-limit`, `graviton-mass`, `inverse-square-short-range`: G and the spin-2 pole derived at one loop about flat space." Partial holds under `project/framework-cell.md`, in a special case: the one-loop truncation of rule 2.

- **Derived.** The induced action contains ∫√−g R with 1/G = (N₁ − g)/(12πℓ²) ("Newton's constant"): matter's part from the heat-kernel weights 1 : 1 : −4 of the proposal's [1, Table 1] and [2, Eq. 15], the metric's part g. Revision 4 takes g = 16 from `attacks/codinhood-5.md`, (Sec. 1: two determinants; Sec. 2: any gauge). The field equations are the tracefree Einstein equations (attack 5, Sec. 2).
- **Put in.** All matter couples to one metric by construction (rule 2). That a classical space-time dominates is "**assumed, not computed**" (rule 3).
- **Derived since.** At first order in the mass, with matter loops: γ − 1 = −(N₂/90 + S/18)(l_P/r)²/π, S = Σ(1 − 6ξ)² (`development/ppn-gamma.md`, Steps 2–4; the S term conditional on the spin-0 mode; the metric's own loop not included), below 10⁻⁸⁷ at the Sun against Cassini's (2.1 ± 2.3) × 10⁻⁵.
- **Leading order.** β = 1 and the quadrupole formula (`development/weak-field-classical.md`, Steps 1–3, 6). **Not derived:** the kernels' and the metric loop's corrections to β.

## What the test asks
`constraints/gr-limit.md`: take the low-energy limit and derive the Newtonian limit, γ − 1, β − 1, orbital decay, and the links to the wave, coupling and black-hole tests. "Partial: the equations' form is found but G, the matter coupling or the vacuum is put in by hand."

## Calculation
```check
from fractions import Fraction as F
from math import pi, sqrt
# g for the unimodular rule: attack 5, Sec. 1 (tr b2 on S^4, in units of R)
s  = F(1, 6)
tt = F(-5, 6) - 5 * F(1, 6)        # transverse-traceless tensor, -D^2 + R/6
v  = F(1, 4) + 3 * F(1, 4)         # transverse vector, -D^2 - R/4
assert (tt - v) / s == -16
# N1 and the cutoff length for SM + 3 nu + 70 minimal scalars, g = 16
N1 = (4 + 70) + 48 - 4 * 12
assert N1 == 74 and abs(sqrt((N1 - 16) / (12 * pi)) - 1.240) < 1e-3     # l / l_P
# G > 0 needs N1 > g: the Standard Model with right-handed neutrinos alone has N1 = 4
assert 4 + 48 - 4 * 12 == 4 and 4 - 16 < 0
```

G is positive only for content with N₁ > g. The minimal Standard Model fails this before any pole condition is applied.

## Does it get past the published stopping point
`synthesis/gr-limit.md` lists four shared failures.

1. **G, the vacuum or the matter coupling is put in.** Partly past: G is computed from ℓ and the field content. But ℓ is not given by anything (assumption 2), so one free scale is traded for another, and the matter coupling is still an input.
2. **Nobody shows a classical space-time comes out of the sum.** Not past: assumed.
3. **No weak-field number.** Partly past: γ, β and orbital decay, at the orders above.
4. **Extra long-range fields removed by hand.** The metric sector has none below the cutoff for content meeting the condition; the hidden scalars cannot be exchanged singly (`development/hidden-scalar-couplings.md`, Step 2).

## What would change the verdict
- **Up to reproduces:** the metric loop's part of γ and β, and a demonstration that the metric integral is dominated by a classical four-dimensional space-time.
- **Down to in-tension:** an induced R² or C² term, at the coefficients the content fixes, giving a Yukawa correction (γ is not: `ppn-gamma.md`); or g, recomputed with the induced propagator (accepted result of task 2840: 20 to 30 near the boundary), exceeding N₁ for every content otherwise allowed.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4), `development/ppn-gamma.md` (Result, Steps 2–4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/gr-limit.md` (Statement and test sections), `synthesis/gr-limit.md` (shared failures and requirements), `project/framework-cell.md`
- The summary of task 2840's accepted result, as shown on RisingHive (no file in the repository yet).
- No paper opened. Disclosure: I wrote the seven attacks and the result of task 2840.
