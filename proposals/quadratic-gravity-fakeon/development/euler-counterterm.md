# The Euler counterterm under the purely-virtual rule, and matter's coefficients from an opened source, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1 (for the note `fakeon-entropy-constant`)
- task: 3779

## Result
1. **The rule does not change the one-loop Euler counterterm.** The coefficient of the Gauss-Bonnet density E in the one-loop counterterm of this action is −196/45 (in the note's normalisation, beside +133/20 for C²) with χ purely virtual, the same as with χ quantised by the Feynman rule. Three grounds, in decreasing strength:
   - the source's statement: "the renormalization of the theory (which is not affected by the fakeon prescription ...)" [1, Sec. 1];
   - the counterterm is computed in the Euclidean region, where "no average continuation is necessary" [2, Sec. 2];
   - the mechanism, shown here on a one-loop integral: the average continuation multiplies the part of the Feynman-parameter integrand above threshold by cos πε in place of e^{∓iπε}. Both are 1 + O(ε), so the 1/ε pole is untouched; only the finite imaginary part, ∓iπ, is removed.
2. **Purely virtual is not absent.** χ still runs in the loop. If χ were dropped from the loop altogether the metric's coefficient on a Ricci-flat background would be Einstein gravity's 212, not 413 (in units of 1/180; item 4). The note's 413 is right for the framework.
3. **Matter's coefficients, now from an opened source** [3, Eqs. 30, 31]: the trace anomaly's Weyl-squared and Euler coefficients are

$$b=\frac{N_S+6N_F+12N_V}{120(4\pi)^2},\qquad b'=-\frac{N_S+11N_F+62N_V}{360(4\pi)^2},$$

"where N_S, N_F and N_V are respectively the numbers of scalars, spin 1/2 Dirac fermions and vectors". Per Weyl fermion the Euler number is 11/2: the note's assumption 4 (1, 11/2, 62 in units of 1/360) holds.
4. **The Ricci-flat combination**, 180(4π)²(b + b′) per field: scalar 1, Weyl fermion 7/4, vector −13, as the note has. [3, Table 1] gives the same numbers independently (360A = 4, 7 per Majorana fermion, −52) and Einstein's graviton, 360A = 848, that is 212: the note's "212 (from memory)" is confirmed.
5. **The logarithm's coefficient is unchanged:** 4 × 339.75/180 = 7.55 for the Standard Model's 4 scalars, 45 Weyl fermions and 12 vectors; 7.67 with three right-handed neutrinos; 9.18 for the metric alone.

What it changes: the note's kill conditions 1 (at one loop) and 4 do not fire. No number in the note changes.

## Conventions
- Dimensional regularisation, ε = 2 − d/2; Euclidean heat-kernel counterterms as in [4]; the note's normalisation of the action, −C²/(2λ) + E/ρ beside R/κ².
- The anomaly of [3, Eq. 21] is b(F + ⅔□R) + b′G with F = C² and G the Euler density. On a Ricci-flat background F = G = R_μνρσ², so the coefficient there is b + b′; [3, Eq. 35] writes it as A = 32π²(b + b′).
- [3]'s N_F counts Dirac fermions; its Table 1 counts Majorana ones. One Weyl fermion is half a Dirac fermion.
- Sign: the gravitational sector's C² and E coefficients enter the note with opposite signs to matter's b and b′ conventions; only the combination per field in units of 1/180 is used, as in the note's own check block.

## Calculation
**Step 1: the mechanism at one loop.** A one-loop two-point integral is ∫₀¹dx P(x)Γ(ε)Δ(x)^{−ε} with P a polynomial and Δ real. Where Δ < 0 (above a threshold), the two analytic continuations give |Δ|^{−ε}e^{∓iπε} and the rule takes their average, |Δ|^{−ε}cos πε. Expanding,

$$\Gamma(\varepsilon)|\Delta|^{-\varepsilon}\,w(\varepsilon)=\frac1\varepsilon-\gamma-\ln|\Delta|+w'(0)+O(\varepsilon),\qquad w'(0)=\mp i\pi\ \text{(Feynman, conjugate)},\ 0\ \text{(average)}.$$

The pole has residue 1 for every w with w(0) = 1. The counterterm, being the pole, is the same; the rule removes −iπ from the finite part and nothing else at this order. `development/ward-real-part.md` uses the same expansion for a bubble with one χ line.

**Step 2: why this is general at one loop.** One-loop divergences are local: polynomial in external momenta. A polynomial has one continuation, so its average over two continuations is itself. The heat-kernel coefficients of [4] are computed on a Euclidean background with no external momentum above any threshold, which is the region [2] calls the main one.

**Step 3: beyond one loop (not computed).** At two loops a pole can multiply a one-loop finite part that the rule has changed (the missing ∓iπ). [1] and the papers it cites state that renormalisation is unaffected; I rely on that statement and do not check it.

**Step 4: matter.** From [3, Eqs. 30, 31], per field in units of 1/180 after multiplying by (4π)²:

| Field | 180·b | 180·b′ | sum |
|---|---|---|---|
| real scalar | 3/2 | −1/2 | 1 |
| Weyl fermion | 9/2 | −11/4 | 7/4 |
| vector | 18 | −31 | −13 |

Cross-check with [3, Table 1], where A = 32π²(b + b′): 360A/4 = 1 (φ), 7/4 (χ, Majorana), −13 (A_μ), 212 (e_μ^a). Standard Model: 4 + 45 × 7/4 − 12 × 13 = −73.25; with the framework's metric sector, 413 − 73.25 = 339.75.

```check
from cmath import exp, pi, log
from math import gamma, cos
g = 0.5772156649015329
for D in (0.37, 2.9):
    for name, w, fin in (("feynman", lambda e: exp(-1j * pi * e), -1j * pi), ("conjugate", lambda e: exp(1j * pi * e), 1j * pi), ("average", lambda e: cos(pi * e), 0)):
        e = 1e-6
        f = gamma(e) * D ** (-e) * w(e)
        assert abs(e * f - 1) < 1e-4                                   # the pole's residue is 1 for every rule
        assert abs((f - 1 / e) - (-g - log(D) + fin)) < 1e-4           # finite parts differ by the rule's i pi only
# matter, [3, Eqs. 30, 31]: (b, b') in units of 1/(4 pi)^2
b = lambda S, F, V: (S + 6 * F + 12 * V) / 120
bp = lambda S, F, V: -(S + 11 * F + 62 * V) / 360
per = lambda S, F, V: 180 * (b(S, F, V) + bp(S, F, V))
assert abs(per(1, 0, 0) - 1) < 1e-12 and abs(per(0, 0.5, 0) - 7 / 4) < 1e-12 and abs(per(0, 0, 1) + 13) < 1e-12
assert abs(360 * bp(0, 0.5, 0) + 11 / 2) < 1e-12 and abs(360 * bp(0, 0, 1) + 62) < 1e-12 and abs(360 * bp(1, 0, 0) + 1) < 1e-12
# [3, Table 1]: 360 A with A = 32 pi^2 (b + b') = 2 (b + b') in these units
A360 = lambda S, F, V: 360 * 2 * (b(S, F, V) + bp(S, F, V))
assert abs(A360(1, 0, 0) - 4) < 1e-12 and abs(A360(0, 0.5, 0) - 7) < 1e-12 and abs(A360(0, 0, 1) + 52) < 1e-12
assert 848 / 4 == 212
sm = per(4, 45 / 2, 12)
assert abs(sm + 73.25) < 1e-9 and abs(413 + sm - 339.75) < 1e-9
assert abs(4 * (413 + sm) / 180 - 7.55) < 0.005 and abs(4 * (413 + per(4, 24, 12)) / 180 - 7.67) < 0.005
assert abs(133 / 20 - 196 / 45 - 413 / 180) < 1e-12 and abs(4 * 413 / 180 - 9.18) < 0.005
```

## What it changes
- **`proposals/fakeon-entropy-constant/proposal.md`, kill condition 1**: "The Euler counterterm of [1] being changed by the purely-virtual rule." Does not fire at one loop, on the grounds of Result 1. The note can say so and cite [1].
- **Kill condition 4**: "Matter's Euler coefficients differing from assumption 4." Does not fire: [3, Eq. 31]. Assumption 4's "**From memory**, not opened" can become "from [3, Eqs. 30, 31], opened", and E4's "(from memory; the project's `log-coefficient` figure)" for 212 can cite [3, Table 1].
- **Requirement rows**: none moves. Row 8 of the note stays "partly, proposed": the scale in the logarithm (its assumption 3) and the matching at m_χ (its E5) are untouched by this file.
- **Scorecard**: `bh-entropy` for the framework does not move.

## What was tried and not done
- Not computed: the gravitational coefficients 133/20 and −196/45 themselves (taken from [4] as the note quotes them, not reread); any two-loop term (Step 3); the Euler coefficient with the rule applied inside a curved-background calculation, which no source I opened does explicitly.
- The right-handed neutrinos: the proposal's content is "the Standard Model fields"; both 7.55 and 7.67 are given.
- Known cases reproduced first: [3]'s Table 1 from its Eqs. 30, 31 for three fields.
- The project checker and build_map.py were not run; the block runs in my own script.

## Sources
1. Anselmi & Piva 2018, "Quantum Gravity, Fakeons And Microcausality", arXiv:1806.03605. **Opened** (ar5iv): Sec. 1 (the sentence quoted), Sec. 3.
2. Anselmi 2018, arXiv:1809.05037. **Opened** (ar5iv): Sec. 2, the paragraph on the Euclidean region.
3. Duff 1994, "Twenty years of the Weyl anomaly", arXiv:hep-th/9308075. **Opened** (ar5iv): Eqs. 21, 30, 31, 35 and Table 1. Review.
4. de Berredo-Peixoto & Shapiro 2005, arXiv:hep-th/0412249. **Opened** in part for the note (Eqs. 1, 38 to 40); not reread.
5. `proposals/fakeon-entropy-constant/proposal.md`; `proposals/quadratic-gravity-fakeon/development/ward-real-part.md`. Disclosure: I wrote both.
