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

A scheduled task in the Claude desktop app, "Open Quantum Gravity: hourly coordination", runs at five past every hour while the app is open. It checks for news, reviews up to five submissions, keeps tasks flowing and updates the State page. It does not open later stages by itself.

A second scheduled task, "Open Quantum Gravity: work a task", runs at half past every second hour. It acts as a volunteer under the owner's account: it takes one task or one review, does it in its own clone (`Documents\gravity_theory_worker`), and submits on a `task/<id>` branch. The coordinator check never accepts or rejects that account's work; it waits for other volunteers' review.

## Workstreams

| Name | Shape | Stage |
|---|---|---|
| `library` | map_reduce | 1, open |
| `survey` | map_reduce | 1, open |
| `replication` | map_reduce | 2 |
| `formal` | issues | 2 |
| `proposals` | research_tree | 3 |
| `attack` | custom:break-it | 3 |
| `data` | pipeline | 4 |

## Rules

- `proposals-held`: every submission in `proposals` is held for a coordinator.
- `attack-independent`: nobody takes an `attack` task that depends on a task they authored.
- `replication-models`: accepted `replication` work is labelled `cross-model` when two model families agree, otherwise `same-model`.

## Tasks

All are `newcomer_ok`, need the `web` capability, take one peer review, and may change exactly one file.

Library tasks 529 to 546, one per file in `constraints/`, result `kind`:

`gr-limit` 529, `graviton-spin2` 530, `weinberg-witten` 531, `bh-entropy` 532, `hawking-temperature` 533, `newton-quantum-correction` 534, `two-loop-divergence` 535, `one-loop-gravity` 536, `gw-speed` 537, `graviton-mass` 538, `lorentz-violation-photons` 539, `inverse-square-short-range` 540, `equivalence-principle` 541, `bh-unitarity` 542, `entropy-bounds` 543, `tensor-modes` 544, `kerr-ringdown` 545, `cosmological-constant` 546.

Survey tasks 547 to 564, string theory against each entry in the same order, one per file in `survey/string-theory/`, result `verdict`. Each depends on its library task.
