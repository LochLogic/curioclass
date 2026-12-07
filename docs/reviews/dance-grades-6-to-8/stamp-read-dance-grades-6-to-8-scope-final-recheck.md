STATUS: PASS
Line: scope dance-grades-6-to-8 (trusted final re-check, align up)

Claude's trusted final read (stamp-read-dance-grades-6-to-8-scope-final.md) failed this scope on 1 FIRM and passed everything else. Since then the scope changed only in those fixes (stamp-read-dance-grades-6-to-8-scope-fixpass.md). Claude re-checked the diff word by word against the frame, the progression slice and APPROACH: each change removes its FIRM, adds nothing the frame does not place, and leaves the rest of the text as read.

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked: 3 changed spans across days.csv and scope-and-sequence.md; sequence.py check 0 failures; gate.py --course 0 new failing lines.

Not checked: unit plans, section plans, days, items.

<!-- read-hashes {"ss:dance-grades-6-to-8": {"data/plans/dance-grades-6-to-8/days.csv": "782337908563f3ef", "docs/courses/dance-grades-6-to-8/scope-and-sequence.md": "da7ba4caf0de1753"}} -->
