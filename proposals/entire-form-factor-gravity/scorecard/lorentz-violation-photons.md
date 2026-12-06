# entire-form-factor-gravity x lorentz-violation-photons

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
The photon is the local Maxwell field of the Standard Model (`proposals/entire-form-factor-gravity/proposal.md`, item 1: matter "minimally coupled and local"), so at tree level E = pc with no energy dependence. The gravitational action depends on momenta only through □ (rule 2: "functions of □ between the curvatures"), so it is Lorentz invariant, and the scale M enters as k²/M², never as E/M: there is no term of the form (E/E_QG)ⁿ for any n. **Consistent**: no energy-dependent speed, by the symmetry of the action; the photon's self-energy with a graviton in the loop is not computed in the repository, and that the continuation from Euclidean momenta which defines the loops keeps the amplitudes Lorentz invariant is assumed (the proposal's kill condition 2 concerns the same continuation, for unitarity).

## What the test asks
`constraints/lorentz-violation-photons.md`: the photon dispersion relation at 0.2 to 7 TeV and the delay law; pass with "no energy-dependent speed, or E_QG,n above the limit" (n = 1: 1.0 × 10²⁰ GeV; n = 2: 6.9 × 10¹¹ GeV).

## Calculation
Argument, with one number. A Lorentz-invariant and gauge-invariant self-energy has the form Π_μν = (p²η_μν − p_μp_ν)Π(p²/M²), so the dispersion relation is p²[1 + Π(p²/M²)] = 0 and p² = 0 remains a solution for every Π less singular than 1/p² (which gauge invariance and the absence of a massless charged or tachyonic state ensure; a logarithm from the massless graviton is allowed): no delay at any energy. The form factor changes the value of Π away from p² = 0, which a photon in flight does not probe.

The contrast the entry's limits make interesting: a photon of 7 TeV has E/M = 1.5 × 10¹⁴ if M = 0.047 eV. A framework whose new scale entered as E/M would be excluded by more than thirty orders of magnitude; this one is untouched because the scale multiplies an invariant.

```check
assert abs(7e12 / 0.047 / 1.5e14 - 1) < 0.01
E_QG1 = 1.0e20 * 1e9                      # eV
assert E_QG1 / 0.047 > 1e30
```

## Does it get past the published stopping point
On the first two needs of `synthesis/lorentz-violation-photons.md`, yes in form: the photon is a Maxwell field, and Lorentz invariance is exact and "follows from the fundamental rule" because the rule is written with □. It is assumed in the rule, not derived from something deeper, and the loop statement is an argument. The third and fourth needs (a delay law, a preferred frame) are moot when there is no effect.

## What would change the verdict
- **To partial:** the one-loop photon self-energy with the form-factor graviton computed and shown to be a function of p² alone after the continuation from Euclidean momenta.
- **To in-tension:** the continuation picking a frame, which would induce dimension-4 Lorentz violation in matter.
- **Pending attacks (tasks 3466, 3473, 3475):** 3473 is on the matter-loop note, whose continuation is the same one; the others do not bear on this cell.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/lorentz-violation-photons.md`; `synthesis/lorentz-violation-photons.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1019 with the peer review's remark on Π applied.
