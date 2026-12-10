STATUS: FAIL
Line: unit health-grades-k-to-2 12

I read Staying well in full, including its generated facts, against the frame, scope and sequence, day records, four grade 2 progression rows and their handoffs. As found, the generated plan gave the wrong assessment time and ownership for three standards. Two prompts missed part of the intended learning, and the shorter path left assessed material behind. The dental example also exposed an unresolved condition in the day record. Three hard faults remain after the unit edits. Table locations refer to the files as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:41 (rendered field 5) | FIRM | Assessment time | The generated instruction gives all seven items the five minutes that day 61 reserves for response. The written assessment needs 22 minutes for answers alone. | Have the renderer label those five minutes as response and allocate the first 25 minutes to the assessment, including setup and collection. |
| s12.md:6 (rendered field 2) | FIRM | Standard ownership | The generated lines say NHES.S1.2.1, NHES.S1.2.3 and NHES.S7.2.2 begin here and are owned later. Grade 1 unit 6 owns all three. | Use the owner grade when rendering a tilde. Label these three as grade 1 indicators practiced again in grade 2. |
| s12.md:14 and days.csv:60 | FIRM | Conflicting directions | Scope and sequence line 137 keeps the dental sentence. Day 59 conditions it on a HECAT listing. The PreK-2 PHW knowledge table lists brushing and flossing. The plan already cites a separate source for dental visits. | Keep the scope's example and remove the HECAT condition from the day 59 note. Then synchronize the verbatim day list. |
| s12.md:59 and s12.md:64 | FIRM | Day 57 exit key | A child can earn full credit by explaining how germs spread without giving any reason being well matters to the character. | Ask what feeling well lets the puppet do after the demonstrated habit. Require that benefit for a passing answer. |
| s12.md:39 | FIRM | Decision-step retrieval | A child can name two snacks and pass the retrieval without considering what could happen with either. The grade 1 handoff includes an effect for each option. | Elicit one possible result per option before the pick. Restore this to the third spoken frame and the teacher's retry. |
| s12.md:19 and s12.md:51 | FIRM | Shorter-path teaching | With day 58 folded as the scope allows, the plan loses the explanation for item 5 and the first of its two self-checks. | Use the scope's day 57 opening for the germ route and returning card, practice why staying home helps others on day 57, move the first self-check to its close, and teach the vaccine fact on day 59. |
| s12.md:37 | SOFT | Strength prompt | The puppet prompt can elicit a familiar habit without making clear that the child chose it as a strength. | Ask which habit the child feels good at showing the puppet. |
| s12.md:53 | SOFT | Valuing scene | Items 4 and 7 both put shared objects immediately before a snack. Item 4 supplies one possible reason for item 7. The latter still allows other choices and reasons. | In a future revision use a different decision for Bea, such as choosing a habit to recommend for a class field trip, with credit for any reason grounded in a unit fact. |
| frame.md:287 | SOFT | PE timing label | “Needed by” says week 1. Unit 12 opens in week 1, but the snack lesson is in week 4 and PE first uses it in week 13. | Clarify the cell as “Health week 4 (day 60), before PE week 13.” |

Counts: 6 FIRM, 3 SOFT.

For the layer above: In the day 59 note, replace the sentence beginning “Candidate kept” with “One sentence: dentists give checkups too, as an example of a routine visit.” In frame.md line 287, clarify the week as shown in the table. The timing clarification is advisory. Two shared renderer changes also need the lead. In scripts/unit_skeleton.py, distinguish a previously owned indicator from one introduced ahead of its owner, and distinguish minutes reserved for response from minutes available for assessment. The grade 2 progression rows and day 61 already supply the correct facts. The scope's dental example has a separate source. [HECAT 2021, PHW-3](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf#page=3), [CDC, Dental Visits, 2023](https://www.cdc.gov/nchs/hus/topics/dental-visits.htm).

For the layers below: none.

Checked:

- Day 57's ledger goal is ‘Pose the question "Why does being healthy matter, and how do I make a choice that is good for my body?" and give a reason being healthy matters (energy to play and learn, feeling happy, being with friends), tied to a habit done.’ The frame's unit 12 row calls for “a reason tied to a habit done.” The day 57 note places “a strength and a daily habit from grade 1 unit 6” in retrieval.
- Day 60's ledger goal is “Teach decision step 4 with the teacher model: pick the best snack option for your body and give a reason; several answers fit.” The prerequisite row g1-fn-snack-options says “name two or three options and what could happen with each.” Step 4 is first modeled on day 60. The card is face down for the last rehearsal and put away for the exit and check.
- Day 58's ledger goal is “Teach germ habits more deeply: where germs hide, why we stay home when sick, and that vaccines help protect people.” The scope's shorter path says “Vaccines join day 59 (given at checkups); where germs hide becomes day 57's opening; the cough-and-wash retrieval moves with it.”
- All five day-list rows match the CSV word for word. Section 12.1 owns days 57 to 61 and all seven check items. The only unit assessment is day 61. Retrieval falls on days 57, 58 and 60. The mid-year check and response are on days 67 and 68. Day 83 samples the snack choice again.
- Checked the six named NHES indicators, six HECAT outcomes, four incoming and seven outgoing progression links, four daily exits, all seven check prompts, the look-fors, paired samples, error letters and response moves. The unit uses teacher marking and scores the valuing reason against a unit fact.
- The written assessment fits 30 minutes for a class working together: 2 for directions, 4 for item 1, 18 for items 2 to 7, 1 for collection and 5 for response. Scanning 30 slips at 15 seconds takes 7½ of the 18 minutes. After-class marking takes 30 × 2 = 60 minutes. Teaching days likewise total 30 minutes. The plan requires paper and pictures and permits drawing, dictation and communication-board answers.
- Checked the health unit fields, the bilingual home task and its school-adult option, fictional scenarios and food and vaccine safeguards. This is an ordinary unit with a food sensitivity flag on day 60. The cited CDC and pediatrics pages support the germ, home-when-sick and vaccine explanations. The HECAT food module covers food and energy. [CDC school guidance](https://www.cdc.gov/children-and-school-preparedness/php/interventions/everyday-actions-for-schools.html), [CDC family fact sheet](https://www.cdc.gov/children-and-school-preparedness/infection-prevention/docs/K12-Infection-Prevention-Parent-Fact-Sheet_508.pdf), [AAP vaccine explanation](https://www.healthychildren.org/English/safety-prevention/immunizations/Pages/Recommended-Immunization-Schedules.aspx), [HECAT 2021, FN-3](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf#page=3).
- The course unit-plan check printed “PASS docs/courses/health-grades-k-to-2/s12.md” before and after the edits. It printed no line naming a Unit 12 section file.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, lines 61 and 66, now asks and scores what feeling well lets the puppet do after a demonstrated habit. Repeating the habit earns no pass.
2. Fields 2 and 4, lines 17 and 39, now rehearse and retrieve a possible effect of each snack option before step 4.
3. Field 4, lines 37 and 41, now keeps the germ route, staying-home explanation, vaccine fact and both self-checks on the shorter path. The same day 57 prompt also clarifies the child's choice of a strength.

unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-k-to-2:12": {"docs/courses/health-grades-k-to-2/s12.md": "ae3b79d0da316843"}} -->
