# Token plan: the same quality for fewer tokens (planned 2026-11-10)

Cory, 2026-11-10: token cost is the single biggest limit on growth. Find savings that do not reduce quality. Order and
status: docs/HANDOFF.md (the old ROADMAP "Now" list is in docs/archive/ROADMAP-history-2026-11-11.md). Nothing here is adopted yet; each change must pass the trial below first.

## What the logs show

Measured 2026-11-10 from the usage records of past Curio Class agents (`python scripts/agent_usage.py`; the newest 40
of each kind, medians, all on Opus).

| Agent | Runs | Turns | New context | Re-read context | Output |
|---|---|---|---|---|---|
| Spec | 40 | 25 | 112k | 2.1M | 33k |
| Teaching lens | 33 | 35 | 157k | 3.9M | 35k |
| Play lens | 36 | 43 | 183k | 6.1M | 34k |
| Craft lens | 33 | 48 | 221k | 7.1M | 42k |
| Sensitivity | 32 | 17 | 89k | 1.3M | 15k |
| Merge | 30 | 8 | 68k | 0.7M | 13k |
| Exit check | 15 | 63 | 410k | 10.6M | 57k |
| Finish check | 7 | 76 | 545k | 10.5M | 41k |
| Plan | 16 | 22 | 89k | 2.1M | 19k |
| Claude build (before Codex) | 40 | 165 | 1.03M | 28.1M | 240k |

- **Earlier figures count only new context.** "About 150k a lens" and "an exit check is 90k to 170k"
  (BATCH-BR-LOG.md, MEASURE-FIRST.md, docs/funding/COSTS.md) leave out re-reads. Every turn re-reads the agent's whole
  context. Re-reads are discounted, but there are so many that they are the largest share of a lens.
- **The exit check and the Finish check together cost about as much as all three lenses.**
- **Cost is turns times context size.** An average src.html is 76 KB; an agent that reads it whole carries it through
  every later turn. Lenses end near 180k to 215k of context.

## Changes to try, largest first

1. **Build in value order, and reshape before Build.** The catalog review (docs/agents/CATALOG-REVIEW.md) orders the
   bench and fixes specs early. A tool that is not built, or is fixed at spec, costs nothing downstream.
2. **Script the counting checks.** The standard voice check (repeats, stale lines, first tap, Read, order), lines.json
   against allLines(), art tokens against prompts.json, sizes, network requests, console errors, em dashes and the
   words rules are counting jobs. A script does them the same way every time. This takes most of the Craft lens and
   large parts of the Exit check and Finish check; the agent keeps what needs judgment.
3. **One evidence pack a round.** One script (after the shared audit) bundles the tool, shoots contact sheets of every
   mode and size, runs the scripted checks and lists every on-screen string and spoken line. Lenses and checks read
   the pack and make a few calls of their own, not 25 to 55.
4. **Keep heavy files out of context.** Agents get an outline of src.html and search it; they look at contact sheets,
   and open a single frame only to confirm a lead. Each lens gets the parts of STANDARDS, BASELINE and REFINE it uses.
5. **A spec pre-check for the build-first tier.** About half of Refine findings trace to the spec (MEASURE-FIRST.md).
   One short agent run on "Can it be beaten?", the worked numbers and half-taught codes, before Codex builds.
6. **Model tiers, by trial.** The plan agent and what is left of the Craft lens on Sonnet (merge already is,
   2026-11-06). Teaching, Play, sensitivity and the judgment half of the checks stay on the top model.
7. **A lighter Refine for engine siblings,** only if the counts in existing refine.md files show siblings come out
   cleaner on the engine's parts. Check that with a script before proposing it.
8. **Housekeeping.** Move closed items out of RUNBOOK.md so a new session reads less; correct the cost figures in
   docs/funding/COSTS.md from the table above.

## The quality guard

No change is adopted on argument. Each one runs beside the current flow on the same three tools (from the tools
waiting at Self-check: one K-2, one 3-8, one 9-12). It is kept only if it finds every blocker and should-fix the
current flow finds; anything it misses is fixed in the script or brief and the trial is run again. Record turns,
context and output for both flows here. Estimate before the trial: changes 2 to 4 cut a tool's Claude cost by a third
to a half.

## Not on the table

Dropping a lens, the sensitivity agent, the Exit check or the Finish check; trusting a builder's own report; fewer
frames looked at; anything that BASELINE rules 1, 2 or 5 would not allow.

## Progress (2026-11-10)

**Evidence pack built: scripts/refine_pack.py (helper scripts/refine_pack_lib.py).** Changes 2, 3 and 4.

    python scripts/refine_pack.py <tool-id> <outdir> --port <n> --profile <abs dir> --audit <audit dir>

Writes checks.md (each check PASS, FAIL, LEAD or AGENT), contact sheets (9 to 11 images in place of dozens of frames),
strings.md (every on-screen string and spoken line with line numbers), outline.md (a map of src.html so an agent reads
slices) and a README. Always pass --audit; without it the script runs the audit's sizes and states itself.

- **Really tested by the script:** bundle size, safety scan, network and console, allLines() against lines.json word
  for word, every spoken line in lines.json, art tokens against prompts.json, clips present, em dashes, "Curio" alone,
  kit header, Sound on at load, nothing spoken before the first tap, the repeats counts table, first-tap timing, Read.
- **Lead only (an agent confirms):** kit parts redone by hand, people flags, stale lines after a mode switch, order.
- **Stays with an agent, never marked PASS:** whether a line fits the screen, lines reached only by multi-step play,
  access, privacy wording, safe language, art by eye, clips by ear, and all Teaching and Play judgment.
- **Tested on two tools with recorded Craft findings.** levels-and-pathways (K-2, 49 lines): 15.5 minutes, counts
  table and timings match craft.md, and it re-found craft polish item 3 (Read wired by hand). half-life-dice (grade
  10): 6.9 minutes, counts and timings match. Gaps: lines reached only by multi-round play are listed as "never
  heard" for the agent (11 of 49 on the first tool), and the two blockers craft.md found on half-life-dice were
  already fixed, so the script's checks for them are untested against a failing build.
- **Steps an agent can now cut to "read checks.md, confirm the FAILs and LEADs":** Craft lens steps 1, 3 (the
  word-for-word half), 4, 5, 6; Exit check gate items 6 and 7 and the regression frames; Finish check step 5, the
  counting half of step 3, and frames by contact sheet.
- **Would make it better:** a queue time and mode scope in the kit's voice log (turns two leads into real tests),
  and a check_tools.py that can be imported without running everything.

**Not done yet: the quality guard.** The side-by-side trial on three tools (old flow against pack flow, counting
turns, context and findings) has not run. No pipeline doc points agents at the pack until it passes. Tool building is paused
(the old ROADMAP "The path from here", now in docs/archive/ROADMAP-history-2026-11-22.md); the trial runs at step 5, on the first three tools Refine resumes with,
so it costs no extra builds.

## 2026-11-30: key readers, fixers and Codex lanes

Cory asked whether better prompts can cut token cost and improve quality. **Probably, if they prevent repeat rounds and
long runs. Shorter wording alone should save little.** Cory approved the tests on 2026-11-30. Nothing here has been tested or adopted yet. The sections above are
from 2026-11-10 and cover tool reviews. The order of work is in docs/GREEN-PLAN.md.

### What was measured

Sources: the final usage entry for each message in one session's 656 Claude subagent logs, plus
`build/lanes/*/usage.csv` and `build/sections/*/usage.csv`. The jobs differ in task, model and tools, so these are
patterns, not causes.

- **Repeat rounds.** Six units have 30 recheck reports dated 2026-11-30, and none has passed. The 61 agents started on
  or after 2026-11-29 used 19.3M tokens of new context, 250.7M re-read and 3.06M output. They were picked by date, so
  this isn't the exact cost of the repair.
- **Starting context.** General-purpose agents and forks started at a median of 58k, and workflow agents at 62k. For
  the 651 agents that started above 40k, starting size times later turns comes to about 40% of re-read tokens. That
  isn't 40% of the cost, because re-reads are often discounted. How plan limits count them wasn't checked, nor was
  what fills the 58k. The one Explore run started at 37k. Four Haiku web-fetch agents started at about 4k. No smaller
  worker has been tried.
- **Long runs.** Median re-read was 3.0M for agents with 16 to 30 turns and 13.0M for 61 to 120. Different tasks may
  explain part of that.
- **Codex.** In 249 jobs, input rose in step with output (log-log slope 1.01). That gives no clear sign that splitting
  jobs would save tokens, but it isn't proof. Median uncached input was 521k for lane DATA, 302k for SEC, 178k for DAY
  and 141k for KEY. Most lane input was cached. 23 jobs (20 lane, 3 section) ended at a usage limit.
- **Read bundles.** Only one job ran before bundles began, so there's nothing to compare. L164 stays open.
- **Prompt length.** data.txt, common.txt and plan-data.md come to about 3,200 words, or very roughly 4k to 5k tokens.
  That's about 1% of a median DATA job's uncached input, though it's also re-read every turn.

### What the reports suggest (a first look, not a count)

Only about five matching lines from each of the 30 reports were read, plus part of one report. These faults appeared in
several of them: the key scores something the question doesn't ask for; a right method is missing; a wrong method can
earn credit; one mistake counts twice; the words, materials or forms don't agree. **This doesn't show how common each
fault is, where it began, whether an earlier reader missed it, or how much it cost.** Some may have come from fixes.
Building T1 includes a proper count, by item version.

**Weak spots in the prompts (a judgment):** the same scoring rules are repeated in several long lists; "check every
item" leaves no proof for each item; fixers work from a list of faults and may not recheck the whole linked set; and
nothing says when to stop patching. The "under 60k tokens a day" target in common.txt doesn't say which tokens it
counts.

### Changes to test

| # | Change | How it helps | Expected effect | Proof needed |
|---|---|---|---|---|
| P1 | **Scoring map.** For every point a key scores, the writer records where the child is asked for it, word for word. Also recorded: right methods, results from wrong methods, and which items share a mistake. A script checks that the quoted words are on the printed page or in the directions, and that numeric wrong results differ from the key. | Aims to catch faults the reports keep showing, before a reader starts. Cold readers never see it. Check its effect on page hashes before building it. It can't judge meaning, so cold readers stay. | Could be the largest | Finds known faults in the test set (T1) |
| P2 | **A full check table for every item.** The reader answers the same checks for each item (for example: asked for, every right method, wrong method, scored twice, forms agree, words), each with a yes or no and evidence. The same table covers each set of linked items. | One read may find more, which could mean fewer rounds. | Could be large | More known faults found, without more false alarms |
| P3 | **A two-round limit.** After two failed reads, stop patching wording. Rebuild the whole linked set from its scoring map, then use a new reader. If that fails too, stop and ask Cory. | Stops long runs of rechecks. Science grade 4 unit 1 has 10 recorded runs, and an 11th on hold. | Could be large | Rounds per unit in the trial |
| P4 | **A cheap check first.** A script runs, then a Sonnet or Codex agent checks the maps. It's never the cold reader, and the key's final reader never sees its report. | Cold reads should start on cleaner work. | Medium | Catches and false alarms against T1, and total cost |
| P5 | **Small Claude workers.** A worker with only the tools a job needs, starting from a short job file. | Cuts the starting context re-read every turn. If it saves 30k to 45k a turn, a 20-turn reader re-reads about 0.6M to 0.9M fewer tokens. Re-read tokens cost less, so the real saving is smaller. | Medium, untested | Cory approved the config (2026-11-30), but auto mode denied writing the file, so this waits for Cory. Then one small start test, then the same job both ways |
| P6 | **Files ready and calls grouped.** Scripts make one job packet with only the needed rows and rules. Agents group independent file reads and stop once their checks pass. A cold reader still follows key-read.md's order, and this adds no new way to save its answers. Each brief gives the goal, inputs, files it may change, proof and stop rule. Each rule lives in one place. | Fewer turns, fewer conflicting instructions | Medium | Turns and faults, same job |
| P7 | **The cheapest model and effort that does the job well.** Use scripts for counting, and try smaller models or lower effort on sorting, copying and sweeps. Keep the strongest reader for cold reads until a trial supports changing it. | Saves the strongest model for judgment | Medium, untested | Same work, no drop in T1 results |

**T1, the test set (built first).** Use faults that past reports found and fixes confirmed, with each item as it was
before its fix, plus some clean items. Hide the answers and keep the set outside the repo in
`S:\CurioClass-sources\_calibration\`, as CALIBRATION.md does. Only agents that haven't seen those items or reports may
be tested on them. Set aside some faults that nobody uses while changing a prompt. Try one change at a time and compare
it with today's prompt: blocking faults found, false alarms, turns, and new, re-read and output tokens. **Keep a change
only if it finds every blocking fault today's prompt finds, adds no more false alarms, and lowers the total cost or finds
more faults.** The set will be small, so check the result on a live unit too.

**Not recommended:** telling agents to "be brief", removing scoring or safety rules to shorten a prompt, narrowing the
fault list, passing a unit without a cold read, or lowering the model for final cold reads or sensitivity checks
without test results and Cory's yes. Don't split Codex jobs to save tokens unless a side-by-side test shows it helps.
