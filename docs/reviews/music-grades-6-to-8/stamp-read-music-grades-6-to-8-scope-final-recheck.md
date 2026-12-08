STATUS: PASS
Line: scope music-grades-6-to-8 (trusted final re-check, align up)

Claude's trusted final read (stamp-read-music-grades-6-to-8-scope-final.md) failed this scope on 6 FIRM and passed everything else. Since then the scope changed only in those fixes (stamp-read-music-grades-6-to-8-scope-fixpass.md). Claude re-checked the diff word by word against the frame, the progression slice and APPROACH: each change removes its FIRM, adds nothing the frame does not place, and leaves the rest of the text as read.

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked: 21 changed spans across days.csv and scope-and-sequence.md; sequence.py check 0 failures; gate.py --course 0 new failing lines.

Not checked: unit plans, section plans, days, items.

<!-- read-hashes {"ss:music-grades-6-to-8": {"data/plans/music-grades-6-to-8/days.csv": "38fb43b4e1ab800f", "docs/courses/music-grades-6-to-8/scope-and-sequence.md": "190e94a8f2fe1b30"}} -->
