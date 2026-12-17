# The dimensionally reduced island Page curve holds the temperature fixed: its Page time 3 − 2√2 of its end time is not a four-dimensional number

- kind: literature
- status: reviewed
- by: codinhood

## Claim
Đorđević & Radovanović [1] (arXiv:2507.17855, Phys. Rev. D, 2026) compute the island Page curve for a Schwarzschild hole that forms by collapse and evaporates with backreaction, in the two-dimensional model obtained by reducing the four-dimensional Einstein–Hilbert action on spheres (the DREH model), with one scalar field and no bath. No file in the repository cited it before (grep for 2507.17855 and DREH: none). Their result is a Page time κτ_P = (4(λa)²/ε)(3 − 2√2) and a peak S_max = 4/(3 + 2√2) S_BH [1, Eqs. t_page_q, S_FG_max]. In units of the hole's initial entropy S₀ these numbers come from two lines (derived below from [1]'s boxed Eq. S_FG_q):

- the radiation entropy without an island grows as κΔτ/12 for all time;
- the island term falls as S₀(1 − u)², with u = κΔτ/(48 S₀), and reaches zero at u = 1, which is also [1]'s end point of the evaporation (Eq. ln_delta_E_razvoj gives κΔτ_E = 4(λa)²/ε = 48 S₀).

So the turn-over is at u = 3 − 2√2 = 0.1716 of [1]'s own end time, with S = 4(3 − 2√2) S₀ = 0.686 S₀. Both lines use the initial surface gravity κ throughout: the hole loses mass at a constant rate equal to one scalar's one-directional flux πT²/12 at the initial temperature (computed below, exact), so the hole's radius falls linearly and the evaporation takes 768πM₀³, three times the 256πM₀³ the same flux gives when the temperature is allowed to rise as 1/(8πM). With the temperature updated and the same two-dimensional flux, the ratio of radiation entropy gained to hole entropy lost is β = 2 at every moment, and Page's rule gives a turn-over at 0.4557 of the lifetime with S = (2/3) S₀, the numbers already in [islands-paper-beta-two](islands-paper-beta-two.md). The four-dimensional target with photons and gravitons is 0.538 and 0.5975 S₀ [page-2013-target-curve](page-2013-target-curve.md). So [1] is a second island calculation (after Hashimoto, Iizuka & Matsuo) that reproduces a turn-over without the bath, and like it, it does not give the four-dimensional numbers; its 0.1716 is a property of holding κ fixed at its first-order value, not of the island.

## Read in the source
From the TeX of [1] (main.tex):

1. Model and matter (Sec. II, Eq. dejstvo): the two-dimensional action from the spherical reduction, one minimally coupled scalar f, backreaction through the Polyakov–Liouville term. The matter entropy of one interval with a reflecting boundary is (1/12) ln(·)² [1, Eq. no_island_q], i.e. c = 1.
2. Area term (Sec. III.B, Eq. area_term): A/(4G) = (λa)²/(12ε) x_I², so S₀ = (λa)²/(12ε) is the initial Bekenstein–Hawking entropy (they write S_BH^(0) for it), and ε/(4(λa)²) = 1/(48 S₀).
3. Island position at late times (Sec. IV.B, Eqs. delta_I_q, x_I_q): δ_I = e^{−Δτ/(2ā)} and x_I = 1 − (ε̃/4)(Δτ/(2ā)), with κ = 1/(2ā) [1, Eq. kappa], "which can be interpreted trough the quantum-corrected surface gravity" (sic). The island radius falls linearly in Δτ; x is the radius in units of the initial horizon radius λa.
4. The final curve (Eq. S_FG_q, boxed): S_FG = min{Δτ/(24ā) + (1/6) ln(τ/2b) − (1/12) ln(−3εF⁺_∞/(4(λa)²)), S₀(1 − (ε/(4(λa)²)) Δτ/(2ā))² − 1/12 − …}, with the regularisation chosen so that, in their words, "the fine-grained entropy vanishes at the end-point of the evaporation".
5. End point (Sec. II, Eq. ln_delta_E_razvoj): δ_E = exp[−(4(λa)²/ε)(1 − √ε/(λa))], so with δ = e^{−Δτ/(2ā)} the end point is at κΔτ_E = 4(λa)²/ε to leading order, the same place where the island term reaches zero.
6. Scope, stated by the authors (Sec. I): the calculation is done "within a perturbative framework", to first order in ħ; and (Sec. IV.B, after Eq. w1) the time dependence is kept only to O(1) in ε̃.

## Computed here
In Planck units (G = ħ = c = k_B = 1), M₀ the initial mass, r_h = 2M₀ = λa, κ = 1/(4M₀), S₀ = 4πM₀², T = κ/(2π) = 1/(8πM₀).

1. Page time and peak from [1]'s leading terms. With u = κΔτ/(48 S₀), the Hawking branch is κΔτ/12 = 4S₀u and the island branch is S₀(1 − u)². Equal when u² − 6u + 1 = 0, so u_P = 3 − 2√2 = 0.171573 and S_max = 4u_P S₀ = 0.686292 S₀ = 4/(3 + 2√2) S₀, which is [1]'s Eq. S_FG_max (and κΔτ_P = 48S₀ u_P is [1]'s Eq. t_page_q). Logarithms and constants of order one dropped (they shift u_P by O(ln S₀ / S₀)).
2. The rates are one scalar at fixed temperature. The island term says M(Δτ) = M₀(1 − u), so dM/dΔτ = −M₀κ/(48S₀) = −1/(768πM₀²). One chiral c = 1 field at temperature T carries energy flux πT²/12 = 1/(768πM₀²): equal, exactly. Its entropy flux πT/6 = κ/12 is exactly the Hawking-branch slope. Both use the initial T; nothing in the leading terms lets T rise as the hole shrinks.
3. Local β in [1]'s curve. Hole entropy falls at −dS/dΔτ = 2S₀(1 − u) du/dΔτ = κ(1 − u)/24, so β = (κ/12)/(κ(1 − u)/24) = 2/(1 − u): 2 at the start, 1 + √2 = 2.414 at [1]'s Page time, unbounded at the end. With T updated, the hole's entropy per unit energy is 1/T(M) and the radiation's is 2/T(M), so β = 2 throughout.
4. Lifetimes. [1]'s end time: Δτ_E = 48S₀/κ = 768πM₀³. With T = 1/(8πM) and the same flux, dM/dt = −1/(768πM²), so t_evap = 256πM₀³: a factor 3 shorter.
5. Updated-temperature Page rule, same flux (this repeats [islands-paper-beta-two](islands-paper-beta-two.md) step 5 with β = 2): S_rad = 2(S₀ − S_BH) equals S_BH at S_BH = (2/3)S₀, i.e. M = (2/3)^{1/2}M₀, at t/t_evap = 1 − (2/3)^{3/2} = 0.4557.
6. A numerical coincidence, recorded so that nobody reads it as agreement: [1]'s Page time in physical units, u_P × 768πM₀³ = 131.8πM₀³, is 0.515 of the updated-temperature lifetime 256πM₀³, near Page's 0.538. It mixes a fixed-κ clock with an updated-κ lifetime and has no meaning.

```check
from math import pi, sqrt
import numpy as np
uP = 3 - 2 * sqrt(2)
assert abs(uP * uP - 6 * uP + 1) < 1e-12
near(uP, 0.171573, rel=1e-5)
near(4 * uP, 4 / (3 + 2 * sqrt(2)), rel=1e-12)
near(4 * uP, 0.686292, rel=1e-5)
# brute-force crossing of the two leading branches (S0 = 1)
x = np.linspace(0, 1, 2000001)
i = int(np.argmin(np.abs(4 * x - (1 - x) ** 2)))
near(float(x[i]), uP, rel=1e-5)
# Planck units, M0 = 1
M0 = 1.0
kap = 1 / (4 * M0)
S0 = 4 * pi * M0 ** 2
T = kap / (2 * pi)
dMdt_paper = M0 * kap / (48 * S0)
near(dMdt_paper, pi * T ** 2 / 12, rel=1e-12)
near(dMdt_paper, 1 / (768 * pi * M0 ** 2), rel=1e-12)
near(pi * T / 6, kap / 12, rel=1e-12)
# local beta at the paper's Page time
near(2 / (1 - uP), 1 + sqrt(2), rel=1e-12)
# lifetimes
t_fixed = 48 * S0 / kap
t_adiab = M0 ** 3 / (3 * pi * T ** 2 / 12 * M0 ** 2)
near(t_fixed, 768 * pi, rel=1e-12)
near(t_adiab, 256 * pi, rel=1e-12)
near(t_fixed / t_adiab, 3, rel=1e-12)
# updated-temperature Page rule with beta = 2
near(1 - (2 / 3) ** 1.5, 0.4557, rel=1e-4)
# the coincidence in step 6
near(uP * t_fixed / t_adiab, 0.515, rel=1e-3)
```

## What it assumes
- [1]'s formulas as printed; I did not re-derive their quantum-corrected collapse solution or the extremisation. The Page-time algebra uses only the leading terms of their Eq. S_FG_q.
- That x is the areal radius in units of the initial horizon radius (from [1]'s area term, A ∝ x_I²) and κ = 1/(2r_h) at leading order, so r_h = λa = 2M₀ in Planck units.
- Step 5 uses Page's rule S_rad = min(β(S₀ − S_BH), S_BH) with the two-dimensional flux, not an island calculation with an updated temperature; that the island rule would reproduce it is argued (it does in the β = 2 case of [islands-paper-beta-two](islands-paper-beta-two.md)), not computed.

## What it leaves open
- An island calculation in the DREH model past first order, where κ follows the shrinking hole (a resummed or adiabatic solution). [1]'s own end point, at κΔτ = 48S₀, is outside the regime where a fixed κ holds.
- The four-dimensional numbers need the greybody factors and the l = 1, 2 photon and graviton channels; a spherically reduced model with one s-wave scalar has neither, so even with T updated it gives β = 2, not 1.4847.
- The "Solved when" bar is not met: the model is two-dimensional (four-dimensional only through the reduction), and the curve's shape after the turn-over is set by the fixed-κ approximation.

## Sources
1. S. Đorđević and V. Radovanović, "Page Curve for an Evaporating Schwarzschild Black Hole in Dimensionally-Reduced Model of Dilaton Gravity", arXiv:2507.17855; Phys. Rev. D (2026), doi:10.1103/nc2z-hx6s. Opened (TeX source: abstract, Secs. I–V; Appendix A not checked).
2. D. N. Page, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995. Not opened here; numbers taken from [page-2013-target-curve](page-2013-target-curve.md).
3. K. Hashimoto, N. Iizuka and Y. Matsuo, arXiv:2004.05863. Not opened here; via [islands-paper-beta-two](islands-paper-beta-two.md).
4. The same authors' eternal-hole paper, arXiv:2207.07409 (their ref. DREH1). Not opened.
