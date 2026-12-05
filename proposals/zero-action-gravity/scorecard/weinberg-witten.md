# zero-action-gravity x weinberg-witten

- verdict: consistent
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md`: "`weinberg-witten`: argued, escape (b); the third attack found it holds." The attack, `attacks/codinhood-3.md` (Sec. 4, accepted): "`weinberg-witten` (\"escape (b)\"): holds. The metric is a fundamental variable with diffeomorphism invariance, the total stress tensor vanishes as a constraint, and Marolf's no-go for emergent gravity (arXiv:1409.2509) assumes local kinematics, which a diffeomorphism-invariant rule does not have."

The supporting statements in the proposal: rule 1 makes the metric fundamental ("a Lorentzian metric g with √−g = ω fixed"); rule 4 says "physical states should satisfy T_μν − ¼g_μν T = 0". So the graviton is not a composite of matter fields in a theory with a gauge-invariant conserved stress tensor, which is the situation the theorem excludes, even though all of its dynamics is induced by matter.

This is an escape named and argued, by the proposal and by an accepted attack, with no calculation: no file computes ⟨p′|T_μν|p⟩ for the helicity-2 state or shows how T_μν transforms. Not derived, ingredients present, nothing conflicting: **consistent**.

## What the test asks
`constraints/weinberg-witten.md`: say which of (a) no stress tensor, (b) fundamental gauge invariance under which T_μν is not invariant, (c) emergent space-time, (d) non-relativistic gravitons holds. "Pass: it names one and shows that its T_μν behaves that way." "Not enough: showing that a spin-2 pole appears in some approximation, without addressing T_μν."

## Does it get past the published stopping point
`synthesis/weinberg-witten.md`:

1. **Nobody computes the graviton's T_μν matrix elements.** Not past.
2. **The escape depends on a low-energy graviton the approach has not derived.** Partly past: a massless spin-2 pole is derived about flat space at one loop (see the `graviton-mass` and `graviton-spin2` cells), though only for content meeting the condition, and "a spin-2 pole alone does not count".
3. **Escape (b) is assigned by analogy with general relativity.** Here it is assigned by the framework's own rule, since the metric and its gauge invariance are postulated, not inferred. But the synthesis adds: "If (b): must show the gauge symmetry survives quantisation or the continuum limit, not assume it." The covariance of the cutoff is assumed (assumption 2; kill condition 4).

Two points particular to this framework (my judgment; no file works them out):

- **The gauge group is smaller.** With √−g fixed the invariance is under volume-preserving diffeomorphisms, and the constraint is the tracefree one. The theorem's escape needs T_μν not to be a gauge-invariant local operator; whether the trace part, which is not constrained, reopens the theorem for some component has not been examined. Attack 5 (Sec. 1, citing Percacci) uses the measure on volume-preserving diffeomorphisms, so the group is at least treated consistently in the one-loop count.
- **Induced gravity is the textbook case the theorem is aimed at.** The standard reply is the one the third attack gives. A reader should not take the verdict as more than that reply, accepted.

## What would change the verdict
- **Up to partial:** the Ward identity for volume-preserving diffeomorphisms shown to hold at one loop with the proper-time cutoff.
- **Up to reproduces:** ⟨p′|T_μν|p⟩ computed for the induced graviton, showing explicitly which assumption of the theorem fails.
- **Down to in-tension:** the cutoff, or the fixed volume element, leaving a conserved, Lorentz-covariant, gauge-invariant stress tensor under which the massless spin-2 state carries energy-momentum.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-3.md` (Sec. 4 and the sections after it; the rest by its header), `codinhood-1.md`, `-2.md`, `-4.md` (headers only), `codinhood-5.md` to `-7.md` (in full)
- `constraints/weinberg-witten.md` (Statement and test sections), `synthesis/weinberg-witten.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
