STATUS: PASS
Line: frame music-grades-6-to-8 (trusted final re-check, align up)

Claude's final read of this frame (docs/reviews/music-grades-6-to-8/stamp-read-final-frame-music-grades-6-to-8.md, 2026-12-03) failed on the FIRM rows below and passed everything else. Since that read the frame changed only in the lines of PR #447 (issue #445). Claude re-checked that diff line by line: each FIRM row is fixed as proposed, the new text adds no fault, and the rest of the frame is the text the full read passed. Verdict: PASS.

| finding from the full read | status now |
| --- | --- |
| docs/courses/music-grades-6-to-8/frame.md:320: Unit 6 dates Mulatu Astatke's "Yèkèrmo Sèw" to 1969. The track was first issued on the LP Ethio Jazz (also called Yekatit Ethio-Jazz), Amha Records, 1974 (Light in the Attic reissue page; MusicBrainz lists it as track B1 of that LP). Ethiopiques 4 gives only the range 1969 to 1974 and no date for th | fixed in PR #447 as proposed |
| docs/courses/music-grades-6-to-8/frame.md:22-23: The Days bullet says the interpretation and choosing unit has "two check days". The Units table (lines 316, 320, 324) gives units 2, 6 and 10 no check day inside their 18 days. Each one's end-of-unit assessment is the mid-year check that follows. The performance item is marked at the showing on day  | fixed in PR #447 as proposed |

Counts: 0 FIRM, 0 new SOFT (the SOFT rows of the full read stand for a later pass).

Checked:
- the full diff of frame.md between the text Claude read in full and the text now (git), every changed line
- each fix against the reader's proposed fix and its cited source
- that no other line of the frame changed since the full read

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:music-grades-6-to-8": {"docs/courses/music-grades-6-to-8/frame.md": "fb9d41875917dd14"}} -->
