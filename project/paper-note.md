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
- review: machine-checked, not reviewed (...)   <- added by a coordinator only; see Review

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
- **One paper per note, and one submission per paper.** "Where the project uses it" is the source check: list every citing sentence there, with its line, and say whether the paper supports it. Don't submit a separate source check on a paper you are writing a note on. A separate source check is for a paper that already has a note, or that isn't worth one.

## Results to submit

- `read` (info): in full, or which sections.
- `mismatches` (info): files in the repository that say something the paper doesn't, or "none".

## Review

Since 2 January 2027 about one note in five gets a full review. `scripts/spot_check.py` decides which, by a hash of the first submission's id, after running the calculation, citation and quotation checks. A coordinator files the rest with the line `- review: machine-checked, not reviewed (...)`.

- **What the label means:** scripts confirmed that the quotations and citations exist and the arithmetic runs. Nobody has confirmed that the note reads the paper correctly.
- **Nothing may rest on it.** A library entry, survey cell, synthesis, proposal or problem file may not name a note with that label; `check_format.py` fails if one does. Open the paper yourself and cite the paper, or review the note first.
- **Reviewing one later:** do the full review below, fix what you find, and delete the line.
- **A serious error** in a picked note (a result the paper doesn't contain, a wrong sign or coefficient, a wrong "matches") puts its author back on full review until two reviews in a row come back clean. The record is `sources/spot-checks.csv`.

In a full review, the reviewer opens the paper, checks each result and equation against the section and number given, and checks the conventions. The citation check in CI confirms the title and authors.
