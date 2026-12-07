STATUS: PASS
Line: unit english-language-arts-grade-9 05 (trusted final read)

Read cold: docs/courses/english-language-arts-grade-9/s05.md in full, against the frame's unit 5 row, seams (Gettysburg and Second Inaugural lines), cross-subject leans and check 2; the scope's unit 5 section, sampling rows 93 to 94, course text record, reserved text for 93 and load ledger; days.csv days 85 to 95; the progression row e9-ri-purpose-rhetoric; and the local copies of the Gettysburg Address and the Second Inaugural. Day span, sections, kinds (4 understanding, 3 application, 1 fluency, 2 check, 1 respond), discussions 87 and 91, retrieval on 85, assessed days 93 and 94 and respond day 95 match. Quotations named for exits and assessment items (With slight shades, the fire image, It opens the door, Let experience solve it, Citizens by birth or choice, In this sense, The North and The South sentences, Relying then, Let history answer this question, the oath sentence, the Second Inaugural's last three paragraphs and glossary) are placed correctly. As found the plan failed on two FIRMs: its title and its "(frame)" compelling question were not the frame's (the reworded question dropped the "writer" of the Farewell Address, an open letter), and its generated Day list was wrong against days.csv on days 88, 91 and 93 (missing L codes; day 93's note omitted the named cold passage). Both fixed; the read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:1, 12 | FIRM | contradicts the frame | Title "Speaking for the union" and the compelling question marked "(frame)" ("How did each speaker try to hold...") differ from the frame's "Appeals for union, 1796 to 1863" and "How did each writer or speaker appeal to the public to hold a divided country together, and which appeal did the most work?"; the Farewell Address was a published letter, not a speech. | Title and question set to the frame's words. |
| s05.md:176, 179, 181 (Day list) | FIRM | mechanical field wrong against data | Generated Day list rows 88 and 91 lacked L.9-10.4; L.9-10.4b; L.9-10.6, and row 93's note read "300 to 450 words" where days.csv names Lincoln's Second Inaugural last three paragraphs (387 words) and the religious-language control. | The three rows rewritten by hand from days.csv (plan.py tables not run, so no other unit was touched). |
| s05.md:163 | SOFT | edition | The plan prints the Bliss copy (correct: the library file is an old all-caps etext with inserted ellipses and "this earth"), but the scope names library/gettysburg/text.md; the Bliss transcription is marked "from memory, to confirm". | Confirm the Library of Congress Bliss transcription and its count; see "For the layer above". |
| s05.md:160 | SOFT | count to file | The Washington selection (pages 5 to 9 and 13 to 15 of an undated Senate transcription) has no word count against the scope's 1,800-word cap. | File the count and the edition date. |
| s05.md:20 | SOFT | clarity | "Keep all five texts" and the stacked whole/excerpt tallies are hard to reconcile with the frame's four anchors. | One line: four anchors, plus the Declaration retrieval, Crane and the cold passage. |
| s05.md:27 to 28 | SOFT | content control placement | The Lincoln rows say "explain secession" but do not repeat the frame's "slavery named plainly as the cause of the Civil War division"; line 97 and the days.csv notes do carry it. | Add "slavery as the cause of the division" to the Lincoln 1861 row. |
| s05.md:105 | SOFT | key wording | E89 key "the audience's freedom contrasts with his sworn duty" blurs Lincoln's point: they have no oath to destroy, he has an oath to preserve. | "They have sworn no oath to destroy; he has sworn one to preserve." |
| s05.md:113 | SOFT | time | Day 91 fits a whole-class discussion (15 minutes) and the scored display draft (18 minutes) in 35 main minutes; tight for SL.9-10.1a to 1d. | Accept, or move withdrawing the frame to 92. |
| s05.md:38 | SOFT | calendar | Week 19's list is given as "90 and 91"; day 90 is week 18. | "91 and 92". |
| s05.md:107 | SOFT | wording | E91 key calls Washington's readers "listeners". | "readers". |

Counts: 2 FIRM, 8 SOFT.

For the layer above: scope-and-sequence.md, Course text record row g9-u5-04: replace "library/gettysburg/text.md first address only ... 268 address-body words" with the Bliss copy (Library of Congress transcription, about 272 words, source to check). The library file is an all-caps etext with inserted ellipses and "this earth" and is not a Lincoln copy. Make the same change in the days.csv note for day 90. This is a quality call; it does not fail this read.
For the layers below: section plans 5.1 and 5.2 should use the frame's title and question, and print the Bliss copy for day 90.

Checked:
- Days 85 to 95: kinds, goals, codes, assess flags and notes against days.csv (Day list now matches).
- Discussions 87 and 91; retrieval on 85 (grade 8 rows and the Declaration); word-family slots 87, 88, 91 and 92; checkpoint 92.
- Day 93 cold passage: local file, last three paragraphs, 383 words, kept out of practice; glossary; religious language as rhetoric. Day 94 pairing as the frame's seam names it.
- Exits and items placed against the texts named; keys.
- Minutes: days 85 to 95 allocations sum to 50; 93 and 94 match the days.csv notes; marking time.
- Content controls: slavery and exclusion named, no role play, no family disclosure, paper only.
- unitplan.py check: PASS on s05.md before and after the fixes.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Title and compelling question set to the frame's words (lines 1, 12).
2. Day list rows 88, 91 and 93 rewritten from days.csv.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-9:5": {"docs/courses/english-language-arts-grade-9/s05.md": "4430bd18152bb9d3"}} -->
