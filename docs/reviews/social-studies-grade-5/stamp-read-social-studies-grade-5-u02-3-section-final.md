STATUS: PASS
Line: section social-studies-grade-5 2.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u02-3.md in full and every piece in courses/social-studies-grade-5/u02-3/ apart from day files: opener, hiring-slips-21, procedure-slips-22, change-slips-23, exit-21, exit-22, exit-23, fresh-checks. I judged them against s02.md, the days.csv rows for days 21 to 23 and items.csv. These facts are right: the 1795 Hoban payroll; Smith hiring himself out; Flora's 1772 deed, paid for by Anthony Vassall; the 1787 Vassall home (both checked on the NPS page); Walker 1781 to 1783; Freeman 1781; Hall 1777; Pennsylvania's 1780 act with service until 28. Every day fits its 40 minutes. As found, the read had one FIRM fault: the plan's copy of the X23b key did not match the item row and left out the Pennsylvania step. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u02-3.md:32 | FIRM | copy differs from data; a scored step is missing | The X23b key ("family security ... discrimination persists") left out the Pennsylvania-unknown component that items.csv scores, and overclaimed "family security" | Replaced with the items.csv answer, word for word (done) |
| docs/courses/social-studies-grade-5/u02-3.md:28 | SOFT | internal wording | It says it owns Q3 to Q7, then says Q4 belongs to 2.2 | Write "Q3, Q5, Q6, Q7" |
| courses/social-studies-grade-5/u02-3/exit-22.md | SOFT | exit load | Three asks in 8 minutes | None needed |
| u02-3.md days 21 to 23 | SOFT | plan.py shape-note | 3 baseline FAIL lines | Rename each day's Shape line as the checker expects |

Counts: 1 FIRM, 3 SOFT.

Items whose printed task or key changed: none (the plan copy now matches the item row)
For the layer above: see section 2.1.
For the layers below: none

Checked:
- The plan against s02.md and the days.csv rows for days 21 to 23.
- Exit copies against items.csv (X21 to X23b).
- The facts, using the NPS Vassall page.
- Keys and record components.
- Legal status is stated accurately.
- Minutes: 40 a day.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: 1. u02-3.md:32, X23b key copied from items.csv.
Checks: unitplan.py PASS. plan.py shows only the baseline shape-note lines. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:2.3": {"courses/social-studies-grade-5/u02-3/change-slips-23.md": "2c4323de1a6fd594", "courses/social-studies-grade-5/u02-3/exit-21.md": "d26ac1130fde1001", "courses/social-studies-grade-5/u02-3/exit-22.md": "d211d940fdf4c4e9", "courses/social-studies-grade-5/u02-3/exit-23.md": "be9b5fb2e12fa816", "courses/social-studies-grade-5/u02-3/fresh-checks.md": "110131b84315344b", "courses/social-studies-grade-5/u02-3/hiring-slips-21.md": "101d052d2b867d6f", "courses/social-studies-grade-5/u02-3/opener.md": "74dc17b82cb10677", "courses/social-studies-grade-5/u02-3/procedure-slips-22.md": "44ceb213678edb23", "docs/courses/social-studies-grade-5/u02-3.md": "0ca12b440180f528"}} -->
