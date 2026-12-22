STATUS: PASS
Line: section us-history-i 5.2

Read in full: u05-2.md; opener, family, record, sources-78, -79, -80, -82, exit-79, exit-82, model-81, organizer-79; days 78 to 82; the section's rows in days, items, wrongs, errors, handbacks, materials, parts, source-map and sources.csv; DEFAULTS.md; the parts of s05.md, LESSON-DAY.md and ENGINES.md that bind this section.

Quotations opened and compared word for word by script (then differences by eye): 78A (American Presidency Project), 78B (Abraham Lincoln Online), 78C, 79D, 79E and 79I (National Archives), 78D and 80F (Freedmen and Southern Society Project), 78E (Smithsonian PDF transcript), 79A, 80B and 82B (archive.org scans of the 1862, 1866 and 1866 books), 79B (American Battlefield Trust), 79C and 82A (Project Gutenberg, chapters 33, 34 and 10 confirmed), 79H (Oklahoma State, Kappler), 80A (Dickinson), 80C (Documenting the American South), 82D (Douglass Papers Project), 82E (Avalon). All match; the only differences are scan noise, page-number breaks and the dash-to-comma changes the sheets state. 82C matches the American Battlefield Trust and Wikipedia texts; the National Park Service page named in sources.csv timed out twice and was not read there.

Facts opened: battle losses (22,720; more than 51,000; over 48,000; 47 days) and Ely Parker on National Park Service pages; secession dates (Kennesaw Mountain page); the Proclamation's 13 parishes, 48 and 7 counties and Elizabeth City; the 1851 Fort Laramie article 5 bounds; Cleveland's "not reported with great accuracy"; the Commonwealth's "piloted" line; Rice's handwriting note. Census: all 15 counts match a published copy of the 1860 table (Wikipedia, not the census volume itself) and all 15 shares were recomputed right. The three images were viewed.

Browser check (the Library of Congress refuses automated requests): records for 79G, 80D and 80E. The Wikimedia Commons copy of the 79G record supports the sheet (date, and Lincoln urging McClellan to attack). The 80D date range and photographer were not confirmed at the Library.

**Verdict.** The section is sound: sources are quoted exactly, keys are right, the plan, pieces, days and data agree on days, codes, exits and hand-backs, and slavery, Native land and the Lost Cause are handled plainly. It fails only on one contradiction with the unit plan, which is the unit plan's to fix.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| docs/courses/us-history-i/s05.md:151 and 152 | FIRM | The unit plan's exit rows for days 79 and 80 contradict the section's exits, and its own lines 183 and 184 | Not fixed: unit plan, see For the lead |
| courses/us-history-i/u05-2/sources-80.md:52, 54 | FIRM | Said the officers stand in front. The photograph shows no officers in front: one sergeant with a sword stands at the left end of two rows. Students who rely on the description would cite a false detail | Alt text and description corrected |
| courses/us-history-i/u05-2/sources-78.md:56 | SOFT | "Three days earlier" three men had escaped: accounts put it on the night of May 23 or on May 24; the project's note gives three days for Butler's report, not the escape | Now "A few days earlier" |
| docs/courses/us-history-i/u05-2.md, field 4 | SOFT | A blank line before row I breaks the error table | none |
| courses/us-history-i/u05-2/opener.md, "Before the section" | SOFT | Names the day 82 exit slip but not the day 79 one (day 79 does name it) | none |
| courses/us-history-i/u05-2/sources-79.md, Source H gloss | SOFT | The Cheyenne and Arapaho claim rests on the 1851 treaty. The 1861 Treaty of Fort Wise, signed by ten chiefs, ceded most of that land and is not mentioned; many bands did not accept it. A teacher may be asked | none; the opener is at its word cap |
| docs/courses/us-history-i/u05-2.md, field 6 | SOFT | Part names do not use the engine's role words; the `sources` engine is provisional and only reports | none |

RIPPLE: s05.md lines 151 and 152 only. The s05 end-of-unit items, day 83 and later are not touched.

## For the lower layers

Nothing the days must change. Day 83, 84 and 87 writers pick up s05-X82, essay 1 draft 2 and s05-X81 as handbacks.csv says.

## Fixed and re-checked

- sources-80.md, Source D: alt text and "In words" re-read against the photograph; day 80, its items and the section plan say nothing about officers, so nothing else moves.
- sources-78.md, Source D gloss: re-read with day 78, the opener and the section plan, which say only "May 1861".
- chk.py after the edits: 0 failures in every file of us-history-i/u05-2.

## For the lead

One fix, in docs/courses/us-history-i/s05.md, field 5 exit rows. The unit plan contradicts itself: the row for day 79 (line 151) takes the land-clause question off the exit and puts it on "the day's organizer", and the row for day 80 (line 152) drops the second source; its own goal table (lines 183 and 184) says the day 79 exit "explains a new land clause", the organizer uses Sources A, B, C and F, and the day 80 exit "gives one detail from each of two sources ... names each kind". The section plan, items.csv, days.csv (`shows`), materials.csv, sources.csv 79I and the days all follow lines 183 and 184. Moving the question off the exit is not open as things stand: days.csv must show the 1862 land acts by an exit or end-of-unit item (plan.py), and no end item covers them. So lines 151 and 152 are the stale ones (last set 2026-11-17).

- Line 151, old: `"Name a decision of Davis, Lee or Grant and where it played out, and compare two battles' immediate effects." Key: distinguish government from command; each battle's place and effect differ. The leaders and battles organizer is practice, handed back with written comments; the land-grant clause question (the Pacific Railway Act, section 3: how it extended federal power and whose land it was) stays on the day's organizer, with error K. | Every battle had the same effect (N). |`
  New: `"Name a decision of Davis, Lee or Grant and where it played out, and compare two battles' immediate effects. Then read a land-grant clause you have not seen (the Pacific Railway Act, section 3): how did it extend federal power, and whose land was it?" Key: distinguish government from command; each battle's place and effect differ; the grant crossed land that named nations still held, not empty land. The leaders and battles organizer is practice, handed back with written comments. | Every battle had the same effect (N); land was empty (K). |`
- Line 152, old: `"Use a soldier's letter you have not seen (Spotswood Rice, 1864): give a detail of service from it and one thing it cannot tell you." Key: document service and tie a limit to who made the source, when or why.`
  New: `"Use a soldier's letter you have not seen (Spotswood Rice, 1864) and one of today's sources: give a detail of service from each, the kind of each source, and one thing the letter cannot tell you." Key: document service and tie a limit to who made the source, when or why.`

s05.md then needs a delta re-read. No section, day, piece or data file needs to change for this fix. If you would rather keep line 151, that is a rework: items s05-X79, days.csv `shows`, a new end item, the slip, the organizer and days 79 and 80.

## Lead note, 2026-12-22

The one open FIRM was in the unit plan, s05.md exit rows 79 and 80. The lead applied the exact text given above; the unit plan gets its own small-change read. The reader stated that no section, day, piece or data file changes for it.

<!-- read-hashes {"section:us-history-i:5.2": {"courses/us-history-i/u05-2/exit-79.md": "579c7f6ca4a7b7ea", "courses/us-history-i/u05-2/exit-82.md": "1ebedf7053c4a56b", "courses/us-history-i/u05-2/family.md": "b7bf9d74d9877c6e", "courses/us-history-i/u05-2/model-81.md": "a913c544aae0e34a", "courses/us-history-i/u05-2/opener.md": "8432887636227ffa", "courses/us-history-i/u05-2/organizer-79.md": "c90b15514f367ffc", "courses/us-history-i/u05-2/record.md": "20d05fca757d3fea", "courses/us-history-i/u05-2/sources-78.md": "df6b085f8dc4fcaa", "courses/us-history-i/u05-2/sources-79.md": "fc3e2bf1b38054b5", "courses/us-history-i/u05-2/sources-80.md": "fc94485e28e94855", "courses/us-history-i/u05-2/sources-82.md": "1b31a3be221f31cc", "docs/courses/us-history-i/u05-2.md": "4527db4b81ea8b97"}} -->
