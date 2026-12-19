# Codex frame test: math grade 3 (Lemay approved 2026-12-03, "yes do it")

One course, one layer: Codex reads the course frame of math-grade-3, its own triage sorts the FIRM findings,
the fix pool applies the align edits in a PR, Codex re-reads. Up to 3 read-fix rounds, stop at PASS.
Claude then does the final read from the cloud and judges Codex's quality. Arts and Music stays out.

Needs main at or after PR 451 (frame line kind, `--only frame`).

## Steps on the PC (S:\CurioClass)
1. Leave any running progression pools alone. Run `python -X utf8 _scratch\codex-night\pc_sync.py`
   (sets local edits aside, fast-forwards to origin/main, copies the runner .py files into _scratch\codex-night\).
   If it refuses because a pool is reading an older checkout, say so and stop.
2. Append the line `frame math-grade-3` to `_scratch\codex-night\frame-reads.txt` (create the file if missing).
3. Run the frame pool as a Windows scheduled task (standing OK for pool tasks), one worker:
   `python -X utf8 _scratch\codex-night\night_reads.py --workers 1 --only frame --no-sync`
   (it reads f1, and on FAIL queues and runs its triage line).
4. On PASS: done; report. On FAIL: when the triage report (`reports\t*-triage-f1-frame-math-grade-3.md`) is
   STATUS: DONE, check `_scratch\codex-night\fix-reads.txt` would gain only frame lines (any other new fix line
   = stop and report), then run `python -X utf8 _scratch\codex-night\fix_pool.py --workers 1` as a scheduled task.
   It opens one PR with auto-merge. Owner findings are not applied: list them for the report.
5. After the fix PR merges: pc_sync again, append `frame math-grade-3` (tag f2), run step 3 again.
   Round 2's triage shares the key `frame-math-grade-3`; if fix_pool makes no new line for it, add
   `fix frame-math-grade-3-r2 <triage report name>` to fix-reads.txt by hand.
6. Stop after PASS or after the 3rd read. Copy every f*/t*/x* report for this test into
   S:\CurioClass\_scratch\codex-frame-test\ and report: each round's STATUS, FIRM/SOFT counts, fix PR links,
   owner findings, wall time per step.
