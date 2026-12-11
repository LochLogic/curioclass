STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 8

I read Unit 8 with its rendered facts, the grade 6 frame and scope, all 26 day rows, the relevant progression links, the five named standards entries and the ELD planning guidance. The day list matched the ledger exactly. The cold read found five hard faults. Four were repairable in the unit plan. The remaining fault is in the ledger itself. Its day 155 and 156 rows omit skills or codes that the individual talk task assesses on those dates.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:156, days.csv:157 and s08.md:62 | FIRM | Assessment record | Half the class explains a method and argues a verdict on each date. Day 155 lists only interpretive codes. Day 156 lists only the argument skill and its expressive code. The scope says to list the expressive id when students speak or write (scope-and-sequence.md:18). The verbatim day list inherits the omissions. | Both oral look-fors now have their codes in item T. Complete the ledger cells listed under “For the layer above,” then refresh the day list from those rows. |
| s08.md:51 | FIRM | Mid-unit scoring | M tells the teacher to listen for six groups of seven. A student can explain a correct, reproducible unit-rate method without ever forming six groups. | Credit any explained method that preserves the ratio. The key now gives both scaling and a unit-rate solution. |
| s08.md:15 | FIRM | Language form | The day 152 instruction assigns “represents” the job of naming a quantity. In “b represents badges per bundle,” the verb links the symbol to what it stands for. | Ask students to show that link and identify how “because” introduces a reason when revising their own card. |
| s08.md:100 | FIRM | Statistical-question key | “How many minutes do our clubs spend setting up?” can ask for one collective duration. The key accepts a classification that depends on separate observations from the clubs. | Ask how many minutes **each club** spends setting up and have the student explain the classification. |
| s08.md:101 | FIRM | Reused exit case | Day 145's retrieval on line 41 already models what to do when a lunch count is missing. Its meeting answer about requesting a second slip also passes the day's exit. | Use a school mural survey with a tie. The independent response still needs a conditional action and its purpose. |
| s08.md:15 | SOFT | Day 149 supports | The common worked page and three entry points were specified, but the teacher had to infer which critique supports to put on that page. | On the line already being repaired, give two sentence starters on a fold-over strip and have levels 5 and 6 use the shared model with the strip folded back. |
| s08.md:11 | SOFT | Unit-rate language | “Divide both counts” leaves the choice of denominator to the teacher. | For hooks per ring, say to divide both entries by the ring count, giving 2.5 hooks per ring. |
| s08.md:106 | SOFT | Audience change | The day 151 prompt gives only an equation. Its example assumes the absent reader needs an explanation about lengths. | Supply the missing context in the prompt, such as eight equal pieces cut from a 72-meter ribbon. |

Counts: 5 FIRM, 3 SOFT.

For the layer above: In data/plans/english-language-development-grades-6-to-8/days.csv, append `~WIDA.ELD-MA.6-8.Explain.Expressive` and `~WIDA.ELD-MA.6-8.Argue.Expressive` to day 155's codes. On day 156 append `g6-ma-explain` to skills and `~WIDA.ELD-MA.6-8.Explain.Expressive` to codes. Preserve the existing entries, assessment dates and half-class rotation. Once the parent rows change, refresh and recheck the verbatim day list.

For the layers below: none.

Late leans: none of the late or overlap entries in the course pack falls in Unit 8.

Checked:

- All 26 rows matched the printed day list word for word. Section 8.1 owns all items. The counts are 7 Understanding, 5 Fluency, 10 Application, 3 Check and 1 Respond. All 22 teaching days have goal-map rows.
- The grade 5 math handoffs, Unit 3 survey-plan language, Unit 7 claim chart, grade 7 returns and math host windows agree with the frame and scope. Day 133 retrieves three earlier rows. Day 145 retrieves SI Explain. The year-end check samples Units 4 to 7 and passes Unit 8's record on unscored.
- Read all ten unit fields, the teaching-day prompts and paired samples, and the assessment keys. Checked the ratio and equation arithmetic, the worked solution's first invalid step, the oral and written look-fors, and the samples at all three entry points. The teacher can distinguish a bare numerical answer from an explained method.
- Traced the model, role circle, joint work, individual writing and audience change. Checked support withdrawal on days 137 and 154, home-language rehearsal, accommodations, bilingual family note and the use of invented school situations. The host page and its rights line remain marked as a source to check.
- Day 146 fits 45 minutes: 5 to prepare, 30 one-minute turns, 5 for changes and marks, 5 to collect. Day 155 fits 10 + 30 + 3 + 2 = 45. On day 156 the other 15 two-minute turns fit inside the 35-minute writing block, with 5 minutes on either side. Day 157 fits 5 + 4 × 8 + 8 = 45. Marking after class is 30 minutes for the interpretive sheets and 60 for the writing.
- The course checker reported `PASS docs/courses/english-language-development-grades-6-to-8/s08.md` before and after the edits. It printed no Unit 8 section-file lines. Assessment freshness was compared within the unit plan only.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, line 51. The mid-unit key accepts an explained unit rate or another valid ratio method. Both example methods give 42 crescents.
2. Field 2, line 15. The day 152 activity now teaches what “represents” does in the student's sentence.
3. Field 5, line 100. The day 144 question now calls for a duration from each club, so anticipated variation supports its key.
4. Field 5, line 101. The day 145 exit now elicits an independent if-then plan for a fresh survey problem.

Item T now names both expressive codes on both dates. The parent-ledger finding remains open.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:english-language-development-grades-6-to-8:8": {"docs/courses/english-language-development-grades-6-to-8/s08.md": "92564ddca14576a9"}} -->
