STATUS: PASS
RIPPLE: yes

Delta read of section 3.4 against the layer-above pass. No own file changed before this read. The unit plan has now settled the Techiman label: students see "reported in a Ghanaian newspaper, 24 June 2023", always with the full date, and the newspaper is named only in sources.csv U3J. As found, this section disagreed with that in two places (2 FIRM). The plan still told the teacher to label the Record "reported in the Daily Graphic". The Record card printed only "2023". Both are fixed. Q7 in u03-4.md:26 already describes the new packet C (a Canadian supplier, with each side relying more on the other as orders grow), and the day 61 to 64 exits match the unit plan's exit table (the cocoa card included). RIPPLE is yes because the printed label on the Record changed, and the day 63 and 64 pages may quote it.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| u03-4.md:16,88 | FIRM | Label given as "reported in the Daily Graphic, 24 June 2023"; unit plan field 6 now says "reported in a Ghanaian newspaper, 24 June 2023", with the newspaper named only in U3J | Changed to the unit plan's label (done) |
| cards-techiman-record.md:6,8 | FIRM | Printed label "a Ghanaian newspaper, 2023"; unit plan field 6 requires the full date always | Title and credit now "reported in a Ghanaian newspaper, 24 June 2023" (done) |
| s03.md:203 | SOFT | For the layer above: field 6 still says "the market's current state is read on the assembly's page before day 63", but field 10 and U3J say the assembly pages are not used | Drop the line or mark it not planned |
| opener.md:19 | SOFT | Still open from the full read: Togo is missing from Ghana's borders | Add Togo |

For the lower layers: day 63 and day 64 pages that print the Record's label should use "reported in a Ghanaian newspaper, 24 June 2023".

Fixed and re-checked:
1. u03-4.md lines 16 and 88 now give the unit plan's label. I re-read both lines against s03.md:203 and they agree.
2. cards-techiman-record.md title and credit now print the full date and no newspaper name.
Checks after the edits: unitplan.py check social-studies-grade-3 PASS on every file; printday.py check shows only the unit 5 lines (s05-S1 to S8), none for this section.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-3:3.4": {"courses/social-studies-grade-3/u03-4/blank-cue-sheet.md": "bfc638530bd8afa7", "courses/social-studies-grade-3/u03-4/blank-day61-map-legend.md": "309a89e6e90ec321", "courses/social-studies-grade-3/u03-4/blank-day62-arrows.md": "372b1f3dee30b33e", "courses/social-studies-grade-3/u03-4/blank-day64-compare.md": "ef62b8cd7d9a4c73", "courses/social-studies-grade-3/u03-4/cards-day61.md": "67b052ec4429c5ed", "courses/social-studies-grade-3/u03-4/cards-day62.md": "c3bc03491e7fe182", "courses/social-studies-grade-3/u03-4/cards-day64.md": "c5317dac9651fc11", "courses/social-studies-grade-3/u03-4/cards-exits-61-64.md": "b94d3a89974258f1", "courses/social-studies-grade-3/u03-4/cards-techiman-record.md": "c373a9b16e53f291", "courses/social-studies-grade-3/u03-4/key-exits-61-64.md": "8dc2573fe8e69392", "courses/social-studies-grade-3/u03-4/opener.md": "80bc2494fcf417f0", "docs/courses/social-studies-grade-3/u03-4.md": "67315f953d5806b7"}} -->
