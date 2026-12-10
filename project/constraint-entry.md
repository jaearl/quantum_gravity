# Writing a library entry

A library entry states one thing any theory of quantum gravity must reproduce or respect. It goes in `constraints/<id>.md`, under 600 words.

## Format

```
# <Title>

- id: <id>
- kind: theorem | established-calculation | observational-bound | measurement | widely-held-expectation
- status: speculative        (coordinators update this as it is checked)

## Statement
One or two sentences, with the formula or number and its units.

## Why it constrains quantum gravity
Two to four sentences.

## Sources
Primary sources: authors, year, title, journal or arXiv number, and the section
or equation where the statement appears. Mark each with the words
`sources/README.md` reads: "**Opened.**", "**Opened** in part." (with the
sections), "Abstract opened.", "Text searched." or "Not opened."

## Assumptions and scope
What the result assumes (dimension, energy range, matter content) and where it
is known not to apply.

## How a theory is tested against it
What would have to be computed or shown, and what counts as passing or failing.

## Caveats
Disputes, model dependence, how settled it is.
```

## Rules

- **Be honest about kind.** Use `widely-held-expectation` for things most physicists expect but nobody has proved or measured. Use `measurement` for a measured value and `observational-bound` for a limit on something not seen.
- **Numbers** need a value, its uncertainty or confidence level, and the year of the measurement. Use the most recent published bound you can find, and say if there may be a newer one.
- **At least one primary source**, opened. For an observational bound, that is the measurement paper, not a review.
- **Don't judge any approach here.** What string theory or loop quantum gravity says about the entry belongs in the Survey.

## Results to submit

- `kind`: one of the five above.
- `sources` (info): the list of sources.
- `caveats` (info): one line.
