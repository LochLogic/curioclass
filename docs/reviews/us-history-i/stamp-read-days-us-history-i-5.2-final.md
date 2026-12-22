STATUS: PASS
Line: days us-history-i 78-82

Read in full: d078 to d082, every piece they lean on, u05-2.md, the days' rows in days, items, wrongs, handbacks, materials and sources.csv, and the unit plan's rows for these days.

Quotations opened and compared word for word by script (then differences by eye): 78A (American Presidency Project), 78B (Abraham Lincoln Online), 78C, 79D, 79E and 79I (National Archives), 78D and 80F (Freedmen and Southern Society Project), 78E (Smithsonian PDF transcript), 79A, 80B and 82B (archive.org scans of the 1862, 1866 and 1866 books), 79B (American Battlefield Trust), 79C and 82A (Project Gutenberg, chapters 33, 34 and 10 confirmed), 79H (Oklahoma State, Kappler), 80A (Dickinson), 80C (Documenting the American South), 82D (Douglass Papers Project), 82E (Avalon). All match; the only differences are scan noise, page-number breaks and the dash-to-comma changes the sheets state. 82C matches the American Battlefield Trust and Wikipedia texts; the National Park Service page named in sources.csv timed out twice and was not read there.

Facts opened: battle losses (22,720; more than 51,000; over 48,000; 47 days) and Ely Parker on National Park Service pages; secession dates (Kennesaw Mountain page); the Proclamation's 13 parishes, 48 and 7 counties and Elizabeth City; the 1851 Fort Laramie article 5 bounds; Cleveland's "not reported with great accuracy"; the Commonwealth's "piloted" line; Rice's handwriting note. Census: all 15 counts match a published copy of the 1860 table (Wikipedia, not the census volume itself) and all 15 shares were recomputed right. The three images were viewed.

Browser check (the Library of Congress refuses automated requests): records for 79G, 80D and 80E. The Wikimedia Commons copy of the 79G record supports the sheet (date, and Lincoln urging McClellan to attack). The 80D date range and photographer were not confirmed at the Library.

Also checked: part minutes sum to 50 on each day and At home minutes to 37 to 40; every hand-back is given on one day and picked up on the next named day; error letters match errors.csv; exit sources stay covered until the exit; reading loads and word caps (chk.py).

**Verdict.** The five days are teachable as written and their facts and keys hold. They fail only because the unit plan's exit rows for days 79 and 80 say something different from the exits the days give. The fix is in the unit plan; no day text needs to change.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| docs/courses/us-history-i/s05.md:151 and 152 | FIRM | The unit plan's exit rows for days 79 and 80 contradict the section's exits, and its own lines 183 and 184 | Not fixed: unit plan, see For the lead |
| courses/us-history-i/u05-2/sources-80.md:52, 54 | FIRM | Said the officers stand in front. The photograph shows no officers in front: one sergeant with a sword stands at the left end of two rows. Students who rely on the description would cite a false detail | Alt text and description corrected |
| courses/us-history-i/u05-2/sources-78.md:56 | SOFT | "Three days earlier" three men had escaped: accounts put it on the night of May 23 or on May 24; the project's note gives three days for Butler's report, not the escape | Now "A few days earlier" |
| d079.md:54 | SOFT | The exit is the fullest of the week: a decision and place, two battles and a new clause in 10 minutes. It fits a grade 11 short answer but leaves little slack | none |
| d079.md:78 | SOFT | "Shorter" cuts Source G; s05.md line 166 says to shorten the Homestead detail first and keep the Native land content | none; the page is 2 words under its cap |
| d079.md:22 | SOFT | Sources D, E and H sit mid-sheet, before F and G, so they must be covered, not folded under | none |
| d078.md:48 | SOFT | The debrief lists the places the Proclamation did not reach just before the exit asks for one; the exit's reason, obstacle and Source E still need the student's own work | none |
| d081.md:60 | SOFT | At home gives the exit 5 minutes against 10 in class for the same four copied sentences | none |
| d082.md:36 | SOFT | The model's last step names "Source F" before the slip is handed out | none |

RIPPLE: s05.md lines 151 and 152 only.

## For the lower layers

None below the days.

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

<!-- read-hashes {"day:us-history-i:78": {"courses/us-history-i/u05-2/d078.md": "de0b5c405411c9e3"}, "day:us-history-i:79": {"courses/us-history-i/u05-2/d079.md": "7798b414932045f1"}, "day:us-history-i:80": {"courses/us-history-i/u05-2/d080.md": "d732edb758cfa983"}, "day:us-history-i:81": {"courses/us-history-i/u05-2/d081.md": "3952004405678073"}, "day:us-history-i:82": {"courses/us-history-i/u05-2/d082.md": "4f00502b9a4de61f"}} -->
