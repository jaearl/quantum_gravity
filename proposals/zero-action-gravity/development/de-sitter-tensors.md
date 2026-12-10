# zero-action-gravity: tensor modes on de Sitter with the induced Weyl-squared term

- framework: zero-action-gravity, revision 4
- requirement: 5 (an expanding background with positive Λ); constraint cells: `tensor-modes`, `gw-speed`
- author: codinhood, 5 December 2026

## Result

For expansion rates H far below 1/ℓ:

1. **De Sitter space of any H solves the framework's equations**, with H fixed by the integration constant Λ and by nothing else.
2. **The massless tensor modes obey exactly the equation they obey in general relativity.** On de Sitter the fourth-order tensor equation of Einstein plus Weyl-squared gravity factorises [1, Eq. 5.5; 2, Eq. 31]; the Einstein factor is untouched. Speed c, no mass, no dispersion.
3. **Their amplitude changes by a factor 1 + (N₂/(5(N₁ − g))) H²ℓ² L**, L = ln(1/H²ℓ²) + O(1), from [2, Eq. 70] with the framework's coefficient. The factor is 1.25 H²ℓ²L for the hidden-scalar content and 1.47 H²ℓ²L for the ξ content. It reaches 1 per cent at Hℓ = 0.034 and 0.031 (H ≈ 3.4 and 3.7 × 10¹⁷ GeV). At the largest H that `tensor-modes` allows in single-field inflation, 4.7 × 10¹³ GeV, it is 7 × 10⁻¹⁰.
4. The second tensor mode of the fourth-order equation is not a state of the low-energy theory here: its mass is set by the zero of D₂, which sits at or above the cutoff.

**Requirement 5: I recommend "not met" → "partly".** `tensor-modes` and `gw-speed` keep their verdicts.

## Conventions

- Signature (−+++), c = ħ = 1, κ = 8πG. [1] writes the action as R/2κ − (γ/4κ) C² plus matter, γ a length squared [1, Eq. 1.1]. [2] writes R/2 − Λ − α² C² with κ = 1 [2, Eq. 14]. So γ = 4α².
- Flat space: [1, Eq. 3.6] reduces to □h = γ□□h, propagator denominator Q²(1 + γQ²) at Euclidean momentum Q. The framework's is Q² D₂ with D₂ = 1 − (N₂/(10(N₁ − g))) q L(q), q = Q²ℓ², L(q) = ln(1/q) + κ̄ + O(q) (`kernel_poles.py`; κ̄ = 1.43 for the hidden-scalar content, `development/soft-factor.md`). Hence

$$\gamma_{\rm eff}(Q) = -\frac{N_2\,\ell^2}{10\,(N_1-g)}\,L(Q^2\ell^2),$$

which is negative for Q ≪ 1/ℓ.
- Contents: Standard Model, three right-handed neutrinos, 70 minimal scalars (N₁ − g = 58, N₂ = 362); or no new field and Higgs ξ = −2.15 (39.6, 292; see `development/kernel-poles-g16.md` for −2.15 instead of −2.14).

## Calculation

**Step 1: the background.** The framework's equations are the tracefree part of δΓ/δg^μν = 0, with Γ the induced action. On a maximally symmetric space every covariant functional has δΓ/δg^μν ∝ g_μν, which has no tracefree part (attack 5, Sec. 2). So de Sitter space of any radius solves them, for the whole Γ and not only its Einstein term. The trace equation is absent; H² = Λ/3 with Λ an integration constant (`development/vacuum-term.md`). Independently, "the Weyl term does not contribute" to the background equations of any conformally flat Friedmann metric [1, Sec. II]. Whether the solution lasts is Step 5.

**Step 2: the tensor equation.** For H ≪ 1/ℓ the induced action is Einstein's plus Weyl² and R² terms whose coefficients vary only logarithmically; I treat γ as constant at the scale H. The transverse-traceless perturbation then obeys □h̄_ij − 2𝓗h̄′_ij = (γ/a²) □□h̄_ij [1, Eq. 3.6]. On de Sitter, a = −1/(Hη), z = −kη, the exact solution is h̄ = (μ_E + μ_W)/a with

$$\mu_E'' + \Big(1 - \frac{2}{z^2}\Big)\mu_E = 0,\qquad \mu_W'' + \Big(1 + \frac{1}{\gamma H^2 z^2}\Big)\mu_W = 0\qquad [1,\ \text{Eq. 5.5}],$$

and "the two 'Einstein' degrees of freedom … are the same as in standard inflation" [1, after Eq. 5.5]. [2, Eq. 31] gives the same factorisation, with solutions (1 + iz)e^{−iz} [2, Eq. 33]. The μ_E equation has no γ in it: the massless modes travel on the light cone of the de Sitter metric at every k, and freeze at horizon crossing as in general relativity. The R² term does not enter the tensor equation at this order, since δR vanishes for a transverse-traceless perturbation; it rescales the normalisation (Step 4).

**Step 3: the second mode.** A field of mass m on de Sitter has μ″ + (1 + (m²/H² − 2)/z²)μ = 0, so the Weyl mode has m² = 1/γ + 2H². With the framework's coefficient 1/γ_eff = −10(N₁ − g)/(N₂ℓ²L): −1.60/(ℓ²L) and −1.36/(ℓ²L) for the two contents. That is a formal value: |m²| is at the cutoff, where L is of order one and a constant γ no longer describes the kernel. [1] requires γ > 0, since otherwise the vector perturbation "would behave as a tachyon on flat spacetime" [1, Sec. V A]; the same sign governs the tensor mode. The framework's negative γ_eff is the known Euclidean zero of D₂ (attack 2); for contents meeting the condition it lies at q ≥ 1 (`kernel-poles-g16.md`: 1.02 and 1.00). So below the cutoff there is one tensor mode, and the issue of the zero just above the cutoff is the flat-space one already recorded, not a new one.

**Step 4: the amplitude.** Integrating out the second mode, [2] finds

$$\langle|\gamma_{\vec k}|^2\rangle = \frac{H^2}{k^3}\big(1 - 8H^2\alpha^2 + \dots\big) = \frac{H^2}{k^3}\big(1 - 2\gamma H^2 + \dots\big)\qquad [2,\ \text{Eq. 70}],$$

and notes that treating the Weyl term as a perturbation gives a correction of the same order [2, Sec. VII]. Inserting γ_eff:

$$\frac{P_t}{P_t^{\rm GR}} = 1 + \frac{N_2}{5\,(N_1-g)}\,H^2\ell^2\,L.$$

Two cautions. [2] derives Eq. 70 for α² > 0; using it at negative γ assumes the first-order term is analytic in γ, as it is in the perturbative treatment. And the constant in L is not fixed by a local calculation, so the coefficient of H²ℓ² is known up to an additive term of order N₂/(5(N₁ − g)).

The R² term multiplies the tensor action by its own factor 1 + O(H²ℓ²L), with a coefficient of order 144 F_R(0)/(N₁ − g) by my estimate (F_R(0) = Σ ½(ξ − 1/6)², attack 4): about 2.6 for the hidden-scalar content and 39 for the ξ content. I did not derive its sign under the unimodular rule. It leaves the conclusion at H ≤ 4.7 × 10¹³ GeV unchanged: below 10⁻⁷.

**Step 5: what is not shown.** (a) That de Sitter is stable: the spin-0 perturbations and the tensor mode above the cutoff are not analysed on this background. (b) Anything at Hℓ of order one, where the non-local kernel is needed. (c) A source for inflation, a scalar spectrum, or a value of r: the framework has none, so `tensor-modes` has nothing to compare.

```check
from math import log, sqrt, pi
G = 6.70883e-39                                   # GeV^-2
Mp = 1 / sqrt(G); Mred = Mp / sqrt(8 * pi)
alpha2 = 0.3; gamma = 4 * alpha2                  # [1] and [2]: gamma/4 = alpha^2
assert abs(8 * alpha2 - 2 * gamma) < 1e-12
H = 0.1; beta = -H * H * alpha2                   # index of the second mode: [2, Eq. 34] against [1]
assert abs(0.25 * (1 + 1 / beta) - (0.25 - 1 / (gamma * H * H))) < 1e-9
m2 = 1 / gamma + 2 * H * H                        # (m^2/H^2 - 2) = 1/(gamma H^2)
assert abs((m2 / H**2 - 2) - 1 / (gamma * H * H)) < 1e-9
assert abs(10 * 58 / 362 - 1.60) < 0.005 and abs(10 * 39.6 / 292 - 1.36) < 0.005
D2 = 1 - 362 / (10 * 58) * 0.1 * (log(10) + 1.429)
assert abs(D2 - 0.766) < 0.002                    # kernel-poles-g16.md: D2(0.1) = 0.766
H_max = sqrt(0.036 * 2.1e-9 * pi**2 / 2) * Mred   # P_t = 2H^2/(pi^2 Mred^2) = r A_s, r < 0.036
assert abs(H_max / 4.7e13 - 1) < 0.01
for N1g, N2, c_exp, Hl_exp, H_exp, corr_exp in ((58, 362, 1.25, 0.034, 3.4e17, 7.0e-10),
                                                (39.6, 292, 1.47, 0.031, 3.7e17, 5.7e-10)):
    c = N2 / (5 * N1g)
    l = sqrt(N1g / (12 * pi)) / Mp                # GeV^-1
    x = 1e-3
    for _ in range(60):
        x = 0.01 / (c * log(1 / x))               # c x ln(1/x) = 0.01
    xb = (H_max * l) ** 2
    assert abs(c - c_exp) < 0.01 and abs(sqrt(x) - Hl_exp) < 0.001
    assert abs(sqrt(x) / l / H_exp - 1) < 0.02 and abs(c * xb * log(1 / xb) / corr_exp - 1) < 0.02
FR0 = lambda Ns, xi: Ns * 0.5 * (xi - 1 / 6) ** 2
assert abs(144 * FR0(74, 0) / 58 - 2.6) < 0.1 and abs(144 * FR0(4, -2.15) / 39.6 - 39) < 1
```

## What it changes

- **`requirements.md`, row 5: "not met" → "partly" (recommended).** The row says "every calculation is about flat space, or on S⁴ for g" and asks for "the tensor-mode dispersion relation and a lasting positive-Λ solution from the induced tracefree equations". The dispersion relation is now given for H ≪ 1/ℓ, and the solution exists; that it lasts is not shown.
- **`scorecard/gw-speed.md`: verdict unchanged.** The cell can cite Step 2: on the one cosmological background treated, the helicity-2 modes move on the light cone of the metric that matter also sees.
- **`scorecard/tensor-modes.md`: verdict unchanged.** The framework predicts no r. What it adds is a statement of size: for any inflation model placed in it, the tensor amplitude differs from general relativity's by less than 10⁻⁷ at the largest H the bound allows.
- No kill condition fires.

## What was tried and not done

- Not done: the items of Step 5; the sign of the R² rescaling; power-law or slow-roll backgrounds, where [1] says the equation no longer splits but its solutions "behave similarly"; vector perturbations, which [1] finds cannot be ignored with a Weyl term.
- A_s = 2.1 × 10⁻⁹ and P_t = 2H²/(π² M̄²) are from memory, not from a source opened here; r < 0.036 is `constraints/tensor-modes.md`.
- The project checker was not run; the block runs in my own script.

## Sources

1. Deruelle, Sasaki, Sendouda & Youssef 2010, "Inflation with a Weyl term, or ghosts at work", arXiv:1012.5202. **Opened** (ar5iv): Eqs. 1.1, 1.2, Sec. II, Eq. 3.6, Sec. V A–B with Eqs. 5.5, 5.6.
2. Clunan & Sasaki 2009, "Tensor ghosts in the inflationary cosmology", arXiv:0907.3868. **Opened** (ar5iv): abstract, Eq. 14, Eqs. 31–34, Eqs. 69–70, Sec. VII.
3. `proposals/zero-action-gravity/proposal.md` (revision 4), `kernel_poles.py` (read), `attacks/codinhood-2.md`, `-4.md`, `-5.md`, `development/vacuum-term.md`, `development/soft-factor.md`, `requirements.md`. Disclosure: I wrote these.
