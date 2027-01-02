# Four 2020 island calculations in flat space without a bath, against this problem's bar: only the two-dimensional ones evaporate, and none derives the island rule

- kind: literature
- status: speculative
- by: jaearl

Merges submissions 1670 (`schwarzschild-islands-eternal`), 1976 (`rst-evaporating-island`) and 1989 (`rst-holographic-matter-and-eternal-2d`). Related files on main: `islands-paper-beta-two` integrates [1]'s rates, and `rst-island-curve-exact` carries [2]'s curve beyond leading order.

## Claim
| Paper | Dimension | Black hole | Result | Short of the bar because |
|---|---|---|---|---|
| Hashimoto, Iizuka & Matsuo [1] | 4 | eternal, two-sided | entropy saturates at 2 S_BH; the evaporating curve is a substitution | no evaporating geometry; island rule assumed |
| Hartman, Shaghoulian & Strominger [2] | 2 (RST) | forms and evaporates, backreaction included | turns over at 1/3 of the lifetime | two-dimensional; rule assumed; not the model's own entropy |
| Gautason, Schneiderbauer, Sybesma & Thorlacius [3] | 2 (RST) | forms and evaporates, backreaction included | the same curve, with a holographic CFT as matter | two-dimensional; rule assumed |
| Anegawa & Iizuka [4] | 2 (CGHS) | eternal | saturates at about 2 S_BH | no evaporation |

1. **The four-dimensional calculation does not turn over by itself.** [1]'s hole is eternal. The falling part of its evaporating curve comes from putting a shrinking r_h(t) into the eternal formulas. Its ratio of Page time to lifetime, 0.43, is reproduced in the check block.
2. **The two evaporating calculations agree with each other.** [2] uses free scalars and [3] a holographic CFT. With N = c the curves are the same at leading order (computed): turn-over at 1/3 of the lifetime, at 2/3 of the initial entropy. In this model the curve is fixed by β = 2, the ratio of radiation entropy gained to hole entropy lost in two dimensions, and not by the matter.
3. **The island curve is not the RST model's own answer.** The radiation entropy the model gives at null infinity follows the Hawking curve and ends at twice the initial entropy [2, Sec. 2.3.1].
4. **Two and four dimensions differ only through the mass law (derived here).** At β = 2 both turn over at 2/3 of the initial entropy. The times differ, 1/3 against 0.456 of the lifetime, because S_BH falls linearly in time in RST, while in four dimensions M³ does.
5. **The objection to islands with massless gravitons [5] applies to the class [1] belongs to.** It is not aimed at [1] by name.

## Read in the sources

**Hashimoto, Iizuka & Matsuo [1].**
- Setting: eternal Schwarzschild in D ≥ 4 asymptotically flat dimensions, radiation region R outside a sphere r = b on both sides [1, abstract; summary section]. Matter: "we consider only free massless matter fields" [1, introduction], c of them.
- Without an island the entropy grows as (c/6) t/r_h in four dimensions. With one it is 2πr_h²/G plus terms of order c: "This does not grow in time." [1, section with island, view from a distance]. The crossing is at t_Page = (3/π) S_BH/(c T_H) [1, summary section].
- Evaporation: dM/dt = −cα/(G²M²) gives r_h(t) = r_h(0)[1 − 24cαG t/r_h(0)³]^(1/3), which is put into both eternal formulas; the crossing then moves by a factor 1/(1 + 288πα) [1, summary section]. The paper's justification is that the change of geometry affects the matter entropy only at higher order.
- Assumed there: the island rule; the two-dimensional (s-wave) formula for the matter entropy, used far from the horizon although a footnote notes that the sphere r = b is then larger than the distance from the island to b; no greybody factors, the emission constant being larger than Page's "as the effect of the graybody factor is not taken into account in this paper" [1, summary section, footnote].
- R is bounded by a sphere at fixed r = b on a fixed background, which plays the part of a cutoff surface.

**Hartman, Shaghoulian & Strominger [2].**
- Setting: N free scalars, large N, reflecting boundary conditions at Ω = 1/4; the evaporating solution is exact up to the endpoint, and the flux does not depend on M [2, Secs. 2.1–2.3].
- The curve: S_I = (N/24) min[2σ̃, σ̃_EP − σ̃] with σ̃_EP ≈ 4M, turning over at "the point where 1/3rd of the black hole has evaporated" [2, Sec. 3.3].
- The model's own fine-grained entropy at the endpoint: "This is exactly twice the initial entropy" [2, Sec. 2.3.1]. The island curve "disagrees with the actual measurable information flux of the RST model" [2, Sec. 1]. The appendix's argument for the quantum extremal surface in the eternal hole is, in its words, "this is not a complete derivation of the island rule" [2, appendix Sec. A].
- The quantum extremal surface reaches the singularity a retarded time 2 + ln 3 before the endpoint: "We do not know how to extend the analysis beyond this time" [2, Sec. 3.2.1].

**Gautason, Schneiderbauer, Sybesma & Thorlacius [3].**
- Evaporating hole from a shock wave, ε = c/(48M) ≪ 1: no island (c/12)(t − σ_A), island 2M − (c/24)(t − σ_A), Page time 16M/c against a lifetime 48M/c [3, Sec. 5.2]. "The Page time is found to be one third of the black hole lifetime, at leading order in semi-classical corrections." [3, Sec. 1]
- The holographic matter is "an important technical assumption which allows us to simply evaluate the von Neumann entropy of the CFT fields on a spacelike section but does not affect the gravitational sector." [3, Sec. 3.1].
- The radiation region ends on a timelike anchor curve at finite position, not at null infinity [3, Sec. 4]. The classical approximation at the island "will fail towards the end of the lifetime" [3, Sec. 5.2.1]. The rule is assumed: "By assuming a QRT formula we have explicitly obtained Page curves" [3, Sec. 6].
- Eternal hole: Page time 12M/c [3, Sec. 5.1].

**Anegawa & Iizuka [4].** Eternal CGHS hole, no backreaction: "with an island, its growth stops at the value of almost twice of the black hole entropy" [4, abstract]. Page time 6 S_BH/(cλ) = 12M/(cλ²) [4, Sec. 2.3], which equals [3]'s eternal value at λ = 1 (computed).

**Geng et al. [5].** An island has no asymptotic region, so an excitation in it could be detected from outside through the gravitational Gauss law, and this arises "independently of whether or not there is a non-gravitational bath" [5, abstract]. So "islands might not constitute consistent entanglement wedges in standard theories of massless gravity where the Gauss law applies" [5, abstract]. `survey/string-theory/bh-unitarity.md` records the dispute and a reply as not settled.

## Computed here
For any β, the turn-over comes when S_BH/S₀ = β/(1 + β). If S_BH falls linearly in time that is at 1/(1 + β) of the lifetime; with the four-dimensional mass law it is at 1 − (β/(1 + β))^{3/2}. In [3]'s units S_BH = 2M, T = 1/(2π), and its stress tensor is 2π times the canonical one, so the flux c/24 is a physical c/(48π); one-dimensional thermal radiation then gives entropy flux c/12 against a loss of c/24, hence β = 2.

```check
import math
from fractions import Fraction as F
Fr = F

def hashimoto_iizuka_matsuo():
    # units G = 1; r0 = initial horizon radius; c fields
    def S_BH(r): return math.pi * r**2                     # A/4G with A = 4 pi r^2
    def T_H(r): return 1 / (4 * math.pi * r)
    r0, c = 50.0, 3.0
    # eternal: (c/6) t / r = 2 S_BH  ->  t = 12 pi r^3 / c = (3/pi) S_BH / (c T_H)
    t_page = 12 * math.pi * r0**3 / c
    near(c / 6 * t_page / r0, 2 * S_BH(r0), rel=1e-12)
    near(t_page, 3 / math.pi * S_BH(r0) / (c * T_H(r0)), rel=1e-12)
    # evaporating by substitution: r(t)^3 = r0^3 (1 - 24 c a t / r0^3)
    a = 1 / (384 * math.pi)                                # s-wave value used in the paper
    t_evap = r0**3 / (24 * c * a)
    near(t_evap, S_BH(r0) / (c * T_H(r0)) / (96 * math.pi**2 * a), rel=1e-12)
    t_mod = t_page / (1 + 2**5 * 3**2 * math.pi * a)       # the paper's corrected Page time
    r_t = r0 * (1 - 24 * c * a * t_mod / r0**3) ** (1 / 3)
    near(c / 6 * t_mod / r_t, 2 * S_BH(r_t), rel=1e-9)     # it solves the crossing condition
    near(2**5 * 3**2 * math.pi * a, 0.75, rel=1e-12)
    near(t_mod / t_evap, 0.75 / 1.75, rel=1e-9); near(t_mod / t_evap, 0.43, rel=0.01)
    # the ratio does not depend on c or r0
hashimoto_iizuka_matsuo()

def hartman_shaghoulian_strominger():
    M = F(1000)                       # any large rescaled mass; results are fractions of M
    N = F(24)                         # N drops out of every ratio
    sEP = 4 * M                       # endpoint, leading order [2, Sec. 2.3]
    rise = lambda s: N / 24 * 2 * s   # [2, Sec. 3.3], no-island branch
    fall = lambda s: N / 24 * (sEP - s)
    tP = sEP / 3                      # where the two branches meet
    assert rise(tP) == fall(tP) and tP == F(4, 3) * M
    S0 = N * M / 6                    # initial S_BH [2, Sec. 2.3]
    assert rise(tP) / S0 == F(2, 3)   # entropy at turn-over: 2/3 of the initial entropy
    # falling branch equals the hole's remaining S_BH: mass falls at flux 1/4 per unit retarded time
    SBH = lambda s: N / 6 * (M - s / 4)
    assert all(fall(s) == SBH(s) for s in (tP, 2 * tP, sEP))
    # beta: radiation's gain rate over the hole's loss rate
    beta = (N / 12) / (N / 6 * F(1, 4))
    assert beta == 2
    assert rise(sEP) == 2 * S0        # Hawking curve ends at twice the initial entropy [2, Sec. 2.3.1]
    # general beta: turn-over where S_BH = beta (S0 - S_BH), i.e. S_BH/S0 = x = beta/(1+beta)
    x = lambda b: b / (1 + b)
    t_rst = lambda b: 1 - x(b)                  # S_BH linear in t (RST)
    t_4d = lambda b: 1 - x(b) ** 1.5            # S_BH ~ M^2, M^3 linear in t (4D)
    assert t_rst(F(2)) == F(1, 3)
    near(t_4d(2.0), 0.4557, rel=0.001)          # islands-paper-beta-two.md, integrated
    near(x(1.4847), 0.5975, rel=0.001)          # Page 2013 entropy fraction
    near(t_4d(1.4847), 0.5381, rel=0.001)       # Page 2013 time fraction
    near(2 + math.log(3), 3.0986, rel=0.001)   # QES meets singularity this long before the endpoint
hartman_shaghoulian_strominger()

def gautason_et_al_and_anegawa_iizuka():
    M, c = Fr(1000), Fr(10)
    eps = c / (48 * M)
    tL = 1 / eps
    assert tL == 48 * M / c
    # Page time: (c/12) t = 2M - (c/24) t
    tP = 2 * M / (c / 12 + c / 24)
    assert tP == 16 * M / c and tP / tL == Fr(1, 3)
    S_turn = 2 * M - c / 24 * tP
    assert S_turn / (2 * M) == Fr(2, 3)
    # island branch equals (c/24)(tL - t), the HSS form (N/24)(sigma_EP - sigma) with N = c
    for t in (Fr(0), tP, tL):
        assert 2 * M - c / 24 * t == c / 24 * (tL - t)
    assert c / 12 * tL == 2 * (2 * M)                      # no-island branch reaches 2 S_init at tL
    # flux normalisation: [3]'s T = 2 pi T_canonical; flux c/24 -> c/(48 pi); mass M_phys = M/pi
    T = 1 / (2 * math.pi)
    flux_phys = math.pi * float(c) * T**2 / 12
    near(flux_phys, float(c) / (48 * math.pi), rel=1e-12)
    dMdt = -flux_phys * math.pi                            # dM/dt = pi dM_phys/dt
    near(dMdt, -float(c) / 48, rel=1e-12)
    near(float(M) / -dMdt, float(tL), rel=1e-12)
    s_flux = math.pi * float(c) * T / 6                    # thermal entropy flux, 1 space dimension
    near(s_flux, float(c) / 12, rel=1e-12)
    beta = s_flux / (-2 * dMdt)
    near(beta, 2.0, rel=1e-12)
    near(s_flux / flux_phys, 2 / T, rel=1e-12)             # S = 2U/T
    # general beta, linear vs 4D mass law
    lin = lambda b: (1 / (1 + b), b / (1 + b))
    near(lin(2)[0], 1 / 3, rel=1e-12); near(lin(2)[1], 2 / 3, rel=1e-12)
    four = lambda b: 1 - (b / (1 + b))**1.5
    near(four(2), 0.456, rel=0.002); near(four(1.4847), 0.538, rel=0.002)
    # eternal: (c/3) t = 4M -> 12M/c = 1/(4 eps); Anegawa-Iizuka 6 S_BH/(c lam) with S_BH = 2M/lam
    assert 4 * M / (c / 3) == 12 * M / c == 1 / (4 * eps)
    lam = 1
    assert Fr(6) * (2 * M / lam) / (c * lam) == 12 * M / c
    # scrambling-time onset as a fraction of the lifetime, M/c = 100
    e = 1 / 4800
    near(math.log(1 / e), 8.48, rel=0.01)
    near(math.log(1 / e) / 4800, 0.0018, rel=0.02)
gautason_et_al_and_anegawa_iizuka()
```

## What it assumes
- The papers as read from their TeX; I did not rederive any island extremum. The two-dimensional results are leading order in the mass.
- Item 4 uses M³ falling linearly in time in four dimensions, as `islands-paper-beta-two` does.

## What it leaves open
- An entropy calculation on a one-sided evaporating geometry in four dimensions, without the substitution step. Later work is in `dreh-island-fixed-temperature` and `islands-in-the-stream-greybody`.
- A derivation of the island rule from the RST model, or a version of the model in which the island entropy is the measurable one.
- The last stretch of the curve: [2] and [3] both stop before the hole is gone.
- Whether [5]'s objection applies to [1]'s island, which lies just outside the horizon of an eternal hole. Neither paper addresses it.
- Criticism of [2–4]: one web search found a 2021 paper raising concerns about the replica wormhole (arXiv:2101.05879), not opened.

## Sources
1. Hashimoto, Iizuka & Matsuo 2020, "Islands in Schwarzschild black holes", arXiv:2004.05863. **Opened** in part (TeX): abstract, introduction, sections without and with island, summary section and its footnotes. Appendices not read.
2. Hartman, Shaghoulian & Strominger 2020, "Islands in Asymptotically Flat 2D Gravity", arXiv:2004.13857. **Opened** (TeX): abstract, Secs. 1–4, Appendix A up to the replica constraint equations.
3. Gautason, Schneiderbauer, Sybesma & Thorlacius 2020, "Page Curve for an Evaporating Black Hole", arXiv:2004.00598. **Opened**: whole TeX read (abstract, Secs. 1–6).
4. Anegawa & Iizuka 2020, "Notes on islands in asymptotically flat 2d dilaton black holes", arXiv:2004.01601. **Opened** in part: abstract, Secs. 1, 2.3 and 3 of the TeX (v2); Appendix A not read.
5. Geng, Karch, Perez-Pardavila, Raju, Randall, Riojas & Shashi 2021, "Inconsistency of Islands in Theories with Long-Range Gravity", arXiv:2107.03390. **Opened** in part (TeX): abstract, introduction.
