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

## How to contribute
A step of the route in `frg-two-loop-log`; the same question in another approach; a source check of a paper claiming the coefficient.
