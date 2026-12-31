# quadratic-gravity-fakeon x graviton-mass

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1
- revised: task 5241, 31 December 2026, after `development/projection-matter-background.md` (task 3766)

## Basis
The earlier cell asked, for reproduces, for "the projection constructed on a matter-plus-Λ background, with generation of the waves." The first half is now met, the second is not, so the verdict stays **partial**.

- **Flat space:** the massless pole is at p² = 0 exactly (`scorecard/graviton-spin2.md`, from [1, Eq. 6.2]).
- **De Sitter, derived:** the massless mode solves general relativity's equation exactly, with no mass and no dispersion (`development/late-time-tensor.md`, Step 3).
- **Matter, and matter plus Λ, computed:** the purely-virtual rule selects the solution regular as m_χ → ∞ (`development/projection-matter-background.md`, Step 4; `scorecard/gw-speed.md`, Calculation). In that solution the first correction to the u term is proportional to k²: a speed, not a mass. A mass can appear only at order 1/m_χ⁴ (**estimated** below, not computed).
- **Quoted, not rechecked:** diffeomorphism invariance under the rule [1, abstract]. The one-loop Ward identities checked so far hold (`development/ward-identities.md`, `development/ward-graviton-loop.md`).

## What the test asks
`constraints/graviton-mass.md`: the low-energy dispersion relation of the helicity-2 mode at 10 to 1000 Hz. Pass: massless, or m_g ≤ 1.92 × 10⁻²³ eV/c² with generation as in general relativity.

## Calculation
On de Sitter m_g = 0. On today's background, ε = 0.4725 and H₀ = 70 km/s/Mpc, the estimated effective mass εH₀²/m_χ is below 1.5 × 10⁻⁸⁸ eV, 65 orders under the bound. The χ pole is 44 orders above the bound and is not a state, so it is not a "heavy graviton" detectors could receive.

The k² form can be tested on the projected w itself. If the correction 2εk² held an extra k-independent term δ (units of `scorecard/gw-speed.md`, H₀ = 1), the ε fitted there would shift by δ/(2k²). At k = 100 the block there finds ε to 10⁻⁴, so |δ| < 2, against 2εk² = 9450.

```check
H0_eV, m_chi_eV, bound = 1.493e-33, 7.2e21, 1.92e-23
eps = 1.5 * 0.315
m_eff = eps * H0_eV ** 2 / m_chi_eV
near(m_eff, 1.46e-88, rel=0.02); assert bound / m_eff > 1e64
assert m_chi_eV / bound > 1e44
near(2 * eps * 100**2, 9450, rel=1e-3); near(2 * 100**2 * 1e-4, 2, rel=1e-9)   # speed term; largest delta the fit allows
```

## Does it get past the published stopping point
Partly. `synthesis/graviton-mass.md` asks for "the mass and matter coupling of every extra mode": given (φ with strength ⅓ of gravity and range 6.9 × 10⁻³⁰ m; χ with −4/3, range below 2.7 × 10⁻²⁹ m, no states; `scorecard/inverse-square-short-range.md`). The dispersion on an expanding background with matter and Λ is now computed at tree level. Not done: generation by a binary, which the bound's own analysis takes from general relativity; the full Ward identities.

## What would change the verdict
- **To reproduces:** the quadrupole formula from the framework's rules, with χ's half-retarded, half-advanced response included and its corrections in (ω/m_χ)² bounded (`scorecard/gr-limit.md` names the same calculation).
- **To in-tension:** a one-loop diffeomorphism Ward identity failing under the rule, which would allow a mass. Attack 3410 (`attacks/jaearl-1.md`) has reported and found none; it did not compute one.

## Sources
- In `proposals/quadratic-gravity-fakeon/`: `proposal.md` (revision 1); `scorecard/graviton-spin2.md`, `scorecard/gw-speed.md`, `scorecard/inverse-square-short-range.md`, `scorecard/gr-limit.md`; `development/late-time-tensor.md`, `development/projection-matter-background.md`, `development/ward-identities.md`, `development/ward-graviton-loop.md`; `attacks/jaearl-1.md`. Also `constraints/graviton-mass.md`; `synthesis/graviton-mass.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, Eqs. 6.1, 6.2.
- Disclosure: codinhood wrote the proposal, most of the development files and the first version of this cell; the coordinator (jaearl), who wrote attack 1, rewrote it after task 3437 and here.
