# sd-lanes: notes for whoever runs the Codex lanes on this PC

Lanes: `scripts/codex_lane.py run <lane>`, one scheduled task each (`CurioSD-<lane>`), one worktree each under
`S:\CurioClass\_work\lanes\` (`sd-<lane>` for new-work lanes, `retro-<subj>[-<n>]` for retrofit lanes), branch `lane/<lane>`.
State lives in the worktree's `build\lanes\<lane>\` (run.log, usage.csv, WAITING, jobs\). `build\lanes\STOP` is the soft stop.

## Launch

- Every CurioSD task runs `wscript.exe //B //Nologo S:\CurioClass\_scratch\sd-lanes\hidden.vbs <wrapper.cmd> <args>`
  (no console window). hidden.vbs waits for the wrapper, so the task stays Running for the lane's whole life.
- Wrappers: `run-sd-lane.cmd <lane>` (worktree sd-<lane>) and `run-retro-lane.cmd <subj>` (worktree retro-<subj>,
  lane retro-<subj>; e.g. `science-1` -> retro-science-1). Never edit a wrapper while a task that uses it runs.
- New retrofit lane: `git worktree add -b lane/retro-<x> _work\lanes\retro-<x> origin/main`, copy `build\lanes\FROZEN`,
  register the task from `Export-ScheduledTask CurioSD-retro-science` with the arg, working dir and URI swapped.

## Stopping a lane

- Soft (preferred): create `build\lanes\STOP`; the lane ends after its current job. A lane idle in a lead WAIT does
  not see STOP; it is idle, so a hard stop is safe there.
- Hard: `Stop-ScheduledTask` kills only wscript. The cmd wrapper and the `codex_lane.py run <lane>` python keep
  running, orphaned, while the task shows Ready. End the python (and its cmd) by PID: find it with
  `Get-CimInstance Win32_Process -Filter "Name='python.exe'" | ? CommandLine -match 'run <lane>\s*$'`.
  Match the lane name exactly: `retro-science\b` also matches retro-science-1..5.

## Restarting on new main

1. STOP, wait until the task is not Running and no `run <lane>` python is alive.
2. `git fetch origin main; git merge --no-edit origin/main` and CHECK THE EXIT STATUS.
   On a conflict: `git merge --abort`, leave the lane stopped (keep STOP), report. Never restart a lane on a
   half-merged tree: on 2026-12-15 retro-social-studies-1 ran a job on one and could not commit.
3. Push `lane/<lane>` (never --force), remove STOP, `Start-ScheduledTask CurioSD-<lane>`.

Conflict rule (coordinator, 2026-12-15): main wins by whole files, never hunk by hunk. `git merge --no-commit origin/main`,
`git checkout origin/main -- <the course's courses/, docs/courses/, data/plans/ dirs>`, any other conflicted file
taken from origin/main too, check no `<<<<<<<` remains, commit "Merge origin/main (...)", push.

## Permissions (sandbox writes)

On 2026-12-14 seven old sd worktrees had their Codex sandbox writes denied even after `icacls /reset`. A fresh
worktree (old one moved to `sd-<lane>-old`, `git worktree add` on the same branch after detaching the old
one's HEAD, build\ copied over) fixed it. Old worktrees are still at `_work\lanes\sd-*-old` for later cleanup.

## Clearing a failed-job wait (coordinator, 2026-12-15)

To make a unit run again after its job failed, DELETE the key (remove the WAITING file and make sure the key is
not in `build\lanes\<lane>\done.txt`). `codex_lane.py done <lane> <key>` marks the unit done, and the lane then
skips it for good (that is how social-studies-grade-1 u4 was skipped on 2026-12-15).
