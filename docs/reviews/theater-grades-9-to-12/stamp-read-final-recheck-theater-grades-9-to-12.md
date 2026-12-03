STATUS: PASS
Line: frame theater-grades-9-to-12 (trusted final re-check, align up)

Claude's final read of this frame (docs/reviews/theater-grades-9-to-12/stamp-read-final-frame-theater-grades-9-to-12.md, 2026-12-03) failed on the FIRM rows below and passed everything else. Since that read the frame changed only in the lines of PR #447 (issue #445). Claude re-checked that diff line by line: each FIRM row is fixed as proposed, the new text adds no fault, and the rest of the frame is the text the full read passed. Verdict: PASS.

| finding from the full read | status now |
| --- | --- |
| docs/courses/theater-grades-9-to-12/frame.md:314: Unit 10 gives "Aidoo 1940 to 2023". Ama Ata Aidoo was born on 23 March 1942 and died on 31 May 2023, aged 81. Wikipedia, Britannica, Legacy.com ("1942-2023") and Al Jazeera ("dies at 81") all agree. Born in 1940, she would have been 83. | fixed in PR #447 as proposed |

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked:
- the full diff of frame.md between the text Claude read in full and the text now (git), every changed line
- each fix against the reader's proposed fix and its cited source
- that no other line of the frame changed since the full read

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:theater-grades-9-to-12": {"docs/courses/theater-grades-9-to-12/frame.md": "7613e54c665d384c"}} -->
