# Codex night run, 2026-11-26 to 2026-12-02: records

These are the records of the Codex read, triage and fix pools, copied from `_scratch/codex-night` on the lead PC when the
pools stopped at the Codex weekly limit (2026-12-02 15:30 MST). They are records only: nothing here is read by the
site build.

- `reports/`: the read reports. The prefixes mean:
  - `NNN-` night reads
  - `r` requeued reads
  - `v` progression reads
  - `g` go-live reads
  - `p` plan reads
  - `sg2-pool/` the science grade 2 pool
- `triage/`: the triage reports (`tN-triage-<read>.md`). They sort each finding into align, owner, stale or disagree,
  and give the exact edit for each.
- `fix/`: the fix reports (`xN-fix-<source>.md`, `xN-repair-<branch>.md`), one per fix pool line. A line's PR is named
  in its runner section.
- `owner-items-2026-12-02.md`, `owner-items-short-2026-12-02.md` and `owner-decisions.txt`: the owner items. The
  decisions were made by Claude under Lemay's delegation (2026-12-02).
- `fix-reads.txt`, `progression-reads.txt` and `triage-reads.txt`: the line queues. `fix-prs.txt` maps each line to its
  PR. `rereads-pending.txt` lists the merged fix PRs that still need a re-read.
- `fix.log`: the fix pool log. `tally-2026-12-02.txt`: the day's tally.
- `RESTART-after-reset.md`: the restart steps after the weekly reset.

The runner scripts are in `scripts/codex-night/`, kept as reference. They run from `_scratch/codex-night` on the PC, not
from there.
