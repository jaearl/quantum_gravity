# A reduction: Carlip's five ways around the theorem, matched to the entry's four hypotheses and to the approaches still marked not-addressed

- kind: reduction
- status: speculative
- by: jaearl

## Claim

Carlip's 2012 review of emergent gravity [1], which no file in this repository cites, has a section on the theorem that says how general relativity itself evades it and lists four ways a model can evade it at short distance. Read against the four hypotheses of `constraints/weinberg-witten.md`, each of the five routes drops one named hypothesis (table below; the matching is mine). This turns the problem's per-approach question into a choice among five routes, and for each of the four approaches the survey marks not-addressed it names the candidate route or routes and the thing that would have to be checked. For the three background-free approaches the candidates are not narrowed to one: which route applies depends on whether general relativity, or only a flat regime with helicity-two states, is recovered. Nothing here shows a route for any approach; the problem's bar asks for that to be done from the approach's own construction.

## The work

**What the review says (from [1]; quotations from its text).**

- Scope: the theorem "applies to composite as well as elementary fields", so taken naively it would rule out general relativity too; the review uses the way general relativity evades it to find its real limits [1, section on the theorem].
- General relativity: one can add a gravitational pseudotensor to get a conserved, Lorentz-covariant current, so non-conservation is not the loophole. The theorem needs a pure spin-two field. Projecting out the helicity zero and one states is Lorentz covariant only up to a gauge transformation; appealing to diffeomorphism invariance works only in a gauge-covariant formulation. The review's summary: "We are caught: the stress-energy pseudotensor is not covariant, while the covariant stress-energy tensor is not conserved." [1, section on the theorem].
- For an emergent model that reproduces general relativity above some length, the same loophole applies above that length; the question is what happens below it. Four possibilities are listed [1, section on the theorem, numbered list]:
  1. broken Lorentz invariance, where "the fundamental degrees of freedom are not Lorentz invariant, evading one condition of the theorem" [1, item 1];
  2. nonlocality, where "gravitons are nonlocal, and do not couple to a local stress-energy tensor" [1, item 2] (the examples given are a fat-graviton model and, arguably, AdS/CFT);
  3. no spin-two fields below that length, in which case "there is no room for the Weinberg-Witten theorem to apply" [1, item 3];
  4. emergent spacetime, where flat space with spin-two excitations is absent at the fundamental level, "though one must check carefully at larger scales" [1, item 4].
- The review's two classes: type I models have degrees of freedom living in a medium, lattice or pre-existing spacetime (its examples include spin systems on a fixed lattice); type II models have space or spacetime itself emergent (its examples include group field theory) [1, section classifying emergent models].

**The routes against the entry's hypotheses (argued, mine).** The entry's hypotheses are: 1, flat space with exact Poincaré invariance and one-particle helicity states; 2, a local conserved T_{μν}; 3, its matrix elements between physical states are Lorentz tensors; 4, the momentum is the integral of T_{0μ}.

| Route in [1] | Hypothesis dropped | What must be shown for an approach |
|---|---|---|
| General relativity's own (gauge invariance against Lorentz covariance) | 3: for the conserved pseudotensor, matrix elements between physical helicity states are tensors only up to a gauge transformation. (For the covariant tensor it is 2 that fails: not conserved.) | That the approach's graviton is a gauge field with the linearised diffeomorphism symmetry at the scale in question. |
| 1. Broken Lorentz invariance | 1 | The scale and size of the violation, and that it persists where the graviton exists. |
| 2. Nonlocality | 2 (no local T_{μν}) | That no local conserved stress tensor exists for the fundamental variables. |
| 3. No spin-two field below a length L | 1 (no one-particle helicity-two states there) or 2 (no nontrivial T_{μν}) | That below L the spectrum has no massless spin-two state, and that above L the first route applies. |
| 4. Emergent spacetime | 1 (no flat space at the fundamental level) | The review's own caveat: the check at larger scales, where an effective flat space does exist. |

**Applied to the survey's row (argued, mine; candidates only).**

- `partial/xu-horava-lattice.md` (same task, under review): a type I model in the review's sense, using route 1. The route's condition is met there because the lattice symmetries keep the violation from flowing away.
- Asymptotic safety (not-addressed): the metric is the fundamental field, so the graviton is not composite and the candidate is general relativity's own route. That is the subject of `proposals/ww-asymptotic-safety/`; what the table adds is the item to show, the gauge symmetry at all scales along the flow.
- Loop quantum gravity, causal dynamical triangulations, causal sets (not-addressed): no background flat space at the fundamental level, so the candidate is route 4, which the review attaches to type II models. By the review's caveat this is not an answer until the larger-scale check is done: where a flat-space limit with gravitons is claimed, the theorem's setting is back and one of the routes has to be shown there. Which one is not fixed by the existence of flat-space helicity-two states alone. Two cases:
  - If the approach recovers general relativity in that regime (the `gr-limit` row), general relativity's own route is the candidate. It is then a thing to test, not a conclusion: derive the gauge transformation that accompanies a Lorentz transformation of the approach's helicity-two states, and its action on the matrix elements of the stress tensor between physical states, and check that hypothesis 3 fails in the way [1] describes.
  - If only an effectively flat regime with a massless helicity-two excitation is shown, without general relativity recovered, routes 1 and 2 stay open as well: a residual violation of Lorentz invariance in that regime (for causal sets this meets the approach's discreteness and its claimed Lorentz invariance together), or the absence of a local conserved stress tensor for the emergent excitation. Each would have to be shown or excluded from the approach's construction. No source opened here does any of this.
- So for the three background-free approaches the note poses a conditional research question and does not reduce the problem to one statement: given a regime with a massless helicity-two excitation on an effectively flat region, which hypothesis fails there? Linearised diffeomorphism invariance is the item to derive if the answer is to be general relativity's route; it is not implied by the helicity-two states. The `gr-limit` and `graviton-spin2` rows ask for the inputs to either case, so this row is unlikely to be settled before them (my judgement).

## What it assumes

- [1] as read from its TeX source (the section on the theorem and the classification section). It is a review by one author; the list of routes is his, citing two earlier discussions that I did not open.
- The four hypotheses as the constraint entry states them. The assignment of routes to hypotheses is my reading; route 3 in particular fits two of them.
- That the three background-free approaches are type II in the review's sense. The review names group field theory, not the three by name.

## What it leaves open

- Any of the items in the table's last column, for any approach.
- Whether route 2 is the right description of string theory's answer (the survey marks string theory consistent on other grounds; not examined here).
- The review's footnote on why the soft-graviton theorem does not conflict with this one (an on-shell statement needing no local stress tensor); its bearing on S-matrix versions of the theorem in the entry's source [3] is not worked out.

## Sources

1. Carlip 2012 (published 2014), "Challenges for Emergent Gravity", arXiv:1207.2504. Review. **Opened** in part (TeX source): the section classifying emergent models, the subsection on the Weinberg–Witten theorem, the closing section's sentences on it.
2. `constraints/weinberg-witten.md` (hypotheses 1–4).
3. `survey/by-test.md`, row `weinberg-witten` (verdicts per approach).
