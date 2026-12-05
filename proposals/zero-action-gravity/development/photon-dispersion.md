# zero-action-gravity: the photon's dispersion relation with the proper-time cutoff

- framework: zero-action-gravity, revision 4
- requirement: 6 (Lorentz invariance shown, not assumed); constraint cell: `lorentz-violation-photons`
- author: codinhood, 5 December 2026

## Result

In flat space, at the order at which the framework is defined:

1. **Matter loops (derived).** With each charged loop cut in proper time at s ≥ ℓ² (rule 2), the photon's quadratic action is ¼ F_μν [1 + Π(−□)] F^μν with

$$\Pi(Q^2)=\frac{e^2}{2\pi^2}\sum_{\rm Dirac}q_f^2\!\int_0^1\!dt\,t(1-t)\,E_1\!\big(\ell^2[m_f^2+t(1-t)Q^2]\big)+\frac{e^2}{16\pi^2}\sum_{\rm scalars}q_s^2\!\int_0^1\!dt\,(1-2t)^2E_1\!\big(\ell^2[m_s^2+t(1-t)Q^2]\big).$$

It is transverse and depends on Q² alone. ℓ enters only inside a function of Q².
2. **One induced-graviton loop (argued).** Every vertex contains the photon only through F_μν, so this self-energy is transverse for any regulator. It is a function of Q² alone **if** the metric loop is cut off in an O(4)-invariant way, which rule 2 does not define and assumption 2 assumes. The integral does not converge without such a cut. Its size is 12/(N₁ − g) = 0.2 times an uncomputed number: a constant rescaling of the charge.
3. **Dispersion relation.** Q²[1 + Π(Q²)] = 0 has the root Q² = 0 at every energy, and 1 + Π > 0 for Q² ≥ 0. A real photon travels at c whatever its energy: no delay at any order in E/E_QG, so the limits of `constraints/lorentz-violation-photons.md` (E_QG,1 > 8.2 and 9.0 Planck energies; E_QG,2 > 5.7 × 10⁻⁸) are met with nothing to compare.

**I recommend `lorentz-violation-photons` moves from consistent to partial, and requirement 6 from "not met" to "partly"**: the dispersion relation is derived for matter loops with the framework's own cutoff; for the metric loop the invariance is still an assumption, and no structure realising the cutoff is given. The coordinator decides.

## Conventions

- Euclidean momentum Q, Q² = −ω² + k² after continuation; ħ = c = 1; photon field normalised to ¼F² at tree level; e² = 4πα.
- E₁(x) = ∫_x^∞ du e^{−u}/u = ∫_{ℓ²}^∞ (ds/s) e^{−sx/ℓ²}.
- Heat kernel of Δ = −D² + m² + E at second order in the background [1, as transcribed in attack 4 and `kernel_poles.py`]: Tr e^{−sΔ} ⊃ (e^{−sm²}/16π²) ∫ tr[Ω_μν f_Ω(−s□) Ω^μν + E f_U(−s□) E], with f(x) = ∫₀¹ dt e^{−xt(1−t)}, f_Ω = (1 − f)/(2x), f_U = f/2.
- 1/ℓ = 0.806 Planck energies = 9.84 × 10¹⁸ GeV for the hidden-scalar content.

## Calculation

**Step 1: a complex scalar of charge q.** Ω_μν = −ieqF_μν, E = 0, and the effective action is −∫ds/s Tr e^{−sΔ}. So

$$\Gamma\supset\frac{e^2q^2}{16\pi^2}\int_{\ell^2}^\infty\frac{ds}{s}e^{-sm^2}\!\int\!F_{\mu\nu}f_\Omega(-s\Box)F^{\mu\nu}.$$

Integrating by parts in t, f_Ω(x) = ¼∫₀¹ dt (1 − 2t)² e^{−xt(1−t)}. The s integral then gives E₁, which is the second term of the Result. At Q = 0, f_Ω = 1/12 and Π = (e²q²/48π²) E₁(m²ℓ²): the textbook (α/12π) ln(1/m²ℓ²).

**Step 2: a Dirac fermion.** Δ = −D² + m² + (eq/2)σ^μν F_μν on four components: tr Ω² = −4e²q²F², tr E² = 2e²q²F², and the effective action is +½∫ds/s Tr e^{−sΔ}. The bracket is ½(f − 4f_Ω) e²q² F² = e²q²F² ∫₀¹ dt 2t(1 − t) e^{−xt(1−t)}, which gives the first term. At Q = 0: (e²q²/12π²) E₁(m²ℓ²), the textbook (α/3π) ln(1/m²ℓ²). The W loop has the same structure with other weights and is not written out.

**Step 3: why it is invariant.** The cutoff acts on the proper time of the covariant operator Δ. The expansion of Tr e^{−sΔ} in the background is built from F_μν and □ alone, so the result is gauge invariant and Lorentz invariant term by term, at every order in F, before the s integral is done. The cutoff then restricts s, a scalar. Nothing in the construction refers to a frame.

**Step 4: numbers.** For the electron, m²ℓ² = 2.7 × 10⁻⁴⁵ and Π(0) = 0.079; for the three charged leptons 0.216 (with α = 1/137 throughout; leading order). At Q ≫ m, Π falls as (α/3π) ln(1/Q²ℓ²) and tends to zero for Qℓ ≫ 1: with this cutoff there is no Landau pole on the Euclidean axis. Π(Q²) > 0 for Q² ≥ 0, so 1 + Π has no zero there: no tachyonic photon. For timelike Q² below −4m² the argument of E₁ turns negative and Π has the usual pair-production cut; that is absorption off the light cone, not a change of speed on it.

**Step 5: on the light cone.** A free photon has Q² = 0 exactly, whatever ω. Its self-energy is Π(0), a number, absorbed in the charge. So ω = k for 1 eV and for 7 TeV alike; group velocity 1; the delay over any distance is zero. The cutoff changes off-shell exchange at Q ≈ 1/ℓ, not propagation.

**Step 6: one induced-graviton loop.** The action is −¼∫√g g^μα g^νβ F_μν F_αβ, and F = dA does not involve the metric. Every vertex with photons and metric fluctuations therefore contains A only through F. After the metric fluctuation and the internal photon are integrated, the external photon's two-point function is F_μν(Q) K^μν,ρσ(Q) F_ρσ(−Q): transverse for any integrand (**derived**). If the propagators and the region of loop momenta are O(4)-covariant, K is built from δ_μν and Q_μ, and both structures it allows reduce to F² times a function of Q², because (Q^μF_μν)² = ½Q²F² (check block). The induced propagator is covariant: D₂ and D₀ depend on Q² only (`kernel_poles.py`). The region of integration is **assumed** covariant: rule 2 says nothing about the metric loop's cutoff, and the framework "claims nothing at |Q| ≥ 1/ℓ".

That cut is needed. Both vertices carry one power of external and one of internal photon momentum, and D₂ tends to a constant at large Q (q𝓛_C(q) tends to a constant), so the loop behaves as GQ²∫d⁴k/k²: quadratically divergent. Cut at |k| = 1/ℓ it is of order (16πG/16π²)(1/ℓ²) = G/(πℓ²) = 12/(N₁ − g) times a number: 0.2 times a number for the hidden-scalar content, a 1/N correction to the charge. Its Q dependence is of relative order GQ², which is 10⁻³¹ at 7 TeV, and is irrelevant at Q² = 0. The number is not computed: in Einstein gravity it depends on the gauge, as the literature on gravitational corrections to gauge couplings found (from memory, not opened).

```check
from math import pi, log, exp, sqrt
def E1(x):
    if x < 1:
        s, term = -0.5772156649015329 - log(x), 1.0
        for k in range(1, 40):
            term *= -x / k
            s -= term / k
        return s
    b = x + 1.0; c = 1e300; d = 1 / b; h = d            # continued fraction
    for i in range(1, 200):
        a = -i * i; b += 2
        d = 1 / (a * d + b); c = b + a / c
        h *= c * d
    return h * exp(-x)
assert abs(E1(1.0) - 0.2193839) < 1e-6 and abs(E1(0.1) - 1.8229240) < 1e-6
quad = lambda g, n=2000: sum(g((i + 0.5) / n) for i in range(n)) / n
f = lambda x: quad(lambda t: exp(-x * t * (1 - t)))
fO = lambda x: (1 - f(x)) / (2 * x)
for x in (0.3, 2.0, 15.0):                               # the two rewritings of Steps 1 and 2
    assert abs(fO(x) - 0.25 * quad(lambda t: (1 - 2 * t) ** 2 * exp(-x * t * (1 - t)))) < 1e-6
    assert abs(0.5 * (f(x) - 4 * fO(x)) - quad(lambda t: 2 * t * (1 - t) * exp(-x * t * (1 - t)))) < 1e-6
assert abs(fO(1e-4) - 1 / 12) < 1e-5 and abs(0.5 * (1 - 4 / 12) - 1 / 3) < 1e-12
alpha = 1 / 137.036; e2 = 4 * pi * alpha
inv_l = sqrt(12 * pi / 58) * 1.220890e19                 # GeV
assert abs(inv_l / 9.84e18 - 1) < 0.002
Pi = lambda m, Q: e2 / (2 * pi ** 2) * quad(lambda t: t * (1 - t) * E1((m * m + t * (1 - t) * Q * Q) / inv_l ** 2), 400)
me, mmu, mtau = 0.51099895e-3, 0.1056584, 1.77686
assert abs((me / inv_l) ** 2 / 2.7e-45 - 1) < 0.02
assert abs(Pi(me, 0) - alpha / (3 * pi) * E1((me / inv_l) ** 2)) < 1e-6 and abs(Pi(me, 0) - 0.079) < 0.0005
assert abs(Pi(me, 0) + Pi(mmu, 0) + Pi(mtau, 0) - 0.216) < 0.001
Q = 7e3                                                  # GeV, Euclidean; m << Q << 1/l
assert abs(Pi(me, Q) - alpha / (3 * pi) * (log(inv_l ** 2 / Q ** 2) - 0.5772156649 + 5 / 3)) < 2e-4
assert 0 < Pi(me, 30 * inv_l) < Pi(me, 3 * inv_l) < Pi(me, 0.3 * inv_l) < Pi(me, Q) < Pi(me, 0)
# (Q.F)^2 = Q^2 F^2 / 2 for F = Q ^ eps (Euclidean)
q, ep = (0.3, -1.1, 0.7, 2.0), (1.3, 0.2, -0.5, 0.9)
F = [[q[i] * ep[j] - q[j] * ep[i] for j in range(4)] for i in range(4)]
F2 = sum(F[i][j] ** 2 for i in range(4) for j in range(4))
qF = [sum(q[i] * F[i][j] for i in range(4)) for j in range(4)]
assert abs(sum(v * v for v in qF) - 0.5 * sum(v * v for v in q) * F2) < 1e-9
assert abs(16 * pi * (12 * pi / 58) / (16 * pi ** 2) / pi - 12 / 58) < 1e-12 and abs(12 / 58 - 0.207) < 0.001 and 6.70883e-39 * 7e3 ** 2 < 1e-30
```

## What it changes

- **`scorecard/lorentz-violation-photons.md`: consistent → partial (recommended).** Its sentence "the photon's dispersion relation is derived nowhere in the repository" no longer holds for matter loops. Its route to partial asked for the metric-loop self-energy "shown to depend on Q² only": Step 6 shows this follows from one stated assumption and is not otherwise available at this order. If that is judged insufficient the cell stays consistent with a stronger basis.
- **`requirements.md`, row 6: "not met" → "partly" (recommended).** Gauge invariance and Lorentz invariance of the matter-induced photon action are shown, not assumed. Not shown: the same for the metric loop, the Ward identity for volume-preserving diffeomorphisms, and kill condition 4.
- **The proposal** can say that the proper-time cutoff removes the Landau pole from the Euclidean axis.
- No kill condition fires.

## What was tried and not done

- Not done: the W loop's weights; the coefficient of the graviton loop; anything on a curved or thermal background (the cosmic backgrounds change photon propagation in the ordinary way); parity-odd terms and birefringence, which need chiral couplings at two loops; higher orders in α.
- **Kill condition 4 is untouched.** The calculation shows the rule is invariant, not that a physical structure at ℓ implements it. A proper-time cutoff is not a restriction on physical momenta: the regulated propagator e^{−ℓ²(p²+m²)}/(p² + m²) grows for timelike p beyond 1/ℓ, which is why the framework claims nothing there.
- No paper was opened; [1] is used as transcribed in the repository. The project checker was not run; the block runs in my own script.

## Review notes

1. (Coordinator, 5 December 2026.) Ruling on the held question: partial, and requirement 6 partly. The cell's written route asked for the metric-loop self-energy shown to depend on Q² only; that part rests on assumption 2 (a covariant cut for the metric loop), named in the cell's basis. The same pattern, a matter part derived with the framework's own cutoff and a metric part assumed, scored partial for `bh-entropy` and `hawking-temperature`, and is applied the same way here. Checked: the Q = 0 limits are the standard (α/12π) and (α/3π) logarithms for a complex scalar and a Dirac fermion; the check block passes the project checker.

2. (Coordinator, 5 December 2026; independent audit.) Corrected a factor π: (16πG/16π²)(1/ℓ²) = G/(πℓ²) = 12/(N₁ − g), which is 0.21 for the hidden-scalar content, not 0.07 (Result 2 and Step 6; check block updated). Nothing depended on it: it multiplies an uncomputed number. A qualification on Step 4's "no Landau pole on the Euclidean axis": it is true of the regulated expression, but the region it concerns, Qℓ ≳ 1, is where assumption 2 says the framework claims nothing, and below 1/ℓ the hypercharge Landau pole was never reached; the W loop, which enters with the opposite sign, was not computed. The proposal should state it as a property of the regulator, not as a physical prediction.

## Sources

1. Codello & Zanusso 2012, arXiv:1203.2034, the second-order heat-kernel form factors: **not reopened**; as transcribed in `attacks/codinhood-4.md` and `kernel_poles.py` (read).
2. `proposals/zero-action-gravity/proposal.md` (revision 4: rules 1, 2, assumptions 2, 5, kill condition 4), `requirements.md`, `scorecard/lorentz-violation-photons.md`, `constraints/lorentz-violation-photons.md` (as quoted in the cell). Disclosure: I wrote the proposal, the attack and the cell.
