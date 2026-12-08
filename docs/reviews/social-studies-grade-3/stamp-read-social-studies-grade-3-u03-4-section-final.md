STATUS: PASS
Line: section social-studies-grade-3 3.4 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u03-4.md in full and all 11 pieces in courses/social-studies-grade-3/u03-4/: blank-cue-sheet, blank-day61-map-legend, blank-day62-arrows, blank-day64-compare, cards-day61, cards-day62, cards-day64, cards-exits-61-64, cards-techiman-record, key-exits-61-64 and opener. I judged them against s03.md, days.csv days 61 to 64, items.csv and sources.csv U3H to U3R. As found, the read was a FAIL with 4 FIRMs: a header and an E62 error letter that disagreed with the pieces and key; a Techiman Record with a detail and a note the source does not support; and a day 64 model pair whose cards did not hold the details the plan's model and the P64d key need. The present-day Ghana and medieval empire separation, the two traders, and the no-ranking limits are sound. Every day sums to 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-4.md:5 | FIRM | plan contradicts pieces | Names "a coffee grower and roaster"; the exit card is cocoa | Changed to "a cocoa grower and chocolate maker" (done) |
| u03-4.md:30 | FIRM | copy of data | E62 files the wrong answer "The beans" under P; wrongs.csv and the key file it under x | Changed to (x) (done) |
| cards-techiman-record.md:20 | FIRM | claim the source does not support | "sell food without stall space" (the source says on the bare floor). The note "big markets in any country have problems like these" has no source. "rubbish" is not US spelling. | Now "sell food on the bare ground", the note "the report tells about one market at one time", and "trash" (done) |
| cards-day64.md:18 | FIRM | piece missing what the plan and key need | The model says the hardware shop orders from a factory in the next state and the fish comes from morning boats (P64d sample), but the cards said neither | Added both details to the cards (done) |
| cards-techiman-record.md:8 | SOFT | layer drift | Students see "a Ghanaian newspaper, 2023". The plan and unit plan say the label is "reported in the Daily Graphic, 24 June 2023". | For the layer above: settle the label (newspaper name versus house rule); print the full date either way |
| u03-4.md:93,132 | SOFT | open step | The sensitivity read required before day 63 is still not done | Run it before day 63 |
| opener.md:19 | SOFT | incomplete fact | Lists Ghana's borders as Ivory Coast and Burkina Faso; Togo is missing (U3H) | Add Togo |
| plan.py | SOFT | gate | "FAIL shape-note" for days 61 to 64 (course-wide) | Add when the course adopts it |

Counts: 4 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: s03.md field 6 and the Techiman Record label: decide between "reported in the Daily Graphic, 24 June 2023" and the house rule against company names, and record the decision in sources.csv U3J.
For the layers below: day 63 and 64 files that quote the Record's chunk 2 or the hardware and fish cards should take the new wording.

Checked:
- Plan against s03.md and days.csv days 61 to 64, including retrievals (ss2-trade-world, ss2-country-report)
- Each exit against its built key
- Record facts against the sources.csv U3J notes; Ghana facts against U3H and U3I
- Sensitivity limits (no ranking of countries, no assigned occupations, no Ghanaian child asked to vouch for the account); minutes for each day
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u03-4.md header now names the cocoa case.
2. u03-4.md E62 wrong answer now filed under x.
3. cards-techiman-record.md chunk 2 now matches the source, with a sourced note.
4. cards-day64.md model cards now carry the near and far details.
Checks: unitplan.py PASS for s03.md and u03-1 to u03-5; plan.py names this section only in course-wide "FAIL shape-note" lines (91 in the course, present before this read; listed as SOFT); printday.py and keypages.py no FAIL; gate.py against its stored baseline: 0 failing findings, 0 new note lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:3.4": {"courses/social-studies-grade-3/u03-4/blank-cue-sheet.md": "bfc638530bd8afa7", "courses/social-studies-grade-3/u03-4/blank-day61-map-legend.md": "309a89e6e90ec321", "courses/social-studies-grade-3/u03-4/blank-day62-arrows.md": "372b1f3dee30b33e", "courses/social-studies-grade-3/u03-4/blank-day64-compare.md": "ef62b8cd7d9a4c73", "courses/social-studies-grade-3/u03-4/cards-day61.md": "67b052ec4429c5ed", "courses/social-studies-grade-3/u03-4/cards-day62.md": "c3bc03491e7fe182", "courses/social-studies-grade-3/u03-4/cards-day64.md": "c5317dac9651fc11", "courses/social-studies-grade-3/u03-4/cards-exits-61-64.md": "b94d3a89974258f1", "courses/social-studies-grade-3/u03-4/cards-techiman-record.md": "88ccdf34464c046c", "courses/social-studies-grade-3/u03-4/key-exits-61-64.md": "8dc2573fe8e69392", "courses/social-studies-grade-3/u03-4/opener.md": "80bc2494fcf417f0", "docs/courses/social-studies-grade-3/u03-4.md": "ac1192a420fd44c2"}} -->
