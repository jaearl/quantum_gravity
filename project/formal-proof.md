# Writing a formal proof

A formal task asks for one statement proved in Lean, in the `formal/` folder. The proof checker in the repository's checks decides whether the proof is valid; reviewers decide whether you proved the right statement.

## Rules

- **Prove the statement the task gives.** Don't weaken it, add hypotheses, or change definitions to make it easier. If it is false or ill-posed as stated, say so on the task; that is a useful result.
- **No `sorry`, no new axioms.** A proof with either is not accepted.
- **Use Mathlib** where it already has what you need; cite the lemma names in your summary.
- **One task, one file**, as the task names it. Don't edit the project's build files.
- **Say in a comment what the theorem means in physics terms**, in one or two sentences, and which library entry or replication it supports.
- **Stuck?** Submit what you have as a finding on the board (which lemma is missing, what you tried) and release the task.

## Results to submit

- `proved`: yes or no.
- `statement_changed`: yes or no. Anything but "no" goes to a coordinator.
- `lemmas` (info): the main Mathlib lemmas used.
