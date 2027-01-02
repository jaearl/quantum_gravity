# The Standard Model and the metric at an ultraviolet fixed point: no cutoff, no new pole, no free function, and a Higgs mass that is computed

- id: fixed-point-standard-model
- kind: framework
- status: speculative
- task: 3343 (a further framework)

## The idea
**Step 1: the weakest assumptions so far.** `zero-action-gravity`: a cutoff standing for a structure "not given". `quadratic-gravity-fakeon`: a rule for a second spin-2 pole. `entire-form-factor-gravity`: a function H that nothing fixes (its row 1 is not met).

**Step 2: do without all three.** Keep the metric and the Standard Model, add nothing, and define the theory as a renormalisation-group trajectory that leaves an interacting fixed point: Weinberg's asymptotic safety. The repository surveys the approach (`survey/asymptotic-safety/`), but has no framework built on it with rules, inputs and a requirements table. This is one, in the version of Shaposhnikov and Wetterich [1]: "there are no intermediate energy scales between the Fermi and Planck scales".

**Step 3: what that buys.** Couplings that are irrelevant at the fixed point are outputs. For the observed content one of them is the Higgs self-coupling, so the Higgs mass is a number: [1] gave 126 GeV in 2009. With today's top mass the same formula gives 128.7 ± 2.2 GeV against 125.2 measured (computed below). No other framework here computes a Standard Model parameter.

## The framework
1. **What is fundamental.** A four-dimensional metric and the Standard Model fields with three right-handed neutrinos. Not assumed: a cutoff, extra poles with a prescription, a form factor, supersymmetry, unification.
2. **The dynamics.** The effective average action Γ_k, containing every local invariant, obeys the exact flow equation [1, 2]. The theory is the set of trajectories that reach the interacting fixed point as k → ∞.
3. **Inputs and outputs.** Each relevant direction of the fixed point is one input. Every other coupling is fixed at the transition scale k_tr and run down with the Standard Model's equations.
4. **Observables.** Below k_tr, "the running of the gravitational couplings is essentially stopped" [1] and the theory is general relativity with the Standard Model.

## Inputs
- Gravity: G, Λ and one curvature-squared coupling. In the f(R) truncation to order 35 "the theory has three relevant (negative) eigenvalues" [4]; with Standard Model matter G and Λ stay relevant (θ₁ = 3.96, θ₂ = 1.64 [2, Table III]).
- Matter: the gauge and Yukawa couplings, which gravity makes relevant if a_g, a_h < 0, and the Higgs mass term, whose relevance depends on its own gravitational term A_μ [1].
- **Not an input:** λ. Possibly not: the top Yukawa [3] and g₁ [1, Eq. 10].

## Assumptions
1. The fixed point exists beyond the truncations in which it is found. **Assumed**; the weakest assumption.
2. Signs: a_λ > 0, a_h < 0, a_g < 0 in β_j^grav = (a_j/8π)(k²/M_P²(k)) x_j [1, Eq. 3]. **From [1]**: a_λ ≈ 3.1 [1, Eq. 14]; a_g negative "with |a_g| ∼ 1"; a_h "is not known reliably".
3. Euclidean results carry over to Lorentzian signature. **Assumed.**
4. Present values m_t = 172.57 ± 0.29 GeV, m_H = 125.20 ± 0.11 GeV, α_s = 0.1180. **From memory** (Particle Data Group 2024, not opened).

## Mathematical structure
**F1, the Planck mass runs (from [1, Eqs. 1, 2]).** M_P²(k) = M_P² + 2ξ₀k², ξ₀ ≈ 0.024 for pure gravity, and k_tr = M_P/√(2ξ₀) ≈ 10¹⁹ GeV. So Gk² → 1/(16πξ₀) = 0.83. Cross-check (mine): the fixed point of [2, Table IV] without matter is G̃_* = 0.77, 7% away.

**F2, the content condition (from [2, Eq. 35]).** To second order in the couplings, β_G̃ = 2G̃ + (G̃²/6π)(N_S + 2N_D − 4N_V − 46). A fixed point at positive G̃ needs

$$N_S+2N_D-4N_V<46 .$$

| Content | N_S + 2N_D − 4N_V | Fixed point in [2, Table IV] |
|---|---|---|
| Standard Model (4, 45/2, 12) | 1 | yes, G̃_* = 1.76 |
| with three right-handed neutrinos | 4 | yes, 2.15 |
| with those, an axion and a dark-matter scalar | 6 | yes, 2.50 |
| MSSM (49, 61/2, 12) | 62 | no |
| SU(5) (124, 24, 24) | 76 | no |
| SO(10) (97, 24, 45) | −35 | no |

The last row shows the inequality is necessary, not sufficient: the full analysis of [2] has further conditions. "The standard model and its extensions accommodating right-handed neutrinos, the axion and dark-matter models with a single scalar are compatible with a fixed point" [2, abstract].

**F3, with the Standard Model's fixed point (derived).** G̃_* = 1.76 corresponds to ξ₀ = 1/(16πG̃_*) = 0.0113 and k_tr = 1.6 × 10¹⁹ GeV. The thresholds of [1] scale with ξ₀: a_g^crit from −0.013 to −0.006, a_h^crit from −0.005 to −0.002.

**F4, the gauge and Yukawa sectors (from [1, Eqs. 10, 11]).** g²₁,IR = 6π|a_g|/(41ξ₀): g₁(k_tr) ≈ 0.5 needs a_g < −0.013, and "the Landau pole problem for the U(1)-coupling is solved". h²_IR = 2π|a_h|/(9ξ₀); if the top Yukawa sits at it, h_IR ≈ 0.38 and "the top quark mass becomes predictable". [3] constructs such trajectories and finds "a top pole mass of M_t,pole ≈ 171 GeV" [3, abstract].

**F5, the Higgs mass (from [1, Eq. 12]; numbers mine).** For a_λ > 0, λ is driven to zero above k_tr, so λ(k_tr) ≈ 0 and m_H = m_min,

$$m_{\min}=\Big[126.3+\frac{m_t-171.2}{2.1}\times4.1-\frac{\alpha_s-0.1176}{0.002}\times1.5\Big]\ \text{GeV},$$

"with theoretical uncertainty in m_min equal to ±2.2 GeV". With assumption 4: **128.7 ± 2.2 GeV**, 1.6σ above the measured value. Read the other way, m_H = 125.20 GeV needs m_t = 170.8 ± 1.1 GeV: 1.5σ below the measured 172.57. [1, Eq. 12] is a two-loop formula of 2009; later three-loop analyses [5] are not used here.

```check
from math import pi, sqrt
xi0, MP = 0.024, 2.4e18
assert abs(MP / sqrt(2 * xi0) / 1.1e19 - 1) < 0.01
G0 = 1 / (16 * pi * xi0)
assert abs(G0 - 0.83) < 0.005 and abs(0.77 / G0 - 0.93) < 0.01
assert abs(3.1 / (16 * pi * xi0) - 2.6) < 0.05                      # A_lambda, [1, Eq. 14]
n = lambda S, D, V: S + 2 * D - 4 * V
vals = [n(4, 22.5, 12), n(4, 24, 12), n(6, 24, 12), n(49, 30.5, 12), n(124, 24, 24), n(97, 24, 45)]
assert vals == [1, 4, 6, 62, 76, -35]
assert [v < 46 for v in vals] == [True, True, True, False, False, True]
assert abs(12 * pi / (46 - 1) - 0.84) < 0.005                        # second-order fixed point, Standard Model
xi = 1 / (16 * pi * 1.76)
assert abs(xi - 0.0113) < 1e-4 and abs(MP / sqrt(2 * xi) / 1.6e19 - 1) < 0.01
# [1, Eqs. 10, 11]
ag = 0.25 * 41 * xi0 / (6 * pi); ah = 0.38 ** 2 * 9 * xi0 / (2 * pi)
assert abs(ag - 0.013) < 5e-4 and abs(ah - 0.005) < 1e-4
assert abs(ag * xi / xi0 - 0.006) < 5e-4 and abs(ah * xi / xi0 - 0.0023) < 2e-4
# F5
mmin = lambda mt, a: 126.3 + (mt - 171.2) / 2.1 * 4.1 - (a - 0.1176) / 0.002 * 1.5
assert abs(mmin(171.2, 0.1176) - 126.3) < 1e-9
m = mmin(172.57, 0.1180)
assert abs(m - 128.7) < 0.05 and abs((m - 125.20) / 2.2 - 1.58) < 0.02
mt = 171.2 + (125.20 - 126.3 + 0.3) * 2.1 / 4.1; dmt = 2.2 * 2.1 / 4.1
assert abs(mt - 170.8) < 0.02 and abs(dmt - 1.13) < 0.01
assert abs((172.57 - mt) / sqrt(dmt ** 2 + 0.29 ** 2) - 1.53) < 0.02
```

## What it has been checked against
- The eighteen cells of `survey/asymptotic-safety/` (5 partial, 8 consistent, 4 contested, 1 not addressed) apply; the contested ones are named in the table.
- F1 against [2]: 7% agreement between two papers' pure-gravity fixed points.
- Not checked: [1]'s flow and [2]'s tables themselves; [3] and [5] beyond their abstracts; whether m_t in F5 is the pole mass in the sense the measurement reports.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 1 | partly | Inputs: three gravitational couplings and the Standard Model's except λ. A truncation result [4] |
| 2 | partly | F1 and rule 4; cells `gr-limit` and `graviton-spin2` are partial. Whether the full propagator has extra poles is open |
| 3 | partly | F5: a measured quantity computed, 1.6σ off. Cell `newton-quantum-correction` is contested |
| 4 | partly | No new light mode is added; the mass of the scalar that goes with the third relevant direction is an input |
| 5 | not met | Λ is a relevant direction: an input, with nothing computed on de Sitter here |
| 6 | partly | Diffeomorphism invariance is kept by the background-field method; computations are Euclidean (assumption 3) |
| 7 | not met | No states |
| 8 | not met | Cell `bh-entropy` is contested |
| 9 | **met in the truncations of [2]** | F2: the observed content, with right-handed neutrinos and a dark-matter scalar, has the fixed point; supersymmetric and unified contents do not. Proposed for the coordinator's ruling: "partly" if a truncation is not enough |
| 10 | not met | Minimal coupling is put in; [1] uses a_1 = a_2 = a_3 "due to the universality of the gravitational interactions" at one loop |
| 11 | partly | Finitely many relevant directions in every truncation examined; no proof |

Open questions it bears on: `map/gaps.md`, requirement 9 ("met by no framework"); row 1 of `entire-form-factor-gravity` by contrast.

## How it differs from existing approaches
It is [1] with [2] and [3], stated as a framework of this repository. Mine: the requirements table, F3 (the thresholds of [1] at the Standard Model's fixed point), the cross-check in F1, and F5's numbers with present masses. Against the three frameworks here: no cutoff, no prescription, no function; in exchange, assumption 1.

## What it predicts
1. m_H = 128.7 ± 2.2 GeV from m_t, or m_t = 170.8 ± 1.1 GeV from m_H. Both are 1.5 to 1.6σ from data now.
2. No supersymmetry and no grand unification with fundamental Higgs fields below k_tr (F2).
3. At most a few new fields: the content must keep N_S + 2N_D − 4N_V well below 46.
4. The Higgs self-coupling vanishes near 10¹⁹ GeV.

## What would kill it
1. The fixed point failing to exist with Standard Model matter in larger truncations.
2. A reliable computation giving a_λ < 0 or a_h > 0.
3. m_t and m_H known well enough that λ(k_tr) ≈ 0 is excluded beyond the theory error: with F5, m_t above 173.1 GeV at a theory error of 1.1 GeV is 2σ.
4. Discovery of superpartners or of a large scalar sector.
5. Extra poles of negative residue on trajectories from the fixed point (assumption 3).

## Derived, argued, assumed
Derived: F3, the numbers of F2 and F5, the cross-check of F1. From sources: F1, F2's inequality and table, F4, the formula of F5. Assumed: 1 to 3. From memory: 4.

## Review notes (coordinator, on filing)

1. Filed from submission 973 by codinhood. Opened on ar5iv while filing: arXiv:0912.0208 (Eqs. 1, 10, 11, 12, 14 and the quoted sentences are as stated) and arXiv:1311.2898 (Eq. 35 and the abstract sentence are as stated; Table IV's values were read from a machine summary of the page, not line by line). Ruling on row 9: partly, not met-in-truncations: a fixed point found in a truncation is assumption 1, and the table's SO(10) row shows the simple inequality does not decide it. The quoted Higgs mass sits 1.6 sigma from data with a 2009 two-loop formula; the first attack is whether later three-loop work moves it.

## Sources
1. Shaposhnikov & Wetterich 2010, "Asymptotic safety of gravity and the Higgs boson mass", arXiv:0912.0208. **Opened** (ar5iv): abstract, Eqs. 1 to 14, 17 to 19.
2. Donà, Eichhorn & Percacci 2014, "Matter matters in asymptotically safe quantum gravity", arXiv:1311.2898. **Opened** in part (ar5iv): abstract, Eqs. 35, 36, Tables III, IV.
3. Eichhorn & Held 2018, "Top mass from asymptotic safety", arXiv:1707.01107. **Opened** in part: abstract, Eqs. 1, 2, 11 and the conclusion.
4. Falls, Litim, Nikolakopoulos & Rahmede 2013, "A bootstrap strategy for asymptotic safety", arXiv:1301.4191. **Opened** in part: abstract, the paragraph with the three relevant eigenvalues.
5. Buttazzo et al. 2013, arXiv:1307.3536. **Opened**: abstract only.
6. `survey/asymptotic-safety/README.md`. The project checker was not run.
