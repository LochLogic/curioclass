STATUS: PASS
Line: scope dance-grades-9-to-12 (trusted final re-check, align up)

Claude's trusted final read (stamp-read-dance-grades-9-to-12-scope-final.md) failed this scope on 4 FIRM and passed everything else. Since then the scope changed only in those fixes (stamp-read-dance-grades-9-to-12-scope-fixpass.md). Claude re-checked the diff word by word against the frame, the progression slice and APPROACH: each change removes its FIRM, adds nothing the frame does not place, and leaves the rest of the text as read.

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked: 10 changed spans across days.csv and scope-and-sequence.md; sequence.py check 0 failures; gate.py --course 0 new failing lines.

Not checked: unit plans, section plans, days, items.

<!-- read-hashes {"ss:dance-grades-9-to-12": {"data/plans/dance-grades-9-to-12/days.csv": "97368829aa45a2ad", "docs/courses/dance-grades-9-to-12/scope-and-sequence.md": "7b82d616b2275f7a"}} -->
