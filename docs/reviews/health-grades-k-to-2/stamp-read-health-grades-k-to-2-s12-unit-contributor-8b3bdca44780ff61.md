STATUS: FAIL
Line: unit health-grades-k-to-2 12

I read Staying well in full, including its generated facts, against the frame, scope and sequence, five day records, four grade 2 progression rows and their handoffs. The ordinary five-day sequence teaches the snack decision before testing it. As found, the extra short path lost the teaching for two check items, two generated directions contradicted the course, and the day 59 ledger and scope gave different instructions about dental checkups. The short path is fixed. The other three faults remain outside the editable plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:83, generated field 5 | FIRM | Check timing | The generated direction tells the teacher to fit the items into five minutes. Day 61 reserves those five minutes for response. Following both directions leaves zero minutes for seven individual answers. | Render “30 minutes total. Reserve the last five for response.” Keep the written 25-minute block for directions, items and collection. |
| s12.md:19, generated field 2 | FIRM | Indicator ownership | The rendered facts label NHES.S1.2.1, NHES.S1.2.3 and NHES.S7.2.2 as begun here and owned later. Grade 1 unit 6 already owns all three. | Label these three indicators “previously owned in grade 1 unit 6, practiced here.” Preserve the progression IDs and the day codes. |
| s12.md:41 | FIRM | Short-path teaching gap | When a school folds day 58 and then day 59, the plan sends the vaccine fact to a lesson that no longer meets. The doctor-or-nurse cases also lose their teaching time before items 3 and 6. | Use five practice minutes on day 57 for the lasting hurt, feeling very hot and telling a trusted adult. Use two modeling minutes on day 60 for the well-child visit, dental example and vaccine fact. |
| days.csv:60 and scope-and-sequence.md:137 | FIRM | Dental example | The scope settles the dental sentence. The ledger still makes it conditional on HECAT listing it. The PreK-2 PHW table names brushing and flossing. The unit correctly sources routine dental visits separately. | In the day 59 note replace the conditional sentence with “Local example kept (0 days added): dentists give checkups too.” Refresh the unit's copied day list when the ledger changes. |
| s12.md:63 | SOFT | Day 57 exit | A child can demonstrate a habit and finish the sentence with a general benefit without explaining how the two connect. | After the child shows or directs the habit, ask “How could what you just did help the puppet enjoy story hour?” |
| s12.md:65 | SOFT | Day 59 exit | The planned visit cues the decision to go. The reason still gives the teacher evidence. | Ask “Lee feels well. When might a visit with a grown-up still be useful?” Accept a routine checkup explained in the child's words. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: In the day 59 ledger note, retain the dental checkup as a local example and remove the HECAT condition. For the lead who maintains the generated facts, label the three grade 1 indicators as prior learning and reserve the last five minutes of day 61 for response. The progression and the day 61 ledger already give the correct ownership and timing.

For the layers below: none.

Checked:

- All five printed day rows matched days.csv word for word after the edit. Section 12.1 owns days 57 to 61 and all seven items. Days 57, 58 and 60 retrieve grade 1 learning. Day 61 alone carries the end assessment. The self-checks fall on days 58 and 60.
- Traced the four pictured decision steps through modeling, pair feedback, the card face down on day 60 and independent work on day 61. Checked four exit prompts and seven assessment items against the goals, cases, look-fors and paired sample answers. The valuing item scores the reason.
- Verified the grade 1 and grade 3 handoffs, grade 2 checks on days 67 and 83, remaining response on day 68 and the food-for-energy handoff to PE unit 18. Checked both shorter schedules against the scope.
- The written check takes 2 + 4 + 18 + 1 + 5 = 30 minutes. Scanning 30 slips at 15 seconds each takes 7½ of the 18 independent-work minutes. The plan budgets another 60 minutes after class to mark 30 sheets. On the extra short path the transferred teaching uses existing practice and modeling time.
- Checked all six named NHES indicators and six HECAT outcomes. Verified the food-energy and hygiene references, the dated vaccine explanation and the distinction between tooth care in HECAT and routine dental visits in the separate CDC source. [HECAT PHW, 2021](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf#page=3), [HECAT FN, 2021](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf#page=3), [CDC vaccine explanation, 2024](https://www.cdc.gov/vaccines-children/reasons/index.html), [CDC dental visits, 2023](https://www.cdc.gov/nchs/hus/topics/dental-visits.htm).
- Checked the ordinary bilingual day 57 home task, the school-adult option, fictional health cases and food pictures, the prohibition on food rankings and family vaccine questions, and the school's disclosure procedure. The course folder has no DEFAULTS.md.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 4, s12.md:43, now places day 59's teaching on days 57 and 60 when both intervening lessons are folded. Items 3 and 6 retain their teaching before day 61, and day 60 keeps its card-free rehearsal.

unitplan.py check: 0 failures on s12.md. The checker printed `PASS docs/courses/health-grades-k-to-2/s12.md` and no unit 12 section-file line. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-k-to-2:12": {"docs/courses/health-grades-k-to-2/s12.md": "8b3bdca44780ff61"}} -->
