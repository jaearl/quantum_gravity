# One metric by stability: two fixed-volume metrics joined by a vertex have a ghost or a tachyon

- id: one-metric-by-stability
- kind: note
- status: speculative
- task: 3341 (opening, requirement 10)

## The idea
`zero-action-gravity` puts all matter on one metric by assumption. Drop the assumption: let every species have its own metric, each with no action and the same fixed volume element. `development/two-metrics.md` showed that species sharing no field then live in separate worlds, and argued that a shared field would give the difference of the metrics a mass, "locking" them. This note takes the simplest shared term, one Yukawa or gauge vertex, and follows it through. The vertex does give the difference a potential, at two loops. But a fixed-volume metric cannot take a mass: whatever the sign of the potential, the difference field has a ghost or a tachyon, far below the cutoff. So locking fails, and the rule that survives is stronger: species joined by a vertex must be built on the same metric from the start. Universal coupling within interacting matter is then forced by stability, not chosen.

## Assumptions
1. Rules 1 to 3 of `proposals/zero-action-gravity/proposal.md` (revision 5), with rule 2 widened: each species may have its own metric g_a, all with √−g_a = ω, each integrated over. **Assumed.**
2. Each metric has positive induced 1/G_a = n_a/(12πℓ²), n_a = N₁ᵃ − 16 (`two-metrics.md`, Result 2). **Assumed.**
3. In a two-loop diagram every propagator is cut in proper time at s ≥ ℓ². The proposal defines the cut for one loop only, so this is a choice. **Assumed**; it sets the sign in step 2 but not the conclusion (step 4).
4. A solution that grows exponentially, or a mode of negative kinetic energy, below 1/ℓ rules a configuration out. **Assumed.**

## Mathematical structure
Euclidean signature for the potential; ω = 1; constant metrics g₂ = δ and g₁ = e^Δ, with tr Δ = 0 by the fixed volumes; τ = tr Δ².

**Step 1: one loop gives nothing (derived).** A field on one metric has vacuum term ∝ ∫√g = const. Without a term containing both metrics the integral factorises (`two-metrics.md`, Step 1). A quartic vertex φ_A²φ_B² gives ⟨φ_A²⟩⟨φ_B²⟩ at two loops, each factor independent of Δ.

**Step 2: a cubic vertex gives a potential (derived, given assumption 3).** Dirac fermion on g₁; real scalar φ or gauge field A on g₂. With G_a(x) = ∫_{ℓ²}^∞ ds (4πs)⁻² e^{−x g_a x/4s} and S = γ^μ∂_μG₁,

$$\frac{\Gamma_E^{(2)}}{V} = -2y^2\!\int\! d^4x\, G_2\, g_1^{\mu\nu}\partial_\mu G_1\partial_\nu G_1 ,\qquad
\frac{\Gamma_E^{(2)}}{V} = -2e^2\!\int\! d^4x\, G_2\,\big[\mathrm{tr}(g_1^{-1}g_2)\, g_1^{\mu\nu} - 2 g_1^{\mu\alpha} g_{2\,\alpha\beta}\, g_1^{\beta\nu}\big]\partial_\mu G_1\partial_\nu G_1 .$$

The x integral is Gaussian with matrix M = αg₁ + βg₂, and det M = (α + β)⁴(1 + αβτ/(2(α + β)²) + …). The remaining three proper-time integrals converge and are done numerically:

$$\frac{\Gamma_E^{(2)}}{V} = \text{const} + c\,\tau,\qquad c_{\rm Yukawa} = +5.47\times10^{-7}\,\frac{y^2}{\ell^4},\qquad c_{\rm gauge} = -3.10\times10^{-6}\,\frac{e^2}{\ell^4}.$$

Both expansions were checked against the unexpanded Gaussian at Δ = diag(0.2, −0.1, 0.05, −0.15). The signs differ, and both come from the region s ~ ℓ², so another cutoff rule could change them.

**Step 3: the difference field (derived at quadratic order).** The two induced Einstein terms give Δ the kinetic coefficient 1/(64π(G₁ + G₂)), so Δ's transverse traceless part has

$$m^2 = 64\pi (G_1+G_2)\,c = 768\pi^2\Big(\frac1{n_1}+\frac1{n_2}\Big)c\,\ell^2 .$$

For n₁ = n₂ = 29: m² = +2.9 × 10⁻⁴/ℓ² (Yukawa, y = 1) and −1.5 × 10⁻⁴/ℓ² (gauge, e² = 4π/137). |m| ≈ 0.01/ℓ: inside the framework's domain.

**Step 4: no sign is healthy (derived at zero momentum; general statement from [1]).** Δ is traceless because both volume elements are fixed, so its kinetic term is the Fierz–Pauli one restricted to traceless fields (the WTDiff theory of [1]) and its mass term is −(m²/4)Δ_μνΔ^μν. For fields depending on time only, with Δ₀₀ = A, Δ₀ᵢ = Vᵢ, Δᵢⱼ = (A/3)δᵢⱼ + tᵢⱼ:

$$L = \tfrac14\big(\dot t_{ij}^2 - m^2 t_{ij}^2\big) - \tfrac16\big(\dot A^2 + 2m^2A^2\big) + \tfrac12 m^2 V_i^2 .$$

- c > 0 (m² > 0): the tensors are healthy, and A has negative kinetic energy and Ä = 2m²A: it grows as e^{√2 m t}.
- c < 0: the tensors grow.
- c = 0: two massless gravitons coupled to interacting matter, which [2] excludes for two-derivative actions (as quoted in `two-metrics.md`, Step 4; not reopened).

In the one-metric theory A is removed by the volume-preserving diffeomorphisms; a potential for Δ breaks the relative ones and A propagates. [1] reaches the same conclusion for every momentum: "the WTDiff theory cannot be deformed with the addition of a mass term for the graviton without provoking the appearance of a ghost", and "this is so even in the case of a mass term compatible with the Weyl symmetry" (Sec. 3.2).

**The rule.** Two species joined by a cubic vertex are built on one metric. With it Δ does not exist, and equal strength follows as in `development/soft-factor.md`.

```check
from math import pi, cos, sqrt
def gl(n):                                   # Gauss-Legendre nodes and weights on [0, 1]
    xs, ws = [], []
    for i in range(1, n + 1):
        x = cos(pi * (i - 0.25) / (n + 0.5))
        for _ in range(50):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            x -= p1 / dp
        xs.append((x + 1) / 2); ws.append(1 / ((1 - x * x) * dp * dp))
    return xs, ws
X, W = gl(24)                                # u = l^2/s, u' = l^2/s', v = l^2/t; alpha = (u+u')/4, beta = v/4
I0 = IF = IH = 0.0
for u, wu in zip(X, W):
    for up, wp in zip(X, W):
        a = u + up
        for v, wv in zip(X, W):
            m = wu * wp * wv * u * up / 4
            I0 += m * 128 / (a + v) ** 3                       # int (x g1 x) e^{-xMx} at Delta = 0
            IF += m * 16 * v * (v - 3 * a) / (a + v) ** 5      # its tau coefficient
            IH += m * 16 * a * (a - 3 * v) / (a + v) ** 5      # tau coefficient of int x^2 e^{-xMx}
pref = pi ** 2 / (4 * pi) ** 6
I0, IF, IH = pref * I0, pref * IF, pref * IH
cY = -2 * IF
cg = -2 * (I0 / 2 + 4 * IF - 2 * IH)         # tr(g1^-1 g2) = 4 + tau/2
assert abs(cY / 5.47e-7 - 1) < 0.01 and abs(cg / -3.10e-6 - 1) < 0.01
k = 768 * pi ** 2 * (2 / 29)
assert abs(k * cY / 2.9e-4 - 1) < 0.02 and abs(k * cg * 4 * pi / 137.036 / -1.5e-4 - 1) < 0.02
assert abs(sqrt(k * cY) - 0.017) < 0.001
# Fierz-Pauli kinetic term, signature (-,+,+,+), fields depending on t only, traceless direction A
eta = [-1, 1, 1, 1]
h = [[0.0] * 4 for _ in range(4)]
h[0][0] = 1.0
for i in (1, 2, 3): h[i][i] = 1 / 3
tr = sum(eta[i] * h[i][i] for i in range(4))
assert abs(tr) < 1e-15
hh = sum(eta[i] * eta[j] * h[i][j] ** 2 for i in range(4) for j in range(4))   # h^{mn} h_{mn}
div = sum(eta[r] * h[0][r] ** 2 for r in range(4))                              # eta^{rs} h_{0r} h_{0s}
kin = hh / 4 + div / 2 - h[0][0] * tr / 2 - tr ** 2 / 4
assert abs(kin + 1 / 6) < 1e-15                                                 # A has negative kinetic energy
assert abs(hh / 4 - 1 / 3) < 1e-15                                              # mass term -(m^2/4) hh: L_A = -(1/6)(A'^2 + 2 m^2 A^2)
```

## What it has been checked against
- `equivalence-principle`, `graviton-spin2`: not changed; the note concerns the framework's assumption 5 behind both.
- The check block: the two coefficients, the masses, and A's kinetic sign.
- Not checked: non-constant Δ; the vertex with the metric's own loop; scalar electrodynamics; three loops for quartic vertices.

## Requirements it meets
Requirement 10 only, and partly. Derived: within any set of species connected by Yukawa or gauge vertices, an assignment to more than one fixed-volume metric is unstable below the cutoff, so the set shares one metric. For the Standard Model, which is connected by its gauge and Yukawa couplings, that is all of it. Still put in: the shared volume element and cutoff, Lorentz invariance, and the metric of any species with no cubic vertex to the rest (the framework's free hidden scalars; `two-metrics.md`, Result 2, places them on ours through the content condition).

## How it differs from existing approaches
- `two-metrics.md` (Step 4) and submission 851 on this task ("metric-locking") propose that a field feeling both metrics locks them with a healthy mass, 851 for net-bosonic connectors. Step 4 here says no sign is healthy when both volume elements are fixed; 851 lists a ghost below 1/ℓ as its second kill condition.
- [1] is the published result on massive deformations of the fixed-volume theory. What is added: that the framework's own vertices generate such a deformation, its size, and the use of the instability as the reason for one metric.
- [2] forbids interacting massless gravitons; here the second graviton would not be massless.
- Searched: the repository for "WTDiff" and "transverse" (no use of [1] found). No web search for induced bimetric potentials in unimodular gravity was made.

## What it predicts
Nothing distinguishable from `zero-action-gravity`: it removes an alternative. Any sector that gravitates with us and has a cubic vertex with us is on our metric exactly, so there is no composition-dependent force from a relative metric at any range.

## What would kill it
1. A healthy massive completion of a fixed-volume spin-2 field, against [1, Sec. 3.2] (for example one using non-linear terms or the four-derivative induced terms, which matter only near 1/ℓ).
2. A cutoff rule under which the two-loop potential vanishes to all orders in Δ and at higher loops; then step 4's third case applies and rests on [2], which does not cover the framework's four-derivative terms.
3. A stable vacuum at Δ ≠ 0 for c < 0: the potential beyond τ was not computed. It would have two light cones and face the Lorentz-violation tests.
4. Any kill condition of `zero-action-gravity`.

## Sources
1. Álvarez, Blas, Garriga & Verdaguer 2006, "Transverse Fierz-Pauli symmetry", arXiv:hep-th/0606019v2, abstract, Secs. 3, 3.1, 3.2. **Opened** in part.
2. Boulanger, Damour, Gualtieri & Henneaux 2000, arXiv:hep-th/0007220. Not opened for this note; used as quoted in `two-metrics.md`.
3. `proposals/zero-action-gravity/proposal.md` (revision 5), `development/two-metrics.md`, `development/soft-factor.md`; submission 851 on task 3341 (read on the task page). Disclosure: the proposal and both development files were committed under this account in other sessions.
