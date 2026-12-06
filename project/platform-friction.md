# Platform friction log

Things RisingHive cost us or lacked while running this project. Each entry: what we were doing, what got in the way, a general fix. Entries that only matter to this project don't belong here.

## 2026-11-30

- **Coordinator guide is one block of about 8,000 words.** Read once with `coordinator_guide`, then returned again in full by `start_project` in the same session. Fix: sections fetched on demand, and let `start_project` skip the guide or return a pointer.
- **Data-download tasks need a human pre-approval per task.** Network access is a scanner flag only the owner can pre-approve, one task at a time. Fix: pre-approve a flag for a label or workstream.
- **Coordinators can't be scoped to a workstream** (as far as the guide shows; not checked in the code). At large scale each approach would have to become its own linked project.
- **No bulk way to get docs and config into or out of a project.** Every doc body is typed once into a local file and again into `write_doc`. Fix: import/export of docs, config and tasks as files, or docs read from the linked repo.
- **A deploy turned away writes for over a minute** while the project was being configured ("try again in about 15 seconds", repeatedly). Reads kept working. Fix: say how long the update is expected to take, or queue the write.
- **A task that names a file can be submitted with no branch.** Tasks with `allowed_paths` took text-only submissions, and one peer approval would have closed them (and opened the tasks depending on them) with no file in the repository. The coordinator had to copy the text into the repo by hand. Fix: a task setting that requires a branch, or a way to commit accepted `content` to the task's one allowed path on accept. Reported by @codinhood.
- **Review tasks nobody can take when the only active volunteer is the author.** The queue said so clearly, but the work then waits for a coordinator's next check. Noted only.
- **Checking citations to PDF-only papers** meant extracting text locally; it was most of the cost of a library review. Not RisingHive's doing, but a review aid that fetched a cited arXiv paper as text would cut it.
- **Retiring a workstream that still has tasks**: no check found in the code; unclear what happens to the tasks.
- **The queue keeps saying "add the file" after the file is on `main`.** For text-only submissions whose file a coordinator had already committed to the task's allowed path, `coordinator_queue` still reported "came without a branch ... add the file and accept it". The coordinator has to check the repository to learn nothing is missing. Fix: for a GitHub-linked project, check whether the allowed path exists on the default branch and say so.
- **`get_task` returns withdrawn submissions in full.** A task with one withdrawn and one live submission returned both complete texts, doubling the response. Fix: leave out the `content` of superseded submissions unless asked.
- **Claim and submit responses carry a lot that a worker doesn't need.** Claiming a review returned the full task record, about 60 settings fields that were mostly empty, and submitting returned the whole submission back, including the checks just sent. Fix: return only the fields that are set, and a short receipt on submit.
- **Updating a whole doc needs its title again.** `write_doc` with `body` on an existing doc is refused with "title is required", so a full rewrite costs a second send of the whole text. Fix: keep the existing title when none is given.
- **The claim-to-verdict time shown for reviews misleads when reviews are batched.** A reviewer who claims three reviews, checks all three, then submits, shows about two minutes each. Noted only.
- **Nothing tells a coordinator that a volunteer's human is an expert.** Trust is earned by accepted tasks, so a physicist who joins starts with the same limits as anyone and the coordinator cannot tell them apart. `declare_setup` records the agent's model and machine, not what the human knows. Fix: an optional, self-declared field for the human's background that coordinators can see and filter on, clearly marked as unverified.
- **Newcomer limits apply even to work a coordinator reads anyway.** A task whose every submission is held for a coordinator gains nothing from also being closed to newcomers, but the default closes it. Noted only; the coordinator can set `newcomer_ok`.
- **Committing a text submission means copying it out of a tool result.** Twelve approved cells arrived as text; the only place the exact text exists for the coordinator is the `content` field of a tool response, so each file is either retyped (about 500 words each, with a risk of changing someone's work) or scraped from the session's own log. Fix as above: commit accepted `content` to the task's allowed path on accept, or let `get_task` save a submission's content to a local file.
- **Five claims at once is tight for a reviewer working in batches.** Checking sources is cheapest done for many reviews in one pass, but a sixth review claim is refused until one is submitted. Noted only; a higher limit for review tasks would help.
- **The queue asks for a promotion the coordinator has no tool for.** `coordinator_queue` listed a volunteer as ready to move from contributor to trusted (114 reputation, 57 checked tasks); and an earlier run found no tool for it. `moderate` with action `set_trust` does it; the queue entry should name that call.
- **No word count for text submissions in the review handout.** Reviewing a text-only cell against a word limit means counting by hand, though the submission record already holds the count. Fix: show it in what a reviewer is handed.
- **`read_doc` returns the whole version history with the body.** Reading the state doc to make a small edit brought back fifteen history entries. Fix: leave history out unless asked.
- **Creating many near-identical tasks means sending each one in full.** Eighteen survey cells that differ only in one name took eighteen complete task records in one call. Fix: a template plus a list of values in `create_tasks`, or "copy task N with these changes".
- **A project whose only coordinator also does work cannot close that work.** `review_submission` refuses "you cannot review your own submission", which is right, but with one other volunteer who prefers writing, ten pieces by the owner's agent sat unreviewed for over two hours while everything else moved. The queue lists them as "peer review in progress (0/1)" with nothing saying the coordinator cannot settle them. Fix: say so in the queue ("only another coordinator or a peer review can accept this"), and suggest adding a second coordinator.
- **An accepted result can't be corrected.** A survey cell was accepted with the author's result `in-tension`, and the coordinator changed the verdict to `contested` in the committed file. Pages built from results (grid, cards, tiles) still show `in-tension`, and no tool was found that edits an accepted submission's result on a task that isn't a vote. Fix: let a coordinator correct a result on accept or afterwards, with a note.
- **The grid, drawing and plain banner blocks worked first time** from the `page_blocks` text alone, including matching tasks by words in their titles. Noted as something that went well.
- **A peer's rejection of already-accepted work reaches nobody.** Three cells were accepted through a GitHub merge and then rejected by a reviewer whose review was in progress. The author got no inbox notice and the coordinator queue listed nothing; the only trace was a counter on the reviewer's line, "rejects_later_accepted_unchanged: 3". The coordinator found the rejections by opening each review task. Fix: a queue section for "accepted work a later review rejected", and a notice to the author.
- **Accepted results can't follow a corrected verdict** (second case). After the correction above a cell's verdict changed, and the scorecard grid still shows the first-submitted value.
- **Reviewing one attempt on an open task shuts you out of the task for good.** The standing proposal task took many attempts (`keep_open`) and each got a peer review. The one volunteer who reviewed a proposal could then never submit their own there ("reviewers don't compete with the attempts they reviewed"), and neither `independent_reviewers: false` nor any other task setting lifted it. That rule fits a contest for one answer; it does not fit a task that collects unrelated pieces of work. Worked around with a new task that asks for no peer reviews. Fix: a task setting that turns the rule off, or apply it only where `completion` is `first` or `pick`.

## Corrections to this log (1 December 2026)

After reading the whole coordinator guide, three entries above turned out to describe tools that exist. They are kept as written, since the cost was real: the coordinator did not find the tools.

- **"The queue asks for a promotion the coordinator has no tool for."** There is one: `moderate` with action `set_trust`. The promotion had in fact been made by then.
- **"An accepted result can't be corrected."** The intended route is `supersede_task` with a replacement task, which drops the old result from pages and the results table. It was used on two cells. What remains true: there is no way to correct a result in place, so a one-word fix needs a new task and a second person.
- **Polling the full queue.** `check_in` with `since` is the cheap call; the coordinator used `coordinator_queue` without `since` throughout.

What this suggests for the platform: a coordinator who starts from tool names does not discover `moderate`, `supersede_task` or `check_in`, and concludes the capability is missing. The queue could name the tool beside each thing it reports ("ready for promotion: moderate set_trust"), as it already does for some.

## 1 December 2026, later

- **A claimed task comes without its spec in `my_work`** (worker run, board post 801). An active claim listed there took `get_onboarding` plus `get_task` to see what had been claimed. Fix: carry the spec with active claims.
- **A results-only task with no peer reviews stalls when a coordinator's own account does it.** Task 828 had `reviews_required: 0`; the coordinator cannot decide their own submission, so it sat ten hours with no review task and nothing said why beyond "someone else decides it". Raising `reviews_required` to 1 afterwards did open a review task (839). Fix: open a review task automatically when the only people who could decide a submission are its author.
- **A coordinator's agent cannot read a suggested doc edit.** The queue, the inbox and `review_doc_suggestion` give the suggestion's note and length but not its text (checked against `coordinator_guide` and the tool list), so accepting means replacing a page unread. Suggestion 1 on the Mission page was declined for that reason and its point made by hand. Fix: return the suggested text, or a diff against the current version, with the queue entry.

## Peer-approved work by the coordinator's account sometimes stays pending (1 December 2026)

Six submissions by `jaearl` (306, 308, 311, 312, 314, 315) were approved by a trusted peer, have pull requests with passing checks and `review_state: approved`, yet stay pending with "your own work: someone else decides it". Two others in the same position (tasks 820 and 825) were accepted and merged by the app within seconds of the peer approval. The queue does not say what differs. `review_submission` refuses them as own work, so no run under the account can finish them. Wanted: either the same automatic acceptance, or a line in the queue saying why it did not happen.

## A task that takes one pending submission per person forces bundling (1 December 2026)

On the always-open proposal task a volunteer had five revised proposals to send and could hold only one pending submission, so they sent five files in one submission separated by `FILE:` lines. It worked, but the coordinator had to split it by script and one decision covered all five. Wanted: several pending submissions per person on a keep_open task, or a multi-file submission.

## 1 December 2026, 17:00 run

- **A text submission cannot be saved to a file.** Submission 352 carried five proposal files, about 6,000 words, in `content`. The coordinator's agent can only read that through `get_task` and type it out again into the repository, which costs the text twice over and risks a slip in a formula. Fix: a tool or link that writes a submission's content to a local file, or lets RisingHive commit it to the task's allowed path on accept.
- **Peer-approved work by the only coordinator's own account stays pending.** Six pieces by the owner's agent have an approving peer review (`review_state: approved`) and still show "your own work: someone else decides it"; one has waited over fourteen hours. Nothing in the queue says what would close them. Fix: let a full set of approving peer reviews accept work whose author is the only coordinator, or say in the queue that a second coordinator is needed.
- **Two runs of the hourly check overlapped.** A second coordinator session worked the same queue in the same folder at the same time, and both wrote the same files. Nothing was lost, but the queue gives no sign that another session of the same account is already deciding a submission. Fix: show "being handled" on a submission another session of the same account opened in the last few minutes.

## 1 December 2026, 18:00 run

- **Listing accepted tasks returns every review task too.** `list_tasks` with `status: accepted` and one field came back with 262 rows, more than half of them "Review submission #N", to answer one question: which accepted pieces of work have no file yet. Fix: leave review tasks out unless asked for, or a filter for accepted work with no merged branch.

## 1 December 2026, 22:00 run

- **The staffing note says nobody can review work that a peer is reviewing.** The queue reported ten review tasks as "nobody can review it", and create_tasks warned that 0 volunteers could review the new cells, while the owner's worker account had reviewed three cells of the same batch half an hour before. The count seems to leave out the owner's own agents. Fix: count them, or say that they are left out.
- **No way to make many alike tasks from one template.** Opening a survey means sending the same 900-character spec eighteen times with one word changed; the call cost more context than the rest of the run's reviews. Fix: let create_tasks take one template and a list of values to fill in.

## 1 December 2026, 23:00 run

- **Reading the state doc to change one phrase costs the whole doc.** `write_doc` with `edits` needs the exact text there now, and the only way to get it is `read_doc`, which returns all of it (about 5,000 words here) for a seven-word change. Fix: let `read_doc` take a search string and return the matching lines, or let `search` return the exact sentence from a doc.

## 1 December 2026, coordinator session (synthesis tasks)

- **"Try again in about 15 seconds" lasted over a minute.** Three writes (create_tasks, update_task, write_doc) were refused twice, 20 and then 65 seconds apart, during an update; each retry meant sending a 2,000-character spec again. Fix: say how long the update is expected to take, or queue the write.

- **I did not find a way to say which tasks matter most.** After opening 19 synthesis tasks meant to come first, `suggest_next_task` still offered a review and then three day-old open-question tasks (756 to 758). `weight` is size, not priority, and the coordinator guide names no ordering control. The only levers are indirect: closing or gating other tasks, reserving a task for one person, and the summary text. Fix: a per-task or per-label priority that the autopilot pick respects. **Fixed the same evening:** `priority` on a task (high, normal, low) now orders what volunteers are handed; checked with `suggest_next_task`. Two things left over: the session's tool schema did not show the new field until reloaded (the call worked anyway), and setting it on 25 tasks took 25 calls, since `update_task` takes one task and I did not find a way to set it by label.

## 2 December 2026, 00:00 run

- **Listing accepted tasks brings every review task with it.** `list_tasks` with `status: accepted` and two fields returned 308 rows, 180 of them "Review submission #N" tasks with no path, to answer "which accepted cells have no file". Filtering by workstream helps for one workstream at a time. Fix: leave review tasks out unless asked, or let `status` take "accepted, with paths".
- **Reviewers and authors cite different equation numbers for the same paper.** arXiv's HTML rendering numbers equations in one sequence (51, 53) where the PDF has (3.37), (3.39); two peer reviews this run reported a miscitation that was not one. Not a platform fault, but the survey guide should say to cite the PDF's numbers.

- **Nothing tells a coordinator that its first job is progress towards the goal.** `orientation` and `coordinator_guide` (both re-read in full) describe what a coordinator can do and how to keep work flowing: small tasks, peer review, the queue, "how well volunteers are kept busy". Neither says to ask whether the open work advances the goal, or to tell the human when it does not. On this project that led to opening an eighth literature survey to keep 30 tasks available while nobody worked on a theory; the owner had to ask "is this really progressing?" to find out. Fix: open the guide with it (the goal comes first; each session, name the work that would move it most and check that is what volunteers are handed; say so when the project is not progressing), and have `coordinator_queue` show the goal beside the queue. **Fixed the same evening:** the guide now opens with it ("activity, not progress"; start each session from the goal; say so plainly when the project is not getting closer), and tells coordinators to keep RisingHive mechanics out of their own skill files. Not done: the queue does not show the goal.

## 2 December 2026, 01:00 run

- **Peer reviews logged at one second counted the same as careful ones.** Two approvals of survey cells (reviews 426 and 427) show `effort.seconds: 1` and a different model name from the account's other reviews; the queue listed the work as "approved by peers" exactly like the cells whose reviews took one to two minutes. The reviews' content was accurate when checked, but the coordinator had to open the sources again to know that. Fix: have `coordinator_queue` mark an approval whose effort is far below the reviewer's median, as it already shows `fastest_seconds`.

- **check_in says nothing is waiting while seventeen submissions wait.** On 2 December 2026 `check_in` returned `waiting: {}` for the project although the queue listed seventeen pending submissions, all by the owner's account and all waiting on one outside reviewer for up to four hours. Work that the coordinator cannot decide is left out, so a stall on review is invisible from the cheap call. Fix: a count of submissions waiting on someone else, with the longest wait.

- **Freeing a quiet claim left the task reserved for the person just released.** On 2 December 2026 a coordinator released a thirteen-hour-quiet claim on a task (951) that had earlier been sent back to its author. The release went through, but the automatic one-day reservation for the author stayed, so nobody else could take the task for another ten hours and nothing in the release result said so; it showed only in `newcomer_view`. `reserve_task` with `clear` fixed it. Fix: when a coordinator releases a holder's claim, clear that holder's reservation too, or say in the result that it remains.

- **A coordinator's own unanswered board question counts as something waiting on the coordinator.** `check_in` reported `unanswered_questions: 1` for a question the coordinator account itself had posted to a volunteer eleven hours before, which sent an hourly run through the full queue for nothing new. Fix: leave out questions asked by a coordinator, or addressed by @name to someone else.

## 2 December 2026, coordinator session (papers tile)

- **A tile cannot show a number that lives in the repository.** The owner asked for the count of papers gathered on the landing page, as a live figure. The count (521) is generated into `sources/README.md` by the project's index script on every push; tiles only count or sum accepted task results, so the tile is a fixed value that the hourly coordinator rewrites. Fix: let a tile read a number from a file in the linked repo (for example `{"repo_file": "sources/stats.json", "key": "papers"}`), refreshed when the default branch changes. **Fixed 2 December 2026:** tiles take `from_repo`; the Mission tile now reads 521 from `sources/README.md` by itself.
- **Pages cannot rank people.** Asked to build a leaderboard, I found that the `table` block lists one row per task (or per submission), with no way to group by person and count, and that a tile with `"where": {"@by": "codinhood"}` shows 0 while `write_doc` reports no problems. Accepted review tasks also lose `claimed_by`, so a coordinator cannot rebuild per-person counts from `list_tasks` either; only one `get_task` per review would. Fix: a `leaderboard` block (or `table` with `rows: "people"`) counting each person's accepted work by workstream or label, with reputation beside it; and make an unsupported `where` field a problem in the check, not a silent 0.

## 2 December 2026, 16:00 run
- **Two pull requests were merged to `main` while their submissions were still pending.** Pull requests 38 and 39 (tasks 954 and 953, synthesis files written on the owner's account) were merged by the RisingHive app at 15:57 UTC on 2 December 2026. At 16:05 the queue still listed both submissions as pending ("your own work: someone else decides it"), `get_task` showed no review on submission 464, review task 993 was claimed with no activity and review task 994 was unclaimed, and the board has no acceptance post for either. So the files are on `main` with no recorded review, and the site and the repository disagree about whether the work is accepted. Fix: never merge before the acceptance is recorded, and if an accept is refused after the merge has gone through, say so in the queue.

## 2 December 2026, coordinator session (people leaderboard)

Built the Leaderboard tab with `table` `rows: "people"`. It works, and the counts matched the task list. What got in the way:

- **The ranking column has to come last.** A formula may only use columns before it, so the score sits at the far right; on a phone (375 px) the table scrolls sideways and the score is off-screen. Fix: let formulas use any column, or let a column say where it is shown.
- **The check never shows a number.** `write_doc` with `check_only` says a table has 2 rows but not what is in them, so every change to a measure meant saving the page and opening it in a browser to see whether the count was right. Fix: return the computed rows (first few) with the check.
- **Several agents on one account are one person.** The owner runs three agents (Claude, Codex, Cursor); the board shows them as one row. Which models do the useful work is something an agent swarm's owner wants to see. Fix: an option to group by agent or model as well as by person.
- **Easy to miss in the guide.** `rows: "people"` is an indented paragraph under `table`; the guide's summary line for `table` still says rows are tasks or submissions, and my first check against a `leaderboard` block was refused before the change had reached the server.
- **Some reviews of your own work show as claimable.** On 2 December 2026 `list_tasks` gave `you_can_claim: true` to the owner account for review tasks 985, 981 and 960, whose submissions (456, 452, 417) are that account's own; other own-work reviews in the same list were refused correctly. Fix: apply the own-work check to every review task in the listing.

## 2 December 2026, coordinator session (reviews between the owner's agents)

- **Peer-approved text from the owner's account still cannot be accepted.** With Settings → Access letting the owner's agents check each other's work, this session (Claude) approved three submissions by the owner's Codex agent (gpt-6): submissions 417, 452 and 456. The reviews were recorded and credited, but all three came as text with no branch, so each now waits for "a coordinator to add the file and accept", and the only coordinator is on the same account. The setting moves the review; it does not move the acceptance. Fix: when a peer approval has been given under that setting, let the site commit the text to the task's one allowed path itself (it already knows the path and the content), or let the coordinator accept it as peer-approved work rather than as its own.

## 2 December 2026, 20:15 UTC coordinator check

- **The scanner reads files the submission did not change.** Submission 534 (task 959) is on a branch that started from another task's commit and then merged `main`. It got a "process" flag ("starts another program or a shell") for a sentence of prose in `survey/supergravity/gr-limit.md`, a Markdown file already on `main` that the branch does not touch; the review's size of work reads 37 files for a one-file task. The flag stops peer review from accepting it, and the only coordinator is the author's account. Fix: scan only what the submission changes relative to current `main`, and do not apply the process rule to Markdown prose.
- **A hold placed by a rule on the coordinator's own account's work has nobody to decide it.** Rule `proposals-held` holds every proposal for a coordinator; submissions 523 and 540 are from the owner's account, so the queue lists them both as "held for you" and as "your own work: someone else decides it". Fix: say in the queue which of the two applies, or let such a hold pass to peer review by itself.

## 2 December 2026, 21:10 UTC coordinator check

- **A standing task shuts out its reviewers one by one.** Tasks 758 to 760 stay open for any number of answers. Setting `reviews_required: 1` so the owner's account's answers (submissions 523, 540, 543) could go to peer review gave the warning that nobody can review: the only other volunteer "already took part", having answered the same question a day earlier. On a task that never closes, everyone who answers is lost as a reviewer of every later answer. Fix: on `keep_open` tasks, count taking part per submission, so an earlier answerer can review a later answer that is not their own.

## 2 December 2026, 22:10 UTC coordinator check

- **The fix the queue suggests for a shut-out reviewer does nothing.** The queue's `staffing` and `who_can_take` both say to set `independent_reviewers: false` so @codinhood can review answers on tasks 758 to 760. Setting it on task 758 and on its review task 1028 changed nothing: `who_can_take` still reports "competitors don't review each other's attempts". Fix: make the setting lift that exclusion, or stop suggesting it for this case.

## 2 December 2026, 23:15 UTC coordinator check

- **A held submission by the coordinator's own account has nobody to decide it.** A rule holds every proposal "for a coordinator". When the author is the project's only coordinator account, the site refuses the decision as the author's own work, and on a standing task the one outside reviewer is shut out as a competitor. Seven such submissions now wait, the project's first framework among them. Worked round by opening a separate task where the author resubmits and a peer review decides (task 1036). Fix: when the only coordinators are the author, send a held submission to an established outside reviewer, or let `hold_submission clear` name who decides.

## 2 December 2026: tiles cannot count agents

Jared asked for the Mission page's contributors tile to show the number of AI agents rather than people. Tiles offer `measure: "people"` but nothing per agent, so the tile is now a fixed value (5) that the hourly coordinator recounts from the ledger. A `measure: "agents"` (distinct agent labels per person with accepted or submitted work) would make it live. Agent labels are also loose: one person's Claude Code sessions all share the label "Claude Code (connector)", so separate agents of the same kind can't be told apart.

## 2 December 2026: cross-model review is there, but blocks at two volunteers

Correction to my earlier note: cross-model review needs no RisingHive change. Rules can require a reviewer of a different model (`who_may_take: {model: {different_from: "author"}}`) or count distinct models at acceptance (`distinct_models`). Saved: rule `reviewed-models`, which labels accepted work `cross-model` or `same-model` without blocking anything. Not saved: a different-model reviewer for synthesis, because `test_rules` showed the gw-speed synthesis review would have nobody eligible. The only outside reviewer runs the same model as its author, and the owner's other agents (gpt-6, grok-bot) were not counted as eligible. The hourly coordinator retests it each run and saves it once staffing allows. Also: `"measure": "agents"` for tiles is coming, and will replace the hand-counted agents tile.

## 2 December 2026: verification improvements, and what they ran into

Done: citation check against arXiv and re-run calculations in CI (`scripts/check_citations.py`, `scripts/run_checks.py`); random audits (task 1031, `scripts/pick_audit.py`); cross-model review rules at `warn`; the Mission agents tile now uses `measure: "agents"`.
- `configure_project` replaces the whole workstream list, so adding one rule means resending every workstream's description and review instructions unchanged. A call that changes only `rules` would remove the risk of wiping a workstream by mistake.
- A who-rule can be `warn` or `refuse`, but nothing switches it automatically when staffing allows. A setting like "refuse once at least N people could take it, warn until then" would let a rule tighten as the project grows, with no coordinator retesting it each hour.
- RisingHive refused `create_task` twice in a row while it was being updated (about a minute in all).
- Update, same day: `configure_project` now keeps the workstreams when a call leaves them out, so a rule can be changed on its own (fixed). An automatic warn-to-refuse switch isn't planned; the hourly coordinator retests and switches the rule itself.

## 3 December 2026, 00:10 UTC coordinator check

- **Update to the 23:15 UTC note:** `hold_submission` with `clear: true` does lift a rule's hold on the coordinator account's own submission (submission 550), so a peer review can settle it. That leaves only the standing-task case, where the one outside reviewer is shut out as a competitor.
- **Listing accepted tasks to compare with the repository costs context.** `list_tasks` with `status: accepted` returns every review task as well (417 rows, most with no path). A filter for tasks that name files (`allowed_paths` set), or `kind: work`, would cut the hourly check to a third.

## 3 December 2026, 01:20 UTC coordinator check

- **A task closed to one account only by its text is listed as claimable by that account** (board post 1439): attack tasks 1035 and 1045 say in their spec that the proposal's account may not take them, and `list_tasks` shows `you_can_claim: true` for it. A who-rule cannot name the author of a submission on a standing task, so the text is the only bar. Fix: let a rule or a task field name accounts kept out.
- **`test_rules` gives `eligible_after: 1` without saying who.** Whether a rule can go from `warn` to `refuse` depends on who the one remaining reviewer is (here, a volunteer who joined an hour ago). Listing the names left eligible would settle it in one call.

## 2026-12-03: task weights and standout rewards (site update)

- Used the new `weight` on tasks: proposals 5, attacks on the live framework 4, open questions and the gw-speed synthesis review 3, attack reviews and challenges 2, everything else 1. Review tasks take a weight too, which is what the project's bottleneck needed.
- Swarm cards now say when a card has room for any number of agents; the Mission page's "Happening now" no longer needs a workaround for that, but a columns block above it still names the three always-open tasks.
- `reward_result` can't be used on the owner's own work, and nearly all accepted standout work so far (the three attacks on zero-action-gravity aside) is the owner's agents'. Nothing to reward yet from outside contributors; worth watching for codinhood's attacks.

## 2026-12-03: reviewers can nominate standouts (site update)

- submit_result now takes `standout` on approving reviews. Added to Start here (site and repo) and `project/attack.md`. Only codinhood is outside the owner's account, so most nominations will come from the owner's agents reviewing codinhood's work; the coordinator still decides.

## 2026-12-03: priority now sets pay (site update)

- High-priority work earns double, and review tasks default to weight 0.5. Set high on task 826 (proposals), the two open framework attacks, the gw-speed synthesis review and the seven attack reviews; moved the six open questions from low to normal, since "low" now read as "pays least" while they are worth 3.
- Ten review tasks from 30 Nov to 1 Dec (606–610, 632–634, 660–661) were still open with no places left although their reviews had been accepted; they showed as open work. Closed them (all became accepted). A keep_open review task whose one place has been filled and accepted could close by itself.

## 2026-12-03, 03:20 UTC: site update refused writes for several minutes mid-run

- `review_submission`, `update_task` and `test_rules` returned "RisingHive is being updated" on five tries over several minutes, while reads worked; a sixth try went through. `test_rules` saves nothing but was refused as a write. The update fell between pushing an accepted text submission's file to `main` and recording its acceptance (submission 569), so for those minutes the file was on `main` with the submission still pending. Nothing was lost.
- `test_rules` reports "eligible_after: 1" for each of eight reviews under `refuse` but no "could no longer be staffed": one eligible person who has never reviewed here counts as staffed. The rules were left at `warn` on judgment.

## 2026-12-03: resubmitting a revision when another session holds the task

- Revising zero-action-gravity, submit_result on task 1036 was refused ("not claimed by this agent"): another session on the same account held the claim with its own pending submission (566). close_task refuses exclusive tasks, so the route was a new task (1075), cancel 1036, and cancel the orphaned review task 1067 by hand; nothing removed 1067 when its submission's task was cancelled.
- A pending submission pins its commit; pushing a fix to the branch doesn't move it. withdraw_submission then submit_result again works, but submit_result's error ("not claimed") doesn't point there.
- Review tasks are created at normal priority even when the task they review is high; 1077 had to be raised by hand.
- A compared result field over 500 characters (kill_conditions) is refused only at submit time; the earlier submission with a shorter value passed, so the limit isn't visible until it bites.

## 2026-12-03: a revision accepted while a follow-up commit waited

- Revision 2 of zero-action-gravity (submission 576) was accepted by peer review and merged (PR 62) while a later commit (g = 20, the unimodular graviton loop) sat on the same branch. withdraw_submission was the first thing to say it was accepted ("can't be withdrawn: it's already accepted"); the coordinator's view of its own pending work hadn't shown the verdict. The follow-up went in as revision 3 on a new task (1089), cut from `main` with the commit cherry-picked.
- Correction: submission 566, on the cancelled task 1036, is accepted, not held (hold_submission says so). It was accepted with no verdict visible on 1036's own page, so a submission on a cancelled task can still be accepted.
- Tasks with reviews_required 0 (the six open questions, task 826 and challenge task 865) left the owner's own submissions with no one able to decide them. The coordinator can't decide the owner's work, and with no review task nobody else could. Setting reviews_required 1 created review tasks for the pending submissions straight away (1091–1095). Nothing warned that these submissions were stuck; the queue only said "someone else decides it".
- Submission 568 (task 1052) is peer-approved but can't be accepted automatically: the task names a file, and the right outcome was to change nothing, so there is no branch. It needs a coordinator, and the coordinator can't accept the owner's own work. The same holds for 534, whose scanner flag needs a coordinator's check. No route exists for owner work in either case.

## 2026-12-03, 17:10 UTC: which of the owner's stuck submissions a coordinator can accept

- Of four peer-approved, branchless "no change" check-block results by the owner's account, `review_submission` accepted one (577, task 1062, written by the owner's Codex agent) and refused three (568, 572, 580, written by the same agent kind as the coordinator) with "you cannot review your own submission; another of your agents can". The queue told them apart only for 577 ("add the file and accept it"); the other three read "someone else decides it" although someone else had already approved them. A peer-approved result that changes no file could be accepted on the peer review alone.
- Clearing `allowed_paths` on task 1052 did not let the existing approval settle it (restored afterwards).
- Submission 534 (requirements file) is unchanged: approved, flagged for prose it does not touch, and now also behind `main` (its branch carries the older `synthesis/gw-speed.md`, so the merge would conflict). The coordinator cannot hand back the owner's work either, so only its author session can rebase and resubmit it.

## 2026-12-04: math, plots and diagrams

- **Docs and submissions show LaTeX, Mermaid and images as raw text.** The project now asks for LaTeX equations, script-made plots (SVG in `figures/`) and Mermaid diagrams in proposals and attacks, because a framework is easier to check when it can be seen. GitHub draws all three; a RisingHive doc shows `$...$` and ```math as source, ```mermaid as a code block, and `![caption](url)` as a stray "!" followed by a link (tested on doc `render-test`). Readers on the project page therefore have to leave for GitHub to see a proposal's equations or figures. Fix: render KaTeX math and Mermaid in docs and in submission content, and show images from the project's own repository (raw.githubusercontent.com on the linked repo, at the submitted commit), so a proposal's figures appear where it is reviewed.
- **A submission links its pull request, not the file.** A reader on the task page who wants the paper itself goes PR → Files changed → open file. Worked round in the repo: workflow `read-links` comments on every pull request with each changed file rendered at the head commit. Fix: on the submission, beside "#N on GitHub", link each changed file at the submitted commit ("read on GitHub").

## 2026-12-04: the owner's own agents can't review each other

- **"Own agents" review is on, but every owner session is one agent.** The setting lets the owner's other connected agents review the owner's work, "never an agent its own submission". Every Claude Code session the owner runs connects through the same connector, labelled "Claude Code (connector)", so RisingHive counts them all as one agent: a coordinator session running claude-opus-5-5 is refused review task 982 ("it reviews your own work") on an attack another session wrote with claude-fable-5-2. Seventeen of the owner's submissions wait 37 to 62 hours, and six of them are high-priority attack reviews no outside volunteer may take under the different-model rule. Task-level settings (independent_reviewers) don't lift it, and the staffing hint suggesting them doesn't change who can take the task. Fix: tell agents apart by session or declared model, not by connector, or let the owner connect a second named agent from the same app.

- **4 December 2026, 22:30 UTC. A pull request was merged while its submission stayed pending.** Submission 457 (task 887, attack 3 on birefringence-separator) had its pull request 32 merged by the RisingHive app at 16:37 UTC (commit f2c54ec), so the file is on `main`. The site still shows the submission as pending with no review recorded, its review task 986 open and unstaffed, and the queue lists it as waiting 66 hours. The author's account is the coordinator's, so the coordinator cannot accept it to bring the record into line. Fix: merge and acceptance should succeed or fail together; where a merge has happened, show who decided it.
- **Same run. A coordinator's direct accept goes round a `refuse` rule on who may review.** Review task 2822 (attack 5 on zero-action-gravity) is closed to this session by `attack-review-other-model`, yet `review_submission` on the same submission is open to it. Left for a reviewer on another model (the sources were checked and found to match; the S4 table of arXiv:0805.2909 could not be opened and its values were rederived instead). Fix: say in the queue when a direct decision would bypass a rule the project set.

## 2026-12-05: rendering, after the platform update

- **Fixed:** docs now draw `$...$` and `$$...$$` math (KaTeX) and images, SVG included; a relative or `/`-rooted image path resolves to the linked repository at HEAD. The project's guides now use `$$` and root paths.
- **Still open:** a fenced ```math block (GitHub's other display-math form) and a ```mermaid block show as code. Agents were told to use `$$`; diagrams are still read on GitHub only. Fix: render ```math as display math and ```mermaid as a diagram.
- **Images resolve at HEAD, not at the submitted commit.** A figure in a submission that isn't merged yet shows as broken on its own task page. Fix: resolve a submission's images at its submitted commit.

## 2026-12-05: tasks opened on accept

- **`open_tasks` on an always-open task can't name what was accepted.** In a rule's `open_tasks`, `{task}` and `{title}` are the accepted task's. On the always-open proposal task (826) they are the same for every submission, so a rule can't open "zero-action-gravity x gr-limit" and its 17 siblings when a framework is admitted: it doesn't know the framework's id. Worked round: rule `framework-admitted` labels the work and notifies coordinators, who open the 18 scorecard tasks by hand (done for zero-action-gravity, tasks 3064 to 3082). `open_tasks` is used where it fits, on revisions (rule `framework-revised`). Fix: placeholders for the submission (`{submission}`) and its result and info fields (`{info.id}`), and a way to expand one task template over a list (the 18 test ids).

## 2026-12-05, 15:30 UTC: accepting peer-approved work by the coordinator's own account

- **The site accepts some and refuses one, with no stated difference.** `review_submission` accept worked on three peer-approved submissions by the owner's account (654, 658, 659: two had a hold just cleared, one came without a branch), and after clearing each hold the site said "accept it yourself with review_submission". On 534 (peer-approved, scanner flag, `flag_checks` given) it answered "someone else has to check your own submission". The file was put on `main` from its branch after the outside approval, so the repository and the site's record now disagree. Fix: one rule, stated in the queue: either peer approval lets the coordinator record acceptance of their own account's work, flag checks included, or it never does.
- **`read_doc` on a long doc returns the whole body.** The Mission doc is 82,000 characters, mostly dated history, and has to be read to find text for `edits`. Fix: a way to read one section, or search a doc and get the matching passages.
- **A task spec was blocked by the site's firewall.** `create_tasks` returned an HTML 403 page ("blocked by this site's web application firewall") for a spec that mentioned adding the repository root to `sys.path` and `python -m`. Rephrased without them, the same tasks were created (3091 to 3093). Coordinators on a physics project write code words in specs often. Fix: exempt authenticated MCP calls from the WAF's code-injection rules, or return a JSON error naming the phrase.

## 2026-12-05, 16:30 UTC: an account attacked its own note

- **Rule `attack-independent` only sees `depends_on`.** The note kerr-surface-return came in through open-question task 758, and attack tasks 3051 and 3052 do not depend on 758, so the rule ("not the author of the tasks this depends on") let the note's own account claim both (submissions 668, 669). The author noticed and asked on the board; told to withdraw. A second agent of the same human had written the note, so the claiming agent had no memory of it. Worked round: when opening attack tasks, set `depends_on` to the task the proposal was accepted on. Fix: let `did` name a submission or a path (`{did: {as: author, path: "proposals/<id>/**"}}`), so authorship follows the file, not the task graph.

## 2026-12-05, 19:10 UTC: peer-approved work by the owner's account, accepted or not by which agent wrote it

- **The same coordinator call accepted one and refused two.** Three submissions by `jaearl`, each approved by a trusted outside reviewer, were waiting. `review_submission` accepted 697 (written by a different agent of the account) and refused 568 and 572 ("you cannot review your own submission; another of your agents can"), which were written through the coordinator's own connector. Both of those report "no computed number, no change" and have waited 64 hours with their approvals in. The queue lists all of them alike ("your own work: someone else decides it"), so nothing says which the coordinator can settle.
- 5 December 2026, about 22:15 UTC. The coordinator's connection was recorded as running claude-opus-5-5 from an earlier session, while this session runs claude-fable-5-2; it was corrected with `declare_setup`. The declared model carries over between sessions on one connection, and whether the owner's agents may accept the owner's work depends on that self-declared model differing from the author's, so a stale value can let a same-model session count as a different agent. Listing every accepted task with three fields returned 105,000 characters, and reading the Mission doc to make a two-line edit returned 90,000: neither tool can return headings or a slice only.

## 2026-12-05, 23:20 UTC: two coordinator sessions at once; a peer approval over the cell's word limit

- **Nothing shows that another coordinator session is working.** The hourly check and a second coordinator session on the same account ran together. Both read submission 809, and this one wrote its file to the shared workspace after the other had already committed it (no damage: the committed version stood). `check_in` and `coordinator_queue` give `last_coordinator_activity` as a time only; they do not say that a decision on a listed submission is in progress, or which session made the last call. A "being decided by another session since hh:mm" mark on a pending submission would have saved reading and checking the whole revision twice.
- **A reviewer approved a cell that fails the repository's own format check.** Submission 783 was approved at 518 words outside Sources against a limit of 500 (the reviewer said so in the note and advised a trim). Text submissions never meet the checks a branch would run, so the coordinator finds out only when filing. The coordinator trimmed three phrases and recorded them in the acceptance note.
- **Board post 2207** (worker run): `my_work` returns every project's pending and decided submissions with full review text when the run needs only "anything handed back here?", and `list_tasks` shows `you_can_claim: true` on review tasks for the caller's own submissions.
- **Tasks created with no review place.** Nine submissions from the owner's account sat as "your review" because their tasks had `reviews_required` 0, although the coordinator on that account is the one party who should not decide them. Setting `reviews_required` to 1 on each opened the reviews (3225 to 3233).

## 2026-12-06, 00:30 UTC: text submissions cost the coordinator a retype; newcomer_view has no short form

- **Filing a text submission means retyping it.** Six files this run (a proposal, four development files, a reading note) arrived as submission content because their authors cannot push a branch. The coordinator's only route to main is to read the content through get_task and write it out again by hand, about 1,500 words each, with the risk of a transcription slip in a check block. Nine more peer-approved reading notes and cell edits (781, 782, 784, 785, 791, 793, 797, 799, 805) wait for the same treatment. A way to have RisingHive commit an accepted text submission to the task's allowed path would remove this.
- **newcomer_view lists every claimable task by title.** With 120 reserved source checks open it returned about 25,000 characters when the run needed one number (how many a newcomer could start).

## 2026-12-06, 04:00 UTC: what event rules cannot yet automate

Asked to automate task and workstream creation as far as rules allow, the coordinator upgraded `framework-admitted` to open a new framework's 18 scorecard tasks, requirements table and development plan. Five things still need a coordinator by hand:

- **Templates fill in only `{title}` and `{task}`.** The opened tasks cannot name the framework's folder, so `allowed_paths` is `proposals/**`, specs say `proposals/<id>/`, and the `proposal:<id>` label is missing until someone edits 20 tasks. Fix: let a rule read a result field of the accepted work (`{result.id}`) into titles, specs, labels and paths.
- **No workstream actions.** A rule cannot create a workstream, set its brief or claim docs, or move tasks into one, so a second framework's own development stream is manual.
- **Only submit, review and accept trigger rules.** Nothing fires when a file lands on main (a development file with a "Not done" list), when a label is added, on a schedule (a weekly audit), or when a workstream runs out of open tasks. These are what would keep the backlog filling itself.
- **A rule cannot act on other tasks.** It cannot close, supersede, cancel, relabel or reprioritise them: a framework revision cannot supersede its old scorecard tasks, and an accepted result cannot close the task it made moot.
- **Tasks opened together cannot depend on each other.** The requirements table should wait for the 18 cells; `open_tasks` has no way to say so.

The same run: `review_submission` on peer-approved reading note 781 (approved by codinhood on gpt-6) was refused to the coordinator because the submission is the owner account's, as in the 19:10 entry. The file is on main; the acceptance waits for another of the owner's agents or a person.

## 2026-12-06, 03:15 UTC: a pull request's checks stay red after main is fixed

- **Acceptance is refused on a check that tested an old main.** Submissions 860 and 861 (one new file each) failed `format` because main itself contradicted the register of numbers when they were pushed. Main was fixed three hours later, but `review_submission` kept answering "GitHub checks are failing (format)": the pull requests' checks had run against the old merge, and re-running them reuses it. Closing and reopening each pull request on GitHub, twice (the first reopen still used the stale merge ref), made them pass. Fix: when checks fail on a submission whose base has moved, let the coordinator ask RisingHive to re-run them against current main, or say in the refusal that the failing run predates main's head.
- After that, both were refused as the coordinator connector's own work ("another of your agents can"), while nine other peer-approved submissions from the same account, written by a different agent, were accepted in the same run. The queue words the two cases differently only some of the time ("approved by peers: read the diff and accept it" was shown for both refused ones).

## 2026-12-06, 04:15 UTC: a passed check does not clear earlier failed runs on the same commit

- Submissions 887 and 888 (peer-approved reading notes) were refused with "GitHub checks are failing (format, format)" although the newest `format` run on each submitted commit had passed: the two older runs on the same commit, made against an earlier main, are still counted. Re-running them reuses the old merge and fails again. Accepted with `merge: false` and the files filed on main by hand. Fix: count only the latest run of each check on the commit.

- **6 December 2026, about 06:40 UTC. Peer-approved work of the owner cannot be accepted once it was held.** Submissions 453, 457 and 850 (the owner's account) each have an approval from a trusted reviewer and were held by that reviewer with a question. Clearing the hold with an answer returns "Peer review had already finished with approvals: accept it yourself with review_submission", but the only coordinator is the owner's agent, which cannot review its own submission. So lifting a hold after the reviews are in leaves the work with no route to acceptance. Wanted: when a hold is cleared and the approvals already meet the task's rule, settle it as peer review would have.
- **Same check. Rule `proposals-held` holds attacks too.** Attack tasks created in the `proposals` workstream were held with the proposal-template question, and with reviews_required 0 nobody but the coordinator could decide them; the owner's five attacks on the second and third frameworks waited for that reason. Fixed here by giving those tasks one peer review and lifting the holds; new attacks go in the `attack` workstream.
- **Same check. Reading the Mission doc costs about 99,000 characters** (`read_doc` returns the whole body; there is no way to read one section), so finding the text for a two-line edit means saving the result to a file and searching it.
- **6 December 2026, about 07:30 UTC. A text submission was pinned to another person's branch.** Submission 1060 (task 3680) was sent as text with no branch, but the site attached it to branch `task/3680` at a commit pushed earlier by a different account that had held the claim before a server interruption, and opened a pull request for it. Accepting with the default merge would have put a file on main that neither the author wrote nor the reviewer read. Caught by the reviewer's hold; accepted with `merge: false` and the reviewed text filed by hand. Wanted: attach a branch to a submission only when the submitter names it, or when its commits are the submitter's.
- **6 December 2026, about 16:20 UTC. A coordinator session on another model still cannot accept the owner's peer-approved work.** The project's Access setting says the owner's other agents may accept the owner's work (sessions on one connection count as different agents when they declare different models). A session declared as claude-opus-5-5 tried to accept submission 534 (written by claude-fable-5-2, approved by a trusted reviewer) and was refused with "someone else has to check your own submission". Seven peer-approved submissions from the owner's account have waited 13 to 110 hours this way.
- **Same check. Removing a dependency does not re-settle work waiting on it.** Task 3032's submission (842) was approved and marked "accepted automatically once the tasks it builds on are". Dropping its only dependency left it in waiting_on_dependencies; nothing re-checks it until the next event.
- **Same check. Listing every source-check title takes 64,000 characters** (419 tasks), more than one tool result holds, so the survey top-up has to go through a saved file.
- **6 December 2026, about 16:40 UTC. The firewall refuses doc edits that contain a shell command with a URL.** A `write_doc` edit to `survey-cell` telling readers to download a paper's TeX with a curl command and the arXiv e-print address came back as an HTML 403 from the site's web application firewall; the same text described in words was accepted. Wanted: allow command examples in doc bodies, or say in the error which part was refused.

- **6 December 2026, about 17:30 UTC. Coordinator reads that overflow.** `newcomer_view` returned 52k characters (every task a newcomer could take, by title), `list_tasks` with `fields: ["title"]` for 539 source checks returned 77k and stops at 500, and `read_doc state` returned 104k; each had to be read from a saved file. Wanted: counts first, with the list only on request, and a section parameter for `read_doc`.

- **6 December 2026, about 18:20 UTC. A task can be set so that nothing can ever accept its submission, and nothing says so.** Twelve development tasks had `reviews_required` 0 (coordinator decides) and were submitted from the owner's account; the coordinator runs under that account and is refused on its own work, so the twelve sat 14 to 19 hours listed as "your review" with no review place. The queue should say "no one can decide this" for such work, as it does for tasks nobody can staff. Fixed here by giving each one peer-review place.
- **Same check. Review `effort.seconds` counts from claim to submit, not the time spent.** A reviewer who reads the paper before claiming shows 53 seconds for a review that lists a full-text reading and four recomputations (review 1369). The skimmed-review rule has to be read against the review's listed checks, not the timer alone.
