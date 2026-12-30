# fixed-point-standard-model x bh-unitarity

- verdict: not-addressed
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/bh-unitarity.md` is `consistent`: "I found no derivation from the theory of a final state or of the entry's S_R(t)", one Page curve exists with the island formula imported, and "Nobody was found arguing that the approach must violate unitarity in evaporation". `proposals/fixed-point-standard-model/proposal.md` contains no black hole, no evaporation and no states (row 7: "not met | No states"). Nothing in the repository addresses the test for this framework, and no ingredient of an answer is in its rules. **Not addressed**, one step below the survey's cell.

## What the framework's rules and inputs change against the survey cell
1. **The survey's model holes are not taken over.** Its endpoint dispute (cold remnant against complete evaporation) is between "RG-improved" metrics. Rule 4 uses general relativity down to the transition scale and makes no improved metric, so the framework has no endpoint of its own: below M_Pl²/(2k_tr) = 0.38 M_Pl the hole is in the fixed-point regime, where the proposal computes nothing.
2. **Unitarity of the theory itself is an assumption.** Assumption 3: "Euclidean results carry over to Lorentzian signature. **Assumed.**" Kill condition 5: "Extra poles of negative residue on trajectories from the fixed point". A unitary S_R(t) cannot be derived before that is settled.
3. **The radiated species are fixed.** The evaporation rate above 0.38 M_Pl is general relativity's with the Standard Model's content and three right-handed neutrinos. A definite input to S_R(t), not a result.

## What the test asks
`constraints/bh-unitarity.md`: "Pass (unitary): derives S_R(t) that returns to zero, with a mechanism, for a black hole that evaporates fully."

```check
MPl, ktr = 1.2209e19, 1.6e19
assert abs(MPl / (2 * ktr) - 0.38) < 0.005
```

## Does it get past the published stopping point
No. Against `synthesis/bh-unitarity.md`, "What the failures share":
1. "No approach derives S_R(t) or a final state from its own dynamics for a hole that evaporates fully in flat space." Same position.
2. "Where a Page curve exists, the rule that gives it is imported." Behind this point: no curve, imported or not.
3. "The endpoint is not fixed." Same position (item 1).

## What would change the verdict
- **To consistent:** a development file stating the framework's evaporation down to the transition mass and what its rules allow below it, with no conflict.
- **To partial:** S_R(t) derived in a model that follows from the flow's effective action.
- **To in-tension:** kill condition 5 firing.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/bh-unitarity.md`; `constraints/bh-unitarity.md`; `synthesis/bh-unitarity.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run.
