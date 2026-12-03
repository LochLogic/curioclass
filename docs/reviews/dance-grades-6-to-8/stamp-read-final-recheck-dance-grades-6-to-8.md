STATUS: PASS
Line: frame dance-grades-6-to-8 (trusted final re-check, align up)

Claude's final read of this frame (docs/reviews/dance-grades-6-to-8/stamp-read-final-frame-dance-grades-6-to-8.md, 2026-12-03) failed on the FIRM rows below and passed everything else. Since that read the frame changed only in the lines of PR #447 (issue #445). Claude re-checked that diff line by line: each FIRM row is fixed as proposed, the new text adds no fault, and the rest of the frame is the text the full read passed. Verdict: PASS.

| finding from the full read | status now |
| --- | --- |
| docs/courses/dance-grades-6-to-8/frame.md:50-51 (with :21-22, :37-39): On the once-a-week path, line 22 keeps the ten-minute retrieval block (with the year 6 reteach) "inside the unit's opening session." Lines 37-39 make that session the step-card demonstration, opened by the study of a dance. Lines 50-51 then add the research card in "the last ten minutes of the openi | fixed in PR #447 as proposed |

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked:
- the full diff of frame.md between the text Claude read in full and the text now (git), every changed line
- each fix against the reader's proposed fix and its cited source
- that no other line of the frame changed since the full read

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:dance-grades-6-to-8": {"docs/courses/dance-grades-6-to-8/frame.md": "df95f0af2c730018"}} -->
