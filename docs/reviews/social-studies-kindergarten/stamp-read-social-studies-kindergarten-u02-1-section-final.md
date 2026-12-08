STATUS: PASS
Line: section social-studies-kindergarten 2.1 (trusted final read)

Read in full: docs/courses/social-studies-kindergarten/u02-1.md and its seven pieces (cards-class-jobs, cards-paintbrush-helper, cards-sorting-cards, family, opener, readaloud-job-left-unfinished, record), judged against s02.md, days.csv rows 11 and 12, items/wrongs/parts rows s02-R11, X11, X11b, X12, X12b, E1, E1b, E1c, P12-1, the progression row ssk-jobs-helping, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. The section is sound, safe and runnable (day 11 is 25 minutes, day 12 is 25), with accessible jobs, no home disclosure, no reward or ranking, and invented exit cases that match their item rows. As found it had one FIRM: a heard-rotation claim that contradicted the unit plan. While checking the unit plan I also found that its day 11 exit row disagrees with items.csv. The section follows the item data word for word, so that fault sits above the section and is listed for the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u02-1.md:12 | FIRM | contradicts layer above / wrong claim | "so each child is heard about once a week"; six of about 30 a day on lessons every other school day is once every five lessons (about two weeks), as s02 field 5 says | Done: "about once every five lessons" |
| docs/courses/social-studies-kindergarten/u02-1.md:26 | SOFT | layers above disagree | E11 (Nell and the snack napkins) matches items.csv s02-X11/X11b and the piece, but s02 field 5's day 11 row still describes a paintbrush helper | For the layer above (below) |
| docs/courses/social-studies-kindergarten/u02-1.md:35 | SOFT | timing of a repair | The H repair said "Next opening (5 minutes)", but day 13 is already 30 minutes | Done along with the 2.2 fix: the repair moves to a day 19 group, which the unit plan allows |
| docs/courses/social-studies-kindergarten/u02-1.md:27 | SOFT | wording | "the rotating six pairs" is 12 children, but elsewhere the rotation is six children | Say "the rotating six children and their partners" |
| courses/social-studies-kindergarten/u02-1/cards-paintbrush-helper.md:8 | SOFT | file name | The file is named paintbrush, but the card is the snack helper | Keep the id; a later tidy-up may rename it |
| courses/social-studies-kindergarten/u02-1/cards-sorting-cards.md:18 | SOFT | layout | The "## Key (teacher)" heading is empty and is followed by a second heading | Merge the two headings |
| courses/social-studies-kindergarten/u02-1/readaloud-job-left-unfinished.md:16 | SOFT | picture consistency | Page 1 puts the puppet on a child's hand; page 2 says a teacher's hand | Pick one hand for every page |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: s02.md field 5, daily exit table, day 11 row: replace the paintbrush case with the item data's case: "Mark: circle what still needs doing. New card shows a pretend child, Nell, who set out the snack cups and sat down while the napkin basket is empty and three children wait. 'Who counts on this job, and what still needs doing?' The waiting children; the empty napkin basket. Accept another safe finish shown in the picture." (Alternatively, change items.csv s02-X11/X11b to the paintbrush case. One of the two must change.)
For the layers below: d011/d012 not opened. The day 12 Shared shape note is missing (plan.py shape-note fails on every section plan in this course, so it is a course-wide baseline).

Checked:
- Days, kinds, goals, codes and owned item 1 against days.csv and s02; the retrieval task (R11) against s02 field 4.
- E11, E11b and E12 stems, keys and wrong answers against items.csv and wrongs.csv; the cases are new and nothing in them gives the answer away.
- Pieces: read-aloud at a read-aloud level, invented and labeled so, disability shown with dignity; job cards; exit cards and their keys; family note (no home reporting) in English and Spanish; record sheet look-for counts.
- Safety and sensitivity: no lifting, climbing or blocked exits; adults keep safety jobs; no chore reports; jobs not gendered.
- Minutes: day 11 is 3+2+4+6+5+3+2 = 25; day 12 is 3+4+5+6+5+2 = 25.
- unitplan.py, plan.py and gate.py.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: 1. u02-1.md:12, "once a week" changed to "once every five lessons". (Also u02-1.md:35, the H repair moved to day 19 to match the 2.2 timing fix.)
Checks: unitplan.py PASS for u02-1.md. plan.py: only the course-wide shape-note lines for days 11 and 12, also in the baseline. gate.py: 0 failing, 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:2.1": {"courses/social-studies-kindergarten/u02-1/cards-class-jobs.md": "5cf8c96a4227d157", "courses/social-studies-kindergarten/u02-1/cards-paintbrush-helper.md": "9e59ab9926223cfd", "courses/social-studies-kindergarten/u02-1/cards-sorting-cards.md": "e7e55b1e1191cd54", "courses/social-studies-kindergarten/u02-1/family.md": "aa4371c7fea4411e", "courses/social-studies-kindergarten/u02-1/opener.md": "356a526327f7ef95", "courses/social-studies-kindergarten/u02-1/readaloud-job-left-unfinished.md": "ad8da69ee23841c9", "courses/social-studies-kindergarten/u02-1/record.md": "7fbd99c5479d733e", "docs/courses/social-studies-kindergarten/u02-1.md": "1c5535118ad22b03"}} -->
