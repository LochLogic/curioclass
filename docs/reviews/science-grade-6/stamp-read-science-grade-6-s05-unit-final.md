STATUS: PASS
Line: unit science-grade-6 05 (trusted final read)

Read cold: docs/courses/science-grade-6/s05.md in full against the frame (unit 5 row, seams, models, cross-subject, source map), the scope and sequence (unit 5 section, the day 115 readiness ledger, coverage rows, course-level check 2), days.csv days 115 to 135, source-map.csv rows OSE 6.5 L1 to L10, and progression rows s6-hazard-forecast and s6-digital-signals. As found the read failed on one FIRM: the day 135 end-of-unit item for MS-ESS3-2, the unit's main owned expectation, was "unscored practice". That left MS-ESS3-2 with no scored end-of-unit evidence, though days.csv day 135 (assess=end) and the scope's coverage row name it. The item is now scored in s05.md. The remaining SOFTs do not fail the read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:62, :65, :71, :134 | FIRM | contradicts layer above | Item 1 (MS-ESS3-2, day 135) was "unscored practice with component evidence retained", and the scoring note said it "supplies unscored evidence". days.csv day 135 is assess=end for MS-ESS3-2, and the scope's assessment evidence for MS-ESS3-2 is the "Day 135 forecast and technology decision". No house rule forbids scoring new work on an end day. | :62 "Item 1, 35 minutes, 18 points, scored once after class." :65 score Item 1 once after class, one point per component; all 18 points need practice with an idea on a new case. :71 "one point each, 18 total". :134 "score Item 2 on 134 and Item 1 on 135". (done) |
| s05.md:127 to :131 (days) | SOFT | layer content | The frame and row name how warning systems "moved from sirens and analog radio to digital alerts", but the plan never makes that historical shift an explicit task. | Add one line to day 129 or day 131: compare a siren and analog radio alert with a digital alert record. |
| s05.md:140 | SOFT | grouping | Groups of four with four goggles do not match the scope's "six groups of five": 30 children would need 8 trays. | Six groups of five, five splash goggles each. |
| s05.md:16 | SOFT | time | The day 116 condensed anchor (three base meetings) also holds a 4-minute retrieval and 5 minutes of unit 4 repairs. | Move the unit 4 repairs to day 115's response (see s04). |
| s05.md:88 | SOFT | exit form | The day 132 exit's stem states the copy result ("match under mild noise but differ under severe noise"), which gives away its second part. It is also long. | Give the copy records without stating the outcome. |
| s05.md:86 | SOFT | exit form | The day 123 exit asks about three records with two asks. | Keep two records. |
| s05.md:134 | SOFT | teacher time | One minute per student to score 18 components and comment is light. | Allow two. |
| s05.md:157 | SOFT | source | The named first-person account (Kenichi Tatsumi, "The tsunami and evacuation") could not be opened from here: host blocked. | Mark it "source to check" for the sensitivity read. |
| s05.md:22 to :25 | SOFT | generated block | The dimension table lists only the two engineering starts, not MS-ESS3-2 and MS-PS4-3. | Regenerate when the generator restores the blocks. |

Counts: 1 FIRM, 8 SOFT.

For the layer above: none
For the layers below: none (no section plans exist yet). Item writers: Item 1 is now a scored 18-point item.

Checked:
- Day span 116 to 135, sections, and kinds (6/12/1/1) match days.csv. The day list matches days.csv (scripted diff).
- Readiness: the day 115 wave and code items (2+4+2+2 minutes). Day 117 response: 5+10+10+10+10+5. Retrieval on days 116 and 128 matches the notes.
- Day 135 minutes: 12+8+8+7 = 35, response 5+5+5. Item 2 has 8 look-fors.
- Item 1 packet: histogram counts 6+4+2 = 12, budget 8+1 = 9 units, window counts and key. The exit 119 key is right.
- Facts: no exact earthquake prediction (USGS FAQ), detection versus prediction, DART stations 21418 and 21413 for 2011.
- Safety: tray at most 2 cm, goggles, spills, electronics. Sensitivity: non-graphic content and a step-out route.
- unitplan.py check run.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:62, :65, :71 and :134: Item 1 (MS-ESS3-2) is now scored, 18 points, once after class on day 135.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-6:5": {"docs/courses/science-grade-6/s05.md": "d65d594d74a247a8"}} -->
