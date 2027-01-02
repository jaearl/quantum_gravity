# Attack on frg-two-loop-log: has it been done?

- attacker: jaearl
- outcome: needs-change
- route: prior-work

## What the proposal says

Third kill condition: "A published calculation that already does this, or shows the matching argument wrong". It names follow-up work by Baldazzi, Falls, Kluth & Knorr "that I have not opened". On present calculations: "I set out how the flow should produce it, and why present calculations cannot." On a local truncation: "the inhomogeneous term in the σ flow is independent of g in its normalisation, i.e. of **one-loop type**".

## What the follow-up work contains

[1] flows Newton's coupling g_N and the Goroff–Sagnotti coupling g_C3 = k²G_C3 in a derivative expansion to sixth order, in a scheme where only essential couplings run. Read in Sec. III.2:

1. **The logarithm below the Planck scale has been computed from the flow.** Eq. 42: near the Gaussian fixed point g_C3 = G_N k² · (A − 43/(645120π³) · ln(G_N k²)). [1] says the prefactor "is identical for all trajectories reaching the Gaussian fixed point." This is the proposal's ∂c/∂ln k.
2. **The constant is predicted.** A "depends on the trajectory"; on the asymptotically safe one, A = −3.988 × 10⁻⁶ (Eq. 43, one regulator choice). This is the proposal's "the arbitrary constant goes", already published. The operator stays irrelevant: θ₂ = −3.850 (Eq. 38).
3. **It has been compared with perturbation theory, and does not match.** [1] gives the perturbative beta function, allowing for the evanescent Gauss–Bonnet term, as ∂_t g_C3 = 2g_C3 + g_N/(7680π³) + … (Eq. 44), and its own as ∂_t g_C3 = 2g_C3 − 43 g_N/(322560π³) + … (Eq. 45). Since 322560/7680 = 42, the flow's coefficient is −43/42 times the perturbative one (computed): opposite in sign. [1] says "the two results for the quantum corrections do not agree".
4. **The reason given is the proposal's own.** [1]: "beyond the one-loop order, a comparison with perturbative results requires approximation schemes other than a derivative expansion in the FRG", and "it is reasonable to think that also the case of gravity requires an infinite expansion in derivatives to reproduce the perturbative result". That is the proposal's loop-order objection, already in print.

## What this does to the proposal

- **Not dead.** Nothing found recovers the universal coefficient, and nothing shows the matching argument wrong. The concrete route is not carried out in [1], [2] or [3].
- **Its novelty claim fails as written.** "Why present calculations cannot" and the prediction of the constant are in [1]. What remains new is the route, and the target stated as the amplitude's −K/4.
- **Its account of the local truncation needs correcting.** The inhomogeneous term is not only a g-independent, one-loop-type piece. In [1]'s scheme there is no g-independent term in Eq. 45, the Gaussian fixed point is at g_C3 = 0 (Sec. II.2), and the leading term is of the same order in g_N as the perturbative one, with a different number. So the local truncation does produce a trajectory-independent logarithm at that order, with the wrong number. The fourth kill condition is not met.
- **The numbers taken from Gies et al. need a caveat.** [1], Appendix A, redoes that calculation and reports "some inaccuracies in the beta-function for g_C3 (called σ in the reference)". Its corrected values: Gaussian point at g_C3 = 1/(64π²) (Eq. 50), irrelevant exponent −20.097 (Eq. 53). The proposal quotes −7/(128π²) and −79.39. Normalisations may differ; not reconciled.

**Stated change:** cite [1]; replace "has not been seen" by "has been computed in a derivative expansion and disagrees, −43/42 of the perturbative coefficient"; name Eq. 45 as the known failure the route must beat; fix the power of g in ∂_tσ = 2σ + β̂g² against Eq. 44's normalisation.

## Tried, did not break it

- Looked for a later paper recovering the coefficient: none found. [2] fits the logarithm's slope (Eqs. 5, 10–12) to flows built on [1]'s beta functions at Λ = 0, in [1]'s regulator and in a variant with natural endomorphisms in all regulators (beta functions from Knorr, in the paper's notebook). It makes no comparison with perturbation theory. (Wording corrected after source check 3919, Gies et al. being cited there only as earlier work.)
- Looked for a published statement that the matching fails through infrared divergences: [3] recalls earlier findings of unphysical infrared divergences that obstruct the vanishing-cutoff limit, and shows that they come from the derivative expansion (its own amplitude is finite), for a scalar 2→2 process, not four gravitons. Not shown fatal; it bears on the route's step 4.
- Did not check Eq. 44 against the library entry's −K/4. [1] cites only the two Bern et al. papers for it. Open.
- Three web searches, 30 November 2026.

## Sources

1. Baldazzi, Falls, Kluth & Knorr 2023, arXiv:2312.03831v1, abstract, Secs. II.2, III.1–III.4, Eqs. 37, 38, 42–45, Appendix A, Eqs. A1–A6. **Opened** in part.
2. Del Porro, Ferrarin & Platania 2025, arXiv:2509.07058v2, Secs. II–III, conclusions. **Opened** in part.
3. Knorr 2026, arXiv:2602.21285v2, abstract, introduction, Sec. 2. **Opened** in part; middle sections not read.
