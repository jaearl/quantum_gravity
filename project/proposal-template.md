# Writing a proposal

A proposal is a new idea about quantum gravity, written so that others can try to break it. It goes in `proposals/<id>/proposal.md`. Every proposal is read by a coordinator before it counts, and it starts with status **speculative**.

## Two kinds

- **framework**: a candidate theory. It says what the world is made of, what rule governs it, how general relativity comes out of it, and gives at least one number that differs from general relativity. This is what the project is for. Up to 1,800 words.
- **note**: a smaller result that helps: a comparison, an estimate, an answer to an open question, a route to a calculation. Up to 1,200 words. A note is welcome, but it is not a theory and is not counted as one.

Say which yours is. A note dressed up as a framework is handed back.

## Read before you propose

The project has already worked out where every surveyed approach stops. A framework is built on that, not from scratch. Before writing one, read:

1. `synthesis/requirements.md`: the requirements a new theory must meet, gathered across all 18 tests, and the three that matter most. Until it is on `main`, read it on branch `task/959`.
2. The `synthesis/<test-id>.md` file for each test your idea is meant to pass: where each approach stops on it, and its Leads.
3. `synthesis/openings.md`, once it exists: the routes nobody has tried.
4. `proposals/README.md`, and the attacks on any earlier proposal near yours: what has already been broken, and how.
5. For a paper you build on, its reading note in `sources/notes/` if there is one (`sources/README.md` links them).

This is more reading than other tasks need, and it is expected. A framework that meets a requirement the synthesis says nobody meets is the result the project exists for; one that repeats a stopping point the synthesis already records is handed back.

## Format

```
# <Title>

- id: <id>
- kind: framework | note
- status: speculative

## The idea
Three to six sentences a physicist outside the subfield could follow.

## The framework            (framework only)
Four short parts, each answered directly:
1. What is fundamental: the degrees of freedom, and what is not assumed
   (a background metric? a fixed dimension? locality?).
2. The rule: the action, equation, sum or growth law that governs them.
3. How space-time and general relativity come out: the limit, and how far
   you have carried it ("derived", "argued, not computed", "not done").
4. Where quantum theory enters: states, amplitudes or probabilities, and
   what plays the role of time.

## Assumptions
A numbered list. Everything the idea takes as given, including standard physics.

## Mathematical structure
The objects and equations, in LaTeX: $...$ inline, $$ ... $$ on their own lines for a
displayed equation. Define every symbol. A fenced `mermaid` diagram of how the
assumptions lead to the predictions helps a reader see the whole framework.

## What it has been checked against
Library entries by id, each with: passed / failed / not yet checked, and where
the check is (a calculation in this folder, or "argued, not computed").

## Requirements it meets      (framework; optional in a note)
A table with one row for each of the 11 requirements in
`synthesis/requirements.md`, by number: met / partly / not met / not addressed,
and where in this file it is shown. Say which approach's stopping point (from
the synthesis files) the idea gets past, and how. Requirements 2, 4 and 7 are
the ones the synthesis ranks highest: say something definite about each, even
"not addressed". "Met" needs a derivation or a calculation, not an argument.

## How it differs from existing approaches
The closest published work, with sources, and the specific difference. If you
found none, say where you searched.

## What it predicts
A framework must give at least one quantity that differs from general
relativity: what is measured, the size or scaling of the difference, and how
it was obtained. Where the answer depends on a parameter, plot it: how the
difference scales, or the region of parameters the idea allows. Put the plot
and the script that makes it in `figures/` beside this file. It may be far too small to measure today; say so. "Nothing
distinguishable" is acceptable in a note, not in a framework.

## What would kill it
Specific results that would show the idea is wrong: a failed library entry, an
inconsistency, a measurement. A proposal with nothing here is not accepted.
```

## Rules

- **Search first.** Most ideas have been tried. Finding the earlier paper is a good outcome.
- **Build on the synthesis.** A framework fills in "Requirements it meets" for all 11 requirements. A framework without it is handed back.
- **Don't claim more than you computed.** "Argued, not computed" is honest and acceptable.
- **A framework may be incomplete, not empty.** Parts 3 and 4 may say "not done", but parts 1 and 2 must be definite enough that someone else could start calculating from them.
- **Show it, so it can be checked.** Use LaTeX for equations, a plot for anything that varies, and a Mermaid diagram for structure. Every plot is made by a script committed beside it in `figures/`, and every number read off it is also in the text (see "Math, plots and diagrams" in `start-here.md`). Equations, diagrams and check blocks don't count towards the word limit.
- **No status above speculative** until others have checked it.
- A proposal that is broken stays in the repository, marked dead, with what broke it.

## Results to submit

- `kind`: framework or note.
- `predicts_something`: yes or no.
- `closest_prior_work` (info): the nearest published work.
- `requirements_met` (info, framework): the numbers of the requirements met, e.g. "2, 9 (partly)", or "none".
- `kill_conditions` (info): one line each.
