STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 8

I read the Unit 8 plan and its rendered facts against the grade 8 frame, scope, day rows, progression and library planning requirements. The four day rows matched the ledger. The starter skeleton left the teaching cases and assessment blank. Seven of eight firm findings are fixed. The read still fails because the rendered plan tells a teacher that a standard already owned in grade 4 will first be owned after grade 8.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:17 (as-found rendered view, now line 15) | FIRM | Standard ownership | The generated field says AASL.VI.A.2 begins here and will be owned later. The Unit 8 frame row identifies it as review, and library.csv:40 assigns it to grade 4. | Render the carried code as “review, owned in grade 4 by g4-honest-use.” The unit now explains that ownership, but its prose cannot replace the generated line. |
| s08.md:39 (as found) | FIRM | Assessment | Field 5 stopped at the absence of an in-unit assessment day. It gave no way to assess either owned standard at the assigned mid-year check. | Supply the unseen comparison and reuse decision for day 45 and the revised day 43 pair chart, with each child's initialed evidence, look-fors, sample responses, section owner and daily goal map. |
| s08.md:10 (as found) | FIRM | Inquiry and handoffs | Fields 2 and 3 left no runnable search, comparison or reuse task, withdrawal schedule or explanation of what students bring forward. | Give the three-entry cases, model the reference and fair use moves, withdraw the card on day 43 and the strip before day 44, and connect the shared, credited page to named earlier and later work. |
| s08.md:35 (as found) | FIRM | Retrieval | Day 42 named the two grade 7 skills but supplied neither prompt nor repair. | After the separate unit 7 response, retrieve one image citation and one class edit credit in five minutes, with a key, a sample miss and its repair for each. |
| s08.md:51 (as found) | FIRM | Scoring and response | Fields 6 and 7 offered no diagnostic letters, feedback or way to schedule marking and response for 30 students. | Tie six errors to repair moves, give written feedback between days 43 and 44, score each student's evidence after day 45 and regroup on day 46. Budget marking and class time separately. |
| s08.md:63 (as found) | FIRM | Sources and safety | The plan called for source sets but supplied no reference slips, source or voice record for the 1906 host, or adult response to unsafe material or a disclosure. | Provide the print sets, identify the speakers, trace historical claims to the dated document, and specify the closed search, privacy, disclosure and rights controls. |
| s08.md:67 (as found) | FIRM | Family communication | Both language versions and the required swap or leave-out information were missing. | Give families the comparison and reuse steps, a home activity, the screen response and the two unclaimed ids in English and Spanish. |
| s08.md:5 (as found) | FIRM | Calendar | The header said about one meeting a week. The scope places the 18 annual meetings about every two weeks and counts school days across three grades. | Name the unit and correct the header to grade 8 days 45 to 72, band school days 365 to 392, weeks 9 to 15, about every two weeks. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: Correct the shared unit-facts renderer, scripts/unit_skeleton.py:1769. For a carried library id, look up its owning progression row and compare its grade with the unit's grade before choosing “review” or “begun here.” For Unit 8 the owner is g4-honest-use. The progression, frame, scope and days.csv already agree. Re-render and reread the line after the shared fix.

For the layers below: none.

Late leans

- g8-fair-use-basics / ela:e8-self-generated-research, (d) stands as written. Day 42 teaches the four questions on invented uses and retrieves citation from library unit 5. Days 43 and 44 can use the waterfall packet even if the English language arts project has yet to reach the relevant lesson.

Checked:

- Compared the four complete day-list rows word for word with the CSV. Checked section 8.1, kinds, per-day skills and codes, the day 42 retrieval, day 45 check, day 46 response and day 53 return.
- Read the two grade 8 rows and their grade 7 and 9 handoffs. Checked the three named AASL phrases, the grade 4 ownership, the library standard, lens, approach and unit fields. This course has no DEFAULTS.md.
- Worked the comparison and fair use cases against their references and criteria. Checked private individual evidence on the pair chart, fresh independent cases, the card and strip withdrawal, accessible response options, the audience and the after-share self-check.
- Checked 45-minute pacing for 30. Day 42 uses 5 + 5 + 12 + 3 + 8 + 6 = 39 working minutes. Day 45 needs 15 minutes per unit 8 task, 8 for unit 7 and 6 for handling materials, totaling 44. Marking takes an estimated 30 × 4 = 120 minutes after class.
- Checked the US Copyright Office's fixation, public-domain and fair use guidance and the cited pages of the June 4, 1906 House document. The source record distinguishes official observations from workers' own accounts.
- Initial unitplan.py check named s08.md rendered lines 26, 27, 28, 29, 32 and 33 for writer markers (15 more summarized), line 108 for the missing Spanish note, and field 5 for the absent goal map. Final output: PASS docs/courses/library-and-research-skills-grades-6-to-8/s08.md. No u08 section diagnostic appeared.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now gives section 8.1's assessment cases, keys, error examples, rubric and goal map.
2. Fields 2 and 3 now teach the inquiry on the host or stand-alone set and give the card withdrawal, sharing and handoffs.
3. Field 4 now supplies both day 42 retrievals and their repairs.
4. Fields 6 and 7 now give error groups, feedback, marking time and the day 46 response.
5. Fields 8 and 10 now supply the print materials, sources, voices and safety directions.
6. Field 9 now gives both family notes and the leave-out ids.
7. The header now gives the frame's title, cadence and labeled calendar spans.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL. The generated ownership line remains wrong.

<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:8": {"docs/courses/library-and-research-skills-grades-6-to-8/s08.md": "c4832114b4e26b53"}} -->
