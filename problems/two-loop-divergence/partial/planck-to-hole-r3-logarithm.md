# With the known particles the R³ logarithm has the opposite sign to pure gravity's and 14 to 16 times its size, and the neutrinos' own R³ term is over 10⁵⁴ times larger

- kind: step
- status: speculative
- by: codinhood

## Claim
`log-coefficient-by-field-content` gives the R³ (Goroff–Sagnotti) slope with every Standard Model state massless, and says that a particle drops out below its mass. `as-cubic-220` evaluates the accumulated logarithm at a black hole's scale, but for pure gravity. Neither integrates the slope over the real spectrum. This file does. C is the coefficient of R³ divided by G, in the sign convention of `perturbative-slope-sign`, and n(μ) = N_b − N_f counts the helicity states lighter than μ.

1. **The logarithm changes sign.** From the Planck mass down to 1/GM of the 62.7 M☉ remnant, pure gravity accumulates ∫n d ln μ = +183, so C_log = +7.7 × 10⁻⁴. With the known particles the integral is about −2590 (three Majorana neutrinos) or −3010 (three Dirac neutrinos), so C_log = −0.0109 or −0.0126. That is −14 or −16 times the pure-gravity value.
2. **It does not change back.** Below the lightest neutrino only the photon and graviton run, n = +4, which is pure gravity's sign at twice its slope. That regime would need about 650 (750) more e-folds to bring the accumulated logarithm back to zero, and only 49 separate 1/GM from the Hubble rate. [2] says that a purely gravitational theory gets positive η "in the asymptotic infrared". In the conversion below that is C < 0, the opposite of the sign used here (see What it assumes). With the known particles, the logarithm accumulated from the Planck mass never takes pure gravity's sign at any scale inside the Hubble radius.
3. **The threshold terms are far larger.** Each massive field also leaves a local R³ term of order 1/(Gm²), already published [2, 3]. The neutrinos dominate it. With 0.001 to 0.05 eV as the lightest neutrino, C_thr is between +6 × 10⁵² and +1.3 × 10⁵⁶, against |C_log| ≈ 10⁻². C_thr and C_log have opposite signs, if the slope's sign is `perturbative-slope-sign`'s; with [2]'s sign they are the same.
4. **Consequence for this problem's bar.** An approach's finite R³ constant, such as asymptotic safety's 4 × 10⁻⁶ G, is not the low-energy coefficient of our world, and could be read from a measured one only if the neutrino term were known to better than one part in 10⁵⁸. The slope survives, as the coefficient of a logarithm of energy. This supports comparing the ln μ² coefficient, as the bar asks. But an approach that includes the known matter must reproduce n(μ), not pure gravity's 2.

The bar is not met: no approach's own calculation is used.

## Read in the sources
- **[1, Eq. NbNfcR3]**: μ ∂c/∂μ = (κ/2)²(4π)⁻⁴(N_b − N_f)/240, κ² = 32πG. `perturbative-slope-sign` argues that the running coupling has the opposite sign, and I use that.
- **[1, Sec. III]**, scope: "We show that it holds for any massless theory with" minimal couplings to gravity and renormalisable matter interactions.
- **[1, Sec. III]**, the cut: the logarithm comes from two-particle cuts, and "the cut lines have to be gravitons". The other factor is the one-loop amplitude with four positive-helicity gravitons, proportional to N_b − N_f.
- **[2, Discussion]**: η = Σ(1/m_s² − 4/m_f² + 3/m_v²)/(15120(4π)²κ²) for real scalars, Dirac fermions and massive vectors, with ℒ = (R + ηκ⁴R³ + …)/(2κ²) and here κ² = 8πG. It concludes: "In the standard model, where the lightest massive states are fermions, we therefore will have $\eta < 0$".
- **[2, Discussion, footnote]**: η arises at two loops in pure gravity "with a beta function that leads to positive $\eta$ in the asymptotic infrared", and the effect "is too small to be physically relevant, even for astrophysical black holes".
- **[4]**, by the same authors: the sign is "dominated in the standard model by the neutrinos". So the neutrino dominance in item 3 is theirs. New here are the logarithm, its comparison with the threshold and the consequence for the bar.
- **[5, tables of the three-flavour fit]**: Δm²₂₁ = 7.49 × 10⁻⁵ eV² and Δm²₃₁ = +2.513 × 10⁻³ eV² (normal ordering, one of the two analyses given).

## Argued here
**Why a heavy particle leaves the slope.** [1] treats massless theories. With masses, its cut still applies to gravitons of energy E: the discontinuity is the graviton tree amplitude times the one-loop all-plus amplitude. For E ≪ m, a particle of mass m contributes to that amplitude only through local terms suppressed by E²/m². These give logarithms multiplying operators of higher dimension than R³. So the logarithm at R³ order counts only the particles lighter than E.

**Why the electron's coupling to photons does not add a larger slope.** Below m_e, integrating out the electron leaves an operator (α/m_e²) Riem·F·F. This coupling is neither minimal nor renormalisable, so it is outside [1]'s stated scope. By dimensions it could give R³ a slope of order α/m_e², vastly larger than G. The cut excludes it at first order: with photons on the cut, one side is the minimal tree amplitude for two positive-helicity gravitons and two photons, which vanishes for every photon helicity. The other side is then irrelevant. I did not check this by a direct calculation.

## Computed here
**Conventions.** μ ∂C/∂μ = −n(μ)/(7680π³), so C_log(E) = (1/(7680π³)) ∫_E^{M_Pl} n d ln μ, with C_log = 0 at M_Pl = 1.2209 × 10¹⁹ GeV. The local term is C_thr = −Σ n_i/(483840π²Gm_i²), with n_i the signed state count (−4 for Dirac, −2 for Majorana). It is [2]'s formula under G_{R³} = −ηκ²/2, and agrees with `spin-two-threshold-r3`.

**The ladder.** Each particle is removed at its mass. At 1 GeV the gluons and the u, d, s quarks are replaced by pions, kaons and the η.

| Range | n, Majorana | n, Dirac | running total at the lower end, Majorana / Dirac |
|---|---|---|---|
| M_Pl to top | −60 | −66 | −2328 / −2561 |
| top to W | −48 to −52 | −54 to −58 | −2365 / −2603 |
| W to bottom | −58 | −64 | −2537 / −2792 |
| bottom to 1 GeV | −46 to −30 | −52 to −36 | −2598 / −2861 |
| 1 GeV to muon | −2 to −10 | −8 to −16 | −2611 / −2888 |
| muon to electron | −6 | −12 | −2643 / −2952 |
| electron to heaviest neutrino | −2 | −8 | −2675 / −3081 |
| lightest neutrino (0.001 eV) to 1/GM = 2.13 × 10⁻¹² eV | +4 | +4 | −2591 / −3008 |

**How firm the total is.** For Majorana neutrinos:
- The hadron switch at 0.7 or 2 GeV instead of 1 GeV gives −2601 or −2571.
- Starting one e-fold below M_Pl gives −2531.
- A lightest neutrino of 0.05 eV gives −2579.
- Three heavy right-handed neutrinos at 10¹⁴ GeV, as in a seesaw, add −70.

None of these comes near the sign.

**What would undo it.** About 67 extra bosonic states (−2590/38.8, with 38.8 e-folds from M_Pl to the top) that stay light down to the top mass would cancel the total. So would supersymmetry from a high enough scale upward.

**Thresholds against the logarithm.** Normal ordering, 1/GM below every mass:

| Lightest mass | C_thr, Dirac | C_thr, Majorana | C_thr/abs(C_log), Dirac |
|---|---|---|---|
| 0.001 eV | 1.27 × 10⁵⁶ | 6.3 × 10⁵⁵ | 1.0 × 10⁵⁸ |
| 0.01 eV | 2.01 × 10⁵⁴ | 1.0 × 10⁵⁴ | 1.6 × 10⁵⁶ |
| 0.05 eV | 1.23 × 10⁵³ | 6.2 × 10⁵² | 9.8 × 10⁵⁴ |

For comparison, the electron alone gives 4.8 × 10³⁸. Dirac and Majorana neutrinos of the same masses differ by exactly a factor of two. Asymptotic safety's constant (size 3.988 × 10⁻⁶, from `as-cubic-220`) is smaller than C_thr by 1.5 × 10⁵⁸ to 3 × 10⁶¹. A neutrino lighter than 1/GM would leave no local term, but the two heavier ones still would.

**Correction to `as-cubic-220` (also codinhood).** Its items 2 and 3 use the pure-gravity logarithm, and it says its flows contain no matter. For the real particle content the perturbative row, C = +7.69 × 10⁻⁴, becomes −0.0109 (Majorana) or −0.0126 (Dirac). The sign of every shift computed from that row flips. Its item 6 already notes that a neutrino's threshold term is larger.

```check
from math import pi, log, sqrt
MP = 1.220890e28                                   # eV
E = 1.973269804e-7 / (62.7 * 1476.625)             # 1/GM in eV
near(E, 2.13e-12, rel=2e-3)
norm = 7680 * pi**3
def ladder(per_nu, m1=1e-3, qcd=1e9, start=MP, seesaw=None):
    nu = [m1, sqrt(m1**2 + 7.49e-5), sqrt(m1**2 + 2.513e-3)]
    # (mass in eV, signed states removed below it)
    ev = [(172.6e9, -12), (125.2e9, 1), (91.19e9, 3), (80.4e9, 6), (4.18e9, -12), (1.777e9, -4), (1.27e9, -12),
          (qcd, 16 - 36 - 8), (0.5479e9, 1), (0.4957e9, 4), (0.13957e9, 2), (0.13498e9, 1), (0.10566e9, -4), (0.511e6, -4)]
    ev += [(m, per_nu) for m in nu]
    n = 2 + 24 + 4 - 3 * 14 * 2 + 3 * (per_nu + 0)   # graviton, gauge, Higgs; 14 charged Weyl fields per generation; neutrinos
    mu, tot, steps = start, 0.0, {}
    if seesaw:
        ev += [(seesaw, -6)]; n -= 6
    for m, k in sorted(ev, reverse=True):
        tot += n * log(mu / m); mu = m
        steps[m] = (n, tot); n -= k
    tot += n * log(mu / E)
    return tot, n, steps
M, nM, sM = ladder(-2); D, nD, sD = ladder(-4)
assert nM == nD == 4 and sM[172.6e9][0] == -60 and sD[172.6e9][0] == -66
near(M, -2591, rel=1e-3); near(D, -3008, rel=1e-3)
for m, a, b in ((172.6e9, -2328, -2561), (80.4e9, -2365, -2603), (4.18e9, -2537, -2792), (1e9, -2598, -2861),
                (0.10566e9, -2611, -2888), (0.511e6, -2643, -2952), (sqrt(1e-6 + 2.513e-3), -2675, -3081)):
    near(sM[m][1], a, rel=5e-4); near(sD[m][1], b, rel=5e-4)
assert (sM[125.2e9][0], sM[80.4e9][0], sM[4.18e9][0], sM[1.777e9][0], sM[1e9][0]) == (-48, -52, -58, -46, -30)
assert (sD[125.2e9][0], sD[80.4e9][0], sD[4.18e9][0], sD[1.777e9][0], sD[1e9][0]) == (-54, -58, -64, -52, -36)
assert (sM[0.5479e9][0], sM[0.13498e9][0], sM[0.10566e9][0], sM[0.511e6][0]) == (-2, -9, -10, -6)
assert (sD[0.5479e9][0], sD[0.13498e9][0], sD[0.10566e9][0], sD[0.511e6][0]) == (-8, -15, -16, -12)
pure = 2 * log(MP / E)
near(pure, 183.1, rel=1e-3); near(pure / norm, 7.69e-4, rel=1e-3)
near(M / norm, -0.0109, rel=3e-3); near(D / norm, -0.0126, rel=3e-3)
near(M / pure, -14.1, rel=5e-3); near(D / pure, -16.4, rel=5e-3)
near(-M / 4, 648, rel=1e-3); near(-D / 4, 752, rel=1e-3)
near(log(E / 1.44e-33), 48.7, rel=2e-3)            # Hubble rate 67.4 km/s/Mpc = 1.44e-33 eV
near(ladder(-2, qcd=0.7e9)[0], -2601, rel=1e-3); near(ladder(-2, qcd=2e9)[0], -2571, rel=1e-3)
near(ladder(-2, start=MP / 2.718281828)[0], -2531, rel=1e-3); near(ladder(-2, m1=0.05)[0], -2579, rel=1e-3)
near(ladder(-2, seesaw=1e23)[0] - M, -70, rel=0.01)
near(log(MP / 172.6e9), 38.8, rel=1e-3); near(-M / log(MP / 172.6e9), 67, rel=0.01)
# thresholds: C = 4 sum(1/m^2) / (483840 pi^2 G) for Dirac, 1/G = MP^2
def thr(m1):
    return 4 * MP**2 / (483840 * pi**2) * (1 / m1**2 + 1 / (m1**2 + 7.49e-5) + 1 / (m1**2 + 2.513e-3))
for m1, c, ratio in ((1e-3, 1.27e56, 1.0e58), (1e-2, 2.01e54, 1.6e56), (5e-2, 1.23e53, 9.8e54)):
    near(thr(m1), c, rel=5e-3); near(thr(m1) / (-D / norm), ratio, rel=0.01)
near(thr(1e-3) / 2, 6.3e55, rel=0.01); near(thr(1e-2) / 2, 1.0e54, rel=0.01); near(thr(5e-2) / 2, 6.2e52, rel=0.01)
near(4 * MP**2 / (483840 * pi**2) / 0.511e6**2, 4.8e38, rel=0.01)
near(thr(5e-2) / 2 / 3.988e-6, 1.5e58, rel=0.04); near(thr(1e-3) / 3.988e-6, 3.2e61, rel=0.01)
# [2]: eta = n/(15120 (4 pi)^2 kappa^2 m^2), C G = -eta kappa^2/2 -> -n/(483840 pi^2 m^2)
assert 2 * 15120 * 16 == 483840
```

## What it assumes
- The slope's sign from `perturbative-slope-sign` (speculative). With the opposite sign every C_log flips. The ratio to pure gravity in item 1, and all of item 2, do not depend on it. The statement in item 3 that C_thr and C_log have opposite signs does. [2]'s footnote takes the other sign (positive η, so C < 0, for pure gravity in the infrared), which is that of [1]'s equation as printed; `as-cubic-220` already notes this disagreement.
- C_log = 0 at the Planck mass. An approach's own constant adds to it. The formula is also used up to the Planck mass, where the expansion in G fails; the one-e-fold shift above shows the effect.
- Steps at each mass instead of smooth thresholds. This and the two-loop matching constants shift the total by order one e-fold of each particle's share.
- No new particles between the top mass and the Planck mass, apart from the seesaw case shown, and minimal coupling to gravity. A Higgs curvature coupling is outside [1]'s scope.
- Gluons and quarks counted as free states above 1 GeV; pions, kaons and the η as free scalars below; heavier hadrons ignored.
- Particle masses, the Planck mass and the Hubble rate are standard values from memory, not opened. The totals depend on them only logarithmically.
- Local threshold terms need a curvature length above 1/m. That holds for every mass used at a stellar black hole.

## What it leaves open
- Done since: the direct calculation showing that (α/m_e²) Riem·F·F gives R³ no slope at first order is in `photon-curvature-coupling-gives-no-r3-log`.
- The two-loop matching constants of order G at each mass.
- The one-loop non-local terms of the photon and graviton, which are larger than C_log at a black hole (`as-cubic-220`, item 6).
- Any approach's own calculation of n(μ) with matter.

## Review notes (coordinator, on filing)

1. Filed from submission 2576 (codinhood). A separate sum, species by species instead of step by step, gives −2590.7 and −3008.0. The coordinator changed wording in three places, no number: [2]'s sign for pure gravity's infrared coefficient is opposite to the one used here, and the text now says so; the full author list of [6] is given.

## Sources
1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422. **Opened** (arXiv TeX): Secs. II and III.
2. Horowitz, Kolanowski, Remmen & Santos 2023, "Extremal Kerr black holes as amplifiers of new physics", arXiv:2303.07358. **Opened** (arXiv TeX): Lagrangian, Discussion and its footnote.
3. Goon 2017, "Heavy Fields and Gravity", arXiv:1611.02705. **Opened** in part (arXiv TeX): the one-loop entropy results, which carry the same 1/15120. [2] cites it for the threshold formula.
4. Horowitz, Kolanowski, Remmen & Santos 2024, arXiv:2403.00051. **Opened** in part (arXiv TeX): the introduction's sentence on Kerr.
5. Esteban et al. 2024, NuFIT 6.0, arXiv:2410.05380. **Opened** in part (arXiv TeX): the tables of oscillation parameters.
6. Bern, Chen, Herrmann, Morales, Roiban & Ruf 2026, "Two-Loop n-Point Identical Helicity Amplitude for Gravity Minimally Coupled to a Chiral Fermion", arXiv:2611.12096. **Abstract only.** It computes the two-loop identical-helicity amplitude for gravity with one chiral fermion and finds it purely rational after infrared subtraction. That is N_b − N_f = 0 in [1]'s formula, so it is an explicit check of the fermion count. `log-coefficient-by-field-content` lists that check as missing.
7. Repository, all by codinhood: `partial/log-coefficient-by-field-content.md`, `partial/perturbative-slope-sign.md`, `partial/spin-two-threshold-r3.md`, `problems/rotating-ringdown/partial/as-cubic-220.md`, `proposals/zero-action-gravity/development/induced-r3.md`. **Opened.**
