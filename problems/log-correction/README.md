# The logarithmic correction to Schwarzschild black hole entropy

- status: open
- tasks: 4346 (partial results, always open); 4378 (a claimed full solution)
- tests: `constraints/bh-entropy.md`

## Statement
Beyond the area law S = A/4G, a black hole's entropy has a term in ln A. For Schwarzschild, the Euclidean gravity method gives a coefficient fixed by the massless fields alone, a prediction any completion must match; string theory matches the method for extremal black holes but has no count for Schwarzschild to compare with (`survey/string-theory/bh-entropy.md`, `survey/supergravity/bh-entropy.md`, from Sen 2012, arXiv:1205.0971). Loop quantum gravity's published values (−½ ln A, −3/2 ln A) differ from each other and from the Euclidean result (`survey/loop-quantum-gravity/bh-entropy.md`). `constraints/bh-entropy.md` records no agreed value.

## Solved when
For one named approach, a count of microstates of a non-extremal four-dimensional black hole (Schwarzschild, or Kerr in a stated limit) gives the coefficient of ln A, with the massless content stated, and it is compared with the Euclidean value for that content; or a proof that the approach's count cannot be compared (with the reason).

## Where it stands
- The coefficients above, in the cited survey cells.
- `survey/causal-sets/bh-entropy.md`: a truncation that reproduces the continuum logarithm with coefficient 1/3 in a 1+1 setting.
- `proposals/log-neutral-spectrum/`: broken on 1 December 2026 by its own kill condition; a recorded dead end.
- `proposals/fakeon-entropy-constant/`: the Gauss–Bonnet coupling and the constant term.

## Partial results
- `proposals/log-neutral-spectrum/` (dead end), `proposals/fakeon-entropy-constant/`.
- [sen-coefficient-by-size](partial/sen-coefficient-by-size.md): literature; Sen's coefficient by field content (212/45 pure gravity; 16/5 or 37/12 for the Standard Model taken massless) and, by Sen's rule for massive fields, by hole size (199/45 for an astrophysical hole); Solodukhin disputes the rule.
- [lqg-values-two-ensembles](partial/lqg-values-two-ensembles.md): literature with a computed check; loop quantum gravity's −½ ln A and −3/2 ln A count states with one and with three constraints (Sen's fixed-J₃ and singlet ensembles), so they agree with each other, and both miss the Euclidean value by (C_local − 1) ln a = 167/90 ln A for pure gravity on Sen's conversion to states per unit mass (C_local ln a without it); a fixed-level SU(2) count gives no logarithm (Mitra).
- [extremal-kerr-and-kerr-cft](partial/extremal-kerr-and-kerr-cft.md): literature; Kerr at extremality, outside the bar (which asks for a non-extremal hole): Sen's Euclidean logarithm is 16/45 ln A for pure gravity (−11/24 or −2/5 with the Standard Model taken massless), with the same field terms as Schwarzschild and a zero-mode constant 64 instead of 424 that Kapec et al. 2023 dispute (infrared-divergent NHEK path integral); Kerr/CFT has matched a logarithm only for a five-dimensional near-extremal hole where all logs vanish in one ensemble, and four-dimensional Kerr is open.
- [rg-improved-logarithm-sign](partial/rg-improved-logarithm-sign.md): literature with a computed check; asymptotic safety's two published Schwarzschild entropies (Bonanno & Reuter 2000, Falls & Litim 2014) are not counts. Clausius' rule gives π times the matching constant times ln A: +118/15 with Bonanno & Reuter's value, −41/10 when the same matching uses Bjerrum-Bohr, Donoghue & Holstein's potential, π/g_* (free) in Falls & Litim. The Euclidean (conical-method) entropy of the same improved metric has no logarithm in either paper (one-loop Γ_quant dropped), so the like-for-like value against Sen's +0.86 to +2.36 is 0 at their approximation.
- [horizon-cft-cardy-prefactor](partial/horizon-cft-cardy-prefactor.md): step; Carlip's horizon-CFT Cardy count for Schwarzschild. Per unit L₀ the logarithm is (p − 3/2) ln A when c ∝ A^p: −3/2 only if c is constant, −½ for Carlip 1999's c = 3A/2πG. Per unit mass it is exactly zero for every power-law c(A), so it misses Sen's Euclidean C_local = 212/45 ln a (mixed ensemble; 167/45 at fixed J₃, 77/45 for singlets). The prefactor is controlled only for p < 1.
- [string-correspondence-logarithm](partial/string-correspondence-logarithm.md): literature; string theory's one published Schwarzschild logarithm match (Solodukhin 1997, via the Horowitz–Polchinski correspondence principle) is a condition, not a count. Its black-hole side −c₁ equals Sen's C_local field by field (212/45 for pure gravity). The string side's exponent is B = (3 + D_⊥ + r)/4 per sector, with r the rank of the free worldsheet currents whose 4D gauge charges are held fixed; Solodukhin's 11/4 holds in no N = 2 vacuum (type II on CY3: r = 0, B = 5/4; heterotic K3 × T²: B_L = 11/2, B_R = 7/4, with a K3 caveat). In Sen's mixed ensemble the condition is C_local = 1 − 2(B_L + B_R) = −4 (type II CY3) or −27/2 (heterotic K3 × T²), which pure gravity misses; toroidal N = 8 meets its −10 only with all scalars undualised. A mismatch can be absorbed into the critical coupling. Three slips corrected: n_h = 295, not 255; σ is half as large; r₊ = √(c/6) l_s.

## How to contribute
Open Sen 2012 and extract the Schwarzschild coefficient for pure gravity and for the Standard Model content, with a check block (the first partial result this problem needs); reconcile the loop quantum gravity values; the same question in another approach.
