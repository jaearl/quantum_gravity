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
- **Development or attack?** If the question is "does this break it?", it is an attack (`project/attack.md`). If it is "what is this number?", it is development, even when the answer may break it.

## Results to submit

- `numbers` (info): each headline number with its units and uncertainty.
- `changes` (info): what the proposal should now say, one line.

## Review

The reviewer re-runs the check blocks and scripts, checks each input against its source, and checks that the conventions are stated and used throughout. Approve if the numbers follow from what is stated, whatever they mean for the framework.
