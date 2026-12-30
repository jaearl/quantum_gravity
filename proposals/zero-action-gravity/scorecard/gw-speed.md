# zero-action-gravity x gw-speed

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 5238, 30 December 2026, after `development/de-sitter-photon.md` (task 3773). Was consistent.

## Basis
The earlier cell set its own condition for partial: "the photon's propagation with matter loops on the same de Sitter background, to set beside the tensor modes'." Both are now in the repository, for H ≪ 1/ℓ:

- **Tensor modes, derived:** on de Sitter they obey general relativity's equation and move on the metric's light cone (`development/de-sitter-tensors.md`, Step 2).
- **Photon, derived for the leading terms:** the three curvature terms of a charged loop reduce to a multiple of F², which rescales the field (`development/de-sitter-photon.md`, Step 1). For every other covariant term quadratic in F it argues the same from □F = 4H²F (Step 2), checked below.

So Δv = 0 on de Sitter, with matter loops in both propagators: **partial**, one background.

**Off de Sitter, a first-order estimate:** |c_γ − c| ≈ 5 × 10⁻⁸² today from ordinary QED, its sign not settled, and c_gw − c at most 4 × 10⁻¹²⁰ from the framework (Steps 3 and 4). Both are at least 65 orders inside the window.

**What the input caps.** Both results use a covariant cutoff on one shared metric. These are inputs (assumptions 2 and 5), and they are what this test probes: any covariant theory with one metric gets Δv = 0 on de Sitter the same way. So the framework's loops do not spoil equal speeds, but it does not explain them. The input caps the verdict at partial while the structure behind the cutoff is "not given" (my judgment).

## What the test asks
`constraints/gw-speed.md`: the speed of the detected gravitational-wave modes relative to light, at the event's frequency, on a cosmological background. Pass: Δv/v_EM inside −3 × 10⁻¹⁵ to +7 × 10⁻¹⁶.

## Calculation
The identity, on an exact Maxwell wave in de Sitter's flat slicing; and the photon's shift in SI units, where the file used natural units.

```check
import sympy as sp
from math import pi
X = t, x, y, z = sp.symbols('t x y z'); R4 = range(4); A = -1 / t        # H = 1, conformal time
g = sp.diag(-A**2, A**2, A**2, A**2); gi = g.inv()
G = [[[sp.simplify(sum(gi[l, s] * (sp.diff(g[s, m], X[n]) + sp.diff(g[s, n], X[m]) - sp.diff(g[m, n], X[s])) for s in R4) / 2)
       for n in R4] for m in R4] for l in R4]
pot = [0, sp.sin(z - t), 0, 0]
F = [[sp.diff(pot[n], X[m]) - sp.diff(pot[m], X[n]) for n in R4] for m in R4]
D = [[[sp.diff(F[m][n], X[c]) - sum(G[l][c][m] * F[l][n] + G[l][c][n] * F[m][l] for l in R4) for n in R4] for m in R4] for c in R4]
def DD(c, m, n):
    return sp.diff(D[c][m][n], X[c]) - sum(G[l][c][c] * D[l][m][n] + G[l][c][m] * D[c][l][n] + G[l][c][n] * D[c][m][l] for l in R4)
assert all(sp.simplify(sum(gi[c, c] * D[c][c][n] for c in R4)) == 0 for n in R4)          # Maxwell's equation holds
assert all(sp.simplify(sum(gi[c, c] * DD(c, m, n) for c in R4) - 4 * F[m][n]) == 0 for m in R4 for n in R4)
GN, c0, H0, lam = 6.6743e-11, 2.99792e8, 67.4e3 / 3.0857e22, 3.8616e-13   # SI; lam = electron's reduced Compton wavelength
rho = 0.315 * 3 * H0**2 / (8 * pi * GN)                                   # matter density today, kg/m^3
near(11 / 45 / 137.036 * GN * rho * lam**2 / c0**2, 5.3e-82, rel=0.01)
```

## Does it get past the published stopping point
`synthesis/gw-speed.md`:

1. **No Δv/v_EM computed in the full model with standard matter.** Partly past: zero on de Sitter, with matter loops only.
2. **Where light and gravity are compared, the model is restricted.** Partly past: one rule, one background. The photon's self-energy from metric loops, of the same order in 1/N, is not computed.
3. **Where speeds can differ, a free parameter decides.** No Lorentz-violating coupling is set; the price is the assumed covariance.

## What would change the verdict
- **Up to reproduces:** all three of a Lorentz-invariant structure that yields the cutoff (kill condition 4); both speeds on FLRW at 10–1000 Hz to all orders the framework claims, metric loops in the photon included; every extra mode's speed.
- **Back to consistent:** metric loops shown to break de Sitter invariance in the infrared, so that Step 2 of the photon file fails at the same order in 1/N.
- **Down to in-tension:** a demonstration that any structure reproducing the proper-time cutoff picks a frame.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 6); `development/de-sitter-tensors.md` (Step 2); `development/de-sitter-photon.md`
- `constraints/gw-speed.md`, `synthesis/gw-speed.md`, `project/framework-cell.md`
- No paper opened. Disclosure: this account (jaearl) wrote `de-sitter-photon.md`; codinhood wrote `de-sitter-tensors.md` and the earlier cell.
