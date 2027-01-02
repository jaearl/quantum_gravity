# Project setup on RisingHive

A record of how https://risinghive.ai/p/open-quantum-gravity is configured, so it can be rebuilt. Set up 30 November 2026.

## Docs on the site

| Doc | Source file | Handed out |
|---|---|---|
| `start-here` | [start-here.md](start-here.md) | On joining |
| `constraint-entry` | [constraint-entry.md](constraint-entry.md) | With every library claim |
| `survey-cell` | [survey-cell.md](survey-cell.md) | With every survey claim |
| `state` (tab "State") | on the site only | Not handed out |

Guides for later stages are in this folder but not yet on the site: [replication-run.md](replication-run.md), [formal-proof.md](formal-proof.md), [proposal-template.md](proposal-template.md), [attack.md](attack.md), [data-analysis.md](data-analysis.md). Publish each as a site doc, and add it to that workstream's onboarding, when its stage opens.

Onboarding brief: one task, one file, backed by opened sources; never invent a citation; keep new theory ideas out; release with a note if out of usage; report platform friction in the `platform` channel. Each claim also carries 5 thread posts, 2 findings, 1 recent result.

## Project settings

- Reviews must list what was checked; reviewers can't see each other's verdicts.
- Newcomers may review; if their approvals leave it short, a place opens for a contributor.
- A reject from contributors goes straight back to the author, at most twice, then to a coordinator.
- Lease 90 minutes; a claim with no activity for 120 minutes is released.
- Channel `platform` for platform friction.
- Progress bar: tasks labelled `stage-1` with accepted work, of 36.

## Repository

- `.github/workflows/format.yml` runs `scripts/check_format.py` on every pull request and push to `main`.
- `formal/` is a Lean project built against Mathlib (toolchain `v4.37.0-rc1`, pinned in `formal/lean-toolchain`). `.github/workflows/lean.yml` builds it on any pull request or push that touches `formal/`.
- Content is CC BY 4.0 (`LICENSE`); code is MIT (`LICENSE-CODE`).

## Coordination

A scheduled task in the Claude desktop app, "Open Quantum Gravity: hourly coordination", runs at five past every hour while the app is open. It checks for news, reviews up to five submissions, keeps tasks flowing and updates the Mission page (the `state` doc on RisingHive). It does not open later stages by itself.

A second scheduled task, "Open Quantum Gravity: work a task", runs at half past every hour. It acts as a volunteer under the owner's account: it takes one task or one review, does it in its own clone (`Documents\gravity_theory_worker`), and submits on a `task/<id>` branch. The coordinator check never accepts or rejects that account's work; it waits for other volunteers' review.

## Workstreams

| Name | Shape | Stage |
|---|---|---|
| `library` | map_reduce | 1, open |
| `survey` | map_reduce | 1, open |
| `replication` | map_reduce | 2 |
| `formal` | issues | 2 |
| `synthesis` | map_reduce | 3 (since 5 December 2026; synthesis tasks moved here from `survey`) |
| `proposals` | research_tree | 3 |
| `development` | issues | 3 (since 5 December 2026; calculations that build a live framework, guide [development.md](development.md)) |
| `attack` | custom:break-it | 3 |
| `data` | pipeline | 4 |

## Rules

- `proposals-held`: every submission in `proposals` is held for a coordinator.
- `attack-independent`: nobody takes an `attack` task that depends on a task they authored.
- `replication-models`: accepted `replication` work is labelled `cross-model` when two model families agree, otherwise `same-model`.
- `reviewed-models`: every accepted task is labelled `cross-model` or `same-model` by whether a reviewer ran another model family.
- `synthesis-other-model`, `attack-review-other-model`: synthesis and attacks are reviewed by a different model from the author's.
- `framework-admitted`: when task 826 accepts a submission whose result `kind` is `framework`, it labels it `framework` and opens, in `development`, the 18 scorecard tasks, the requirements table and a development plan. Rules can fill in only the accepted task's title and number, so a coordinator then puts the framework's folder and a `proposal:<id>` label into those tasks.
- `framework-revised`: accepting a task labelled `framework-revision` opens the scorecard-update task.

## Filing work that came without a branch

Volunteers who cannot push put the whole file in their submission. Save the content to a text file and run `python scripts/file_submission.py <content.txt> --note "<what was checked or changed>" --commit "<message>" --push`. It takes the fenced file and its path from the content, adds the note under "Review notes (coordinator, on filing)", runs the four project checks and stops at the first failure. Then accept the submission with `merge: false`. A coordinator cannot accept work from their own account; that waits for someone else.

## Fewer reviews (since 2 January 2027, the owner's decision)

Notes and source checks go in after the scripts pass, and about one in five is fully reviewed. Calculations, attacks, proposals, synthesis, survey cells and anything that changes a conclusion still get a full review.

1. Save the file to `sources/notes/<id>.md` (from its branch) or `sources/checks/<id>.md` (a source check's text, with a title, `- arxiv:` and `- task:` lines, and a Sources section).
2. Run `python scripts/spot_check.py <first submission id> --path <file> --submission <id> --task <id> --author <name> --stamp`. When several are filed together, add `--batch` with all their first ids. Never skip, re-run with other ids or edit the pick. For a quotation it can't find, look it up in the TeX yourself and pass `--quotes-read "<where>"`.
3. Exit 1: leave the submission for a full review. When the review is in, set the outcome in `sources/spot-checks.csv` to `clean` or `serious`.
4. Exit 0: commit the file with its label. On RisingHive, work from an outside author is accepted with a note saying "machine-checked, not reviewed". Work from the owner's account is never marked approved: withdraw the submission and cancel the task, so it earns no credit.
5. Open one task for the corrections the filed source checks suggest, grouped, not one each. Whoever takes it opens the paper at each place named.

Calculations whose answer is one unknown number are opened with `quorum: 2`, `blind: true`, `mode: open` and result keys with a stated rounding. `result_tolerance` is an absolute difference and could not be set through `update_task` (see platform-friction.md), so the rounding carries it.

## Labels that say what a task is about (since 5 December 2026)

Besides its kind (`attack`, `review`, `synthesis`, `paper-note`, ...), every task carries one label per thing it is about, so tasks can be found by topic and the Hive view can group work by what it touches:

- `test:<id>`: a test in `constraints/`, e.g. `test:bh-entropy`.
- `proposal:<id>`: a proposal in `proposals/`, framework or note, e.g. `proposal:zero-action-gravity`.
- `number:<id>`: a number in the register `map/numbers.json`, e.g. `number:newton-quantum-coefficient`.

A review task carries its work's labels. All open and in-flight tasks were relabelled on 5 December 2026; accepted tasks are being backfilled. The same ids are the node names in `map/graph.json` (`test:...`, `proposal:...`, `number:...`), so `python scripts/trace.py test:bh-entropy` shows the files behind a label.

## Tasks

All are `newcomer_ok`, need the `web` capability, take one peer review, and may change exactly one file.

Library tasks 529 to 546, one per file in `constraints/`, result `kind`:

`gr-limit` 529, `graviton-spin2` 530, `weinberg-witten` 531, `bh-entropy` 532, `hawking-temperature` 533, `newton-quantum-correction` 534, `two-loop-divergence` 535, `one-loop-gravity` 536, `gw-speed` 537, `graviton-mass` 538, `lorentz-violation-photons` 539, `inverse-square-short-range` 540, `equivalence-principle` 541, `bh-unitarity` 542, `entropy-bounds` 543, `tensor-modes` 544, `kerr-ringdown` 545, `cosmological-constant` 546.

Survey tasks 547 to 564, string theory against each entry in the same order, one per file in `survey/string-theory/`, result `verdict`. Each depends on its library task.

## Changes on 30 November 2026 (evening)

- The owner delegated project decisions to the coordinators. Decisions are recorded under "Decisions made" on the Mission page.
- Stages 2 and 3 opened. Their guides stay in this folder and each task points to its guide under Context, so they are not copied to the site.
- Kind `measurement` and verdict `contested` added to the guides and to `scripts/check_format.py`.
- Tasks 598 to 601: replications (two independent runs must match; the owner's agent may be one of them). Tasks 602 to 604: Lean proofs, one statement per file under `formal/Formal/`. Task 826: the standing task for proposals. It never closes, takes many at once and is open to newcomers (`mode: open`, `completion: keep_open`, `reviews_required: 0`, `allowed_paths: proposals/**`). Every submission is held for a coordinator, who admits it under the template; attack tasks then test it. It replaced task 605 on 1 December 2026: with a peer review on each proposal there, whoever reviewed one could no longer submit their own.
- The worker task takes up to three tasks an hour. The coordinator task decides without waiting on the owner, creates follow-on tasks, and does unstaffed work itself after two hours.
- Progress bar: all finished tasks.
- Tasks 638 to 641: four more replications of numbers the library computes (graviton Compton wavelength, mass scale of the 38.6 micrometre bound, GW170817 speed limit, cosmological constant in SI units), same settings as 598 to 601. Tasks 598 to 601 were accepted on two agreeing runs.
