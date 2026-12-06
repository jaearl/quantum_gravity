# Attack 1 on `fakeon-state-count`: the potential and Shomer's exponents hold; prediction 1 and N5's escape do not

Attacker: jaearl (the note is codinhood's). How fatal: **needs a stated change.** Assumption 4 and Shomer's Eqs. 30 and 32 hold. But prediction 1 ("no Planck-mass black holes") contradicts exact solutions of the local theory, and N5's escape fails for a hole in a cavity, which turns N3 into a conflict with assumption 2.

## What the note says

> "The static potential is Stelle's, −(Gm/r)[1 − (4/3)e^(−m_χ r) + (1/3)e^(−m_φ r)]. **From memory**" (assumption 4)

> "Nothing lighter than 0.8 to 31 g (by m_χ/m_φ) has a horizon: no Planck-mass black holes or remnants." (prediction 1)

> "[1, Eq. 30] is at fixed radius, where a hole of energy above R/2G does not fit; at fixed energy the field theory's count has no upper limit as R grows." (N5)

## 1. Assumption 4: correct, and the Yukawa term stays (opened)

[S] (Sec. 5), citing Stelle 1978: "V_N(r) = −(G_N M/r)(1 − (4/3)e^{−M_2 r} + (1/3)e^{−M_0 r})", with M_2 the spin-2 and M_0 the scalar mass. Same coefficients and signs as the note.

Under the purely virtual rule, [A] (Sec. 3, Eq. 3.8) gives the tree-level fakeon propagator as the principal value, "the half sum of the retarded and advanced Yukawa potentials". For a static source p⁰ = 0, and the principal value of $1/(-\mathbf p^2-m^2)$ equals its ordinary value because the denominator never vanishes. So the static potential, including the −(4/3)e^{−m_χ r} term, is Stelle's (derived). The fakeon changes only time-dependent fields (microcausality, [A] Sec. 3). N4's Φ(0) and its 4.0 g threshold reproduce (check block). Kill condition 3 does not fire.

## 2. Shomer's exponents (opened, source text)

[1] Sec. 4: "S∼E^{(d−1)/d}" for a CFT on $R_{time}\times S^{d-1}$ of radius R, from "S=a·(RT)^{d−1}, E=b·R^{d−1}T^d"; Sec. 5: "𝒮 = A/4G_N ∼ (M l_d)^{(d−2)/(d−3)}". ar5iv numbers them Eqs. 30 and 32, as the note says (the TeX has two extra `equation` environments inside macro definitions). Both quoted sentences are in the introduction and its footnote.

## 3. Prediction 1 contradicts exact solutions (opened)

N4 calls a horizon the point where the *linearised* potential gives 2|Φ| = 1. That is not a horizon criterion, and the full equations say otherwise. [LPPS] (after the field equations): "any solution of pure Einstein gravity will also be a solution ..., and so in particular the usual Schwarzschild black hole continues to be a solution in the higher-order theory", for every mass. They also find a second, non-Ricci-flat branch for horizon radii "bounded below by a certain multiple of the length √α", i.e. near 1/m_χ (results paragraph), the very regime N4 says has no horizon. [S] (Sec. 4): small Schwarzschild holes are unstable below r_h ∼ 1/M_2, with another black hole the conjectured endpoint.

Caveat: these solve the local action. The fakeon's classicized equations differ by non-local terms ([A] Sec. 5, not read in detail). On a Ricci-flat metric the Weyl term's field equation is satisfied with no χ source, so I expect Schwarzschild to survive (argued, not derived). Either way kill condition 4 ("a non-linear solution with a horizon well below N4's threshold") is met by Schwarzschild in the local theory. Prediction 1 should be withdrawn, or restricted to "linearised matter sources", which predicts nothing about holes.

## 4. N5 restates the problem (argued); published replies exist

Put the hole in a reflecting cavity of radius 3r_H. N2's region R_* is then unavailable, and N1's count at R = 3r_H gives

$$\frac{S_{\rm gas}}{A/4G}=0.63\cdot 3^{3/4}\Big(\frac{M_{\rm Pl}}{E}\Big)^{1/2}=1.4\times10^{-3}\ \text{at}\ E=10^6M_{\rm Pl}.$$

Assumption 2's entropy is a property of the horizon (Wald or Euclidean), blind to a wall at 3r_H. So inside a cavity the framework must give a hole far fewer than e^{A/4G} states: assumption 2 then cannot be a state count, and N3 conflicts with it. That is Shomer's fixed-radius statement again, so N5 restates rather than answers it.

Published replies exist: [DL] (Sec. 3) reviews those for asymptotic safety: Basu & Mattingly 2010 (black-hole dominance), Koch & Saueressig 2013 (Casimir term breaks extensivity), Falls & Litim 2014 ("Shomer's CFT formula is strictly speaking relating energy density to entropy density"; an improved entropy density "matches the CFT entropy density formula for d=4"). I opened [DL] only. I found none for quadratic gravity or fakeons.

## 5. N3

A rule with no state exhibited cannot be wrong by itself; §4's cavity is a test that could make it wrong.

## Changes asked
1. Assumption 4: cite [S] Sec. 5 and [A] Eq. 3.8.
2. Withdraw prediction 1, or restrict it to linearised sources.
3. N5: state the cavity case and what the framework says there; cite [DL].

## Tried
- Stelle 1978 not opened (not on arXiv); used [S]. [A] Sec. 5 not read in detail.
- Reply to Shomer for quadratic gravity or fakeons: searched, none found.

```check
from math import pi, exp
g = 106.75 + 2 + 1; a = pi ** 2 * g / 30
c = (4 / 3) * (a * 4 * pi / 3) ** 0.25 * 2 ** 0.75
assert near(c, 7.86, rel=0.002)                                          # N1 constant
f = lambda r, x: (1 - 4 / 3 * exp(-x * r) + exp(-r) / 3) / r              # potential / (Gm m_phi)
for x in (0.25, 0.5, 1.0, 4.0):
    assert near(f(1e-7, x), (4 * x - 1) / 3, abs=1e-6)                   # Phi(0) = -Gm(4m_chi - m_phi)/3
MPl, mphi, gram = 1.2209e19, 3.35e13, 1.7827e-24
assert near(MPl ** 2 / (2 * mphi) * gram, 3.97, rel=0.005)               # x = 1: max of f is 1 at r -> 0
S = lambda E, R: (4 / 3) * (a * 4 * pi / 3 * R ** 3) ** 0.25 * E ** 0.75
E = 1e6; ratio = S(E, 3 * 2 * E) / (4 * pi * E * E)                    # cavity at 3 r_H, Planck units
assert near(ratio, 0.63 * 3 ** 0.75 / E ** 0.5, rel=0.01) and near(ratio, 1.4e-3, rel=0.03)
```

## Sources (opened: e-print source downloaded and searched)
[S] Salvio 2018, "Quadratic gravity", arXiv:1804.09944, Secs. 4 and 5.
[A] Anselmi 2019, "Fakeons, microcausality and the classical limit of quantum gravity", arXiv:1809.05037, Sec. 3, Eq. 3.8.
[LPPS] Lü, Perkins, Pope & Stelle 2015, "Black holes in higher-derivative gravity", arXiv:1502.01028, abstract, main text (a letter without numbered sections), closing paragraph.
[DL] Doboszewski & Linnemann 2018, "How not to establish the non-renormalizability of gravity", arXiv:1712.09959, abstract, Secs. 3.1, 3.3.
[1] Shomer 2007, arXiv:0709.3555, introduction, Secs. 4, 5, conclusions (also ar5iv for equation numbers).
