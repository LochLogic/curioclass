STATUS: PASS
Line: prog english-language-arts 7
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 28 grade 7 rows in full, with the grade 6 prerequisites and grade 8 handoffs; the grade 7 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v119.

Verdict: All grade 7 codes have owners, including the L.7.5 split between the literature and word-strategies rows. Each skill has a grade 6 prerequisite, a reciprocal grade 8 handoff and one teaching unit. v119 itself says no finding calls for moving, adding or dropping a skill or standard. Its seven FIRM items are course keys, lengths and calendar load, where the course has drifted from the rows; the rows are the reference and stand.

Earlier findings: v119's 7 FIRM: the 40-minute in-class reading route, the day 86 and 87 retrieval of a counterclaim grade 6 does not own, the day 54 key that counts an inference as evidence, the day 106 RL.7.7 criteria, the frame allowing one citation where the row asks for several, anchor lengths below the rows' 2,500 to 6,000 words, and a 500 to 650 word hearing where the row and scope say about 400. All are lower-layer items below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/english-language-arts-grade-7/scope-and-sequence.md:63, :257, s01.md:74 | the 40-minute in-class route cannot fit the reading before day 15; keep the three early meetings (153 total). Owner call on the calendar.
- docs/courses/english-language-arts-grade-7/s04.md:49-50 | day 86 retrieval keys a competing claim, which is grade 7 (e7-argument-writing), not grade 6.
- docs/courses/english-language-arts-grade-7/s02.md:87 | day 54 RI.7.1: the inference is what the evidence supports; it cannot be one of the three pieces.
- docs/courses/english-language-arts-grade-7/s04.md:88, :95 | day 106 RL.7.7 criteria must ask how a feature of the printed scene shapes the reading, beside the film's techniques.
- docs/courses/english-language-arts-grade-7/frame.md:127, :147, s01.md:174 | the daily written question cites several pieces, as e7-text-response-writing and RL.7.1 say.
- docs/courses/english-language-arts-grade-7/s01.md:102, :295, s02.md:224 | the theme and point-of-view anchors are shorter than the rows' 2,500 to 6,000 words.
- docs/courses/english-language-arts-grade-7/s06.md:303 | the hearing is commissioned at 500 to 650 words; the row and scope budget about 400.

Counts: FIRM 0. SOFT 0. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-arts:7": {"data/progressions/ela.csv#7": "ba04eda1e98cb56b"}} -->
