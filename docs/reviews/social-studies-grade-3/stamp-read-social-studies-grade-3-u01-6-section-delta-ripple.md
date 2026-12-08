STATUS: PASS
RIPPLE: none
Delta read of section 1.6 against the layer-above changes to s01.md. No own file changed before this read. s01 fields 5 and 7 now mark each component present, partial or missing (2, 1 or 0). The section plan still said "0 or 1" on day 23 and day 24, which contradicts the unit plan on how the check is scored (FIRM, fixed). Card G's 15 meters now matches packet-day23.md and key-day23.md. The packet's P1 matches the unit plan on the 2011 to 2014 removals and on the tribe as a partner. The 70-mile and national-park lines that the unit plan dropped were never printed. No unit 1 item rows changed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u01-6.md:126, :135 | FIRM | Day 23 "the teacher scores each component 0 or 1" and day 24 "components (0 or 1)" contradict s01 fields 5 and 7 (present, partial or missing: 2, 1 or 0) | Both now say present, partial or missing (2, 1 or 0) |
| courses/social-studies-grade-3/u01-6/packet-day23.md:34 | SOFT | s01's P1 now says the dams flooded the tribe's historic homelands and no longer states the salmon blocking. P1 prints the salmon blocking, which items s01-Q9c keys, and not the flooding | Confirm "kept salmon from swimming upstream" against sources.csv 23B. Add the flooding line if 23B holds it |
| courses/social-studies-grade-3/u01-6/packet-day23.md:38 | SOFT | s01 says the tribe's quoted sentence comes from the page's river restoration text; P2 quotes the fisheries page (23C) | Align s01 to the fisheries page, or requote from the restoration page |

For the lower layers: none.
For the lead: printday.py check fails on s05-S1 to S8 (day 120, unit 5), which print on no day. That is not a unit 1 matter.

Fixed and re-checked:
1. docs/courses/social-studies-grade-3/u01-6.md days 23 and 24: the scoring scale now reads present, partial or missing (2, 1 or 0), as in s01 field 7 and record.md. Re-read in context: agrees with day 22's "present, partial or missing" cues. unitplan.py check social-studies-grade-3: PASS on every plan. printday.py check: FAIL lines only for s05-S1 to S8 (unit 5), none naming unit 1.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-3:1.6": {"courses/social-studies-grade-3/u01-6/blank-feedback-cue-sheet.md": "236deeafe4ef4851", "courses/social-studies-grade-3/u01-6/blank-question-record.md": "aaac648fdbf9a3af", "courses/social-studies-grade-3/u01-6/blank-source-table.md": "58ff16bc7fda2844", "courses/social-studies-grade-3/u01-6/cards-claim-frame.md": "d53330c1c72b8450", "courses/social-studies-grade-3/u01-6/cards-exits-19-22.md": "ad7e6e3e58b8674e", "courses/social-studies-grade-3/u01-6/cards-fountain-square.md": "d2bb1c73ae516033", "courses/social-studies-grade-3/u01-6/cards-parallel-redo.md": "679ef96891db5269", "courses/social-studies-grade-3/u01-6/cards-retrieval-day22.md": "2f7e9ba7e74086ee", "courses/social-studies-grade-3/u01-6/cards-written-moves.md": "f3eddeba4ff99470", "courses/social-studies-grade-3/u01-6/key-day23.md": "114a4a993a210b6f", "courses/social-studies-grade-3/u01-6/key-exits-19-22.md": "c1d70e8cee9fc4a9", "courses/social-studies-grade-3/u01-6/opener.md": "10d647dae21f6f12", "courses/social-studies-grade-3/u01-6/packet-day23.md": "a5c25b80902854d5", "docs/courses/social-studies-grade-3/u01-6.md": "bc6f6c44bbe488fa"}} -->
