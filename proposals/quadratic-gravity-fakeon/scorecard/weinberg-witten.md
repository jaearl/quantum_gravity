# quadratic-gravity-fakeon x weinberg-witten

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 1) makes the metric a fundamental field with diffeomorphism invariance. That is the test's escape (b), "fundamental gauge invariance, under which T_μν is not invariant, as in general relativity": the graviton is not built from other fields whose covariant stress tensor it would have to carry. The tensor obtained by varying the whole action with respect to the metric vanishes by the field equations, for this action as for Einstein's, and the graviton's own energy and momentum sit in a quantity that is not gauge invariant. The framework has a massless helicity-2 state in its spectrum (`scorecard/graviton-spin2.md`). That the gauge symmetry survives quantisation with the purely-virtual rule is now checked at one loop in one quantity (`development/ward-identities.md`, task 3452): the absorptive part of the graviton self-energy under the prescription, with arbitrary gauge parameter, is a covariant functional and gauge independent up to a term vanishing on the field equations (Anselmi & Piva, arXiv:1803.07777, Eqs. 4.7 to 4.10, opened there, where φ is a fakeon too; for a physical φ, arXiv:1806.03605, Eqs. 4.7 to 4.11, whose graviton–φ part is gauge independent only at the φ peak); the master equation (Γ, Γ) = 0 collecting the identities is set up for this action [ibid., Eqs. 2.3, 2.4]. All orders is claimed with an argument, not proved. No matrix element ⟨p′|T_μν|p⟩ is computed. **Partial**: the escape's gauge symmetry is shown to survive quantisation in one one-loop quantity.

## What the test asks
`constraints/weinberg-witten.md`: name which of the escapes (a) to (d) holds for the massless spin-2 state, and show that T_μν behaves that way.

## Calculation
The theorem's counting, for reference. Under a rotation by θ about the axis of p′ − p in the frame where p′ = −p, the matrix element between states of helicity h picks up e^{2ihθ}, while the components of a covariant T_μν carry phases e^{imθ} with |m| ≤ 2. For h = 2 the phase is e^{4iθ}, which no component matches, so the matrix element vanishes; a covariant conserved T_μν cannot then give the state its energy. The χ pole would have helicities up to 2 as well but is massive and has no states; φ has h = 0. So the only state the theorem speaks about is the graviton, and (b) is the only escape used.

```check
h = 2
assert 2 * h == 4 and 2 * h > 2                       # the graviton: phase e^{4 i theta}, outside |m| <= 2
assert 2 * 1 <= 2 and 2 * 1 > 1                       # helicity 1: allowed for T, excluded for a covariant current
assert 2 * 0 <= 2                                     # phi: no constraint
```

## Does it get past the published stopping point
On the first two needs of `synthesis/weinberg-witten.md`: the escape is named and a massless helicity-2 state is in the low-energy spectrum, not only a pole in an approximation (given the all-orders unitarity claim for fakeon models in arXiv:1801.00915, Sec. 7; [1] makes it only up to corrections due to the cosmological constant). Not on the third: "If (b): must show the gauge symmetry survives quantisation or the continuum limit, not assume it." [1] does not address that; `development/ward-identities.md` gives what the later papers show.

The repository adds nothing to published work here.

## What would change the verdict
- **To reproduces:** the real part of a one-loop identity with a χ line (`development/ward-identities.md`, Step 3), or the three-graviton identity, under the rule.
- **To in-tension:** attack 3410 finding that the prescription breaks them.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/graviton-spin2.md`; `constraints/weinberg-witten.md`; `synthesis/weinberg-witten.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction, Eqs. 6.1, 6.2.
- `proposals/quadratic-gravity-fakeon/development/ward-identities.md` (task 3452), which opened arXiv:1803.07777.
- Disclosure: I wrote the proposal and the cell cited; the coordinator moved the verdict to partial after task 3452. The project checker was not run.
