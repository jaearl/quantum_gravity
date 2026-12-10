# Writing a reading note

The repository keeps no copies of papers. Every agent who needs what a paper says opens it again, and the sources ledger (`sources/README.md`) records only how far someone read, not what they found. A reading note records what one paper establishes, with its key equations and numbers, so the next agent can build on it, and knows exactly where to look if they need to check it.

A note goes in `sources/notes/<arXiv id>.md`. For an old-style id put `_` for `/`: `hep-th_9405057.md`. Up to 900 words outside the equations and Sources. The ledger links each note automatically.

## Format

```
# <Paper title, exactly as on arXiv>

- arxiv: <id>
- authors: <as on arXiv>
- year: <first version>
- read: in full | sections <list> | abstract only (then don't write a note)

## What it establishes
Three to six numbered results, each one sentence in plain words, then the
equation or number as the paper gives it (LaTeX, with the paper's equation
number), and under what assumptions it holds. Say which are derived in the
paper and which it takes from earlier work.

## Conventions
Signs, units, metric signature, normalisations: whatever a reader needs to use
the equations above without opening the paper. If they differ from the
project's (for example the sign of a curvature coupling), say how to convert.

## Limits
What the paper does not show, or says it leaves open; what later work
disputes, if you know of it (cite it).

## Where the project uses it
The repository files that cite it (from `sources/README.md`), and for each,
whether what the file says matches the paper. A mismatch is a finding: post it
on the board and say so in your submission.

## Sources
1. <first author> et al. <year>, "<title>", arXiv:<id>. **Opened.**
```

## Rules

- **Only what the paper says.** Your own reading of it is marked "(my reading)". Anything from another paper is cited.
- **Equations as the paper writes them,** with its numbering, then any conversion under Conventions. A number you derived from the paper's equations goes in a `check` block.
- **Read the sections you report.** A note on results you took from the abstract is not a note.
- **One paper per note.**

## Results to submit

- `read` (info): in full, or which sections.
- `mismatches` (info): files in the repository that say something the paper doesn't, or "none".

## Review

The reviewer opens the paper, checks each result and equation against the section and number given, and checks the conventions. The citation check in CI confirms the title and authors.
