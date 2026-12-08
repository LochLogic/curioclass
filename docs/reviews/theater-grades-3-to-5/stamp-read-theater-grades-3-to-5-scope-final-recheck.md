STATUS: PASS
Line: scope theater-grades-3-to-5 (trusted final re-check, align up)

Claude's trusted final read (stamp-read-theater-grades-3-to-5-scope-final.md) failed this scope on 2 FIRM and passed everything else. Since then the scope changed only in those fixes (stamp-read-theater-grades-3-to-5-scope-fixpass.md). Claude re-checked the diff word by word against the frame, the progression slice and APPROACH: each change removes its FIRM, adds nothing the frame does not place, and leaves the rest of the text as read.

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked: 4 changed spans across days.csv and scope-and-sequence.md; sequence.py check 0 failures; gate.py --course 0 new failing lines.

Not checked: unit plans, section plans, days, items.

<!-- read-hashes {"ss:theater-grades-3-to-5": {"data/plans/theater-grades-3-to-5/days.csv": "e1d15b869d1ec893", "docs/courses/theater-grades-3-to-5/scope-and-sequence.md": "2e49fb03fa083a73"}} -->
