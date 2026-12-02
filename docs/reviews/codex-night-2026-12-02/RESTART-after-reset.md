# Restart after the Codex weekly reset

Written 2026-12-02 15:30 MST, when Codex reached 100% of the weekly limit with 0 credits. The weekly window resets on
**2026-12-08 21:48 MST** (2026-12-09 04:48 UTC). The owner's rule after the reset: go at a responsible pace, top-down
work only. The big pools do not come back on their own.

## What is stopped, and how

- Disabled scheduled tasks: CurioReads-prog, CurioReads-other, CurioReads-extra, CurioFix, CurioLane-math, CurioLane-ela,
  CurioSupervisor. Nothing was deleted, and `schtasks /Change /TN <name> /ENABLE` turns any of them back on.
- `_scratch\codex-night\STOP` and `STOP-FIX` are set. STOP ends the read pools and the fix pool; STOP-FIX ends the fix pool.
- Lines that were running when the limit hit had their claims moved to `claims-dead\`. They are open again:
  progression v72 to v75, triage t61, t63 to t67 and t69, and fix x31, x36 to x38, x40 and x56.
- Codex now gets a small TEMP of its own (`_scratch\codex-tmp\<pid>`), set in fix_pool.py, night_reads.py and the
  lane .cmd files. Without it the Windows sandbox stalls when the user Temp folder is large (2026-12-02, about 1 hour).

## Order after the reset (about 4 Codex workers in all, progression and fix work only, no drafting lanes)

0. Check the Codex usage page shows the new week. Make sure nothing else is running Codex.
1. Sync the main checkout, with nothing running: in S:\CurioClass, `git fetch origin main` then
   `git merge --ff-only origin/main`.
2. Bring the fix PRs up to date. This uses no Codex: it merges main and resolves CSVs cell by cell.
   ```
   cd S:\CurioClass
   del _scratch\codex-night\refresh.stamp
   python -X utf8 -c "import sys; sys.argv=['x']; sys.path.insert(0,'_scratch/codex-night'); import fix_pool as fp; fp.refresh_open_prs()"
   ```
   PRs it cannot merge are logged in fix.log as "left for the lead". On 2026-12-02 these were:
   - #303: frame.md files and days.csv
   - #323: ela.csv row e5-narrative, notes changed on both sides
   - #326: ela.csv row e7-text-response-writing, notes changed on both sides
3. Fix pool first, 2 workers. Gate-repair lines run before fix lines (queue order since 2026-12-02).
   - Edit `run-fix.cmd` to `--workers 2`.
   - Delete STOP-FIX and STOP.
   - Run `schtasks /Change /TN CurioFix /ENABLE`, then `schtasks /Run /TN CurioFix`.
   - Watch fix.log. A DENIED line writes STOP-FIX: read the report in `reports\` before you clear it.
4. Re-reads of the merged fix PRs, 2 workers, progression only.
   - Append one line per entry in `rereads-pending.txt` to `progression-reads.txt`. Each line is the text after "->",
     for example `prog science 6`. Take only entries whose PR has merged.
   - Edit `run-prog.cmd` to `--workers 2`.
   - Run `schtasks /Change /TN CurioReads-prog /ENABLE`, then `schtasks /Run /TN CurioReads-prog`.
   - Leave CurioReads-other, CurioReads-extra, both lanes and CurioSupervisor disabled.
5. Remaining triage lines (17 open) run in the read pool after the progression lines. They need
   `night_reads.py --only other`. Start that only when the progression lines are done and usage allows; 2 workers.
6. Stop rule: if Codex weekly use passes about 70% before the week is half over, set STOP and STOP-FIX and wait.

## State at the stop (2026-12-02 15:30 MST)

See the final report in the project thread for the full table. In short:
- Progression: 81 of 90 lines done, all FAIL with findings. Open: v57 and v65 to v68 (Arts and Music, which stay
  untouched) and v72 to v75.
- Triage: 62 of 79 done.
- Fix: 38 of 72 done.
- Repairs queued: #301, #307, #308, #309, #314, #319 and #321. #304 has 2 small cap lines left, which its next gate
  run will queue.
- 18 merged fix PRs are waiting for re-reads (`rereads-pending.txt`).
