# Codex night reads, runner v2

**Superseded by RUN-v4.md (2026-12-01): use night_reads.py v4 and its two pools. Kept as a record.**

Copy `night_reads.py` from this folder over `S:\CurioClass\_scratch\codex-night\night_reads.py`. Leave `queue.txt` as it is.

## Before starting

1. Stop the running instance (create `_scratch\codex-night\STOP`, wait for it to end, then delete `STOP`).
2. In `_scratch\codex-night\done.txt`, delete the lines `18`, `23`, `28`, `33`, `34`, `40` and `49`. These are the "DENIED" runs. keyread held back a page there, which is normal, so they need a re-run.
3. Delete `STOPPED.txt` if it exists.
4. Do not pull or change the checkout while instances run. If a page changes mid-run, that run is spoiled.

## Start

From `S:\CurioClass`:

    python -X utf8 _scratch\codex-night\night_reads.py --workers 6

Check `run.log` after 30 minutes. If no usage-limit lines appear and the Codex usage meter is climbing slower than you want, stop the runs (STOP file) and restart them with `--workers 10`. Instances claim lines through `claims\NNN` folders and mark them finished in `done\NNN`, so restarting is safe.

## What changed

- The status check reads past a byte-order mark, so a report starting with a BOM is no longer missed.
- A keyread refusal such as "not shown until reveal" is no longer DENIED. The reader notes it and carries on. DENIED now means only that the sandbox or the operating system refused a command, and that still stops every instance.
- EXPOSED now means only that the reader saw teacher-only text before reveal. If a card or stem the child actually gets gives an answer away, the item is marked FAIL.
- Before reveal, readers may open course pages only through `keyread view`. They must not read course files directly or search the repo.
- Several instances can run in parallel without colliding.
