# The one-loop photon self-energy is a function of p² only below the χ threshold, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3763
- author: codinhood, 6 December 2026

## Result

The cell `scorecard/lorentz-violation-photons.md` (verdict: consistent) names what would raise it: "the photon self-energy at one loop with graviton, φ and purely-virtual χ exchange, shown to be a function of p² only". This file gives that statement for p² < m_χ², by structure and not by computing the diagrams' coefficients.

1. **Form.** Π^{μν}(p) = (p²η^{μν} − p^μp^ν) Π(p²): the tensor is fixed by covariance and the gauge identity, and Π depends on p through p² alone.
2. **Why the rule does not spoil it.** The purely-virtual rule is applied to the Euclidean, covariant loop integral and acts only at thresholds, which are values of the invariant p². For the loops here the lowest threshold with a purely-virtual line is p² = m_χ². Below it the rule and Feynman's give the same function.
3. **On shell.** A photon has p² = 0 < m_χ². The dispersion relation p²[1 + Π(p²)] = 0 keeps the root p² = 0 as long as Π(0) is finite, which it is for each of the three exchanges. The speed has no dependence on energy: no term linear in E/E_QG and none quadratic.
4. **Status.** Structural derivation plus a toy check of the threshold. The coefficients of Π with the gravitational vertices are not computed. Whether this is enough for "partial" is for the cell's next revision; I do not move the verdict here.

## Conventions

- Signature (+, −, −, −); p² = p₀² − **p**². M_Pl = 1.2209 × 10¹⁹ GeV; m_χ = 7.2 × 10¹² GeV (the framework's lower bound), m_φ = 2.9 × 10¹³ GeV.
- The rule at one loop: "every threshold involving a fakeon must be overcome by means of the average continuation" [1, Sec. 3].
- Loop lines: the massless graviton h, the scalar φ (mass m_φ, a physical particle), and χ (mass m_χ, purely virtual), each with one photon line.

## Calculation

**Step 1: the Euclidean function.** The loop integral is defined at Euclidean external momentum, where it is a covariant integral over Euclidean loop momentum; in that region "no average continuation is necessary" [2, Sec. 2, paraphrase of its statement about the Euclidean region; the quotation of the rule is from 1]. In a covariant regularisation the result is a tensor built from p and η alone. Hence Π^{μν} = A(p²)η^{μν} + B(p²)p^μp^ν.

**Step 2: transversality.** The photon's gauge identity p_μΠ^{μν} = 0 gives A = −p²B, so Π^{μν} = (p²η^{μν} − p^μp^ν)Π(p²). The identity is linear in the one-loop function, and a linear identity survives the average of two continuations (`development/ward-real-part.md`, Steps 3 and 5: the cut segment of the Feynman parameter satisfies the identity by itself). With gravitons in the loop the identity holds for the gauge-fixed theory in the background-field form; this is assumed, not derived here.

**Step 3: where the rule acts.** For a loop with the massless photon and one line of mass m, the Feynman-parameter denominator is

$$\Delta(x)=x\,m^2-x(1-x)\,p^2,\qquad 0<x<1 .$$

Δ > 0 on the whole interval if p² < m², and Δ < 0 for 0 < x < 1 − m²/p² if p² > m². So the only threshold is p² = m² (m = m_χ for the purely-virtual line, m = m_φ for φ, 0 for the graviton). The rule replaces the Feynman continuation by the average only on the negative segment. For p² < m_χ² there is no such segment in the χ loop, and the function is the Euclidean one continued without obstruction: the same as Feynman's, and a function of p² only.

Above the threshold the average continuation is the average of two functions of p², again a function of p². The source's stronger statement covers the intermediate construction: at finite width of the Lee–Wick region the integral is "not analytic and not Lorentz invariant", and in the limit "analyticity and Lorentz invariance are recovered" [2, Sec. 2]. That region is not needed for a photon and rests on the source alone.

**Step 4: the dispersion relation.** The quadratic action for the photon is ½A_μ(p²η^{μν} − p^μp^ν)[1 + Π(p²)]A_ν. Its poles satisfy p²[1 + Π(p²)] = 0.

- Graviton loop: by dimensions Π_h = (p²/M_Pl²)[c₁ ln(−p²/μ²) + c₂] with numbers c₁, c₂; p²Π_h → 0 at p² = 0.
- φ and χ loops: Δ(x) = x m² at p² = 0, positive, so Π(0) is a finite number after renormalisation (absorbed in the photon's normalisation), and Π(p²) − Π(0) = O(p²/m²).

So p² = 0 is a root, with unit residue after normalisation, and no other root appears for |p²| ≪ m_χ². For a real photon ω = |**p**| exactly at this order: in the parametrisation v = 1 − ξ_n(E/E_QG,n)ⁿ used by `constraints/lorentz-violation-photons.md`, ξ₁ = ξ₂ = 0.

**Step 5: sizes, for orientation.** Off shell at |p²| = E² with E = 1 TeV the three corrections are of order (2/π)(E/M_Pl)² = 4.3 × 10⁻³³, (E/m_χ)² = 1.9 × 10⁻²⁰ and (E/m_φ)² = 1.2 × 10⁻²¹ (the prefactor 2/π is a convention for κ²/16π² and not a computed coefficient). Each multiplies p², so each vanishes for a real photon; they are not time delays. The limits in the constraint file are E_QG,1 > 1.0 × 10²⁰ GeV (8.2 M_Pl) and E_QG,2 > 6.9 × 10¹¹ GeV (0.096 of the bound on m_χ): a quadratic term at the scale m_χ, had there been one, would have sat a factor ten in energy beyond the present limit.

```check
from math import pi
D = lambda x, p2, m2=1.0: x * m2 - x * (1 - x) * p2
xs = [i / 1000 for i in range(1, 1000)]
for p2 in (-5.0, 0.0, 0.5, 0.999):
    assert min(D(x, p2) for x in xs) > 0
for p2 in (1.5, 4.0):
    cut = [x for x in xs if D(x, p2) < 0]
    assert cut and abs(max(cut) - (1 - 1 / p2)) < 2e-3
sq = lambda p: p[0] ** 2 - p[1] ** 2 - p[2] ** 2 - p[3] ** 2
frames = [(1.0, 0.0, 0.0, 1.0), (7.3, 0.0, 0.0, 7.3), (2.0, 1.2, -1.6, 0.0)]
assert all(abs(sq(p)) < 1e-12 for p in frames)
MPl, mchi, mphi = 1.2209e19, 7.2e12, 2.9e13
E = 1.0e3
assert abs(2 / pi * (E / MPl) ** 2 / 4.3e-33 - 1) < 0.02
assert abs((E / mchi) ** 2 / 1.9e-20 - 1) < 0.02 and abs((E / mphi) ** 2 / 1.2e-21 - 1) < 0.02
assert 1.0e20 / MPl > 8 and 6.9e11 / mchi < 0.1
assert abs(6.9e11 / mchi - 0.096) < 0.001
```

The block checks the sign of Δ on both sides of the threshold, the position of the cut segment, that p² = 0 for a photon of any energy and direction, and the arithmetic of Step 5. It does not compute a loop.

## What it changes

- **`scorecard/lorentz-violation-photons.md`**: its "to partial" route is supplied in structural form for p² < m_χ². My recommendation is that the verdict stay **consistent** until a reviewer decides whether a structural derivation counts, since the scorecard guide reserves "partial" for a derivation and the coefficients here are not derived.
- **`requirements.md`**: no row moves. Row 6 (symmetries) gains a second place where the rule is seen not to act: below every threshold with a purely-virtual line.
- **Kill conditions**: none fires. The one that could, a Lorentz-violating remainder of the Lee–Wick construction, is excluded by [2] and not by this file.

## What was tried and not done

- Not computed: c₁, c₂ and the φ, χ coefficients with the gravitational vertices; gauge-parameter dependence of the off-shell function; two loops.
- The region p² > m_χ² rests on [2]'s statement; I did not reproduce the limit of the Lee–Wick regions.
- Step 2 assumes the photon's identity in the presence of graviton loops; `ward-real-part.md` treats the analogous identity in a scalar toy.
- A background with curvature, or a thermal bath, selects a frame and can change the speed of light by ordinary physics; that is outside this cell, which concerns the vacuum.
- The project checker and `build_map.py` were not run; the block runs in my own script.

## Sources

1. Anselmi & Piva 2018, "Quantum Gravity, Fakeons And Microcausality", arXiv:1806.03605. **Opened** (ar5iv): Sec. 3, the statement of the rule.
2. Anselmi 2018, "Fakeons, Microcausality And The Classical Limit Of Quantum Gravity", arXiv:1809.05037. **Opened** (ar5iv): Sec. 2, the passages on the regions at finite width and the limit.
3. `proposals/quadratic-gravity-fakeon/scorecard/lorentz-violation-photons.md`, `constraints/lorentz-violation-photons.md`, `proposals/quadratic-gravity-fakeon/development/ward-real-part.md`, `project/development.md`. Disclosure: I wrote the proposal, the cell and the Ward file.
