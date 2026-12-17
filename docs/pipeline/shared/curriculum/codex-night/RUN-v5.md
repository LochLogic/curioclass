# Codex reads, runner v5 (2026-12-02): gradual restart, progressions first

v5 = v4 plus two things:
- `hold.txt`: line tags the runner skips without renumbering anything. Delete a tag to release it.
- **Start-up sync:** before any line runs, the runner does `git fetch origin main` and `git merge --ff-only origin/main`
  in `S:\CurioClass`. If the checkout is not on main, or main cannot fast-forward, it logs why in run.log and does not
  start. `--no-sync` skips it. Nobody needs to pull by hand before a run.
- **Triage lines** (`t`, `triage-reads.txt`, run by the other pool ahead of plan reads): every FAIL plan or
  progression read appends `triage <report>`; a fresh session sorts each FIRM finding into align / owner / stale /
  disagree with exact edits, into `reports\tNN-triage-<report>`. It edits nothing else.

## Already done on the PC (by Claude)
- `night_reads.py` (v5) and `hold.txt` copied into `S:\CurioClass\_scratch\codex-night\` (v4 kept as `night_reads-v4.py.bak`).
- `origin/main` fetched to #140; the runner's start-up sync finishes the merge.
- `STOP` is still in place. Nothing runs until it is removed.

## Held (hold.txt)
- v57, v65-v68: Arts and Music. Gemini works it through the course chain.
- Key reads (1-222): until the EXPOSED setup problem is fixed.
- Go-live reads (g1-g121): while science K-3 plans still move.
- Cross-grade (progx) reads are released for the token burn.

## Token burn before the reset (owner, 2026-12-02)
From `S:\CurioClass`, two pools side by side. Start the first, wait until run.log shows its `sync:` line, then start the second
(two syncs at once can collide on git's lock):

    python -X utf8 _scratch\codex-night\night_reads.py --workers 6 --only progression
    python -X utf8 _scratch\codex-night\night_reads.py --workers 6 --only other

Progression: v9 onward, held lines skipped, then v89-v95 re-reads. Other: requeue (7 left), triage lines as FAILs
arrive, then plan reads. Key reads and go-live reads are held. Stop with `_scratch\codex-night\STOP`.
