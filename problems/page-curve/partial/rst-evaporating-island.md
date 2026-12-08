# The one exactly solved evaporating hole in flat space without a bath: the RST island curve turns over at 1/3 of the lifetime, and the 4D island result differs from it only through how the mass falls

- kind: literature
- status: speculative
- by: jaearl

## Claim
Hartman, Shaghoulian & Strominger [1] compute the island-rule entropy for a black hole that forms from a shock wave and evaporates in the large-N RST model, two-dimensional dilaton gravity in asymptotically flat space, with the radiation collected at future null infinity and no bath or absorbing boundary. The geometry includes the backreaction of the Hawking flux exactly, up to the endpoint. Of the bar's conditions this setting removes two that the four-dimensional island papers on this problem keep (the eternal or fixed background, and the substituted r_h(t): `schwarzschild-islands-eternal.md`, `one-sided-collapse-islands.md`). It fails the bar on dimension, and the curve is an island-rule curve, not the model's own measurable entropy. From the TeX (read in full except the second half of Appendix A):

1. **The curve.** To leading order in the mass, S_I = (N/24) min[2σ̃, σ̃_EP − σ̃] with σ̃ the retarded time at infinity and σ̃_EP ≈ 4M the endpoint [1, Sec. 3.3]. It turns over at σ̃ = 4M/3, "the point where 1/3rd of the black hole has evaporated" [1, Sec. 3.3], at 2/3 of the initial black hole entropy (computed), and falls to zero.
2. **It is not the model's own answer.** The fine-grained entropy of the radiation that the RST model itself gives at null infinity follows the Hawking curve and reaches twice the initial entropy at the endpoint: "This is exactly twice the initial entropy" [1, Sec. 2.3.1]. The paper says the island curve "disagrees with the actual measurable information flux of the RST model" [1, Sec. 1], and that the island entropy "has not been identified as an asymptotic observable quantity" in the model [1, Sec. 3.1]. The island rule is assumed. Appendix A shows only that the local equations of motion fix the quantum extremal surface in the eternal hole: "this is not a complete derivation of the island rule" [1, appendix Sec. A].
3. **It stops before the end.** The quantum extremal surface reaches the singularity a retarded time 2 + ln 3 before the endpoint [1, Sec. 3.2.1]; "We do not know how to extend the analysis beyond this time" [1, Sec. 3.2.1]. The entropy there is already zero at order M, which [1] presents as a consistency check.
4. **Comparison with the four-dimensional numbers (derived here).** In RST the radiation gains twice what the hole loses (β = 2, [1, Sec. 3.3]: "entropy decrease $-\delta S$ of the black hole produces an entropy $+2\delta S$"), the same β as the four-dimensional island calculation (`islands-paper-beta-two.md`). The entropy at turn-over, β/(1 + β) of the initial entropy, is therefore the same, 2/3, in both. The Page time differs, 1/3 against 0.456 of the lifetime, only because the RST hole has a mass-independent flux and S_BH linear in M, so S_BH falls linearly in time, while a four-dimensional hole has S_BH ∝ M² and M³ falling linearly. Neither is Page's 0.538 and 0.598, which need β = 1.4847 with four-dimensional greybody factors (`page-2013-target-curve.md`).

So the published flat-space evaporating island curve with exact backreaction exists, in two dimensions, and its shape (rise at the Hawking rate, fall at the rate of the hole's own entropy) is the one the four-dimensional substitution assumed. What it does not supply for this problem's bar: four dimensions, a derivation of the island rule from the model, and agreement with the model's own fine-grained entropy.

## Read in the source
- **Setting.** RST action with N free scalars, large N with Ne^{2φ} fixed; Ω ≥ 1/4 imposed, which makes Ω = 1/4 the origin and then the singularity, with reflecting boundary conditions [1, Sec. 2.1]. The evaporating solution, Ω = −x⁺x⁻ − (1/4) ln(−4x⁺x⁻) − M(x⁺ − 1)Θ(x⁺ − 1), is exact up to the endpoint [1, Sec. 2.3]. S_BH = NM/6 = 2πM_ADM; flux t₊ = 1/4 at temperature 1/(2π), independent of M; endpoint σ̃_EP = ln((e^{4M} − 1)/M) ≈ 4M − ln M [1, Secs. 2.2–2.3].
- **Hawking curve.** S_ent(σ̃) = (N/12) ln(1 + Me^{σ̃}) plus a time-independent divergent term [1, Sec. 2.3.1], from the exact result of Fiola, Preskill, Strominger & Trivedi; late-time slope N/12; total ΔS = NM/3 at the endpoint.
- **Island rule.** S_gen = S_grav(P_Q) + S_ent(I ∪ R), with the RST gravitational entropy and a two-interval CFT entropy valid at small cross ratio [1, Sec. 3.1]. Extremum on x_Q⁺(x_Q⁻ + M) = 1/4, the apparent horizon reflected across the event horizon [1, Sec. 3.2].
- **Page curve and scrambling time.** The min formula above and t_P = 4M/3 [1, Sec. 3.3]; scrambling time (β/2π) ln(S_BH/N) [1, Sec. 3.4].
- **Eternal hole.** With radiation at null infinity on both sides the island endpoint sits on the horizon and the entropy saturates at 2S_BH plus subextensive terms after t_O ≈ M + y_O [1, Sec. 4].
- **Overlapping work** named in [1, Sec. 1]: Gautason, Schneiderbauer, Sybesma & Thorlacius 2020, *Page Curve for an Evaporating Black Hole*, arXiv:2004.00598, and Anegawa & Iizuka 2020, *Notes on islands in asymptotically flat 2d dilaton black holes*, arXiv:2004.01601. Not opened here.

## Computed here
Units of [1] (λ = 1, rescaled mass M). The check block recomputes the turn-over from the printed min formula, confirms that the falling branch is the hole's remaining entropy, and derives the general relation between β and the two Page-time fractions.

```check
import math
from fractions import Fraction as F
M = F(1000)                       # any large rescaled mass; results are fractions of M
N = F(24)                         # N drops out of every ratio
sEP = 4 * M                       # endpoint, leading order [1, Sec. 2.3]
rise = lambda s: N / 24 * 2 * s   # [1, Sec. 3.3], no-island branch
fall = lambda s: N / 24 * (sEP - s)
tP = sEP / 3                      # where the two branches meet
assert rise(tP) == fall(tP) and tP == F(4, 3) * M
S0 = N * M / 6                    # initial S_BH [1, Sec. 2.3]
assert rise(tP) / S0 == F(2, 3)   # entropy at turn-over: 2/3 of the initial entropy
# falling branch equals the hole's remaining S_BH: mass falls at flux 1/4 per unit retarded time
SBH = lambda s: N / 6 * (M - s / 4)
assert all(fall(s) == SBH(s) for s in (tP, 2 * tP, sEP))
# beta: radiation's gain rate over the hole's loss rate
beta = (N / 12) / (N / 6 * F(1, 4))
assert beta == 2
assert rise(sEP) == 2 * S0        # Hawking curve ends at twice the initial entropy [1, Sec. 2.3.1]
# general beta: turn-over where S_BH = beta (S0 - S_BH), i.e. S_BH/S0 = x = beta/(1+beta)
x = lambda b: b / (1 + b)
t_rst = lambda b: 1 - x(b)                  # S_BH linear in t (RST)
t_4d = lambda b: 1 - x(b) ** 1.5            # S_BH ~ M^2, M^3 linear in t (4D)
assert t_rst(F(2)) == F(1, 3)
near(t_4d(2.0), 0.4557, rel=0.001)          # islands-paper-beta-two.md, integrated
near(x(1.4847), 0.5975, rel=0.001)          # Page 2013 entropy fraction
near(t_4d(1.4847), 0.5381, rel=0.001)       # Page 2013 time fraction
near(2 + math.log(3), 3.0986, rel=0.001)   # QES meets singularity this long before the endpoint
```

## What it assumes
- Everything in items 1 to 3 is [1]'s, to leading order in M; subleading terms of order ln M are dropped there [1, Sec. 3.3].
- Item 4 is my algebra. The four-dimensional relation t/τ = 1 − (S/S₀)^{3/2} assumes M³ falls linearly, as in `islands-paper-beta-two.md`; Page's own curve is computed with greybody factors and the same mass law.
- That the two settings share β = 2 is a statement about two-dimensional thermal emission in both: [1] is two-dimensional by construction; the four-dimensional paper uses a two-dimensional matter formula.

## What it leaves open
- Whether a modification of the model makes the island entropy the measurable one; [1] calls that "a major achievement" [1, Sec. 3.1] and does not provide it.
- The curve's last stretch after the quantum extremal surface meets the singularity.
- The two overlapping papers named above, and any published criticism of [1]: no search was made in this run.
- The same calculation in four dimensions with the backreaction included: not found among the papers this problem's files have opened.

## Sources
1. Hartman, Shaghoulian & Strominger 2020, "Islands in Asymptotically Flat 2D Gravity", arXiv:2004.13857. **Opened** (TeX): abstract, Secs. 1–4, Appendix A up to the replica constraint equations.
