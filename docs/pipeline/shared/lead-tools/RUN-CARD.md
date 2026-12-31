# Run card: a Codex push, step by step

For the lead session that runs the lanes. Rules and state are in docs/HANDOFF.md; this is only the order of work and the
commands. Work from `S:\CurioClass\_work\claude`, the one signing worktree. Set `PYTHONUTF8=1`.

## Start

1. Check that the pool is really back: `python -X utf8 /s/CurioClass/_scratch/push-status.py` (its number can be stale until
   one job has run). Never start lanes on a guess.
2. Start the lanes in the background: `bash /s/CurioClass/_scratch/lane-restart.sh <lane> <lane> ...`. It clears each STOP
   file, merges `lead/lane-batches` into the lane and starts its task `CurioSD-<lane>`.
3. Core lanes with work: `math-6 math-7 ela biology chemistry social-studies` (World History I)
   `civics us-history-i world-history-ii world-geography-ii`.
4. After math-7 restarts, in `_work/lanes/sd-math-7`: `python -X utf8 scripts/codex_lane.py done math math-grade-7:023b:gate`.
5. Core lanes behind a shut gate: `math-8 algebra-i geometry math` (Algebra II) `physics science` (Earth and Space Science)
   `ela-8 ela-9 ela-10`. Open one only when `scripts/ledger.py gate` passes. Never waive a gate.
6. Watch the processor, the S: drive and memory for the first half hour; ten lanes was the usual load.

## While it runs

- A section that has its last Codex fix waits for the lead's full final read. Use the briefs in this folder
  (final-read-job.md, final-read-extras.md, checkday-add.md), about ten readers at once.
- Hand signed copies back with `HOLD=1 bash /s/CurioClass/_scratch/lane-handover-5.sh <lane> <branch>`. It clears the STOP
  file; put it back if the lane should stay stopped.
- Core courses end at "held" on a filed read. Do not use the signing scripts on them.
- About every three hours, one combined pull request:
  `bash /s/CurioClass/_scratch/batch-all.sh "<lanes to skip>" > /s/CurioClass/_scratch/batch-run.txt`. Name every lane that
  holds unread work (`unread-lane.py` lists it). The script always skips `ela` and the side subjects; bring read ELA 7 work
  into the lead branch first. Keep a batch under about 500 changed lesson pages: 1,014 pages took 62 to 75 minutes, and
  75 is the gate's limit.
- After any fix, run `batch-check.sh` again before pushing. Look at every FAIL.
- Merge main into `lead/lane-batches` after each batch lands.

## Stop

- A STOP file in `_work/lanes/sd-<lane>/build/lanes/<subject>/` ends a lane after its job.
- Then run docs/RESET-CHECKLIST.md.
