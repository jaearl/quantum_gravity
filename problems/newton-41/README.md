# Newton's law at one loop from a non-perturbative approach

- status: open
- tasks: 4364 (partial results, always open); 4372 (a claimed full solution); earlier answers to the same question are on task 756
- tests: `constraints/newton-quantum-correction.md`

## Statement
At long distance, the potential between two masses is fixed by low-energy physics alone:

V(r) = −(G m₁m₂/r) [1 + 3G(m₁+m₂)/(c²r) + (41/10π) Għ/(c³r²)]

(`constraints/newton-quantum-correction.md`). Any theory whose low-energy limit is general relativity with a massless graviton must give 41/(10π). Effective field theory computes it; no non-perturbative approach (loop quantum gravity, asymptotic safety, causal dynamical triangulations, causal sets, ...) has computed it from its own dynamics. Doing so would be the first quantitative check that such an approach has the right low-energy limit beyond the classical level.

## Solved when
For one named non-perturbative approach, a calculation from that approach's own definition (not by assuming its low-energy limit is Einstein gravity plus effective field theory) yields the coefficient of Għ/(c³r²) in the static potential, with an error estimate, and the result agrees with 41/(10π) or disagrees by a stated amount. Matter loops must be included or removed consistently with the constraint entry's convention.

## Where it stands
- The survey cells for loop quantum gravity, asymptotic safety and causal dynamical triangulations report no derivation (`survey/by-test.md`, row `newton-quantum-correction`).
- Asymptotic safety, one-loop flow: the effective average action reproduces the vacuum-polarisation part, 43/(30π) (Satz, Codello & Mazzitelli 2010, accepted submission 285 on task 756). The rest is argued, not derived. See `proposals/frg-newton-41/` and its attacks.
- Causal dynamical triangulations: a measurement design exists (`proposals/cdt-newton-binding/`, `proposals/cdt-spherical-force/`); no measurement has been made. That is problem `cdt-two-mass-force`.

## Partial results
- `proposals/frg-newton-41/` (route in asymptotic safety; attacked).
- `proposals/cdt-newton-binding/`, `proposals/cdt-spherical-force/` (a lattice route).
- `proposals/zero-action-gravity/` (its static-potential gaps; `python scripts/trace.py --open test:newton-quantum-correction`).
- [target-with-massless-matter](partial/target-with-massless-matter.md): step; the coefficient to reproduce is 41/(10π) + (9N₀/4 + 3N_½ + 12N₁)/(45π) when massless scalars, Weyl fermions or vectors are in the loop; one scalar adds 1.2%.
- [causal-set-tree-level-term](partial/causal-set-tree-level-term.md): step; a scalar obeying the averaged four-dimensional causal-set d'Alembertian has a tree-level 1/r³ term, (√6/π) ℓ²/r² with ℓ the nonlocality length, 0.60 of the 41/(10π) term at ℓ = ℓ_P; a causal-set route must separate it.
- [four-momentum-estimator](partial/four-momentum-estimator.md): step; weights (−1/8, 7/8, −7/4, 1) on the matched scattering kernel at q, 2q, 4q, 8q cancel the 1/q², 1/q and constant terms and return the log coefficient, whose Einstein value is D/(G²m₁m₂) = 8.2; a design for a CDT scattering calculation, nothing measured.
- [invariant-observable-coefficient](partial/invariant-observable-coefficient.md): literature; without an S-matrix, the invariant relational metric observable of Fröb, Rein & Verch 2021 gives 41/(10π) from graviton loops, and 41/(10π) − 43/(12π) = 31/(60π) (12.6% of it) once the quantised point source's fluctuations are included. An approach measuring such an observable must remove or rule out the 43/(12π) term.
- [lqg-effective-metrics-far-field](partial/lqg-effective-metrics-far-field.md): dead end; written coordinate-free (Killing norm as a function of areal radius), the quantum Oppenheimer–Snyder and Ashtekar–Olmedo–Singh effective metrics have coefficient 0 for ħG²m/R³, where the one-loop metric has 62/(15π); their corrections go as G²M²ℓ_P²/R⁴ and as ħ^(1/3) ln R; effective black-hole metrics cannot supply 41/(10π).
- [as-propagator-yukawa-tail](partial/as-propagator-yukawa-tail.md): dead end; the non-perturbative spin-2 propagator of Bosma, Knorr & Saueressig 2019 (asymptotic safety, k² = 1/G) gives coefficient 0 for the 1/r³ term. With its fitted structure function the correction is two Yukawa terms (masses 1.32 and 2.29 m_P at w∞ = 0.1, residues −0.066 and −0.934). That is 1.2 × 10⁻⁷ of Newton at 10 ℓ_P, against 1.3 × 10⁻² for 41/(10π). The term needs a ln q² in the form factor from the flow to k → 0, which the paper says it may miss.
- [form-factor-static-combination](partial/form-factor-static-combination.md): step. With curvature-squared form factors the static 1/r³ coefficient is 64π(b_R + b_Ric). This is checked against a full 10 × 10 inversion and reproduces Satz, Codello & Mazzitelli's 43/(30π). Glaviano 2026's asymptotically safe form factors give −7/(2π), not the 0 it reports: its spin-0 sector and its G₀₀₀₀ weights fail the Stelle and Weyl² tests.
- [gravitino-term-needs-off-shell-data](partial/gravitino-term-needs-off-shell-data.md): reduction. A massless field adds (120c + 90b)/(45π) to the 1/r³ coefficient, where a₂ = cC² + bR² + eE. This rule reproduces the weights 3, 12 and 9/4 and the 43/(30π) graviton vacuum polarisation, and gives 1 + 45(ξ − 1/6)² for a scalar with curvature coupling ξ. The gravitino's only published number in the sources opened is on shell (360A = −233, fixing c + e), so it does not give the supergravity row's term. Speculative.
- [n8-bps-quantum-term](partial/n8-bps-quantum-term.md): step; for two half-BPS black holes in N = 8 supergravity, the order-t⁰ log(−t) coefficient of Caron-Huot & Zahraee's one-loop amplitude (boxes only) is −32G²(m_Am_B)²P(w)(1 − η coth η)/sinh²η, finite at threshold. The static potential is −(α/r)[1 − (1/3π)(α/m_Am_B)ħ/r²], against +41/(10π) in general relativity. The magnitude follows from the paper's cut; the sign rests on the orientation of the discontinuity, fixed by the paper's own second-Born term. Charged sources, so it is not comparable term by term with the neutral-matter target. Speculative.
- [as-infrared-log-from-boundary](partial/as-infrared-log-from-boundary.md): step; where Glaviano's asymptotically safe infrared logarithms come from. His flow's Gaussian-regime kernels reproduce the one-loop graviton-and-ghost coefficients exactly (1/1920π², 7/320π², as in Satz–Codello–Mazzitelli), and his printed b₀ is that minus the fixed-point running, [H(0) − H(−2)]/2, carried into the infrared by a non-analytic ultraviolet boundary condition. So his −7/(2π) is 43/(30π) − 74/(15π), and a q-independent subtraction gives the one-loop logarithms back. His spin-0 sector is off by a factor 2 in c, in every dimension.
- [vertex-and-contact-form-factors](partial/vertex-and-contact-form-factors.md): reduction; Draper, Knorr, Ripken & Saueressig's gauge-independent form-factor amplitude, taken to the static limit, puts ln(−t) into the 1/r³ term only through 4f_CC − f_RR − 3(f_Ricφφ + f_Ricχχ) − 6(f_Rφφ/m_φ² + f_Rχχ/m_χ²) plus the four-scalar form factor; their printed c₁ = 1/4, c₂ = 7/20 give the 43/30 propagator part, so the other 8/3 must come from three- and four-point form factors that no flow had computed (their Sec. 5.4).
- [boulware-k5-fixed-by-field-content](partial/boulware-k5-fixed-by-field-content.md): literature; Fecchio 2026's semiclassical route (Visser's Boulware stress tensor) gives Φ ⊃ ħG²M k₅/(6480π r³) with k₅ "tuned" to 41/(10π). Its algebra is reproduced, with T^r_r = −p_r. But Anderson, Balbinot & Fabbri 2005's Boulware tensor fixes k₅ = −144 per conformal scalar, i.e. 1/(45π), the matter-loop weight. 41/(10π) would need 184.5 conformal-scalar units and is not conformal-matter physics. Speculative.

## How to contribute
Any step of a route in one approach; a proof that a route is blocked; a source check on a paper that claims the coefficient. `python scripts/trace.py --open test:newton-quantum-correction` lists the open gaps.
