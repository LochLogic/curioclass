STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:2
RIPPLE: none

Small-change read of s02.md. One line changed: the ~SHAPE.S3.2.4 row in section 2. The parent diff is empty.

Old: "The full indicator, including acting on feedback, was assessed in unit 1."
New: "Unit 1 plans to check directions and feedback (planned only)."

Checked against the sources:
- s01.md items 4 (day 11, "Conduct in practice. Follow directions. Act on feedback.") and day 12 plan a conduct check of directions and feedback for SHAPE.S3.2.4. days.csv day 11 says the same ("stops on the signal and acts on one cue the teacher gives, S3.2.4"). The new claim is supported. Saying "planned only" removes the earlier claim that the indicator was already assessed, which was stronger than the plan.
- The rest of the row is unchanged ("Start and stop on the teacher's signals in an in-place routine", evidence 4). It still agrees with days.csv day 22 ("answers the start and stop signals (S3.2.4, review)") and with u02-1.md, which reviews directions and feedback from u01-1 and samples only the start and stop response on day 21.
- The edit does not contradict the frame, the scope and sequence, or the progression row k-share-space.
- No page below copies the old wording; a grep for "assessed in unit 1" and "including acting on feedback" across the course finds nothing. u02-1.md already matches the new text, so nothing below needs a look.
- scripts/unitplan.py check physical-education-grades-k-to-2: PASS on s02.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

<!-- read-hashes {"unit:physical-education-grades-k-to-2:2": {"docs/courses/physical-education-grades-k-to-2/s02.md": "d0c51242ea6b9911"}} -->
<!-- read-kind delta -->
