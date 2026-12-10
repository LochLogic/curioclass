STATUS: FAIL
Line: unit health-grades-3-to-5 02

I read the whole unit 2 plan, its rendered facts, and the assigned frame, scope, day rows, progression, standards and health planning guidance. As found, it was a five-day starter with an accurate day list but no runnable instruction or assessment. Six findings were fixed in the plan. Two remain in content supplied to the unit: the required day 8 norm cites a different age group, and the generated standards note places the full wellness assessment after unit 2. Line numbers in the table refer to the plan as first read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:87 | FIRM | Survey population | The day 8 goal says “most people your age” to third graders. Both figures in its note describe grades 6 to 8. The 2025 vaping figure measures past-30-day use. The 2024 all-tobacco figure measures lifetime use. Neither measures grade 3 smoking or vaping. | Use the measured age group, products and period in the teaching text. Change the required wording in the frame, scope and day 8 row as specified below. The copied day list still carries the original claim. |
| s02.md:8 (rendered field 2, line 16) | FIRM | Generated ownership | The rendered ~NHES.S1.5.2 line says the full expectation is “owned and assessed later.” The progression assigns it to g3-phw-wellness-actions, and grade 3 day 4 already assesses an action for each part of wellness. | Field 2 now names the day 4 owner assessment and the narrower food-and-drink practice. The generated line also needs the correction below. |
| s02.md:46 | FIRM | Assessment and exits | Day 9 gives the scope goal in place of items. There is no way to elicit or score the skill, facts or valuing objective, and no exit evidence for the four teaching days. | Write unseen, separately scored prompts, with a look-for and two contrasting answers per item. Map the four teaching goals to independent exits and give each exit a key. |
| s02.md:10 | FIRM | Instruction and handoffs | The hook, objectives, teaching moves and handoffs are writer prompts. A teacher has no character case on which to model the influence check or rehearsal through which to withdraw the card. | Name the unit from the frame, model the two steps on day 5, give pairs a case on days 6 and 7, and withdraw the card for day 8. Identify where the skill came from, returns and is assessed again. |
| s02.md:35 | FIRM | Retrieval | All three five-minute openers name the prior skill but leave the prompt and the repair blank. | Give days 5, 6 and 8 a character prompt, acceptable and missed responses, and a same-day retry. Keep these as retrieval. |
| s02.md:56 | FIRM | Marking and response | No error letters are defined and no response is allocated. A teacher cannot tell what to reteach or when to return the work. | Key likely mistakes to repairs, budget the day 9 sitting and private marking, return the sheets at the start of day 10 and use its exit once for response. Preserve the day 5 response from unit 1 as well. |
| s02.md:68 | FIRM | Materials, facts and access | The required food examples, comparable labels and invented ads exist only as descriptions of materials to make. Field 10 supplies no factual support or direction for the food, substance and container reads. | Give the teacher the cases and labels, comparable serving sizes, the print or board route, dated sources and the safety and sensitivity controls. |
| s02.md:72 | FIRM | Family task | The home task required by the day 9 note is absent in both languages. | Give the day 9 fictional-sign task in English and Spanish, with an adult chosen by the child at home or school. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: (1) In frame.md lines 60 to 62 and the unit 2 row at line 309, scope-and-sequence.md lines 110 to 113, and days.csv day 8 (line 9), use “In a 2025 US survey, most middle school students said they hadn't smoked cigarettes or vaped in the past month.” Identify grades 6 to 8 in the note. The 2025 figure for any tobacco product supports this wording. Keep the 2024 lifetime result as separate teacher background if retained. The progression's g3-t-tobacco-facts row already specifies how to identify the surveyed children. [FDA 2025 results](https://www.fda.gov/tobacco-products/youth-and-tobacco/results-annual-national-youth-tobacco-survey-nyts), [CDC 2024 table 1](https://www.cdc.gov/mmwr/volumes/73/wr/mm7341a2.htm). (2) Correct the generated field 2 annotation for ~NHES.S1.5.2 to “Practiced here through food and drinks. The full expectation was assessed in unit 1 on day 4.” Derive relative timing from the owner, or omit timing when it is unknown. The progression and the day 4 row already agree.

For the layers below: none.

Checked:

- Compared all five day-list rows in order, word for word, with the CSV. Checked the grade, section, codes, skills, HECAT outcomes, assessed day, retrievals, and grade 3 course checks on days 15 and 29. Read the four owned progression rows and the stated one-hop handoffs. The optional band DEFAULTS.md is absent.
- Followed the influence check from the teacher's day 5 model through partner practice, two private self-checks, independent use and the day 9 check. Inspected the prompts, likely errors, look-fors and samples within this plan, the two languages, and the private participation and help routes.
- Checked the decision facts against the cited primary sources. Verified that 2.6% in 2025 and 12.9% in 2024 are different measures of older students. Checked the grade-band HECAT module passages, food-group examples, label line, nicotine, smoke and secondhand aerosol.
- For 30 children, teaching days allow 5 + 10 + 7 + 3 + 5 = 30 minutes, with 15 pairs able to work at once. The day 9 check uses 3 + 6 + 15 + 3 + 3 = 30 minutes. Estimated private marking is 30 × 2 = 60 minutes after class. Day 10 retains its retrieval opener.
- Initial unitplan.py check, s02.md only: rendered lines 25, 26, 27, 28 and 31 said “TODO(writer) left”; line 32 reported 17 further TODO lines; line 109 reported no Spanish family note. The unit summary was FAIL (7), plus a separate exit-kind failure for the missing goal map. Final output: PASS docs/courses/health-grades-3-to-5/s02.md. Neither run reported a u02 section-plan line.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 and U3 now contain the day 9 assessment and all four teaching-day exits, with examples, scoring criteria and access routes.
2. Fields 2 and 3 now supply the instruction, card sequence, objectives and handoffs.
3. Field 4 now supplies the three retrieval tasks and repairs.
4. Fields 6 and 7 and U6 now allocate marking and response and map errors to new attempts.
5. Fields 2, 8 and 10 and U9 now supply the print materials, facts, sources and safeguards.
6. Field 9 now supplies both versions of the fictional home or school task.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-3-to-5:2": {"docs/courses/health-grades-3-to-5/s02.md": "59f48829873d1d46"}} -->
