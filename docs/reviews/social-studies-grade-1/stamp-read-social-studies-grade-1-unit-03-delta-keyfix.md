STATUS: PASS
RIPPLE: none

The diff moves item ownership to the items.csv unit column and resets day 30 to 5/14/11 minutes, matching days.csv ("Orient 5; Items 1 to 3 14; Item 4 11"). It hears item 4 one pair at a time, keeps the pair questions inside what the summary gives, and renews the exits for days 20 and 23 to 29 to match items.csv. Section plan u03-3.md already says the same. One FIRM came from the surrounding text. With only about twelve children heard on day 30, the unit still said every unheard child "is heard ... on the respond day's fresh try". Section 3.3 plans about eight more there and leaves the rest to the rotation. The unit also said item 4 is scored "only from ... the day 30 sitting". That contradicted its own catch-up line, and it promised more than day 31's ten-minute retry can hold. I fixed both sentences, so the read passes.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s03.md:47 | FIRM (fixed) | About 18 of 30 item 4 exchanges are now unheard on day 30. The unit said all would be heard in day 31's fresh try, which has no room for nine pairs, and that item 4 is scored only from day 30. | Now: about twelve heard on day 30 and about eight on day 31, with the rest not yet seen until the rotating six reaches them. Item 4 is scored from the day 30 sitting or, if a pair was not heard, when it is heard later, always on unseen cases. |
| docs/courses/social-studies-grade-1/s03.md:88 | SOFT | The goal map for day 23 says "what a new made-up paper did", but the exit now asks what the paper says. | Change to "what a new made-up paper says". |
| docs/courses/social-studies-grade-1/s03.md:90 | SOFT | The goal map for day 25 says "a question about what the members chose", but the exit now asks about the members' ideas. | Change to "about the members' ideas". |

Fixed and re-checked
- s03.md:47: re-read against u03-3.md lines 104 to 116 (twelve on day 30, eight on day 31, the rest by rotation) and days.csv day 30. unitplan.py check: PASS. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:3": {"docs/courses/social-studies-grade-1/s03.md": "9d11d76a842ee461"}} -->
