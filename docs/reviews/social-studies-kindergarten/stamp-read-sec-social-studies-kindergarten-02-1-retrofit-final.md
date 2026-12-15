STATUS: PASS
Line: section social-studies-kindergarten 2.1

Read in full: docs/courses/social-studies-kindergarten/u02-1.md and its pieces (opener, readaloud-job-left-unfinished, cards-class-jobs, cards-paintbrush-helper, cards-sorting-cards, family, record), against s02.md, days.csv rows 11 and 12, the items and wrongs rows they use (s02-R11, P11-1, P11-2, X11, X11b, P12-1, P12-2, X12, X12b, E1 to E1c), materials.csv, DEFAULTS.md, ENGINES.md and `dayshape.py shape`. As found, the plan ran both days in the default `sources` engine (Warm-up, Teach, Together with `Show: mark the page` and a scan-and-reteach move, On your own at the 5-minute floor with a small group, Partners, Exit ticket every child marks) and agreed with the unit plan on goals, items, exits and hand-offs. Two exit lines could not run in their minutes with one adult (arithmetic below); both were fixed in the plan and the days. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u02-1.md:54 | FIRM | one-adult, timing | Day 11 exit, 3 min: every child "points" on a quarter-page card while the teacher also hears three privately. A point does not stay. Prompt 30 s + 30 points seen one at a time at about 4 s = 120 s + 3 x 20 s heard = 60 s, so 210 s > 180, and the children cannot hold their points while she listens. | Fixed: "Every child points on a fresh card for E11, leaves a token there for the teacher to tick, and indicates who counts on it." With tokens: 30 s + 30 x 2.5 s = 75 s + 60 s = 165 s, which fits 180. |
| docs/courses/social-studies-kindergarten/u02-1.md:65 | FIRM | timing | Day 12 exit, 3 min: hand out 15 trays (40 s), pairs return cards (40 s; three pairs watched during it), hand out fresh pictures (40 s), tokens (10 s), tick 30 tokens (90 s) = 220 s > 180. | Fixed: "5 min. Exit ticket: sorting cards." The day is now 27 minutes, inside the course's 20 to 30 (DEFAULTS.md, frames.csv). days.csv holds no minutes. |
| docs/courses/social-studies-kindergarten/u02-1.md:26 | SOFT | other | E11 said "Mark: circle", but s02 day 11 says "Mark: point" and the line itself says "(all point, E11)". | Fixed along with the token fix: "Mark: point to what still needs doing and leave a token on it". |
| docs/courses/social-studies-kindergarten/u02-1.md:49 | SOFT | engine | The day 11 Warm-up is 12 of 30 min (40%). It holds the story hook (really a Launch), 4 min of retrieval and a 5-min trace or repair. The unit plan does order hook, then retrieval, so this is allowed, just long. | Optional: move the pages 1 to 7 hook into the Teach line, which would leave a 7-min Warm-up of retrieval and repair. |
| courses/social-studies-kindergarten/u02-1/readaloud-job-left-unfinished.md:16 | SOFT | other | Page 2 has Tuli "held by a smiling teacher's hand", but page 1 says "on a child's hand". | Make it "held by the same child's hand" on page 2. |
| courses/social-studies-kindergarten/u02-1/cards-sorting-cards.md:18 | SOFT | other | An empty "## Key (teacher)" heading sits above "## Marking notes". | Delete the empty heading. |
| courses/social-studies-kindergarten/u02-1/cards-paintbrush-helper.md:8 | SOFT | other | The file name says paintbrush, but the card is the snack helper. | Leave it, since ids are never renamed. Note for the art list. |

Counts: 2 FIRM, 5 SOFT.
Items whose printed task or key changed: none (s02-X11 still asks for a point; the token only keeps the point visible).
Data fixes for the lead: none.
For the layer above: none.
For the layers below: d011 exit and d012 exit carried the same timing faults (fixed; see days-social-studies-kindergarten-02-1.md).
Checked / not checked:
- Checked: every field against UNIT-PLAN "The section plan: fields, in order"; the Day 11 and Day 12 blocks against d011 and d012 (parts, minutes, `Show:`, the moves, the small groups); items, wrongs and materials rows; the keys of X11, X12, P11-1 and P12-1 (right); job access, rotation, no home disclosure, adults keeping safety jobs; the family note (no report about home).
- Not checked: the Spanish of family.md, which was only skimmed; the record piece's End columns, which belong to 2.4; the art, which does not exist yet.
The read found 2 FIRM. Fixed and re-checked:
1. u02-1.md:54, the day 11 exit: a token marks the point so the teacher can tick it (d011:51 matches).
2. u02-1.md:65, the day 12 exit: 3 min became 5 min (d012:47 matches).
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 11 to 14; lesson.py check: 0 failures on every u02-1 and u02-2 file; unitplan.py check PASS on u02-1 and u02-2)

<!-- read-hashes {"section:social-studies-kindergarten:2.1": {"courses/social-studies-kindergarten/u02-1/cards-class-jobs.md": "5cf8c96a4227d157", "courses/social-studies-kindergarten/u02-1/cards-paintbrush-helper.md": "9e59ab9926223cfd", "courses/social-studies-kindergarten/u02-1/cards-sorting-cards.md": "e7e55b1e1191cd54", "courses/social-studies-kindergarten/u02-1/family.md": "aa4371c7fea4411e", "courses/social-studies-kindergarten/u02-1/opener.md": "356a526327f7ef95", "courses/social-studies-kindergarten/u02-1/readaloud-job-left-unfinished.md": "ad8da69ee23841c9", "courses/social-studies-kindergarten/u02-1/record.md": "7fbd99c5479d733e", "docs/courses/social-studies-kindergarten/u02-1.md": "10fd9d835d857f62"}} -->
