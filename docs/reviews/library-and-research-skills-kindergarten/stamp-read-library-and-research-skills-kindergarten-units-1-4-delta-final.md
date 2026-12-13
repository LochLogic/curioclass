STATUS: PASS
Small-change read of unit:library-and-research-skills-kindergarten:1, :2, :3, :4

## unit:...:1 (s01.md)
Changed: the day 4 drawing is now marked on day 4 (first completed drawing, help included). Day 5 revision is noted separately and the original mark is kept. Field 7 groups from the original marks and transfers the original day 4 count. B now covers other sequence errors. The sources note says the error examples come from the frame and scope.
Verdict: PASS. Matches days.csv day 4 ("marks the class checklist ... as children finish") and day 5 ("its checklist mark is the day 4 drawing plus this item"). Minutes still add up: day 4 has 3+2+4+10+3+3=25, day 5 has 3+15+4+3=25 and day 6 has 3+10+9+3=25. The register sources (A to D) are the frame and scope, as the note says.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:...:2 (s02.md)
Changed: Builds on now says "Planned only within library" and "Unit 1 schedules". On day 11, each child fetches and classifies privately, item 3's lines and prompt are read once to the group of five, and sides vary across children. The sources note is added.
Verdict: PASS. Day 11 is still 3+15+2+2+3=25 minutes, with six groups of five at about 2.5 minutes. The item list and end test still match days.csv day 11.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s02.md:46,51 | SOFT | Item 3 is now read to the group, but "Vary sides across children" still reads as if it were given one child at a time. The page could say how each child points privately (each child has their own pair). | none |

## unit:...:3 (s03.md)
Changed: Builds on is reworded to "schedules". Day 18 marking now uses shown, shown with help or not yet seen, with A or B kept in a diagnostic column. The giraffe source line is changed to the coat, and a giraffe-diet source (fruit) is added for the day 16 passage.
Verdict: PASS. Day 18 is still 3+2+10+7+3=25 minutes, and the item still matches days.csv day 18. The new giraffe link supports the fruit fact that u03-1 uses.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s03.md:81 | SOFT | "Children who met the item" still uses the old met/missed wording. The new scale says "shown". | none |
| s03.md:105 | SOFT | "its day 19 replay": field 7's B reteach says only "a practice passage", so the giraffe is implied, not named. | none |

## unit:...:4 (s04.md)
Changed: day 24 now has 11 minutes of shares and 3 of feedback, plus the two-detail clarification task. Where it sits is reworded. The day 21 retrieval cover line is now "A guide to growing beans." Marking uses shown, shown with help or not yet seen. Error D (title given for a maker) is added and labelled "from memory", and the day 26 C or D reteach and "count of independent showings" are added. The sources note on D is added.
Verdict: PASS. Day 24 now uses 3+11+3+3=20 of 25 minutes, so it fits. Day 26 is 3+5+12+2+3=25 and day 25 is unchanged. Error D is labelled as an anticipated response from memory, the same way as s03's B, which passed. It is not a claim of fact. The end test and day list still match days.csv rows 20 to 26.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s04.md:76 | SOFT | The source for D, "From memory, anticipated for E21", is weak. A planned contrast from k-who-made-book would be firmer. | none |

RIPPLE: none

## For the lower layers
- u01-1 day 4 and 5: check that the day pages mark the drawing on day 4 and only note the day 5 revision.
- u03-1: check the day 16 giraffe passage puts fruit before the coat detail. Line 85 reads "chews fruit. Its coat has patches." This is consistent.
- u04-1 day 24: check it uses the 11 plus 3 minute split and the two-detail clarification task. Check day 21 uses the "A guide to growing beans." cover line.
- u02-1 day 11: check item 3 is read once to the group of five.

## Fixed and re-checked
none. Run anyway: `python -X utf8 scripts/unitplan.py check library-and-research-skills-kindergarten` passes for s01 to s04 and u01-1 to u04-1.

<!-- read-kind delta -->
<!-- read-hashes {"unit:library-and-research-skills-kindergarten:1": {"docs/courses/library-and-research-skills-kindergarten/s01.md": "9f191244c71bd538"}, "unit:library-and-research-skills-kindergarten:2": {"docs/courses/library-and-research-skills-kindergarten/s02.md": "b84d30a7a57f7471"}, "unit:library-and-research-skills-kindergarten:3": {"docs/courses/library-and-research-skills-kindergarten/s03.md": "bc0893a2182af9a8"}, "unit:library-and-research-skills-kindergarten:4": {"docs/courses/library-and-research-skills-kindergarten/s04.md": "1d3f96eaf2a997be"}} -->
