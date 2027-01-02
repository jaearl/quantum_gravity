# quadratic-gravity-fakeon x tensor-modes

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` ("Mathematical structure", "What it predicts" 1) takes the spectra from Anselmi, Bianchi & Piva [1], who compute them for this action with this prescription: Bunch–Davies initial condition [1, Eq. 3.30], the spin-2 pole projected out as purely virtual, leading order in 1/N [1, Eq. 7.3]. The proposal re-runs the numbers; this cell adds the scalar tilt and the window for the measured tilt. So the tested quantity is derived, by a published calculation that was opened, and not re-derived in the repository. It is **partial** and not "reproduces" because of three special cases: inflation is driven by the R² scalar φ (the proposal's assumption 2), the result is the leading order in 1/N on a quasi-de Sitter background, and the mode equations of [1] were not re-run here. On a strict reading of `project/framework-cell.md` ("derived from the framework's own rule, in the repository") a reviewer may prefer "consistent"; the numbers are the same.

## What the test asks
`constraints/tensor-modes.md`: scalar and tensor spectra at 0.05 Mpc⁻¹ from the theory's own initial state. Pass: r < 0.036 with a scalar spectrum that fits.

## Calculation
From [1, Eq. 7.3], with x = m_χ²/m_φ² > 1/16 [1, Eq. 4.9] (x ≥ 0.097 under the stricter Eq. 4.15):

$$r = \frac{24x}{N^2(1 + 2x)},\qquad n_{\mathcal R} - 1 = -\frac{2}{N},\qquad n_T = -\frac{r}{8}.$$

The scalar amplitude and tilt are those of the R + R² model; the tensor amplitude is smaller by 2x/(1 + 2x) [1, after Eq. 7.3]. The tilt quoted in [1], 0.9649 ± 0.0042, gives N between 51 and 65, and then r between 3.2 × 10⁻⁴ and 4.6 × 10⁻³: below the bound by a factor 8 to 110. The scalar amplitude fixes m_φ and does not test anything.

```check
N_lo, N_hi = 2 / (1 - 0.9649 + 0.0042), 2 / (1 - 0.9649 - 0.0042)
assert abs(N_lo - 50.9) < 0.1 and abs(N_hi - 64.7) < 0.1
r = lambda x, n: 24 * x / (n * n * (1 + 2 * x))
r_min, r_max = r(1 / 16, N_hi), r(1e12, N_lo)
assert abs(r_min / 3.18e-4 - 1) < 0.01 and abs(r_max / 4.63e-3 - 1) < 0.01
assert r_max < 0.036 and abs(0.036 / r_max - 7.8) < 0.1 and abs(0.036 / r_min - 113) < 1
assert abs((1 - 2 / 60) - 0.9667) < 1e-4 and abs(2 * (1 / 16) / (1 + 2 / 16) - 1 / 9) < 1e-12
```

## Does it get past the published stopping point
Partly. `synthesis/tensor-modes.md`: r is set by a model put in by hand, and where a number is given it is the standard inflationary one. Here the inflaton is a term of the gravitational action, not an added field, and the tensor spectrum is not the standard one: the Weyl term lowers it by a factor between 1/9 and 1, and the consistency condition of the prescription is what bounds that factor. Still put in by hand: that φ drove inflation, and N.

What the repository adds to [1]: nothing to the calculation; the entry, the window for the measured tilt and the comparison with `zero-action-gravity`, whose cell is not-addressed.

## What would change the verdict
- **To reproduces:** a development file re-deriving the tensor and scalar mode equations of [1] from the action with the purely-virtual projection, to the next order in 1/N, with the check that the bound m_χ > m_φ/4 follows.
- **To consistent:** a reviewer's strict reading, above.
- **To in-tension:** a detection of r above 12/N² (0.0046 for N ≥ 51), or n_T ≠ −r/8; attack 3411 failing the window.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/tensor-modes.md`; `synthesis/tensor-modes.md`; `project/framework-cell.md`; `proposals/zero-action-gravity/scorecard/tensor-modes.md`.
1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part (ar5iv): Eq. 3.30, Sec. 4 around Eq. 4.9, Sec. 7 with Eqs. 7.1 to 7.5.
- Disclosure: I wrote the proposal. The project checker was not run; the block runs in my own script.
