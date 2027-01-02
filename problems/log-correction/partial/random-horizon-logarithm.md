# Random-surface horizons: the logarithm when the horizon geometry is summed over

- kind: literature
- status: speculative
- by: codinhood

## Claim
The one published logarithm I found for a horizon whose own two-dimensional geometry is summed over is Solodukhin's random-surface result (arXiv:1112.4662). That sum is the continuum form of what a triangulation approach would do with the horizon surface. This file reads it, converts it to Sen's units for Schwarzschild, and records two candidate targets for a causal dynamical triangulations (CDT) row. Neither is a CDT result.

1. **Solodukhin's coefficient in Sen's units (computed).** Sen's local coefficient per field on Schwarzschild is C_local = 4(c − a), in units of ln a. Summing the horizon over random surfaces of fixed area turns it into C_rand = 4c − (36/5)a = C_local − (16/5)a. Field by field this gives:
   - conformal scalar: 1/75 (Sen: 2/90);
   - Dirac fermion: −1/50 (Sen: 7/90);
   - Maxwell field: −21/25 (Sen: −26/90).

   For the Standard Model's matter fields, taken massless, the matter part changes from −293/180 ≈ −1.63 to −3143/300 ≈ −10.48 (45 Weyl fermions), or from −136/90 to −788/75 with 48 Weyl fermions. Most of the change comes from the vectors.
2. **Supergravity (computed).** For N ≥ 2 in Charles and Larsen's convention, c = 0, so C_rand = (9/5) C_local. That is 33/10 for N = 2 (Sen: 11/6), −18/5 for N = 4 (Sen: −2) and −18 for N = 8 (Sen: −10).
3. **Pure gravity is not fixed (computed, with a reason).** C_rand needs a on its own, but a Ricci-flat background fixes only c − a. The graviton's value is C_rand = 212/45 − (16/5)a_g. Charles and Larsen's Einstein–Maxwell split, read with a free Maxwell graviphoton, gives a_g = 181/180 and C_rand = 112/75 ≈ 1.49. Their own table assigns a vector multiplet 1/90 to a, while the free fields give 16/90, so a depends on how the background's field equations are used. This value is one choice, not a prediction.
4. **Counting the surfaces themselves (read, then argued).** Solodukhin's ensemble divides out the partition function of the surfaces, Z ∝ A^(−7/2) at h = 0 ([1], Eq. 14-3 at d = 0; exponent γ_str − 3 with γ_str = −1/2). A count that included the horizon's geometries as states would add −7/2 ln A, which is −7 in units of ln a, whatever the field content.
5. **Tie to CDT (argued).** Dittrich and Loll's product triangulations describe the horizon fibre as a superposition of trivalent planar graphs ([4], Sec. 2.3). Over a vertex of the base it is a single such graph, which is a two-dimensional dynamical triangulation. If CDT's horizon fibres fall in the d = 0 (pure 2D gravity) universality class, items 1–4 are the logarithms such a count would be compared with. That is an assumption: the generic fibre is three graphs superposed, and CDT weights fibres by the four-dimensional action, not the two-dimensional measure.

## Read in the sources
- [1, abstract]: the horizon case is when "both the intrinsic metric on the entangling surface and the spacetime metric  are fluctuating".
- [1, Sec. 3, Eqs. 14-2, 14-3, 16, 17]: the DDK scaling gives Z_d(A) = C A^{(1−h)Q/q − 1}, with Q = √((25 − d)/3) and q = −Q/2 + ½√(Q² − 8), and Γ(α) = (1/12)(1 − h)[d − 25 − √((25 − d)(1 − d))] + 2. These are valid for d < 1. For a non-conformal scalar on a product space this gives (1 − h)/20 ln A, against (1 − h)/36 for a fixed surface (Eq. 14).
- [1, Sec. 4, Eq. 21]: a₂ = A E₄ + B I₄, with E₄ = (Riem² − 4Ric² + R²)/64 and I₄ = −(Riem² − 2Ric² + R²/3)/64. So A and B are the Euler and Weyl anomaly coefficients, a and c up to one common factor. The source adds: "Taking that for a scalar field $A=B/3$".
- [1, Sec. 5, Eq. 39]: ⟨S⟩ = N A/(48π ε²) − ((9/10)Aπ²(1 − h) − ½Bπ²𝒦) ln A, in an ensemble with fixed area, genus and 𝒦 = (1/8π)∫K_Σ. For "the Schwarzschild black hole, the Kerr black hole including the extreme Kerr black hole", 𝒦 = 1, and the log term is proportional to (9/5)A − B, where "the log  term in the entropy of the classical   horizon" is proportional to (A − B). The paper claims Eq. 39 "is the entropy of a (black hole or cosmological) horizon" in full quantum gravity, with gravitons included in A and B.
- [2, Sec. 3.3, eqs. a2n_scalar and a2n_spinor; Sec. 3.4, eqs. hk_vector_b and hk_gravity_b]: on backgrounds with R = 0 and F = 0, (4π)²a₄ is (1/180)(Riem² − Ric²) for a scalar, (1/360)(7Riem² + 8Ric²) for a Dirac spinor (a₀ = −4), (1/180)(−11Riem² + 86Ric²) for the vector multiplet's bosons (a vector and two scalars) and (1/180)(199Riem² + 26Ric²) for the gravity multiplet's bosons. Table 1's c and a are as recorded in `supergravity-schwarzschild-logarithm.md`.
- [4, Sec. 2.3]: the geometries of triangle, edge and vertex towers are "uniquely characterized by superpositions of three, two and a single monochrome trivalent planar graph". [4, Sec. 1, footnote]: the paper's counting "has nothing to do with a counting of microstates".

## Computed here
- **9/10 and 1/20.** From Eq. 16 at h = 0, Γ(0) = −1/2 and dΓ/dd at d = 0 is (1/12)(1 + 26/10) = 3/10. With d = (1 − α)/6 (Sec. 3) this gives 1/20, which is Eq. 17. With d = −3Aπ²(1 − α) (Sec. 5) it gives (9/10)Aπ², which is Eq. 39. The ratio to the fixed surface is 6 × 3/10 = 9/5 in both places: (1/20)/(1/36) = 9/5.
- **a and c from [2].** With R = 0, the expansion (4π)²a₄ = x Riem² + y Ric² = cW² − aE₄ gives x = c − a and y = 4a − 2c. This gives (a, c) = (1, 3)/360 for the scalar, (11, 18)/360 for the Dirac field, and (62, 36)/360 for Maxwell (vector multiplet minus two scalars). The scalar's a/c = 1/3 is [1]'s A = B/3. And 4(c − a) gives Sen's weights 2/90, 7/90 and −26/90.
- **Conversion.** [1]'s classical and random coefficients have the same prefactor (−π²/2 at h = 0 and 𝒦 = 1), so random/classical = ((9/5)a − c)/(a − c). Scaling Sen's C_local = 4(c − a) by this ratio gives C_rand = 4c − (36/5)a.
- **Totals.** Item 1's Standard Model sums are over 4 scalars, 12 vectors and 22.5 or 24 Dirac fields. Adding Sen's 424/90 to the classical sums gives back 37/12 and 16/5 (`sen-coefficient-by-size.md`). Item 2: [2]'s N = 2 pure supergravity has c_b + c_f = 0 and a = 106/90 − 589/360 = −11/24, so C_local = 11/6 and C_rand = 33/10. For N ≥ 2, c = 0, so C_rand = −(36/5)a = (9/5)C_local. Item 3: hk_gravity_b minus Maxwell is (1/180)(212Riem² − 62Ric²), which gives a_g = 181/180 and c_g = 393/180.
- **−7/2.** With d = 0 and h = 0, Q/q − 1 = −7/2 = Γ(0) − 3.

```check
from fractions import Fraction as F
import math
# [1] Eq. 16 (h = 0): Gamma(d) = (d - 25 - sqrt((25 - d)(1 - d)))/12 + 2
G = lambda d: (d - 25 - math.sqrt((25 - d) * (1 - d))) / 12 + 2
near(G(0), -0.5, rel=1e-12)                         # string susceptibility of pure 2D gravity
dG = (G(1e-6) - G(-1e-6)) / 2e-6
near(dG, 0.3, rel=1e-6)                             # dGamma/dd at d = 0 is 3/10
near(dG / 6, 1 / 20, rel=1e-6)                      # [1] Eq. 17: d = (1 - alpha)/6 gives (1 - h)/20
near(3 * dG, 0.9, rel=1e-6)                         # [1] Eq. 39: d = -3 A pi^2 (1 - alpha) gives 9/10 A pi^2
near(F(1, 20) / F(1, 36), 1.8, rel=1e-12)           # [1] Eq. 17 against Eq. 14: the same 9/5
# [1] Eq. 14-3 at d = 0, h = 0: Z ~ A^(Q/q - 1)
Q = math.sqrt(25 / 3); q = -Q / 2 + math.sqrt(Q**2 - 8) / 2
near(Q / q - 1, -3.5, rel=1e-12)
near(Q / q - 1, G(0) - 3, rel=1e-12)
# a, c from [2] on R = 0 backgrounds: (4 pi)^2 a4 = x Riem^2 + y Ric^2 = c W^2 - a E  ->  x = c - a, y = 4a - 2c
def ac(x, y):
    a = (2 * x + y) / 2
    return a, x + a
sc = ac(F(1, 180), F(-1, 180))                      # eq:a2n_scalar
di = ac(F(7, 360), F(8, 360))                       # eq:a2n_spinor (a0 = -4: one Dirac)
mx = ac(F(-11, 180) - 2 * F(1, 180), F(86, 180) + 2 * F(1, 180))   # eq:hk_vector_b at F = 0, minus two scalars
assert sc == (F(1, 360), F(3, 360)) and di == (F(11, 360), F(18, 360)) and mx == (F(62, 360), F(36, 360))
assert sc[0] / sc[1] == F(1, 3)                     # [1] Sec. 4: "for a scalar field A=B/3"
loc = lambda a, c: 4 * (c - a)                      # Sen's C_local per field on Schwarzschild
rnd = lambda a, c: 4 * c - F(36, 5) * a             # random-surface value, same units (ln a)
assert [loc(*f) for f in (sc, di, mx)] == [F(2, 90), F(7, 90), F(-26, 90)]   # Sen's weights 2, 7, -26
assert [rnd(*f) for f in (sc, di, mx)] == [F(1, 75), F(-1, 50), F(-21, 25)]
for a, c in (sc, di, mx):
    assert rnd(a, c) == loc(a, c) * (F(9, 5) * a - c) / (a - c)   # [1]: (9/5 A - B) against (A - B)
# Standard Model taken massless: 4 scalars, 12 vectors, 45 Weyl (22.5 Dirac) or 48 Weyl (24 Dirac)
for nD, cl in ((F(45, 2), F(-293, 180)), (24, F(-136, 90))):
    assert 4 * loc(*sc) + 12 * loc(*mx) + nD * loc(*di) == cl
assert 4 * rnd(*sc) + 12 * rnd(*mx) + F(45, 2) * rnd(*di) == F(-3143, 300)
assert 4 * rnd(*sc) + 12 * rnd(*mx) + 24 * rnd(*di) == F(-788, 75)
# N >= 2 supergravity in [2]'s Table 1 convention: c = 0, so rnd = -(36/5) a = (9/5) C_local
for N, Cl in ((2, F(11, 6)), (3, F(0)), (4, F(-2)), (5, F(-4)), (6, F(-6)), (8, F(-10))):
    a = -Cl / 4
    assert rnd(a, 0) == F(9, 5) * Cl
assert F(9, 5) * -10 == -18 and F(9, 5) * F(11, 6) == F(33, 10)
# N = 2 pure supergravity from [2]'s Table 1 (N = 2, nV = nH = 0): c_b + c_f = 0, a = 106/90 - 589/360
a2 = F(106, 90) + F(-589, 360)
assert a2 == F(-11, 24) and loc(a2, 0) == F(11, 6) and rnd(a2, 0) == F(33, 10)
# pure gravity: rnd = 212/45 - (16/5) a_g; a_g is not fixed by Ricci-flat data
for ag in (F(181, 180), F(0)):
    assert rnd(ag, ag + F(212, 180)) == F(212, 45) - F(16, 5) * ag
near(float(F(212, 45) - F(16, 5) * F(181, 180)), 1.4933, rel=1e-4)
```

## What it assumes
- **Same prefactor.** [1]'s classical coefficient is −(π²/2)(A − B) at h = 0 and 𝒦 = 1. I read this from Eq. 31 plus the B term of Eqs. 34 and 38; the paper says only "proportional to (A − B)". The classical coefficient is taken to equal Sen's C_local/2 per unit ln A, for conformal fields. Both are the integrated trace anomaly; this is checked only through the scalar's A = B/3.
- **Which a, c.** For matter: free conformal fields on R = 0 backgrounds, from [2]. For supergravity: [2]'s Table 1 convention. For the graviton, no unique value exists (item 3).
- **Ensembles.** Sen's zero-mode and ensemble integers (k = 0, 1, 3) are not included. [1]'s ensemble fixes the area, the genus and 𝒦, not the energy, so its relation to Sen's ensembles is not worked out.
- **CDT (item 5).** That CDT's horizon fibres sit in the d = 0 class is assumed, not shown.

## What it leaves open
- A CDT computation: generate configurations with an apparent horizon, using [4]'s counting formulas as the horizon finder, and measure the fibre ensemble's susceptibility exponent. Neither web search found such a simulation.
- The asymptotics of three superposed trivalent planar graphs. [4]'s footnote compares the two-graph case to the 3D CDT matrix model; I found no exponent for three.
- A value of a for the graviton that does not depend on the background's field equations.
- The ln ln A term that [1]'s abstract predicts (Sec. 6, Minkowski case). Not read.

## Sources
1. Solodukhin 2012, "Entropy of random entangling surfaces", arXiv:1112.4662. **Opened** (arXiv TeX): abstract and Secs. 2–5. Sec. 6 not read.
2. Charles & Larsen 2015, "Universal corrections to non-extremal black hole entropy in N ≥ 2 supergravity", arXiv:1505.01156. **Opened** (arXiv TeX, an earlier download): Secs. 3.3–3.4, the equations named above. Table 1 as recorded in `supergravity-schwarzschild-logarithm.md`.
3. Sen 2012, arXiv:1205.0971, Eq. 1.2. **Not opened in this run**: weights as recorded in `sen-coefficient-by-size.md` and `supergravity-schwarzschild-logarithm.md`, and reproduced here from [2].
4. Dittrich & Loll 2005, "Counting a black hole in Lorentzian product triangulations", arXiv:gr-qc/0506035. **Opened** (arXiv TeX): Secs. 1, 2.3, 3.4, 3.5 and 5.
5. Distler & Kawai 1989 (the DDK measure), cited by [1]. **Not opened**.
6. Solodukhin 2011, "Entanglement entropy of black holes", arXiv:1104.3712, cited by [1] for the classical (A − B) term. **Not opened**.
