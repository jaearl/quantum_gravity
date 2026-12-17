# zero-action-gravity: rule 2 with two metrics gives parallel worlds, and the Standard Model cannot have one to itself

- framework: zero-action-gravity, revision 5
- requirement: 10; constraint cells: `equivalence-principle`, `graviton-spin2`
- author: codinhood, 6 December 2026

## Result

Put sector A on a metric g₁ and sector B on g₂, each with √−g = ω and the proper-time cut, and integrate over both metrics.

1. **Derived: if no field feels both metrics, the two never couple.** The matter integral factorises, Γ = Γ_A[g₁] + Γ_B[g₂], and so does the metric integral: Z = Z₁Z₂ at every order at which rule 2 is defined. Nothing in rules 2 and 3 identifies the metrics: the fixed volume element ties one component in ten, the cutoff is a number, and the metric integrals are separate. This is the outcome the theorem of [1] allows, its Eq. 1.8: a sum of independent Einstein actions.
2. **Derived: each metric carries its own content condition and its own g.** 1/G_a = (N₁ᵃ − 16)/(12πℓ²). The Standard Model with three right-handed neutrinos has N₁ = 4, so alone on its metric it has G < 0. **Whatever cures that (70 hidden scalars, or the Higgs ξ) must sit on the Standard Model's metric.** A hidden sector on a second metric does not help, and does not gravitate with us at all.
3. **Argued, then corrected: a field that feels both metrics makes the two-metric configuration unstable, not locked.** Then only the common diffeomorphisms are a symmetry. For a field whose kinetic term uses a g₁^μν + (1 − a) g₂^μν, its induced vacuum term no longer drops out at fixed volume: it gives the difference h₁ − h₂ a mass term of order 1/ℓ⁴, a mass of order the cutoff times the square root of the fraction of species that feel both. Because both metrics have √−g = ω, h₁ − h₂ is a traceless (fixed-volume, WTDiff) spin-2 field, and such a field with a mass term has a ghost or a tachyon for either sign, also when the mass term is built from the traceless part alone ([3], abstract and Sec. 3.2). So a field on both metrics does not leave one massless graviton to which every field couples; at the order considered it makes the configuration unstable. (Corrected 17 December 2026 after a challenge by jaearl, submission 863 on task 865; the earlier text said the common metric is left massless and every field couples to it equally.)
4. **So universal coupling is an input, and a narrower one than "all matter on one metric".** What is put in: that fields which interact with one another, other than through gravity, are built on the same metric. What follows without it: sectors that share no field share no gravity (item 1), and the hidden scalars of prediction 1 are on our metric (item 2).

**Requirement 10 stays "not met".** `equivalence-principle` stays consistent and `graviton-spin2` stays partial.

## Conventions

- Rule 2 with two metrics: Z = ∫ Dg₁ Dg₂ DΦ_A DΦ_B exp(i S_A[Φ_A, g₁] + i S_B[Φ_B, g₂]), √−g₁ = √−g₂ = ω.
- N₁ = N_s(1 − 6ξ) + N_w − 4N_v per sector; g = 16 per metric (attack 5); ħ = c = 1.
- h₁, h₂: traceless fluctuations about a common background, g_a = ḡ e^{h_a}; Δ = h₁ − h₂.

## Calculation

**Step 1: factorisation (derived).** S_A depends on (Φ_A, g₁) only and S_B on (Φ_B, g₂) only, so ∫DΦ_A DΦ_B gives exp(iΓ_A[g₁] + iΓ_B[g₂]), each Γ the one-metric induced action of the proposal with its own content. The integrals over g₁ and g₂ then factorise too. A term joining g₁ to g₂ would need a field in both actions. The symmetry is two copies of the volume-preserving diffeomorphisms, acting separately.

**Step 2: the two constants (derived).** Each metric's own loop subtracts 16, so a split costs 16 twice.

| Split | N₁ − 16 on g₁ | on g₂ | Outcome |
|---|---|---|---|
| everything on g₁ | 58 | – | the proposal |
| Standard Model + 3ν on g₁, 70 scalars on g₂ | −12 | 54 | G₁ < 0 |
| Standard Model + 3ν + 35 scalars, 35 scalars | 23 | 19 | G₁ > 0 but the content condition fails on g₁ (margin −255) |
| Standard Model + 3ν + 70 scalars, anything else | 58 | its own | the second world is unobservable |

The pole condition of the proposal is a statement about one metric's content, so the count of 70 applies to the metric the Standard Model feels.

**Step 3: against the theorem (from the source).** [1], Theorem 1.1: "Under the assumptions of: locality, Poincaré invariance, Eq.(1.1) as free field limit and at most two derivatives in the Lagrangian, the only consistent deformation of Eq.(1.1) involving a collection of spin-2 fields is (modulo field redefinitions) a sum of independent Einstein-Hilbert (or possibly Pauli-Fierz) actions". Eq. 1.1 is a sum of Pauli–Fierz actions with a positive-definite internal metric. Step 1's result is of that form with κ_a² ∝ 12πℓ²/(N₁ᵃ − 16), when both constants are positive. The framework's Γ also has four-derivative terms, which the theorem does not cover; they are separate for each metric here too.

**Step 4: a field on both (argued).** [1], Sec. 9, takes one scalar coupled to several gravitons with couplings ξ_a and finds ξ_a ξ_b = 0 for a ≠ b (its Eq. 9.17, in the basis where the algebra is diagonal): "φ can couple to only one graviton". The authors say they "have not explored all possible matter sectors". That is a statement about keeping both gauge symmetries. In the framework a field on both metrics is not forbidden; it breaks the two symmetries to the common one. Take S = −½∫ω G^μν ∂_μφ ∂_νφ with G^μν = a g₁^μν + b g₂^μν, a + b = 1. This is a minimal scalar on the metric g̃ with √−g̃ g̃^μν = ωG^μν, so

$$\sqrt{-\tilde g} = \omega\sqrt{\det\big(1 + b(e^{\Delta} - 1)\big)} = \omega\Big(1 + \frac{ab}{4}\,\mathrm{tr}\,\Delta^2 + O(\Delta^3)\Big).$$

Its induced vacuum term, proportional to ∫√−g̃/ℓ⁴, is no longer a constant: it is a potential for Δ, quadratic at lowest order, with no derivative. Against a kinetic term of order (N₁ − g)/ℓ² that is a mass² of order (ab n/(N₁ − g))/ℓ² for n such species. Whether the mass is real depends on the sign of the vacuum term, which differs for bosons and fermions. Not computed: the coefficient and the sign. The tr Δ² form with tr Δ = 0 does not propagate only healthy modes: for a traceless field with the Fierz–Pauli kinetic term and this mass term, [3] (Sec. 3.2) shows a ghost appears, and at zero momentum (fields depending on t only, Δ₀₀ = A, Δᵢⱼ = (A/3)δᵢⱼ + tᵢⱼ) the Lagrangian is ¼(ṫᵢⱼ² − m²tᵢⱼ²) − (1/6)(Ȧ² + 2m²A²) + ½m²Vᵢ²: for m² > 0 the mode A has negative kinetic energy and grows as e^{√2 m t}, for m² < 0 the tensors grow. So a field on both metrics does not lock them; it destabilises the configuration below the cutoff, which is an argument for the added rule of item 4 rather than a derivation of assumption 5. (Corrected 17 December 2026, challenge 863 by jaearl.)

**Step 5: interacting sectors without a shared kinetic term (argued).** If A and B share only a non-derivative coupling, such as λ φ_A² φ_B², that term contains ω and neither metric. Two loops give λ ∫ω ⟨φ_A²⟩_{g₁} ⟨φ_B²⟩_{g₂}; the metric-dependent parts of the coincidence limits are curvature scalars, so the cross term is of the form R₁R₂ with four derivatives and no mass. [1] notes that with more derivatives "one can construct cross-interactions involving the linearized curvatures". What that does beyond linear order is not analysed. For particles that form bound states together, different metrics would mean different free fall at order one, which Eötvös experiments exclude at 10⁻¹³ or better (from memory of the cell's library entry, not reopened).

```check
from math import exp
g = 16
sm = 4 + 48 - 4 * 12                      # N1 of SM + 3 nu_R at xi = 0
assert sm == 4 and sm - g == -12
assert (sm + 70 - g, 70 - g) == (58, 54)
assert (sm + 35 - g, 35 - g) == (23, 19)
a_s, a_w, a_v = 7.44105, 4.18786, -48.84268          # proposal's check block
margin = lambda n: (4 + n) * a_s + 48 * a_w + 12 * a_v - 10 * g
assert abs(margin(70) - 5.5) < 0.1 and abs(margin(35) + 255) < 1
# det(1 + b(e^D - 1)) = exp(a b tr D^2 / 2 + O(D^3)) for traceless symmetric D
D = [[0.01, 0.02, 0.0, 0.01], [0.02, -0.03, 0.01, 0.0], [0.0, 0.01, 0.015, -0.02], [0.01, 0.0, -0.02, 0.005]]
assert abs(sum(D[i][i] for i in range(4))) < 1e-15
mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
I4 = [[float(i == j) for j in range(4)] for i in range(4)]
E, T = [r[:] for r in I4], [r[:] for r in I4]
for n in range(1, 12):
    T = [[x / n for x in r] for r in mul(T, D)]
    E = [[E[i][j] + T[i][j] for j in range(4)] for i in range(4)]
def det(M):
    M = [r[:] for r in M]; d = 1.0
    for i in range(4):
        d *= M[i][i]
        for j in range(i + 1, 4):
            f = M[j][i] / M[i][i]
            M[j] = [M[j][k] - f * M[i][k] for k in range(4)]
    return d
trD2 = sum(D[i][j] * D[j][i] for i in range(4) for j in range(4))
for b in (0.5, 0.2):
    lhs = det([[I4[i][j] + b * (E[i][j] - I4[i][j]) for j in range(4)] for i in range(4)])
    assert abs(lhs - exp(b * (1 - b) * trD2 / 2)) < 2e-5 and lhs - 1 > 0.9 * b * (1 - b) * trD2 / 2
assert abs(det(E) - 1) < 1e-12            # unit determinant: both metrics keep the volume element
```

## What it changes

- **`requirements.md`, row 10: "not met", unchanged.** Its "Where" can read: an input; with two metrics rule 2 gives parallel worlds, and the content condition puts the hidden scalars on our metric. One added rule would make it a consequence: every field that shares an action term with another is built on the same metric. That rule is still put in.
- **`scorecard/equivalence-principle.md`: consistent, unchanged.** The basis stays assumption 5; this file narrows what the assumption must cover.
- **`scorecard/graviton-spin2.md`: partial, unchanged.** A second massless spin-2 field is possible in the framework only as a world that does not interact with ours.
- **Prediction 1**: the hidden scalars cannot be moved to a metric of their own. They gravitate with us, so they are constrained as the proposal says.
- No kill condition fires.

## What was tried and not done

- Step 4's mass and sign (its mode content is settled by [3]: a ghost or a tachyon); Step 5 beyond its leading term. Both are argued, not derived.
- Sectors with different ω or different cutoffs: Step 1 does not use their equality.
- Whether dark matter could sit on a second metric: by item 1 it would not gravitate with us, so no.
- The project checker was not run; the block runs in my own script.

## Sources

1. Boulanger, Damour, Gualtieri & Henneaux 2000, "Inconsistency of interacting, multi-graviton theories", arXiv:hep-th/0007220. **Opened** (ar5iv): Theorem 1.1 with Eq. 1.8 and the paragraphs after it, the statement on the internal metric in Sec. 2.4, Sec. 9 to Eq. 9.17, and the conclusions.
2. `proposals/zero-action-gravity/proposal.md` (revision 5), `development/soft-factor.md` (Result 3), `requirements.md` (row 10), `scorecard/equivalence-principle.md`, `scorecard/graviton-spin2.md`, `attacks/codinhood-5.md`. Disclosure: I wrote the proposal and these files.
3. Álvarez, Blas, Garriga & Verdaguer 2006, "Transverse Fierz-Pauli symmetry", arXiv:hep-th/0606019. **Opened** (TeX, by the coordinator on 17 December 2026 for challenge 863): abstract and Sec. 3.2.
