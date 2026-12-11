STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 18

I read *Starting over* in full, both as stored and with its facts rendered, against the grade 5 frame and scope, the 21 day records, the two progression rows and their grade 4 and 6 neighbors, the three named standards entries and the ELD planning guidance. The file was a starter: its day list was accurate, but its teaching and assessment fields were prompts to the writer. Six hard faults were repaired in the unit plan. Two conflicts remain in facts supplied to the plan, so it is not ready for the trusted final read. Locations below refer to the file as found unless labeled otherwise.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:81, 86 | FIRM | Safety and access | The host concerns a father's death, loss of a home and a move for farm work. The family had no note in either language, usable alternate or route to request it. | Supply the new-school passage in field 8 and both notices in field 9. Use invented scenes, offer private support after a disclosure, welcome home-language planning and keep the language target accessible. Fixed. |
| s18.md:45, 54, 57 | FIRM | Assessment | Five code/day cells contained placeholders. There was no new text, task, scoring evidence or way to distinguish entry points. | Supply the two-scene story and project log, two literary responses on 339, one recount per child across the two days, and a reflective scene on 340. Give each item a look-for and a meeting and nonmeeting sample at each entry point. Fixed. |
| s18.md:47, 55 and rendered field 2 | FIRM | Standard ownership | The plan said the SI Narrate id was owned on this unit's unmarked days. Its grade 5 progression row is marked carried, and frame.md:265 names grade 4 unit 12 as owner. | Correct the handwritten item labels and sample the across-days recount. The facts renderer still inserts the ownership claim in field 2. Its display needs the rule below. Open. |
| s18.md:97 and days.csv:326 | FIRM | Routine schedule | The verbatim day 325 note calls this the third teaching day of the year's routine. The frame and scope-and-sequence.md:12 put the third day on 323. Both cannot be the third. | Model the routine on 321 to 323 and teach the selective recount on 325. Move the ordinal in the day ledger as specified below. The copied note still conflicts. Open. |
| s18.md:73 | FIRM | Feasibility | The plan named 30-minute periods but allocated no time for individual speaking, simultaneous class work, marking or response. | Hear 15 children each day during independent work. Fifteen 75-second slots take 18 minutes 45 seconds. Day 339 provides 19 minutes and day 340 provides 22. Reserve day 341 for response and budget marking separately. Fixed. |
| s18.md:11, 18, 59, 77 | FIRM | Teaching ladder | The starter left the form instruction, scaffold withdrawal, teaching-day exits and text materials unspecified. A teacher could not move from the first chapter join to independent work at three entry points. | Identify the host and an available alternate, model and rehearse the forms, withdraw prompts separately for LA and SI, map all 18 teaching days to distinct exits and practice, and supply exit cases with keys. Mark the host edition and chapter pair as a source to check. Fixed. |
| s18.md:22, 36 | FIRM | Handoff and retrieval | The unit named retrieval on 322 but supplied neither a prompt nor a response for either grade 4 skill. | Connect units 12, 18 and 25 and the mid-year check, then use a scene-detail prompt and a separate group recount within the same 10 minutes. Model the form missed and retry. Fixed. |
| s18.md:65, 73 | FIRM | Error diagnosis | The empty register gave the teacher no evidence for the “not yet” groups and no repair to try. | Tie the four error letters to contrasting responses, possible reasons and specific repairs. Group by form and entry point, retry on new content and keep a one-child path. Fixed. |
| s18.md:7 | SOFT | Section length | The 21-day section left its suggested teaching break blank. | Add a suggested break after 331 for the lead. Keep section 18.1 as the sole recorded owner. Fixed in the header. |

Counts: 8 FIRM, 1 SOFT.

For the layer above:

- In the unit fact display, render `WIDA.ELD-SI.4-12.Narrate` for Unit 18 as “Carried from grade 4 unit 12. Grade 5 samples a selective recount across days.” Use the carried status of `g5-si-narrate` in eld.csv:60 for the standard. Grade 5 still owns its grade-specific skill row. After the local edits, `plan_facts.py` still emits “owned and assessed in this unit on its unmarked days” in field 2.
- In days.csv, move the “Day 3 of teaching the year's routine” note from day 325 to day 323. Make the day 325 note “Practice the year's routine on a recount across days.” Preserve both days' goals, skills and codes. Refresh the unit's verbatim list from the corrected ledger.

For the layers below: none.

Late leans:

- `g5-si-narrate` to `ela:e5-presenting`, week 24: (d) stands as written. ELD teaches the reporting turns at the start of the unit and models selection on 325. The later ELA presentation can draw on that practice.
- `g5-la-narrate` to `ela:e5-narrative`, week 5: (d) stands as written. The two courses share the novel. Before the ELA writing lesson, ELD maps the join on 322, teaches the time clause on 323 and composes a scene together on 326.

Checked:

- All 21 printed rows matched the day number, school day, kind, goal, codes and note in days.csv word for word. Checked the skill, retrieval and assessment columns separately. Section 18.1 owns all items. Teaching runs 321 to 338, checks 339 to 340, response 341.
- Checked the three standards ids, ownership, both modes, the story-map handoffs, mid-year return on 406 to 408, later SI return on 464, entry supports, withdrawal and accommodations. The course has no DEFAULTS.md. The specific host edition, chapter pair and copying rights remain explicitly marked “source to check.” The alternate is printed in full.
- Checked the two retrieval prompts, 18 exit cases, four unique assessment items and samples against the goals. Item 3 continues on the second check day. Teacher keys are separate from student prompts. The check totals are 2 + 4 + 2 + 2 + 19 + 1 = 30 on 339 and 2 + 3 + 22 + 3 = 30 on 340. Response on 341 is 3 + 20 + 5 + 2 = 30.
- Initial unitplan.py output for the rendered s18.md reported writer markers at lines 11, 27, 28, 29 and 30, a “20 more” summary at line 33, missing Spanish at line 126, `FAIL .../s18.md (7)`, and a separate `FAIL exit-kind` for the missing goal map. Final output: `PASS docs/courses/english-language-development-grades-3-to-5/s18.md`. Neither run reported a u18 section-file line.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 to 10 now give a safe alternate, bilingual family notice and disclosure response.
2. Field 5 now contains the assessment, response keys, entry-point samples and accommodations.
3. Field 7 schedules all 30 individual turns and separates marking from the respond day.
4. Fields 2, 5, 8 and 10 give the teaching sequence, scaffold withdrawal, goal map, exit slips and materials.
5. Fields 3 and 4 now give the handoffs, retrieval prompts, timing and response to a miss.
6. Fields 6 and 7 connect diagnostic evidence to four repairs and a fresh attempt.

unitplan.py check: 0 failures on s18.md. Result after fixes: FAIL. The generated SI ownership claim and the ledger's third-day note remain.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:18": {"docs/courses/english-language-development-grades-3-to-5/s18.md": "e83dcd5f8296fbb2"}} -->
