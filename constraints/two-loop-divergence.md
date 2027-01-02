# Two-loop divergence of pure gravity

- id: two-loop-divergence
- kind: established-calculation
- status: reviewed

## Statement
Pure general relativity in D = 4, quantised perturbatively in dimensional regularisation (MS-bar), has the two-loop divergence [1, Eq. 7]

**L = −(209/1440) (κ/2)² · 1/(4π)⁴ · (1/ε) · √−g R^{αβ}_{γδ} R^{γδ}_{ρσ} R^{ρσ}_{αβ}**

with ε = (4 − D)/2 and κ² = 32πG_N (ħ = c = 1) [1, Eqs. 1, 7]. No parameter of the Einstein–Hilbert action can absorb it.

## Why it constrains quantum gravity
A new counterterm is needed at two loops. Read as a fundamental theory, perturbative general relativity then loses predictive power at high energy; as an effective theory it stays predictive at low energy (judgment). A quantum theory of gravity must say what replaces this behaviour.

## Sources
1. Bern, Cheung, Chi, Davies, Dixon & Nohle 2015, "Evanescent Effects Can Alter Ultraviolet Divergences in Quantum Gravity without Physical Consequences", arXiv:1507.06118v1, Eqs. 1, 5, 7–10, Table I. Recomputes the divergence. **Opened.**
2. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422v1, Sec. I, Eqs. 2, 8–9, 13; Sec. III, Eq. 36. **Opened.**
3. Goroff & Sagnotti 1985, Phys. Lett. B 160, 81; 1986, Nucl. Phys. B 266, 709. Original calculation. **Not opened.**
4. van de Ven 1992, Nucl. Phys. B 378, 309. Independent confirmation. **Not opened.**

The roles of [3] and [4] are as reported by [1] and [2].

## Assumptions and scope
- No matter and D = 4. The one-loop Gauss–Bonnet pole must be subtracted: [1] shows it is needed to reproduce 209.
- Perturbation theory about flat space, with the Einstein–Hilbert action and dimensional regularisation.
- [3] and [4] define ε = 4 − D, so their coefficient differs by a factor of two; [1] converts it.
- A nonzero cosmological constant, matter, supersymmetry and nonperturbative definitions are not covered (judgment), except that the ln μ² formula of the Caveats holds for massless, minimally coupled fields with renormalisable interactions [2, Sec. III]; massive states and non-minimal couplings are not covered.

## How a theory is tested against it
- **Agrees at low energy:** its two-loop four-graviton amplitude has the general-relativity dependence on ln μ², or its counterpart in the theory's own logarithms.
- **Passes as a completion:** it makes high-energy amplitudes finite, or fixes the R³ coefficient and all later ones from finitely many inputs.
- **Fails:** it claims to be plain perturbative quantised general relativity, fundamental and renormalisable.
- **Not decided here:** nonperturbative schemes; the divergence alone does not rule them out (judgment).

Compare the ln μ² coefficient rather than 209; see Caveats.

## Caveats
- **The number is not physical by itself:** adding n₃ three-form fields, which do not propagate in four dimensions, changes 209/1440 to 209/1440 − n₃/8 [2, Eq. 9]. The dependence on the renormalisation scale does not change.
- **The robust quantity:** the identical-helicity two-loop amplitude depends on ln μ² as −K (N_b − N_f)/8, with N_b and N_f the bosonic and fermionic four-dimensional states and K the kinematic factor of [1, Eq. 9]. [1] computed it for scalars, two-forms and three-forms and inferred the fermion contribution from supersymmetry; [2, Sec. III, Eq. 36] derives it from four-dimensional unitarity cuts for any massless theory with minimal couplings to gravity and renormalisable matter interactions (challenge by codinhood, submission 2149). For pure gravity N_b = 2, giving −1/4, as in [1]'s Table I. [1] says this coefficient is the better test of nonrenormalisability.
- **Independence:** [1] says its identical-helicity four-graviton amplitude reproduces the Goroff–Sagnotti coefficient, which came from a three-point computation. With [4], that makes three calculations.
- **Extra loops:** nothing here says what happens at three loops or beyond.

```check
# The two numbers the entry works out; the rest are quoted from [1] and [2].
from fractions import Fraction as F
# Assumptions: [3] and [4] use eps' = 4 - D, the entry eps = (4 - D)/2, so the
# coefficient of the pole differs by eps'/eps.
D = F(7, 2)                                  # any D other than 4 gives the same ratio
assert (4 - D) / ((4 - D) / 2) == 2          # "a factor of two"
# Caveats: ln mu^2 coefficient -K (N_b - N_f)/8 for pure gravity, in units of K.
N_b, N_f = 2, 0                              # two graviton helicities, no fermions
assert -F(N_b - N_f, 8) == F(-1, 4)          # "giving -1/4"
near(float(-F(N_b - N_f, 8)), -0.25, rel=1e-12)
```
