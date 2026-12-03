STATUS: PASS
Line: frame dance-grades-9-to-12 (trusted final re-check, align up)

Claude's final read of this frame (docs/reviews/dance-grades-9-to-12/stamp-read-final-frame-dance-grades-9-to-12.md, 2026-12-03) failed on the FIRM rows below and passed everything else. Since that read the frame changed only in the lines of PR #447 (issue #445). Claude re-checked that diff line by line: each FIRM row is fixed as proposed, the new text adds no fault, and the rest of the frame is the text the full read passed. Verdict: PASS.

| finding from the full read | status now |
| --- | --- |
| docs/courses/dance-grades-9-to-12/frame.md:347: "Vincent Mantsoe, Gula Matari (South Africa, 1993, a solo ...)". Gula Matari is not a solo. It is Mantsoe's later ensemble work, built from his 1993 solo *Gula*. Mail & Guardian (2022-09-08, "The healing dance of SA's choreographic shaman") calls it "the subsequent group work *Gula Matari*" and "an  | fixed in PR #447 as proposed |
| docs/courses/dance-grades-9-to-12/frame.md:360, 364 (with 249-250): DA:Cn10.1.IIIa in unit 15 ("review the student's own choreography over the levels ... analyze what changed as they grew") and again in unit 19 ("their own growth over the levels") ties dance to the student's own life. Neither unit row offers an invented or public option, marked the same. Line 249-25 | fixed in PR #447 as proposed |

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked:
- the full diff of frame.md between the text Claude read in full and the text now (git), every changed line
- each fix against the reader's proposed fix and its cited source
- that no other line of the frame changed since the full read

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:dance-grades-9-to-12": {"docs/courses/dance-grades-9-to-12/frame.md": "33ab7d56af2d5adf"}} -->
