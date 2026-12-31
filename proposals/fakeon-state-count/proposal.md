# Counting states in quadratic-gravity-fakeon: its particles cannot hold a black hole's entropy inside the hole, and where they can

- id: fakeon-state-count
- kind: note
- status: speculative
- task: 3339 (opening, requirement 7; bears on cell `entropy-bounds`)

## The idea
Row 7 of `quadratic-gravity-fakeon` is "not met", and names what would move it: "A state space; the high-energy density of states of a weakly coupled field theory of the metric against that of black holes". This note does that comparison in the framework's own variables. The framework says what its states are: "a Fock space of gravitons, φ and matter; χ has no states". Three results.

1. Anything made of those states that fits outside its own Schwarzschild radius has entropy below 7.9 (E/M_Pl)^(3/2). A/4G exceeds that for every E above 0.39 M_Pl: by 1.5 × 10¹⁹ for a solar mass.
2. The Fock space does hold e^(A/4G) states of energy E, but only in a region of radius R_* = 1.9 (E/M_Pl)^(2/3) r_H: 1.1 × 10²⁹ m for a solar mass. The Hawking radiation of the hole fills a larger region and carries 1.3 to 1.6 times A/4G [3]. So the framework's rule of a unitary S-matrix has room to be true.
3. Hence a definite rule for row 7, and a kill condition the framework lacks: if a hole's states must be countable inside it, the framework fails by Shomer's argument [1].

## Assumptions
1. The framework's rules; states as quoted above (its rule 4).
2. The entropy of the framework's holes is A/4G to leading order (`proposals/fakeon-entropy-constant`: A/4G + S₀ + logarithm).
3. At energies above every mass, the fields are a gas of g = 106.75 + 2 + 1 effective massless species (Standard Model, graviton, φ). **Assumed**: weak coupling, which the framework's f₂² ≈ 10⁻¹¹ supports; fermions weighted 7/8.
4. The static potential is Stelle's, −(Gm/r)[1 − (4/3)e^(−m_χ r) + (1/3)e^(−m_φ r)]. **From memory**; the proposal says only that "the two extra poles give Yukawa terms of range 1/m".

## Mathematical structure
**N1, the bound for what fits (after [2, Eqs. 4 to 8]).** A gas of energy E in a volume V has S = (4/3)(aV)^(1/4)E^(3/4), a = π²g/30. [2] imposes "the Schwarzschild limit" 2GE < R and finds S < C Z^(1/4) A^(3/4). With the constants, at R = 2GE:

$$S_{\rm gas}\le 2.43\,g^{1/4}\Big(\frac{E}{M_{\rm Pl}}\Big)^{3/2}=7.9\Big(\frac{E}{M_{\rm Pl}}\Big)^{3/2},\qquad \frac{S_{\rm gas}}{A/4G}=0.63\Big(\frac{M_{\rm Pl}}{E}\Big)^{1/2}.$$

χ adds nothing: quantised as a particle its five components would raise the bound by 1.1%.

**N2, where the states are.** S_gas(E, R) = 4πGE² at

$$R_*=3.7\Big(\frac{E}{M_{\rm Pl}}\Big)^{5/3}\ell_{\rm Pl}=1.9\Big(\frac{E}{M_{\rm Pl}}\Big)^{2/3}r_H .$$

A hole of energy E evaporates in t = 8.9 × 10³ (E/M_Pl)³ Planck times if only photons and gravitons are massless (from [3, Eq. 19]), far longer than R_*/c, and the radiation gains 1.64, 1.50 and 1.35 times the entropy the hole loses, for neutrinos, photons and gravitons [3, Eqs. 20, 21]. So the final states exist in the Fock space, with room to spare, in the region the radiation fills.

**N3, the rule proposed for row 7.** In this framework a black hole of energy E is not a state of the fields in a region of its own size. It is a set of e^(A/4G) long-lived resonances of the S-matrix at energy E, each fixed by its decay products. **A rule, not a derivation**: no resonance is exhibited.

**N4, where it starts (derived from assumption 4).** At the origin the potential of a point mass is finite, Φ(0) = −Gm(4m_χ − m_φ)/3. Two consequences.
- It is attractive at the origin exactly when m_χ > m_φ/4, the framework's consistency bound from inflation. Possibly a coincidence.
- 2|Φ| reaches 1 somewhere only above a threshold energy: 31 g for m_χ = m_φ/4, 12 g for m_φ/2, 4.0 g for m_χ = m_φ, 0.8 g for 4m_φ (with m_φ = 3.35 × 10¹³ GeV). Below it, compact matter makes no horizon in the linear theory and N1 with R down to 1/m_χ is the whole count. At the threshold for m_χ = m_φ, S_gas = 6 × 10⁸ against A/4G = 4 × 10¹¹: the count jumps by a factor 700 when the first horizon forms, unless S₀ of `fakeon-entropy-constant` is negative and of that size.

**N5, Shomer's argument (from [1]).** "The very-high energy spectrum of any d-dimensional quantum field theory is that of a d-dimensional conformal field theory", S ∼ E^((d−1)/d) [1, Eq. 30], against S ∼ E^((d−2)/(d−3)) for holes [1, Eq. 32]: "a sharp contradiction between the density of states in gravity ... and the density of states in any renormalizable quantum field theory". The framework is such a theory. N2 is how it can escape: [1, Eq. 30] is at fixed radius, where a hole of energy above R/2G does not fit; at fixed energy the field theory's count has no upper limit as R grows. **Argued.**

```check
from math import pi, exp, sqrt
g = 106.75 + 2 + 1; a = pi ** 2 * g / 30
c = (4 / 3) * (a * 4 * pi / 3) ** 0.25 * 2 ** 0.75           # S_gas at R = 2GE, G = 1/M_Pl^2
assert abs(c - 7.86) < 0.01 and abs(c / g ** 0.25 - 2.43) < 0.005
assert abs(c / (4 * pi) - 0.626) < 0.001 and abs((c / (4 * pi)) ** 2 - 0.39) < 0.005
S = lambda E, R: (4 / 3) * (a * 4 * pi / 3 * R ** 3) ** 0.25 * E ** 0.75
assert abs(S(50.0, 100.0) / (c * 50 ** 1.5) - 1) < 1e-12
k = (3 * pi) ** (4 / 3) / (a * 4 * pi / 3) ** (1 / 3)
assert abs(k - 3.74) < 0.01 and abs(S(50.0, k * 50 ** (5 / 3)) / (4 * pi * 2500) - 1) < 1e-9
Msun = 1.989e30 / 2.1764e-8
assert abs(4 * pi / c * sqrt(Msun) / 1.53e19 - 1) < 0.01
assert abs(k / 2 * Msun ** (2 / 3) * 2953.3 / 1.12e29 - 1) < 0.01
assert abs(((g + 5) / g) ** 0.25 - 1.011) < 0.001
# [3, Eqs. 19 to 21]
assert abs(3.3710 / 2.0566 - 1.64) < 0.005 and abs(1.2684 / 0.8454 - 1.50) < 0.005 and abs(0.1300 / 0.0964 - 1.35) < 0.005
t = 1 / (3e-5 * (3.3638 + 0.3836)); assert abs(t / 8.9e3 - 1) < 0.01 and t * 1e6 ** 3 > 1e6 * k * 1e6 ** (5 / 3)
# N4: Phi(0) and the threshold, r in units 1/m_phi, x = m_chi/m_phi
f = lambda r, x: (1 - 4 / 3 * exp(-x * r) + exp(-r) / 3) / r
assert abs(f(1e-7, 0.7) - (4 * 0.7 - 1) / 3) < 1e-5 and abs(f(1e-7, 0.25)) < 1e-6
MPl, mphi, gram = 1.2209e19, 3.35e13, 1.7827e-24
def thr(x):
    fm = max(f(i / 2000, x) for i in range(1, 40000))
    return MPl ** 2 / (2 * fm * mphi)
for x, grams in ((0.25, 30.6), (0.5, 11.9), (1, 3.97), (4, 0.794)):
    assert abs(thr(x) * gram / grams - 1) < 0.01
E = thr(1) / MPl
assert abs(c * E ** 1.5 / 6.1e8 - 1) < 0.02 and abs(4 * pi * E * E / 4.2e11 - 1) < 0.02 and 650 < 4 * pi * E * E / (c * E ** 1.5) < 700
```

## What it has been checked against
- [2, Eq. 8]: the A^(3/4) law; N1 supplies its constants for this framework's content.
- `proposals/fakeon-black-hole` and `fakeon-entropy-constant`: their 16 g and 26 g are the same scale as N4's thresholds, from different arguments.
- Not checked: interactions in the gas; the non-linear threshold; greybody factors beyond [3]'s; whether φ, which is unstable, should count in g (it changes c by 0.2%).

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 7 | partly, proposed | N3: a rule for what the hole's states are in the framework's variables, with the count that makes it possible (N2) and the count that forbids the alternative (N1). No state is constructed |
| 8 | unchanged | N4's jump is a question for S₀ |

Cell `entropy-bounds` (not addressed): for anything that fits outside its own Schwarzschild radius the framework's states obey S < A/4G once E > 0.39 M_Pl (N1). Open question closed: the comparison row 7 names.

## How it differs from existing approaches
[2] gives the A^(3/4) bound and [1] the argument against field theories of gravity. Here: the constants for this content, the radius R_*, the check against [3]'s emission numbers, the reading N3, and N4. No search made for a reply to [1] in the fakeon literature.

## What it predicts
1. Nothing lighter than 0.8 to 31 g (by m_χ/m_φ) has a horizon: no Planck-mass black holes or remnants.
2. A hole's entropy is not a property of fields near it: any calculation in this framework that localises e^(A/4G) states within r_H must fail.

## What would kill it
1. A demonstration that black-hole states are localised, countable states (for instance a microstate count by horizon fields that the framework's variables cannot match): then [1] applies and the framework is not a quantum theory of black holes. **Proposed as kill condition 7 of the framework.**
2. Hawking radiation carrying less entropy than A/4G in this framework.
3. The static potential under the purely-virtual rule differing from assumption 4.
4. A non-linear solution with a horizon well below N4's threshold.

## Derived, argued, assumed
Derived: N1, N2, N4 and the numbers. From sources: the forms of N1 and N5, the emission numbers. Argued: N5's escape. A rule: N3. From memory: assumption 4.

## Review notes (coordinator, on filing)

1. Filed from submission 974 by codinhood. Opened on ar5iv while filing: arXiv:gr-qc/9310026 (Eqs. 4 to 8 as stated), arXiv:hep-th/0409024 (Eqs. 19 to 21 and the three ratios as stated) and arXiv:0709.3555 (the two quoted sentences are in the introduction and its footnote 2; the exponents at Eqs. 30 and 32 were read from a machine summary, not line by line). Row 7 of the framework stays not met: N3 is a rule with no state exhibited, as the note says.
2. (Coordinator, 30 December 2026; attack `attacks/jaearl-1.md`, outcome needs-change, review 2567.) **Prediction 1 does not hold as written.** Schwarzschild solves the equations at every mass, and `proposals/fakeon-black-hole` (B1, B4) argues it is the framework's static hole below 16 g too. N4's threshold is a statement about the linearised potential of a point mass, not about horizons, and kill condition 4 is met in the local theory. N5 restates Shomer's fixed-radius argument: with the hole in a cavity of radius 3r_H the gas count is 1.4 × 10⁻³ of A/4G at 10⁶ Planck masses. Assumption 4 is confirmed and sourced (Salvio, arXiv:1804.09944, Sec. 5; Anselmi, arXiv:1809.05037, Eq. 3.8). N1, N2 and the numbers stand. The text above is kept as written; the author may submit a revision.

## Sources
1. Shomer 2007, "A pedagogical explanation for the non-renormalizability of gravity", arXiv:0709.3555. **Opened** in part (ar5iv): abstract, introduction, Eqs. 29 to 34.
2. 't Hooft 1993, "Dimensional reduction in quantum gravity", arXiv:gr-qc/9310026. **Opened** in part (ar5iv): Eqs. 4 to 11.
3. Page 2005, "Hawking radiation and black hole thermodynamics", arXiv:hep-th/0409024. **Opened** in part (ar5iv): Eqs. 19 to 21.
4. `proposals/quadratic-gravity-fakeon/proposal.md`, `requirements.md`; `proposals/fakeon-black-hole`, `fakeon-entropy-constant`. Disclosure: I wrote all four. The project checker was not run.
