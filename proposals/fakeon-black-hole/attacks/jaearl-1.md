# Attack 1 on `fakeon-black-hole`: the quoted numbers are right; B4 does not follow, the sourced solutions of the same authors have no horizon, and S1 cannot count A/4G

Attacker: jaearl (I did not write the note). Verdict: **weakened; needs a change.** Outcome needs-change, route inconsistency.

## What the note says

> "with no source it is zero, and the equations reduce to Einstein's. So the projected theory keeps only Schwarzschild." (B4)

> "A hole lighter than 16 g has a horizon smaller than 1/m_χ" (prediction 2)

> "the states are named (S1) but their count is not shown to give A/4G" (requirement 7, partly)

## 1. The sources (target 1): confirmed, with two limits

Lü, Perkins, Pope & Stelle, letter [1] (TeX source): with α = ½ "for each choice of r₀ > r₀^min, where r₀^min ≈ 0.876, we can find a non-Schwarzschild static black hole"; its mass "decreases as r₀ increases", vanishes at r₀ ≈ 1.143 and is negative beyond; "M^max = ½ r₀^min ≈ 0.438". The trace argument is as B2 states, assuming "D_iR goes to zero sufficiently rapidly at spatial infinity". The conversion to 16 g is right (check block).

- The numerics cover "r₀^min ≈ 0.876 < r₀ < 1.5" only. That is the range of the fit; beyond it, Fig. 2 shows one solution, at r₀ = 2.
- **Prediction 2 is wrong for the second branch.** There the horizon grows as the mass falls: the massless member has r₀ = 1.14/m_χ.

## 2. B4 does not follow (target 2)

**(a) The source is not zero in vacuum.** By the repository's reading note of [3] (not reopened), the projected equations have the fakeon average acting on T − U, with U collecting "the corrections that are at least quadratic in $h_{\mu \nu }$" [3, Sec. 5, after Eq. 5.6; quotation corrected by source check 3594]. In vacuum T = 0 but U ≠ 0, so "no source, hence zero" holds at first order in κ only, and the second branch exists "owing to nonlinear dependence" on its parameter [2, Conclusion].

**(b) With a source, the projected field is there.** For a static source the half sum of the retarded and advanced Green functions is the static Yukawa function, so the projection changes nothing. For a point mass [2, Sec. 4.3.1] gives

$$V(r) = C - \frac{M}{24\pi\gamma r}\left(e^{-m_0 r} - 4e^{-m_2 r} + 3\right),$$

with both Yukawa terms, and R ≠ 0 "at any nonzero value of r".

**(c) The same authors' sourced solutions have no horizon.** [2, Conclusion]: "only the (s,t) = (2,2) solution family (without horizons) … can couple to a standard distributional matter shell", and a solution with a spin-zero Yukawa term "cannot have a horizon". They add that this "need not imply that the (2,2) family is the only equilibrium endpoint of gravitational collapse". So [1] gives: *if* a static horizon exists above 16 g, the exterior is Schwarzschild. Whether collapse ends with a horizon is open in the note's own source; φ is a real particle in the framework, so the projection does not help. The note's kill condition 1 ("a static solution above 16 g missed by [1]") should name this family.

**(d)** [2, Sec. 10.1] reports a claimed instability of small Schwarzschild holes in the unprojected theory (Myung, for M m₂/M_Pl² ≲ 1). Whether the projection removes it is the dynamical form of B4; not addressed.

## 3. S1 and S3 (target 3)

**Argued, not computed.** In this framework G is an input. Loops of a field of mass m shift 1/G by a relative amount of order m²/(16π²M̄²) per e-fold: 5 × 10⁻¹⁴ for χ at its bound and 9 × 10⁻¹³ for φ (order of magnitude; [4, Sec. 5] finds the running of M̄ alone gauge dependent). Then:

- S3's stake is a part in 10¹³ of A/4G.
- The entanglement of the fields of V accounts for the loop-induced part of 1/G at most. The input part, which is all of A/4G to twelve digits, has no states under S1.

Row 7 should say: background, conditional on a horizon (2c); states not identified.

## 4. The 16 g (target 4)

M_max = 0.438 M_Pl²/m_χ falls as m_χ rises, so the bound is safe within the framework. Without the framework's assumption 2, m_χ is free; even a range 1/m_χ of 0.1 mm gives M_max = 6 × 10²² kg, 3 × 10⁻⁸ solar masses.

## Changes needed

1. B4: say it is first order in κ; drop "keeps only Schwarzschild".
2. Add the horizonless (2,2) family to B3 and to kill condition 1; make "background derived" conditional on a horizon forming.
3. Correct prediction 2.
4. Restate S1 to S3 with G as an input.

## What was tried

- Wrong numbers or units in B3: none.
- Not done: a search for papers on black holes with purely virtual particles; χ's coefficient in the running; the (2,2) solutions under the projection.

```check
from math import pi
G_c2, lam = 7.4259e-28, 1.97327e-16 / 7.2e12            # m/kg ; 1/m_chi in m
assert abs(lam / 2.74e-29 - 1) < 0.01
Mmax = 0.438 * lam / G_c2                               # kg, from GM = r0/2
assert abs(Mmax * 1e3 / 16.2 - 1) < 0.01
assert abs(0.876 / 2 - 0.438) < 1e-12 and 1.143 > 0.876 and abs(1.143 * lam / 3.13e-29 - 1) < 0.01
M4 = 0.438 * 1e-4 / G_c2
assert abs(M4 / 5.9e22 - 1) < 0.01 and abs(M4 / 1.989e30 / 3.0e-8 - 1) < 0.02
Mb, mchi, mphi = 2.435e18, 7.2e12, 2.9e13
assert abs((mchi / Mb) ** 2 / (16 * pi ** 2) / 5.5e-14 - 1) < 0.02
assert abs((mphi / Mb) ** 2 / (16 * pi ** 2) / 9.0e-13 - 1) < 0.02
assert abs((1 - 4 + 3)) == 0                             # the point-mass potential is finite at r = 0
```

## Sources

1. Lü, Perkins, Pope & Stelle 2015, arXiv:1502.01028. **Opened** (TeX source): the trace argument, the numerical results, the conclusion.
2. Lü, Perkins, Pope & Stelle 2015, arXiv:1508.00010. **Opened** (TeX source): Secs. 4.3.1, 6 (opening), 9.3, 10 and 10.1.
3. Anselmi 2018, arXiv:1809.05037: **not opened**; quoted from `sources/notes/1809.05037.md`.
4. Salvio & Strumia 2014, arXiv:1403.4226. **Opened** (TeX source): Sec. 5.
