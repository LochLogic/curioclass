STATUS: FAIL
Line: unit health-grades-3-to-5 3

I read docs/courses/health-grades-3-to-5/s03.md in full with its plan_facts view, along with the frame row, the scope section, days.csv days 9 to 16, the five owned progression rows and their one-hop rows, the HECAT and NHES ids named, APPROACH.md and UNIT-PLAN.md. The unit matches the layers above. Its day span, kinds, codes, behavior outcomes, retrieval days, card hold and withdrawal days (help-steps on days 10 and 11, decision-steps on day 12, both withdrawn on day 13), self-checks on days 12 and 13, the S3.5.2 list judged on day 14 after written feedback and revision on day 12, the day 15 sampling and the safety and sensitivity controls all agree. I found one FIRM. Check item 1c reused the story of the day 11 practice and exit (a club, handwashing before snack, which written resource to use), so it was not an unseen case as the frame and rule 4 require. It is fixed. Verdict as found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-3-to-5/s03.md:53 | FIRM | item reuses a taught story | Item 1c (club, written handwashing steps before snack, which resource) repeats the day 11 practice "choose a handwashing guide" and the day 11 exit (line 146, bird count club, cleaning hands before snack). It is not an unseen case (frame "unseen short written scenarios"; UNIT-PLAN rule 4). | Fixed: the case is now written sun safety tips for the club's afternoon outside. The look-for is a printed sun safety page chosen by a teacher or the school nurse. |
| s03.md:3 | SOFT | header | The header has no days by kind (understanding 3, application 1, check 1) and no "A plan, not a lesson" line. | Add them to the header line. |
| s03.md:107 | SOFT | time | The day 14 timing fits but is tight: 3+5+3+2+13+2+2 = 30, and items 4 to 14 get 13 minutes for 11 read-aloud items (about 71 seconds each). | Mark items 12 and 13 as the first to drop to oral if time runs short, or let pointing answers stand for them. |
| s03.md:164 | SOFT | time | On day 10 the "5 exit and cleanup" holds 2 minutes for the exit and 3 for the unit 2 retry, which leaves 0 minutes for cleanup. | Take 1 minute from the 8-minute hook and model. |
| s03.md:148 | SOFT | item near-reuse | The day 13 exit (a prize link that asks for a phone number) and item 10 (a seed link that asks for a school name) have the same shape. | Give item 10 a different kind of request, such as a photo or a meeting. |
| s03.md:133 | SOFT | source wording | "Poison Control ... US government text, undated" reads as if poison.org were a government site. It is a nonprofit. Only the HRSA Poison Help page is government text. | Put "nonprofit" after "Poison Control". |
| s03.md:136 (field 10, norm) | SOFT | fact not verified | I did not verify the "5.9%" NSDUH 2025 figure because the page refused an automated read. The plain norm ("most did not drink in the past month") holds in every recent survey year. | Browser check the figure at the expert read. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none. Generator note: plan_facts shows day 12 with HBO4 and HBO6, from days.csv. The progression row g3-s-decide-careful says HBO4 and HBO5. s03 lists all three, so this is not a fault in the unit, but days.csv and the row should agree.
For the layers below: the day 15 plan must fit the mid-year check in 23 minutes, since 3 minutes go to the unit 3 retry.

Checked:
- Day list against days.csv (unitplan.py), kinds, codes, retrieval rows and days
- Card hold and withdrawal, self-checks, and the S3.5.2 feedback and revision before scoring
- All 16 check items: one ask each, look-fors with a meeting and a missing example, error letters, ownership
- Facts: car restraint, helmet, water, fire escape, crossing, 911 rule, medicine, alcohol, plain norm
- HECAT and NHES ids, the seams in field 3 against days 23, 29, 36 to 38, 41, 42, 70 and 71
- Day minutes (U6), field 7 marking and response, APPROACH fields, family note EN and ES, sensitivity lines

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:53, item 1c: the case is now sun safety tips for the club's afternoon outside, so it no longer repeats the day 11 handwashing resource story.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-3-to-5:3": {"docs/courses/health-grades-3-to-5/s03.md": "e67fb73c275be846"}} -->
