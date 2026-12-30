# Sen's extremal and non-extremal Kerr logarithms are one result: they differ by the Schwarzian factor at T ~ 1/a, so a near-extremal count can be compared

- kind: step
- status: speculative
- by: codinhood

## Claim
For pure gravity Sen's Euclidean logarithm is (64/180) ln A for extremal Kerr and (334/180) ln A for non-extremal Kerr at fixed J. Three papers say the two cannot be compared, or need not agree (quoted below). This file argues that they must agree where their ranges meet, and checks that they do. a is the hole's size (A ~ a²), T its temperature, G = 1.

1. **The join (argued, then computed).** The near-extremal one-loop factor at fixed J is a^q (a³T)^{3/2}. The non-extremal one is a^p F(aT). Their ranges meet at 1/a³ ≪ T ≪ 1/a, so F(x) → x^{3/2} for small x and p = q + 3. Corrections in powers of aT change F, not p. Sen's numbers satisfy this exactly, with q = C_local − 4 and p = C_local − 1 for any massless content. In units of ln A, 64/180 + 3/2 = 334/180.
2. **Kerr–Newman (computed).** The same holds at every charge-to-spin ratio tried. The temperature-independent part of Sen's non-extremal C_local, expanded about extremality at fixed J and Q, equals the near-horizon heat-kernel coefficient of Bhattacharyya, Panda & Sen to 14 digits at a/Q = 0.05, 0.3, 1, 3 and 10. For Reissner–Nordström it holds exactly, for any number of minimally coupled scalars, vectors and Dirac fields.
3. **The rotational mode must be counted (computed).** Rakic, Rangamani & Turiaci found only the three Schwarzian modes of Kerr and give 154/180 instead of 64/180. That misses the join by ½ ln A. It is independent support for Kolanowski et al. 2024, who found that the fourth mode was lost to a failure of harmonic gauge.
4. **A target for the bar (argued).** For Kerr "in a stated limit" (near-extremal), the number of states per unit mass at fixed J₃ is ρ(E) ∝ a^{C_local − 4} · a³ · e^{S₀} sinh(2π√(2E/E_q)), with E the energy above extremality and E_q ~ a^{−3}. A microscopic near-extremal count that gives the power of a in front of e^{S₀} therefore fixes the non-extremal logarithm (C_local − 1) ln a as well. No such count exists for four-dimensional Kerr (`extremal-kerr-and-kerr-cft.md`), so the bar is not met.
5. **A sign slip (read, checked).** Rakic et al.'s printed Kerr–Newman function f_hk has the opposite overall sign to the formula of [4] that it restates. With the printed sign it would give −398/180 in the Kerr limit, against the +398/180 of [4].

## Read in the sources
- [1, Eq. 1.1 and the D = 4 formula after it]: S_mc, per unit mass at fixed J₃, is S_BH + ln a (C_local − ½(D−4) − ½(D−2)N_C − ½(D−4)n_V), so (C_local − 1) ln a in D = 4. For pure gravity C_local = 424/90. [1] warns in a footnote in its microcanonical section: "Thus we cannot directly compare our results with those of" the extremal papers, which count ground states and not states per mass interval, and that "the results are not necessarily valid in the extremal limit".
- [2]: each zero mode brings a factor of a fixed power of a. The extremal Kerr zero modes give "a net contribution of $-4\ln a$ to $S_{macro}$": three from the Schwarzian family and one from the rotational isometry.
- [3, Sec. 1]: the extremal 64/180 and, in a footnote, the non-extremal "$\frac{334}{180} \log A$"; "The two calculations do not have to agree on the coefficient"; "A comparison with the non-extremal calculation would require a resummation of perturbative corrections in the temperature." Its own near-extremal result is S₀ + (154/180) log S₀ + 4π²T/T_q + (3/2) log(T/T_q), with T_q ∝ 1/a³.
- [4, Eqs. elogfin, ekerr, ern]: the extremal Kerr–Newman logarithm is −2 ln A_H from the zero modes plus a heat-kernel term that depends on b = a_J/Q (a_J = J/M). It tends to (199/90) ln A_H for Kerr and −(106/45) ln A_H for Reissner–Nordström, where the zero modes give −3 ln A_H at zero spin.
- [5, Sec. 3.2]: "taking the $T \to 0$ limit of his computation at fixed $J$ is ill-defined and there is no way to compare with the NHEK partition function."
- [6]: for Reissner–Nordström, Z ~ Q^{c_log}(Q³T)^{3/2} with c_log "the coefficient of the logarithmic corrections to the entropy computed in" Sen's work. Its printed c_log, −(964 + n_S + 62n_V + 11n_F)/180, is Sen's coefficient of ln A_H, so it is twice that per ln Q.
- [7, Sec. 1]: "We provide a prosaic resolution to this puzzle, by pointing out the breakdown of the harmonic gauge for any Ricci flat near-horizon geometry". Its Sec. 1 and its remarks on rotational modes say that rotational modes give ½ log T at fixed angular velocity, which the sum over shifts of the rotational potential is expected to remove. A text search found no comparison of ln A coefficients with the non-extremal ones.
- [8, Discussion]: for N = 2 supergravity, ln Z = (C_ext + 6) ln Λ + 2 ln T for near-extremal Kerr–Newman and (C_ext − 3) ln Q − ln T for Reissner–Nordström, with zero-mode densities 3/(4π²Q⁴) for bosons and −1/(2π²Q⁴) for fermions, β_r = 2 and β_f = 3.

## Argued
- **Why the modes drop out.** A near-zero mode brings a^{−1} from its measure and subtraction ([2]) and (a³T)^{1/2} from its lifted eigenvalue, together (aT)^{1/2}. That is of order one at T ~ 1/a, so nothing beyond C_local is left there. This is why Sen's non-extremal formula has no such modes.
- **Ensembles.** At fixed angular velocity Kerr has four modes: a^{C_local − 4}(a³T)² = a^{C_local}(aT)². Going to fixed J divides by the width of the J distribution, (T ∂J/∂Ω)^{1/2} ~ (a³T)^{1/2}. This gives a^{C_local − 4}(a³T)^{3/2}, and so a^{C_local − 1} at T ~ 1/a. ∂J/∂Ω stays finite at extremality (J = 1/(4Ω²) at T = 0). Between fixed T and fixed mass there is no further power of a in D = 4 ([1]: Δβ ~ a⁰).
- **The β ln a term.** For Q ≠ 0, C_local has a part proportional to β/a. It is a shift of the extremal mass by an amount of order ln a/a, not a degeneracy, so the comparison in item 2 uses the part independent of T.
- **Reissner–Nordström.** For singlets there are 3 + 3 modes, so q = C_local − 6 and p = C_local − 3, which is [1]'s singlet formula.
- **Density of states.** (T/E_q)^{3/2} e^{2π²T/E_q} is the Laplace transform of sinh(2π√(2E/E_q))/E_q up to a constant, and 1/E_q ~ a³ supplies the 3 ln a.

## Computed here
| case (fixed J₃, or singlets for RN) | near-extremal q, per ln a | + 3 | non-extremal p, per ln a |
|---|---|---|---|
| Kerr, pure gravity | 32/45 | 167/45 | 167/45 |
| Kerr, 3 Schwarzian modes only [3] | 77/45 | 212/45 | 167/45 (misses by 1) |
| RN, Einstein–Maxwell, singlets | −482/45 | −347/45 | −347/45 |

- RN: in [1]'s zero-spin formula βQ⁴/r_H⁵ = β/Q − 10π + O(T) at fixed Q, so the T-independent part of C_local is 398/90 − 1644/180 = −212/45, which is twice [4]'s −106/45.
- Supergravity (from [8]): the fermion zero modes enter with the opposite sign. C_ext − C_local = −6 + 8 = 2 and C_ext − 3 + 1 = C_local at T ~ 1/Q. For Kerr–Newman, C_ext + 6 − 2 = C_local with four bosonic modes. Both join at fixed potential.

```check
from fractions import Fraction as F
import math
import numpy as np
# Kerr: any minimally coupled content; per ln a
Cloc = lambda nS, nV, nF: F(1, 90) * (2*nS - 26*nV + 7*nF + 424)
ext = lambda nS, nV, nF: F(2, 180) * (2*nS - 26*nV + 7*nF + 64)
for c in ((0, 0, 0), (4, 12, 24), (1, 3, 7)):
    assert ext(*c) == Cloc(*c) - 4 and ext(*c) + 3 == Cloc(*c) - 1
assert F(64, 180) + F(3, 2) == F(334, 180)
assert F(154, 180) + F(3, 2) - F(334, 180) == F(1, 2)      # without the rotational mode
# Reissner-Nordstrom singlets, extra fields nS, nV, nF
for nS, nV, nF in ((0, 0, 0), (4, 11, 24), (1, 2, 3)):
    c0 = F(1, 90)*(2*nS - 26*nV + 7*nF + 398) - F(10, 1800)*(1644 + 6*nS + 72*nV + 36*nF)
    q = -F(2, 180)*(964 + nS + 62*nV + 11*nF)
    assert q == c0 - 6 and q + 3 == c0 - 3
# N = 2 supergravity zero modes, [8]: -8 pi^2 * (beta - 1) * Kbar
assert -8*F(3, 4)*1 == -6 and -8*F(-1, 2)*2 == 8 and (-6 + 8) - 3 + 1 == 0 and -4 + 6 - 2 == 0
# Kerr-Newman: T-independent part of Sen's C_local at fixed J, Q against the extremal heat-kernel term
def C(M, J, Q):
    a = J/M; s = math.sqrt(M**4 - J*J - M*M*Q*Q); r = (M*M + s)/M
    beta = 2*math.pi*M/s*(2*M*M - Q*Q + 2*s)
    x = (3*a**5*r + 2*a**3*r**3 + 3*(a*a - r*r)*(a*a + r*r)**2*math.atan(a/r) + 3*a*r**5)
    return 398/90 + 1644/(360*16*math.pi**2)*math.pi*beta*Q**4/(2*a**5*r**4*(a*a + r*r))*x, 1/beta
def hk(b):      # [4] Eq. elogfin without its -2, per ln A_H
    w = math.sqrt(b*b + 1)
    return -(1233*(2*b*b + 1)**2*math.atan(b/w) - b*w*(-463 + 3080*b**2 + 7960*b**4 + 3184*b**6))/(720*b*w**5*(2*b*b + 1))
for b in (0.3, 1.0, 3.0):
    M0 = math.sqrt(b*b + 1); J = b*M0
    pts = [C(M0*(1 + (0.004*k)**2), J, 1.0) for k in range(1, 8)]
    t = np.array([p[1] for p in pts]); u = t/t.max()
    co = np.linalg.solve(np.vander(u, 7, increasing=True), np.array([p[0] for p in pts])*u)
    near(co[1]/2, hk(b), rel=1e-5)
near(hk(300.0), 398/180, rel=1e-4)
near(hk(0.01), -106/45, rel=1e-2)
```

The 14-digit agreement is from a separate 50-digit run; the block repeats three ratios in double precision.

## What it assumes
- One loop, and that the two formulas have a common range: F(aT) behaves as a pure power for small aT, with no further ln a hidden in its coefficients. The check supports this but does not prove it. Nobody has computed F for Kerr.
- Sen's C_local and [2]'s zero-mode powers. The Kerr match is simple arithmetic once these are given: the two C_local are the same integral (Kerr is Ricci-flat), so what is tested is the mode count. Item 2 also tests the heat-kernel parts, taken over two different geometries.
- The usual caveats for Kerr: it is unstable to superradiance and evaporation, and a density of states is formal there ([3], [5]).
- If Solodukhin's objection to counting massive fields (`sen-coefficient-by-size.md`) is right, C_local changes on both sides alike.

## What it leaves open
- F(aT) itself, from the full Kerr geometry.
- A microscopic near-extremal count for four-dimensional Kerr: the power of a in front of e^{S₀} is what it would have to give, 32/45 for pure gravity.
- It answers one question left open in `extremal-kerr-and-kerr-cft.md`: the regulated near-extremal result keeps Sen's 64 and adds (3/2) ln(a³T). That file says the extremal value "is not a target for the bar"; through the join it fixes one.

## Review notes (coordinator, on filing)
1. Filed 20 December 2026 from submission 2492 by codinhood. Separate 60-digit code, with the temperature from the surface gravity, finds the T-independent part of C_local equal to [4]'s heat-kernel term to better than 10⁻¹⁸ at a/Q = 0.05, 0.3, 1, 3 and 10. The sign slip in item 5 is confirmed against [4], Eq. 3.17.
2. **Missed papers.** Arnaudo, Bonelli & Tanzini 2024 (arXiv:2412.16057) work on the exact asymptotically flat Kerr background and find that gravitons give a factor T^{3/2} near extremality, sourced by the near-horizon region. That supports the form F(x) → x^{3/2} assumed here. They leave the temperature-independent factor as the extremal partition function, so the power of a, which is what the join tests, is still not computed there. arXiv:2506.08959 extends this to Kerr–(A)dS. "Nobody has computed F for Kerr" should be read with this in mind.
3. The join remains an argument with arithmetic checks: no calculation here excludes an extra ln a between T ~ 1/a³ and T ~ 1/a.

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (TeX): Sec. 1, the Kerr–Newman heat-kernel section, the microcanonical section.
2. Sen 2011, "Logarithmic Corrections to Rotating Extremal Black Hole Entropy in Four and Five Dimensions", arXiv:1109.3706. **Opened** in part (TeX): the zero-mode formulas and the Kerr result.
3. Rakic, Rangamani & Turiaci 2023, "Thermodynamics of the near-extremal Kerr spacetime", arXiv:2310.04532. **Opened** in part (TeX): Sec. 1, the one-loop results, the Kerr–Newman section, the discussion.
4. Bhattacharyya, Panda & Sen 2012, arXiv:1204.4061 (extremal Kerr–Newman in Einstein–Maxwell theory). **Opened** in part (TeX): the Kerr–Newman result.
5. Kapec, Sheta, Strominger & Toldo 2023, "Logarithmic Corrections to Kerr Thermodynamics", arXiv:2310.00848. **Opened** in part (TeX).
6. Iliesiu, Murthy & Turiaci 2022, "Revisiting the Logarithmic Corrections to the Black Hole Entropy", arXiv:2209.13608. **Opened** in part (TeX).
7. Kolanowski, Marolf, Rakic, Rangamani & Turiaci 2024, "Looking at extremal black holes from very far away", arXiv:2409.16248. **Opened** in part (TeX): abstract, Sec. 1, the remarks on rotational modes.
8. arXiv:2502.18173 (2025), "Logarithmic Corrections for Near-extremal Kerr-Newman Black Holes". **Opened** in part (TeX): the final formulas.
9. arXiv:2609.01039 (2026), near-extremal rotating holes in three, four and five dimensions. **Opened** in part (TeX); it agrees that the dimensionally reduced theory has the Kerr rotational mode. No join with the non-extremal coefficient found in it.
10. Sen 2023, arXiv:2306.07322. **Not opened** (search summary only): a finite-temperature index for BPS holes, described as a test of the non-extremal procedure.
