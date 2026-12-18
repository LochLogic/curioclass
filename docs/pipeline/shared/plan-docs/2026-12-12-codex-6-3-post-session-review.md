# Codex 6.3 push: post-session review

Dec 12, 2026 · @Lemay

## Summary

The push spent 85% of the weekly Codex pool on 538 jobs in 18 hours (Dec 11, 9 PM to Dec 12, 3 PM MST), and 15% is held back. That is about 0.16% of the pool per job, or roughly 36M input tokens per 1% of pool.

- **What it bought:** about 225 unit plans written and read (six core electives finished), about 150 unit section sets, and about 270 core days (math K, science K, social studies grade 4, ELA K starting).
- **Cost per piece (high effort, all-in):** a unit about 0.13% of pool; a unit's sections about 0.14% (about 0.03% per section); a day about 0.10-0.15%.
- **The day number is the problem.** At that rate 20K days need 20-30 pools. Half a day's cost is the per-unit DATA job (27M tokens in, 35 minutes), not the day writing itself.
- **High effort beat xhigh:** 28-30% less input on writing jobs with no drop in finished work.
- **Peak burn** was 11% an hour with 17 lanes; overnight it ran 2-3% an hour because most lanes were gated or idle.

Cost figures assume the pool charges in proportion to input tokens. The 98% cached share makes that the biggest unknown in this review.

Correction (Dec 12, evening): usage.csv counts a job's fix run twice, because a fix resumes the same Codex thread and the thread's usage is cumulative. The DATA job is 17.1M in, not 26.8M, and other kinds with fix runs are inflated the same way. Per-job and per-day costs below are high by up to a third; the pool totals are not affected. PR 1249 records a commit and pool reading per job, and the next report will separate fix runs.

## Cost by job kind

Unit writing, section writing and days took most of the pool, each about a fifth of all input. The DATA job is the most expensive kind per job by far. Rows are high-effort jobs only; pool share uses 36M input tokens per 1%.

| Job kind | Covers | Jobs | Input per job (M) | Output per job (k) | Minutes | Pool per job | Share of all input |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DATA | one unit's day data | 16 | 26.8 | 68 | 35.0 | 0.74% | 14% |
| KEY | one unit's key prep | 16 | 11.3 | 10 | 8.8 | 0.31% | 6% |
| DAY | 4-6 days (old batch size) | 54 | 8.0 | 20 | 13.7 | 0.22% | 16% |
| CHECKS | one course | 1 | 7.4 | 22 | 13.5 | 0.21% | under 1% |
| UNIT-WRITE | 2 unit plans | 87 | 5.3 | 13 | 8.6 | 0.15% | 22% |
| UNIT-READ1 | 2 unit plans | 83 | 4.2 | 13 | 8.2 | 0.12% | 14% |
| PLAN-READ | a few units' sections | 26 | 4.0 | 11 | 9.5 | 0.11% | 4% |
| SEC | one unit's sections | 129 | 3.9 | 20 | 13.9 | 0.11% | 20% |
| PLAN-FIX | one course | 18 | 3.6 | 14 | 9.7 | 0.10% | 2% |

Shares count xhigh jobs too, so they cover all 3.06B input tokens. Output is under 1% of tokens on every kind: what costs is how many times a job re-reads its context, not what it writes.

Per piece, all-in:

- **Unit plan:** write 2.7M + first read 2.1M, so about 4.8M, or 0.13%.
- **Section:** SEC 3.9M plus a share of plan read and fix, about 5M per unit's sections, or about 0.03% per section.
- **Day:** DAY 1.6M + DATA 1.3-2.7M + KEY 0.6-1.1M per day (the low end for 20-day units, the high end for 10-day kindergarten units). That comes to 3.5-5.5M, or 0.10-0.15% per day.

The morning estimate of 0.05% per day left out the per-unit DATA and KEY jobs, which had barely run by then.

## Effort and quality

High is the right default. It cut input about 30% on writing jobs, and nothing in the quality signals got worse. The first hour on xhigh cost 6% of the pool for 25 jobs (0.24% each); the run on high averaged 0.16%.

| Job kind | xhigh input (M) | High input (M) | Change |
| --- | --- | --- | --- |
| UNIT-WRITE | 7.6 | 5.3 | -30% |
| SEC | 5.4 | 3.9 | -28% |
| PLAN-READ | 4.6 | 4.0 | -13% |
| UNIT-READ1 | 3.9 | 4.2 | +8% |

The xhigh rows are small samples (3 to 26 jobs) from the first two hours, split by clock time.

Quality signals:

- **Codex first reads of unit plans:** 28 of 32 passed (88%), against about 54% on the old 6.2 model.
- **Claude final reads still find real faults.** The 105-unit batch (PR 997) found 58 FIRM faults, mostly gameable keys and timing. The Codex read does not replace the final read.
- **Gate lines after day jobs** stayed near zero in math and social studies. Science K piled up false alarms after its DATA jobs (see below).
- **No true pass rate per job.** The runner logged "ok" for any job that ended, including jobs that stopped with nothing written, before PRs 957 and 1099. So every kind reads 100% ok, which is not a quality measure.

## What broke and what was fixed

Thirteen problems came up. Twelve are fixed in merged code; the stamps.csv contention is worked around. The costly ones were silent: jobs that stopped and were marked done, so work was skipped without anyone seeing it.

| When (MST) | Problem | Cost | Fix |
| --- | --- | --- | --- |
| Dec 12, 1 PM | Science K stopped twice on "pileup" right after DATA jobs: 64 and 113 gate lines, all on older days its next day jobs rewrite | Science idle about 2 hours | PR 1223: DATA lines left out of the pileup count; grade close still gates them |
| Dec 12, 11:40 AM | A restarted lane ignored an open lead stop (science) | One job ran past a pileup | PR 1163: restart re-enters an open stop |
| Dec 12, 11:40 AM | Day-held lanes sat at their finished K course waiting on unit re-reads | Library, CS, CTE idle about 45 min | PR 1163: held lanes pass finished courses and climb grades |
| Dec 12, 10:30 AM | The ONLY file read hyphenated job kinds (PLAN-READ) as course names, so it would have skipped every course | Caught before use | PR 1112 |
| Dec 12, morning | Day job Step 0b demanded a key pass that comes after days under the new plan, so library wrote no days | Library day jobs stopped | PR 1099: step removed; no-write jobs held, not marked done |
| Dec 12, morning | Unit writers filed a "Codex" read of their own unit | About 79 units with no independent Codex read | PR 1041; Claude final reads stay full and cold |
| Dec 12, morning | Core elective lanes saw their courses as "blocked" (no chain anchors outside chain subjects) | Electives unstarted until fixed | PRs 1045, 1058: gate on stamp state |
| Dec 12, early | Codex key jobs had no "Read tool" in the sandbox | Key jobs failed | PR 1039 |
| Dec 11-12, night | Sandbox `python` was LibreOffice's copy (no markdown module), so gates crashed and jobs stopped and were marked done | Silent skipped work in 5 lanes; tags cleared and re-run | PRs 957, 964: full Python copy on S:, `CURIO_JOB_PYTHON` |
| Dec 11, night | Codex launched Chrome inside the sandbox, which crashed | Popups, wasted turns | PR 934: no-browser note |
| Dec 11, night | Editing a running task's .cmd file caused "open health.out" popups | Popups | Rule: never edit a .cmd a running task uses |
| Dec 11, evening | First gate in a cold worktree ran past 30 min and crashed the math and SS lanes | Two lanes down | PR 896: 3-hour gate timeout |
| Dec 10-12 | Lane PRs conflict on stamps.csv, so cloud read PRs restart their 25-min gate | Read PRs slow to merge | Per-read stamp files (stamps.d) |

One data gap is still open: usage.csv has no effort or real result column, so this review splits effort by clock time and cannot measure job pass rates.

## Levers, ranked

Together, levers 1-4 could bring a day from about 0.12% to about 0.04-0.05% of pool, so 20K days would take 8-10 pools instead of 20-30. These are estimates; each lever should be measured on one lane before it goes everywhere.

1. **Shrink the DATA job.** It is 14% of all input and half of a day's cost: 27M in and 35 minutes per unit. Most of what it writes (materials rows, handbacks, ledger rows, print lines) follows from the section plans. Script those and leave Codex only the judgment calls. Target: under 5M per unit, which cuts day cost by about a third.
2. **Fewer turns per job.** With 98% of input cached, each turn re-reads the whole context. Cost tracks turns more than what is written. Hand each job a pre-built packet of exactly the files it needs, run the gate once at the end, and trim the standing preamble. This applies to every kind.
3. **Bigger day batches.** Already in place (PR 1106, 8-12 days per job) but not yet measured. The 2-3M of fixed setup per DAY job spreads over twice as many days.
4. **Script more of key prep.** KEY is 11M per unit. keypages.py already builds printed items and keys from items.csv; move the remaining checks into it.
5. **Try medium effort on read and fix jobs.** Use one lane as an A/B test against high, compared on Claude final-read FIRM counts, not just cost.
6. **Measure how cached tokens count.** Run 10 jobs of one kind with every other lane idle and read the pool change. This tells us whether to cut context size or turn count first.

## Next pool

The pool resets Dec 18 at 7:08 AM MST. Every lane is stopped cleanly. The day hold for the seven non-core subjects stays in place, and nothing is lost: unfinished steps are unmarked and re-run.

State at stop:

- **Math:** kindergarten day 7.4 of 8.3. K finishes early next pool; grade 1 takes about a day of lane time before its days start.
- **Social studies:** grade 4 day 5.3. **Science:** kindergarten unit 3, waiting on a pileup stop to be cleared. **ELA:** kindergarten data, just starting days.
- **Non-core:** sections climbing (library grade 2, CS grade 1, CTE 9-12, K-2 lanes near their last units). Days and data held.
- **Electives:** all six finished their unit plans. PRs 1153, 1164, 1165, 1175, 1183 and 1213 each carry 3 gate scripts for lead review, and their units wait for Claude final reads.

Before the reset (cloud, no Codex tokens):

- [ ] Add effort and true result columns to usage.csv
- [ ] Final-read the elective units and review the 6 elective PRs' gate lines
- [ ] Build the day final-read recipe; about 270 new days plus about 1,500 older K-3 days wait for it
- [ ] Design the scripted DATA job (lever 1) and the job packet (lever 2) for Lemay's go

At the reset (PC):

- [ ] Remove the STOP files (the unit-lanes STOP by hand), clear the science pileup stop, restart lanes
- [ ] Run levers 3, 5 and 6 as measured tests in the first hours

Decisions for Lemay:

- Whether the DATA and packet changes go in before the next pool. They change the kit, which this run kept frozen.
- Whether to lift the day hold on non-core subjects or keep the pool on core days.
- Whether math gets a second day lane, so grade 2 days arrive this school year.
- What the saved 15% is for: measuring levers 5 and 6 now, or keeping it as a buffer.

## Spend since this review (estimate, Dec 12 3 PM to Dec 15 11:40 PM MST)

Since the count above, Codex spent about 3.6 pools (about 12.5-13.3B input tokens), Claude roughly 150-300M tokens, and Gemini perhaps 0.3-0.6B. The Codex figure is the most solid: 1.1 pools were measured from the lane logs, and Lemay counted 2.5 more pools that the logs missed. The Claude and Gemini figures are estimates built from work counts and known rates.

| Who | Work since Dec 12, 3 PM | Tokens | How it was counted |
| --- | --- | --- | --- |
| Codex | 632 lane and retrofit jobs | About 3.6 pools: 1.1 measured (4.27B input, about 98% cached, about 15M output) plus 2.5 that Lemay counted (about 8.3-9.0B input at 33-36M per 1%). Total about 12.5-13.3B input. | Measured. The lane usage.csv files on the PC have a pool reading per job. The old pool ran 15% down to 2% by Dec 12 midnight. The new pool ran 100% down to 2% between Dec 14 7:30 PM and Dec 15 10:50 PM, and math is still running toward 1%. Input may be high by up to a third (fix runs counted twice), but the pool share is not affected. Those logs missed 2.5 pools, which Lemay added on Dec 16. |
| Claude | 2,925 final reads filed: 1,963 day, 446 section, 472 unit, 44 scope or frame. About 20 threads, plus the coordinator and the PC session | About 150-300M, middle estimate 220M (new context plus output) | Estimate. Day and section reads at about 45K a day come to about 90M. Unit reads at about 0.1M each come to about 50M. Thread work (math grade 1 days, day engine design, re-greens, PC orchestration) adds 50-150M. Cached re-reads are not counted: they run about 10-15 times larger (Nov 30 measure in TOKEN-PLAN) but are billed at a discount. |
| Gemini | 9 merged PRs: 108 Arts and Music unit plans (grades 3-5 and 6-8) plus 108 contributor reads, about 19K lines | About 0.3-0.6B input, low confidence | Estimate. It assumes Gemini costs about what Codex does per unit, write plus read (about 4.8M). There is no direct figure, and it runs on its own plan. |

Projected for tonight (Claude, not yet spent): about 15-20M. That covers the science K-3 ladder (8-12M), the rest of the re-green, the PE and health wording pass, and the records sync.
