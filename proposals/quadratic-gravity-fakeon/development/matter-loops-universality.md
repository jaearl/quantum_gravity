# Which couplings to curvature matter loops renormalise, and their size at Eötvös distances, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3768
- author: codinhood, 6 December 2026

## Result

The cell `scorecard/equivalence-principle.md` (verdict: consistent) asks whether, with the purely-virtual rule, matter loops renormalise only the universal couplings, and names as its downward condition "a non-minimal coupling forced by renormalisation that differs between species and survives at long range".

1. **One species-dependent coupling runs.** Among local operators of dimension four or less that are invariant under diffeomorphisms and the gauge group, the Standard Model has exactly one that couples a single species to curvature: ξ R H†H. Fermions and vectors have none. Everything else matter loops renormalise is universal (Λ, R, C², R², the Euler term) or is a flat-space coupling.
2. **The rule does not change this.** Divergences are local and are those of the Euclidean theory; the source says the renormalisation "is not affected by the fakeon prescription" [1, Sec. 1].
3. **ξ does not survive at long range.** In the broken phase ξRH†H is a shift of the Planck mass by a part in 10³², the same for every body, plus a mixing of the Higgs with the curvature scalar that mediates a force of range 1.6 × 10⁻¹⁸ m.
4. **Finite remainders** that distinguish species are at most 3 × 10⁻⁴⁹ at 50 μm, against η < 10⁻¹⁵.
5. **Status.** An argument by classification of operators and by the Ward identity, with sizes; no loop is computed. The downward condition is not met. I do not move the verdict.

## Conventions

- Natural units; ħc = 197.327 MeV fm. M̄_Pl = 2.435 × 10¹⁸ GeV, v = 246.22 GeV, m_h = 125.25 GeV, m_χ = 7.2 × 10¹² GeV (the framework's lower bound).
- Mass dimensions in four dimensions: curvature 2, scalar 1, spinor 3/2, field strength 2.
- Regularisation: dimensional, which keeps diffeomorphism and gauge invariance; background-field gauge for the metric. "Universal" means a term built from the metric alone.
- Sign of ξ such that ξ = 1/6 is the conformal value.

## Calculation

**Step 1: what can be a counterterm.** The framework's action with matter is renormalisable by power counting (it is Stelle's with a different rule for χ), so one-loop divergences are local operators of dimension ≤ 4 with the symmetries of the regulated theory. Those that contain curvature:

| Built from | Lowest operator with one curvature | Dimension | Allowed as counterterm |
|---|---|---|---|
| metric alone | Λ, R, C², R², E | 0, 2, 4 | yes; universal |
| scalar | R φ² | 4 | yes |
| spinor | R ψ̄ψ | 5 | no |
| vector | R F_μν F^μν, R_μν F^μρ F^ν_ρ | 6 | no (R A² is not gauge invariant) |

For the Standard Model the scalar entry is ξRH†H, one number. A term R H is not gauge invariant. So "for fermions and vectors, what?" has the answer: nothing with a divergent coefficient. Their covariant kinetic terms are renormalised by field and coupling renormalisations that are already present in flat space; the metric enters them only through the covariant derivative, which no local counterterm can change without breaking the symmetry.

**Step 2: ξ runs.** At one loop 16π² dξ/dt = (ξ − 1/6)(12λ + 6y_t² − (3/2)g′² − (9/2)g²) from matter and gauge loops (from memory; not opened). With λ = 0.13, y_t = 0.94, g = 0.65, g′ = 0.36 the bracket over 16π² is 0.030 per e-fold. So ξ = 1/6 is preserved by these loops and any other value moves slowly; ξ cannot be set to zero at all scales. Metric loops add terms proportional to the framework's f₂² and f₀²; not computed.

**Step 3: the rule.** Matter loops in the graviton's two-point function contain no χ line, so the rule has nothing to act on. In a matter vertex with one χ line and matter lines, the threshold is at s = (m + m_χ)², far above any on-shell matter process with soft momentum transfer; below it the rule coincides with Feynman's (the argument of `development/photon-self-energy.md`, pending review, and of `ward-real-part.md`, Step 3). The divergent parts are polynomial and unaffected in any case [1].

**Step 4: ξ at long range.** With H = (v + h)/√2:

- ½ξv²R: adds ξv² to M̄_Pl². Relative shift ξ(v/M̄_Pl)² = 1.02 × 10⁻³² ξ, and it multiplies R, so it is the same for every test body.
- ξvRh: mixes h with the curvature scalar, with strength ξv/M̄_Pl = 1.01 × 10⁻¹⁶ ξ. The force carried by h couples to different nuclei unequally, but it has range 1/m_h = 1.58 × 10⁻¹⁸ m. At 50 μm, the shortest distance at which gravity is tested, the suppression is exp(−3 × 10¹³).
- Outside sources R = 0 in the long-distance theory (general relativity below m_φ), so ξRh² vanishes at the test body.

**Step 5: zero momentum transfer.** The diffeomorphism identity fixes the coupling of a soft graviton to any particle as κp^μp^ν/2 whatever its species, the statement that gravitational and inertial mass agree. The identities are linear in the one-loop functions and survive the average continuation (`ward-real-part.md`: shown for a scalar toy, argued for the gravitational vertices). Species can differ only in terms that vanish as q → 0.

**Step 6: finite terms that do depend on species.** By Step 1 they are operators of dimension 5 or more, suppressed by the mass of whatever was integrated out.

| Source | Operator | Size at an Eötvös experiment |
|---|---|---|
| χ, φ in a matter vertex | form factors in q²/m_χ² | (2.74 × 10⁻²⁹ m / 50 μm)² = 3.0 × 10⁻⁴⁹ |
| electron loop | (α/m_e²) R F F terms | α λ_e² g/(R_⊕c²) = 1.9 × 10⁻⁵⁰, times a coefficient below one (from memory) |
| graviton loops | spin-dependent G ħ/r² terms | (l_P/r)² = 1.0 × 10⁻⁶¹ at 50 μm |

The second and third rows are general relativity with quantum matter and belong to every framework. Only the first is the framework's own. All are more than thirty orders below 10⁻¹⁵.

```check
from math import pi
hc = 197.327e-18            # GeV m
mh, mchi, v, Mbar, lP = 125.25, 7.2e12, 246.22, 2.435e18, 1.616e-35
assert abs(hc / mh / 1.58e-18 - 1) < 0.01
assert abs(v / Mbar / 1.01e-16 - 1) < 0.01 and abs((v / Mbar) ** 2 / 1.02e-32 - 1) < 0.01
lchi = hc / mchi
assert abs(lchi / 2.74e-29 - 1) < 0.01
r = 5.0e-5
assert abs((lchi / r) ** 2 / 3.0e-49 - 1) < 0.02 and abs((lP / r) ** 2 / 1.04e-61 - 1) < 0.02
assert r / (hc / mh) > 3e13
K = 9.81 / (6.371e6 * 2.998e8 ** 2)
assert abs(K / 1.71e-23 - 1) < 0.01
le = 3.8616e-13
assert abs(7.297e-3 * le ** 2 * K / 1.86e-50 - 1) < 0.02
dim = {"R": 2, "phi": 1, "psi": 1.5, "F": 2}
assert dim["R"] + 2 * dim["phi"] == 4 and dim["R"] + 2 * dim["psi"] == 5 and dim["R"] + 2 * dim["F"] == 6
lam, yt, g, gp = 0.13, 0.94, 0.65, 0.36
b = (12 * lam + 6 * yt ** 2 - 1.5 * gp ** 2 - 4.5 * g ** 2) / (16 * pi ** 2)
assert abs(b - 0.030) < 0.001
for eta in (3.0e-49, 1.04e-61, 1.86e-50):
    assert eta < 1e-15 * 1e-30
```

## What it changes

- **`scorecard/equivalence-principle.md`**: its "to partial" route is supplied as a classification plus the Ward identity; its downward condition is examined and not met (the one species-dependent coupling that renormalisation forces, ξ, has no long-range effect). Whether that earns "partial" is for the cell's revision: the guide asks for a derivation, and Step 5 still leans on an identity argued, not computed, with gravitational vertices.
- **`requirements.md`**: row 10 unchanged. The framework's input list should count ξ: a sixth coupling beside the five of `proposals/fakeon-entropy-constant` (pending), unless it is fixed at 1/6.
- **Kill conditions**: none fires.

## What was tried and not done

- No loop computed. Step 2's coefficient is from memory and unopened; metric-loop contributions to the running of ξ are not computed.
- Step 5 inherits the open part of requirement 6: the Ward identity with gravitational vertices, and anything at two loops.
- Step 6's coefficients are orders of magnitude; the electron-loop coefficient is from memory.
- Strong-field tests (the strong equivalence principle, pulsars) are not addressed: the bodies' self-gravity is general relativity's below m_φ by the framework's own statement.
- If ξ is large (of order 10⁴, as in Higgs inflation) nothing above changes at Eötvös distances, but the framework's inflation would.
- The project checker and `build_map.py` were not run; the block runs in my own script.

## Sources

1. Anselmi & Piva 2018, "Quantum Gravity, Fakeons And Microcausality", arXiv:1806.03605. **Opened** (ar5iv): the introduction's sentence on renormalisation; Sec. 3.
2. `proposals/quadratic-gravity-fakeon/scorecard/equivalence-principle.md`, `development/ward-identities.md`, `development/ward-real-part.md`, `project/development.md`. Disclosure: I wrote the proposal, the cell and both Ward files.
