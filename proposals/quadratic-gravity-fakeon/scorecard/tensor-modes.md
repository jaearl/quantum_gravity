# quadratic-gravity-fakeon x tensor-modes

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1
- revised: task 5241, 31 December 2026, after `development/inflation-spectra.md` (task 3770)

## Basis
The earlier cell asked, for reproduces, for "a development file re-deriving the tensor and scalar mode equations of [1] from the action with the purely-virtual projection, to the next order in 1/N, with the check that the bound m_χ > m_φ/4 follows." That is met in part, so the verdict stays **partial**.

| Part of the condition | Status |
|---|---|
| Tensor spectrum, leading order | **Derived** from the projected action: amplitude, n_T and r = −8n_T (`development/inflation-spectra.md`, Steps 2, 3). That action is [1]'s; `development/late-time-tensor.md`, Step 3, confirms its modes on de Sitter |
| Scalar spectrum | In the R² limit, **computed** from the exact mode equations (`problems/separating-observable/partial/rho-beyond-leading-order.md`). That m_χ drops out is **quoted** [1, after Eq. 3.47] |
| m_χ > m_φ/4 | **Derived** below. The stricter 0.312 is reproduced from [1]'s printed Lagrangian (`problems/separating-observable/partial/fakeon-bound-reproduced.md`) |
| Next order in 1/N | **Quoted** [1, Eq. 5.29] for r. For n_T, task 3884 is in review and not used |

## What the test asks
`constraints/tensor-modes.md`: scalar and tensor spectra at 0.05 Mpc⁻¹ from the theory's own initial state. Pass: r < 0.036 with a scalar spectrum that fits.

## Calculation
With ρ = 2m_χ²/(m_φ² + 2m_χ²):

$$r = \frac{12\rho}{N^2}\Big[1+\frac{\delta(\rho)}{N}\Big],\qquad n_{\mathcal R}-1=-\frac2N,\qquad n_T=-\frac r8\ \text{(leading order)}.$$

**The bound.** The purely-virtual mode on de Sitter has squared mass m_χ² − H²/4 + k²/a² [1, Sec. 4, label lV]. It is positive for every k exactly when m_χ > H/2, and H = m_φ/2, so ρ > 1/9.

**The window.** The measured tilt 0.9649 ± 0.0042 gives N = 51 to 65 and r between 3.2 × 10⁻⁴ and 4.6 × 10⁻³, a factor 8 to 110 under the bound. At next order (N = 60), inverting N(ε) numerically where the file expands it gives **1.35 < N²r < 11.86** for 4/3 to 12; the file has 1.35 and 11.87.

```check
from math import log
N_lo, N_hi = 2 / (1 - 0.9649 + 0.0042), 2 / (1 - 0.9649 - 0.0042)
near(N_lo, 50.9, rel=2e-3); near(N_hi, 64.7, rel=2e-3)
r = lambda x, n: 24 * x / (n * n * (1 + 2 * x))                     # x = m_chi^2 / m_phi^2
r_min, r_max = r(1 / 16, N_hi), r(1e12, N_lo)
near(r_min, 3.18e-4, rel=0.01); near(r_max, 4.63e-3, rel=0.01)
near(0.036 / r_max, 7.8, rel=0.02); near(0.036 / r_min, 113, rel=0.01)
x_min = (0.5 / 2) ** 2                                              # m_chi > H/2 with H = m_phi/2
near(2 * x_min / (1 + 2 * x_min), 1 / 9, rel=1e-12)
C = 2 - 0.5772156649 - log(2)
def eps(N):                                                         # N = 1/(2 e) + ln(1/e)/12, solved by bisection
    lo, hi = 1e-4, 0.1
    for _ in range(100):
        e = (lo + hi) / 2
        lo, hi = (e, hi) if 1 / (2 * e) - log(e) / 12 > N else (lo, e)
    return e
e = eps(60); N2r = lambda rho: 3600 * 48 * rho * e * e * (1 + 3 * e * (1 - rho) - 4 * e * C)
near(N2r(1 / 9), 1.348, rel=1e-3); near(N2r(1), 11.863, rel=1e-3)
```

## Does it get past the published stopping point
Partly. `synthesis/tensor-modes.md`: r is set by a model put in by hand, and where a number is given it is the standard one. Here the inflaton is a term of the gravitational action, and the Weyl term lowers r by a factor between 1/9 and 1. Still by hand: that φ drove inflation, and N. The window is not this theory's alone: α-attractors with 1/9 < α < 1 cover the same line (`attacks/jaearl-2.md`, §3).

## What would change the verdict
- **To reproduces:** both spectra to next order derived from the action, not from [1]'s Eq. 5.29. Missing: the 3ε(1 − ρ) term, the scalar sector's independence of m_χ, and n_T at that order.
- **To in-tension:** r above 12/N² (0.0046 for N ≥ 51) or below its lower edge, or n_T ≠ −r/8 beyond the percent-level correction. Attack 3411 (`attacks/jaearl-2.md`) has reported: the window's numbers are right.

## Sources
- In `proposals/quadratic-gravity-fakeon/`: `proposal.md` (revision 1), `development/inflation-spectra.md`, `development/late-time-tensor.md`, `attacks/jaearl-2.md`. Also the two partials named above, by codinhood; `constraints/tensor-modes.md`; `synthesis/tensor-modes.md`.
1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part (TeX source): Sec. 3.1, Sec. 4 to the bound 0.312, and the next-order r of Sec. 5; Eqs. 7.1 to 7.5 through the first version of this cell (ar5iv).
- Disclosure: codinhood wrote the proposal, the development files and the first version of this cell; the coordinator (jaearl), who wrote attack 2, revised it.
