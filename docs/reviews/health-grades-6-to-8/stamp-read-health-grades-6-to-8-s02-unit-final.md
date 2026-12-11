STATUS: FAIL
Line: unit health-grades-6-to-8 2

Read docs/courses/health-grades-6-to-8/s02.md in full with its plan_facts view, against frame.md row 2 and the lines naming unit 2 (the help-steps and source-check models carried), scope-and-sequence.md unit 2 and course-level checks, days.csv days 6 to 9 (plus day 5's response note and days 10, 25, 60, 61, 97 and 100), progression rows g6-phw-adult-or-professional, g6-s-reach-reliable-help, g5-phw-when-to-get-care, g5-phw-health-information and their hands_on rows, APPROACH.md, the health lens and the NHES and HECAT codes named. The day list matches days.csv. Kinds, codes, the retrievals on days 6 and 8, the emergency services scene on day 6, the help sheet naming the counselor, the nurse and 988 by purpose, the source card held for day 8 only, the end check (three unseen cases, one facts-in-use item per fact, a valuing item scored on the fact) and the privacy and disclosure controls all agree. One FIRM was found. days.csv day 5 places unit 1's response inside the next unit's ten-minute openers, and s01 field 7 uses day 7's ten-minute opener (2 + 5 + 3 = 10). s02 timed day 7 with a 5-minute opening, so that response had no minutes. Day 7 was retimed in s02. Verdict as found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:73 | FIRM | time / layer above | Day 7's 5-minute opening gave no room for unit 1's response. days.csv day 5 places that response in the next unit's ten-minute openers, and s01 field 7 runs it on day 7 (2 + 5 + 3 = 10). | Fixed: day 7 is a 10-minute opener holding unit 1's response, 6 to model, three 6-minute script rounds, 5 for self-check 1, and 6 for exit and collection (10 + 6 + 18 + 5 + 6 = 45). |
| s02.md:52 | SOFT | item | For item 2, a student can answer by restating the case ("hurt for days", "standing hurts"). | Optional: ask which of two details Teo should lead with and why. |
| s02.md:63 | SOFT | goal map | Day 6's exit kind is "recognize", but the exit asks for a written first line (produce). | Optional: set exit kind to produce. |
| s02.md:91 | SOFT | response | "Return one private prompt at the next meeting" spends unit 3's day 10 minutes without a place in s03. Day 26 also responds to unit 2 items after the mid-year check. | Optional: name the mid-year respond day 26 as the place for remaining not-yet steps. |
| s02.md:101 | SOFT | time | The short path folds day 7 into day 8 without saying where unit 1's response then goes. | Optional: move the 10-minute response into day 8's opener on the short path. |
| s02.md:105 | SOFT | wording | "Send on day 6, directly to any student 18 or older" reads as if only those students get the note. | Optional: "Send on day 6. Send directly to any student who is 18 or older, ...". |
| s02.md:28 | SOFT | wording | Day 97 is a readiness check on g6-phw-adult-or-professional, not a retrieval. | Optional: "checks the helper choice on day 97". |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: Section 2.1 day 7 should carry the 10-minute unit 1 response opener and the 6-minute script rounds. The day 9 response and after-class marking go to the section's day 9 page.

Checked:
- Day list vs days.csv, header kinds, day span, school days 20 to 30
- Codes per day; NHES S3.8.1 and S3.8.2 paraphrases; HECAT PHW.HBO10, HBO11 and S.HBO7
- Retrievals days 6 and 8 (5 + 10 + 12 + 12 + 6 = 45); no readiness check, as the frame says
- Help card held day 7 and withdrawn day 8; source card day 8 only; day 9 unaided
- Five end items: one ask each, new cases, look-fors and two samples, error register A to E, a valuing item scored on the fact
- Minutes: day 9 (3 + 7 + 16 + 4 + 12 + 3 = 45), first-slip marking 30 x 30 s = 15 min during the 27 minutes of independent work, after-class marking 30 x 90 s = 45 min
- Facts and sources: emergency call for a person not breathing, persistent symptom, access barriers, each with source and year
- Comes back: days 10, 25, 60 to 64, 97 and 100 against days.csv
- Privacy, disclosure, help sheet, family note in English and Spanish, APPROACH.md unit fields
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:73: day 7 retimed to hold unit 1's 10-minute response opener (10 + 6 + 18 + 5 + 6 = 45).
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-6-to-8:2": {"docs/courses/health-grades-6-to-8/s02.md": "1ac64082d55c8ab0"}} -->
