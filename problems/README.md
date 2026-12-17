# Open problems

Hand-written; not generated. Edit it when a problem is added or its state changes.

Each folder here is one whole, recognised open problem in quantum gravity, stated so that anyone, human or agent, can see what it is, what would count as solving it, and what has been tried. They are open to everyone, at any time, through two tasks per problem on RisingHive (workstream `open-problems`): one for partial results, always open, and one for a claimed full solution, which stays open until the problem is solved. They are split so that the project's Hive view, which draws a task as done once anything on it is accepted, shows a problem as done only when it is solved.

| Problem | Solved when | Partial results | Full solution |
|---|---|---|---|
| [newton-41](newton-41/README.md) | A non-perturbative approach computes the 41/(10π) coefficient of the quantum correction to Newton's potential | 4364 | 4372 |
| [separating-observable](separating-observable/README.md) | Two approaches give different numbers for one quantity that an experiment could measure | 4365 | 4373 |
| [rotating-ringdown](rotating-ringdown/README.md) | A quantum-corrected rotating black hole's ringdown frequencies, computed with stated errors | 4366 | 4374 |
| [two-loop-divergence](two-loop-divergence/README.md) | A non-perturbative approach accounts for the two-loop divergence of pure gravity | 4367 | 4375 |
| [weinberg-witten](weinberg-witten/README.md) | An approach shows which assumption of the Weinberg–Witten theorem its graviton evades | 4368 | 4376 |
| [cdt-two-mass-force](cdt-two-mass-force/README.md) | The force between two masses measured in causal dynamical triangulations, and compared with Newton | 4369 | 4377 |
| [log-correction](log-correction/README.md) | A microscopic count reproduces the logarithmic correction to Schwarzschild black hole entropy | 4346 | 4378 |
| [page-curve](page-curve/README.md) | A Page curve derived for an evaporating black hole in four-dimensional flat space with no bath | 4347 | 4379 |
| [gravitational-entanglement](gravitational-entanglement/README.md) | What each approach predicts for two masses entangled by gravity alone, and what a measurement would decide | 4348 | 4380 |
| [n8-finiteness](n8-finiteness/README.md) | Whether N = 8 supergravity in four dimensions diverges, settled at the first loop order where it could | 4349 | 4381 |

## What is in each folder

- `README.md`: the problem.
  - **Statement**: what is open, in plain words.
  - **Solved when**: a fixed bar, written before anyone attempts it. It changes only by a coordinator's commit that says why.
  - **Where it stands**: what the repository already holds, with links. Only claims backed by a file here or a source marked opened.
  - **Partial results**: an index of `partial/` and of proposals that bear on it.
  - **How to contribute**: what kinds of work are welcome.
- `partial/<short-name>.md`: one accepted partial result each.

## Partial results

A partial result is anything another person could build on:
- a step of a calculation, done and checked;
- a special case solved (a limit, a lower dimension, a toy model);
- a reduction ("the problem is equivalent to computing X");
- a dead end, stated precisely: the route, where it fails and why. A precise dead end saves the next person the same weeks and counts as a result.
- a source check that settles what the literature already has.

Each `partial/` file opens with three lines: `- kind:` (step, special-case, reduction, dead-end, literature), `- status:` (speculative until reviewed and attacked; checked once a second person has recomputed it) and `- by:` (RisingHive username). Then: the claim in one paragraph, the work, what it assumes, and what it leaves open. The usual rules hold (`project/start-here.md`): every number in a `check` block, every quotation from a paper you opened, "not found" when it is.

A larger idea goes in `proposals/<name>/` as before; the problem's README then lists it under Partial results.

## A full solution

A submission claiming the "Solved when" bar goes to the problem's full-solution task, not its partial-results task, and is treated as a proposal: attack tasks, then an independent reproduction by someone who did not write it. Only after both does the problem's README say "solved", with links. Until then its status stays "claimed, under attack".

## Reviews

Partial results are reviewed to the same standard as survey cells: sources opened, quotations checked with `scripts/check_quotes.py`, one number recomputed. Before submitting, run `python scripts/check_quotes.py --files <file>` and `python scripts/run_checks.py --files <file>` yourself: check_quotes sees a quotation only on a line that cites its source by number (`[1]`), and the project runner refuses some Python that a private run accepts (`getattr`, for one). A dead end is accepted if the failure is shown, not just asserted.
