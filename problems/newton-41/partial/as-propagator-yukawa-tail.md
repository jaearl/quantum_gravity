# The asymptotic-safety spin-2 propagator of Bosma, Knorr & Saueressig has no 1/r³ term

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Bosma, Knorr & Saueressig 2019 [1] compute a non-perturbative graviton propagator in asymptotic safety and from it a quantum-corrected Newtonian potential. The survey cell cites two calculations of the potential from a non-perturbative asymptotic-safety propagator, and this is one of them. The other, Glaviano 2026, was not opened here. As published, [1] gives coefficient **0** for the Għ/(c³r²) term (the 1/r³ term of the potential), not 41/(10π):

1. **Computed here, from [1]'s fit.** With [1]'s parameterisation of its structure function, the spin-2 potential is exactly
   V^TT(r) = −(4/3)(G m₁m₂/r) [1 + c₊ e^(−√x₊ r) + c₋ e^(−√x₋ r)], with c₊ + c₋ = −1 (Planck units).
   x₊ and x₋ are the two roots that [1] prints in its binding-energy formula. They are real and positive for every w∞ > 0. At [1]'s plotted value w∞ = 0.1 the masses are √x₊ = 2.287 and √x₋ = 1.321 Planck masses, with c₊ = −0.934 and c₋ = −0.066. The correction relative to Newton is −1.2 × 10⁻⁷ at r = 10 ℓ_P, against +1.3 × 10⁻² for 41/(10π)(ℓ_P/r)². It has no power-law tail at all.
2. **Argued.** The same holds for [1]'s numerical solution itself, not just the fit: [1] says the structure function goes to a constant at low momenta. A form factor that is smooth in q² at q = 0 adds only terms that fall faster than any power of r. A 1/r³ term needs a ln q² term in the amplitude, that is q² ln q² relative to the tree-level 1/q². [1] says its identification k² = 1/G "may miss non-analytic contributions to $w(q^2)$" from the flow to the infrared.
3. **Computed here, a scale.** If the spin-2 propagator alone had to carry the whole term, its structure function would need w(q²) ⊃ β ln q² with β = 123/(160π) = 0.245 in Planck units. That is larger than [1]'s whole low-momentum value w(0) = κ + w∞ = 0.108 at w∞ = 0.1. This is only a size: in effective field theory, 41/(10π) also comes from vertex, triangle and box diagrams.

So this route, as published, is blocked for newton-41 by construction, not by a disagreement. It evaluates the fixed-point propagator at k² = 1/G. The 1/r³ term comes from massless loops below that scale, which a k → 0 flow would have to keep.

## Read in the source
- [1] (TeX e-print v2), Eq. Vrdef: V(r) = −(1/2m₁)(1/2m₂)∫d³q/(2π)³ e^{iq·r} M. Eq. Mamplitude: M^TT = (64πG/3) m₁²m₂² G^TT(q²). In general relativity M = 16πG m₁²m₂²/q², so the spin-2 part alone is 4/3 of Newton's potential (computed from the two equations). The spin-0 part is left out: "This analysis is beyond the scope of this work and will be presented elsewhere" (footnote to Eq. Mamplitude).
- [1], Eq. Gammaans: Γ_k = (1/16πG_k)∫√g[−R + 2Λ_k + C W_k(Δ) C]. Eq. fsprop: G^TT(q²) = (q² + 2q⁴W_k(q²))⁻¹. The flow of w is "evaluated in the conformally reduced setting". At the fixed point it has a free constant w∞, and "This freedom constitutes an artefact of the conformally reduced approximation".
- [1], after Fig. prop: "The structure function interpolates between a constant for low momenta" and the large-momentum form w∞ + ρ/q²; ρ ≈ 0.0149. Eq. wfit: w ≈ ρ/(ρ/κ + q²) + w∞, κ ≈ 0.00817. Regulator R(z) = e^{−z}; the fixed point is g* = 0.374, λ* = 0.285.
- [1], potential section: "$k^2$ should be identified with the observed value for Newton's coupling $G^{-1}$". Next, "this procedure may miss non-analytic contributions to $w(q^2)$". Fig. mainresult uses w∞ = 0.1 and m₁ = m₂ = G = 1: "For distances larger than the Planck scale the classical and quantum Newtonian potentials essentially coincide". The binding energy formula E_b^TT = (2/3w∞)(1 + ρ/(κ√(x₊x₋)))/(√x₊ + √x₋) G m₁m₂ is followed by the sentence "Generically, any positive structure function will lead to complex mass-poles".

## Computed here
Units ħ = c = G = 1, so k = 1 and q is in Planck masses.

1. **Poles.** With s = q² and [1]'s fit, 1 + 2s w(s) = 0 becomes 2w∞κ s² + (κ + 2(w∞ + κ)ρ) s + ρ = 0. Its roots are s = −x₊ and −x₋, with x± exactly as [1] prints them. As a function of w∞ the discriminant (κ + 2(w∞+κ)ρ)² − 8w∞κρ has its minimum at w∞ = κ(1 − 2ρ)/(2ρ) = 0.266, where it equals 8κ²ρ > 0. So for [1]'s fit the roots are real for every w∞ > 0, not complex. Both are positive, because their sum and product are positive.
2. **Partial fractions.** G^TT = (ρ/κ + s)/(2w∞ s (s + x₊)(s + x₋)) = 1/s + c₊/(s + x₊) + c₋/(s + x₋). The residue at s = 0 is ρ/(2w∞κ x₊x₋) = 1 exactly, because x₊x₋ = ρ/(2w∞κ). Then c± = (ρ/κ − x±)/(−x± · 2w∞(x∓ − x±)), and c₊ + c₋ = −1 because G^TT falls as 1/s² at large s. The Fourier transform gives the V^TT of the Claim. As r → 0 the bracket vanishes (1 + c₊ + c₋ = 0), so V^TT(0) = (4/3)(c₊√x₊ + c₋√x₋) is finite.
3. **Reproduces [1].** E_b = −V^TT(0) = (8/3π)∫₀^∞ dq/(1 + 2q²w(q²)). The integral computed two ways agrees with [1]'s closed form, to 10⁻⁸ by partial fractions and to 10⁻⁴ numerically: 2.9643 at w∞ = 0.1, 9.3306 at 0.01 and 0.9412 at 1. This confirms the reading of the normalisations above.
4. **Tail.** At w∞ = 0.1: x₊ = 5.2288, x₋ = 1.7439, c₊ = −0.9343, c₋ = −0.0657. V^TT/(−4/(3r)) − 1 = −0.112 at r = 1, −9.9 × 10⁻⁵ at r = 5, −1.2 × 10⁻⁷ at r = 10. With w∞ = 0 there is one pole, x = ρ/(κ(1 + 2ρ)) = 1.771 (mass 1.331).
5. **Log needed (scale only).** ∫d³q/(2π)³ e^{iq·r} ln q² = −1/(2πr³). So a term −2β ln q² in G^TT adds −(16/3)β G²m₁m₂/r³ to V^TT. Setting this equal to −(41/10π)G²m₁m₂/r³ gives β = 123/(160π) = 0.2447.

```check
import math
import numpy as np
rho, kap = 0.0149, 0.00817
def roots(wi):
    b = kap + 2 * (wi + kap) * rho
    d = b * b - 8 * wi * kap * rho
    return (b + math.sqrt(d)) / (4 * wi * kap), (b - math.sqrt(d)) / (4 * wi * kap), d
def w(s, wi):
    return rho / (rho / kap + s) + wi
def eb_paper(wi):
    xp, xm, _ = roots(wi)
    return (2 / (3 * wi)) * (1 + rho / (kap * math.sqrt(xp * xm))) / (math.sqrt(xp) + math.sqrt(xm))
def eb_pf(wi):
    xp, xm, _ = roots(wi)
    a = (rho / kap - xp) / (2 * wi * (xm - xp))   # 1/(1+2sw) = a/(s+xp) + b/(s+xm)
    b = (rho / kap - xm) / (2 * wi * (xp - xm))
    return 8 / (3 * math.pi) * (a * math.pi / (2 * math.sqrt(xp)) + b * math.pi / (2 * math.sqrt(xm)))
def eb_num(wi):
    t = np.linspace(0.0, 1.0, 400001)[:-1]
    q = t / (1 - t)
    f = 1 / (1 + 2 * q * q * w(q * q, wi)) / (1 - t) ** 2
    return 8 / (3 * math.pi) * float(np.sum((f[1:] + f[:-1]) / 2) * (t[1] - t[0]))
for wi, target in ((0.1, 2.9643), (0.01, 9.3306), (1.0, 0.9412)):
    near(eb_paper(wi), target, rel=1e-4)
    near(eb_pf(wi), eb_paper(wi), rel=1e-8)
    near(eb_num(wi), eb_paper(wi), rel=1e-4)
# roots are zeros of 1 + 2 s w(s); real for all w_inf > 0
xp, xm, d = roots(0.1)
assert abs(1 + 2 * (-xp) * w(-xp, 0.1)) < 1e-9 and abs(1 + 2 * (-xm) * w(-xm, 0.1)) < 1e-9
wmin = kap * (1 - 2 * rho) / (2 * rho)
near(wmin, 0.266, rel=2e-3)
near(roots(wmin)[2], 8 * kap ** 2 * rho, rel=1e-9)
assert min(roots(v)[2] for v in np.logspace(-4, 3, 3000)) > 0
near(xp, 5.2288, rel=1e-4); near(xm, 1.7439, rel=1e-4)
near(math.sqrt(xp), 2.287, rel=1e-3); near(math.sqrt(xm), 1.321, rel=1e-3)
# residues
c0 = (rho / kap) / (2 * 0.1 * xp * xm)
cp = (rho / kap - xp) / (-xp * 2 * 0.1 * (xm - xp))
cm = (rho / kap - xm) / (-xm * 2 * 0.1 * (xp - xm))
near(c0, 1.0, rel=1e-12); near(cp + cm, -1.0, rel=1e-12)
near(cp, -0.9343, rel=1e-3); near(cm, -0.0657, rel=2e-3)
def rel(r):
    return cp * math.exp(-math.sqrt(xp) * r) + cm * math.exp(-math.sqrt(xm) * r)
near(rel(1.0), -0.1125, rel=1e-3); near(rel(5.0), -9.92e-5, rel=1e-3); near(rel(10.0), -1.209e-7, rel=1e-3)
near((4 / 3) * (cp * math.sqrt(xp) + cm * math.sqrt(xm)), -eb_paper(0.1), rel=1e-8)
near(41 / (10 * math.pi) / 100, 0.01305, rel=1e-3)
near(rho / (kap * (1 + 2 * rho)), 1.771, rel=1e-3)
near(kap + 0.1, 0.108, rel=1e-2)
near(41 / (10 * math.pi) * 3 / 16, 123 / (160 * math.pi), rel=1e-12)
near(123 / (160 * math.pi), 0.2447, rel=1e-3)
```

## What it assumes
- [1]'s parameterisation (Eq. wfit) stands in for its numerical fixed function in items 1, 3 and 4. [1] says the fit is "with very high precision"; the plotted solution was not digitised here. Item 2 uses only [1]'s statement that the function goes to a constant at low momenta.
- [1]'s choices: the spin-2 channel only, the conformally reduced flow for w, the free constant w∞, the regulator e^{−z} and k² = 1/G. The potential is from one-graviton exchange between static masses, with no vertex, triangle or box form factors.
- Coefficient 0 here means within [1]'s construction. It is not a statement about what a complete asymptotic-safety flow to k → 0 would give.

## What it leaves open
- The spin-0 channel. [1] defers it to a companion paper, which was not opened here.
- Whether a flow of W_k down to k → 0 produces the ln q² term and with what coefficient. Item 3 gives only the size a spin-2-only account would need. Satz, Codello & Mazzitelli's 43/(30π) (cited in the survey cell) is the one flow result for the vacuum-polarisation part.
- The sign of c±: both residues are opposite in sign to the massless pole. Whether that makes the massive states ghosts in [1]'s theory needs the Lorentzian continuation, which [1] leaves aside: "While it would be interesting to extend the analysis of the pole-structure to the complex plane, this is beyond the scope of this letter."
- The survey cell also cites Glaviano 2026 (arXiv:2606.13098), where, as the cell reports it, the would-be 1/r³ term from the propagator cancels. That paper was not opened here. Whether its mechanism differs from the analyticity argument of item 2 is open.

## Sources
1. Bosma, Knorr & Saueressig 2019, "Resolving Spacetime Singularities within Asymptotic Safety", arXiv:1904.04845v2, Phys. Rev. Lett. 123, 101301 (journal reference from the arXiv abstract page). **Opened** (TeX e-print, whole letter): Eqs. Vrdef, Mamplitude, Gammaans, fsprop, wflow, eq.asymptotics, wfit, the binding-energy formula, footnotes, Figs. prop and mainresult.
2. `survey/asymptotic-safety/newton-quantum-correction.md` (this repository): its sources 4 (Glaviano 2026) and 7 (Satz, Codello & Mazzitelli 2010) as quoted there. **Not opened** in this run.
3. Giacchini 2017, "On the cancellation of Newtonian singularities in higher-derivative gravity", Phys. Lett. B 766, 306 (cited by [1] for the general finiteness statement). **Not opened.**
