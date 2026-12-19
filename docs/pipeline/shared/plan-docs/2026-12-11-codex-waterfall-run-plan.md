# Codex waterfall run plan

Dec 11, 2026 · @Lemay

## Summary

At the reset, about 16 Codex lanes run on Lemay-PC, at most two per subject: a units lane and a sections-and-days lane that trails it by one grade. All run on gpt-6.3-astra at xhigh (PR 893). The chain subjects' sections-and-days lanes open once their library K pilot is green.

- **Reset:** not confirmed for today. At 2:22 PM MST the lanes read 2% left, resetting Dec 17 at 7:08 AM MST. Lanes refill on their own; no one needs to watch for it.
- **Pool:** at about 2x units per pool point, about 16 lanes should use a weekly pool in 3 to 4 days. Lanes stop softly at 2% left.

## The waterfall rules

The waterfall has two tiers if key reads run after days, and three if they run before (open question, recommended: after). Kit 17 reads keys before days and then rechecks the items the days touch. The Dec 8 key loop, and Lemay's call for SS grade 5, read them on the printed day pages after days are written, which catches per-child sheet faults. With keys after days, a course's sections and days run in one lane that trails units by one grade.

1. **Units** of course N start when course N-1's units are Codex-read ready (the current serial rule).
2. **Sections and days** of course N start when units of N and N+1 are green (top course: N only), and when course N-1's sections and days are Codex-complete (written and contributor key-read).
3. **Green** comes from Claude's reads: unit final reads, and for sections the key loop on the day pages.

The lag guards against ripple across grades. A fault that a lower layer finds in its own course still sends a fix up and re-reads what sits under it (never align down).

**A stable foundation for the whole run** (Lemay, Dec 11): no Gemini work, and no Claude work beyond the planned green reads (unit final reads, section key loops, day sample reads, and their fix passes). Kits, briefs, progressions, frames and scopes stay frozen. A grade-close retool stop logs its findings for after the run and clears without changing the kit.

## Lanes and workers

There are two lanes per subject at most, one per tier, with no central scheduler. Each lane waits on its own gate and climbs its own grades, so a crash or a stuck unit stays inside one subject. Every lane runs in its own worktree under S:\\CurioClass-lanes.

| Lane | Runner | Starts at | Ready at reset |
| --- | --- | --- | --- |
| Units: CS, health, PE, SEL, ELD | unit\_lanes.py | where each stopped (CS 10, health 6-8, PE 6-8, SEL 9-12, ELD 6-8) | Yes |
| Sections and days: science, ELA, math | codex\_lane.py | K (no recorded key or plan passes yet in K-3; existing work is brought to the current kit) | After the build below |
| Sections and days: social studies | codex\_lane.py | grade 4 days, grade 5 days, then grade 6 | After the build below |
| Sections and days: 7 chain families | unit\_lanes.py, new layer | library K first as the pilot; the others open when it is green, each at its lowest course with units N and N+1 green | After the build below |
| Arts and Music | Gemini | paused for the run | No |

That's 5 unit lanes plus 4 core lanes plus up to 7 chain lanes: about 16 workers once the pilot is green. Unit lanes end as their ladders finish, in about a day.

## What is ready and what must be built

The chain unit lanes are ready now. Everything else needs building before the reset, which the PC reads as Dec 17 at 7:08 AM.

1. **Core lanes brought to the current process** (codex\_lane.py and the course kit): days before the Codex key read, the Dec 8 key-loop prep (keypages, printday, keyprep, a dry pack), no waiting on Claude's pass before going on, and start points that skip green work.
2. **A chain section and day kit:** briefs from data/kits/subjects.csv like the unit kit, plus a section-and-day layer in unit\_lanes.py with the lag gate from chain.py. Codex writes the library K pilot at the reset, and Claude's final read of it is a planned green read.
3. **Unblock from the cloud:** a cleared-keys file on main (data/lanes/cleared.txt) lets the cloud lead clear a waiting lane through a merged PR, with no PC command.
4. **Frozen run:** retool stops log their findings for after the run and clear without changing the kit.

## Bottlenecks and guards

Claude is the limit, not Codex. Every layer turns green only on Claude's reads, so the waterfall moves at the speed of the cloud reads.

| Risk | Guard |
| --- | --- |
| Claude final reads fall behind 16 lanes (about 70K tokens a unit) | One cloud lead thread per layer: unit final reads (as now), section key loops, day sample reads. The lag rule makes lanes wait instead of piling up unread work. |
| Key-loop waits stall a sections lane | The cloud lead clears waits through data/lanes/cleared.txt, and a recorded key pass clears key waits by itself. |
| stamps.csv merge contention with about 16 lane PRs | Per-read stamp files switched on before the restart (PR 809 code); lane PRs auto-merge on the gate. A merge queue comes next if gates still starve. |
| Re-reads waste pool (46% of first reads fail, 82% of second reads fail) | 6.3 Astra writes at xhigh. Revisit a two-read cap after the first day's numbers. |
| Ripple from a lower layer's fix | The one-grade lag. Fixes go up, never down, and delta reads re-green what they touch. |
| The pool runs out before the next reset | The soft stop at 2% left; lanes resume by themselves when it refills. |

## Prep checklist and start

- [x] PR 893: every Codex job on gpt-6.3-astra at xhigh (auto-merges on the gate)
- [x] Core lanes brought to the current process: codex\_lane.py and the course kit (PR 894)
- [x] Chain section and day kit, plus the lane layer and lag gate (PR 894)
- [x] Cleared-keys file and frozen retool stops (PR 894)
- [x] Dry run of each lane's first queue in the cloud, with no model calls
- [x] PC: update the Codex CLI, pull main into every worktree, make the new worktrees, switch on per-read stamp files, finish PRs 850 and 875
- [ ] PC: one scheduled task per lane, started a minute apart

The PC steps run in the PC thread from one typed line, which I'll post once the cloud PRs merge. If the reset lands first, the chain unit lanes start on their own, which is fine.
