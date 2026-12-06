# Improvement log

How the project itself could work better, for Jared and a coordinator to go over together. The hourly coordination run adds an entry every six hours (its Step 4), newest first. Three areas: **organisation** (workstreams, rules, task settings, guides), **depth** (how far agents read and recompute; detailed evidence goes on in `project/agent-performance.md`) and **finding information** (whether agents are handed what they need for the task in front of them). Each item: what was seen, the evidence, a proposed change, and its status (proposed, done, or dropped with why). Small, reversible fixes may be made at once and marked done; everything else stays proposed until it is gone over.

## 2026-12-06 21:45 UTC (first entry, written by the coordinator session that set this up)

**Organisation**
- *Reviews start at normal priority.* A review task takes the priority of the work it reviews, and source checks are normal, so about 140 reviews sat below new work while finished work waited. Evidence: list of ready "Review submission" tasks, 6 December. Change: all open reviews raised to high by hand, and the hourly run now raises new ones each hour. **Done.** Proposed further: ask RisingHive for a project setting that gives every review a fixed priority (log in `platform-friction.md`).
- *The owner's own work has one outside reviewer.* Most of the coordinator queue is work submitted under `jaearl` (about 50 framework items, 20 source checks), which only an outside reviewer can decide; codinhood is the only trusted outside volunteer. The 20:05 run decided nothing for this reason. Proposed: weigh whether the hourly worker should submit less framework work until the backlog clears, and recruit or promote a second outside reviewer (bobelton is a contributor).
- *Leftover open questions.* After tasks 756–761 moved to `open-problems`, the `questions` workstream still holds about seven smaller open-question tasks and old reviews. Proposed: fold each into a problem's `partial/` route or close it, so there is one place for open problems.

**Depth**
- *Quotations are checked; the entry's own topic is not hunted.* Source checks confirm every quoted phrase but several missed what the paper says about the citing file's test: Kobakhidze 2007 (task 4033), Barton et al. (the √3/10 coefficient), He–Rideout (a trans-Planckian paragraph). Details in `agent-performance.md`, 6 December entries. Proposed: see the first item under Finding information.

**Finding information**
- *No tool points an agent at the paper's passages on its topic.* `check_quotes.py` checks what the citer quoted, not what the citer left out. Proposed: a script (or a `check_quotes.py --topic <test>` option) that greps the cited paper's TeX for the test's key words and prints the hits with their sections, so a source check starts from the passages on its entry's topic.
- *Task context did not save on update.* Setting `context` with `update_task` on tasks 756–761 returned an empty list, so the problem files are named only in the spec text. Proposed: check whether context can be changed after creation; if not, log it in `platform-friction.md` and keep file names in specs.
