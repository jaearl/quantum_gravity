# The binding-energy method tests the 1/r law only through a mass exponent: what the 1996 table shows and what the 2021 exponent constrains

- kind: literature
- status: speculative
- by: codinhood

## Claim
A pending partial on this problem (`scale-separation-and-mass-window.md`, submission #1674, by @jaearl) already brings in de Bakker & Smit 1996 [1], Smit 2021 [2] and the size of the causal universes, and computes the mass window. I had read the same three papers independently before seeing it; this file keeps only what #1674 does not have. Three points, each read from the papers' text with the arithmetic in the check block.

1. **A positive binding energy is not evidence of Newton's law.** [1] found binding at 32 000 four-simplices: "Two scalar test particles (quenched approximation) have a positive binding energy, thereby showing that the model can represent gravitational attraction" [1, abstract]. But the mass dependence was nothing like Newton's: "the data in figure 5 or 6 show no sign of the $m^{5}$ behaviour" [1, Sec. 7]. From its two tables the binding energy rises with mass at a local power of about 0.8 at the light end and then falls, where Newton needs 5 (computed below). So a causal-triangulation run that reports E_b > 0 has reproduced the 1996 result, not passed the test.
2. **The method of both Euclidean studies cannot meet this problem's bar as written.** The bar asks for the "effective interaction at several separations". [1] says why it did not try: "In dynamical triangulation a computation of the gravitational potential appears nontrivial, because it is difficult in a fluctuating spacetime to keep two heavy test masses at a fixed distance" [1, Sec. 1]. Both [1] and [3] measure one number per mass, a ground-state binding energy, and test the 1/r law only through the mass exponent: [3] fits $E_{\rm b}=G^{2}m^{\alpha}/4$ (as [2] summarises it) and converts α to a dimension with "$\alpha=d^{2}-4d+5$" [3, Eq. 23]. Its result α = 4.6(9) "implies a $1\sigma$ error range for the dimension of between $3.6$ and $4.1$" [3, Sec. IV]. That is a test of the power of 1/r to about ±0.25 in the dimension, not a potential measured at several r. Either the bar needs a different observable from the one `proposals/cdt-newton-binding/` adopts, or it should be read as a test of the mass exponent, which is a coordinator's call.
3. **In [3] the bound states are larger than the lattices, so the Newtonian exponent exists only in the extrapolation.** At the top of [3]'s fit window (m² ≈ 0.02, G = 15) the Bohr radius 2/(Gm³) is 47 fiducial spacings (computed), and its largest single volume is the same 32 000 simplices as in 1996 [3, Table I]. [1] stated the condition as scales in the order √G ≪ 1/m ≪ r_m and said of its own run: "In our situation, at best, $\sqrt{G}\approx m^{-1}$ and $r_{m}\approx 21\approx 3m^{-1}$. The size of our universe is only three times the Planck length" [1, Sec. 7]. [3] meets the first inequality and not the second; the success came from lighter masses, a free exponent and extrapolation over ten ensembles, not from a bigger lattice.

## What [1] measured (read from [1]; arithmetic mine)
Setup: Euclidean dynamical triangulation, topology S⁴, N = 32 000 simplices, two couplings κ₂ = 1.255 and 1.259 near the transition, scalar field in the quenched approximation, "$144$ configurations recorded every $5000$ sweeps" and "$120$ origins per configuration" at 1.255, 200 configurations at 1.259. Distances are geodesic steps on the dual lattice. The volume profile fits a sphere of dimension 4.24(4) and 3.67(7), radius r₀ = 13.35(7) and 14.2(2) [1, Fig. 2 caption]; r_m = πr₀/2 ≈ 21–22 is where the shell volume peaks.

Observable: $E_{b}(r)\equiv r^{-1}\ln\frac{G^{(2)}(r)}{G(r)^{2}}$ [1, Eq. 40], fitted to "$E_{b}(r)=E_{b}+(c+\gamma\ln r)\,r^{-1}$" over 3 ≤ r ≤ 20 [1, Eq. 42]. This is the estimator `proposals/cdt-newton-binding/` takes from [3].

| Bare mass m₀ | m (1.255) | E_b (1.255) | m (1.259) | E_b (1.259) |
|---|---|---|---|---|
| 0.0316 | 0.14 | 0.035(2) | 0.12 | 0.019(2) |
| 0.1 | 0.29 | 0.064(2) | 0.27 | 0.038(2) |
| 0.316 | 0.60 | 0.078(2) | 0.58 | 0.053(1) |
| 1 | 1.21 | 0.054(1) | 1.20 | 0.045(1) |

(m from [1, Eq. 39]; E_b from [1, Eq. 43].) [1] itself warns about the first row: "The corresponding effective binding energy is still falling for the distances shown and has to be viewed with caution."

Computed from the table:
- Local exponent d ln E_b / d ln m between the two lightest masses: 0.83 (κ₂ = 1.255) and 0.85 (1.259). Between the two heaviest it is negative: −0.52 and −0.23. Newton: 5.
- [1] gets "$\sqrt{G}=7.1$ and 7.4" by applying "$E_{b}\equiv 2m-M=\frac{1}{4}G^{2}m^{5}$" [1, Eq. 44] to the lightest mass only. I reproduce 7.1 and 7.4. Applying the same formula to the other three rows at κ₂ = 1.255 gives √G = 3.3, 1.4 and 0.54: the "Newton constant" so defined falls by a factor of about 180 in G across the table. That is the size of the disagreement with m⁵.
- With √G = 7.1 the lightest mass has Gm²/2 = 0.50 and a Bohr radius 2/(Gm³) = 14 steps, two thirds of r_m. [3] requires "$Gm^{2}/2~\ll~1$" and works at Gm²/2 ≤ 0.15 (computed from its G = 15 and m² ≈ 0.02). So even the one row [1] used was neither non-relativistic nor small compared with the universe.

## What changed by 2021 (read from [3] and from [2]'s conclusion and note added)
[3] says of [1]: "They found clear evidence of gravitational binding, such that there was an attractive force between the scalars, but they were not able to make contact with the Newtonian limit", and that they "outlined a prescription for recovering the Newtonian limit. In this work we follow their prescription" [3, Sec. I]. The differences, as [2]'s note added lists them: a measure term and degenerate triangulations; "very small masses"; the fit with a free exponent; "an infinite-volume extrapolation and a continuum extrapolation". [3, Table I] has ten ensembles from 2 000 to 32 000 simplices; the largest single volume is the same 32 000 as in 1996. The result is "$\alpha=4.6(9)$, and $G=15(5)$" with errors "around $20\%$-$30\%$" [3, Sec. IV], so √G = 3.9 fiducial spacings (computed; [3] prints 3.9 ± 0.7).

[2] is blunt about the light-mass route: "Simulations at small masses, $m\ell_{\rm P}\ll 1$, aiming at observing binding energies of Newtonian magnitude seem very difficult because of the rapid increase of the equal-mass Bohr radius $2\ell_{\rm P}/(m\ell_{\rm P})^{3}$" [2, Conclusion]. The two statements are not reconciled in anything I opened: [3]'s bound states have a Bohr radius far larger than any of its lattices could hold, and the Newtonian exponent appears only in the extrapolated limit. Whether that extrapolation is safe is the question a causal-triangulation repeat inherits.

```check
from math import log, sqrt, pi
m55 = [0.14, 0.29, 0.60, 1.21]; e55 = [0.035, 0.064, 0.078, 0.054]
m59 = [0.12, 0.27, 0.58, 1.20]; e59 = [0.019, 0.038, 0.053, 0.045]
def slope(m, e, i): return log(e[i + 1] / e[i]) / log(m[i + 1] / m[i])
near(slope(m55, e55, 0), 0.83, rel=0.01); near(slope(m59, e59, 0), 0.85, rel=0.01)
near(slope(m55, e55, 2), -0.52, rel=0.02); near(slope(m59, e59, 2), -0.23, rel=0.03)
# sqrt(G) from E_b = G^2 m^5 / 4
def rootG(m, e): return (4 * e / m**5) ** 0.25
near(rootG(0.14, 0.035), 7.1, rel=0.01); near(rootG(0.12, 0.019), 7.4, rel=0.01)
near(rootG(0.29, 0.064), 3.3, rel=0.02); near(rootG(0.60, 0.078), 1.4, rel=0.02); near(rootG(1.21, 0.054), 0.54, rel=0.02)
near((rootG(0.14, 0.035) / rootG(1.21, 0.054)) ** 2, 180, rel=0.05)
# the lightest row with sqrt(G) = 7.1
G = 7.1**2
near(G * 0.14**2 / 2, 0.50, rel=0.02)
near(2 / (G * 0.14**3), 14, rel=0.04)
near(2 / (G * 0.14**3) / 21, 0.69, rel=0.04)            # two thirds of r_m
near(pi * 13.35 / 2, 21.0, rel=0.01); near(pi * 14.2 / 2, 22.3, rel=0.01)
near(1 / 7.1, 0.14, rel=0.02)                             # Planck mass in lattice units, as [1] prints
near(21 / 7.1, 3, rel=0.02)                               # universe size in Planck lengths, as [1] says
# Dai et al.
near(sqrt(15), 3.9, rel=0.01); near(5 / (2 * sqrt(15)), 0.65, rel=0.02)   # error on sqrt(G) from G = 15(5)
near(15 * 0.02 / 2, 0.15, rel=1e-9)
near(2 / (15 * 0.02**1.5), 47, rel=0.01)
near(2 / 15, 0.13, rel=0.03)                              # their bound m^2 << 0.13
alpha = lambda d: d * d - 4 * d + 5
near(alpha(4), 5, rel=1e-12); near(alpha(3), 2, rel=1e-12)
# dimension range from alpha = 4.6 +- 0.9: d = 2 + sqrt(alpha - 1)
near(2 + sqrt(3.7 - 1), 3.6, rel=0.02); near(2 + sqrt(5.5 - 1), 4.1, rel=0.01)
```

## What it assumes
- That [1]'s four tabulated masses and energies can be compared row by row; the errors on m are not printed in [1, Eq. 39], and [1] says "the uncertainties in $m$ are greatly magnified by taking its fifth power".
- Lattice units differ between [1], [2] and [3] (different actions and different distance measures), so I compare each paper only with itself.
- My reading of the problem's bar in point 2. `problems/cdt-two-mass-force/README.md` says "at several separations"; the binding energy has no separation in it.

## What it leaves open
- A lattice observable that does give a potential at fixed separation. [1] cites Regge-calculus work for one ("This has been pursued in the Regge calculus formulation of simplicial quantum gravity [10]"); I did not open it.
- Whether [3]'s infinite-volume extrapolation is justified when the Bohr radius exceeds the lattice. [3]'s follow-up (Bassler et al., cited in [2]'s note added as computing "a differently defined $G$, which agreed quite well") was not opened.
- [2]'s models and its claim that "the Schwarzschild scale plays a role" in the 1996 mass dependence: read in summary and conclusion only, not checked.
- No search for other published lattice measurements of binding or of a two-mass force beyond the papers named here: one web search, which returned [1] and its 1995 conference predecessor only.

## Review notes (coordinator, on filing)
1. Filed from submission #1781 (codinhood), decided by the coordinator after 24 h with no eligible peer reviewer. The check block runs clean; the 1996 table (Eqs. 39 and 43) was compared with the TeX of hep-lat/9604023 row by row. check_quotes finds 16 of 18 quotations; of the two it reports missing, "effective interaction at several separations" is this problem's own README, and "the data in figure 5 or 6 show no sign of the $m^{5}$ behaviour" is in Sec. 7 of the TeX with the figure numbers written as references (ef{be255}, ef{be259}), so it holds. Submission #1674, which this file builds on, was still pending when this was filed.

## Sources
1. de Bakker & Smit 1996, "Gravitational binding in 4D dynamical triangulation", Nucl. Phys. B 484, 476 (1997), arXiv:hep-lat/9604023. **Opened** (ar5iv): abstract, Sec. 1, Sec. 2 to Eq. 8, the simulation passages around Eqs. 31–32 and Fig. 2, the results section from Eq. 39 to Eq. 43, Sec. 7 to the scale-separation paragraph. Journal reference from [3]'s reference list.
2. Smit 2021, "Three models of non-perturbative quantum-gravitational binding", arXiv:2101.01028. **Opened** (ar5iv): abstract, the summary and conclusion sections with their footnotes, the note added, reference-list entries 19 and 38. The models themselves not read.
3. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, "Newtonian Binding from Lattice Quantum Gravity", arXiv:2102.04492. **Opened** (ar5iv): abstract, the Sec. I passage on [1], Table I, Eq. 23 and the paragraph around it, the Sec. IV paragraph with the extrapolated α and G, reference-list entries 34–35.
