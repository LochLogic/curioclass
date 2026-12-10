STATUS: FAIL
Line: unit health-grades-k-to-2 6

I read Unit 6 in full with its rendered facts, the frame, scope and sequence, four day records, linked progression rows, named standards and health planning guidance. As found, two scoring keys gave the teacher conflicting directions. Both are fixed. Four conflicts involving the parent layers or generated facts remain. The written day list matches the ledger word for word.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:45 (rendered field 5), days.csv:33 | FIRM | Check time | The rendered facts tell the teacher to fit the items into five minutes. The day 32 ledger reserves the last five minutes for response. The written check uses 25 minutes including collection. | Render 25 minutes for directions, items and collection, followed by 5 minutes for response. |
| scope-and-sequence.md:99, days.csv:32, s06.md:110 | FIRM | Screening requirement | The scope keeps a hearing and vision screening sentence. The ledger makes it conditional on the pre-K to 2 HECAT list. That list includes protecting sight and hearing and contains no school screening expectation. | Replace the scope sentence with “Day 31 keeps the eye and ear protection practice. The screening candidate is dropped, 0 days added.” Remove the settled candidate from the day 31 note. [CDC HECAT 2021, PHW-3](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf#page=3) |
| days.csv:31 and days.csv:32, reproduced at s06.md:123 and s06.md:124 | FIRM | Behavior outcome ids | Day 30 claims HBO3 for a germ lesson with no eye or ear work. Day 31 teaches the eye and ear protections and omits HBO3. | In the day 30 note replace HBO3 with HBO5. In the day 31 note add HBO3 alongside HBO4 and HBO5. Keep both goals. |
| s06.md:8 (rendered field 2), frame.md:220 and frame.md:248 | FIRM | Carried model | The rendered field says the frame names no model. The frame's Unit 6 row names the cough-and-wash card. Its Models carried table omits the card, although day 58 retrieves it. | Add the cough-and-wash card to the frame's Models carried table and include it in the rendered field. Show the day 30 model, day 31 withdrawal and day 58 return. |
| s06.md:61 | FIRM | Valuing key | Item 6 accepted only the germ fact. In the festival scene, waiting together in shade can also be a caring choice supported by a taught fact. Field 2 and the health approach score the relevant reason. | Specify the sunny field and single cup. Credit any workable choice justified by a relevant unit fact, with cup and shade examples. Fixed. |
| s06.md:62 | FIRM | Routine scoring | Item 7 required separate marks, then labeled a correct wash and wrong cup as one “partly.” Its example also inferred cup use from reaching. Teachers could record different judgments for the same child. | Score each routine separately from observed use. In the mixed example enter met for washing and not yet for drinking from another child's cup. Fixed. |
| s06.md:70 | SOFT | Day 29 exit | The exit samples a strength for a friend. The day goal also asks children to name strengths of their own. Day 32 does check a private personal choice. | For a wider sample, let the child privately choose a strength they could use to welcome the new player and give a reason. |
| s06.md:98 | SOFT | Supplies | The paint demonstration specifies two gloved teacher hands. The supplies list omits the gloves. | Add one pair of teacher gloves to the day 30 supplies. |

Counts: 6 FIRM, 2 SOFT.

For the layer above:

- Scope and sequence, line 99, and day 31's note: drop the screening candidate as specified above. The pre-K to 2 source supports the protection lesson.
- Day 30's outcome list should read “HECAT.PHW.HBO1, HBO5.” Day 31's should read “HECAT.PHW.HBO3, HBO4, HBO5.”
- Frame, Models carried: add “Cough-and-wash (cover, wash, dry)” with Unit 6 days 30 and 31 and Unit 12 day 58. Verify that rendered field 2 names the card.
- Shared plan-facts output, field 5: use “Day 32: 25 minutes for directions, assessment and collection, then 5 minutes for response.” The response clause in the ledger supplies only the response duration.

For the layers below: none.

Checked:

- Section 6.1 owns the four days and every check item. School days 143, 148, 153 and 158 match the calendar. The first three are Understanding days, with retrieval on days 29 to 31 and self-checks on days 30 and 31. Only day 32 is marked end. All four day-list rows matched the CSV exactly before and after edits.
- Traced all four grade 1 skills to their kindergarten prerequisites and their named grade 2 handoffs. Confirmed the routine record carries to day 39, further response on day 40, and the illness and injury item on day 55. The unit can start with kindergarten's sensitive unit left out.
- Checked the three NHES indicators, five HECAT outcomes, three objectives, modeled routine, pair rehearsal, feedback and card withdrawal. Reviewed the printed exits and assessment prompts, answer examples, error letters and access options. Day 32 requires “a facts-in-use item and a valuing item” and says “the routine record goes into the judgment for NHES.S7.2.2.” Field 2 requires a “fact-based reason” and the school record for “each child's daily routines.” The two key edits preserve those requirements.
- Checked the dated sources for the 20-second scrub, cough covering, staying home when sick, and sun and noise protection. The school tally supports the word “most” only when a majority of the class was observed. [CDC handwashing](https://www.cdc.gov/clean-hands/about/), [CDC cough hygiene](https://www.cdc.gov/hygiene/about/coughing-and-sneezing.html), [CDC sun safety](https://www.cdc.gov/skin-cancer/sun-safety/index.html), [NIDCD hearing protection](https://www.nidcd.nih.gov/health/noise-induced-hearing-loss)
- Reviewed teacher-only paint handling, cleanup, pictured sunscreen and sound, the optional unscored chart, neutral body and food language, bilingual home task and a school adult alternative. The unit retrieves only outside body names.
- Day 30 uses six 5-minute blocks. Day 32 uses 3 + 4 + 6 + 5 + 4 + 3 = 25 minutes with simultaneous individual responses, then 5 minutes to practice. Six children observed per ordinary school snack across five school days covers 30. Finishing the written scoring takes an estimated 30 × 2 = 60 minutes after class.
- The checker printed `PASS docs/courses/health-grades-k-to-2/s06.md` before and after the edits. It printed no Unit 6 section-file lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, item 6, line 61: the key now accepts a caring choice supported by any relevant unit fact.
2. Field 5, item 7, line 62: the teacher now records separate washing and cup-use results and brings the not-yet totals into day 32.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-k-to-2:6":{"docs/courses/health-grades-k-to-2/s06.md":"4035bf261e0ad0c7"}} -->
