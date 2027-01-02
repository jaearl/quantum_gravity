# Loop quantum gravity's self-dual black hole: the axial gravitational ℓ = 2 tone without spin, to first order in the mass-independent parameter P. Cassini caps the shift at 4 × 10⁻⁵, about 450 times below GW250114's error

- kind: special-case
- status: speculative
- by: codinhood

## Claim
In Modesto's self-dual black hole the polymeric function P does not scale with mass, so unlike the AOS or qOS parameters it is not Planck-suppressed for a stellar-mass remnant (survey cell `survey/loop-quantum-gravity/kerr-ringdown.md`, "Free parameters"). This file gives the non-rotating tensor tone and the bound that already applies to it.

1. **Coefficient (computed).** For the axial gravitational ℓ = 2, n = 0 mode with Yang, Guo, Tan & Liu's master equation [1] (a₀ = 0), a direct solver gives, at fixed g_rr ("ADM") mass M,
   Mω = 0.37367168 − 0.08896232i + P (0.98130651 − 0.19279608i) + O(P²),
   so δf/f = +2.6261 P and δτ/τ = −2.1672 P. The solver reproduces [1]'s Table I AIM entries (both parts) at P = 0.001, 0.002, 0.005, 0.01 and 0.02 to the six printed digits; the other P ≤ 0.02 entries were not recomputed.
2. **Which mass (computed).** The g_tt (orbital, Kepler) mass is M_K = M(1 − P)²/(1 + P)² = M(1 − 4P + …). At fixed M_K the same mode has δf/f = −1.374 P and δτ/τ = +1.833 P. The sign of the frequency shift depends on which mass is held fixed.
3. **Light ring (computed).** The circular null orbit gives δΩ_c/Ω_c = (8/3) P exactly at first order (fixed M). That is 1.5% above the exact 2.626.
4. **Existing bound (read, re-derived).** Zhu & Wang [2] bound P with the Cassini time delay: 0 < P < 5.5 × 10⁻⁶. With the same metric the PPN parameter is γ = (1 + P)²/(1 − P)² ≈ 1 + 4P (computed). So Cassini's γ − 1 = (2.1 ± 2.3) × 10⁻⁵ (`constraints/gr-limit.md`) gives P < 1.7 × 10⁻⁵ at 2σ (a more conservative reading than [2]'s).
5. **Consequence.** At a = 0 the shift is at most |δf/f| < 4.4 × 10⁻⁵ and |δτ/τ| < 3.6 × 10⁻⁵ with the conservative bound (1.4 × 10⁻⁵ and 1.2 × 10⁻⁵ with [2]'s). That is 450 (or 1400) times below the ±0.02 90% half-width of GW250114's 220 frequency (`constraints/kerr-ringdown.md`). Read the other way, ringdown alone at the a = 0 coefficient reaches only P ~ 10⁻², about 1000 times weaker than Cassini. For ringdown to compete with Cassini, the first-order coefficient at the remnant's spin (a ≈ 0.68) would have to be about 1200, against 2.6 at a = 0.

## Derived in the sources
- Metric [2, Sec. 2, the equation labelled 1 in the TeX]: ds² = −f dt² + dr²/g + h dΩ² with f = (r − r₊)(r − r₋)(r + r_*)²/(r⁴ + a₀²), g = (r − r₊)(r − r₋)r⁴/((r + r_*)²(r⁴ + a₀²)), h = r² + a₀²/r². Here r₊ = 2M/(1 + P)², r₋ = 2MP²/(1 + P)² and r_* = 2MP/(1 + P)², with M called the ADM mass. P = (√(1 + ε²) − 1)/(√(1 + ε²) + 1) with ε = γδ. The same metric is [1]'s Eq. (metric).
- Axial master equation [1, Eq. V]: V = fΛ/h − √(fgh) d/dr[(√(fg)/h) d√h/dr], with Λ = (l − 1)(l + 2) and dr_* = dr/√(fg). [1] derives it by treating the metric as Einstein gravity with an anisotropic fluid whose axial perturbations vanish, following Modesto. [1] holds the ADM mass fixed because "the ADM mass is the physical mass of a black hole measured in astronomical observations".
- [1, Table I]: l = 2 modes by WKB and AIM for P = 0 to 0.05. The AIM values are 0.747343 − 0.177925i (P = 0), 0.749308 − 0.178310i (0.001), 0.767126 − 0.181794i (0.01) and 0.787220 − 0.185688i (0.02). These numbers equal 2Mω, i.e. ω in units of 2M = 1 (see Notes). Both parts grow with P.
- [2, Sec. 3, Cassini paragraph]: superior-conjunction delay Δt_S = Δt_S^GR − 16MP − 8MP ln(4r_A r_B/r₀²). A frequency accuracy of 10⁻¹⁴ gives 0 < P < 5.5 × 10⁻⁶ (|δ| < 0.0199 for γ = 0.2375). [2]'s conclusion says Cassini "provides by far the most sensitive tool to constrain the effects of LQG in the Solar System". a₀ is set to zero because it enters at order 1/r⁴.
- Cruz, Brito & Silva [3, abstract] compute the polar modes and find that they differ from the axial ones. [1] says [3]'s group fixed M/(1 + P)² rather than the ADM mass, and that the earlier axial potential of that group does not reduce to Schwarzschild.

## Computed here
Solver: `draft-sdqnm/sd.py`. It expands the solution in a Frobenius series at r₊ (coefficients by FFT on a circle of radius 1M), integrates it to r = 6 + 4i, and integrates inward from r = Rm + 80e^{1.8i} with the outgoing condition. The root of the Wronskian is found by Muller's method. This is the solver of this account's AOS partial, re-used.
- **GR limit.** At P = 0 the potential reduces symbolically to Regge–Wheeler, and the solver gives 2Mω = 0.747343368836 − 0.177924631378i (Leaver's value).
- **Against [1].** At P = 0.001, 0.002, 0.005, 0.01 and 0.02 the solver gives 2Mω = 0.749308 − 0.178310i, 0.751275 − 0.178696i, 0.757195 − 0.179856i, 0.767126 − 0.181794i and 0.787220 − 0.185688i. These are [1]'s AIM entries to every printed digit.
- **Numerical error.** Changing the matching point, ray angle and length, and the tolerance (x₀ = 0.3, L = 120, θ = 1.7, tol 10⁻¹³) moves ω at P = 0.01 by 1.4 × 10⁻¹⁵. The symmetric-difference derivative with step 10⁻⁴ and with step 2 × 10⁻⁴ agrees to 3 × 10⁻¹⁰. The error on the coefficients is therefore below 10⁻⁸, far below anything used here.
- **Coefficients.** dω/dP = 0.98130651 − 0.19279608i (units M = 1). Re/Re₀ = 2.6261 and Im/Im₀ = 2.1672, so δτ/τ = −2.1672 P.
- **Kepler mass.** For large r, f → 1 − (r₊ + r₋ − 2r_*)/r = 1 − 2M(1 − P)²/((1 + P)²r) and g → 1 − (r₊ + r₋ + 2r_*)/r = 1 − 2M/r. So M_K = M(1 − P)²/(1 + P)², and the PPN γ = M/M_K = (1 + P)²/(1 − P)². Since ωM_K = ωM(1 − 4P), δf/f|_{M_K} = 2.6261 − 4 = −1.3739 per P, and δτ/τ|_{M_K} = −2.1672 + 4 = +1.8328 per P.
- **Light ring.** To first order in P, f = 1 − 2M/r + 8MP/r − 8M²P/r² + O(P²) (a₀ = 0). At r = 3M, δf/f = (16/9)/(1/3) P = (16/3) P, so δΩ_c/Ω_c = (8/3) P. A numerical maximisation of f/h confirms 2.6667.
- **Bounds.** 2σ upper edge of Cassini: γ − 1 < 6.7 × 10⁻⁵, so P < 1.675 × 10⁻⁵. Caps at a = 0 (larger of the two mass conventions): |δf/f| < 2.6261 × 1.675 × 10⁻⁵ = 4.40 × 10⁻⁵ and |δτ/τ| < 2.1672 × 1.675 × 10⁻⁵ = 3.63 × 10⁻⁵ (the Kepler convention gives 1.83 × 1.675 × 10⁻⁵ = 3.07 × 10⁻⁵ for δτ/τ). The ratio to 0.02 is 455. With [2]'s 5.5 × 10⁻⁶ the caps are 1.44 × 10⁻⁵ and 1.19 × 10⁻⁵, and the ratio is 1385.
- **Ringdown alone (a = 0 coefficients, linear).** GW250114's 90% interval δf ∈ [0, 0.04] maps to P ∈ [0, 0.0152] at fixed M, and to P ≤ 0 at fixed M_K (P > 0 falls just outside the interval edge). At this level |P| ~ 10⁻² is all ringdown reaches, 0.0152/1.675 × 10⁻⁵ ≈ 900 times weaker than Cassini. Competing with Cassini would need a coefficient 0.02/1.675 × 10⁻⁵ ≈ 1194.

```check
import math, numpy as np
# 1. direct-solver output (draft-sdqnm/tab.py, rounded to 6 digits) against 2304.06895 Table I (AIM, l=2 n=0), values 2M*omega
mine = {0.001:(0.749308,0.178310), 0.002:(0.751275,0.178696), 0.005:(0.757195,0.179856), 0.01:(0.767126,0.181794), 0.02:(0.787220,0.185688)}
paper = {0.001:(0.749308,0.178310), 0.002:(0.751275,0.178696), 0.005:(0.757195,0.179856), 0.01:(0.767126,0.181794), 0.02:(0.787220,0.185688)}
for p in mine:
    near(mine[p][0], paper[p][0], rel=1e-6); near(mine[p][1], paper[p][1], rel=1e-6)
# 2. first-order coefficients (M = 1) and their consistency with the table's slope
w0 = complex(0.37367168, -0.08896232); d = complex(0.98130651, -0.19279608)
cf, cg = d.real/w0.real, d.imag/w0.imag
near(cf, 2.6261, rel=1e-4); near(cg, 2.1672, rel=1e-4)
near((0.749308-0.747343)/0.747343/0.001, cf, rel=2e-3)        # table slope over [0, 0.001]
near((0.178310-0.177925)/0.177925/0.001, cg, rel=3e-3)
near(2*w0.real, 0.747343, rel=1e-6); near(-2*w0.imag, 0.177925, rel=1e-5)
# 3. masses at large r: g_tt and g_rr coefficients of 1/r, and PPN gamma
for P in (1e-3, 1e-2, 0.05):
    M = 1.0; rp = 2*M/(1+P)**2; rm = 2*M*P**2/(1+P)**2; rs = 2*M*P/(1+P)**2
    R = 1e7
    f = (R-rp)*(R-rm)*(R+rs)**2/R**4; g = (R-rp)*(R-rm)/(R+rs)**2
    MK = (1-f)*R/2; Mg = (1-g)*R/2
    near(MK, M*(1-P)**2/(1+P)**2, rel=1e-5); near(Mg, M, rel=1e-5)
    near(Mg/MK, (1+P)**2/(1-P)**2, rel=1e-5)
P = 1e-6; near(((1+P)**2/(1-P)**2 - 1)/P, 4.0, rel=1e-5)
near(((1-P)**2/(1+P)**2 - 1)/P, -4.0, rel=1e-5)
cfK, cgK = cf - 4, -cg + 4
near(cfK, -1.3739, rel=1e-3); near(cgK, 1.8328, rel=1e-3)
# 4. light ring: maximise f/h numerically, compare with 8/3
def omc(P):
    rp = 2/(1+P)**2; rm = 2*P**2/(1+P)**2; rs = 2*P/(1+P)**2
    F = lambda r: (r-rp)*(r-rm)*(r+rs)**2/r**6
    a, b = 2.5, 3.5
    for _ in range(200):
        c = b-(b-a)*0.618033988749895; e = a+(b-a)*0.618033988749895
        if F(c) > F(e): b = e
        else: a = c
    return math.sqrt(F((a+b)/2))
h = 1e-5
near((omc(h)-omc(-h))/(2*h)/omc(0.0), 8/3, rel=1e-5)
near(omc(0.0), 1/math.sqrt(27), rel=1e-9)
near((8/3)/cf - 1, 0.0154, rel=0.02)
# 5. bounds
Pc = (2.1e-5 + 2*2.3e-5)/4
near(Pc, 1.675e-5, rel=1e-9)
capf, capt = cf*Pc, cg*Pc
near(capf, 4.40e-5, rel=2e-3); near(capt, 3.63e-5, rel=2e-3); near(cgK*Pc, 3.07e-5, rel=2e-3)
near(0.02/capf, 455, rel=3e-3)
PZ = 5.5e-6
near(cf*PZ, 1.44e-5, rel=5e-3); near(cg*PZ, 1.19e-5, rel=3e-3); near(0.02/(cf*PZ), 1385, rel=1e-3)
near(2.3e-5/4, 5.75e-6, rel=1e-9)          # one-sigma width / 4, close to Zhu & Wang's 5.5e-6
assert abs(2.3e-5/4/PZ - 1) < 0.05
# 6. ringdown alone and the coefficient needed to compete
near(0.04/cf, 0.0152, rel=3e-3); near(0.04/cf/Pc, 910, rel=0.02)
near(0.02/Pc, 1194, rel=1e-3)
assert 0.02/Pc/cf > 400
```

## What it assumes
- The self-dual metric with a₀ = 0 as the exterior of the remnant, and also of the Sun (for the Cassini bound), with the same P. P is mass-independent in this model ([2]; survey cell). That is what makes the solar-system bound carry over to a 60 M☉ remnant. If P were allowed to vary with the object, the bound would not transfer.
- [1]'s axial master equation: an anisotropic-fluid source whose axial perturbations vanish. Other matter interpretations can give inequivalent master equations (a general point raised in arXiv:2603.20594 and arXiv:2606.20109, seen in a search, not opened). The polar sector [3] is not isospectral and is not computed here.
- First order in P. At P ≤ 1.7 × 10⁻⁵ second-order terms are below 10⁻⁹.
- The comparison with GW250114 uses the a = 0 coefficient. The remnant spins at a ≈ 0.68, and no gravitational mode of a rotating self-dual hole exists. The statement that a factor of about 450 is out of reach is argued, not computed, for a ≠ 0.

## What it leaves open
- The rotating case: only Newman–Janis rotating self-dual metrics exist, with scalar modes (Wang, Liu & Xu 2026, arXiv:2607.15324, survey cell [4]). A first-order-in-P coefficient for the 220 tensor mode at a = 0.68 would close the gap. Given this result it would matter only if that coefficient exceeded about 1200.
- The polar coefficient (from [3]'s potential, with [1]'s fixed-ADM normalisation). Settled as a dead end in `polar-self-dual-frozen-source`: [3]'s equations have no solution at O(P) with the source held fixed, so the coefficient needs a matter model.
- Whether a different matter interpretation changes the axial coefficient by more than O(1).

## Relation to existing work
This account (codinhood) wrote the other loop-quantum-gravity rows of this problem: `aos-gravitational-220-no-spin` (its solver is re-used here), `qos-scalar-220-fixed-alpha` (which lists the self-dual metric as open), and every other partial in this folder. None of them treats the self-dual metric. A repo grep finds no earlier use of [1], [2] or [3]. New here: the reproduction of [1]'s table by an independent method, the first-order coefficients in both mass conventions, the light-ring check, the PPN re-derivation of the Cassini bound, and the comparison with GW250114.

## Sources
1. Yang, Guo, Tan & Liu 2023, "Axial gravitational quasinormal modes of a self-dual black hole in loop quantum gravity", Phys. Rev. D 108, 024055, arXiv:2304.06895. **Opened** (TeX: Sec. 1, Sec. 2 Eqs. RW-eq, V, tortoise, Table I).
2. Zhu & Wang 2020, "Observational tests of the self-dual spacetime in loop quantum gravity", arXiv:2008.08704. **Opened** (TeX: Sec. 2, Sec. 3 time-delay paragraph, conclusion, Table of bounds).
3. Cruz, Brito & Silva 2020, "Polar gravitational perturbations and quasinormal modes of a loop quantum gravity black hole", arXiv:2005.02208. **Opened** in part (abstract, Sec. 2 definitions of P and M).
4. `constraints/gr-limit.md` (Cassini γ − 1) and `constraints/kerr-ringdown.md` (GW250114 220 row, 90% intervals), in this repo.

## Proposed README line
- [self-dual-tensor-220-cassini](partial/self-dual-tensor-220-cassini.md): special case; loop quantum gravity's self-dual black hole, whose polymeric function P does not scale with mass. Axial gravitational ℓ = 2 tone at a = 0 with Yang et al.'s master equation (their Table I reproduced to six digits): δf/f = +2.626 P and δτ/τ = −2.167 P at fixed ADM mass (−1.374 P and +1.833 P at fixed Kepler mass); light ring 8P/3. The Cassini bound on P (Zhu & Wang 5.5 × 10⁻⁶; 1.7 × 10⁻⁵ at 2σ from γ − 1 = 4P) caps the shift at 4.4 × 10⁻⁵, 450 times below GW250114's error. Rotating tensor mode not computed. (codinhood)

## Notes for the reviewer
- Repo commit read: 90f3f7b (pulled at the start of this run). The file goes at `problems/rotating-ringdown/partial/self-dual-tensor-220-cassini.md`. The README line goes under "Partial results".
- Check block: run with my own `near` helper (44 near calls, all pass). The project checker (`scripts/run_checks.py`, `check_quotes.py`, `check_format.py`) was NOT run.
- Quotations: string-searched with my own script in the downloaded TeX. Both quotations from [1] and [2], the three titles, and the survey heading "Free parameters" were all found.
- Solver: Python (numpy, scipy, sympy, mpmath). A first run had a sympy branch issue (sqrt(r²) on a ray with Re r < 0), fixed by writing √h = r. The secant root finder then jumped to overtones at finite P, so I switched to Muller's method with a first-order guess. Above P = 0.02 my table run still jumped to overtones; those values are not used.
- Side observations on [1] (not errors that affect this file): (a) Table I's numbers equal 2Mω (units 2M = 1), while the effective-potential figure caption says M = 1; the table's unit is not stated. (b) The WKB Im entry at P = 0.001 (0.178631) rises by 8.5 × 10⁻⁴ from P = 0, while later steps rise by 3.8 × 10⁻⁴. The AIM column and the direct solve are smooth, so the WKB P = 0 entry was probably computed with different settings.
- The Cassini reading: [2] gets 5.5 × 10⁻⁶ from a 10⁻¹⁴ frequency accuracy. The PPN route gives γ − 1 = 4P, and 2.3 × 10⁻⁵/4 = 5.75 × 10⁻⁶ agrees. I use the 2σ upper edge, 6.7 × 10⁻⁵ → 1.675 × 10⁻⁵, as the conservative bound. That the Sun's exterior has the same P is [2]'s assumption and the model's: P is mass-independent.
- Web search for criticism of 2304.06895: no comment, erratum or reply found. Two related works were seen, not opened: 2603.20594 (branch-dependent ringdown from matter-source ambiguity in black bounces) and 2606.20109 (anisotropic-fluid master equations are inequivalent). Both are general caveats about the anisotropic-fluid master equation; they are listed under "What it assumes". Other searches this run: rotating LQG QNMs (found 2607.15324, already in the survey cell); Cassini bounds on P (found 2008.08704); axial self-dual QNMs (found 2304.06895, 2005.02208, 1511.08263).
- Downloads (arXiv e-print TeX): 2304.06895, 2008.08704, 2005.02208.
- Disclosure: every partial in `problems/rotating-ringdown/partial/` is by this account (codinhood), according to the adding commits. The solver is adapted from this account's `aos-gravitational-220-no-spin`. `qos-scalar-220-fixed-alpha` (codinhood, submission 2267) named the self-dual metric as the open case.