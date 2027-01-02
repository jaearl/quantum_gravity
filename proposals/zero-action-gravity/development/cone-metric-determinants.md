# zero-action-gravity: the unimodular metric determinants on the flat cone give −10 with regular modes; −16 needs the curvature potentials placed at the tip

- framework: zero-action-gravity, revision 6
- requirements: 7, 8; constraint cell: `bh-entropy`
- task: 3776
- author: jaearl, 6 December 2026
- follows: `development/cone-entropy.md`, `development/cone-metric-share.md`

## Result

In units of A/(48πℓ²), in which a minimal scalar counts 1. The metric's share of the cone entropy, for two choices that the cone itself does not make:

| | flat operators off the tip, nothing added at the tip | S⁴'s curvature potentials placed at the tip |
|---|---|---|
| regular modes, derivative from α < 1 (equals the published exact result [1]) | **−10** | −4 |
| analytic part only (the published term that survives at α = 1 dropped [2]) | −22 | **−16** |

1. **Computed on the cone itself: −10.** With the same rule that gives every matter row of `cone-entropy.md` (regular Bessel modes for each component, by its spin in the cone's plane), the unimodular determinants reduce to tensor − 2 vectors + 0 scalars and weigh −14 + 4 = −10.
2. **−16 is recovered only by a prescription at the tip.** The operators on S⁴ carry potentials R/6, −R/4, −R/2. Off the tip R = 0, so the cone does not see them. Treating them as delta functions at the tip [2, Eq. 7.19] adds +6, and dropping the spin-2 term that does not vanish at α = 1 removes 12: −10 − 12 + 6 = −16. With those two choices the result is −16 for any local form of the potentials (Step 3).
3. **The sum.** With −10 the total is (N₁ − 10): 64/58 = 1.10 times A/4G for the 70-scalar content, 45.6/39.6 = 1.15 for the Higgs option. With −22: 0.90 and 0.85. With −16: A/4G.
4. **Verdict.** `scorecard/bh-entropy.md` stays **partial**. Its "up to reproduces" condition is not met: evaluating the determinants on the cone does not give −16. Its "down to in-tension" condition ("the metric's share on the cone differing from −16") is met for the regular-mode evaluation and not for the delta-function one; I recommend the cell's reviewers decide, and that the cell name the tip prescription as an assumption until then. Requirements 7 and 8 do not move.

## Conventions

- Flat cone C_α × R², angle 2πα, entropy S = (1 − α∂_α) ln Z at α = 1; proper time cut at ℓ² (rule 2); ln Z = ½∫ds/s Tr K per real boson.
- Unimodular one-loop action on S⁴ (attack 5; `cone-metric-share.md`, Step 3): ½ log Det(−∇² + R/6) on transverse-traceless tensors minus ½ log Det(−∇² − R/4) on transverse vectors.
- "Regular modes": in a Cartesian frame each component obeys −∂² off the tip; a component of plane spin j has Bessel orders |n/α + j|, the solution regular at the tip being kept.
- Delta-function method: N components of −∇² + κR weigh N(1 − 6κ), from R = 4π(1 − α)δ_Σ [2, Eqs. 7.17, 7.19].
- N₁ = 74 and 55.6 for the two contents; N₁ − 16 = 58 and 39.6.

## Calculation

**Step 1: one component.** The cone term of the heat trace of a component of plane spin j is (A/4πs)[B₂(a)/(2α) − α/12], a = 1 − |j|(1 − α) for α < 1, B₂(a) = a² − a + 1/6. The check block sums 4 × 10⁵ modes and agrees to 10⁻⁶. Its entropy is 1 − 3|j|: 1, −2, −5 for j = 0, 1, 2. From α > 1 the same sum gives 1 + 3|j|: the regular-mode trace has a kink at α = 1 for j ≠ 0.

**Step 2: operators and determinants.** Counting components: scalar 1; vector (j = ±1, 0, 0) −2; symmetric tensor (j = ±2; ±1 four times; 0 four times) −14; traceless tensor −15.

- Matter, as a test of the rule: a gauge vector is one vector minus two ghost scalars, −2 − 2 = −4, its weight in N₁. The scalar and Weyl rows are in `cone-entropy.md`.
- Published forms: the vector's surface term 2(β − 2π) and the rank-2 operator's 2(d + 2)(β − 2π) + 8π [1, Sec. 2] give −6 and −24 beside the 4 and 10 component terms: the same −2 and −14. The 8π is the term that does not vanish at β = 2π; without it the tensor is 10 − 36 = −26, which is the delta-function value of the Lichnerowicz operator, c = d + 2 [2, Eq. 7.23].
- Unimodular determinants on a flat background: transverse-traceless tensors = traceless tensors − vectors; transverse vectors = vectors − scalars. So the action is −½[T₉ − 2V + S], and T₉ − 2V + S = −15 + 4 + 1 = **−10**. (Einstein gravity on a Ricci-flat background, tensor − 2 vectors, gives the same −10.) With the analytic tensor value: −22.

**Step 3: the potentials.** With the delta-function method the same decomposition on S⁴ reads T₉[−∇² + R/6] − 2V[−∇² − R/4] + S[−∇² − R/2] = 0 − 20 + 4 = −16, the framework's value; its two parts are −10 (tensors) and −6 (vectors), as in `cone-metric-share.md`. The longitudinal ghost's operator follows from −∇²∇σ = ∇(−∇²σ) − (R/4)∇σ.

Off shell the potentials could be written with R, the Ricci tensor or the Riemann tensor. That freedom does not matter: on traceless tensors the traces of R·1, Ric∘h + h∘Ric and R_μανβh^αβ for the cone's curvature (in the plane only) are 9, 9/2 and −3/4 times R, each 9 times its S⁴ eigenvalue (1, 1/2, −1/12); the same holds for vectors. The check block builds the cone's curvature tensor and takes the traces. So any local Laplace-type continuation gives the same delta-function weight: −16 is fixed once the tip is given these potentials and the 8π term is dropped.

**Step 4: what decides.** (a) Whether the tip carries the potentials. On S⁴ they come from the background's curvature, R = 12/a². On the flat cone the only curvature is the tip's own, and the fluctuation operators off the tip are those of flat space. `cone-metric-share.md`, Step 4 argues for the S⁴ coefficient from gauge independence of the ∫R term; that argument assumes the one-loop action is a local functional evaluated on the cone's distributional curvature, which is the delta-function method. (b) Whether the term that survives at α = 1 is kept. The exact treatment keeps it for α < 1 and finds "entropy divergences which cannot be removed under the standard renormalization of the Newton constant" [1, Sec. 1]. The later treatment excludes the extra modes for α > 1 and concludes "that for the entropy calculation the non-analytic terms should not appear" [2, Sec. 7.3]. Neither is derived here.

```check
import numpy as np
from math import sinh, pi
# Step 1: one component of plane spin j on the flat cone, regular modes, orders |n/alpha + j|
def T(alpha, j, e=2e-3, N=200000):
    n = np.arange(-N, N + 1); return 0.5 * np.exp(-e * np.abs(n / alpha + j)).sum() / sinh(e)
g = lambda alpha, j: T(alpha, j) - alpha * T(1.0, 0)
w = {}
for j in (0, 1, 2):
    d = j * 0.15; assert near(g(0.85, j), (d * d - d + 1 / 6) / (2 * 0.85) - 0.85 / 12, abs=1e-6)
    h = 1e-2; lo = (3 * g(1.0, j) - 4 * g(1 - h, j) + g(1 - 2 * h, j)) / (2 * h)       # derivative from alpha < 1
    hi = (-3 * g(1.0, j) + 4 * g(1 + h, j) - g(1 + 2 * h, j)) / (2 * h)                # and from alpha > 1
    w[j] = round(6 * (g(1.0, j) - lo), 2); assert near(w[j], 1 - 3 * j, abs=5e-3) and near(6 * (g(1.0, j) - hi), 1 + 3 * j, abs=2e-2)
# Step 2: operators by components (regular modes, alpha < 1)
S, V = w[0], 2 * w[1] + 2 * w[0]
T10, T9 = 2 * w[2] + 4 * w[1] + 4 * w[0], 2 * w[2] + 4 * w[1] + 3 * w[0]
assert (S, V, T10, T9) == (1, -2, -14, -15)
assert V - 2 * S == -4                                         # a gauge vector: its weight in N1
assert T9 - 2 * V + S == -10 and T10 - 2 * V == -10           # the unimodular determinants; Einstein's on a Ricci-flat background
# the published surface terms: unit = (b d/db - 1)(b/6)((2 pi/b)^2 - 1) at b = 2 pi
unit = -2 * pi / 3; b = 2 * pi
assert near(2 * b / unit, -6, rel=1e-12) and near((12 * b - 8 * pi) / unit, -24, rel=1e-12) and near(12 * b / unit, -36, rel=1e-12)
assert 10 - 24 == T10 and 4 - 6 == V and (10 - 36) - 2 * V == -22
# Step 3: traces of curvature potentials on the cone against their values on S^4
Rs = 1.0; Riem = np.zeros((4, 4, 4, 4))
for a_ in range(2):
    for b_ in range(2):
        for c in range(2):
            for d_ in range(2): Riem[a_, b_, c, d_] = (Rs / 2) * ((a_ == c) * (b_ == d_) - (a_ == d_) * (b_ == c))   # curvature in the cone's plane only
Ric = np.einsum('abcb->ac', Riem); assert near(np.trace(Ric), Rs, rel=1e-12)
basis = []
for i in range(4):
    for k in range(i, 4):
        e = np.zeros((4, 4)); e[i, k] = e[k, i] = 1.0; basis.append(e / np.linalg.norm(e))
tl = [e - np.trace(e) * np.eye(4) / 4 for e in basis]; Q, _ = np.linalg.qr(np.array([t.ravel() for t in tl]).T); Q = Q[:, :9]
ops = {'R': lambda hh: Rs * hh, 'Ric': lambda hh: Ric @ hh + hh @ Ric, 'Riem': lambda hh: np.einsum('manb,ab->mn', Riem, hh)}
trc = {k: sum(Q[:, i] @ f(Q[:, i].reshape(4, 4)).ravel() for i in range(9)) for k, f in ops.items()}
s4 = {'R': 1.0, 'Ric': 0.5, 'Riem': -1 / 12}                  # eigenvalues on traceless tensors on S^4, in units of R
assert all(near(trc[k], 9 * s4[k] * Rs, abs=1e-9) for k in ops)
assert near(4 * Rs, 4 * 1.0, rel=1e-12) and near(np.trace(Ric), 4 * 0.25 * Rs, rel=1e-12)       # vectors: R.1 and Ric against S^4's 1 and 1/4
# weights with the delta-function method: N components of -nabla^2 + kappa R weigh N(1 - 6 kappa)
wt = lambda N, kappa: N * (1 - 6 * kappa)
assert near(wt(9, 1 / 6), 0, abs=1e-12) and near(wt(4, -1 / 4), 10, rel=1e-12) and near(wt(1, -1 / 2), 4, rel=1e-12)
assert near(wt(9, 1 / 6) - 2 * wt(4, -1 / 4) + wt(1, -1 / 2), -16, rel=1e-12)
assert near(wt(9, 1 / 6) - wt(4, -1 / 4), -10, rel=1e-12) and near(wt(4, -1 / 4) - wt(1, -1 / 2), 6, rel=1e-12)   # TT part, transverse vectors
assert near(wt(9, 2 / 3) + wt(1, 0), 10 - 36, rel=1e-12) and near(wt(4, 1 / 4), 4 - 6, rel=1e-12)                  # Lichnerowicz and Hodge-de Rham
assert (-22) + 6 == -16 and (-22) + 12 == -10 and (-16) + 12 == -4
# Step 4: totals
assert near((74 - 10) / (74 - 16), 1.10, abs=0.005) and near((55.6 - 10) / (55.6 - 16), 1.15, abs=0.005)
assert near((74 - 22) / (74 - 16), 0.90, abs=0.005) and near((55.6 - 22) / (55.6 - 16), 0.85, abs=0.005)
assert near((74 - 4) / 58, 1.21, abs=0.005) and near((55.6 - 4) / 39.6, 1.30, abs=0.005)
```

## What it changes

- **`scorecard/bh-entropy.md`**: see Result 4. The sentence "the metric's −16 argued" stays accurate; "evaluated on the cone giving −16" is not achieved.
- **`development/cone-metric-share.md`**: its "not computed on the cone itself" is now computed for regular modes (−10). Its −16 corresponds to the lower right entry of the table. Its remark that the Fursaev–Miele paper was not opened is closed: opened here.
- **`development/cone-entropy.md`**: the matter rows are unchanged; the gauge vector's −4 is re-derived by the component rule.
- Requirements 7 and 8: unchanged. No kill condition is touched: kill condition 2 concerns g in 1/G, not the cone.

## What was tried and not done

- Not done: a derivation of the tip condition from the framework's rules. Rule 2 defines the loop by a proper-time cut; it does not say which self-adjoint extension the metric's operators take at a conical tip. That is the missing input.
- Not done: the determinants on a cone that is not flat off the tip (Schwarzschild), where the potentials act off the tip too.
- Not done: the transverse-traceless and transverse decompositions on the cone itself; Step 2 uses them off the tip and counts components. [1, Sec. 3.2] shows this is where the extra spin-2 modes arise.
- The regular-mode trace is not the published trace as a function of α (the published one has a constant 8π; this one vanishes at α = 1 and has a kink there). Only the entropies from α < 1 agree: −24 for the tensor's surface part in both.
- The content-dependent correction to g (attack 5, item 3) is not included.

## Sources

1. Fursaev & Miele 1996, "Cones, Spins and Heat Kernels", arXiv:hep-th/9605153. **Opened** (TeX source): abstract, Sec. 1, the surface terms of Sec. 2, Sec. 3.2, Sec. 5.3.
2. Solodukhin 2015, "Newton constant, contact terms and entropy", arXiv:1502.03758. **Opened** (TeX source): Sec. 7.2 from Eq. 7.19 to Eq. 7.26, and Sec. 7.3.
3. `proposals/zero-action-gravity/development/cone-entropy.md` and `development/cone-metric-share.md` (both by codinhood); `scorecard/bh-entropy.md`. `attacks/codinhood-5.md` is used only through `cone-metric-share.md`, Step 3, and was not reopened.
- Disclosure: the mode-sum method is the one of my file `proposals/quadratic-gravity-fakeon/development/horizon-cone-entropy.md` (task 3957, pending review).
