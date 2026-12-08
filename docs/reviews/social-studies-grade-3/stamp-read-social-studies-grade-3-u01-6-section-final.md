STATUS: PASS
Line: section social-studies-grade-3 1.6 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u01-6.md in full and its 13 pieces (blank-feedback-cue-sheet, blank-question-record, blank-source-table, cards-claim-frame, cards-exits-19-22, cards-fountain-square, cards-parallel-redo, cards-retrieval-day22, cards-written-moves, key-day23, key-exits-19-22, opener, packet-day23), against s01.md fields 5 and 7, days.csv rows 19 to 24, items.csv s01-E19 to E24, P19 to P22 and all Q items, and sources.csv 23A to 23D. Day 23's minutes add to 40 (5, 30, 5; P1 and P2 2 minutes, Q1 to Q9 28) and day 24's to 40. P1 and P2 hold to the sources: the fisheries page itself (23C) was opened once and states the tribe's salmon counting, trapping and redd surveys. The Elwha summary quotes the tribe's own words only. As found, the section had 3 FIRM. Plan day 19 named a "Market Square" pair; the pair is Fountain Square everywhere else. Plan day 22's list of six retrieval cards contradicted the piece and the plan's own shared-shape line, and neither held the grid that days.csv day 22 reviews. Separately, the opener said day 21 claims use four sources (the plan: two maps), and the redo card said "not scored" where the plan says "scored separately". All fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u01-6.md:69 | FIRM | plan contradicts itself | "Market Square pair" | "Fountain Square pair" |
| docs/courses/social-studies-grade-3/u01-6.md:111, 154; cards-retrieval-day22.md:10, 17; key-exits-19-22.md:57 | FIRM | plan and piece disagree; days.csv grid not reviewed | Plan list (grid, hemispheres, rain...) vs piece (legend, arrow, bar, region, feature, source) | Piece card 6 is now a grid cell (B4); the plan's list now matches the piece; field 8 says map, grid and region; practice key line updated (outside the built block) |
| courses/social-studies-grade-3/u01-6/opener.md:12; cards-parallel-redo.md:10 | FIRM | pieces contradict plan | Day 21 "four sources"; redo "not scored" | Opener: two sources, the Local Current Map and the early map, no frame; redo "scored separately; it does not change the day 23 score" |
| courses/social-studies-grade-3/u01-6/packet-day23.md:38 | SOFT | answer in source | P2's last line, "The Lower Elwha Klallam Tribe works on the river today", is Q8e's key word for word (a source-reading item, so it is intended) | Keep, or reword so the child infers it from the department's work |
| courses/social-studies-grade-3/u01-6/key-day23.md (Q7, Q8d, Q9d) | SOFT | one source line scored three times | The P2 salmon line credits Q7, Q8d and Q9d (different codes, as the unit plan designs) | None needed; note for the key reader |
| courses/social-studies-grade-3/u01-6/opener.md:8, :21 | SOFT | title, wording | "Section 6 opener"; "The claim goes beyond what is seen" is unclear | "Section 1.6 opener"; "A claim says what a source shows and suggests" |

Counts: 3 FIRM, 3 SOFT.

Items whose printed task or key changed: none
For the layer above:
1. s01.md field 5, card G: "One square is 10 meters", and Q2's key "labeled 10 meters". items.csv s01-Q2d and the packet say 15. Change s01 to 15.
2. s01.md P1 still states "more than 70 miles" and "much of the river runs through Olympic National Park". sources.csv 23B cut both. Remove them from s01.
3. Scoring scale: s01 field 7 and this plan say 0 or 1 per component; field 5 and record.md use present, partial or missing (2/1/0). Settle one.
4. sources.csv 23C's read note could add the fisheries work (SONAR counts, screw traps, redd surveys) now confirmed on the page.
For the layers below: d022 Side 2 prints the old card 6 (a ford and wagon ruts); reprint it from cards-retrieval-day22.md (grid card, B4).
Checked:
- days, kinds, codes, exits E19 to E24, Q9/Q12/Q13 ownership, the withheld packet against items.csv and sources 23A to 23D
- key-day23 built block against the packet (G 15 m, W cells, C cards)
- sensitivity: tribe in its own words, present tense, no sacred material; day 24 groups and minutes
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u01-6.md day 19: Fountain Square.
2. cards-retrieval-day22.md card 6, key-exits-19-22.md practice line, and u01-6.md day 22 and field 8: one list, grid included.
3. opener.md day 21 and cards-parallel-redo.md scoring line now match the plan.
Checks: unitplan.py PASS for u01-6; plan.py prints no line naming u01-6; printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:1.6": {"courses/social-studies-grade-3/u01-6/blank-feedback-cue-sheet.md": "236deeafe4ef4851", "courses/social-studies-grade-3/u01-6/blank-question-record.md": "aaac648fdbf9a3af", "courses/social-studies-grade-3/u01-6/blank-source-table.md": "58ff16bc7fda2844", "courses/social-studies-grade-3/u01-6/cards-claim-frame.md": "d53330c1c72b8450", "courses/social-studies-grade-3/u01-6/cards-exits-19-22.md": "ad7e6e3e58b8674e", "courses/social-studies-grade-3/u01-6/cards-fountain-square.md": "d2bb1c73ae516033", "courses/social-studies-grade-3/u01-6/cards-parallel-redo.md": "679ef96891db5269", "courses/social-studies-grade-3/u01-6/cards-retrieval-day22.md": "2f7e9ba7e74086ee", "courses/social-studies-grade-3/u01-6/cards-written-moves.md": "f3eddeba4ff99470", "courses/social-studies-grade-3/u01-6/key-day23.md": "114a4a993a210b6f", "courses/social-studies-grade-3/u01-6/key-exits-19-22.md": "c1d70e8cee9fc4a9", "courses/social-studies-grade-3/u01-6/opener.md": "10d647dae21f6f12", "courses/social-studies-grade-3/u01-6/packet-day23.md": "a5c25b80902854d5", "docs/courses/social-studies-grade-3/u01-6.md": "3082ee9070c5f7cf"}} -->
