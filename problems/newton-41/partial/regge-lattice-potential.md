# The one lattice measurement of the static potential (Regge calculus, 1994) and how far it is from the quantum term

- kind: literature
- status: speculative
- by: jaearl

## Claim

A non-perturbative approach has measured the potential between two heavy masses from its own dynamics: Hamber and Williams, in simplicial (Regge) quantum gravity, from correlations of the world-lines of two heavy particles on a 16⁴ lattice [1]. It does not reach this problem's bar, and the paper does not claim to. Three things separate it from the coefficient of Għ/(c³r²): the potential found is Yukawa-like, not 1/r, away from the critical point; the paper reports nothing on the distance dependence of the coupling; and, with the paper's own effective Newton constant, the 41/(10π) term would be between 3.5% and 0.14% of the leading term over the distances measured, against a statistical precision of about 20% on the one quantity the paper gives an error for (computed below). So the route of measuring V(r) on a lattice and reading off the 1/r³ term needs errors smaller by a factor of about 6 at one lattice spacing, where the paper expects lattice artefacts, and by about 150 at five. The problem's README lists no lattice measurement; this file adds the one I found and says why it is not a solution.

## What the paper did (from the text of [1]; page numbers are those of the preprint)

- **Method.** The potential is taken from the correlation of two world-lines of heavy particles of mass μ, closed by the lattice's periodicity, with the lines' separate averages divided out (Eq. 5.3). In the continuum weak-field expansion the same quantity gives the Newtonian potential (Secs. 3–4; abstract).
- **Lattice.** 16 × 16 × 16 × 16, with 65536 sites; 1100 consecutive configurations for each value of the bare coupling k, with the curvature-squared coupling a = 0 (pp. 16–18). Couplings k = 0.03, 0.04, 0.05, against a critical value near 0.060; average lattice spacing l₀ ≈ 2.36 in the units used (caption of Fig. 5).
- **Shape.** At distances beyond one lattice spacing the potential is fitted to c e^(−mr)/r (Eq. 6.5), with a mass that falls as k approaches the critical value; m = 0.12 at k = 0.05 (caption of Fig. 6). Close to the critical point a pure power law fits comparably well (p. 21). The paper attributes the mass to the negative average curvature of the smooth phase (Sec. 5; conclusions).
- **Mass dependence.** With μ = 0.5, 0.25, 0.125 on 100 configurations, the potential scales as μ to the power 1.94 ± 0.40, against the expected 2 (p. 19).
- **Errors.** Beyond 5 average lattice spacings (r > 12) the errors are large; the point at zero and one spacing is expected to show mostly lattice artefacts (p. 19).
- **Newton constant.** Near the critical point the three estimates converge to an effective value of about 0.14 to 0.15 in lattice units, against the bare critical value 0.63 (Sec. 7, p. 22).
- **Distance dependence of the coupling.** The paper says its results give it nothing to say about how G depends on distance (Sec. 7, p. 23).
- **Status the authors give it.** They call the results first and preliminary (pp. 17, 33).

## The size of the quantum term on that lattice (computed, mine)

In units ħ = c = 1 the bracket of the constraint is 1 + (41/10π) G/r² (the classical 3G(m₁+m₂)/r term aside). Taking G = 0.15 in lattice units, the paper's estimate, and the distances the paper uses (one to five average spacings, r = 2.36 to 12):

```check
import math
G_eff, l0 = 0.15, 2.36                      # [1], Sec. 7 and Fig. 5 caption (lattice units)
coef = 41 / (10 * math.pi)
near(coef, 1.305, rel=1e-3)
frac = lambda r: coef * G_eff / r**2        # quantum term over the leading term
near(frac(l0), 0.035, rel=0.02)             # at one lattice spacing
near(frac(12.0), 1.36e-3, rel=0.02)         # at five spacings, where [1] says errors become large
rel_err = 0.40 / 1.94                       # the one relative error [1] quotes (mass-dependence power)
near(rel_err, 0.206, rel=0.01)
near(rel_err / frac(l0), 5.9, rel=0.03)     # errors would have to shrink by this factor at r = l0
near(rel_err / frac(12.0), 152, rel=0.03)   # and by this one at r = 12
near(16**4, 65536, rel=0)
```

The comparison is rough on purpose: 20% is the error on a fitted power, not on V(r) point by point (the paper gives no table of V with errors that I found, only figures), and a lattice G is not the continuum G. It is an order-of-magnitude statement: the term sought is one to two orders below what this measurement resolved.

## What it assumes

- The effective Newton constant of [1, Sec. 7] is used as if it were the low-energy G in the constraint's formula. On the lattice the two differ by cutoff-dependent factors the paper itself discusses.
- The flat-space formula is applied although the lattice phase is curved (negative average curvature) and the potential there is Yukawa-like. Near the critical point, where the mass goes to zero, this is the paper's own assumption.
- I read the arXiv source of [1], which is a PostScript file, by extracting its text; word spaces are lost in that extraction, so I give no quotations from it, and quotations here could not be checked with `scripts/check_quotes.py`. Numbers were read as printed; figure contents were not read, only captions.

## What it leaves open

- Whether later Regge-calculus work (by the same authors or others) repeated the potential measurement on larger lattices with smaller errors. I did not search for it; one later perturbative paper by Hamber and Liu on the quantum correction itself exists (arXiv:hep-th/9505182) and was not opened.
- Whether the 1/r³ term can be separated from a Yukawa tail and from lattice artefacts at all: on a lattice of side L the usable window is l₀ ≪ r ≪ L/2, and the term falls as 1/r² relative to the leading one, so the window where it is largest is the one with the largest artefacts. A design that measures a difference in which the leading term cancels (as `proposals/cdt-newton-binding/` attempts for causal dynamical triangulations) would be needed here too.
- The classical 3G(m₁+m₂)/(c²r) term is larger than the quantum one for heavy sources and would have to be fitted or removed first; [1] does not discuss it.
- Not checked: the paper's weak-field derivation (Secs. 3–4), its mean-field section, or its figures.

## Sources

1. Hamber & Williams 1994, "Newtonian Potential in Quantum Regge Gravity", arXiv:hep-th/9406163 (preprint CERN-TH.7314/94; Nucl. Phys. B 435, 361, journal reference not verified by me). **Opened**: text extracted from the arXiv PostScript source; read the abstract, Sec. 1, Eqs. 5.3–5.4, Sec. 6 (results), Sec. 7 to p. 23, the conclusions, and the captions of Figs. 5 and 6.
2. `constraints/newton-quantum-correction.md` (the formula and its conventions).
