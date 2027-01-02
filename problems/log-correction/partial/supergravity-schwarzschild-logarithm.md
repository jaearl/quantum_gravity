# Supergravity: the Schwarzschild logarithm for every N, and its tie to the counted BPS logarithm

- kind: literature
- status: speculative
- by: codinhood

## Claim
For the supergravity row there is no count of non-extremal microstates. What supergravity fixes is the Euclidean target, and it can be pinned to a number that string theory has matched:

1. **Two sources, one set of weights (computed).** Charles & Larsen's anomaly table [2, Sec. 4.1], evaluated on Schwarzschild (Q = 0, where C_local = 4(c − a)), gives exactly Sen's field weights [1, Eq. 1.2]. This holds for each N = 2 multiplet, with bosons and fermions checked separately. The match needs Sen's n_{3/2} to count **Majorana** spin-3/2 fields, while his n_F counts Dirac fields. Taking n_{3/2} as Dirac gravitini gives 281.5/90 for the N = 2 gravity multiplet instead of 165/90.
2. **Pure N-extended supergravity on Schwarzschild (computed).** C_local = 41/12, 11/6, 0, −2, −4, −6, −10 for N = 1, 2, 3, 4, 5, 6, 8 (N = 7 has N = 8's fields). For N ≥ 2 this is (11 − 11(N − 2) − n_V + n_H)/6. N = 4 gives −2 for any number of N = 4 vector multiplets, because each one is an N = 2 vector plus a hyper, which add to zero. The coefficient of ln A_H is (C_local − k)/2, with k = 1, 0, 3 in Sen's three ensembles [1, Eqs. 3.12, 3.16, 3.21]. For N = 8 that gives −11/2, −5 and −13/2.
3. **Same C_local as the BPS hole (computed from [2]; compared with [1]).** For N ≥ 2, c = 0 [2], so only the Euler term survives, and ∫E₄ = 64π² both on Schwarzschild and on the BPS near-horizon geometry. So Schwarzschild and the BPS hole share C_local. They differ only by the zero-mode/ensemble integer. C_local + 2 reproduces every four-dimensional row of Sen's Table 1 (extremal BPS, ln Λ with A ∼ Λ²): (23 + n_H − n_V)/6, 2, 0, −2, −4, −8 for N = 2, 3, 4, 5, 6, 8. Of these, the N = 4 and N = 8 rows are marked as matched by microscopic counts [1, Table 1]. So for N = 4 and N = 8, the C_local that enters Schwarzschild's logarithm (−2 and −10) is the same number that string theory's BPS counts already reproduce. The non-extremal comparison still has nothing to compare with.

## Read in the sources
- [1, Sec. 1, Eq. 1.2]: C_local = (1/90)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 424), with "$n_F$ massless Dirac fields and $n_{3/2}$  massless spin 3/2 fields, all minimally coupled to gravity without any other interactions". The weights are cited (to 1104.3712 among others), not rederived.
- [1, Sec. 1, Table 1]: extremal BPS logarithms in ln Λ: N = 4 CHL and K3 × T² 0 (✓ microscopic), type II on T⁶ −8 (✓), N = 2 (1/6)(23 + n_H − n_V), N = 6 −4, N = 5 −2, N = 3 2 (all "?").
- [1, Secs. 3.1–3.2]: ensembles; at D = 4, k = 1 (mass and J₃ fixed), 0 (all angular momenta), 3 (rotation singlets); ln a = ½ ln A_H.
- [2, Sec. 3.4.3]: "The gravity multiplet consists of the graviton, two Majorana gravitini, and the graviphoton". The heat kernel includes "an overall factor of $-1/2$ to account for fermion statistics and the Majorana condition" and the six Majorana ghosts. The net fermionic coefficient is (4π)²a₄ = −(1/360)(233 R_{μνρσ}R^{μνρσ} − 8R_{μν}R^{μν} + F-terms) for the two gravitini together.
- [2, Sec. 4.1, Table 1]: bosons c = (137 + 12(N − 2) − 3n_V + 2n_H)/60, a = (106 + 31(N − 2) + n_V + n_H)/90; fermions c = −(same), a = (−589 + 41(N − 2) + 11n_V − 19n_H)/360. The text says "the bosonic and fermionic values of $c$ for any full $\mathcal{N}=2$ multiplet exactly cancel".
- [2, Sec. 4.3]: ∫W² = 64π² + (Q⁴ term), χ = 2. δS = (1/12)((11 + 6C_zm) − 11(N − 2) − n_V + n_H) log A_H, with C_zm = 2 (BPS), −4 (extremal rotating), −1 (non-extremal rotating).

## Computed here
- **Item 1.** At Q = 0, C_local = (1/16π²)∫(cW² − aE₄) = 4(c − a). Gravity multiplet: bosons 4(137/60 − 106/90) = 199/45 = (424 − 26)/90 (graviton plus graviphoton, Sen's 398). Fermions 4(−137/60 + 589/360) = −233/90 = 2 × (−233/180), Sen's weight per n_{3/2} unit, so one unit is one Majorana gravitino. Differences in n_V, n_H, N give each extra multiplet:

| N = 2 multiplet | [2] bosons | Sen bosons | [2] fermions | Sen fermions |
|---|---|---|---|---|
| vector (V, 2 Majorana, 2 scalars) | −11/45 | (−26 + 4)/90 | 7/90 | 7/90 (one Dirac) |
| hyper (2 Majorana, 4 scalars) | 4/45 | 8/90 | 7/90 | 7/90 |
| gravitino (ψ, 2V, 1 Majorana) | −26/45 | −52/90 | −113/90 | (−233/2 + 7/2)/90 |

  The hyper fermions have Pauli couplings to the background field [2, Sec. 2.6], which vanish at Q = 0, so Sen's minimal-coupling condition holds there.
- **Item 2.** Content of pure N-extended supergravity (gravitini, vectors, Majorana spin-½, scalars): N = 3 (3, 3, 1, 0), N = 4 (4, 6, 4, 2), N = 5 (5, 10, 11, 10), N = 6 (6, 16, 26, 30), N = 8 (8, 28, 56, 70). These are standard. As a check, each equals [2, Sec. 2.7]'s N = 2 decomposition, with (n_V, n_H) = (0, 0), (1, 0), (3, 1), (7, 4), (15, 10) plus N − 2 gravitino multiplets. The N = 5 entry (3, 1) is my decomposition; [2] lists N = 4, 6, 8. For N = 1, only Sen's formula applies ([2] is N ≥ 2): pure 41/12; a chiral multiplet adds 1/12 and a vector multiplet −1/4.

| N | C_local | ln A_H coefficient: k = 1 | k = 0 | k = 3 | C_local + 2 (Sen Table 1, ln Λ) |
|---|---|---|---|---|---|
| 0 (pure gravity) | 212/45 | 167/90 | 106/45 | 77/90 | – |
| 1 | 41/12 | 29/24 | 41/24 | 5/24 | – |
| 2 | 11/6 | 5/12 | 11/12 | −7/12 | 23/6 ✓ |
| 3 | 0 | −1/2 | 0 | −3/2 | 2 ✓ |
| 4 | −2 | −3/2 | −1 | −5/2 | 0 ✓ |
| 5 | −4 | −5/2 | −2 | −7/2 | −2 ✓ |
| 6 | −6 | −7/2 | −3 | −9/2 | −4 ✓ |
| 8 | −10 | −11/2 | −5 | −13/2 | −8 ✓ |

  [2]'s Kerr–Newman formula with C_zm = −1 equals the k = 1 column for every N. For N = 8 it gives −11/2, which is −5.5 as in `sources/notes/1505.01156.md`.
- **Item 3.** With c = 0, a₄ = −aE₄/16π². C_local = −2aχ for both geometries (χ = 2). Sen's BPS ln Λ coefficient is 2 × (C_local + C_zm)/2 = C_local + 2. The table's last column matches all six four-dimensional rows of [1, Table 1].

```check
from fractions import Fraction as F
def sen(nS=0, nV=0, nD=0, n32=0, grav=0):
    return F(1, 90) * (2*nS - 26*nV + 7*nD - F(233, 2)*n32 + 424*grav)
def cl(N, nV, nH):
    cb = F(1, 60)*(137 + 12*(N-2) - 3*nV + 2*nH); ab = F(1, 90)*(106 + 31*(N-2) + nV + nH)
    af = F(1, 360)*(-589 + 41*(N-2) + 11*nV - 19*nH)
    return 4*(cb - ab), 4*(-cb - af)          # C_local = 4(c - a) on Schwarzschild: bosons, fermions
g = cl(2, 0, 0)
assert g == (sen(nV=1, grav=1), sen(n32=2))           # n32 counts Majorana gravitini
assert sen(n32=1) != g[1] and 398 - F(233, 2) == F(563, 2)   # Dirac reading would give 281.5/90
d = lambda N, nV, nH: tuple(x - y for x, y in zip(cl(N, nV, nH), g))
assert d(2, 1, 0) == (sen(nV=1, nS=2), sen(nD=1))     # vector multiplet
assert d(2, 0, 1) == (sen(nS=4), sen(nD=1))           # hyper multiplet
assert d(3, 0, 0) == (sen(nV=2), sen(n32=1, nD=F(1, 2)))   # gravitino multiplet
content = {3: (3, 3, 1, 0), 4: (4, 6, 4, 2), 5: (5, 10, 11, 10), 6: (6, 16, 26, 30), 8: (8, 28, 56, 70)}
decomp = {3: (0, 0), 4: (1, 0), 5: (3, 1), 6: (7, 4), 8: (15, 10)}
table1 = {3: 2, 4: 0, 5: -2, 6: -4, 8: -8}            # Sen Table 1, ln Lambda, BPS
expect = {3: 0, 4: -2, 5: -4, 6: -6, 8: -10}
for N, (ps, v, m, s) in content.items():
    nV, nH = decomp[N]
    assert (2 + (N-2), 1 + 2*(N-2) + nV, (N-2) + 2*nV + 2*nH, 2*nV + 4*nH) == (ps, v, m, s)
    C = sen(nS=s, nV=v, nD=F(m, 2), n32=ps, grav=1)
    assert C == sum(cl(N, nV, nH)) == expect[N] == F(11 - 11*(N-2) - nV + nH, 6)
    assert F(5 - 11*(N-2) - nV + nH, 12) == (C - 1) / 2   # Charles-Larsen C_zm = -1 is Sen's k = 1
    assert C + 2 == table1[N]
assert sen(n32=2, nV=1, grav=1) == F(11, 6) and sen(n32=1, grav=1) == F(41, 12)
assert [x + 2 for x in (F(11 - 0 + 0, 6),)] == [F(23, 6)]   # N = 2 row: (23 + nH - nV)/6 at nV = nH = 0
assert sen(nS=2, nD=F(1, 2)) == F(1, 12) and sen(nV=1, nD=F(1, 2)) == F(-1, 4)   # N = 1 chiral, vector
assert (expect[8] - 1) / 2 == F(-11, 2) and (expect[8] - 3) / 2 == F(-13, 2)
near(float(F(212, 45)), 4.7111, rel=1e-4)
```

## What it assumes
- One loop, massless fields, two-derivative supergravity at a generic point in moduli space (no gauging, no masses). [1, Sec. 2, opening] lists "a variety of extended supergravity theories at generic point in the moduli space" as covered. Sen argues that higher loops do not change the coefficient, but does not prove it [1, Sec. 2.5].
- At Q = 0 every embedding of Schwarzschild (BPS branch or not) has all matter fields zero, so only the field content matters (argued). Castro, Godet, Larsen & Zeng [3] find c = 0 only for N ≥ 6 on the charged non-BPS branch (abstract only). That does not reach Q = 0.
- Item 3's "same C_local" compares the bulk heat-kernel constant. The BPS numbers in [1, Table 1] include their own boundary and zero-mode treatment, which I did not open. The agreement of all six rows is the evidence.
- The Majorana reading of n_{3/2} is inferred from the match with [2]. [1] states no spin-3/2 convention.

## What it leaves open
- A count of non-extremal states in any theory whose low-energy limit is N ≥ 1 supergravity. [2, Sec. 1] says "there is not yet a microscopic theory of black hole entropy" for non-extremal holes. Supergravity alone has no definition of the states (`survey/supergravity/bh-entropy.md`).
- Which ensemble a future count would use: k changes the N = 8 answer between −5 and −13/2.
- Whether N = 3's C_local = 0 (the logarithm is then only the ensemble term) has a structural reason. Here it is just the sum of an N = 2 gravity multiplet (11/6) and one gravitino multiplet (−11/6).
- `sen-coefficient-by-size.md` counts a Majorana field as half a Dirac field for spin ½. Item 1 supports that for spin ½ and shows that spin 3/2 is counted differently in Eq. 1.2. No file on main uses n_{3/2} with the Dirac reading (I checked by grep for "233").

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened**: TeX source, Sec. 1 (Eq. 1.2, Table 1 and caption), Sec. 2 opening, the Sec. 2.3 footnote on supersymmetric theories, and Secs. 3.1–3.2 via `sources/notes/1205.0971.md`.
2. Charles & Larsen 2015, "Universal Corrections to Non-Extremal Black Hole Entropy in N ≥ 2 Supergravity", arXiv:1505.01156. **Opened**: TeX source, Secs. 3.4.3 (gravitino heat kernel), 4.1 (Table 1 and text), 4.2, 4.3.
3. Castro, Godet, Larsen & Zeng 2018, "Logarithmic Corrections to Black Hole Entropy: the Non-BPS Branch", arXiv:1801.01926. Abstract only (search result).
4. Charles, Larsen & Mayerson 2017, JHEP08(2017)048. Not opened (search result: c = 0 extended to more non-supersymmetric holes).
