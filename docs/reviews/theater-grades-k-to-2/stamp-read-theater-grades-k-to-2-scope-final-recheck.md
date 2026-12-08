STATUS: PASS
Line: scope theater-grades-k-to-2 (trusted final re-check, align up)

Claude's trusted final read (stamp-read-theater-grades-k-to-2-scope-final.md) failed this scope on 5 FIRM and passed everything else. Since then the scope changed only in those fixes (stamp-read-theater-grades-k-to-2-scope-fixpass.md). Claude re-checked the diff word by word against the frame, the progression slice and APPROACH: each change removes its FIRM, adds nothing the frame does not place, and leaves the rest of the text as read.

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked: 19 changed spans across days.csv and scope-and-sequence.md; sequence.py check 0 failures; gate.py --course 0 new failing lines.

Not checked: unit plans, section plans, days, items.

<!-- read-hashes {"ss:theater-grades-k-to-2": {"data/plans/theater-grades-k-to-2/days.csv": "26f5da89d91d6bf5", "docs/courses/theater-grades-k-to-2/scope-and-sequence.md": "a97b72e5766f903e"}} -->
