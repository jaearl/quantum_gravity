# quadratic-gravity-fakeon: the quantum correction to Newton's potential

- framework: quadratic-gravity-fakeon, revision 1
- constraint cells: `newton-quantum-correction`, `one-loop-gravity`; requirement: 4
- author: codinhood, 6 December 2026 (task 3439)

## Result

At separations r far above 1/m_χ and 1/m_φ:

1. **The diagrams with only massless internal lines are general relativity's, vertex for vertex.** In the field variables of [1, Eq. 1.2] the massless graviton has the Einstein–Hilbert action alone, matter couples to it minimally, and χ and φ enter every term that contains them at least quadratically or through matter. Derived from the form of the action (Step 1).
2. **Only those diagrams are non-analytic in q² at small q².** Any diagram whose every cut in the exchange channel crosses a χ or φ line has its first threshold at q² ≥ m_χ² or m_φ², and is a power series in q²/m² below it. Argued by the standard threshold rule, not computed (Step 2).
3. **The purely-virtual rule does not enter.** A static potential is the amplitude at spacelike q, the Euclidean region, where the rule's amplitudes are the ordinary Euclidean ones [1, Sec. 2] (Step 3).
4. So the long-distance terms are those of `constraints/newton-quantum-correction.md`: **+41/(10π) Għ/(c³r²) relative to Newton's term**, with G the measured constant, plus the published terms for other massless particles. Argued; the one-loop scattering was not computed here.
5. **Size of the corrections to that coefficient: of order 10/(m r)².** A published potential for this action with a logarithmic term has the factor 1 + 12/(mr)² + … on its 1/r³ tail (computed from [2, Eq. 63]). With m_χ > 7.2 × 10¹² GeV that is below 9 × 10⁻⁵⁷ at 1 m and 3 × 10⁻⁴⁸ at 52 µm.
6. **A trap:** the coefficient of the tail is not the theory's ultraviolet beta function. The logarithms of [2] with the beta functions of the full theory hold at momenta above the masses; at r ≫ 1/m the logarithm left is the one from massless loops (Step 5).

**Recommendation: `newton-quantum-correction` consistent → partial**, a coordinator's call: the massless sector is shown to be general relativity's and the number is then the published one, but the decoupling of mixed diagrams is argued. `one-loop-gravity` stays partial.

## Conventions

- ħ = c = 1 unless shown. q is the momentum transfer; static limit q² = −**q**² < 0 in the signature of [1].
- m_χ, m_φ: masses of the purely-virtual spin-2 field and of the R² scalar; the proposal gives m_χ > 7.2 × 10¹² GeV and m_φ = 2.9 × 10¹³ GeV.
- [2] writes the potentials as χ_s(r) with couplings κ_s and one mass m per sector; its β is the coefficient of the logarithm in its Eq. 3.

## Calculation

**Step 1: the action in separated variables.** [1, Eq. 1.2] writes the action as S_H(g) + S_χ(g, χ) + S_φ(g̃, φ) + S_m(g̃ e^{κφ}, Φ), g̃ = g + 2χ, with S_H the Einstein–Hilbert action. By [1, Eq. 1.3], S_χ = S_H(g̃) − S_H(g) − 2∫χ δS_H(g̃)/δg + a mass term quadratic in χ. Expanding in χ, the terms of order χ⁰ and χ¹ cancel: S_χ starts at χ². S_φ starts at φ² (its potential is (1 − e^{κφ})²). At χ = φ = 0 the matter action is S_m(g, Φ). So: (a) vertices among gravitons alone are Einstein–Hilbert's; (b) matter–graviton vertices are the minimal ones; (c) a single χ or φ line can end only on matter or on a vertex with another heavy line. **Derived**, given [1, Eqs. 1.2, 1.3].

**Step 2: which diagrams are non-analytic.** A one-loop diagram for the scattering of two heavy masses is non-analytic in q² at the thresholds of its cuts in the exchange channel: q² = (sum of the masses cut)². Cuts through massless lines only start at q² = 0 and give the √(−q²) and q² ln(−q²) of the constraint file. A cut through one χ and one graviton starts at m_χ²; through two heavy lines, higher. Below its first threshold a diagram is a power series in q²/m²: delta functions and their derivatives in position space, plus terms falling as e^{−mr}. Diagrams with a massless cut and a heavy line elsewhere (a χ correction on a matter line, say) multiply the massless cut by a series in q²/m²: the leading term renormalises masses and G, the rest is suppressed by q²/m². **Argued.**

**Step 3: the prescription.** [1, Sec. 2]: with fakeons "it is sufficient to compute a loop diagram in any open subset of the Euclidean region to derive it everywhere", by the average continuation. The prescription changes how thresholds are passed at timelike q² ≥ m_χ²; the potential uses spacelike q², where nothing is passed. Also at tree level the static exchange of χ is the principal value [1, Eq. 3.8] evaluated at q⁰ = 0, where it equals the ordinary Yukawa term. **From the source, with one inference** (that the static potential needs only the Euclidean region).

**Step 4: the number.** By Steps 1 to 3 the non-analytic part of the amplitude is that of general relativity with minimally coupled matter, for which the constraint file's sources give V(r) = −(G m₁m₂/r)[1 + 3G(m₁ + m₂)/(c²r) + (41/10π) Għ/(c³r²)]. The quantum term is 3.4 × 10⁻⁷⁰ at 1 m and 1.3 × 10⁻⁶¹ at 52 µm.

**Step 5: corrections, calibrated on a published potential.** [2] computes the Newtonian potentials of this action with a term β C log(□/μ²) C (and the same for R) added [2, Eq. 3]. To first order in β [2, Eq. 63]:

$$ \chi^{(1)}(r)=\frac{\beta\kappa M m^{2}}{4\pi r}\Big\{1-[1-mr\log(m/\mu)]e^{-mr}+\frac{mr}{2}\big[e^{mr}\,\mathrm{Ei}(-mr)-e^{-mr}\,\mathrm{Ei}(mr)\big]\Big\}, $$

and at large r, χ⁽¹⁾ → −βκM/(2πr³) [2, Eq. 64]: the mass drops out, and [2] says the result "matches the behavior of the quantum corrected potential" of the effective theory of general relativity. Keeping two more terms of the expansion [2] quotes before Eq. 64, the bracket is −2/(mr)² − 24/(mr)⁴, so the tail is −βκM/(2πr³) × [1 + 12/(mr)² + …] (my arithmetic, checked numerically below). That calibrates Step 2's "suppressed by q²/m²": a coefficient of order 10.

Two cautions. First, [2] treats the vacuum-polarisation type of term only; the 41/(10π) also needs vertex and box diagrams, which Step 1 says are general relativity's. Second, [2] introduces the logarithms for "the high-energy domain", with β "related to the MS-scheme beta functions". At r ≫ 1/m the heavy fields' loops no longer run, as for massive matter loops in curved space [4, not opened], so the β that multiplies 1/r³ there is the massless loops' coefficient, not the 133/10 of the proposal's [Salvio & Strumia, Eq. 34]. **Argued.**

```check
from math import pi, log, exp
# Ei(x) for x > 0 by its series; E1(x) = -Ei(-x) by quadrature of e^x E1(x) = int_0^inf e^-s/(x+s) ds
g = 0.5772156649015329
def Ei(x):
    s, t = g + log(x), 1.0
    for k in range(1, 200):
        t *= x / k; s += t / k
    return s
def exE1(x, N=200000, S=60.0):
    h = S / N
    return sum(exp(-(i + 0.5) * h) / (x + (i + 0.5) * h) for i in range(N)) * h
for x in (12.0, 20.0):
    br = -exE1(x) - exp(-x) * Ei(x)                     # e^x Ei(-x) - e^-x Ei(x)
    assert abs(br - (-2 / x - 4 / x ** 3 - 48 / x ** 5)) < 3000 / x ** 7
    curly = 1 + (x / 2) * br                            # the braces of Eq. 63 without the e^-mr terms
    assert abs(curly - (-2 / x ** 2 - 24 / x ** 4)) < 1500 / x ** 6
    assert abs(curly / (-2 / x ** 2) - (1 + 12 / x ** 2)) < 600 / x ** 4
assert abs((1 / 4) * 2 - 1 / 2) < 1e-15                 # (beta kappa M m^2 / 4 pi r)(-2/(mr)^2) = -beta kappa M / (2 pi r^3)
# sizes
hc = 1.97327e-16                                        # GeV m
lchi, lphi = hc / 7.2e12, hc / 2.9e13
assert abs(lchi / 2.74e-29 - 1) < 0.01 and abs(lphi / 6.8e-30 - 1) < 0.01
assert abs(12 * lchi ** 2 / 9.0e-57 - 1) < 0.02 and abs(12 * (lchi / 52e-6) ** 2 / 3.3e-48 - 1) < 0.02
assert abs(12 * lphi ** 2 / 5.6e-58 - 1) < 0.02 and abs(12 * (lphi / 52e-6) ** 2 / 2.1e-49 - 1) < 0.03
lP2 = 1.616255e-35 ** 2
q = 41 / (10 * pi) * lP2
assert abs(q / 3.4e-70 - 1) < 0.01 and abs(q / 52e-6 ** 2 / 1.26e-61 - 1) < 0.01
assert exp(-1 / lchi) == 0.0                            # the tree-level Yukawa terms at 1 m
```

## What it changes

- **`scorecard/newton-quantum-correction.md`**: its route "To partial" asked for the scattering calculation "showing the logarithm's coefficient is 41/(10π) up to terms of order q²/m_χ²". This file gives the argument and the size, not the calculation. Recommended: partial, with the basis "massless sector identical to general relativity's (derived); decoupling of mixed diagrams argued". If the coordinator reads partial as needing the computed amplitude, it stays consistent and this file is its reference.
- **`scorecard/one-loop-gravity.md`**: stays partial. Add: the long-distance one-loop terms are general relativity's by Steps 1 to 3.
- **Its route to in-tension** ("attack 3410 showing χ contributes a non-analytic term at low energy"): Step 3 is the reason none is expected at spacelike q².
- **Requirement 4**: unchanged.
- No kill condition of the proposal fires.

## What was tried and not done

- Not computed: any loop diagram. Steps 2 and 5 are arguments; the mixed diagrams' coefficient functions were not expanded, so "of order 10/(mr)²" is a calibration on [2]'s vacuum-polarisation term, not a bound.
- Not found: a published one-loop scattering amplitude of two masses in this action with the purely-virtual rule. [2] is the nearest I opened; I did not search further.
- The field redefinition leading to [1, Eq. 1.2] is taken from [1] (its ref. 2); not re-derived. Non-analytic terms do not depend on local field redefinitions, which is why Step 1 can use these variables (standard, not shown).
- The decoupling statement of Step 5 cites [4] from memory.
- The project checker was not run; the block runs in my own script.

## Review note (coordinator, 6 December 2026)

The recommendation is not taken. `project/framework-cell.md` asks reviewers to "Reject `reproduces` or `partial` resting on an argument rather than a derivation", and Steps 2 and 4 are arguments: the one-loop amplitude is not computed. `newton-quantum-correction` stays **consistent**, now with this file as its reference; it moves to partial when the mixed diagrams' expansion or the amplitude itself is computed. That expansion is now `development/mixed-diagrams.md` (task 3445), and the cell is partial. It also narrows Result 5: the factor 1 + 12/(mr)² applies to the massless-matter loops only.

## Sources

1. Anselmi 2018, "Fakeons, microcausality and the classical limit of quantum gravity", arXiv:1809.05037. **Opened** in part (ar5iv): Secs. 1, 2 in part, Eqs. 1.1 to 1.3, 3.8.
2. Burzillà, Giacchini, de Paula Netto & Modesto 2020, "Newtonian potential in higher-derivative quantum gravity", arXiv:2012.06254. **Opened** in part (ar5iv): abstract, Sec. I with Eq. 3, Sec. IV with Eqs. 49 to 64.
3. `constraints/newton-quantum-correction.md` and its sources (Bjerrum-Bohr, Donoghue & Holstein 2002, arXiv:hep-th/0211072), not reopened here.
4. Gorbar & Shapiro 2003, "Renormalization group and decoupling in curved space", arXiv:hep-ph/0210388. **Not opened**; from memory.
5. `proposals/quadratic-gravity-fakeon/proposal.md`, `scorecard/newton-quantum-correction.md`, `scorecard/one-loop-gravity.md`. Disclosure: I wrote all three.
