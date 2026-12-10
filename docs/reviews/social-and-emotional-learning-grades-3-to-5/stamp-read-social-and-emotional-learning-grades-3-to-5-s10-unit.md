STATUS: PASS
Line: unit social-and-emotional-learning-grades-3-to-5 10

The cold read found an unfinished starter for grade 4's *Feelings at work*. Its 11 day rows matched the ledger, but a teacher could neither teach the eight skills nor administer the assessment from the remaining fields. The verdict as found was FAIL. The corrected plan passes the contributor read. Locations in the findings table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:84 | FIRM | Safety | The care-scene note points to “health's steps” without giving a teacher the reporting route or the counselor. The teacher-facing safety field is a prompt. | Give the teacher the disclosure response, school and home routes, role boundaries, safe reach and a seated or non-stretch option. |
| s10.md:7 | FIRM | Skill progression | The title repeats the number. The teaching groups, named steps, handoffs, cases and supplies are placeholders. The unit has no model a teacher can withdraw. | Name all three groups and their days. Build the eight grade 4 moves on the grade 3 cards, with cases, partner rehearsals, withdrawal dates, handoffs and the paper materials. |
| s10.md:36 | FIRM | Retrieval | The opening asks the teacher to write the prior-grade items. There is no prompt, key or response to a miss for any of the eight rows. | Supply three short items on 95, three on 98 including the conditional health connection, and two on 101. Model the missed earlier step. |
| s10.md:49 | FIRM | Assessment ownership | The table assigns all evidence to 10.1. Three assessed skills belong to 10.2 and two to 10.3. It gives no route for earlier work into the Check. | Assign page items 1, 2 and 4 to 10.1. Assign item 3, coaching and care to 10.2. Assign thanks and systems to 10.3. Specify the observed days and revision before scoring. |
| s10.md:46 | FIRM | Assessment content | The item cells, teacher keys, goal map and error register are blank. The summary cannot serve as a student prompt or score a response. | Write four unseen page items, a two-turn rehearsal and three earlier products, with look-fors, meeting and missing responses. Map nine teaching-day exits to their practice and supply error-specific feedback. |
| s10.md:71 | FIRM | Marking and response | Knowing the session length does not tell one teacher when to see both turns of 15 pairs, preserve each student's page time, or respond to missed steps. | Split observation 8 pairs then 7, budget page and marking minutes separately, and link the private sheet to four or fewer response groups on 105. |
| s10.md:79 | FIRM | Family note | The note is blank in both languages. Families receive neither the activity nor the eight skills grade 4 leaves out if the school omits the unit. | Give the shared cue, steps, optional invented home activity and leave-out ids in the bilingual note. |
| s10.md:5 | SOFT | Calendar label | The header's school days 77 to 102 are correct within grade 4, but the day list uses band days 237 to 262. | Label both ranges while correcting the header. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: In scope-and-sequence.md:247, add day 103 to the parenthetical list of Application days that repeat a folded rehearsal. Line 245 already assigns day 102 to fold into 101, and the general rule identifies 103 as the return. This calendar clarification does not block the unit.

For the layers below: none

Checked:

- Read s10.md in full with plan_facts.py, the unit's frame and scope entries, the shared cards, seams, course checks and all 11 days.csv rows. Compared the six displayed day-list cells on every row word for word. They match.
- Read the eight grade 4 progression rows, their grade 3 and grade 5 neighbors and the eight named standard codes. Checked the SEL standard, approach, lens and unit-plan fields. The course has no DEFAULTS.md.
- Checked withdrawal on 97, 100 and 103, the return on course check 115, the leave-out bridges, body-tool choices, reporting steps, private record disposal and both family-note languages.
- Checked each exit and end-assessment prompt against its goal and teacher examples. On 104, seven pairs take 14 minutes across an 18-minute work block. Each observed student still has 16 minutes for the 15-minute page.
- Initial unitplan.py output for s10.md reported writer markers on rendered lines 11, 34, 35, 36 and 37, with 24 more summarized at 40, a missing Spanish note at 133, and a missing Goal map. The final check printed PASS for s10.md and no u10 section lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 gives the disclosure response and safety choices. Field 10 names the scenes and body tools for sensitivity and safety review.
2. The header and fields 2, 3, 8 and 10 give the section names, teaching sequence, returns, original cases and supplies. The header now labels both school-day ranges.
3. Field 4 gives a keyed prior-grade prompt for each sub-skill and a route back into practice on a miss.
4. Field 5 assigns every code to its teaching section and identifies the evidence gathered on 100, 103 and 104.
5. Fields 5 and 6 supply the assessment, examples, daily exit map and error register. Written feedback and revision precede the score on earlier products.
6. Field 7 budgets the rehearsals, page, marking and Respond session for 30 students and gives the one-child route.
7. Field 9 supplies both family-note languages and all eight leave-out ids.

unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:10": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s10.md": "e49a4dd64fbc1083"}} -->
