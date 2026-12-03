STATUS: PASS
Line: frame dance-grades-3-to-5 (trusted final re-check, align up)

Claude's final read of this frame (docs/reviews/dance-grades-3-to-5/stamp-read-final-frame-dance-grades-3-to-5.md, 2026-12-03) failed on the FIRM rows below and passed everything else. Since that read the frame changed only in the lines of PR #447 (issue #445). Claude re-checked that diff line by line: each FIRM row is fixed as proposed, the new text adds no fault, and the rest of the frame is the text the full read passed. Verdict: PASS.

| finding from the full read | status now |
| --- | --- |
| docs/courses/dance-grades-3-to-5/frame.md:332: Unit 9 says Stomp was "first staged in Brighton in 1991". The company's own page (stomp.co.uk/about) says it was "Created in Brighton, UK, in the summer of 1991" and premiered officially at the Edinburgh Fringe Festival. Wikipedia adds a preview at London's Bloomsbury Theatre first. It was made in B | fixed in PR #447 as proposed |

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked:
- the full diff of frame.md between the text Claude read in full and the text now (git), every changed line
- each fix against the reader's proposed fix and its cited source
- that no other line of the frame changed since the full read

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:dance-grades-3-to-5": {"docs/courses/dance-grades-3-to-5/frame.md": "acf8d5e96a1bdacf"}} -->
