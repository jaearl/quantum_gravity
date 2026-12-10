# Does the induced 1/ℓ⁴ vacuum term gravitate? For zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3132

## Result

1. **The 1/ℓ⁴ term stays out of the field equations**, from the matter loops and from the metric's own loop. At fixed volume element the zero-curvature term of any one-loop trace is a number times ∫ω d⁴x, which no allowed variation of the metric changes. Its size for the two contents is 3.0 × 10⁷³ and 2.2 × 10⁷⁵ GeV⁴ in magnitude, 10¹²⁰ and 10¹²² times the measured ρ_Λ; none of it gravitates. Kill condition 5, as worded ("the 1/ℓ⁴ term gravitating after all"), does not fire.

2. **What does gravitate is any change of vacuum energy.** The tracefree equations with conservation give one constant of motion,

$$
\Lambda_{\rm eff} = \tfrac14\left(R + 8\pi G\,T\right)\ \text{evaluated with the vacuum part removed},\qquad G_{\mu\nu} + \Lambda_{\rm eff}\,g_{\mu\nu} = 8\pi G\,T^{\rm exc}_{\mu\nu}
$$

and when the vacuum energy drops by ΔV in a phase transition, Λ_eff drops by 8πGΔV, exactly as in general relativity. The electroweak transition alone is ΔV = m_H²v²/8 = 1.19 × 10⁸ GeV⁴, 4.7 × 10⁵⁴ times ρ_Λ.

3. **Padilla & Saltas's objection therefore holds, in this form.** The value of the constant before the transition must equal 8πGΔV to 55 digits for today's Λ to come out, and ΔV changes at each order of the matter loops. That is a retuning order by order, of an initial condition rather than of a coupling. The framework removes the piece that is constant for all time and leaves the rest of the problem where general relativity has it.

4. **For the test:** the weak pass (the measured Λ is admitted as a free number) is now derived for this rule at one loop; the strong pass is not approached.

## Conventions

- Signature (−, +, +, +) in this file; ħ = c = 1. √−g = ω fixed; allowed variations are traceless, g^{μν}δg_μν = 0.
- Proper-time cutoff s ≥ ℓ² (rule 2). ℓ = ℓ_P √((N₁ − g)/12π).
- "Vacuum part" of T_μν: any piece −ρ_v g_μν. T^exc is the rest.
- Contents: (a) Standard Model, three right-handed neutrinos, 70 minimal scalars, g = 16 (98 bosonic and 96 fermionic states, N₁ − g = 58); (b) no new field, Higgs ξ = −2.15 (28 and 96, N₁ − g = 39.6; `development/kernel-poles-g16.md`, Result 2).

## Calculation

**Step 1: the matter loops.** For one bosonic state the proper-time integral with the leading heat-kernel term (4πs)⁻² ∫√g gives

$$
\Gamma \supset -\frac12\int_{\ell^2}^\infty\frac{ds}{s}\,\frac{1}{(4\pi s)^2}\int\!\sqrt{g}\,d^4x = -\frac{1}{64\pi^2\ell^4}\int\!\omega\,d^4x
$$

with the opposite sign per fermionic state (Euclidean; my normalisation, standing in for the proposal's [1, Eq. 18], which I did not reopen). The net count is +2 for (a) and −68 for (b). The integrand does not contain the metric once √g = ω.

**Step 2: the metric's loop.** The one-loop term is ½ Tr ln of the induced kernel on traceless fluctuations, minus the ghosts of transverse diffeomorphisms. For any function F of a covariant operator Δ on the background ḡ, the term of zeroth order in curvature is

$$
{\rm Tr}\,F(\Delta)\big|_{R^0} = {\rm tr}\,\mathbb 1\int\!\sqrt{\bar g}\,d^4x\int\!\frac{d^4k}{(2\pi)^4}F(k^2)
$$

again a number times ∫ω. This holds for the non-local kernel Δ D₂(Δ) as well as for a Laplacian, and the count of modes does not matter. **Assumed:** the regulator is built from metrics of fixed volume element, as rule 2 states. A regulator that breaks this (a cutoff on coordinate momentum, say) would generate a term in the tracefree equations.

**Step 3: the constant of motion.** Tracefree equations: R_μν − ¼g_μν R = 8πG(T_μν − ¼g_μν T) + curvature-squared terms, dropped here. A vacuum part −ρ_v g_μν cancels on the right. With ∇^μT_μν = 0 and the Bianchi identity, ∂_μ(R + 8πGT) = 0. In a homogeneous universe this reads

$$
\dot H = -4\pi G(\rho + p),\qquad \frac{d}{dt}\left(3H^2 - 8\pi G\rho_{\rm exc}\right) = 0\ \text{ while } \rho_v \text{ is constant}
$$

so Λ_eff = 3H² − 8πGρ_exc is fixed by the initial data, whatever ρ_v is.

**Step 4: a transition.** If ρ_v falls by ΔV and the energy goes into radiation, ρ_exc rises by ΔV at fixed H, so Λ_eff falls by 8πGΔV. The check block integrates this.

**Step 5: against the source.** [1] argues that Λ in general relativity and the constant λ₀ of unimodular gravity are equally "unstable against changing the effective field theory description of matter" [1, Sec. II], and that the cosmological constant is the "boundary value" of the Lagrange multiplier, which matter loops shift. Steps 3–4 agree: the constant must absorb whatever the final vacuum energy is. Where this file differs in emphasis: a contribution that never changes, like step 1's, has no observable consequence at all in this rule, so it need not be cancelled. [1, Sec. III] also argues that the quantum theory can be defined to agree with general relativity to arbitrarily high momenta; the proposal's rule, with no bare action, is one of the "different quantum theories" in their sense.

```check
import math
# Step 1: the proper-time integral, numerically (substitute s = l^2 / u, u in (0, 1])
n = 20000; h = 1.0 / n
integral = sum(((k + 0.5) * h) ** 1 * h for k in range(n))            # int_0^1 u du = int_{1}^inf ds / s^3 (l = 1)
assert abs(integral - 0.5) < 1e-9
per_state = 0.5 * integral / (16 * math.pi ** 2)
assert abs(per_state - 1 / (64 * math.pi ** 2)) < 1e-12
# sizes
mP = 1.220890e19                                                       # GeV
rhoL = (2.24e-12) ** 4                                                 # GeV^4, constraints/cosmological-constant.md
for net, N1g, rho, ratio in [(98 - 96, 58, 2.97e73, 1.18e120), (28 - 96, 39.6, 2.17e75, 8.6e121)]:
    inv_l4 = (mP * math.sqrt(12 * math.pi / N1g)) ** 4
    val = abs(net) * per_state * inv_l4
    assert abs(val / rho - 1) < 0.01 and abs(val / rhoL / ratio - 1) < 0.02
dV = 125.25 ** 2 * 246.22 ** 2 / 8                                     # GeV^4, tree-level Higgs potential depth
assert abs(dV / 1.189e8 - 1) < 1e-3 and abs(dV / rhoL / 4.72e54 - 1) < 0.01
assert math.ceil(math.log10(dV / rhoL)) == 55
# Steps 3-4: integrate dH/dt = -4 pi G (rho + p) for radiation, units 8 pi G = 1; rho_v never enters
def evolve(H, rho_r, t, steps=200000):
    dt = t / steps
    for _ in range(steps):
        dH = -0.5 * (4 / 3) * rho_r; drho = -4 * H * rho_r                # midpoint step
        Hm, rm = H + 0.5 * dt * dH, rho_r + 0.5 * dt * drho
        H, rho_r = H + dt * (-0.5 * (4 / 3) * rm), rho_r + dt * (-4 * Hm * rm)
    return H, rho_r
H0, r0 = 1.0, 2.4
lam0 = 3 * H0 ** 2 - r0
H1, r1 = evolve(H0, r0, 0.5)
assert abs((3 * H1 ** 2 - r1) - lam0) < 1e-8                           # constant of motion
dVt = 0.3                                                              # vacuum energy released into radiation
H2, r2 = evolve(H1, r1 + dVt, 0.5)
assert abs((3 * H2 ** 2 - r2) - (lam0 - dVt)) < 1e-8                   # Lambda_eff fell by 8 pi G dV
```

## What it changes

- "The 1/ℓ⁴ term … drops out at fixed √−g; Λ is an integration constant" stands, and extends to the metric's loop. The proposal should add: "Changes of vacuum energy gravitate as in general relativity; the constant must be set against the final vacuum energy to 55 digits for the electroweak transition alone. The rule removes only the part that never changes."
- Kill condition 5 should be reworded, since its present wording cannot fire while the regulator respects the fixed volume element: "a regulator-independent definition of rule 2 in which the fixed volume element cannot be maintained".
- **Scorecard.** `scorecard/cosmological-constant.md` is consistent. Its route to partial (the term shown absent with the metric at one loop, coefficient computed) is met by steps 1–2, for the weak pass only. Its route to in-tension has two limbs: "regenerating a gravitating vacuum term" does not happen; "the integration constant needing retuning at each order" does, in the sense of result 3. Because the test's weak pass asks only that the measured value be admitted, I read this as support for **partial**, with result 3 stated in the cell; the coordinator decides.

## What was tried and not done

- Done: the constant of motion and its jump, by numerical integration.
- Not done: the curvature-squared terms in step 3; an explicit metric-loop trace (step 2 is the structure of its leading term, not a full evaluation); the trace anomaly's part in R + 8πGT; whether a physical cutoff can respect the fixed volume element at all (kill condition 4 territory).

## Sources

1. Padilla & Saltas 2015, "A note on classical and quantum unimodular gravity", arXiv:1409.3573. **Opened** (ar5iv): abstract, Secs. I–II in full, Sec. IV; Sec. III searched only.
2. `proposals/zero-action-gravity/proposal.md` (revision 3), rules 1–3, "Cosmological term", kill condition 5; `scorecard/cosmological-constant.md`; `constraints/cosmological-constant.md`.

Disclosure: I wrote the seven attacks and the scorecard cell.
