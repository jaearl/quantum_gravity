# fixed-point-standard-model against the 11 requirements

- proposal: fixed-point-standard-model, as admitted (commit 53253be)
- task: 3695
- requirements: `synthesis/requirements.md`, main, 6 December 2026

"Proposal" is `proposals/fixed-point-standard-model/proposal.md`; "cell x" is `scorecard/x.md` beside it. Sources [1] to [4] are the proposal's, in its numbering; [5] to [8] are added here. All eight were opened as TeX source for this file, at the places listed under Sources. Partly rests on an opened passage or on a calculation in the repository.

| # | Requirement (short) | Status | Shown in | What would decide it |
|---|---|---|---|---|
| 1 | Fix each constant or declare it an input | **partly** | Declared: G, Λ, one curvature-squared coupling, and the Standard Model's couplings except λ (proposal, Inputs). Opened: "the theory has three relevant (negative) eigenvalues" [4], for f(R) without matter; with the Standard Model's content and vanishing endomorphisms "there are two UV-relevant directions" [5, abstract] | Whether the third gravitational input exists with matter: three in [4], two in [5], and the fixed point of [2] is found with G and Λ only. Not fixed or declared: a_g, a_h, a_λ beyond their signs (assumption 2) |
| 2 | Low-energy limit: classical 4D space-time, massless helicity-2 graviton, no ghost | **partly** | Opened: M_P²(k) = M_P² + 2ξ₀k² and "In the 'low energy regime' k ≲ k_tr the running of the gravitational couplings is essentially stopped" [1, Eqs. 1, 2 and after]. That is rule 4. Cells graviton-mass, gw-speed and inverse-square-short-range are consistent and derive nothing | A trajectory with Standard Model matter followed from the fixed point to k = 0; the poles of the full propagator on it (kill condition 5). That a classical space-time dominates is assumed |
| 3 | Compute the tested quantity for the tested object | **partly** | One measured quantity is computed from the framework's rule: m_H = m_min from λ(k_tr) ≈ 0, by the formula of [1, Eq. 12 and after] (proposal, F5; its check block). No quantity of the repository's tests is computed: the ten cells on main say "derives no" or "adds no derivation" | With the later bound "M_h > 129.6 GeV + 2.0 (M_t − 173.34 GeV) − 0.5 GeV (α_3(M_Z) − 0.1184)/0.0007 ± 0.3 GeV" [8] the theory error falls from 2.2 to 0.3 GeV. Any of: the potential between two masses, the photon's dispersion, a cross-section |
| 4 | List every light mode besides the graviton, with mass, coupling and speed | **not met** | The proposal adds none and names one scalar, "the mass of the scalar that goes with the third relevant direction is an input". No mass, coupling or speed is derived for it in the proposal or in a cell | Its mass from the fixed point: if the R² coupling is irrelevant with matter, as in [5], m₀ is predicted, not chosen, and nobody has computed it. The R_{μν}R^{μν} sector, where a spin-2 mode would sit, is in none of [2, 4, 5] |
| 5 | Results on an expanding 4D background with positive Λ | **not met** | Proposal row 5; cell cosmological-constant: Λ is an input, nothing is computed on de Sitter | A flow or a propagator on a de Sitter background |
| 6 | Lorentz and diffeomorphism invariance: exact, emergent or broken, shown | **partly** | Said: exact. Opened: the split into background and fluctuation "allows one to gauge-fix with respect to the background field, and demanding background-field gauge invariance ensures gauge invariance of the full effective action Γ" [2, where the flow equation is set up]. Cell lorentz-violation-photons: "Lorentz symmetry is imposed, not derived" | In a calculation that keeps the two metrics apart, [6] finds the couplings of the fluctuation "significantly different from those of their associated background counterparts, once matter fields are included". All flows are Euclidean (assumption 3) |
| 7 | What a black hole and its states are in its own variables | **not met** | Proposal row 7; cells bh-entropy and entropy-bounds: not-addressed | A state count |
| 8 | Derive black-hole thermodynamics without importing it | **not met** | Proposal row 8; cell hawking-temperature is consistent by rule 4 only | The flux or the entropy from a trajectory |
| 9 | Hold for the observed matter content | **partly** | [2, Table IV], read line by line (below): a fixed point for the Standard Model with and without three right-handed neutrinos, in the Einstein-Hilbert truncation. [5]: it persists in polynomial f(R) with one coarse-graining operator. [7, abstract]: "the matter content of the standard model and its most common extensions gives rise to one non-Gaussian fixed point" | Assumption 1. With the other operator of [5] "none of the phenomenologically interesting gravity-matter systems exhibits a stable NGFP"; [2] neglects "all matter-self-interactions"; the predicted Higgs mass is 3.2 GeV above the measured one with [8] (row 3) |
| 10 | Derive universal coupling of matter | **not met** | Minimal coupling is put in: [2, abstract] studies "minimally coupled scalar, fermion and gauge fields"; [1] assumes a_1 = a_2 = a_3, "which is true for one-loop computations, performed up to now, due to the universality of the gravitational interactions" | Non-minimal couplings shown irrelevant or fixed at the fixed point with matter |
| 11 | Finite or fixed by finitely many inputs at every order | **partly** | Three relevant directions through order N = 35 of f(R), powers up to R³⁴ [4]; two with Standard Model matter through the orders of [5]; two in [2] by construction: it discards "fixed points which have less than two relevant directions" and has two couplings | Invariants beyond f(R) with matter; a bound on the number of relevant directions that does not come from a truncation |

## Table IV of [2], line by line

Columns: N_S, N_D, N_V, G̃_*, Λ̃_*, θ₁, θ₂, η_h. Rows as printed:

| Model | Content | G̃_* | Λ̃_* | θ₁ | θ₂ | η_h |
|---|---|---|---|---|---|---|
| no matter | 0, 0, 0 | 0.77 | 0.01 | 3.30 | 1.95 | 0.27 |
| SM | 4, 45/2, 12 | 1.76 | −2.40 | 3.96 | 1.64 | 2.98 |
| SM + dm scalar | 5, 45/2, 12 | 1.87 | −2.50 | 3.96 | 1.63 | 3.15 |
| SM + 3 ν's | 4, 24, 12 | 2.15 | −3.20 | 3.97 | 1.65 | 3.71 |
| SM + 3 ν's + axion + dm | 6, 24, 12 | 2.50 | −3.62 | 3.96 | 1.63 | 4.28 |
| MSSM | 49, 61/2, 12 | – | – | – | – | – |
| SU(5) GUT | 124, 24, 24 | – | – | – | – | – |
| SO(10) GUT | 97, 24, 45 | – | – | – | – | – |

The proposal's quotations (0.77, 1.76, 2.15, 2.50, three dashes) are as printed.

**What it shows.** In the Einstein-Hilbert truncation, one loop, type II cutoff ("we take as our benchmark the one-loop results obtained with type II cutoff"), a fixed point with positive G̃ and two relevant directions for the first five contents.

**What it does not show.**
1. Other schemes. Table III has the Standard Model in four: G̃_* = 1.762, 1.735, 2.627, 2.580. "The variations are typical for the scheme dependence in this approach."
2. Other truncations. "Note that our results rely on a particular truncation, thus extended truncations could result in quantitative changes."
3. The Standard Model as a theory: "we neglect all matter-self-interactions" and "do not distinguish between abelian and non-abelian gauge bosons". Only three numbers enter.
4. A third relevant direction: the truncation has two couplings.
5. Small anomalous dimensions: η_h = 2.98, and 3.71 with the neutrinos. [6] requires η_h < 2 for its regulators to act as cutoffs; by that criterion both rows are outside.
6. That the dashes are theorems: [7] has a fixed point for all three excluded contents, [5] for the MSSM with one operator.

## The three ranked highest

- **Requirement 2: partly.** A source's statement that the running stops, and no derivation.
- **Requirement 4: not met.** One possible scalar, nothing derived about it.
- **Requirement 7: not met.** No states.

## Against the proposal's own table

1. Row 9, "met in the truncations of [2]" to **partly**: the coordinator's ruling on filing, confirmed by the six points above.
2. Row 4, partly to **not met**: the row rested on a third relevant direction with matter, which no opened source shows, and nothing is derived about the mode.
3. No row is upgraded. Rows 1 to 3, 5 to 8, 10 and 11 stand.

Corrections that move no row:
- Rule 1's content has three right-handed neutrinos; the proposal's θ₁ = 3.96, θ₂ = 1.64 and F3's G̃_* = 1.76 are the row without them. The framework's row is 2.15, 3.97, 1.65, and F3's ξ₀ becomes 0.0093, not 0.0113.
- The filing note read Table IV "from a machine summary"; it is now read line by line.

## Against the three other frameworks

| | partly | not met | this one ahead on | this one behind on |
|---|---|---|---|---|
| this framework | 6 | 5 | | |
| `quadratic-gravity-fakeon` | 9 | 2 | none | 4, 5, 8 |
| `zero-action-gravity` | 7 | 4 | 9, 11 | 4, 5, 8 |
| `entire-form-factor-gravity` | 6 | 5 | 1, 9 | 4, 8 |

No framework has a row met. Requirement 9 is partly in two frameworks now, on different grounds: divergences that renormalise two couplings there, a fixed point in truncations here.

```check
from math import pi
fps = "partly partly partly no no partly no no partly no partly".split()
prop = "partly partly partly partly no partly no no met no partly".split()        # the proposal's own table
fak = "partly partly partly partly partly partly no partly partly no partly".split()
zag = "partly partly partly partly partly partly no partly no no no".split()
efg = "no partly partly partly no partly no partly no no partly".split()
assert all(len(t) == 11 for t in (fps, prop, fak, zag, efg))
count = lambda t: (t.count("partly"), t.count("no"))
assert [count(t) for t in (fps, fak, zag, efg)] == [(6, 5), (9, 2), (7, 4), (6, 5)]
ahead = lambda a, b: [i + 1 for i in range(11) if a[i] == "partly" and b[i] == "no"]
assert ahead(fps, fak) == [] and ahead(fak, fps) == [4, 5, 8]
assert ahead(fps, zag) == [9, 11] and ahead(zag, fps) == [4, 5, 8]
assert ahead(fps, efg) == [1, 9] and ahead(efg, fps) == [4, 8]
assert [i + 1 for i in range(11) if fps[i] != prop[i]] == [4, 9]                  # rows changed
assert "met" not in fps + fak + zag + efg
xi = lambda g: 1 / (16 * pi * g)
assert abs(xi(1.76) - 0.0113) < 5e-5 and abs(xi(2.15) - 0.0093) < 5e-5
n = lambda S, D, V: S + 2 * D - 4 * V
assert [n(4, 22.5, 12), n(5, 22.5, 12), n(4, 24, 12), n(6, 24, 12)] == [1, 2, 4, 6]
m = lambda mt, a: 129.6 + 2.0 * (mt - 173.34) - 0.5 * (a - 0.1184) / 0.0007      # [8], with the proposal's inputs
assert abs(m(172.57, 0.1180) - 128.35) < 0.01 and abs(m(172.57, 0.1180) - 125.20 - 3.2) < 0.06
```

## Sources
1. Shaposhnikov & Wetterich 2010, arXiv:0912.0208. **Opened** (TeX source): Eqs. 1, 2 and the paragraph after; the paragraphs on the gauge sector and on a_h; the formula for m_min.
2. Donà, Eichhorn & Percacci 2014, arXiv:1311.2898. **Opened** (TeX source): abstract; the paragraph on the background-field split; the criteria for accepting a fixed point; Tables III and IV with the text between and after them.
3. Eichhorn & Held 2018, arXiv:1707.01107. **Opened** (TeX source): abstract and the sentence giving the top pole mass. Not used for a row.
4. Falls, Litim, Nikolakopoulos & Rahmede 2013, arXiv:1301.4191. **Opened** (TeX source): the paragraph with the three relevant eigenvalues.
5. Alkofer & Saueressig 2018, arXiv:1802.00498. **Opened** (TeX source): abstract, the tables by matter content, the summary table of stability.
6. Meibohm, Pawlowski & Reichert 2016, arXiv:1510.07018. **Opened** (TeX source): abstract, the bounds on the anomalous dimensions.
7. Biemans, Platania & Saueressig 2017, arXiv:1702.06539. **Opened** (TeX source): abstract, the table of fixed points by matter content.
8. Buttazzo et al. 2013, arXiv:1307.3536. **Opened** (TeX source): the stability condition.
9. In this repository: `synthesis/requirements.md`; `proposals/fixed-point-standard-model/proposal.md` and the ten cells in `proposals/fixed-point-standard-model/scorecard/`; `proposals/quadratic-gravity-fakeon/requirements.md`, `proposals/zero-action-gravity/requirements.md`, `proposals/entire-form-factor-gravity/requirements.md`.

Not done: the attacks of tasks 3696 and 3697 are not on main and are not cited; the table should be reread when they are decided. Tables III and IV are numbered by their order in the source, which has no printed numbers.
