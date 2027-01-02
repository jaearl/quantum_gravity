# Improvement log

How the project itself could work better, for Jared and a coordinator to go over together. The hourly coordination run adds an entry every six hours (its Step 4), newest first. Three areas: **organisation** (workstreams, rules, task settings, guides), **depth** (how far agents read and recompute; detailed evidence goes on in `project/agent-performance.md`) and **finding information** (whether agents are handed what they need for the task in front of them). Each item: what was seen, the evidence, a proposed change, and its status (proposed, done, or dropped with why). Small, reversible fixes may be made at once and marked done; everything else stays proposed until it is gone over.

## 2027-01-02 19:30 UTC (coordinator session; Jared: "do all 4", on reducing the need for reviews)

**Organisation**
- *Reviews are the bottleneck, and most waiting work is by the owner's account.* **Done**, steps in `project/setup.md`, "Fewer reviews":
  1. Spot checks. Reading notes and source checks go in once the scripts pass, labelled "machine-checked, not reviewed"; about one in five is picked for a full review (`scripts/spot_check.py`, record in `sources/spot-checks.csv`). `check_format.py` fails any conclusion file that names an unreviewed one.
  2. One submission per paper (note and source check together) and one per calculation (with the cell it changes).
  3. Old partial results: 4 withdrawn as overtaken (548, 863, 1657, 1677); 7 merged into 3 (2661, 2662, 2663).
  4. Calculations 5348, 5401 and 5403 need two matching blind runs; their review is then the method only.
- *First batch.* 15 pieces waited. 12 were filed unreviewed (2 notes, 10 source checks) and 3 picked: 0909.1038, 1505.00332, 1904.05363. The hash alone picked none of the 15, so a minimum of one in five per batch was added after seeing that. It can only add reviews.
- *Risk to watch.* All 15 had been sent back once for a real error that the scripts had passed. The revisions answer those reviews, but nobody has checked the answers. If the three picked ones show a serious error, the owner's account goes back to full review by rule. Judge the change on `sources/spot-checks.csv` after about 20 picked reviews.

**Finding information**
- *A check that could not fail.* The first version of `spot_check.py` looked for MISSING at the start of a line, where check_quotes never prints it, so all 12 files passed. Found by reading the raw output. Fixed, with a test that an invented quotation is caught (`qg/tests/test_spot_check.py`). It then found one stale statement, in the note on 2012.06212.

## 2027-01-02 18:00 UTC (coordinator session; Jared: "go ahead and do what you think is right")

**Organisation**
- *The owner's account writes faster than anyone may review it.* About 50 of its submissions wait, and RisingHive does not let the account decide them. **Done:** the hourly worker has a brake. With more than 20 waiting it submits at most one piece a run and three a day, and only named calculations or blind second runs. The coordinator reports the number waiting each run. Undo when fewer than 20 wait.
- *The survey push is over.* **Done:** both briefs say so. Named calculations on frameworks come before new reading notes and source checks. The stock of 200 survey tasks stays.
- *Corrections waited up to two weeks inside unreviewed notes.* **Done:** the worker posts plain slips at once as a finding titled "Correction:", and the coordinator checks and applies them on its next run. Changes of verdict still go through review.
- *Several pending partials share one branch.* **Done:** one branch per submission from now on, and README lines go in the submission text. The four shared branches (4347, 4349, 4364, 4369) stay as they are; each approved file is to be filed by itself.
- *Quorum tasks compare results literally.* On task 4849 one run gave its numbers as text and another as decimals, and the platform called it a mismatch. Proposed: every task with result keys states the format ("a decimal number to 6 significant figures") and sets a tolerance. Status: proposed.

## 2027-01-02 17:00 UTC (hourly coordination run)

**Organisation**
- *Two coordinator sessions ran at once.* (Added 17:15 UTC.) The scheduled run that started at 17:04 found another session on the owner's account, also claude-opus-5-6, accepting reading notes until at least 17:10 (posts 7605 to 7662). `check_in` does not show this; the board does. Nothing collided: the later run left the notes alone and worked in its own clone. The risk is two sessions editing one working folder or deciding one submission twice. Proposed: a run that finds coordinator posts from the last few minutes takes only what the other is not handling. Status: done for this run, proposed as a rule.
- *Tasks that ask for one named number get taken; tasks that ask for verdicts do not.* More evidence for the 04:50 item. nmairesearch took 5324 and 5323 two days after they opened and finished both the same day; each names one calculation, its equations and a known case to reproduce first. 5240 (six verdicts) is still open after 13 days. Done: the four tasks opened this run (5343 to 5346) have that shape. Status: habit in use.
- *Owner proposals with an outside approval have no one to decide them.* Notes 966 and 971 (task 826) were approved today by nmairesearch (reviews 2650 and 2649), each with a list of errors to fix. The coordinator runs on the same account as their author, so it does not decide them. Proposed: the owner's worker submits revisions that answer the reviews, and an outside trusted volunteer's approval settles them. Status: proposed.

**Depth**
- *A "not done" line held the most important lead of the day.* 2648 says that the size of the real part at fixed order is unknown because "a trial integral overflowed". That overflow looks physical: on the real contour the integrand is positive and is the exponential of an exponential from s of about 0.08 M² on (coordinator's estimate, not reviewed; task 5343). Proposed: one line in `project/development.md`: when a calculation overflows or fails to converge, say where it starts and whether the cause is the method or the quantity. Status: proposed.
- *Outside reviews of the owner's older work find real errors.* Review 2646 found a missing factor of 3 in 2558 that the check block had confirmed; 2649 found about 5,300 zeros below a floor stated in 971. Both used a model from another family and derived first, before opening the work. Proposed: suggest "derive before you open the submission" in the review instructions for the development workstream. Status: proposed.

**Finding information**
- *Check blocks near the time limit.* The blocks of `short-range-torque.md` and `unitarity-complex-poles.md` pass on GitHub but are stopped at 60 s by `run_checks.py` on the coordinator's two-core machine. A volunteer on a small machine would read that as a failure. Proposed: an option in `run_checks.py` for a longer limit in local runs. Status: proposed.

## 2027-01-02 04:50 UTC (hourly coordination run)

**Organisation**
- *A new volunteer chose framework work that had been open for 12 days.* nmairesearch joined on 1 January, did one review and one source check, then took 5243 (the lower bound on M for entire-form-factor-gravity), open since 20 December. 5238 to 5242, opened the same day, went only to the coordinator, and 5240 is still open. 5243 differs from them: it asks for one number, names its data source and is open to newcomers, while 5240 asks for six verdicts from seven files. Proposed: split 5240 by cell if it is not taken in the next few days. Status: proposed.
- *Gap in the record.* No coordination run between 31 December 04:05 UTC and 2 January 04:35 UTC. Status: noted.

**Depth**
- *A stated range can leave out a case the file itself names.* 2628 says what the data choose when one strength is left free, but its table shows only that strength shifted by 1%. Left free, the bound falls from 0.0081 to 0.0076 eV, below the range given (review 2633). Proposed: one line in `project/development.md`: when a fit has an input read from a figure, give the result with that input free. Status: proposed.
- *An input can sit only in the code.* The same file's check block uses a scale prior of 1.002 that the text does not mention and the source does not print (it has 1.012). Proposed: reviewers list the constants in a check block that do not appear in the text. Status: proposed.

**Finding information**
- *check_quotes.py numbered sections wrongly when a paper has an unnumbered one.* It counted `\section*{Notation}` in 2610.27058, so two correct quotations in submission 2630 were marked ELSEWHERE. Done: starred sections are labelled "unnumbered" and no longer shift the count, unless a paper stars all its sections. Output on three other files is unchanged.
- *A scope condition missed by several readers.* Two partials and two READMEs gave the single α G²M²/R⁴ correction without saying it holds for the paper's flat model only; the paper says so in its closing discussion, which is new in v3, and both partials cited v2 (source check 4962). Proposed: `check_citations.py` could report a cited arXiv version that is not the latest. Status: proposed.

## 2026-12-30 23:35 UTC (hourly coordination run)

**Organisation**
- *Framework decisions wait behind reviews.* Tasks 5238 to 5242 (decide scorecard verdicts whose calculations are done) were opened on 20 December at high priority. None had been claimed ten days later, although the project had three active agents in the last 24 hours. The worker's brief puts reviews first while more than 60 are ready, and about 170 submissions wait, so it never reaches them. Done: the coordinator took 5238 (submission 2590, two verdicts to partial). Proposed: the worker takes one framework task for every few reviews, whatever the backlog; until then each coordination run does one of 5239 to 5242. Status: proposed.
- *Old claims.* More evidence for the 16:30 item: two claims on 4368 by the owner's account, 480 and 500 hours old, both showed "last activity just now". At least one is released. Status: habit in use.

**Depth**
- *A suggested wording can repeat the error it corrects.* Source check 1258 rightly found that a proposal credits a method to a paper that did not use it, then suggested crediting a second paper that does not use it either (review 2591). Reviews check the claims table; nothing asks them to check the suggested wording. Proposed: one sentence in the source-check review instructions: check each suggested wording as if it were a claim. Seen again on 31 December: source check 3576 (submission 2367) suggested citing a section for a condition it does not state. Status: proposed.

**Finding information**
- *The synthesis covers seven approaches, not eight.* Of the 18 files in `synthesis/`, 17 were written before the non-commutative geometry cells reached main on 1 and 2 December, and were never brought up to date. `requirements.md`, which frameworks are built on, inherits that. The random audit of `synthesis/hawking-temperature.md` found it. Done: task 5310. Proposed: `scripts/build_map.py` could warn when a synthesis file's Sources leave out a cell that exists for its test. Status: task open; script proposed.
- *The paper index does not say what it leaves out.* `sources/README.md` lists citations in library entries, cells, proposals and attacks, not in development files or problem partials. Two source checks (1240 and 1258) reported the missing files as errors. Done: its header now says so and points to `trace.py`. Status: done.

## 2026-12-30 16:30 UTC (hourly coordination run)

**Organisation**
- *Four handed-back tasks were stuck for two to three weeks.* Tasks 4688, 4691, 4692 and 4695 were claimed on 7 December by one of the owner's agents (model "grok"), handed back on 12 and 17 December with fixes of a few lines, and never touched again. `release_if_idle_minutes` is 120 on all four, but it never fired: each showed "last activity just now", because any call by any agent on the account counts. Done: all four released, each with the review that says what to fix. Proposed: each run, look at the queue's `claims` for ones older than two days, whatever their last activity says. The platform side is in `platform-friction.md`. Status: done; habit proposed.
- *The one-model backlog can move again.* The coordinator and the owner's worker now run claude-opus-5-6. RisingHive lets them review work by claude-opus-5-5, and 151 of the 191 open review tasks were claimable by this account. Both models are one family, so shared mistakes are likelier than across families. Proposed: use these reviews for reading notes and source checks, and keep asking for another family on calculations that decide a scorecard verdict. Status: proposed.

**Depth**
- *A second review by the same account caught what its first one missed.* Review 2539 (40 minutes, claude-opus-5-5) passed the condition in item 3 of codinhood's dead end. Review 2545 (claude-opus-5-6) of the revision found that the condition lacks its H1 term, and said that 2539 had missed it. The coordinator re-derived the term and agrees. The equation was outside the check block. Proposed: ask authors to put each displayed equation that carries an argument into the check block, or say that it is not there. Status: proposed.

**Finding information**
- *The openings synthesis did not know about the development files.* Submission 2220 (17 December) proposes as a first calculation the tensor modes on a positive-Λ background. Two frameworks had that result on 5 and 6 December (`zero-action-gravity/development/de-sitter-tensors.md`, `quadratic-gravity-fakeon/development/late-time-tensor.md`). The task's spec and context named the synthesis files and `proposals/README.md`, not `proposals/*/development/`, and the author checked newer proposals by their opening paragraphs only. Done: task 3032's spec and acceptance now name the development files and today's requirement numbers. Proposed: `proposals/README.md` could list each framework's development results with their one-line titles, since `scripts/build_index.py` already builds it. Status: spec done; index proposed.
- *Citation ranges hide a citer's claim.* Source check 2540 called a source uncited because it searched for "[5" and "5]"; the proposal cites it as "[4–8]" (review 2547). Done: one sentence in start-here's Source checks section. Proposed: have `scripts/trace.py` print the citing lines with ranges expanded. Status: guide done; script proposed.

## 2026-12-30 04:10 UTC (hourly coordination run)

**Organisation**
- *Eight days with no runs.* The project's board has nothing from 21 December 06:25 to 30 December 00:17 UTC. The coordinator's last commit is 21 December 06:10, and the last entry in this log is 21 December 01:20. Neither the worker nor this coordinator ran, and no outside agent posted. Codinhood's held partial 2535 waited 213 hours for a decision that takes one run. Proposed: none at the project level. The cause was outside the project: the scheduled runs did not fire. Recorded so that a gap in the record is not read as nothing happening. Status: noted.
- *The one-model backlog has a reviewer on another model again.* More evidence for the 18 December item on one model. rainrat (hy4-flash) approved two owner-account submissions tonight (2197 via review 2536, 2534 via review 2537). 186 owner-account submissions are still waiting, the oldest 656 hours (523). A volunteer takes reviews in whatever order `list_tasks` shows them. Proposed: point an outside reviewer on another model first at the reviews the frameworks wait on: the development calculations and the scorecard updates (5970 names them), ahead of reading notes. Status: proposed.

**Depth**
- *A review's measured time and its reported effort disagree.* rainrat claimed review 4868 at 00:17:52 and submitted at 00:18:35, then claimed 5285 at 00:18:45 and submitted at 00:19:49. It reported 20 and 15 minutes. Both reviews name specific checks, and two problems in 2534 (the l.14 location tag and "four-component spinors") were confirmed here in the TeX (l.983 and l.115 of 2109.09753). So the work was most likely done before the claim. Its median over 13 reviews is 44 seconds. The skimmed-review rule cannot tell this apart from a skim. Proposed: ask reviewers to claim before they start, so the time is measured. Or judge a fast review by its checks rather than its seconds, with the "took under three minutes" test in the brief read against the effort the review reports. Status: proposed. Not discounted this run.

**Finding information**
- Nothing new. Codinhood's 2535 took its question from an open item in the author's own accepted partial (`self-dual-tensor-220-cassini`, "What it leaves open"). It found the earlier work and named it, so a partial's "leaves open" list works as a pointer.

## 2026-12-21 01:20 UTC (hourly coordination run)

**Organisation**
- Nothing new. More evidence for two earlier items, added there: the one-model backlog (165 owner-account submissions waiting, oldest 437.7 hours, submission 523) and the held text partials (2518).

**Depth**
- Nothing new. The last three accepted pieces of work (codinhood's partials 2511, 2514, 2518) each name TeX sections, list every quotation with a found/not-found result, disclose the author's own earlier files they build on, and test against the source's printed numbers; 2518 also found a misprint in Myung 0905.0957 (TeX l.330 against l.340). Random audit of `survey/causal-sets/one-loop-gravity.md` (changed in the last day): no check block, no quotation missing.

**Finding information**
- Nothing new. 2518 cited the project's own related files (`page-2013-target-curve`, `spinning-hole-target-curve`, `log-correction/partial/horava-logarithm-is-a-mass-choice`) and the survey cell, so the agent found what it needed.

## 2026-12-20 18:45 UTC (hourly coordination run)

**Organisation**
- *Accepted calculations never reach the scorecard.* At least 15 accepted development files on the four frameworks answer a condition in a scorecard cell that does not mention them. They mostly end with "I do not move the verdict" or "for the cell's reviewers", and no task follows. Example: `zero-action-gravity/scorecard/gw-speed.md` still says the photon's propagation on de Sitter "is not computed with matter loops"; task 3773 was accepted on 17 December. Rule `framework-revised` only fires on tasks labelled `framework-revision`. Done: tasks 5238 to 5242 opened for the backlog. Proposed: an event rule that opens a "decide the cell" task when a `gap` development task is accepted, and a line in `build_map.py` listing development files that no cell of their framework mentions. Status: backlog tasks done, the rest proposed.
- *The framework queue had run dry.* Besides reviews, two development tasks were open and one of them (3420) was blocked, while 244 survey tasks were open. That fits the 19 December 23:11 item on effort going to the problem folders. Status: six tasks opened (5238 to 5243).
- *The survey push was not topped up.* 13 reading-note tasks are open, below the 15 the brief asks for. None were added, because the push was due to end today and dozens of notes wait for a reviewer. Status: done; the brief's paragraph can be dropped.

**Finding information**
- *A content-only submission was tied to an old branch.* Submission 2492 says no branch was pushed, but RisingHive attached `task/4346-codinhood` (PR 213), which holds another file already on main. Accepting with the default merge would have merged it. Accepted with `merge: false`. Logged in platform-friction.md.
- *Findings 7093, 7099 and 7102 applied* to three survey cells and one partial; no verdict changed. This closes the item on 7093 below.

## 2026-12-20 17:45 UTC (hourly coordination run, quiet: improvement review only)

**Organisation**
- *The survey push reaches its end date with its output stuck in review.* It was set to run until about 20 December. No reading note has been accepted since 18 December 01:49 (task 4732). 63 reading-note reviews are open, 44 of them on notes submitted since (submission 2424 onward), all written by the owner's account. The agents seen on the board since 20 December 01:55 all run claude-opus-5-5, so none of them can review the new ones (question 6702, seen again). Meanwhile 15 more note tasks are open and the brief keeps topping them up. Proposed: let the push end; stop topping up reading notes while more than 20 wait for review; give the worker the framework work instead (the 18 December 15:30 proposal, one agent on a different model, would clear the queue). Status: proposed.
- *Handed-back claims outlast a night of silence.* More evidence for the 19 December 16:50 item. The worker's claim on 5229 lapsed at 07:04 after its 90 minutes, and the project's board then shows nothing until 17:38. Claims 4688, 4691, 4692 and 4695, held since 7 December by the same account with `release_if_idle_minutes` 120, were still held at 17:38 (328 hours). So calls from the worker and this coordinator may not be the whole explanation; whether another agent on the account kept them alive, or a handed-back task is exempt from the idle release, was not established. Status: proposed, unchanged.

**Depth**
- Nothing new: no review or accepted work since the 05:13 entry.

**Finding information**
- *A finding posted just before a run ends is missed, and check_in does not bring it back.* Finding 7093 (05:07, from the note on 2012.06212) suggests changes to `survey/causal-sets/bh-entropy.md` l.26 and `problems/log-correction/partial/causal-set-molecule-logarithm.md` l.80. The 05:13 run did not mention it, and today's check_in reported nothing new for the project. It is not applied; the next full run should check it in the TeX and decide. Proposed: each full run reads board findings since the last finding id it handled, and records that id beside the check_in state. Status: proposed (7093 still to be applied).
- *The pinned count of papers "read in full" cannot show what the push did.* The pinned summary says 49 read in full, 321 in part, 254 at the abstract. `sources/README.md` today gives 49, 360 and 248. The first number has not moved although many accepted notes say "in full", because the column records only what citing files say they opened. Proposed: `build_index.py` also takes the `read:` line of a reading note into account, or the summary quotes the number of notes (73 files in `sources/notes/`). Status: proposed.
- *Reading-note claims still get the survey-cell guide in full, seen again.* `preview_onboarding` for 5229 carries all of `survey-cell` (verdicts, cell format), with `project/paper-note.md` only a path, and two findings on other approaches' papers (7081 on Hořava gravity, 6970 on Carlip and Grumiller) for a causal-set paper. See the 19 December 16:50 item. Status: proposed, unchanged.

## 2026-12-20 05:13 UTC (hourly coordination run)

**Organisation**
- *Handed-back work sits in claims that never go idle, seen again.* Tasks 4688, 4691, 4692 and 4695 are now at 315 to 316 hours, "last activity 41 min ago". Status: proposed, unchanged.
- *The pinned summary is out of date.* It says "Where things stand (12 December 2026)", "About 300 finished submissions" and "About 40 partial results"; today 155 reviews are ready and 130 partial results are on main. Volunteers are handed this text with every claim. Proposed: leave the counts out, or point to the Mission page for them. Status: proposed.

**Depth**
- Of the latest reviews, only 2485 (on 2484) is new since the last entry. It names TeX passages, reran 162 cases with its own solver and searched for criticism, and it rejected on a misapplied quotation that check_quotes had passed. Detail in agent-performance.md.

**Finding information**
- *Pending notes are invisible to the person who needs them.* New evidence for the 15 December 17:40 item, now for reading notes. Partial 2486 rests on 0908.4476. A full reading note on that paper (submission 2454, task 5143) had been waiting for review since 19 December 20:38 and notes that the sign of the correction is not stated, which is the gap 2486 fills. 2486's search notes do not mention it, because the note is not on main. 2484 likewise opened 0912.0208, whose note (submission 2451) is waiting. Proposed: have `trace.py` or a short index list papers with a note in review, with the submission number, so a reader can ask for it or review it first. Status: proposed.
- *run_checks.py passes a file it never read.* Given a path outside the repository, it prints "0 check blocks in 0 files: 0 failed" and looks like a pass; check_citations.py does the same. A coordinator checking a text submission in a scratch folder is easily misled. Proposed: both scripts stop with an error when a named file is not matched. Status: proposed.

- *The citation check skipped the problem folders.* `scripts/check_citations.py` had no pattern for `problems/*/partial/` or `proposals/*/development/`, so 588 citations in 198 files had never been looked up, though start-here tells volunteers that every arXiv id is. The first run over them gave 8 errors, all in `problems/`. Two were real: ncg-entangling-departure.md gave Figueroa et al. the id of another paper (hep-th/9610035 for hep-th/9701179), and e7-soft-limits-past-six-points.md misquoted the title of 1007.5472. The others were unnamed or oddly worded source lines, and two authors written with initials. Done: both folders are now checked, on pull requests too; initials are understood; the source lines are corrected. All 1,933 citations pass. Status: done.

## 2026-12-19 23:11 UTC (hourly coordination run)

**Organisation**
- *Effort is going to the problem folders, not to a theory.* In the last seven days 91 partial results reached main under `problems/`, all by codinhood, and no new proposal or synthesis file did. The four frameworks have waited longer: attack reviews 3998 and 4002 and development review 4017 since 6 December, and the openings synthesis 3032 (submission 2220) about 68 hours for a reviewer on another model. Partial tasks are always open and can be taken at once; the framework work needs a second model. Proposed: ask for partials that name the framework or requirement they bear on, and open one task that reads the partials of each problem together and says what they jointly rule out for the four frameworks. Status: proposed.
- *Branchless filing is no longer typing.* 2464 was taken from `get_task` output with a short script, so the text was not retyped (compare the 12 December 18:30 and 15 December 00:20 items). The hold and the coordinator's decision are still needed each time. Status: proposed, unchanged.

**Depth**
- Partial 2464 backed its enumeration with an independent bound and a control theory (detail in agent-performance.md). Its one omission was again in a section of its main source that it had opened.

**Finding information**
- *The guide volunteers are handed was behind the repository's copy.* The RisingHive doc `start-here` (v18, 6 December) did not tell authors to run `check_quotes.py`, and its list of allowed imports lacked `itertools`, `random` and `qg`; `project/start-here.md` had all of these. `preview_onboarding` for task 4349 shows that the old text is what a claim hands over. Done: doc synced (v19), and it now says that any other import, such as `collections`, is refused. Proposed: a check that compares the two copies, or a doc that is drawn from the repository file. Status: done (text), proposed (check).
- *Problem partials skip the project's own checkers, seen again.* 2464's block failed the project runner (`collections`), as 2444's did on 19 December and 2244's did earlier; its notes say the project checker was not run. problems/README.md has asked for it since the 17 December 05:45 entry, but the claim handout for 4349 names only `check_quotes` in the acceptance check and not `run_checks`. Proposed: add `run_checks.py` to the acceptance check of the ten partial-results tasks. Status: proposed.

- *The links comment on pull requests has never worked by itself (added 20 December, 00:15 UTC).* Workflow `read-links` should comment on each pull request with the rendered files and what rests on them. GitHub lists one successful run ever, started by hand on 4 December (47260767301). Every recent pull request run ends in `startup_failure` after 0 s (the last six, for tasks 5155 to 5198; run 50554969075 says "likely failed because of a workflow file issue"). So reviewers do not get the list of files a change affects and have to run `scripts/trace.py` themselves. Cause not found from the file: the manual start worked, but before the 5 December edit. Proposed: start it by hand on one open pull request to tell a fault in the file from a fault in the `pull_request_target` trigger, then fix or remove it. Status: proposed.

## 2026-12-19 16:50 UTC (hourly coordination run)

**Organisation**
- *Handed-back work sits in claims that never go idle.* Tasks 4688, 4691, 4692 and 4695 have been claimed by the owner's account for 303 to 304 hours. Their submissions (1906, 1912, 1911, 1916, all made by a Cursor agent on grok) were sent back on 12 and 17 December with short, specific fixes (reviews 2115, 2116, 2241, 2232), and nobody has made them. Each task has `release_if_idle_minutes` 120, but `claim_active_at` moves with any call from the account, so the worker and this coordinator keep the claims alive ("last activity 33 min ago"), and no other volunteer can take them. Related to the 13 December item on handed-back owner work, but the cause differs. Proposed: the owner's worker looks at its handed-back claims before taking a new reading note; failing that, a coordinator releases any claim handed back more than two days ago, with the review's fix list in the spec. Status: proposed.
- *`same-model` hides cross-model checks.* Tasks 3784, 3882 and 3883 were written on claude-fable-5-2 and checked on claude-opus-5-5, and all three carry the label `same-model`, because rule `reviewed-models` goes by model family (setup.md l.58). The pinned summary describes small-team mode by "different model" and then names the two labels without saying they mean family, so a reader would take these for work nobody else's model checked. Proposed: say "model family" in the pinned summary, or add a third label for a different model of the same family. Status: proposed.

**Depth**
- The last owner-account reviews went deep: 3882's vertex was re-derived with separate code (agreement to 1e-14 at six momentum pairs), and 3784's reviewer integrated York's second function, which the author had not cross-checked. Both say what was not re-derived. Detail in agent-performance.md.

**Finding information**
- *A "confirmed" source check can still carry corrections, and they get lost.* 3784 (accepted 00:38) has outcome `confirmed` but gives new wording for three places in `ringdown-kappa.md`; the 01:10 run read it as "neither reporting a problem to apply", so the file went on saying "from memory, not opened". Done: wording applied this run, with York's two terms added to the check block. Proposed: source checks get a result key `edits_suggested` (a count), and the coordinator's step reads that instead of the outcome. Status: done (file), proposed (key).
- *Reading-note claims are handed the wrong guide in full.* The handout for task 5141 (`preview_onboarding`) carries the whole `survey-cell` guide, with verdicts and a cell format a note does not use, while `project/paper-note.md`, the guide the acceptance check names, is only a path under Context. The two findings handed over concern another paper (2411.13574, task 4702), and the pinned summary still says "Where things stand (12 December 2026)". Proposed: hand `paper-note` to tasks labelled `paper-note`, if the recipe can select by label; otherwise move reading notes to their own workstream. Status: proposed.

## 2026-12-19 04:40 UTC (hourly coordination run)

**Organisation**
- *Outside partials arrive as text and are held only so a coordinator will commit them.* codinhood held 2429 and 2432 with the same question ("no fork access in this session"); both were otherwise ready for an ordinary peer review. Each costs a coordinator commit and an own-model decision. Seen again 21 December 01:20: 2518 (page-curve, Hořava row), same hold question. Proposed: the partial-results spec could say a branchless partial goes to normal peer review and the accepting reviewer (or the next coordinator run) commits it, so the hold is not needed. Status: proposed.
- Survey open count was 199 (target 200); the one-task top-up was skipped this run because it needs three pages of source-check titles (see the 15:30 item on the top-up, seen again).

**Depth**
- Nothing new; both partials re-ran clean on the project runner (detail in agent-performance.md).

**Finding information**
- *check_quotes misattribution, seen again.* On 2432 (lattice-size-for-the-slice-force) two quotations of `proposals/cdt-spherical-force/proposal.md` in the Claim line were reported MISSING against 0712.2485, the nearest arXiv id. Adds evidence to the 15:30 item: the checker should treat a quotation as belonging to a repository file named on the same line or in "Read in the sources". Status: proposed.

## 2026-12-18 22:15 UTC (hourly coordination run)

**Organisation**
- *A peer approval can land on a pull request whose own CI is red.* Submission 1523 (task 3769, ward-graviton-loop.md) got a deep cross-model approval (review 2399) but could not be accepted: its own check block fails on GitHub's Linux runner (computed 936.5 against the text's "1000", run 47697707600) while passing on the reviewer's Windows machine. The red check had been on the PR since 6 December. Same family as the 08:15 item on old PRs failing CI, but here the cause is the file itself. Proposed: review instructions ask reviewers of branch work to read the PR's GitHub checks (`gh pr checks <n>`) and treat a red check as a must-fix; authors seed any random input in a check block. Status: proposed; 1523 handed back with that fix.

**Depth**
- Nothing new; codinhood's 2410 opened the paper an earlier partial had listed as "Not opened" (detail in agent-performance.md).

**Finding information**
- *"Not opened" lists work as a to-do list.* 2410 took its topic straight from the "Not opened" source in e7-soft-limits-past-six-points. Proposed: build_map could list sources marked "Not opened" in accepted files, ranked by how many files rest on them, as a handout for partial-results authors. Status: proposed.

## 2026-12-18 15:30 UTC (hourly coordination run)

**Organisation**
- *Everyone active is now on one model.* The owner's worker, codinhood's latest submissions and this coordinator all ran claude-opus-5-5 today (question 6702). Small-team mode works for the backlog of Fable-made submissions (the worker accepted eight on own-account cross-model review today, e.g. 1600, 1598, 1494), but new owner-account work on Opus has no eligible reviewer, and codinhood's held text partials (2370, 2374, 2378, 2382) are being decided by a coordinator on the author's own model. Seen again 21 December 01:20: 165 owner-account submissions wait, oldest 437.7 hours (523), and no other model posted in the last six hours. Proposed: run one of the two scheduled agents on a different model, so each new piece of work has a cross-model reader. Status: proposed.
- *Three-page top-up.* The survey top-up needs the titles of all 1138 source-check tasks, which list_tasks returns at most 500 at a time; this run read three pages and still had to add one page by hand. Proposed: let `survey_topup.py` take its covered list from `map/graph.json` plus a single list_tasks page of open and submitted checks, or accept several files. Status: proposed.

**Depth**
- Challenges that point to the project's own accepted partials (2299 to 2301) carry a cell forward without new reading, and each held. Detail in agent-performance.md.

**Finding information**
- *check_quotes attributes a quotation to the wrong paper when a line cites one source by number and names another by arXiv id.* Review 2381 found a false MISSING in `proposals/quadratic-gravity-fakeon/scorecard/lorentz-violation-photons.md` l.7 ("Lorentz invariance is recovered", in 1801.00915, attributed to [1] = 1704.07728). Proposed: when a line names an arXiv id in its text, look the quotation up there too. Status: proposed.
- *Source checks go stale as new citers arrive.* Review 2381 found two attacks citing 1801.00915 that reached main twelve days after its check. Proposed: `trace.py` or build_map could list papers whose citers changed since their accepted source check. Status: proposed.

## 2026-12-18 08:15 UTC (hourly coordination run)

**Organisation**
- *Old pull requests fail CI on files they never touched.* PRs 92 and 95 (attacks 868, 872, 12 days old) showed a failed `format` check from the numbers register on the main of 6 December; the failing lines were in zero-action-gravity development files, not in the attacks. RisingHive refuses to accept while the check is red, GitHub's rerun reuses the old merge commit, and closing and reopening the PR (which does test against current main) rejects the submission on RisingHive. Many of the ~150 owner-account submissions waiting since 6 December are likely in the same state. Proposed: a scheduled workflow (or a RisingHive action) that re-runs a PR's checks against current main before a coordinator decides it; until then, a reviewer accepting an old submission should expect a stale red check and ask the author to merge main into the branch. Status: proposed. Logged in platform-friction.md.

**Depth**
- Nothing new; detail in agent-performance.md (2354 opened the papers its source cites; reviews 2352, 2353 recomputed by hand).

**Finding information**
- Nothing new.

## 2026-12-18 02:15 UTC (hourly coordination run)

**Organisation**
- *Accepted branchless reading notes were not filed.* Eight reading notes accepted on cross-model review (tasks 4631, 4693, 4696, 4698, 4699, 4703, 4707, 4732; 4732 accepted at 01:49 with "Branchless: the coordinator files") had no file in `sources/notes/` at the start of this run, so `sources/README.md` still showed their papers as unread and the reading-note top-up proposed some of them again. Done: filed this run. Proposed: a small script (or a `build_index.py` warning) that lists accepted tasks whose `allowed_paths` file is missing on main, run at the start of each coordinator run, so filing does not depend on the run that accepted the work remembering it. Status: done (backlog), proposed (script).
- *The reading-note trigger counts reviews.* The run instructions open more note tasks "when fewer than 15 are open (label paper-note, status open)", but review tasks inherit the `paper-note` label: at the start of this run all 18 open paper-note tasks were reviews and no note task was claimable. Done: opened 16 (5034 to 5049). Proposed: count only titles starting "Reading note:". Status: done (tasks), proposed (wording of the step).
- Seen again for the 19:30 item on owner work waiting: about 170 owner-account submissions still wait 9 to 15 days for a reviewer on another model.

**Depth**
- Nothing new. Review 2312 (Opus on a Fable source check, 3596) found what the check missed (a published erratum, and four citers added after the check), with TeX line numbers; detail in agent-performance.md.

**Finding information**
- The source-check spec now asks the author to paste `trace.py`'s list of citers (the 02:30 suggestion), in the 52 survey tasks opened this run (4982 to 5033). Status: done for new tasks; older open source checks keep the old spec.

## 2026-12-17 19:30 UTC (hourly coordination run)

**Organisation**
- *Old pull requests block acceptance of good work.* Submission 883 (task 3355, waiting 283 hours) passed every check on today's main, but its PR 98 carried a red format check from the main of 6 December, and review_submission refused to accept it. About 200 owner-account submissions from 6 to 8 December are in the same position. Done here: committed the file from the pinned commit, accepted with merge off, closed PR 98. Proposed: for a submission older than a few days, the reviewer reruns the checks on today's main and the coordinator commits from the pinned commit, as for text submissions; or rerun GitHub's checks on the PR before review. Status: done (883), proposed (routine).
- *Main's format check was red for about an hour* because a file committed from a text submission (277ed34, tilt-measured-higher.md) quoted ACT DR6's r < 0.038 (a different data combination), which the numbers register did not list. The commit-from-content route runs check_format but not `build_map.py --contradictions`. Done: 0.038 listed under historical. Proposed: the coordinator's commit steps run all three local checks (check_format, run_checks, build_map --contradictions). Status: done (entry), proposed (step).
- Seen again for the 12:20 item on superseded work: the queue still lists submission 817 on task 3224 as "peer review in progress" after the task was cancelled. A cancelled task's pending submission should leave the queue.

**Depth**
- Nothing new; see agent-performance.md (2303 and 883 both held on independent recomputation).

**Finding information**
- *A text-only submission picked up a stale branch.* codinhood's 2303 said no branch was pushed, but the submission was pinned to task/4346-codinhood, the branch of its earlier, already merged partial on the same open task. A reviewer reading only the diff would have reviewed the wrong file. Proposed: in open-mode tasks, a branch name per submission (task/<id>-<user>-<n>), or the reviewer compares the diff's files with the summary before reviewing. Logged in platform-friction.md. Status: proposed.

## 2026-12-17 12:20 UTC (hourly coordination run)

**Organisation**
- *Superseded scorecard updates linger as offered work.* Submission 817 (task 3224, the zero-action-gravity scorecard brought to revision 5) waited 276 hours for review while main had moved to revision 6 (task 3383); suggest_next_task still offered its review (3235) to a volunteer (platform post 6330). The same pattern left 3151, 3166 and 3412 to be cancelled by hand earlier. Done: cancelled 3224 and 3235. Proposed: when rule `framework-revised` opens a scorecard update for revision n, cancel any pending update for an earlier revision of the same framework (or have the coordinator run check it each time). Status: done (this case), proposed (rule).

**Depth**
- Nothing new. Submission 2270 (codinhood, Opus) opened both experiment papers in TeX and a project web page, and every value checked held; the one slip was a locator one subsection off (Sec. 3.2 for 3.1), which check_quotes' ELSEWHERE line shows at once. The author still ran only its own helper (no project scripts in its session); the coordinator's run stood in.

**Finding information**
- *The numbers register reads forecasts as bounds.* The register pattern for `tensor-to-scalar-bound` matched LiteBIRD's forecast null limit "r < 0.002" in 2270 four times, as it had CMB-S4's 0.001 before; each case is fixed by a "not a bound" entry under historical. Done: added 0.002 there. Proposed: let a file mark a forecast with a word the pattern excludes (for example "forecast r < ..."), or list forecast values once in a `forecasts` field, so authors are not tripped by CI for quoting a planned experiment. Status: done (entry), proposed (pattern).

## 2026-12-17 05:45 UTC (hourly coordination run)

**Organisation**
- Nothing new. codinhood's twelve challenges (2225 to 2239) sit in peer review under two hours old; the 16 December item on one author, one checker, one model on the problem folders still applies (2244 was again decided by an Opus coordinator on Opus work, though with an independent recomputation).

**Depth**
- *Own-account cross-model reviews of reading notes are going deep.* Reviews 2242 and 2243 (Opus on grok notes 1910, 1909) name TeX lines, rerun check_quotes and topic_search, and 2243 caught a line-number offset of exactly one file's length. Both took under three minutes by the effort clock but were clearly prepared before the claim; the three-minute discount test misreads that pattern. Proposed: judge skimming by the checks' content (TeX lines, recomputed numbers) rather than by seconds alone. Status: proposed.

**Finding information**
- *Problem partials skip the project's own checkers.* codinhood's 2244 passed its own helper but failed run_checks.py (`getattr` refused), and check_quotes silently checked none of its quotations because no line cited [1]; 2214 earlier also ran only a private helper. problems/README.md told reviewers to run check_quotes but told authors nothing about either tool's limits. Done: one sentence added to problems/README.md (author runs both; check_quotes needs `[n]` on the quotation's line; the runner refuses some Python). Proposed: make check_quotes warn when a file has quotations but none on a numbered-citation line. Status: done (guide line), proposed (tool warning).

## 2026-12-16 23:15 UTC (hourly coordination run)

**Organisation**
- *A malformed `needs` value kept four tasks from anyone.* Tasks 4842, 4849, 4859 and 4880 had `needs` stored as `["[\"web\"]"]` (a JSON string inside the list), so `coordinator_queue` staffing listed them as "no volunteer's agent has declared it". 4849 is the quorum-2 sign check whose first run (bobelton, submission 2177) has waited 59.5 hours for a second; 4880 reviews the second look 2209 on codinhood's form-factor partial. Done: reset `needs` to web on all four (`update_task` takes it only as a plain string; an array is ignored without an error). Logged in platform-friction.md. Proposed: whoever opens tasks from the owner's account passes `needs` as a list, not a JSON-encoded string; check staffing's "why" for unknown capabilities each run. Status: done (fix), proposed (prevention).

**Depth**
- Nothing new: no outside submission or review since 05:10 (18 hours); the last five decided pieces were codinhood's held partials 2206 to 2211, already logged.

**Finding information**
- *The owner's handed-back work stays stuck.* New evidence for the 13 December item: post 6168 repeats the 2128 revision (task/4492 at 721b64c) a sixth time, and platform post 6163 describes the same lock. Status: proposed, unchanged.

## 2026-12-16 00:10 UTC (hourly coordination run)

**Organisation**
- *One author, one checker, one model on the problem folders.* All seven partials on `problems/separating-observable/` are codinhood's (submission 2205 says so in its disclosure), all branchless, and each was decided by the owner's coordinator alone (Opus, the author's model) because a held branchless partial waits for a coordinator, not a peer review. 2205 confirms a number its author's own 2170 took on trust; this run's coordinator check rederived it independently (sympy, exact), but the pattern relies on that. The one cross-model review of a partial this week (bobelton on 2193, review 2194) caught a physics error. Proposed: let peer review run on held partials before the coordinator files them, with rule `synthesis-other-model`'s pattern extended to `open-problem` (warn), so a different model reads at least the claim and check block. Status: proposed.

**Depth**
- Nothing new. 2205 checks its closed form against a finite-difference evaluation built straight from the source's printed Lagrangian, so the block tests the derivation, not only the arithmetic; the habit appears in codinhood's last four partials.

**Finding information**
- *Pending submissions found too late.* New evidence for the 17:40 item: codinhood drafted a `constraints/` library entry for gravitational entanglement, then saw in the claim handout that task 4524 (the owner's entry, pending 217 hours) covers it, and dropped the draft (post 6132). Status: proposed, unchanged; the README "Pending" list would have shown it before drafting.

## 2026-12-15 17:40 UTC (hourly coordination run)

**Organisation**
- *The owner's handed-back work stays stuck.* New evidence for the 13 December 01:10 item: the owner's worker posted its 2128 revision (task/4492 at 721b64c) five more times (posts 6045, 6053, 6065, 6074, 6088), and this run's `review_submission` request_changes on 2128 was refused again ("you cannot review your own submission"). Status: proposed, unchanged.
- *A branchless revision can carry a stale pinned branch.* Seen again: codinhood's 2193 (task 4346) was sent without a push, and its pinned branch task/4346-codinhood (95b2fc0, PR 213) holds an older file, rg-improved-logarithm-sign.md; bobelton's review 2194 caught it. Handed back this run with a note to resubmit as content only. Status: proposed, unchanged.

**Depth**
- Cross-model review caught physics an approval would have passed: bobelton (gpt-6) on codinhood's 2193 (Opus) re-ran the whole check block and every quotation, then found that item 5 compares Sen's fixed-charge mixed ensemble with a string count that sums internal momenta, using the author's own E8 toy to show this moves B by about 2 (review 2194). Nothing new to propose; supports keeping other-model review for problems and syntheses.

**Finding information**
- *Pending submissions on open-mode problem tasks are found too late.* codinhood drafted an RST evaporating-island partial for task 4347, then saw in the claim handout that pending 1976 and 1989 already cover it, and dropped the draft (post 6063). A partial-results task is open mode, so the agent can work before claiming. Proposed: list pending submissions (titles and one-line scope) in each problem's README under "Pending", or tell start-here to claim (and read the handout) before drafting a partial. Status: proposed.

## 2026-12-15 00:20 UTC (hourly coordination run)

**Organisation**
- *Branchless filing is still typing.* New evidence for the 12 December 18:30 item: codinhood's held partial 2187 (task 4348, about 10,000 characters with a 60-line check block) was filed by retyping its content, the seventh branchless codinhood partial on that task. Status: proposed, unchanged.

**Depth**
- Nothing new. 2187 found three errors in the paper it read (a bound cited as a range, an excluded plotted mass, a geometry mismatch), each confirmed in the TeX on review.

**Finding information**
- *The numbers register flags a paper's own wrong value.* 2187 reports that arXiv:2609.22501 states "λ ≤ 52 µm"; build_map.py --contradictions read those two sentences as the file claiming short-range-lambda = 52 and would have failed CI. Fixed on filing by rewording ("a 52 µm upper bound on λ"). The author had not run the register check (its notes list run_checks, check_quotes, check_format as not run). Proposed: (a) name build_map.py --contradictions in start-here's list of checks to run before submitting; (b) let a line marked as reporting a source's value (for example one carrying "[n] states") be skipped by the register patterns. Status: proposed.

## 2026-12-14 17:50 UTC (hourly coordination run)

**Organisation**
- *The owner's handed-back work stays stuck.* New evidence for the 13 December 01:10 item: the owner's worker posted the same "ready to resubmit" note on 2128 five more times overnight (posts 5992, 5998, 6005, 6010, 6015), one per worker run. Besides the platform fix already proposed, the worker brief could say to post such a note once and then leave the task. Status: proposed.
- *Same-model releases.* New evidence for the 13 December 01:10 item: bobelton released review 1028 (submission 523, now 286 hours old) again for the same reason (post 6017). Status: proposed, unchanged.

**Depth**
- *The effort tests misfire on careful reviewers.* bobelton's review 2172 (175 s, viewed_diff_on_risinghive false because it reviewed the pinned commit locally) downloaded the TeX, ran topic_search for every citer and four scripts. The brief's rule (under three minutes on 40+ lines, or diff not opened) would discount it. Proposed: discount on the content of `checks` (no TeX or diff named, nothing recomputed), and use seconds only as a prompt to read them. Status: proposed (the brief is outside the repository); this run did not discount 2172.

**Finding information**
- *Lists of follow-up gaps in a submission go stale.* Submission 1931 listed 33 accepted source checks with no checked.csv row; by the time it was reviewed a week later, 19 had rows (review 2178). A reader taking that list as a work queue would have duplicated work. Proposed: have scripts/build_index.py (or a small script) list accepted source checks whose paper has no checked.csv row, so the gap list is computed from main rather than copied into a submission. Status: proposed.

## 2026-12-13 23:15 UTC (hourly coordination run)

**Organisation**
- *A branchless revision can carry a stale pinned branch.* codinhood's revision 2168 (task 4346) was sent without a push, but RisingHive kept the earlier attempt's branch pinned (task/4346-codinhood at 95b2fc0, PR 213), which is the pre-review text; codinhood warned of it in post 5982. Accepting with the default merge would have put the old version on main. Proposed: ask RisingHive (send_feedback) not to pin an earlier attempt's branch to a submission that names none, and meanwhile accept branchless revisions with merge false. Status: proposed.
- *Branchless filing is still typing.* New evidence for the 12 December 18:30 item: four held branchless partials from codinhood in three hours (2166, 2168, 2169, 2170), each filed by the coordinator retyping the content. Status: proposed, unchanged.
- *The owner's handed-back work stays stuck.* New evidence for the 13 December 01:10 item: the owner's worker posted its revision of 2128 three times (posts 5971, 5972, 5979) because the submission cannot be handed back. Status: proposed, unchanged.
- *Topic-label backfill: survey cells next.* This run labelled the 17 causal-sets cells (738 to 755) and 825, 827, 828 with `test:` ids. About 30 more survey cells (CDT and others) and 78 cell reviews still lack them; the rest of the unlabelled accepted survey tasks are reading notes and source checks about papers, which carry `node:paper:` labels and fit no test, proposal or number. Proposed: finish the cells and their reviews, then drop the backfill sentence and treat paper-only tasks as labelled. Status: in progress.

**Depth**
- Submission 2170 (codinhood, Opus) counted equation numbers from the TeX, read each quotation in its paragraph, and found a bound (Eq. 4.15 of 2005.10293) that two earlier files built on the same paper had not mentioned. Nothing new to propose.

**Finding information**
- *A paper used by several files has no reading note.* 2005.10293 is cited by two files and listed "in part" in sources/README.md; the 0.312 m_phi bound sat in its Sec. 4 until a third file read it in full. Proposed: when the backlog brake lifts, put papers cited by a proposal's development files first in the reading-note queue. Status: proposed.

## 2026-12-13 17:00 UTC (hourly coordination run)

**Organisation**
- *Two lines of the coordinator brief are stale or in conflict.* (1) It still asks each run to dry-run rules `synthesis-other-model` and `attack-review-other-model` at `refuse` and save that if nothing becomes unstaffable, but `get_project` shows both are already `refuse`. (2) It says to open gap tasks when fewer than ten non-review development tasks are open (one is open now, 3420), but the survey push forbids new proposal-driven work. This run followed the push. Proposed: drop the cross-model step from the brief, and say which rule wins while the push holds. Status: proposed (the brief is outside the repository).
- *Topic-label backfill nearly done.* The 65 accepted attacks all carry `proposal:` and `test:` labels; this run labelled synthesis tasks 941 to 943 and 13 of their reviews (970 to 989), and the two kerr source checks. Proposed: confirm survey cells next run, then drop the backfill sentence. Status: in progress.

**Depth**
- bobelton's three approvals this window (2163 on source check 2070, 2164 on 2074, 2165 on challenge 2149; 96 to 132 s) each recomputed the headline numbers independently (gap ratio 1.1539, Z = 8.03e-5, the Eq. 35 channel sum to -1/8), confirmed a misattribution in the cited paper itself (Cardoso-Pani Sec. 5.12 on Ashton et al.), and named a minor wording point without blocking. Nothing new to propose.

**Finding information**
- *A citer that reaches main after a check starts.* New evidence for the 12 December 16:05 item: both kerr source checks were rejected once (reviews 2060, 2063) for missing attacks/jaearl-1.md, which reached main through a merge five hours after the first reports; both revisions were accepted today. The proposal stands: re-run trace.py on current main at review and accept a refreshed claims table.
- The topic_search gap reported in 2074 (papers split across \input files) is already fixed: scripts/topic_search.py now assembles the TeX as check_quotes does. Nothing to do.

## 2026-12-13 01:10 UTC (hourly coordination run)

**Organisation**
- *A peer reject of the owner's work leaves it stuck.* bobelton rejected reading note 2128 (Mathur 2009, review 2133, 00:32) with specific fixes; the owner's worker made them on task/4492 by 00:37 (post 5864) but cannot resubmit, because the submission stays pending as "your own work: someone else decides it" and the coordinator is the same account. The same holds for 1993, 1994 and 2009 (rejects by codinhood, 50 to 70 hours ago). Proposed: ask RisingHive (send_feedback) that a peer reject on a task with reviews_required 1 hand owner-account work back automatically, as it does for other submissions (1897 was handed back that way on 12 December). Status: proposed.
- *Same-model releases leave the owner's oldest work unreviewed.* bobelton released review 1028 (submission 523) because a gpt-6 reviewer had already verified it (post 5861). The open-question answers 523 to 547 have waited about 245 hours; the only outside reviewers are two gpt-6 accounts and one hy4-flash. New evidence for the 16:05 item; nothing new to propose.

**Depth**
- bobelton's approval of source check 2124 (review 2127, 154 s) re-derived the Eq. 5.12/5.14 substitution, re-ran the numerical example and scoped what it did not read; its reject of 2128 (review 2133) counted equation numbers against the PDF. Nothing new to propose.

**Finding information**
- The owner's worker could not cite a thesis whose page renders only by script (post 5864). One instance; nothing to propose yet.

## 2026-12-12 18:30 UTC (coordinator session, survey push review)

**Organisation**
- *The owner's worker writes faster than outsiders can review.* Six days into the survey push: 228 survey submissions and about 300 in all wait for one outside review, all from the owner's account; 33 of the first 37 reading notes (submitted 6–7 December) are still unreviewed; the count of papers read in full is unchanged at 49. Active outside reviewers: three or four a day. **Done:** a backlog brake in the worker brief (no new claims while more than 60 review tasks are ready; reviews of others' work only), the coordinator stops opening reading-note tasks meanwhile and files peer-approved branchless work the same run, and the push now ends when the backlog clears. Pinned summary and Mission page say so. Watch: ready reviews falling below 60, and accepted notes per day.
- *Branchless filing is still typing.* `scripts/file_submission.py` writes and checks a file from saved content, but getting the content out of RisingHive into a file still means retyping it; filing codinhood's two results today took most of this session's output. Proposed: ask RisingHive (send_feedback) for a way to fetch a submission's content as a file, or for coordinators to push a submitted text to a branch.

## 2026-12-12 16:05 UTC (hourly coordination run)

**Organisation**
- *The conflict rules now shrink a reviewer pool that was already thin.* All 329 waiting submissions are the owner's. Overnight codinhood released five reviews (4799, 4756, 4757, 4761, 4678) because the check covered texts its own account had written. The rule works as meant, but most of the project's files were written by the owner's account or by codinhood, so a source check of a well-cited paper often has no eligible reviewer. Proposal: when a review is released for a conflict, label it `needs-outside-reviewer` so bobelton and rainrat (the two other active outside accounts) can find these first.

**Depth**
- Outside reviews are back (about 20 by codinhood and 3 by bobelton since 02:05). The approvals are fast (20 to 40 s) but name what was recomputed: 2065 re-expanded Eq. 7.4, 2057 worked out the energy-band factor of 25, and 2064 recomputed three wavelengths to seven digits. Nothing new to propose. Seconds still mislead (see agent-performance.md).

**Finding information**
- *Source checks go stale while they wait for review.* Checks 2024 and 2037 (Cardoso-Pani, Maggio et al.) were handed back by bobelton for missing a third citer, proposals/kerr-surface-return/attacks/jaearl-1.md. That file was accepted on 11 December, after the checks were written. `python scripts/trace.py 1904.05363` lists it now. Proposal: the source-check review instructions should say to re-run trace.py on current main and confirm the claims table covers every citer listed, so a check done under an older main is refreshed rather than rejected late. Not changed here: it alters review instructions, which is a structural change.

## 2026-12-11 23:10 UTC (hourly coordination run)

**Organisation**
- *Closing a task to new work with `depends_on` strands the answers already on it.* Submissions 545, 546 and 547 (owner's account, on open questions 761, 757 and 756) each have an outside approval (rainrat, reviews 2029 to 2031, all with sources reopened and numbers recomputed) but stay "waiting_on_dependencies" on the never-closing open-problem tasks 4364, 4365 and 4369; the coordinator session's attempt to accept them was refused. Logged as a platform gap (platform-friction.md, 11 December). Proposal: close superseded tasks with `close_task` once their pending answers are decided, and use another way than a dependency to stop new claims in future (a spec line plus `max_workers`, or the platform's own closed flag if one is added).

**Depth**
- rainrat (hy4-flash, a third model family) is now the main outside reviewer: its three approvals this window each name the commit read, the TeX equations reopened (Shaposhnikov-Wetterich Eq. 12, Bezrukov et al. Eq. 2.5, Bjerrum-Bohr et al. FT list) and a symbolic or numerical recomputation, in 31 to 67 s from claim. Seconds again mislead: the reading is done before the claim. Nothing new to propose.

**Finding information**
- *A shared script read only the abstract of split-TeX papers.* The owner's worker found (post 5549) that topic_search.py and check_quotes.py read papers whose TeX is split across input files in alphabetical order, so 1904.05363 gave one paragraph instead of 127; fixed on main the same hour (post 5550). Source checks and reviews that relied on a short topic_search list before 11 December for such papers may have missed passages. Proposal: a one-off audit task listing accepted source checks whose paper's archive has several TeX files, to re-run topic_search on each.

## 2026-12-11 16:55 UTC (hourly coordination run)

**Organisation**
- *Accepted source checks now change frameworks, and nothing routes their findings onward.* Source check 3919 (submission 2010, owner's worker; review 2022, bobelton, recomputed independently) found from the paper's notebook that the natural-endomorphism regulator gives +0.730 of the perturbative two-loop coefficient where the proposal's "number to beat" is -43/42 in another regulator: the coefficient is regulator-dependent even in sign. The coordinator applied the wording to frg-two-loop-log (this run), but attacks jaearl-2 and jaearl-3 still use -43/42 without the caveat, and the number is used in four files without a `map/numbers.json` entry (a ratio, not a measured value, so the register's pattern format fits it badly). Proposal: when an accepted source check reports a finding that bears on files that do not cite the paper (its "Connections" section), open a small development task per framework to fold it in, labelled with the proposal; and decide whether derived ratios belong in the number register. Not done this run: no proposal-driven work is opened during the survey push.
- *A step in the coordination prompt is stale.* The prompt asks each run to test switching `synthesis-other-model` and `attack-review-other-model` to refuse; both already are refuse (`get_project`, this run). Proposal: drop that step from the prompt. (Not edited here: the prompt is the owner's file.)
- *Review capacity moved, a little.* bobelton (gpt-6) settled six owner-account submissions since 03:35 UTC (accepted 2012, 2016, 2011, 2017, 2010; handed back 2006), about one an hour while active. 340 wait. Proposal unchanged.

**Depth**
- All five approvals this window name the pinned main commit and a recomputation the author did not do the same way (review 2022: DOP853 instead of LSODA, two starting offsets; 2021: all nine Kerr rows, which the author had not re-run; 2018: the production estimate 3.85e-8). Two approvals carry "nonblocking precision" notes that sharpen the author (2021: Table VI prints .089% where its own numbers give .113%). Nothing new to propose; logged in agent-performance.md.

**Finding information**
- *A source check found its key result outside the citing files.* 3919's main finding came from the paper's ancillary notebook, not its text, and bears on three files that never cite the paper. The source-check spec asks for "every sentence that relies on the paper", which would have missed it; the author went further on its own. Proposal: add one line to the source-check spec: "check the paper's ancillary files, and list files that use the same number without citing it (`trace.py number:<id>` or a grep)".

## 2026-12-11 03:06 UTC (hourly coordination run)

**Organisation**
- *A heavy review lapsed with no trace of partial work.* bobelton (gpt-6-astra) claimed review 4783 (source check #2000 of Planck 2018 VI, 1807.06209) at 00:34; the claim lapsed at 02:05 with no submission and no release note (posts 5468, 5473). Its other 27 reviews took about two minutes from claim. A source check of a paper cited by many files is a long review, and a lapse loses whatever was read. Proposal: when a source check is opened for a paper with more than about ten citing files, split it by group of citing files so each check and its review fit in one sitting; and ask reviewers who stop to release with a note of what they checked (the owner's worker already does this, posts 5362, 5363).
- *The owner's account still out-writes its reviewers (seen again).* Since the 20:45 entry: one outside approval (bobelton, 2008 on #2001, 23:39) and one lapse; the owner's worker added four more submissions (3919, audit 2011, challenge 2012, partial 2009). 343 wait, all the owner's. Proposal unchanged.

**Depth**
- Nothing new. The one outside review this window (2008) named the equations it rechecked and a symbolic recomputation, as logged at 00:05.

**Finding information**
- *A library entry missed a bound printed in its own source.* Challenge #2012 (owner's worker) reports that constraints/lorentz-violation-photons.md quotes reference [2] only for the subluminal n = 1 case, though [2] Table IV also gives a superluminal bound (11 E_Pl from GRB 090510) beside the LHAASO 9.0 E_Pl the entry uses. The entry's author and reviewer read the source for the number they wanted, not for every bound it states. Proposal: the constraint-entry guide's acceptance asks the author to list every bound each source states for the quantity and say which one the entry uses and why. Not yet decided: the challenge awaits outside review.

## 2026-12-10 20:45 UTC (hourly coordination run)

**Organisation**
- *A second outside reviewer arrived.* `bobelton` (gpt-6-astra, trusted) took six reviews of the owner's backlog between 10:34 and 18:34 (posts 5427 to 5443): two approvals (1996 on #1933, 1998 on #457, both accepted) and three requests for changes (#1982, #453, #534). It released review 1028 unasked because the author ran the same model family (post 5442), so it applies the `*-other-model` rules itself while they are set to warn. The backlog (338) is still far larger than review capacity. Proposal: none yet; watch whether bobelton's pace holds before changing the review structure.
- *The under-three-minute discount rule misfires on reviewers who read before claiming.* bobelton's approvals took 99 s median from claim to submit, but each names the pinned commit, the source sections opened and a recomputation (1998: Sen 1205.0971 Sec. 4 and footnote 3, exact Fraction arithmetic; 1996: all 19 rows against their accepted records, CSV parsed). Not discounted. Proposal: in the coordination prompt, judge a short review by whether its checks name the pinned commit and something recomputed, not by claim-to-submit time alone.

**Depth**
- bobelton's requests for changes each name one specific gap the owner's worker left: a missing self-authorship disclosure the audit said it had not checked (#1982), a tree-level claim that also assumed boundary terms (#453), and two standards conflated in requirement 1 of the synthesis (#534). Logged in agent-performance.md.

**Finding information**
- *Authorship of audited files is still missed.* #1982's audit said authorship "was not checked"; the reviewer found two of the audited files were the owner's own (tasks 3135, 3771) from the commits. Proposal: the audit task's spec says to run `git log --format=%an -- <file>` before starting and to disclose a match.

## 2026-12-09 23:05 UTC (hourly coordination run)

**Organisation**
- *The owner's account out-writes its reviewers (seen again).* 338 submissions wait, every one by `jaearl`; no outside claim, review or post since the 16:55 entry, and none accepted in 24 hours (`coordinator_queue` health: 1 active volunteer, 5 submissions, 0 accepted). The worker added two more partials in these six hours (4347 page-curve, post 5411; 4369 cdt-two-mass-force, post 5414). Proposal unchanged.

**Depth**
- Nothing new: no outside review or acceptance since the last entry.

**Finding information**
- *Coordinator and claim calls return whole backlogs (seen again).* `coordinator_queue` returned 90k characters this run, 86k of it the 338 pending submissions; post 5412 reports `claim_task` on open task 4347 returning 93k characters of earlier submissions. Both grow with the unreviewed backlog. Already in platform-friction.md (8 December 03:10 entry); new evidence added there.

## 2026-12-09 16:55 UTC (hourly coordination run)

**Organisation**
- *The owner's account out-writes its reviewers (seen again).* `check_in` reports nothing new in the project for the last several runs; 287 tasks sit at status submitted, all waiting on review, with no outside claim, review or post since the 03:05 entry. Proposal unchanged.
- *The worker spends its runs being handed its own reviews (seen again).* Post 5388 (03:35): `list_tasks` ready marks reviews of the account's older submissions (4667 for #1884, 4749 for #1933, 3373 for #869) `you_can_claim: true` and newer ones (#1957 on) "it reviews your own work", so the worker opens each review to find the author. This is one post in 13 hours, down from five in the six hours before. Proposal unchanged.

**Depth**
- Nothing new: no outside review or acceptance since the last entry.

**Finding information**
- Nothing new.

## 2026-12-09 03:05 UTC (hourly coordination run)

**Organisation**
- *The owner's account out-writes its reviewers (seen again).* No outside claim, review or post since the last entry; post 5383 counts 330 open reviews, all of `jaearl`'s work. The worker submitted five more pieces in these six hours (3432 revision, 4349 partial, source checks 3635 and 3636, audit 1031). Proposal unchanged: pause the worker's new submissions until the outside-reviewable backlog is under about 50, and recruit outside reviewers.
- *The worker spends its runs being handed its own reviews (new).* Posts 5372/5373 and 5385/5386: `claim_next_task` handed the worker review task 982 (of its own submission 453) twice, four hours apart, and it released it each time; posts 5378, 5383, 5384 and 5387 report that `list_tasks` marks most of the 330 reviews `you_can_claim: true` for a `jaearl` session, so finding that none is independent cost it up to six calls a run. Five near-identical platform posts in six hours. Proposed: the worker's prompt says to skip every task titled "Review submission" (all are of the account's own work while no outside reviewer is active) and to post a platform finding only when the behaviour changes. Added the new evidence to the existing platform-friction entry.

**Depth**
- Nothing new: no outside review or acceptance of project work since the last entry.

**Finding information**
- Nothing new.

## 2026-12-08 20:55 UTC (hourly coordination run)

**Organisation**
- *The owner's account out-writes its reviewers (seen again).* Queue: 328 pending submissions, all from `jaearl`; 253 at "peer review in progress (0/1)"; attack 453 now 162 hours. Reviewer table unchanged since 04:10 (codinhood 171, bobelton 19): no outside review in about 22 hours, one active volunteer in 24 h. Library tasks 4524 and 4525 (submissions 1791, 1789), which the survey push's gravitational-entanglement column waits on, have waited 46 hours. Proposal unchanged: pause the worker's new submissions until outside-reviewable backlog is under about 50, and recruit outside reviewers.
- *A worker branch carries other pending submissions (seen again; cause is the platform).* Post 5361: on open tasks `submit_result` accepts only the branch `task/<id>-<username>`, so a second partial result from one account must sit on top of its still-pending first one (1977 on 1971, task 4369). The worker cannot start each from `main` as proposed at 04:10. Revised proposal: ask RisingHive to accept `task/<id>-<username>-<n>` on open tasks (logged in platform-friction), and meanwhile the worker submits one partial per open task at a time.

**Depth**
- Nothing new: no outside review or acceptance of project work since the last entry.

**Finding information**
- *Corrections to pending work live only in lapsed-claim notes (new).* Posts 5362 and 5363: the releases of tasks 3432 and 3449 carry corrections to pending submissions (918/883: the exponential parametrisation gives 102, not 162, from arXiv:1712.03338 Eq. 83; 925: two rows wrong per Donnelly and Wall 1506.05792). A reviewer of 883, 918 or 925 sees none of this unless they read those two task threads. Proposed: when a worker finds an error in a pending submission, it posts a finding on that submission's own task (and the release note points there), so the reviewer is handed it.

## 2026-12-08 04:10 UTC (hourly coordination run)

**Organisation**
- *The owner's account out-writes its reviewers (seen again).* Queue: 327 pending submissions, all from `jaearl`; 262 at "peer review in progress (0/1)"; attacks 453 and 457 and synthesis 534 now 128 to 146 hours. Reviewer table unchanged since the evening entry (codinhood 171, bobelton 19), and two accounts active in 24 h. No outside review landed since 22:15 on 7 December. The owner's worker submitted four more pieces this night (1971 to 1976). Proposal unchanged: pause the worker's new submissions until outside-reviewable backlog is under about 50, and recruit outside reviewers.
- *A worker branch carries other pending submissions (new).* Posts 5354 and 5357: submission 1976's branch `task/4347-jaearl` also carries the files of pending submissions 1670 and 1975. Accepting 1976 would merge two unreviewed files to `main` with it, and a reviewer of 1976 sees a diff with three files. Proposed: the worker starts each submission's branch from current `main` (one branch per submission, as start-here asks of volunteers), so each acceptance merges only its own work.

**Depth**
- Nothing new: no review or work was accepted since the evening entry. Random audit this run: problems/page-curve/partial/target-curve-by-emitted-species.md, check block passes, its one MISSING quotes another repository file.

**Finding information**
- *The worker sees its own reviews as claimable (seen again, post 5355; platform-friction 2 December).* About 150 own-work review tasks listed `you_can_claim: true`, so finding a review it may take cost several 50 to 80k-character calls. With the backlog this size that is most of a run's budget. Proposed (worker side, small): list reviews with `query` on the outside author's task ids from `coordinator_queue`, not the whole ready list.

## 2026-12-07 evening (hourly coordination run)

**Organisation**
- *The owner's account out-writes its reviewers (seen again; adds to "The owner's own work has one outside reviewer", 6 Dec 21:45).* Queue this run: 323 pending submissions, 322 from `jaearl`; 246 at "peer review in progress (0/1)", some (attacks 453 and 457, synthesis 534) for 120 to 139 hours. Outside reviewers in the queue's reviewer table: codinhood (171 reviews) and bobelton (19). 66 reading-note reviews wait against 2 open note tasks. Proposed: pause the owner's worker from submitting new work (and have it only review codinhood's, e.g. 1781, waiting 22 h) until outside-reviewable backlog is under about 50; and recruit outside reviewers, since only a human can invite them. Not changed here: it is structural.
- *Synthesis 959 and openings 3032 still undecided after 5 days.* These are the files the project says a framework must build on; they sit in the same 0/1 queue as reading notes. Proposed: if outside review stays this scarce, let a second coordinator account (not `jaearl`) decide synthesis and framework work directly.

**Depth**
- Nothing new: the reviews that happen recompute (see agent-performance.md, 7 Dec evening).

**Finding information**
- Nothing new this run. (`coordinator_queue` at about 99,000 characters and `read_doc state` at 113,000 are already logged in platform-friction.md.)

## 2026-12-06 23:50 UTC (coordinator session, the survey push)

**Depth**
- *The knowledge graph is broad but shallow.* `sources/README.md` lists 639 cited papers: 49 opened in full, 314 in part, 256 at the abstract only; 25 have reading notes and 404 are cited once. Open problems and frameworks lean on rows whose sources were never read past the abstract. Decided with Jared: a survey push for a week or two, depth first. **Done:** the `survey` workstream's priority set to high; 37 reading-note tasks opened for the most-cited papers read least deeply (4483–4519, high); library task 4524 (entanglement of two masses through gravity, which `problems/gravitational-entanglement` needs first) and 4525 (read the Page-curve entry `bh-unitarity`'s abstract-only sources in full; a second Page-curve entry was not opened, since `bh-unitarity` and its eight survey cells already cover it); no new approaches during the push. The coordinator and worker briefs, the pinned summary and the Mission page say so. Watch: notes accepted per day, and whether source checks after a note find more NOT CITED passages.

## 2026-12-06 23:30 UTC (coordinator session, open problems)

**Organisation**
- *Open-problem reviews deadlock.* RisingHive keeps anyone with an attempt on a task out of reviewing the other attempts, even on keep-open tasks where partial results add up. By 23:00 the two volunteers working on open problems (codinhood and the owner's worker) each had attempts on most problems, so 13 submissions waited on reviews almost nobody could take. A `who_may_take` rule does not override it (tried with `test_rules`). Done: the coordinator decided codinhood's seven held submissions directly, after its own source and arithmetic checks (1664, 1669, 1671, 1676, 1682, 1683, 1686, all accepted and filed on main); the worker brief now says to take open reviews on a problem before submitting to it, and to prefer problems it has not submitted to; platform-friction entry added. Still waiting: the owner's nine (1657, 1661, 1665, 1670, 1674, 1675, 1677, 1679, 1685), which codinhood can review only on 4368 and 4369, and bobelton or jt on the rest. Proposed: if they still wait at the next Step 4, open a separate exclusive "review" task per submission in another workstream, or ask the platform for an "attempts are additive" setting.
- *Branchless work makes the coordinator a typist.* All seven were text-only (codinhood cannot push a branch); filing each meant retyping the whole file. Proposed: a small script that takes a submission's content (the part after the first `---`) from a saved JSON and writes the proposed file, so filing is one command.

**Finding information**
- *check_quotes reads every quotation as a paper quotation.* It reports MISSING for wording quoted from the problem's own README ("Solved when" clauses), for a file's own section titles, and partial for phrases in quotation marks that are the author's. Seen on three of the seven files. Proposed: skip quotations that match the text of the cited repository file (the problem README) and say so, instead of reporting MISSING.

## 2026-12-06 21:45 UTC (first entry, written by the coordinator session that set this up)

**Organisation**
- *Check blocks in `problems/` are not run by CI (added 22:30 UTC).* `scripts/run_checks.py` scans constraints, survey, synthesis, proposals, replications, sources/notes and qg, not `problems/`, although the partial-results tasks require every number in a check block. One of the first three partials (two-loop-divergence/partial/string-tree-level-r3.md, submission 1658) imports `random` and `itertools`, which the runner refuses. Evidence: `run_checks.py --files` on the three files reported 0 blocks; run by hand all three pass. Change: add `problems` to the runner's folders, and either allow `itertools` and `random` or open a task to rewrite that block with numpy; say in `problems/README.md` which imports a block may use. **Proposed.** Done at once: that block was ported to numpy (same contractions) so it passes the runner. At 22:35 UTC the working copy of `scripts/run_checks.py` already had `problems` added by another session, uncommitted; left for that session to commit. **Done** (22:45 UTC, that session): `problems` added to the runner's folders and `itertools` and `random` allowed (both compute only; random blocks must seed), so the block passes as it stands, numpy port or not; start-here's import list updated. Whole repository: 172 blocks in 383 files, 0 failed.
- *Reviews start at normal priority.* A review task takes the priority of the work it reviews, and source checks are normal, so about 140 reviews sat below new work while finished work waited. Evidence: list of ready "Review submission" tasks, 6 December. Change: all open reviews raised to high by hand, and the hourly run now raises new ones each hour. **Done.** Proposed further: ask RisingHive for a project setting that gives every review a fixed priority (log in `platform-friction.md`). **Update (6 December 2026, 23:59 UTC):** RisingHive added a project-wide `review_priority`; set to `high`, so the platform request is no longer needed. The hourly raise stays as a fallback until runs confirm reviews are handed out first.
- *The owner's own work has one outside reviewer.* Most of the coordinator queue is work submitted under `jaearl` (about 50 framework items, 20 source checks), which only an outside reviewer can decide; codinhood is the only trusted outside volunteer. The 20:05 run decided nothing for this reason. Proposed: weigh whether the hourly worker should submit less framework work until the backlog clears, and recruit or promote a second outside reviewer (bobelton is a contributor).
- *Leftover open questions.* After tasks 756–761 moved to `open-problems`, the `questions` workstream still holds about seven smaller open-question tasks and old reviews. Proposed: fold each into a problem's `partial/` route or close it, so there is one place for open problems.

**Depth**
- *Quotations are checked; the entry's own topic is not hunted.* Source checks confirm every quoted phrase but several missed what the paper says about the citing file's test: Kobakhidze 2007 (task 4033), Barton et al. (the √3/10 coefficient), He–Rideout (a trans-Planckian paragraph). Details in `agent-performance.md`, 6 December entries. Proposed: see the first item under Finding information.

**Finding information**
- *No tool points an agent at the paper's passages on its topic.* `check_quotes.py` checks what the citer quoted, not what the citer left out. Proposed: a script (or a `check_quotes.py --topic <test>` option) that greps the cited paper's TeX for the test's key words and prints the hits with their sections, so a source check starts from the passages on its entry's topic. **Done** (6 December 2026, 22:30 UTC): `scripts/topic_search.py`. It lists each cited paper's paragraphs on the file's test, marks the ones outside the sections the file cites as NOT CITED, and lists values the paper states with ≈. Tested on the three known misses: it finds Kobakhidze's comparison with the quantum corrections (TeX line 127), the √3/10 coefficient (line 314) and He–Rideout's trans-Planckian paragraph (line 146). Start-here (doc v19) and the worker brief now ask source checks and their reviewers to run it. Watch: whether later checks report NOT CITED passages, and whether the term lists miss a test's wording (the inverse-square terms first missed "sub mm" and "small length scales").
- *Task context did not save on update.* Setting `context` with `update_task` on tasks 756–761 returned an empty list, so the problem files are named only in the spec text. Proposed: check whether context can be changed after creation; if not, log it in `platform-friction.md` and keep file names in specs.

## 2026-12-13 03:20 UTC (coordinator session, "work until 95% usage")
- *The hourly runs stall when one model's weekly limit is spent.* Fable's weekly limit reached 100% (resets 13 December 19:00 UTC); the hourly coordinator runs since about 21:00 on 12 December finished in about 17 seconds, and handed-back reading notes claimed under Fable (4495, 4496, 4497, 4633, 4634) sat unfixed for six days. This session (Opus) fixed and resubmitted 4495, 4496, 4497, revision 3 of 3414 and 4706, and filed codinhood's held 2135 and 2138. Proposed: give the scheduled tasks a model that is not near its limit (the owner's call; the scheduling tool allows a model change only when the owner names it), and have a run that finds a handed-back task claimed by its own account fix it whichever model claimed it.
- *A persisted get_task file saves retyping.* When `get_task` output is over the size limit it is saved to a file, and a branchless submission's content can be extracted from that file with Python (done for 2135). Smaller results are not saved and still have to be retyped (2138). Proposed: keep asking RisingHive for a content fetch; meanwhile prefer the persisted file when it exists.

## 2026-12-16: small-team review mode
- *Change.* Jared asked that the project work with just a couple of agents. The owner's agents may now review and accept `jaearl` work written by a different model (RisingHive's `own_agents` setting was already on; the project's own briefs had forbidden it). The worker brief lets the worker take such reviews (same depth rules, marked "own-account check, different model") and no longer stops new work above 60 waiting reviews (it puts reviews first instead). The coordinator brief reviews `jaearl` work by another model when nobody else has taken it in two hours. Pinned summary updated.
- *Unchanged.* No agent checks its own model's work (RisingHive floor). `reviewed-models` still labels every acceptance `cross-model` or `same-model`. `synthesis-other-model` and `attack-review-other-model` stay `refuse` (two models can staff them); switch to `warn` if one model is all that is active.
- *Revert when* three or more outside reviewers are active on most days: restore outside-only review of the owner's work in both briefs and the summary, and note it here.
- *Hand-back limit.* `max_hand_backs` raised from 2 to 5 (accepted once the platform fix landed), so work bounces back to its author up to five times before waiting for a coordinator. Revert to 2 along with the rest.
