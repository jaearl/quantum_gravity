# The RST island Page curve beyond leading order: the turn-over stays at one third of the lifetime up to c/(3M), and the curve stops at (N/6) ln(4/√3), not zero

- kind: step
- status: speculative
- by: codinhood

## Claim
Hartman, Shaghoulian & Strominger [1] compute the island-rule entropy for a black hole that forms and evaporates in the large-N RST model of two-dimensional dilaton gravity: asymptotically flat, no bath, radiation collected at ℐ⁺. They give the curve only to leading order in the mass M (dropping terms of order ln M): S_I = (N/24) min[2σ̃, σ̃_EP − σ̃], turning over at one third of the lifetime. Pending submission #2663 (was #1976) (rst-evaporating-island.md, by @jaearl) records that leading-order curve. This file keeps every term that does not vanish as M → ∞, from [1]'s own exact formulas (Eq. he with the Lambert-W extremum, Eq. domQES):

- Hawking branch: (N/12)(σ̃ + ln M) once σ̃ + ln M ≫ 1.
- Island branch: (N/24)(σ̃_EP − σ̃) + (N/6) c, with c = ln(4/3) + (1/4) ln 3 − 1/2 = 0.062335.
- Turn-over: σ̃_P + ln M = (4/3)(M + c). Counted from the onset of the flux (σ̃ = −ln M) over the lifetime σ̃_EP + ln M = 4M, the Page time is 1/3 + c/(3M) of the lifetime.
- Peak entropy: (2/3)(S_BH + Nc/6), with S_BH = NM/6.
- Where the island rule stops (the quantum extremal surface reaches the singularity, 2 + ln 3 before the endpoint [1, Sec. 3.2.1]): S_I = (N/6) ln(4/√3) = 0.1395 N, independent of M.

So the leading-order Page curve of [1] is exact up to O(N) shifts: the turn-over fraction moves by 0.021/M, and the curve is cut off with 0.14 N of entropy left rather than at zero. A high-precision solve of [1]'s exact equations (40 to 580 digits, M = 10 to 300) agrees with these closed forms to every printed digit at M ≥ 30.

## Read in the source
From the TeX of [1] (rst-paper.tex):

1. The evaporating solution (Sec. 2.3, Eq. omegaevap): Ω = −x⁺x⁻ − (1/4) ln(−4x⁺x⁻) − M(x⁺ − 1)Θ(x⁺ − 1), with M the rescaled mass and S_BH = NM/6 (Eq. sinit), and the endpoint at retarded time σ̃⁻_EP = ln[(e^{4M} − 1)/M] (Eq. rep). Outgoing coordinates: x⁺ = e^{σ̃⁺}, x⁻ + M = −e^{−σ̃⁻} (Eq. omc); incoming x^± = ±e^{±σ^±} (Eq. imc).
2. The no-island entropy at ℐ⁺ (Sec. 2.3.1, Eq. sep): (N/12) ln(1 + M e^{σ̃⁻_O}) + (N/6) ln[(σ⁺_O − σ⁺_Ō)/ε_uv], with σ⁺_Ō = σ⁻_O − ln 4. The paper says this measurable flux "follows the Hawking curve" [1] (Sec. 1).
3. The generalized entropy with an island, observer sent to ℐ⁺ (Sec. 3.2, Eq. he): (N/6)[Ω(P_Q) − 1/4 + (σ⁺_Q − σ⁺_Q̄)/2 + ln(σ⁺_Q̄ − σ⁺_Ō)] + (N/6) ln[σ⁺_O/(ε_uv √(1 − 4M e^{σ⁺_Ō}))]. The extremum (Eqs. kruskalQES, xqo) is x⁺_Q(x⁻_Q + M) = 1/4 and x⁻_O = x⁻_Q e^{4(x⁻_Q + M)/M}, solved by Lambert W: the dominant branch is W₋₁ (Eq. domQES).
4. The leading-order curve (Sec. 3.3): "In this subsection we derive the Page curve to leading order at large $\m$, dropping subleading terms of order $\log M$." [1]
5. Where the rule stops (Sec. 3.2.1): the QES meets the singularity at retarded time 4M − ln M − ln 3 − 2 at large M, before the endpoint by Δσ̃ = −2 − ln 3; "We do not know how to extend the analysis beyond this time" [1]; and "One may check directly at order $\m$ that the island rule entropy vanishes when the QES hits the singularity." [1]
6. Status of the island entropy in the model (Sec. 3.1): it "has not been identified as an asymptotic observable quantity  in the standard formulation of the RST model." [1]

## Computed here
Entropies in units of N/6; σ ≡ σ̃⁻_O.

1. **Island minus Hawking is the first line of Eq. he.** With x⁻_O = −M − e^{−σ}, e^{σ⁺_Ō} = e^{σ⁻_O}/4 = 1/[4(M + e^{−σ})], so 1 − 4M e^{σ⁺_Ō} = 1/(1 + M e^{σ}). The second line of Eq. he is then ln(σ⁺_O/ε_uv) + (1/2) ln(1 + M e^{σ}), which is Eq. sep as σ⁺_O → ∞. Island and Hawking branches differ by F = Ω(P_Q) − 1/4 + (σ⁺_Q − σ⁺_Q̄)/2 + ln(σ⁺_Q̄ − σ⁺_Ō) at the extremum; the turn-over is F = 0.
2. **Exact variables.** Write y = x⁻_Q + M > 0. Eq. kruskalQES gives x⁺_Q = 1/(4y), so −x⁺_Q x⁻_Q − M x⁺_Q = −1/4 and Ω(P_Q) = M − 1/4 − (1/4) ln[(M − y)/y] with no cancellation. Eq. xqo becomes ln(1 − y/M) + 4y/M = ln(1 + e^{−σ}/M). Also σ⁺_Q = −ln 4y, σ⁺_Q̄ = −ln 4(M − y), σ⁺_Q̄ − σ⁺_Ō = ln[(M + e^{−σ})/(M − y)].
3. **Extremum confirmed.** Taking the W₋₁ root and differentiating the first line of Eq. he numerically in ln x⁺_Q and ln(x⁻_Q + M), both derivatives vanish to the working precision (below 10⁻²⁰ at M = 10, 30 and 100, σ = 0.2 and 0.5 of 4M) (script calc2.py, mpmath).
4. **Large-M closed form.** For σ + ln M ≫ 1 the root is y = e^{−σ}/3 (1 + O(y/M)) (this is [1]'s Eq. approxQ). Then Ω(P_Q) = M − 1/4 − (1/4)(ln 3M + σ), (σ⁺_Q − σ⁺_Q̄)/2 = (1/2)(ln 3M + σ), ln(σ⁺_Q̄ − σ⁺_Ō) = ln(4/3) − σ − ln M, so

   F = M − (3/4)σ − (3/4) ln M + c, c = ln(4/3) + (1/4) ln 3 − 1/2 = 0.0623350.

   Island branch: F + (1/2)(σ + ln M) = M − σ/4 − (1/4) ln M + c = (σ̃_EP − σ)/4 + c, using σ̃_EP = 4M − ln M. Turn-over F = 0: σ_P = (4/3)(M + c) − ln M. Peak (1/2)(σ_P + ln M) = (2/3)(M + c).
5. **End of the rule.** Ω(P_Q) = 1/4 gives y = M/(1 + e^{4M−2}) exactly. With e^{−σ} = 3y to leading order, F = 1 + ln 4 − 2M and the Hawking part is 2M − 1 − (1/2) ln 3, so S_I = ln 4 − (1/2) ln 3 = ln(4/√3) = 0.836988 (times N/6). The same follows from item 4: (2 + ln 3)/4 + c. The order-M parts cancel, as [1] says; the O(1) remainder does not.
6. **Exact numerics** (calc.py, mpmath, precision 4M/2.3 + 60 digits, from [1]'s Eqs. omegaevap, he, domQES, rep):

| M | σ_P (exact) | (σ_P + ln M)/(4M) | 1/3 + c/(3M) | peak / S_BH | σ̃_EP − σ_QE | S_I at σ_QE |
|---|---|---|---|---|---|---|
| 10 | 11.11386 | 0.335411 | 0.335411 | 0.670822 | 3.098612 | 0.836988 |
| 30 | 36.68192 | 0.334026 | 0.334026 | 0.668052 | 3.098612 | 0.836988 |
| 100 | 128.81128 | 0.333541 | 0.333541 | 0.667082 | 3.098612 | 0.836988 |
| 300 | 394.37933 | 0.333403 | 0.333403 | 0.666805 | 3.098612 | 0.836988 |

   2 + ln 3 = 3.098612. The island branch's slope is −0.25000 at σ = 2.5M for every M (−N/24, as in [1]).
7. **What the numbers mean.** Measured on [1]'s affine clock σ̃ with no origin shift, the turn-over is σ_P/σ̃_EP = 0.2948 (M = 10), 0.3146 (30), 0.3258 (100), 0.3302 (300): the ln M lag of the flux onset, not a change of curve. Counted from the onset the corrections are O(1/M) and the leading-order statement of [1] is accurate.

```check
import math

def branch_values(M, s):
    # Exact QES (W_-1 branch) via y = x^-_Q + M; entropies in units of N/6.
    rhs = math.log1p(math.exp(-s)/M)
    y = math.exp(-s)/3
    for _ in range(60):
        g = math.log1p(-y/M) + 4*y/M - rhs
        dg = -1/(M - y) + 4/M
        y -= g/dg
    omega_Q = M - 0.25 - 0.25*math.log((M - y)/y)
    half_diff = 0.5*(-math.log(4*y) + math.log(4*(M - y)))
    log_gap = math.log(math.log1p((math.exp(-s) + y)/(M - y)))
    F = omega_Q - 0.25 + half_diff + log_gap
    hawking = 0.5*(s + math.log(M) + math.log1p(math.exp(-s)/M))
    return F + hawking, hawking

def page_time(M):
    a, b = M, 2*M
    for _ in range(200):
        mid = 0.5*(a + b)
        isl, haw = branch_values(M, mid)
        if isl - haw > 0:
            a = mid
        else:
            b = mid
    return 0.5*(a + b)

c = math.log(4/3) + 0.25*math.log(3) - 0.5
near(c, 0.0623350, rel=1e-5)

# Exact Page times from the high-precision solve, reproduced in double precision
near(page_time(10), 11.11386094, rel=1e-7)
near(page_time(100), 128.8112767, rel=1e-8)
# Closed form: sigma_P = (4/3)(M + c) - ln M
for M in (100, 300):
    near(page_time(M), 4*(M + c)/3 - math.log(M), rel=1e-9)
# Peak entropy (2/3)(M + c) in units of N/6
isl, haw = branch_values(100, page_time(100))
near(haw, 2*(100 + c)/3, rel=1e-9)
near(haw/100, 0.667082, rel=1e-5)
# Page-time fraction counted from the onset: 1/3 + c/(3M)
near((page_time(10) + math.log(10))/40, 1/3 + c/30, rel=1e-5)

# Island branch slope -1/4 and offset c
M = 100.0
s1, s2 = 240.0, 260.0
i1, _ = branch_values(M, s1)
i2, _ = branch_values(M, s2)
near((i2 - i1)/(s2 - s1), -0.25, rel=1e-9)
sEP = math.log(math.expm1(4*M)/M)
near(i1 - (sEP - s1)/4, c, rel=1e-6)

# End of the island rule: Omega(Q) = 1/4 -> y = M/(1 + e^(4M-2))
M = 30.0
y = M/(1 + math.exp(4*M - 2))
e_minus_s = M*math.expm1(4*y/M + math.log1p(-y/M))
s_QE = -math.log(e_minus_s)
sEP = math.log(math.expm1(4*M)/M)
near(sEP - s_QE, 2 + math.log(3), rel=1e-9)
isl, _ = branch_values(M, s_QE)
near(isl, math.log(4/math.sqrt(3)), rel=1e-6)
near(isl, 0.836988, rel=1e-6)
near(isl/6, 0.1395, rel=1e-3)   # in units of N
```

## What it assumes
- [1]'s setup throughout: large N, the RST model, reflecting boundary at Ω = 1/4, compact scalars so that Eq. sdboson/holoS applies, and the island rule itself (assumed in [1], not derived).
- Only the single-island W₋₁ extremum and the no-island saddle are compared, as in [1, Sec. 3.3]; the W₀ branch (Eq. subdomQES) was not evaluated here.
- The onset of the flux at σ̃ = −ln M is my reading of where Eq. sep's (N/12) ln(1 + M e^{σ̃}) turns on; the closed forms in items 4 and 5 do not depend on it.
- Large-M expansions in items 4 and 5 drop O(e^{−σ}/M) and O(e^{−4M}); the numerics in item 6 keep them.

## What it leaves open
- Everything after σ_QE: [1] does not extend the rule past the QES meeting the singularity, so whether the remaining 0.14 N is radiated in the last 2 + ln 3 (the island slope would reach zero 4c = 0.25 after σ̃_EP) is not computed.
- The bar is four-dimensional; this is two-dimensional, with S_BH linear in M and a constant temperature, so its 1/3 is not a four-dimensional Page time (see islands-paper-beta-two for the 4D mass law).
- [1]'s own caveat that the island entropy is not an identified observable of the RST model, whose measurable entropy follows the Hawking curve.

## Sources
1. T. Hartman, E. Shaghoulian and A. Strominger, "Islands in Asymptotically Flat 2D Gravity", arXiv:2004.13857; JHEP 07 (2020) 022. **Opened** (TeX e-print: Secs. 1, 2.3, 3.1–3.4).
2. F. F. Gautason, L. Schneiderbauer, W. Sybesma and L. Thorlacius, "Page Curve for an Evaporating Black Hole", arXiv:2004.00598 (cited by [1] as overlapping). **Not opened** (covered by pending #2663 (was #1989)).
3. Pending submission #2663 (was #1976), problems/page-curve/partial/flat-space-islands-against-the-bar.md (by @jaearl): the leading-order curve of [1]. **Read** in its submission summary only.

