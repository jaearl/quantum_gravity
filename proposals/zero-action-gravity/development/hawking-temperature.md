# Hawking flux and temperature with the proper-time cutoff in place, for zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3129

## Result

For a Schwarzschild hole much larger than ℓ, the proper-time cutoff of rule 2 leaves the Hawking flux of each outgoing partial wave at the two-dimensional blackbody value at T = κ/2π. It corrects the flux in only two ways:

1. **Through the metric.** The cutoff changes the exterior geometry, and hence κ, at relative order (ℓ_P/r_s)² (from `development/kerr.md`): about 10⁻⁸⁰ for a stellar-mass hole. This is an order-of-magnitude estimate, because the strong-field solution is not known.
2. **Non-perturbatively.** Terms beyond every order of the local expansion in ℓ²/r_s². They are **not computed** here: neither their size nor their form.

The local terms the cutoff adds to the matter effective action, at every order in ℓ², give **no** flux at all. A local tensor built from a static metric has no T^r_t component.

**The limit on this result.** It holds for the effective action defined with the *Euclidean* heat kernel and cut off there (assumption 1), with the flux then read from that functional by the anomaly argument. Whether a cutoff applied on the Lorentzian section, near the light cone, changes the outgoing modes is the trans-Planckian problem. This file does **not** settle it (see "Not done").

So, within that limit, T = 1/(8πGM) holds at the same accuracy as the metric does, with the framework's G = 12πℓ²/(N₁ − g). For the 70-scalar content at g = 16 that is G = 0.65 ℓ² (ħ = c = 1), and T·r_s = 1/(4π) as in general relativity.

**What is derived and what is not.** The flux per partial wave is derived by the anomaly method of Robinson & Wilczek [1], with the cutoff in place. That the spectrum is thermal is **not** derived: [1] itself says the anomaly argument fixes the flux, not the spectrum [1, comment 5].

**Scorecard.** `scorecard/hawking-temperature.md` is not-addressed. Its route to partial asks for "the temperature and flux derived on a Schwarzschild background with the cutoff in place, corrections stated". This file supplies the flux and its corrections. It identifies the temperature through the blackbody form of the flux, not through the spectrum. I think that supports **partial**. The reviewer and a cell revision decide.

## Assumptions

1. Rule 2: the matter one-loop effective action is W_ℓ = −½ ∫_{ℓ²}^∞ (ds/s) Tr e^{−sΔ}, summed over fields, **with the Euclidean heat kernel**: Δ is the positive Laplace-type operator on the Euclidean section, and results are continued back. The proposal does not say this in so many words. Its rule 2 writes Z with exp(iS_m) and cuts "each loop ... in proper time at s ≥ ℓ²"; its assumption 5 and its Weyl kernel ("at Euclidean momentum Q") are Euclidean. I take the Euclidean reading as the one the proposal's own numbers use, and mark it **assumed**. The stress tensor is ⟨T_μν⟩ = (2/√−g) δW_ℓ/δg^μν.
2. Near the horizon, each partial wave of a 4D field behaves as a 2D massless field [1, Calculation section: "physics near the horizon can be described using an infinite collection of (1+1)-dimensional fields"]. I **assume** this reduction commutes with the proper-time cutoff. That is true for the local terms (their 2D forms are again local), and not checked beyond.
3. In Euclidean signature the heat kernel's small-s expansion is local: the Gaussian factor of the free kernel suppresses non-local contributions at small s [4, Sec. 2.3]. The expansion is asymptotic, and the size of what it leaves out is not derived here. The same source says this fails for Lorentzian metrics, where the non-local contributions oscillate but "are not small" and local series often do not exist [4, Sec. 2.3]. So this assumption is tied to the Euclidean reading in assumption 1.
4. The Unruh state: no incoming flux from infinity and regularity at the future horizon, as in [1].

## Calculation

**Step 1: the cutoff only adds local terms.** Formally W_ℓ = W_0 + ½ ∫_0^{ℓ²} (ds/s) Tr e^{−sΔ}, with W_0 = −½ ∫_0^∞. Both terms on the right diverge at s → 0 and only their sum is finite; the split moves the divergent parts from one to the other, so W_0 here stands for the cutoff-free action with those same local divergent terms removed. The second term involves only s ≤ ℓ². By assumption 3 it is, in the 4D theory, a local series Σ_n ℓ^{2n−4} ∫√g a_n(x), plus the uncomputed remainder. Its n = 0 and n = 1 terms are the cosmological and Einstein terms. In the framework these are, respectively, removed by the fixed volume element and absorbed into the induced 1/G, which is the point of rule 2. The rest are local curvature invariants suppressed by powers of ℓ²/r_s². Reduced to partial waves (assumption 2) each term is again local in the 2D metric and the dilaton r. For partial waves with angular momentum L ≳ r_s/ℓ the centrifugal term L(L+1)/r² is not small against 1/ℓ², and the local expansion fails mode by mode; those waves are not covered. (In general relativity they carry almost none of the flux, since the barrier reflects them; with the cutoff this is **assumed**, not shown.)

**Step 2: local terms carry no flux.** Take a local covariant functional of a static metric ds² = −f dt² + dr²/f. Its stress tensor is built from f, its r-derivatives and g_μν. It is invariant under t → −t, while T^r_t changes sign, so T^r_t = 0. (For example, ∇_r∇_t R = ∂_r∂_t R − Γ^λ_{rt}∂_λ R, and the remaining term is −Γ^t_{rt} ∂_t R, which vanishes.) So the flux comes entirely from W_0,ren: the ordinary cutoff-free non-local action, whose anomaly fixes it [1].

**Step 3: the anomaly flux.** For each 2D partial wave, [1, Eq. 4b] gives the anomaly-cancelling component N^r_t = (f′² + f″f)/(192π), and [1, Eq. 11] gives the flux Φ = N^r_t at r_H = κ²/(48π), with κ = ½ f′(r_H). A blackbody beam at temperature T carries Φ = (π/12)T² [1, after Eq. 13]. Equating the two gives T = κ/(2π) [1, same place].

**Step 4: the metric correction.** `development/kerr.md` finds the exterior potential corrected by δΦ/Φ = c G/(πr²), with c = N₂/45 + N_s(1 − 6ξ)²/36 (3.21 in units of (ℓ_P/r)² for the 70-scalar content). Inserting the weak-field form f = 1 − (r_s/r)(1 + c′(ℓ_P/r)²) at the horizon gives δκ/κ = O(c′(ℓ_P/r_s)²). This is an extrapolation of a weak-field result to the horizon, marked **estimate**; the order-one factor needs the strong-field solution.

```check
import math
from qg import black_holes as bh
# Step 3 for Schwarzschild, M = 1: f = 1 - 2/r, r_H = 2
f  = lambda r: 1 - 2 / r
d1 = lambda r: 2 / r**2
d2 = lambda r: -4 / r**3
rH = 2.0
kappa = 0.5 * d1(rH)
assert abs(kappa - 0.25) < 1e-15
phi = (d1(rH)**2 + d2(rH) * f(rH)) / (192 * math.pi)
assert abs(phi - kappa**2 / (48 * math.pi)) < 1e-15
T = math.sqrt(12 * phi / math.pi)                      # blackbody flux (pi/12) T^2
assert abs(T - kappa / (2 * math.pi)) < 1e-15
assert abs(T - bh.hawking_temperature_planck(1.0)) < 1e-15     # 1/(8 pi M), the shared module
# Step 4: perturbed metric f = 1 - (2/r)(1 + e/r^2): relative shift of kappa is of order e/r_H^2
def kappa_of(e):
    g = lambda r: 1 - (2 / r) * (1 + e / r**2)
    lo, hi = 1.5, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    h = 1e-6
    return 0.5 * (g(lo + h) - g(lo - h)) / (2 * h)
for e in (1e-3, 1e-4):
    rel = kappa_of(e) / kappa - 1
    assert 0.5 < abs(rel) / (e / rH**2) < 3                    # order e / r_H^2, as stated
# Size for a 65 solar-mass hole: (l_P / r_s)^2 times 3.21, as in development/kerr.md
lP, rs = 1.616255e-35, 2 * 1476.625 * 65
assert 1e-80 < 3.21 * (lP / rs)**2 < 3e-80
# Partial waves outside the local expansion: L above r_s / l, l = 1.24 l_P
l = 1.2404 * lP
assert 9e39 < rs / l < 1e40                               # about 1e40
assert abs(12 * math.pi / 58 - 0.65) < 0.01                    # G in units of l^2, g = 16 content
# A hole only ten cutoff lengths across: the local corrections (l / r_s)^2 reach 1 per cent
assert abs((1 / 10)**2 - 0.01) < 1e-15
```

## What it changes

- The proposal lists `hawking-temperature` under "The rest: not yet checked". It can now say: "With the cutoff in place, the Hawking flux per partial wave is κ²/48π, as in general relativity. The cutoff adds only local terms, which carry no flux from a static hole, and corrections through the metric of order (ℓ_P/r_s)². The spectrum's thermal form is not derived."
- This is the expected result, and it does not separate the framework from general relativity. It also does not test the framework's distinctive features: the many species enter only through G, and the temperature does not depend on how many species there are.
- For holes within a few cutoff lengths of 1/ℓ, the local terms are no longer small: (ℓ/r_s)² is 1 % at r_s = 10ℓ. The framework claims nothing above 1/ℓ (assumption 2 of the proposal), so the endpoint of evaporation is outside it.

## Not done

- The Lorentzian question. If the cutoff is applied to the Lorentzian kernel, the local expansion of step 1 is not available as an asymptotic series [4, Sec. 2.3] (the same coefficients still define the counterterms), and the outgoing modes trace back to trans-Planckian frequencies at the horizon. Whether the flux survives is then the trans-Planckian problem; [3] argues from its abstract that high-frequency changes need not alter evaporation, in a different (fluid) model. Nothing here decides it for rule 2.
- The non-perturbative remainder of the Euclidean expansion (Result item 2), and partial waves with L ≳ r_s/ℓ.
- A derivation that the spectrum is thermal, as opposed to just the flux. That would need the Bogoliubov coefficients with the cutoff, or the Unruh argument that high-frequency changes do not alter evaporation [3, abstract]. It is not done here.
- Greybody factors for the framework's 194-state content.
- The 4D treatment without the partial-wave reduction (assumption 2).
- The strong-field κ (step 4).

## Sources

1. Robinson & Wilczek 2005, "Relationship between Hawking Radiation and Gravitational Anomalies", arXiv:gr-qc/0502074, Eqs. 4b and 11, the Calculation section and comments 1, 2 and 5. **Opened** (ar5iv, full text).
2. Iso, Umetsu & Wilczek 2006, arXiv:hep-th/0602146: the same result with charge. **Abstract opened.**
3. Unruh 1995, "Dumb Holes and the Effects of High Frequencies on Black Hole Evaporation", arXiv:gr-qc/9409008. **Abstract opened.**
4. Vassilevich 2003, "Heat kernel expansion: user's manual", arXiv:hep-th/0306138, Sec. 2.3 "Lorentzian signature". **Opened** (ar5iv, Sec. 2.3 read; the rest not).
5. `proposals/zero-action-gravity/proposal.md` (revision 3, rule 2, assumption 2); `development/kerr.md` (steps 2–4); `scorecard/hawking-temperature.md`; `qg/black_holes.py`.
