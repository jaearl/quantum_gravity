# Classical general relativity is recovered at low energy

- id: gr-limit
- kind: observational-bound
- status: reviewed

## Statement
At curvatures and energies far below the Planck scale, gravity agrees with classical general relativity in every test listed here. Its tightest radiative test, the double pulsar's orbital decay, gives observed/predicted = **0.999963 ± 0.000063** (2021; 1.3 × 10⁻⁴ at 95% confidence) [1, abstract, Eq. 48]. For slow motion and weak fields this implies Newton's V = −Gm₁m₂/r.

```check
from math import hypot

# Kramer et al., Sec. VI B 2: corrected orbital decay and Eq. 47 prediction.
# Both rates are in units of 10^-12, which cancel in the ratio.
observed, sigma_obs = -1.247782, 0.000079
predicted = -1.247827
ratio = observed / predicted
near(ratio, 0.999963, abs=1e-6, rel=0)  # inputs rounded in the paper
for sigma_pred in (0.000006, 0.000007):
    sigma_ratio = hypot(sigma_obs, ratio * sigma_pred) / abs(predicted)
    near(sigma_ratio, 0.000063, abs=0.0000006, rel=0)
    # The reported 95% precision is approximately two standard errors.
    near(2 * sigma_ratio, 1.3e-4, abs=5e-6, rel=0)
```

"Recovered" means (judgment, after [2]):
1. **Fields:** a metric, with any other long-range field decoupled or hidden enough to pass tests.
2. **Action:** (2/κ²)R plus higher powers of curvature, κ² = 32πG [2, Eq. 2], whose effects are suppressed at low momentum.
3. **Coupling:** all matter couples to the same metric.
4. **Weak field:** the Newtonian potential and post-Newtonian parameters γ = β = 1.
5. **Dynamics:** gravitational waves at the predicted rate, and classical solutions such as black holes.

## Why it constrains quantum gravity
A theory may be anything at short distance but must give these in the limit. [2] argues that terms such as R² become negligible at small enough energy, so the minimal theory follows once the fields and symmetry are right.

## Sources
1. Kramer et al. 2021, Phys. Rev. X 11, 041050, arXiv:2112.06795, Eqs. 47–48. **Opened.**
2. Donoghue 1994, Phys. Rev. Lett. 72, 2996, arXiv:gr-qc/9310024v2, Eqs. 1–2 and following text. **Opened.**
3. Will 2014, Living Rev. Relativ., arXiv:1403.7377, Secs. 4.1–4.2, Table 4. Review. **Opened.**
4. Bertotti, Iess & Tortora 2003, Nature 425, 374 (Cassini). **Not opened**; value from [3].

## Assumptions and scope
- **Regime:** [1] tests strongly self-gravitating neutron stars moving slowly; the solar system tests weak fields. Neither reaches horizons or cosmology.
- **Dark matter and dark energy:** galaxies and cosmic acceleration need them, or a change to gravity. They are not tests passed here.
- **Cosmological constant:** [2] ignores it; see `cosmological-constant`.
- **Framework:** γ and β describe metric theories only.

## How a theory is tested against it
Take its low-energy limit, say how the limit is defined, and derive:

| Check | Target |
|---|---|
| Newtonian limit | 1/r; see `inverse-square-short-range` |
| γ − 1 (Cassini time delay, 2003) | (2.1 ± 2.3) × 10⁻⁵ [3] |
| β − 1 (planetary fits, adopting Cassini's γ) | (−4.1 ± 7.8) × 10⁻⁵ [3] |
| Orbital decay (2021) | 0.999963 ± 0.000063 [1] |
| Waves, coupling, black holes | `gw-speed`, `graviton-mass`, `equivalence-principle`, `kerr-ringdown` |

- **Pass:** all five parts derived, with numbers inside the errors.
- **Partial:** the equations' form is found but G, the matter coupling or the vacuum is put in by hand.
- **Fail:** a long-range field or correction outside a bound.
- **Not enough:** only a single classical solution, or only linearised gravity about flat space.

## Caveats
- **Kind:** agreement with general relativity is measured. The demand that a theory reproduce it is a requirement, not a theorem.
- **Errors:** [3]'s Table 4 gives limits; I quote its text values. It does not state a confidence level beside them; they are usually read as 1σ (judgment).
- **Equation 48's error** matches the abstract's 95% figure if it is 1σ (judgment).
- **Age:** [3] is from 2014. For β a tighter value exists: β − 1 = (−1.6 ± 1.8) × 10⁻⁵ from MESSENGER ranging, assuming a metric theory, with γ fixed to 1 within Cassini's uncertainty (Genova et al. 2018, Nat. Commun. 9, 289, abstract; found by codinhood, task 4411). For γ, Cassini's value is still the reference.
- **Curvature terms:** [2] quotes |α|, |β| ≲ 10⁷⁴ for the R² terms, so they are almost untested at long distance; its β is not the post-Newtonian β.
