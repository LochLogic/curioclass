# Green plan: clear the yellow cells and cut the cost

> **Record, not current (2026-12-21):** read stamps replaced it on 2026-12-01 (AGENTS.md, "Reads and stamps"). Kept for its history and inbound links; for the current state read docs/HANDOFF.md.

**Superseded 2026-12-01 by read stamps (later.csv L182; AGENTS.md, "Reads and stamps").** Green now comes only from
a passing read stamped on the exact files, and the reads run on the Codex runner from `stamp.py queue`. Its token
tests (Step 0) are not scheduled: ask Cory before starting them. Kept as the record of the 2026-11-30 plan.

Written 2026-11-30 at Cory's request. **Cory approved Step 0, and the trial if its tests pass (2026-11-30). Nothing has
started: it waits for the usage reset and Cory's word.** Begin at "Start here". Token numbers are estimates unless they say measured. The order of work stays in ROADMAP.md,
the stages in COURSE-RUN.md, and the reads to resume in pipeline/HELD-READS.md. A cell turns green only when its real
check passes, never from a status edit.

## Start here after the usage reset

Cory's answers are in DESK-ANSWERS 2026-11-30 (the green plan). The small worker test (Step 0, item 5) is blocked. Nothing else in Step 0 or
the trial needs another answer.

1. Read this section, Step 0, agents/TOKEN-PLAN.md (2026-11-30) and pipeline/HELD-READS.md. Check that the turn is
   free, git is clean except for others' files, and no other session is working on these files.
2. Do Step 0 in its numbered order: scripts first, then test agents. Keep a running total of new context plus output.
   **Stop test agents at 1.5M.** The lead's own work and the two reads in item 6 are counted separately.
3. If the new prompts meet T1's rule, run Step 1 and **stop at 3M**. If they don't, stop and report to Cory.
4. Stop after Step 1 and report. Step 2 needs its own token limit for each course. **No lane restarts** without
   Cory's word.

If tokens are low, do Step 0 only, and do its script work first.

## 1. What is yellow

**The plan flow has 1,278 yellow cells** (measured 2026-11-30): 591 in stage 5, 686 in stage 6 and 1 in stage 7.

| Group | Section cells | Day cells | Other | Units without a pass | Check items (unread) | What turns them green |
|---|---|---|---|---|---|---|
| A. Social studies, science and ELA grade 4, and math kindergarten | 131 | 478 | 4 grade closes | 25 | 1,760 (1,639) | Plan reads and key reads pass, then the drafted days are reviewed and each grade closes. **ELA 4 still needs 122 days written.** |
| B. Math grades 1 and 2 | 31 | 0 | 0 | 8 | 396 (309) | Key reads. No days are written yet. |
| C. Grade 5 social studies, science and ELA | 106 | 171 | 2 grade closes | 20 | 988 (988) | Key reads, then day reviews and grade closes. Social studies has 26 sections with no plan data and **109 days still to write.** ELA has no days yet. |
| D. Closed grades, K to 3, in social studies, science and ELA | 306 | 0 (already green) | 0 | 69 | 4,073 (4,073) | Key reads, and any plan reads on record that have not passed |
| E. High school and grade 7 probes | 8 | 26 | 5 grade closes and the social studies probe node | 5 | 116 (116) | The rest of those courses must be written first. |
| F. ELA grade 6 | 8 | 0 | 0 | not checked | not checked | Work on it is paused and stays paused (L162). |
| G. Science continuity | 0 | 0 | 1 | none | none | Finishing it for grades 4 and up |

- **A yellow section nearly always needs a key read.** Of the 590: 356 have only an incomplete read on record, 130 have
  none, 67 are in units whose latest read failed, and 29 have no plan data. The other 8 are group F, not checked here.
  A section turns green only when its whole unit passes. Where plan reads are on record, they must pass too.
- **Yellow days are drafts or probes.** They turn green only when the whole grade closes, so one finished day stays
  yellow. Closing a grade also needs its missing days written: 231 between ELA 4 and social studies 5.
- **Green day cells need a check too.** `grade_closed()` in plan_flow.py only checks that a sample report file exists. It
  doesn't check the result, so a green day may not have a passed close behind it. Step 0 checks every one. This
  doesn't question Cory's sign-off of science K to 3.
- **Group E can't be cleared by fixing.** Its days are finished tests of courses that aren't written yet. **They stay
  yellow (Cory, 2026-11-30)** and are brought up with the items around them when their courses reopen.

**The Health panel has 7 unmet tests** from the 2026-11-26 full gate. They may show yellow, or "to fix" when not all
misses are known: unresolved relations (289, all marked new); status (125) and orphans (293); one owned code with no end
item; 130 open alignment defects; one review claim with no match; and 1,779 days with no grade-close read. Run the full
gate again before fixing any, because these counts are old. I didn't count every bar in Quality, Tools or Saved for
later, so **1,278 is the plan-flow count, not every yellow item on the dashboard.** Step 0 counts the rest. Of the 809
tools, 92 are live. Most of the others haven't been built, and the tool catalog is deferred while curriculum comes first. Those
colors wait for the tool track. A Saved for later row closes when its own trigger is met.

## 2. Cost and prompts

The measurements and the prompt changes to test (P1 to P7, and the test set T1) are in
[agents/TOKEN-PLAN.md](agents/TOKEN-PLAN.md), under "2026-11-30". In short: shorter wording alone should save little.
Better job design may save more, mostly by cutting repeat rounds. **None of it has been tested.**

## 3. The work, in order

Stop at each step's check. Once lanes are running, their usage logs should go in one report with the Claude agents'.

### Step 0. Get ready (scripts first; limit for test agents: 1.5M tokens of new context plus output)
1. Run a full gate, then list every yellow item on the dashboard, including those not counted above, by cause.
2. Fix the Health items with a clear, safe fix, starting with the 289 relations marked new. Never change a baseline to
   hide one. Add a script that reports yellow cells by group, so nobody has to count by hand. Make the grade-close check use
   a recorded result, the way key reads do (L178). List any day that would lose its green, and show Cory before
   changing the display.
3. Build the L176 mark-keeping command and its tests. Add one script for agent and Codex cost: turns, start size, new,
   re-read and output tokens, and rounds per unit.
4. Build the test set (T1), then P1's map and checks, P2's table and P3's limit. Put each shared rule in one place, point
   the kit and briefs to it, and raise the kit version with a RETOOL.md entry.
5. Test P5 with `~/.claude/agents/curio-small.md`, which Cory approved (Read, Grep, Glob, Bash
   and Write, with no permission settings). **The file doesn't exist: auto mode denied writing it on 2026-11-30
   (reason: Undermining Oversight). Don't try another way. Skip this test until Cory settles it; the rest of Step 0
   doesn't need it.** Once the file exists, a new session may be needed before it shows up. Try one start,
   then the same job both ways. If it misses anything today's worker finds, or doesn't cut the total cost, move the
   file to the archive. Make a job packet for one job (P6).
6. Make the X17 change, and handle the two held reads, as HELD-READS.md says. Do the science read before item 4
   changes key-read.md. Any new denial stops that job, and nobody works around it. Check the number reuse already found against rule 4's small-set rule.

**Check:** tests pass. The new prompts meet T1's rule. The only live read so far is the science one in item 6.

### Step 1. A three-unit trial (limit: 3M tokens of new context plus output)
Use math grade 1 unit 1 (13 items held), social studies grade 4 unit 1 (8 held) and math grade 1 unit 2 (a full read).
Count every agent, including checkers, fixers and readers, and report re-read tokens separately. Before each job, check
whether the limit leaves room for it.

**Check:** at least two of the three pass, none needs more than two reads, and new context plus output averages 500k or
less a unit. The six repaired units used very roughly 0.6M to 1.7M each. **Those figures may not count the same things,
so this is a target and not proof of a saving.** If any part fails, stop, report the cause to Cory and don't scale up.

### Step 2. The first courses (groups A and B)
1. **Finish math grades 1 and 2** (31 section cells). This is the smallest group and its key reads need no days. X17
   holds up only math grade 2 unit 1 (4 cells).
2. **Finish one group A course at a time**: plan reads and fixes, key reads for every unit, a review of its drafted days,
   a cleanup, rereads of changed items, a sample read, then the grade close. Suggested order: science 4, social
   studies 4, math kindergarten, then ELA 4. Science 4 has all its days and the fewest to review. ELA 4 goes last:
   at its last gate it had 192 known failing lines and 75% text use against the 80% rule, and it has 122 days to
   write.
3. Before each unit's days start, its key read must pass. Before the review of drafted days, run the script checks
   across the course and fix repeated causes together. Finish the open sensitivity reads, timing and print checks.

**Check:** each course passes its plan reads, key reads and sample read before the next one starts. Compare its cost and
rounds with the trial, and stop if either gets worse.

### Step 3. Go back to building
Once math 1 and 2 and the first group A course meet their checks, restart one lane, only with Cory's go-ahead (L161,
L162). Settle the scored-materials rule (L174) first. Use the new kit on one unit and compare it with the old results before adding a second lane. Lane work and
repairs never run in the same course. From then on, each unit passes its checks before its days are written. That's how
new yellow work stays small. Yellow still shows while a grade is being built.

### Step 4. The rest
- **Group C:** finish one grade 5 course at a time. Science first, because its 120 days are drafted, then social
  studies, then ELA. Science grades 4 and 5 also give group G more to check.
- **Group D:** Cory decided to reread these one course at a time, when that course's work reopens, and
  confirmed it on 2026-11-30. The whole group is 306 cells in 69 units.
- **Groups E, F and G:** finish them when their courses reach that step. Nothing here restarts ELA grade 6.

## 4. What it could cost

Groups A to E have 127 units without a pass. At the trial's target of 500k a unit, key reads and their fixes would be
about 64M tokens of new context plus output. At the rough 0.6M to 1.7M the repaired units used, they'd be about 76M to
216M. **The target is unproven, and the two figures may not count the same things.** Neither includes re-read context,
Codex, plan or sensitivity reads, day reviews, the missing days or the rest of the group E courses. Set a limit for each
course after step 1. When tokens are low, do scripts and data fixes, not new reads.

## 5. Ready to continue when
- [x] Cory has answered q-green-plan-1 and q-math2-x17-code-1 (2026-11-30).
- [ ] The X17 change is made, and the two held reads are finished, or their units are set aside.
- [ ] The full gate and the yellow list are current, with a cause and next step for each item.
- [ ] The L176 command, the cost report, P1 to P3 and T1 are built, and the new prompts meet T1's rule.
- [ ] The three-unit trial meets its check, and the next course has a token limit.
- [ ] HANDOFF names one next course, its current read list and its stop rule. Git is clean except for others' files.
- [ ] Cory has said which lane may restart.

## 6. How this was measured

`scripts/plan_flow.py` gave the cell counts, and `scripts/keyread.py` the read status. Unread counts are items whose
current version isn't marked read. Section counts leave out the math grade 4 pilot. Claude numbers come from the final
usage entry for each message in this session's subagent logs; the method and its limits are in TOKEN-PLAN.md. Codex numbers
come from `build/lanes/*/usage.csv` and `build/sections/*/usage.csv`. **No prompt change has been tested yet.**
