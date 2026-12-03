STATUS: PASS
Line: frame visual-arts-grades-9-to-12 (trusted final re-check, align up)

Claude's final read of this frame (docs/reviews/visual-arts-grades-9-to-12/stamp-read-final-frame-visual-arts-grades-9-to-12.md, 2026-12-03) failed on the FIRM rows below and passed everything else. Since that read the frame changed only in the lines of PR #447 (issue #445). Claude re-checked that diff line by line: each FIRM row is fixed as proposed, the new text adds no fault, and the rest of the frame is the text the full read passed. Verdict: PASS.

| finding from the full read | status now |
| --- | --- |
| docs/courses/visual-arts-grades-9-to-12/frame.md:274: Unit 4's VA:Cn10.1.Ia task (the dated idea log for a change to "one school space" the team uses) has no invented or public option. Line 191 lists "the Cn10 ids in units 4, 9 and 14" as offering one marked the same, and the lens's Across the arts rule covers every Cn10 row. | fixed in PR #447 as proposed |
| docs/courses/visual-arts-grades-9-to-12/frame.md:288: Unit 18 requires the guide to "name the social, cultural, historical and personal knowledge that steered the making (VA:Cn10.1.IIIa)". The invented option covers only the audience, not the personal knowledge. Line 191 says the Level 4 project offers an invented or public option marked the same. | fixed in PR #447 as proposed |

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked:
- the full diff of frame.md between the text Claude read in full and the text now (git), every changed line
- each fix against the reader's proposed fix and its cited source
- that no other line of the frame changed since the full read

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:visual-arts-grades-9-to-12": {"docs/courses/visual-arts-grades-9-to-12/frame.md": "9bcd98b6068feea9"}} -->
