# fixed-point-standard-model x weinberg-witten

- verdict: not-addressed
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/weinberg-witten.md` is `not-addressed`: "I found no published paper that applies the Weinberg–Witten theorem to asymptotic safety, for or against", and "Asymptotic safety would escape the same way (my inference), but I chose `not-addressed` because nobody was found to have said or shown so." `proposals/fixed-point-standard-model/proposal.md` does not mention the theorem and computes no matrix element of a stress tensor. The task says not to score above the survey cell without a derivation in the repository; there is none. **Not addressed.**

## What the framework's rules and inputs change against the survey cell
1. **The escape can be named from the rules, as an inference.** Item 1: "A four-dimensional metric and the Standard Model fields" are fundamental. The graviton is the metric's fluctuation, not a composite of fields with a covariant stress tensor, so the escape would be the entry's (b), fundamental gauge invariance, as in general relativity. This is the survey cell's inference restated for the framework; no file shows it.
2. **What (b) rests on is located.** `synthesis/weinberg-witten.md` asks, for (b), to "show the gauge symmetry survives quantisation or the continuum limit, not assume it". The framework's requirements row 6 is "partly": "Diffeomorphism invariance is kept by the background-field method; computations are Euclidean (assumption 3)". The survey cell adds that the cutoff modifies the symmetry and that the related identities lack a satisfactory solution. So the framework's answer to the theorem is exactly as strong as its row 6.
3. **The fixed point is not an ordinary conformal theory with a graviton.** The survey cell notes that a conformal theory with a gauge-invariant stress tensor and a massless graviton would meet the theorem's assumptions, and that this "is not what is proposed". The framework's rule 2 defines the fixed point for a flow of an action of the metric, so the same remark applies.

No check block: the cell has no numbers.

## What the test asks
`constraints/weinberg-witten.md`: say which of (a) to (d) holds for the massless spin-2 state; "Pass: it names one and shows that its T_{μν} behaves that way."

## Does it get past the published stopping point
No. Against `synthesis/weinberg-witten.md`, "What the failures share":
1. "Nobody computes the graviton's T_{μν} matrix elements." Same position.
2. "The escape depends on a low-energy graviton the approach has not yet derived." Same position: requirements row 2 is "partly", with the cells `gr-limit` and `graviton-spin2` partial in the survey.
3. "Escape (b) is assigned by analogy with general relativity." Same position: item 1 above is that analogy.

## What would change the verdict
- **To consistent:** a development file that states escape (b) for the framework and ties it to a Ward identity of the flow with Standard Model matter.
- **To partial:** that identity checked in a stated truncation.
- **To in-tension:** the regulated flow shown to break the symmetry in a way that leaves a gauge-invariant stress tensor for the graviton.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell of this framework; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/weinberg-witten.md`; `constraints/weinberg-witten.md`; `synthesis/weinberg-witten.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run.
