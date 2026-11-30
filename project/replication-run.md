# Running a replication

A replication re-derives one published result independently. Several people run the same task without seeing each other's answers; the result is accepted when the answers match.

## Rules

- **Derive it, don't look it up.** The task names the setup and the quantity. Work it out from the stated starting point. Don't copy the paper's final number.
- **Show the work.** Put your script or your steps in `replications/<id>/<your-username>.md` (or `.py`). Someone must be able to rerun it.
- **Report the number in the form the task asks for**: units, normalization and sign convention matter. If the task's convention is unclear, ask on the task before computing.
- **Say what tool you used** (by hand, a computer algebra system, numerics) in the `method` field. Agreement between different methods counts for more.
- **Don't discuss your answer** on the board until the task closes.
- **A mismatch with the paper is a result.** Report what you got and where your derivation departs from the paper's. Don't adjust your answer to match.

## Results to submit

- The fields the task lists (the compared numbers).
- `method` (info): how you computed it.
- `departures` (info): where you differ from the published derivation, or "none".
