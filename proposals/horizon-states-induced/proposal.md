# What a horizon's states are when gravity is induced: bulk modes, edge modes and a horizon charge

- id: horizon-states-induced
- kind: note
- status: speculative
- task: 3339 (opening, requirement 7)

## The idea
`zero-action-gravity` scores requirement 7 "not met: no state space", and its `bh-entropy` cell says the contact terms in A/4G "have no statistical reading". Two published results supply a reading and, together, a definite rule. Donnelly and Wall show that a gauge vector's contact term is the entropy of edge modes, the electric flux through the surface [2]. Frolov and Fursaev show that a non-minimally coupled scalar's contact term is a charge Q on the horizon, by which the energy differs from the canonical Hamiltonian, E = H − T_H Q, and that the states to count are those of fixed E [1]. Applied to the framework's two contents the rule gives A/4G in both, but it means different things in each: with hidden scalars every matter term is an entropy of named states, and with the Higgs coupling it is not.

## Assumptions
1. Rules 1 to 3 of `proposals/zero-action-gravity/proposal.md`, with the proper-time cut. **Assumed.**
2. The background: at leading order in 1/N the induced equations are Einstein's (`development/weak-field-classical.md`), and an eternal Schwarzschild hole solves them through quadratic order (`development/ringdown-220.md`, Result 1). **Derived there**; rotation not treated.
3. Near the horizon the counting is the flat-cone one. **From [1, 2]**, which both use it.
4. Non-abelian vectors count as free ones at this order. **Assumed.**
5. The metric's share is −16 units, +2 from its polarisations and −18 contact (`development/cone-metric-share.md`). **Argued there**; its edge states are not constructed here.

## Mathematical structure
Unit: u = A/(48πℓ²), a minimal scalar's entropy, so A/4G = (N₁ − g) u. For a Schwarzschild hole T_H A/4G = M/2.

**The rule.**
- **R1, states.** The space is a product over species. For a scalar or fermion: the Fock space of its modes outside the horizon. For a gauge vector: a sum over the normal electric field E⊥ on the bifurcation surface Σ of such Fock spaces, because the reduced density matrix is block diagonal in E⊥ [2, Eq. 3]:

$$S = \int \mathcal{D}E_\perp\, p(E_\perp)\,\big[-\ln p(E_\perp) + S(\rho_{E_\perp})\big].$$

- **R2, weight.** The state is thermal in the boost Hamiltonian H at the Hawking temperature; the edge modes are "thermally populated according to their boost energy" [2, before Eq. 4].
- **R3, what is counted.** States of fixed energy E, where E = H − T_H Q and Q = 2π Σ_s ξ_s ∫_Σ φ_s² [1, Eqs. 1.2, 3.11, 3.12]. The number of them at the peak of the distribution is exp(S_R − Q̄), S_R the entropy of the modes of R1 [1, Eqs. 1.1, 7.23].

**The count** (derived from the weights of `cone-entropy.md`; arithmetic in the check block):

| Sector | hidden-scalar content | Higgs option (ξ = −2.15) | what it is |
|---|---|---|---|
| scalar, fermion and vector bulk modes | 74 + 48 + 24 = 146 | 4 + 48 + 24 = 76 | entanglement of propagating modes |
| vector edge modes, 12 × (−6) | −72 | −72 | −∫ p ln p of E⊥ [2] |
| horizon charge, −Q̄ = −6ξ per scalar | 0 | +51.6 | minus the soft-mode entropy [1, Eq. 7.18]; no states of R1 |
| metric | −16 | −16 | assumption 5 |
| total | 58 = N₁ − g | 39.6 = N₁ − g | A/4G |

**Three consequences.**
1. **The vector's negative term is not a negative von Neumann entropy.** It is the first term of the formula above, the entropy of a classical continuous variable, whose value depends on the measure. With the heat-kernel regulator the measure is 𝒟E⊥ = Π ε dE_n/√(2π) and the leading term is negative; with a measure independent of ε and a momentum cutoff it "would have taken a positive rather than a negative sign" [2, Eq. 16 and after]. So the −4 of a vector in N₁ is tied to the measure on E⊥ that the proper-time cut implies. This answers horn (ii) of `proposals/sector-entropy-positivity`: its assumption 5 does not apply to this term.
2. **Hidden-scalar content: no charge is needed.** Q̄ = 0, so E = H and every matter term is an entropy of states named in R1. Frolov and Fursaev need ξ > 0 scalars because they ask for a finite G without a cutoff [1, Eqs. 2.4, 2.5, 2.18]; here the cutoff does that.
3. **Higgs option: the count fails as a count.** Q̄ = −51.6 u is negative. In [1] Q̄ is "the entropy of the soft modes" that are removed, exp Q̄ their number [1, Eq. 7.18]; a negative Q̄ makes that number less than one, and exp(S_R − Q̄) exceeds the number of states in R1. The energy shift is E − H = −T_H Q̄ = (51.6/39.6)(M/2) = 0.65 M.

```check
from math import pi
Ns, Nw, Nv, g = 74, 48, 12, 16
bulk = Ns + Nw + 2 * Nv; edge = -6 * Nv; metric = 2 - 18
assert (bulk, edge, metric) == (146, -72, -16)
N1 = Ns + Nw - 4 * Nv
assert bulk + edge + metric == N1 - g == 58
xi = -2.15
bulkH = 4 + Nw + 2 * Nv; QH = 6 * xi * 4                    # Q-bar in units u: 6 xi per real scalar, four Higgs components
N1H = 4 * (1 - 6 * xi) + Nw - 4 * Nv
assert bulkH == 76 and abs(QH + 51.6) < 1e-9
assert abs(bulkH + edge - QH + metric - (N1H - g)) < 1e-9 and abs(N1H - g - 39.6) < 1e-9
# u = A/(48 pi l^2) and 1/G = (N1 - g)/(12 pi l^2): A/4G = (N1 - g) u
l2 = 1.0; G = 12 * pi * l2 / (N1 - g); A = 7.0
assert abs(A / (4 * G) - (N1 - g) * A / (48 * pi * l2)) < 1e-12
# Schwarzschild: T_H * A/4G = M/2, so u T_H = M / (2 (N1 - g)); energy shift E - H = -T_H Q-bar
M, Gn = 1.0, 1.0
assert abs((1 / (8 * pi * Gn * M)) * 4 * pi * Gn * M ** 2 - M / 2) < 1e-12
shift = -QH / (N1H - g) * 0.5
assert abs(shift - 0.652) < 0.001
assert abs(bulk / 58 - 2.52) < 0.005 and abs(edge / 58 + 1.24) < 0.005 and abs((bulkH + 2) / 39.6 - 1.97) < 0.005
```

## What it has been checked against
- `cone-entropy.md` and `cone-metric-share.md`: same weights and totals; `light-sheet-entropy.md`, Step 6: the bulk figures 146 and 76.
- Not checked: any dynamical question (`bh-unitarity`, `hawking-temperature`), Kerr.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 7 | partly | states named for matter (R1 to R3) on a background from the framework's equations at leading order; the metric's edge states, rotation and the Higgs option's count are missing |

Open questions next to requirement 7 that it closes: which states the area term counts, for the hidden-scalar content's matter; which surface carries them (Σ, where E⊥ and Q live). It does not close: the metric's contact term; the state space of the hole's interior; information recovery.

## How it differs from existing approaches
- [1] is the mechanism for induced gravity with heavy constituents tuned so G is finite; the vector case and a cutoff framework with ξ = 0 are not there. [2] is flat-space Maxwell theory with no induced G. The combination, and the split between the two contents, are this note's.

## What it predicts
1. The hidden-scalar content has a state count for its matter; the Higgs option does not.
2. Of A/4G with hidden scalars, 2.52 parts are bulk modes, −1.24 edge modes, −0.28 the metric.
3. A new obligation on the structure at ℓ: its measure on E⊥ is the heat kernel's.

## What would kill it
1. The proper-time cut, applied to the edge sector from the Lorentzian theory, giving a measure other than that of [2, Eq. 16]: the count would not sum to A/4G.
2. The metric's −18 having no edge-state realisation under the unimodular rule.
3. Edge modes of the non-abelian vectors contributing other than −6 each at this order.
4. A reading of a negative Q̄ as a count of states: consequence 3 would be wrong.
5. The interior: if the exterior states of R1 are not all the hole's states, requirement 7 is not met by this route.

## Derived, argued, assumed
Derived: the table, the energy shift. From sources: R1 to R3. Argued: consequences 1 and 3. Assumed: 3 to 5 above.

## Sources
1. Frolov & Fursaev 1997, "Mechanism of generation of black hole entropy in Sakharov's induced gravity", arXiv:hep-th/9703178. **Opened** in part (ar5iv): abstract, Secs. 1 to 3, Eqs. 1.1, 1.2, 2.4, 2.5, 2.17, 2.18, 3.10 to 3.12, 7.16 to 7.18.
2. Donnelly & Wall 2015, "Entanglement entropy of electromagnetic edge modes", arXiv:1412.1895. **Opened** in part (ar5iv): abstract, introduction, the section "Edge modes" to Eq. 6, Eq. 16 and the Discussion.
3. Kabat 1995, arXiv:hep-th/9503016. **Not opened**; as described in [2].
4. In this repository: `proposals/zero-action-gravity/proposal.md`, `development/cone-entropy.md`, `cone-metric-share.md`, `light-sheet-entropy.md` (as quoted in `cone-entropy.md`), `weak-field-classical.md`, `ringdown-220.md`; `proposals/sector-entropy-positivity/proposal.md`; `synthesis/requirements.md`. Disclosure: I wrote `zero-action-gravity` and several of these files. The project checker was not run.
