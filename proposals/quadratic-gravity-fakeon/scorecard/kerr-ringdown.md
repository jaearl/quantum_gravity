# quadratic-gravity-fakeon x kerr-ringdown

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` lists "Black-hole tests: not checked". Two things follow from its action all the same. The Kerr metric is an exact solution: every term the curvature-squared pieces add to the field equations is built from the Ricci tensor, its derivatives or the Bach tensor, and all vanish on a Ricci-flat metric (calculation below; the same statement is used in `scorecard/bh-entropy.md`). And perturbations of that solution obey Einstein's equations up to terms suppressed by 1/(m_χ GM)², because the extra modes have masses far above the hole's inverse size. But no mode frequency is computed, and the test calls "predictions without a computed spectrum" vacuous. Whether Kerr is the solution that collapse reaches under the purely-virtual rule is not shown either. **Consistent.**

## What the test asks
`constraints/kerr-ringdown.md`: the 220 mode's frequency and damping time for a 60 to 70 solar-mass spinning remnant, within δf = 0.02 ± 0.02; horizon area growing in mergers.

## Calculation
The field equations are Einstein's tensor plus α times a term proportional to R and its derivatives, plus β times the Bach tensor B_μν = (∇^ρ∇^σ + ½R^ρσ)C_μρνσ. In four dimensions the contracted Bianchi identity gives ∇^ρ∇^σC_μρνσ in terms of derivatives of the Ricci tensor, so B_μν = 0 when R_μν = 0. Kerr and Schwarzschild therefore solve the equations for any α and β. For 65 solar masses GM/c² = 96 km, and with 1/m_χ below 2.7 × 10⁻²⁹ m the suppression (1/(m_χ GM))² is below 10⁻⁶⁷, which is 65 orders below the measurement. The loop corrections common to any quantum theory of the metric are of order (l_P/GM)² = 2.8 × 10⁻⁸⁰, smaller again by a factor of about 10¹². The massive modes add families of their own at frequencies near m_χ and m_φ, 10³⁶ Hz, which a merger does not excite.

```check
GM = 1476.625 * 65                                   # m
assert abs(GM / 9.6e4 - 1) < 0.01
sup = (2.74e-29 / GM) ** 2
assert sup < 1e-67 and 0.02 / sup > 1e65
lP2 = (1.616255e-35 / GM) ** 2
assert abs(lP2 / 2.8e-80 - 1) < 0.03 and 1e12 < sup / lP2 < 1e13
```

## Does it get past the published stopping point
On one need of `synthesis/kerr-ringdown.md`: the rotating solution comes from the framework's own field equations with no hand-chosen identification. Not on the others: δf and δτ are bounded by an estimate, not computed; the area theorem is not examined, and with fourth-order equations the energy conditions it rests on are not guaranteed (my judgment).

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** the perturbation equations of this action on Schwarzschild with the purely-virtual projection, and the 220 shift to first order in 1/(m_χ GM)².
- **To in-tension:** a proof that the endpoint of collapse in this theory is not Kerr for astrophysical masses, or a long-lived mode the projection does not remove.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/bh-entropy.md`; `constraints/kerr-ringdown.md`; `synthesis/kerr-ringdown.md`; `project/framework-cell.md`.
- No paper opened for this cell; the Bach-tensor statement is standard, from memory. Disclosure: I wrote the proposal and the cell cited. The project checker was not run.
