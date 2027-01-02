# The lead's working tools

Copies of the scripts and briefs the lead runs a push with, kept here so they outlive `_scratch` (cleared after 14 days). They
run from `S:\CurioClass\_scratch` on the owner's PC and name paths there; copy one back before using it. Copied 2026-12-29, 2026-12-31 and 2027-01-01.

| File | What it does |
|---|---|
| final-read-job.md, final-read-extras.md, checkday-add.md | The job a final reader gets for a section, and the additions for check days |
| section-plan-read.md, prep-brief.md, repair-brief.md | Plan reads; preparing a blind key read; repairing its faults |
| st.py | The read state of each named node |
| delta-stamp.sh, stamp-many.sh, file-read.py | File a small-change read; file one on many changed nodes; file a full read |
| signlayer.py, sign-sec.sh | Sign nodes, top layer first; sign a whole section after its read (signing worktree only) |
| batch-hold-out.sh, batch-check.sh | Build a combined pull request without one chain subject; its checks |
| lane-handover-4.sh, hand-hashes.py, union-new-rows.py | Give a lane the signed copies and restart it; a pending fix stays unless the section is signed |
| lane-fill-1228.sh, lib-hand.sh, last-drop-2.sh | Let a lane write skipped days; the library handover; one hand-picked Codex job |
| push-status.py, push-watch30.sh, wait-last.sh | The Codex pool and every lane; the 30 minute watch; wait for a section to be ready |
| RUN-CARD.md | Start here: a push step by step |
| lane-restart.sh, lane-handover-5.sh | Start lanes on the lead's copies; hand one lane signed work (newer than version 4) |
| batch-all.sh, unread-lane.py | Build the combined batch; list a lane's unread work |
| pick-section.sh, drop-section.sh, queue-1230.txt | One hand-picked section at a time at the end of a pool |
| states.py, stale-keys.py, item-days.py, lesson-near.py | A course's read states; keys changed since their read; helpers of the batch check |
| close.sh, closep.sh | Record a course's grade close, sign it and renew its day stamps |
| last-hand.py | Recover a finished helper's report (the session folder in it must be changed) |
| clear-tree.sh, clear-trees.py | Remove one worktree, or a listed set of them, only when saved, merged and free of folder links |

The private words the batch check looks for are in a local file, never in the repository.
