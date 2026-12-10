# quadratic-gravity-fakeon x hawking-temperature

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` lists "Black-hole tests: not checked". What the framework has is the ingredients of Hawking's calculation, unchanged: ordinary quantum fields on a background (rule 4), exact local Lorentz invariance with no cutoff (rule 1), and the Schwarzschild and Kerr metrics as solutions, since Ricci-flat metrics solve the field equations (`scorecard/bh-entropy.md`, Calculation). So for a large hole the standard derivation applies to the Standard Model fields and the graviton, with temperature κ/2π. The framework does not derive this from its own rules for the metric's fluctuations, where the purely-virtual pole enters, and it gives no size of corrections beyond a dimensional one. **Consistent.**

## What the test asks
`constraints/hawking-temperature.md`: emission from a large, slowly evolving hole without assuming the semiclassical answer; T = κ/2π at leading order, greybody factors, and a stated size of corrections that vanish as M grows.

## Calculation
Sizes only. The framework's corrections to the exterior and to propagation near the horizon are controlled by the ratio of the hole's temperature to m_χ. For one solar mass T = 6.2 × 10⁻⁸ K = 5.3 × 10⁻¹² eV, so T/m_χ is below 10⁻³³ and its square, the natural size of a correction from a term quadratic in curvature, below 10⁻⁶⁶. It falls as 1/M², as the test requires. The trans-Planckian step is not avoided: the framework has no cutoff, so modes of arbitrarily short wavelength are present, as in Hawking's original argument, and they pass through the region above m_χ where χ exchange is not suppressed. That this leaves the result unchanged is the usual expectation for a Lorentz-invariant theory (my judgment), not something shown.

```check
kB, T_sun = 8.617333e-5, 6.2e-8                      # eV/K; K
T_eV = kB * T_sun
assert abs(T_eV / 5.3e-12 - 1) < 0.02
m_chi_eV = 7.2e21
assert T_eV / m_chi_eV < 1e-33 and (T_eV / m_chi_eV) ** 2 < 1e-66
ratio = lambda M: (T_eV / M / m_chi_eV) ** 2         # M in solar masses
assert abs(ratio(10.0) / ratio(1.0) - 0.01) < 1e-12  # falls as 1/M^2
```

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md` asks for the temperature derived "without assuming its thermal state or fitting the entropy coefficient", a transmission factor for a specified field and the leading relative correction. The framework inherits the first from Hawking's calculation, not from anything of its own; the transmission factors are general relativity's because the exterior is; the correction is an estimate.

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** the leading correction to the flux computed in this theory: the one-loop stress tensor near the horizon with the graviton's modified propagator, or the greybody factor for gravitons with the Weyl term kept.
- **To in-tension:** a result that the purely-virtual projection changes the vacuum state at the horizon at leading order, so that the flux is not thermal at κ/2π.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/bh-entropy.md`; `constraints/hawking-temperature.md`; `synthesis/hawking-temperature.md`; `project/framework-cell.md`.
- No paper opened for this cell. Disclosure: I wrote the proposal and the cell cited. The project checker was not run.
