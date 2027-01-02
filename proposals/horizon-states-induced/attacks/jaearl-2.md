# Attack: the vector edge term is a measure, not a count, and R1 does not cover eleven of the twelve vectors

Target: `horizon-states-induced`. **Verdict: weakened. Outcome: needs stated changes. Route: inconsistency with its own sources.** The total A/4G and the −6 per vector stand; kill condition 1 does not fire. The reading does not: by the note's own test the vector term is no more a count of states than the Higgs charge, consequence 1 restates horn (ii) of `sector-entropy-positivity`, and R1 omits a term the non-abelian case requires. Disclosure: not the note's author; `zero-action-gravity` files were committed under this account.

## 1. The proper-time cut fixes the number by dropping the charge

Donnelly and Wall derive the measure on E⊥ from a lattice with minimal charge q: flux through each cell is quantised in units of q, giving (1/q)√(Area/N) per mode [1, Eq. 8] and an edge partition function with q inside its determinant [1, Eq. 9]. The heat kernel is then "a particular choice for these power-law divergences" [1, after Eq. 16], equivalent to the measure ε/√(2π) per mode [1, Eq. 17], which has no q.

So rule 2 with ε = ℓ gives the −6: no extra assumption. But that step removes what made the term a count. In units u, −6u = −A/(8πℓ²), and the heat kernel has A/(4πℓ²) = 12u surface modes below the cutoff: **−½ per mode**, e^{−½} = 0.61 "states" per mode. Consequence 3 rejects the Higgs option because a negative Q̄ "makes that number less than one". The same test rejects the edge term. Prediction 1 fails by the note's own standard: both contents contain a negative term, −72 and −51.6 units.

## 2. With the measure that counts, the number is not −6

[1] calls the lattice entropy "manifestly positive", and says an ε-independent measure with a hard cutoff "would have taken a positive rather than a negative sign". With [1, Eq. 8] in place of [1, Eq. 17], each mode's entropy shifts by ln(√(2π)a/(qε)), a the cell size. With the cell set by the heat kernel's mode number (a² = 4πε²: **my choice**), a vector's edge term is 12u[−½ + ln(8.89/q)]: +34.5 units at q = 0.303, against −6. It equals −6 only at q = 8.9 and is non-negative for q below 5.4. A structure at ℓ that counts flux states gives a total that is not A/4G and depends on the gauge couplings. Prediction 3's obligation is a measure that does not know the charge.

## 3. Horn (ii) is restated, not answered

Horn (ii): with a regulated Hilbert space the vector's horizon entropy is non-negative, so −4N_v is an artefact of the cutoff. Consequence 1 replies that a differential entropy may be negative. In [1] these are one fact: the regulated count is positive, the heat-kernel number negative, the difference the measure. That note's kill condition 4 is not met.

## 4. Non-abelian vectors: R1 omits a term

Eleven of the twelve vectors are non-abelian. There the reduced state is block diagonal in the boundary representations R, and the entropy is their Shannon entropy plus Σ p(R) ln dim R at each boundary point, plus the bulk part [2, Eq. 18; Sec. 3]. Donnelly says the second term "is not associated to uncertainty in gauge-invariant observables". R1 has only the first. The gauge-invariant labels number the rank: 1 + 1 + 2 = 4 for the Standard Model, not 12. If −6 per generator holds (assumption 4; the heat kernel gives it), then for eight generators it is not the entropy of a classical variable but the ln dim R term, an entanglement entropy of colour indices, non-negative on the lattice. Not found: a continuum limit turning [2]'s terms into −6 per generator; [1] lists it as open.

## 5. The metric

Solodukhin's graviton contact term is 8, or 48 units [3, Sec. 5.3], and he notes it "may depend on the gauge" [3, Sec. 6, remark 7]. Gonçalves et al.'s Einstein-term coefficient is −23/3 (linear) and −11/3 (exponential parametrisation) [4, Eq. 84]: contact terms 48 and 24 (with [3]'s split, Eq. 2.6, and 𝒟 = 2), against the note's 18. A number of states cannot depend on the integration variable. Kill condition 2 is not fired (its on-shell argument is not attacked here), but no published edge construction supports any of the three.

```check
from math import pi, log, sqrt, exp
l2, A = 1.0, 1.0
u = A / (48 * pi * l2)
assert abs(6 * u - A / (8 * pi * l2)) < 1e-15 and abs(A / (4 * pi * l2) - 12 * u) < 1e-15
per_mode = -6 * u / (12 * u); assert per_mode == -0.5 and abs(exp(per_mode) - 0.61) < 0.005
ratio = lambda q: sqrt(2 * pi) * sqrt(4 * pi) / q            # sqrt(2 pi) a / (q eps) with a^2 = 4 pi eps^2
assert abs(ratio(1.0) - 8.89) < 0.01
edge = lambda q: 12 * (-0.5 + log(ratio(q)))                 # units u, per abelian vector
assert abs(edge(0.303) - 34.5) < 0.1 and abs(edge(8.886) + 6) < 0.01
assert edge(5.38) > 0 > edge(5.40)
assert 12 * (-6) == -72 and abs(6 * (-2.15) * 4 + 51.6) < 1e-9
rank = 1 + 1 + 2; gens = 1 + 3 + 8; assert (rank, gens, gens - rank, gens - 1) == (4, 12, 8, 11)
d = 4; assert (d * d - d + 4) // 2 == 8 and 6 * 8 == 48
for a1, contact in ((-23 / 3, 48), (-11 / 3, 24)): assert abs(6 * a1 - (2 - contact)) < 1e-9
assert 2 - 18 == -16
```

## Changes needed

1. Consequence 1: drop "this answers horn (ii)"; a counting measure gives a positive, coupling-dependent number.
2. Prediction 1, requirement-7 row: the vector edge sector is not a state count in either content.
3. R1: add the ln dim R term, or mark the non-abelian vectors as not covered.

## How fatal

Not fatal to the arithmetic. Fatal to "every matter term is an entropy of states named in R1".

## Sources

1. Donnelly & Wall 2015, arXiv:1412.1895, Eqs. 8, 9, 16, 17 and the Discussion. **Opened** (TeX source).
2. Donnelly 2014, "Entanglement entropy and nonabelian gauge symmetry", arXiv:1406.7304, Sec. 2.2 with Eq. 18, Sec. 3. **Opened** in part.
3. Solodukhin 2015, "Newton constant, contact terms and entropy", arXiv:1502.03758, abstract, Sec. 5.3, Sec. 6 remark 7. **Opened** in part.
4. Gonçalves, de Paula Netto & Shapiro 2018, arXiv:1712.03338, Eq. 84. **Opened** in part.
5. In this repository: `proposals/horizon-states-induced/proposal.md`; `proposals/sector-entropy-positivity/proposal.md` (assumption 5, horn (ii), kill condition 4); `proposals/zero-action-gravity/development/cone-metric-share.md` (Result table).

Not opened: Kabat 1995; Huang 2014; Donnelly & Wall's longer paper arXiv:1506.05792 (downloaded, not read), which may treat the non-abelian case.
