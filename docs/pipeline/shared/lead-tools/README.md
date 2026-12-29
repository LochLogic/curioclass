# The lead's working tools

Copies of the scripts and briefs the lead runs a push with, kept here so they outlive `_scratch` (cleared after 14 days). They
run from `S:\CurioClass\_scratch` on the owner's PC and name paths there; copy one back before using it. Copied 2026-12-29.

| File | What it does |
|---|---|
| final-read-job.md, final-read-extras.md, checkday-add.md | The job a final reader gets for a section, and the additions for check days |
| section-plan-read.md, prep-brief.md, repair-brief.md | Plan reads; preparing a blind key read; repairing its faults |
| st.py | The read state of each named node |
| delta-stamp.sh, file-read.py | File a small-change read; file a full read |
| signlayer.py, sign-sec.sh | Sign nodes, top layer first; sign a whole section after its read (signing worktree only) |
| batch-hold-out.sh, batch-check.sh | Build a combined pull request without one chain subject; its checks |
| lane-handover-4.sh, hand-hashes.py, union-new-rows.py | Give a lane the signed copies and restart it; a pending fix stays unless the section is signed |
| lane-fill-1228.sh, lib-hand.sh, last-drop-2.sh | Let a lane write skipped days; the library handover; one hand-picked Codex job |
| push-status.py, push-watch30.sh, wait-last.sh | The Codex pool and every lane; the 30 minute watch; wait for a section to be ready |
| clear-tree.sh | Remove one worktree, only when it is saved, merged and holds no links |

The private words the batch check looks for are in a local file, never in the repository.
