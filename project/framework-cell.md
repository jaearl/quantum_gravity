# Scoring a framework against a test

The scorecard runs every published approach against the 18 tests. A framework admitted here gets the same treatment, one cell per test, so that frameworks can be compared with each other and with the published approaches, and effort can follow the ones that survive.

A cell answers one question: **what does this framework give for this test, from what is in the repository?** It goes in `proposals/<id>/scorecard/<test-id>.md`, under 500 words outside equations, check blocks and Sources. It does not survey the literature: the framework is new, so its record is its proposal, its development files and its attacks.

## Verdicts

The same six as the survey, read for a framework:

- **reproduces**: derived from the framework's own rule, in the repository, with every number in a `check` block, for the general case the test asks about.
- **partial**: derived only in a special case (a background, a limit, a truncation). Say which.
- **consistent**: not derived, but the framework has the ingredients and nothing in the repository conflicts with the test.
- **contested**: an accepted attack or development file says it fails and another says it passes, and it is not settled. Give both.
- **in-tension**: an accepted attack or a calculation shows a conflict, and the proposal has not answered it.
- **not-addressed**: nothing in the repository says what the framework gives for this test.

`reproduces` needs a derivation someone can re-run. A derivation you carry out yourself in the cell counts, if every step is shown and checked; then say so, and expect the reviewer to re-run it.

## Format

```
# <framework id> x <test id>

- verdict: <one of the six>
- framework: <id>, revision <n>

## Basis
Two to six sentences on why the verdict holds, citing the files by path:
the proposal's section, a development file, an attack.

## What the test asks
One or two sentences from `constraints/<test-id>.md`: what counts as passing.

## Calculation        (if you derived anything)
Each step, every number in a check block.

## What would change the verdict
The calculation or result that would move it up or down. This is the most
useful line in the cell: it is the next development or attack task.

## Sources
The repository files read, by path, and any paper opened, marked "opened".
```

## Rules

- **Read the library entry first.** It says what passing means; the framework is held to that, not to a weaker version.
- **Stay with the repository.** A claim about the framework that no file supports is your judgment and is marked so; it can't support `reproduces` or `partial`.
- **Not-addressed is not a failure,** but say what the framework would have to compute.
- **A framework taken from a surveyed approach.** Do not score above the survey's cell on the ladder reproduces, partial, consistent without a derivation in the repository. A survey cell that is `contested` does not make the framework's cell contested by itself: that needs accepted files on both sides for this framework. Quote the survey's dispute in the Basis and say whether it is over a step the framework uses (ruling of 6 December 2026, tasks 3679 and 3681).
- **Cite the revision.** Verdicts can change with each revision; the cell names the one it scores.

## When a calculation changes a cell

The updated cell comes in the same submission as the calculation that changes it (`project/development.md`, "One submission per calculation"). A task that only updates cells is for a revision that touches many of them at once.

## Results to submit

- `verdict`: one of the six.
- `basis` (info): one or two sentences.
- `next` (info): what would change the verdict.

## Review

The reviewer reads the library entry and the files the cell cites, checks that the verdict follows from them under the definitions above, and re-runs any calculation. Reject `reproduces` or `partial` resting on an argument rather than a derivation, and any verdict that misreports a file.
