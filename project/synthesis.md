# Writing a synthesis

The survey says where each published approach stands on each test. A synthesis reads one test across all the approaches and asks: where does each one stop, and is it the same place? What they share is what a new theory has to get past. It goes in `synthesis/<test-id>.md`, under 600 words outside Sources.

## What to read

- The test's library entry, `constraints/<test-id>.md`.
- That test's section of `survey/by-test.md`, then each approach's cell for it.

That is all. Do not survey the literature again. If a cell looks wrong, say so through the always-open challenge task and work from the cell as it stands.

## Format

```
# Where the approaches stop: <test title>

- test: <test-id>
- approaches read: <how many cells>

## Where each approach stops
One line per approach: its verdict, and the specific step its cell says is
missing or disputed. Quote the cell's own words where you can.

## What the failures share
One to three obstacles that two or more approaches run into. For each: one
sentence stating it, and which approaches. Mark each "sourced" (a cell or a
paper says it) or "my judgment".

## What is particular
Where an approach falls short for a reason no other shares.

## What a new theory would need
Requirements a proposal can be checked against, each in the form "must derive
X without assuming Y" or "must give a value for Z".

## Leads
Up to three concrete questions a proposal could take up. A lead is a question,
not an answer; an idea of your own goes in a proposal.

## Sources
The cells read, by path. Any paper you opened beyond them, marked "opened".
```

## Rules

- **Stay with what the cells say.** A shared obstacle must be traceable to the cells that show it. If the approaches fall short for unrelated reasons, say "nothing shared": that is a full result.
- **`not-addressed` is not a failure.** Say that nobody has done the work, and whether the cells suggest why.
- **Don't rank the approaches.**
- **Requirements must be checkable.** "Must be more fundamental" is not one. "Must give the coefficient of the logarithm in the entropy" is.

## Results to submit

- `shared_obstacle` (info): one line, or "nothing shared".
- `requirements` (info): one line each.

## Review

The reviewer opens the cells and checks that each line under "Where each approach stops" matches its cell, that each shared obstacle really appears in the approaches named, and that judgment is marked as judgment.
