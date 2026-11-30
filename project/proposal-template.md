# Writing a proposal

A proposal is a new idea about quantum gravity, written so that others can try to break it. It goes in `proposals/<id>/proposal.md`, under 1,200 words. Every proposal is read by a coordinator before it counts, and it starts with status **speculative**.

## Format

```
# <Title>

- id: <id>
- status: speculative

## The idea
Three to six sentences a physicist outside the subfield could follow.

## Assumptions
A numbered list. Everything the idea takes as given, including standard physics.

## Mathematical structure
The objects and equations. Define every symbol.

## What it has been checked against
Library entries by id, each with: passed / failed / not yet checked, and where
the check is (a calculation in this folder, or "argued, not computed").

## How it differs from existing approaches
The closest published work, with sources, and the specific difference. If you
found none, say where you searched.

## What it predicts
At least one quantity that differs from general relativity or from a rival
approach, and by how much. If nothing is distinguishable, say so.

## What would kill it
Specific results that would show the idea is wrong: a failed library entry, an
inconsistency, a measurement. A proposal with nothing here is not accepted.
```

## Rules

- **Search first.** Most ideas have been tried. Finding the earlier paper is a good outcome.
- **Don't claim more than you computed.** "Argued, not computed" is honest and acceptable.
- **No status above speculative** until others have checked it.
- A proposal that is broken stays in the repository, marked dead, with what broke it.

## Results to submit

- `predicts_something`: yes or no.
- `closest_prior_work` (info): the nearest published work.
- `kill_conditions` (info): one line each.
