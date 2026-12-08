STATUS: PASS
Line: section social-studies-grade-5 2.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u02-2.md in full and every piece in courses/social-studies-grade-5/u02-2/ apart from day files: opener, scope-cards-18, rights-fragments-19, action-cards-20, exit-18, exit-19, exit-20, fresh-checks. I judged them against s02.md, the days.csv rows for days 18 to 20 and items.csv. I checked these facts and they hold: Georgia's ban ran from 1735 and was repealed for 1751; 7 people were enslaved at the Vassall estate in 1774 (checked on the NPS page); the 1705 Virginia escape clauses; Fort Mose in 1738, with Spanish conditions on freedom; Venture Smith's marriage to Meg and their separation by sale. As found, the read had four FIRM faults: a student card that printed an exit's answer, an unsupported fact, and two places where the plan disagreed with its pieces or with days.csv. All four are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u02-2/scope-cards-18.md:14 | FIRM | page prints exit answer | Card G printed "All thirteen colonies then permitted slavery.", which is X18b's answer word for word, on the same day | Sentence removed; the teacher still teaches it orally in "Explain legality" (done) |
| courses/social-studies-grade-5/u02-2/action-cards-20.md:14 | FIRM | claim the source does not support | It said Fort Mose was "established ... by people who escaped". The Spanish governor established it for them | "by" changed to "for" (done) |
| docs/courses/social-studies-grade-5/u02-2.md:30,32 | FIRM | plan vs piece | The plan puts X18a and X20a on the half slip; the pieces print them in the Exit box | Both now read "(student-page Exit box)" (done) |
| docs/courses/social-studies-grade-5/u02-2.md:28 | FIRM | contradicts days.csv and the unit plan | It claimed "Q1" and said the skeleton assigns Q4 to section 2.3. Day 16 shows Q1a, and s02.md names 2.1 | Now reads "Q1b to Q1d (day 18), Q3a's restrictions side (day 19) and Q4 (days 19 and 20), as days.csv shows them" (done) |
| courses/social-studies-grade-5/u02-2/rights-fragments-19.md:16 | SOFT | practice unanswerable from page | P19-3 asks for the recipient of the Vassall request, but the fragment does not name one | Add "to the Massachusetts legislature" |
| courses/social-studies-grade-5/u02-2/exit-20.md | SOFT | weak exit | X20a's stem states both records' destination, so it can nearly be answered by pointing | None; aligned to the unit plan's E20 |
| u02-2.md days 18 to 20 | SOFT | plan.py shape-note | 3 baseline FAIL lines | Rename each day's Shape line as the checker expects |

Counts: 4 FIRM, 3 SOFT.

Items whose printed task or key changed: none (scope-cards-18 is a teaching card; no item stem or key changed)
For the layer above: see section 2.1 (Owner column; error letter S; X19b's error letter).
For the layers below: day 18's day file, if it copies card G, should drop the removed sentence.

Checked:
- The plan against s02.md and the days.csv rows for days 18 to 20.
- Exit copies against items.csv.
- The facts on the cards, using the NPS Vassall page.
- Keys X18a to X20b, R18 to R20.
- Sensitivity: no auction, no role play, no backdated literacy laws.
- Minutes: 40 a day.
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked: 1. scope-cards-18 G, answer sentence removed. 2. action-cards-20, Fort Mose wording. 3. u02-2.md, Exit box placement for X18a and X20a. 4. u02-2.md, owned items.
Checks: unitplan.py PASS. plan.py shows only the baseline shape-note lines. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:2.2": {"courses/social-studies-grade-5/u02-2/action-cards-20.md": "fa8dee4441c2e21e", "courses/social-studies-grade-5/u02-2/exit-18.md": "272bf1b2e13d9a3a", "courses/social-studies-grade-5/u02-2/exit-19.md": "217aebc4884b9d3e", "courses/social-studies-grade-5/u02-2/exit-20.md": "821176ff620b1d1e", "courses/social-studies-grade-5/u02-2/fresh-checks.md": "db3fff8599b6a9d6", "courses/social-studies-grade-5/u02-2/opener.md": "17692cb656742e7c", "courses/social-studies-grade-5/u02-2/rights-fragments-19.md": "beeefa169608cedd", "courses/social-studies-grade-5/u02-2/scope-cards-18.md": "481a94ab5564531c", "docs/courses/social-studies-grade-5/u02-2.md": "e1916e1b4be42559"}} -->
