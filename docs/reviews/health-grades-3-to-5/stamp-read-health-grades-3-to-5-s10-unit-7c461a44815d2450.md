STATUS: FAIL
Line: unit health-grades-3-to-5 10

I read s10.md in full, both as written and with its generated facts, against the frame, scope and sequence, days ledger, progression and health planning guidance. The four day rows match the ledger word for word. As found, the emergency key excluded a safe response, the short check lacked a friend's message, and two generated fields disagreed with the data. I fixed both assessment faults. The two generated discrepancies remain in the version readers receive.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:39 | FIRM | Emergency scoring | The key accepted Bea calling 911 only if the adult could not help. That condition excludes calling immediately while also alerting the adult to the child's breathing trouble. | Credit either alerting the adult to call immediately or calling while alerting the adult. Require the reason to identify the urgency. |
| s10.md:45 | FIRM | Short check | Each child made an ask to an adult and then replied to their own words. Neither short card supplied a friend's message to listen to and answer. | Put Robin's or Kai's request on the inside of the folded card. After giving the adult their own ask, the child reads or hears the request and gives an independent listening reply. |
| s10.md:6 (rendered lines 14 and 15) | FIRM | Indicator ownership | The generated field says NHES.S4.5.1 and NHES.S3.5.1 are first owned later. The progression places them in grade 3 at health.csv lines 65 and 67. The written plan correctly identifies units 4 and 3. | Have the shared renderer print “practiced here, owned in grade 3” for both indicators, using each indicator's owner grade to distinguish prior learning from a later expectation. |
| s10.md:82 (rendered line 121) | FIRM | Supplies | The generated list of days naming supplies reports only 40 and 42. Day 41 explicitly names written scripts and a self-check card. Day 43 names a card and a marked sheet. | Update the shared supplies lookup to recognize these materials in health goals and notes. Unit 10's rendered list should include days 40 through 43. |
| s10.md:38 | SOFT | Worry clue | Sal names the worry immediately after describing tight shoulders. The student still has to choose and justify an action, but has little interpreting to do. | Keep the team-list context and tight shoulders. Omit Sal's sentence naming the worry. |
| s10.md:59 | SOFT | Exit transfer | The skating exit changes the setting but repeats the pool model's decisive clue and nearby-adult response. | Give Lee a different observable clue to urgency and retain the request for a first action and reason. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: The frame, scope, ledger and progression support the unit. The lead's two fixes are in the shared generator, scripts/unit_skeleton.py. At line 1772, use the indicator's owner grade when labeling practice. At line 1024, recognize the script, card and sheet references in the health rows. Re-render Unit 10 to verify both corrections.

For the layers below: none

Checked:

- Days 40 to 43 belong to section 10.1. The kinds, school days, goals, codes, outcome ties, day 40 retrieval and day 43 assessment agree. The incoming grade 3 skills, SEL timing, grade 5 and 6 handoffs, day 44 mid-year sample and day 45 response agree with the parent layers.
- The teacher models the ask on day 40. Students rehearse asking and listening on day 41 and use the ask without the card on day 42. Both self-checks, the three objectives, six check items, exits, teacher examples, access options, scoring and private retry are present. The short-year fold preserves both rehearsals.
- With 30 students, day 42 uses five pairs × 90 seconds plus 90 seconds for moves, or 9 minutes. Day 43 uses ten pairs × 90 seconds, or 15 of 22 response minutes, with seated work in parallel. The shortened check allows 18 response minutes, including the 15 for stations. After-class marking takes 60 minutes at 2 minutes per student.
- Checked the fictional cases, paper phones, immediate adult help, private disclosure route, bilingual home task and day 41 family contact. The core unit runs with units 13 and 14 omitted. The separate dated health expert read is still due.
- Checked the named NHES indicators and HECAT outcomes. The grade-band module entries support asking, offering support and seeking help for injury. The cited sources support the worry signs, calming choices, immediate emergency call and information the caller gives. [CDC mental and emotional health module](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_meh.pdf), [CDC safety module](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_s.pdf), [AAP on stress signs](https://www.healthychildren.org/English/healthy-living/emotional-wellness/Pages/Helping-Children-Handle-Stress.aspx), [AAP on calming and listening](https://www.healthychildren.org/English/healthy-living/emotional-wellness/Building-Resilience/Pages/why-kids-act-out-tips-to-help-your-child-cope-with-stress.aspx), [National 911 Program](https://www.911.gov/calling-911/).
- Before and after the edits, the checker printed `PASS docs/courses/health-grades-3-to-5/s10.md`. It printed no Unit 10 section-file finding.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, item 4 now credits an immediate call while alerting the adult, alongside getting the adult to call.
2. Field 5, 20-minute check now gives each student an independent listening prompt on the same case card, revealed after the ask. The original station count and scoring still fit.

unitplan.py check: 0 failures on s10.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-3-to-5:10": {"docs/courses/health-grades-3-to-5/s10.md": "7c461a44815d2450"}} -->
