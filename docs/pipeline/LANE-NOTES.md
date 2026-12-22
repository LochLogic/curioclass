# Lane notes: costs and PC gotchas

Moved here on 2026-12-17 from the cloud project's notes, so a PC or cloud session can find them in the repo. The
rules for running lanes are in [COURSE-RUN.md](../COURSE-RUN.md) ("The waterfall", "Retrofit lanes", "The lanes");
the start, stop and restart runbook is on the PC (`_scratch\sd-lanes\README.md`, copied to
[shared/pc-sd-lanes/](shared/pc-sd-lanes/README.md)), with the Dec 16 end state in `END-STATE-20261216.md` beside it. Plan docs behind these numbers: [shared/plan-docs/](shared/plan-docs/).

## Cost (measured, Dec 11-16)

- Codex (ChatGPT Pro pool, gpt-6.3-astra; high effort, DATA on low): about 33-36M input tokens per 1% of the pool.
- New unit about 0.08-0.25% of the pool; new section about 0.04%; new day 0.10-0.15% all in (DATA was half of it;
  the scripted prefill and low effort cut it); retrofit about 0.2% a unit (0.02-0.04% a day).
- Claude reads: about 1.3M tokens per two retrofit units; about 45K a day for a section-and-day final read.
- The Dec 15 run used 92% of the pool by 17:18 MST (late burn 1.5-3% an hour).
- Live Codex usage: `_work\lanes\*\build\lanes\*\usage.csv` on the PC (`pool_left` per job). Claude reads: count
  `stamps.d` by reader. The token tally to Dec 15 is in
  [shared/plan-docs/2026-12-12-codex-6-3-post-session-review.md](shared/plan-docs/2026-12-12-codex-6-3-post-session-review.md).

## PC gotchas

- The Codex sandbox cannot read AppData: the job Python is `_work\tools\python313`, set by `CURIO_JOB_PYTHON`.
- Never edit a `.cmd` file that a running task uses.
- Tasks run hidden through `hidden.vbs` and have AT-LOGON triggers: a logon starts every enabled task.
- `Stop-ScheduledTask` leaves the runner's python alive: end it by PID.
- A fresh worktree fixed sandbox-denied writes when `icacls` did not.
- A per-job TEMP under `_scratch\codex-tmp` avoids TEMP stalls.
- `codex_lane.py done` skips a unit for good; deleting its WAITING key reruns it.
- The waterfall wait ignores done.txt: it opens only when all unit plans of the course and the next band are green.
- Lanes have retitled headings on green days: watch lane diffs on green days.
- The runner exits after a lead clears a `:stopped` wait: restart it (a fix is still owed).
- The soft floor is the PC's user env `CURIO_SOFT_FLOOR` (1 since Dec 15 22:35 MST); the burn (Dec 19 to 21) ran
  the non-core lanes at a higher floor (30, later 10, through the per-lane wrapper) so math and ELA kept the rest. Check the PC, not main.
- Burn result (Dec 19 to 21): Claude's final-read first-pass rate since Dec 20 was about 61 percent against a 57.3
  percent baseline (`scripts/firstpass.py --since 2026-12-20`); the misses and their counts are
  docs/reviews/post-burn-backlog-2026-12-21.md, section E.
- `CURIO_AHEAD=N` caps a lane at N written sections not yet green (SEC, DATA, DAY wait on `ahead:<lane>`, R2 units
  exempt); unset or 0 is no cap. It clears itself as reads land on main.
- `CURIO_LANE_READS=1` (or a comma list of lanes) runs the Codex contributor read in the lane after each SEC job and
  each section's last DAY job, with one fix round and one re-read on a FAIL; reports land as
  docs/reviews/<course>/stamp-read-lane-*.md and the queue for Claude in build/lanes/<lane>/read-queue.txt. The
  first start back-fills the lane's written sections. `CURIO_DAY_REWRITE=1` rewrites written days whose section
  plan or parts/items rows changed after they were written (day-plans.json), outside the ahead cap. Both: add a
  `set "CURIO_LANE_READS=1"` / `set "CURIO_DAY_REWRITE=1"` line to the lane .cmd while its task is stopped.
- Restart = `Enable-ScheduledTask` then `Start-ScheduledTask`, on the owner's word only, after merging main per the
  PC README.
- Git through the cloud's folder access to the PC triggers delete prompts: run git and commands through a Remote
  Control session on the PC; folder access is for reading and copying files.
- Final reads stay in the cloud: the gate trusts only GitHub-verified Claude-signed commits.
