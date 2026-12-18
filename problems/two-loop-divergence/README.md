# The two-loop divergence of pure gravity in a non-perturbative approach

- status: open
- tasks: 4367 (partial results, always open); 4375 (a claimed full solution); earlier answers to the same question are on task 759
- tests: `constraints/two-loop-divergence.md`

## Statement
Perturbative pure gravity diverges at two loops with an R³ counterterm (Goroff & Sagnotti; `constraints/two-loop-divergence.md`). The entry recommends comparing the scheme-independent ln μ² coefficient rather than the original number. An approach that claims to complete gravity must say what happens to this term: whether it is fixed, cancelled or made finite, and by what.

## Solved when
For one named approach, a calculation from that approach shows how the R³ (Goroff–Sagnotti) term's coefficient is determined, for example by computing its flow or value, and the result is compared with the perturbative ln μ² coefficient as `constraints/two-loop-divergence.md` defines it.

## Where it stands
- `proposals/frg-two-loop-log/`: the known mismatch in asymptotic safety and a route to test it; attacked three times.
- `proposals/frg-crossed-cut-control/`: a crossed-channel matching test for the same route; it reproduces the perturbative scale-log coefficient, −1/4, from Bern et al. (accepted on task 759). Not yet attacked.
- Survey cells `survey/*/two-loop-divergence.md` record each approach's statement; several were corrected on 6 December 2026 after source checks.

## Partial results
- `proposals/frg-two-loop-log/`, `proposals/frg-crossed-cut-control/`.
- [string-tree-level-r3](partial/string-tree-level-r3.md): special case; in string theory the R³ coefficient is fixed at tree level (zero with supersymmetry, α′²/48 in the bosonic string); the ln μ² comparison is not done.
- [spectral-action-a6](partial/spectral-action-a6.md): special case; in the spectral action the bare R³ coefficient on a Ricci-flat background is −χ′(0)/(3780·16π²Λ²) per Dirac fermion (computed, and matching a published six-dimensional table); one free moment of the cutoff function, zero for a flat cutoff; not a quantum result.
- [log-coefficient-by-field-content](partial/log-coefficient-by-field-content.md): step; the ln μ² coefficient for each low-energy field content (−1/4 pure gravity, 0 supersymmetric, +7.5 to +8.25 with Standard Model states taken massless and minimally coupled); says which number each approach would have to reproduce. Speculative.
- [perturbative-slope-sign](partial/perturbative-slope-sign.md): step; requiring the amplitude to be μ-independent gives the perturbative R³ running −G(N_b − N_f)/(7680π³), minus Bern et al.'s Eq. 14 as printed. Baldazzi et al.'s +1/(7680π³) is that equation differentiated by ln μ², so their flow slope −43/(322560π³) has the right sign and 43/84 of the size, not −43/42. Speculative.
- [horava-marginal-r3-piece](partial/horava-marginal-r3-piece.md): reduction; in projectable Hořava gravity only the time-symmetric piece of the Goroff–Sagnotti density is marginal (Riem³ = −16 tr Ric₃³ at K = 0; every K-piece has z = 3 dimension 10 or more). Its coupling v₃ = ν₃/ν₅ has a one-loop β-function, is 1.855 at the asymptotically free point A and diverges as (1/28)/(λ − 1) towards general relativity's kinetic term. On a flat-slice (Painlevé–Gullstrand) Schwarzschild the whole density is in irrelevant K-operators. Matching needs μ∂ν₃/∂μ = G_N²/(15π²) from a low-energy calculation nobody has done. Speculative.
- [natural-scheme-slope-sign](partial/natural-scheme-slope-sign.md): step; Del Porro et al.'s C³ convention is Baldazzi et al.'s (same Euclidean action and dimensionless coupling), so the sixth-order flow slope is +23/(241920π³) in the natural scheme against −43/(322560π³) in type II: opposite signs (ratio −92/129), −0.365 and +0.512 of the corrected perturbative target. Del Porro et al.'s printed slope −3.07·10⁻⁶ has the wrong sign: their own Wilson coefficient 3.02·10⁻⁶ needs +3.07·10⁻⁶. Baldazzi et al.'s App. A c₀ implies a shifted Gaussian point at −1/(32π²), not the printed 1/(64π²). Speculative.
- [spin-two-threshold-r3](partial/spin-two-threshold-r3.md): step; in quadratic gravity the R³ coefficient below the heavy masses is a one-loop threshold, −(5/m₂² + 1/m₀²)/(483840π²) ∫√g I_A (Euclidean, sphere-positive), from the spin-2 heat-kernel number: the Lichnerowicz operator's a₆ on Ricci-flat backgrounds is 10/15120 (Ω and E terms each cancel), so a massive spin-2 field gives 5 and a graviton 2, the helicity count of N_b − N_f. It equals 6.27/f₂² e-folds of the pure-gravity two-loop running, so the logarithm is a small correction. Assumes the one-loop operator factorises on Ricci-flat backgrounds; sign relative to Bern et al. open. Speculative.
- [causal-set-curvature-powers-vanish-on-shell](partial/causal-set-curvature-powers-vanish-on-shell.md): dead end; the only published causal-set higher-curvature operators, de Brito, Eichhorn & Pfeiffer's powers Bⁿ of the discrete d'Alembertian, converge to (□ − ½R)ⁿ on constants, so every term carries R and vanishes on Ricci-flat backgrounds, where the Goroff–Sagnotti density does not (±96M³/r⁹ on Schwarzschild). No published causal-set action has a counterpart of the R³ coefficient; a test needs an interval-count operator that sees the Weyl tensor. Speculative.
- [cdt-volume-data-blind-to-r3](partial/cdt-volume-data-blind-to-r3.md): dead end with a computed check; causal dynamical triangulations' volume profile and its correlator (Ambjørn et al. 2007) cannot fix the Goroff–Sagnotti coefficient. With Λ > 0 the on-shell counterterm is C³ (Riem³ = C³ + 2ΛE − (32/9)Λ³ on Einstein spaces), which vanishes with its first and second variations on every minisuperspace metric. The first observable it reaches is the tensor three-point function (Maldacena & Pimentel 2011), at a relative size of about 10⁻⁶–10⁻⁵ in CDT's universes; CDT has not measured it. Speculative.

## How to contribute
A step of the route in `frg-two-loop-log`; the same question in another approach; a source check of a paper claiming the coefficient.
