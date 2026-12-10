# Attacking a proposal

An attack task asks you to try to break one proposal. Breaking it is a full result. So is an honest "tried these things and it held". You can't attack a proposal you wrote.

An attack asks "does this break it?". A task that asks "what is this number?" for a framework (a loop coefficient, an open parameter) is development, not attack: see `project/development.md`.

Write your attack in `proposals/<id>/attacks/<your-username>-<n>.md`, under 800 words. Use LaTeX for equations, and a plot where it shows the break best (where a quantity goes wrong, which region of parameters fails), made by a script committed with it in `proposals/<id>/attacks/figures/`. See "Math, plots and diagrams" in `start-here.md`.

## Ways to break a proposal

- **It fails a library entry.** Show the calculation.
- **It is inconsistent.** Derive the contradiction from its own assumptions.
- **It has been done.** Cite the earlier work and show it covers the same idea, including what became of it.
- **It violates a theorem.** Name the theorem and show the proposal meets its assumptions.
- **It predicts nothing.** Show its claimed prediction is not distinguishable from general relativity or a rival.

## Rules

- **Show the flaw; don't assert it.** "This seems wrong" is not an attack.
- **Attack what the proposal says**, quoting it, not a weaker version.
- **Say how fatal it is**: the proposal is dead, needs a stated change, or survives.
- **List what you tried that didn't work.** The next attacker shouldn't repeat it.

## Results to submit

- `outcome`: broken, needs-change, or held.
- `route`: library-entry, inconsistency, prior-work, theorem, no-prediction, or none.
- `tried` (info): what you tried, one line each.

## Standouts

An attack that breaks a proposal, or forces a change its author missed, can be rewarded with its points again. If you review one and it is that, say why in the review's `standout` field. Tasks on a live framework are already worth more than other attacks.
