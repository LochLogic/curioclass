# Codex run plan, Dec 15 pool

Dec 15, 2026 @Lemay

## Bottom line

This pool can be spent in full, but only in two phases with your review in the middle. Phase A runs every lane flat out to its gate (about 35% of the pool, roughly one day). Phase B spends the rest once you say go at R2.

**Pushback: this run cannot be one unattended push.** Three facts limit it:

- **Every non-core unit plan is green** (all 39 courses). Non-core work left is sections and days, and those are held until each subject has a proof. A plain unit-lane run would sit idle.
- **Every existing core section plan is off its engine.** dayshape v2 flags 100% of plan days in every next-up course (math 2, science 6-7, SS 5, ELA 4-6). The kit tells a day writer to copy an off-engine plan as is, so lanes would add new retrofit debt.
- **R2 stops each core subject after 2 units**, about 6 hours in. The pool sits unused until you have read the R2 reassessment.

So the plan adds one runner step (re-time an untouched section plan before its days), turns each non-core lane's first unit into that subject's proof, and puts the R2 reads on the cloud right behind the lanes so your R2 call can come the same day.

## Where each lane starts

Checked on main and the PR 1326 branch, Dec 15. "Plan days off engine" is dayshape v2 on the existing section plans.

| Lane | First course with missing days | Missing days | Section plans there | Plan days off engine | Start |
| --- | --- | --- | --- | --- | --- |
| Math | Grade 1 is held by its cloud thread (PR 1322); grade 2 | 141 | 33 | 143 of 143 | Grade 2 unit 2 (unit 1 is with the teacher) |
| Science | Grade 6 | 160 | 34 | 142 of 142 | Grade 6 unit 1 |
| Social studies | Grade 5 (55 days written) | 105 | 43 | 131 of 131 | Grade 5, first unit with no days |
| ELA | Grade 4 (38 days written) | 122 | 30 | 119 of 119 | Skills content for 3-5 first, then grade 4 |
| 7 non-core | Their K or K-2 course | all | Some written Dec 12 | all | One proof unit each |
| Electives (6) | Unit plans written (9-16 each) | n/a | n/a | n/a | Nothing for unit lanes; they stay off |

Arts stays out (Gemini's). No lane rewrites a written day: fill mode already skips any day that exists.

## Phase A: every lane to its gate

About 35% of the pool. The lanes run in parallel, and each stops by itself at its gate.

1. **Core lanes (4): R2 units.** For each subject's first 2 units: re-time the unit's section plans under KIT-VERSION 20, then DATA, days, key prep and Codex key read. The lane then stops on a WAITING `r2:<subject>` that only you can lift. Section plans are re-timed only where none of their days exist; a section with written days waits for the retrofit plan.
2. **ELA skills content (Codex, one job per grade 3-5).** Word-part sequence, fluency and cold-read passages, decoding survey and exit items, built to the `skills` engine in ENGINES.md. Written as original text, read by Claude. The ELA lane's grade 4 units wait on this, so it runs first in the ELA lane.
3. **Non-core lanes (7): one proof unit each.** CS, health, PE, SEL, ELD, library and CTE each write their first unit's sections and days in their engine, then stop. That unit is the subject's proof (ENGINES.md: non-core passes R1 and R2 on its own proof). The day hold stays on everything past that unit.
4. **Claude in the cloud, right behind the lanes.** Final reads of each R2 and proof unit as it lands: sections, days and keys. Then one R2 reassessment per subject with the four questions from ENGINES.md (better for a teacher, checker right, cost against estimate, change the engines or not).

If your R2 answer comes later, the lanes sit idle and the pool waits. Nothing is spent on work that might need redoing.

## Phase B: after your go

The rest of the pool, down to the 2% soft floor. Each subject continues only after its own go, so one weak subject does not hold the others.

- **Core subject with a go:** its lane climbs its ladder as before. That means re-timing untouched section plans, then the missing days, DATA, keys, and the one-grade waterfall lag. About 60% of the pool buys about 23 more units, or about 460 days.
- **Non-core subject with a passing proof:** its ONLY day hold lifts, and it goes on like a core lane.
- **A subject told to adjust:** the kit changes first, then the lane restarts under the new KIT-VERSION. Its queue is regenerated, not resumed.
- **The retrofit of about 2,200 written days stays out.** It waits for its own plan with a cost estimate. I can draft that plan during Phase A from the R3 numbers plus the measured Phase A cost per day.

## Cost

These are estimates from the Dec 11-13 measurements (a day costs about 0.12% of the pool all-in, a section about 0.04%, DATA on low about half its Dec 12 cost). Packets go live for the first time in this run, so the first hour replaces these numbers.

| Work | Codex pool | Claude tokens |
| --- | --- | --- |
| Core R2: 8 units, about 160 days | about 21% | about 14M (reads at about 1.7M a unit) |
| Non-core proofs: 7 units, about 70 days | about 9% | about 7M |
| ELA skills content, grades 3-5 | 1-2% | about 1M |
| R2 and proof reassessments | none | about 1M |
| **Phase A total** | **about 32-35%** | **about 23M** |
| Phase B, after your go | about 60% | reads at the same rate |

The Claude side is the real limit on speed. Reads have to keep pace with the lanes for R2 to land the same day, so I run them in waves of up to 20 agents as units finish. At about 23 more units, Phase B still writes only about 2% of the 20,000 days. The cost levers in the Dec 12 review (packets, scripted DATA, bigger batches) matter more than this one run.

## Runner changes before the start

Draft PR 1327, scripts/codex\_lane.py only (runner notes, no kit text, no KIT-VERSION bump), merged after PR 1326.

- **Section re-time job.** A runner note on SEC jobs that re-times a section plan under KIT-VERSION 20. It keeps the plan's days.csv rows, items and sources, and rewrites only parts, role words, `Show:` lines and floors. It applies only when none of that section's days exist. A whole course's plans are re-timed before its first DATA job, so R2 covers sections too.
- **R2 hard stop.** Once a core lane has finished 2 units under KIT-VERSION 20, it waits on `r2:<subject>`. You lift it by a line in data/lanes/cleared.txt, which I add once you say go.
- **Proof mode for non-core lanes.** Each runs its first unit's sections and days, then waits on `proof:<subject>`. This replaces today's ONLY day hold.
- **Stale queues.** A course queue made under an older KIT-VERSION is regenerated, and finished job marks are kept by tag.
- **Math grade 1** is skipped through a SKIP file while its cloud thread holds it.
- **ELA lane** starts after the skills content for grades 3-5 has merged. That content is built by one-off Codex jobs from a spec I've asked the day-structure thread for.

## Restart on the PC

The PC session needs your own typed go in this thread, for example: "Go on the Dec 15 lane restart." Then it runs these steps:

1. Confirm that PR 1326 (KIT-VERSION 20) and the runner PR are merged.
2. Reset lane/science and lane/math (stale math K work, PR 1265) to origin/main, and pull main into every lane worktree under S:\\CurioClass\_work\\lanes.
3. Clear the science `022:pileup` WAITING, and replace the non-core ONLY files with proof mode.
4. Keep FROZEN. Set the soft floor to 2%. Keep gpt-6.3-astra on high, with DATA on low. Leave packets on.
5. Remove the STOP files, including the unit-lanes one by hand, and start the 11 sd tasks. Unit tasks stay off.
6. After the first hour, compare tokens per job with Dec 12-13 (DAY 8.0M, SEC 3.9M, DATA 11-15M). Turn packets off if they cost more.

Arts stays with Gemini throughout.
