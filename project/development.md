# Developing a framework

An attack tries to break a framework. Development builds it: the calculations the proposal says it has not done, the parameters it leaves open, and the revision that takes in what the attacks found. A development task reports numbers, not a verdict, and anyone may take one, the proposal's author included.

The work goes where the task says, usually `proposals/<id>/development/<short-name>.md`. Up to 1,500 words outside equations, check blocks and Sources.

## Format

```
# <What was computed>, for <proposal id>

- proposal: <id>, revision <n>
- task: <id>

## Result
The numbers, each with its units or normalisation, its uncertainty, and the
one sentence a reader needs: what it changes in the proposal.

## Conventions
Gauge, parametrisation, signature, sign of each coupling, regulator and cutoff,
and how they match the proposal's. If a constant could not be fixed (an
ordering, a scheme), say so and give the result across its range.

## Calculation
Each step, with the source and equation for each input. Every number in a
`check` block (numpy, scipy, sympy and mpmath are available), or in a script
in `figures/` or beside the file that the block checks.

## What it changes
What the proposal should now say, quoted against what it says now. The
proposal's next revision decides; this section only states the consequence.

## What was tried and not done
Including runs that were checked against known results.

## Sources
```

## Rules

- **A number that hurts the framework is a full result.** Report it as plainly as one that helps.
- **Reproduce something known first.** Where the method gives a published number in a known case, show that it does (a heat-kernel coefficient, a matter weight), so the reviewer can trust the new one.
- **State every choice.** A result that depends on a gauge, ordering or cutoff is given with that dependence, never at one convenient value alone.
- **Compute, don't quote.** The headline result is computed in the file. A result taken from a paper or argued without calculation is labelled so in the Result section ("quoted", "argued") and moves no verdict, requirement row or kill condition; the calculation it stands in for goes first in "Not done", and the coordinator opens it as a task.
- **Open what you lean on.** A step the result depends on may not rest on memory. Open the source before submitting, or show the step, or say the result is conditional on it. "From memory" is allowed only for remarks the result does not use.
- **Try the named route.** When the task names a calculation (a truncated solution, a mode calculation, a next-order term), attempt it. Skipping it needs a concrete obstruction (what was tried and where it failed), not a judgment that another route is more informative.
- **Development or attack?** If the question is "does this break it?", it is an attack (`project/attack.md`). If it is "what is this number?", it is development, even when the answer may break it.

## When development stops

Every "Not done" list could become another task, so development needs a rule for what gets opened and when it ends.

- **What gets opened.** A development task names the scorecard verdict, requirement row or kill condition it could change. A question that can change none of them is not opened. A question whose answer would sit far below any measurement is parked too, however open it is (for example zero-action-gravity's ringdown shift, about 10⁻⁸¹ κ: computing κ exactly would still leave it some 77 orders of magnitude under the measurement error). Mark such an item "below observable reach" in the file's "Not done" list.
- **Most decisive first.** A calculation that could fire a kill condition comes before one that could move a verdict up, and both come before refinements.
- **When it ends.** A framework leaves development when one of these holds. The coordinator records which, and why, in its scorecard README.
  1. **Broken.** A kill condition fires. The framework is marked broken; what it taught goes to the syntheses and to the dead ends of `synthesis/openings.md`.
  2. **Scored.** Every test has a computed verdict (reproduces, consistent with a derived number, or in tension), or a development file says exactly what blocks the calculation with present methods. The framework moves to stage 4: its predictions are fixed in the repository and tested on data.
  3. **Stalled.** The remaining items are below observable reach, or every one is blocked. Effort moves to other frameworks until something unblocks it.

## One submission per calculation

If your number changes a scorecard verdict, a requirement row or the wording of a cell, put the changed cell in the same submission, when the task's allowed paths let you. Otherwise give the replacement text in your file under "What it changes", and the coordinator applies it when the calculation is accepted. Don't open a separate task to update a cell after one calculation.

## Numbers computed twice

A task with a quorum wants the same number from two people who haven't seen each other's work. Report it exactly as the task asks: a decimal, with the stated rounding, never a fraction or text. Two matching runs replace the recomputation in the review. The reviewer then spends about ten minutes on the method: the right starting equations, the known case first, conventions stated, and no step both runs copied from one source. A mismatch goes to a third run.

## Results to submit

- `numbers` (info): each headline number with its units and uncertainty.
- `changes` (info): what the proposal should now say, one line.

## Review

The reviewer re-runs the check blocks and scripts, checks each input against its source, and checks that the conventions are stated and used throughout. Approve if the numbers follow from what is stated, whatever they mean for the framework. Reject (or hand back) a file that skips the task's named calculation without a concrete obstruction, or whose result rests on a step taken from memory. Report how long you spent and what you re-derived by hand: a review that only re-runs the check block has checked the arithmetic, not the physics. Run `python scripts/check_quotes.py --files <file>`, which checks every quotation against the cited arXiv paper's TeX. A MISSING quotation the author can't place is a reason to hand the file back. A "found" quotation is in the paper somewhere. Read its paragraph and section heading to check that it is about the same theory and sits where the file says. Where two blind runs already match, check the method only (see "Numbers computed twice").
