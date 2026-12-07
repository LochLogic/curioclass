STATUS: PASS
Line: unit science-grade-6 06 (trusted final read)

Read cold: docs/courses/science-grade-6/s06.md in full against the frame (unit 6 row, seams, models, cross-subject, accessibility application), the scope and sequence (unit 6 section, returning-skills ledger, coverage row, course-level check 2), days.csv days 136 to 160, source-map.csv rows OSE 6.6, and progression row s6-cells-body-systems. The day span, kinds, days, codes, assessments, minutes and safety all agree with the layers above. As found the read failed on one FIRM, a wrong attribution. The day 140 handout was called "Andrew Dixon's" with one CC BY-SA 3.0 licence. The linked PDF, checked directly, is the base's own lesson 3 handout: four images are credited to Dr. Andrew Dixon, one to Dr. Prashant Gupta (both CC BY-SA 3.0) and one to Dr. Mikael Häggström. The attribution is fixed in s06.md. The remaining SOFTs do not fail the read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:149 | FIRM | wrong attribution | "Andrew Dixon's A Medical Professional's View Inside the Body ..., CC BY-SA 3.0" misattributes the base handout. Dixon is credited for 4 of its 6 images; Gupta and Häggström supplied the others. | "Day 140 links the base's handout [A Medical Professional's View Inside the Body](...), pages 1 to 2; its x-ray and MRI images are credited on the page to Dr. Andrew Dixon and Dr. Prashant Gupta (CC BY-SA 3.0) and to Dr. Mikael Häggström; the day only links it." (done) |
| s06.md:131 | SOFT | cost | "Equipment costs extra" gives no figure. The frame's low-cost path (a folding paper microscope or clip-on lens, about 60 times or more) is not named, and the frame asks each unit to state its cost. | Name that path and its rough cost per group. |
| s06.md:69 | SOFT | wording | The sentence "Students waiting also compare supplied fields as above." repeats the one before it. | Delete it. |
| s06.md:69 | SOFT | time | Day 147: eight views in a six-minute turn is tight. A fallback is named. | Make one field per specimen on 147 the default. |
| s06.md:73 | SOFT | item design | The T4 reading states the receptor-nerve-brain route, so the key is supplied. The T2 trial data give the prediction almost directly. Both fit "combine information" but measure little. | Have the reading describe one link only, and the student supply the route. |
| s06.md:77, :127 | SOFT | assessment form | T is revised in the day 156 response and scored after. This is defensible, but the end score then reflects post-feedback work. | Say so in the record sheet. |
| s06.md:22, :38 | SOFT | generated block | The dimension table and the earlier-rows table under these lead-ins are empty (systemic across units). | Regenerate when restored. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no section plans exist yet). Day 140 writers: use the corrected handout credit.

Checked:
- Day span 136 to 158, sections, and kinds (6/14/2/1) match days.csv. The day list matches days.csv (scripted diff).
- Retrieval on days 136, 141 and 144 matches the notes and ledger.
- Day 147 minutes (5+5+30+5+5) and the teacher spot-check time (30 × 1 minute) fit. Day 148: 10+15+10 and a response of 5+10.
- Day 155: T1 8+12+10, T2 5, T3 8, T4 7 = 50. Points: 10+2+2+2 = 16 new, plus 4 reused = 20, which is 80 percent. Day 156 response: 5+10+5, then 25+5.
- Teacher scoring: 3×30 + 1×30 = 120 minutes.
- Facts: a cell 0.01 mm wide is one tenth of the 0.1 mm bar and below unaided resolution; plasmolysis separates membrane from wall; 5 g in 100 mL; plants gain matter chiefly from air and water. Alice Wong's death on November 14, 2025 is consistent with the cited NPR obituary.
- Safety and sensitivity: prepared non-human slides only, no body fluids, swabs or cultures, glass held by the edges, onion sensitivity, goggles for saltwater, no disclosure and no disability simulations.
- unitplan.py check run.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:149: day 140 handout credit corrected to the base handout with its image credits as printed.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-6:6": {"docs/courses/science-grade-6/s06.md": "6de389975b8fb86b"}} -->
