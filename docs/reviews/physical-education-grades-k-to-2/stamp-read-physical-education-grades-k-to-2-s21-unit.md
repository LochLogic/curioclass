STATUS: FAIL
Line: unit physical-education-grades-k-to-2 21

Unit 21 was a starter with the correct seven-day list but no runnable dance progression, assessment or response. I read the stored plan and its generated facts against the frame, scope and sequence, day rows, standards, progression and PE guidance. Eight firm findings were fixed in the plan. Two claims supplied by the shared facts renderer still contradict the frame and progression, so the unit remains short of a contributor pass. Locations below refer to the file as found unless marked as generated.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s21.md:68 | FIRM | Safe participation | Field 8 leaves the teacher without a safe arrangement for 30, an indoor route, an object-handling alternative or an injury role. | Use spaced partner spots and separate lanes, inspect floor and props, switch indoors in rain and provide shade and water outdoors. Use paper for the object task, accessible travel and a permitted resting role with deferred observation. Fixed in fields 5 and 8. |
| s21.md:45 and generated s21.md:15 | FIRM | Indicator ownership | Both the check row and the generated standards block describe SHAPE.S1.2.15 as begun here and owned later. Grade 1 unit 13 owns it. | The stored row now samples an already-owned skill in a new sequence. In the shared renderer, distinguish a tilde after the owner grade from a tilde before it, including the starter assessment label. The generated field 2 error remains. |
| generated s21.md:21 | FIRM | Carried model | Field 2 says the frame names no model. Frame line 217 assigns cue-words to every later motor unit. Both grade 2 rows placed here carry it. | The stored plan names and uses cue-words. Change the shared model lookup to resolve the frame's all-later-units entry and render cue-words for unit 21. The generated denial remains. |
| s21.md:10 | FIRM | Skill progression and handoffs | There is no sequence from a teacher-watched first try to unaided partner teaching, or placement of the baseline and later handoffs. | Add the day 219 baseline, changes of setting, day 222 withdrawal, day 223 closure and day 224 independent performance. Identify the grade 1 and dance-course seams, the unscored year-end carry and the grade 3 destinations. Fixed in fields 2 and 3. |
| s21.md:35 | FIRM | Retrieval | Both prompts and both responses to a miss are blank, including unit 20's only scheduled response. | Open 219 with the missed tactic, then retrieve dance moves and elements. Retrieve movement words on 220. Give a prompt, demonstration and retry for each. Fixed in field 4. |
| s21.md:45 | FIRM | End-of-unit assessment | Neither code has an item. There is no way to observe the common baseline cue or distinguish what a child understands in each movement setting. | Give an unaided dance task and a moving-sentence task covering travel, staying in place and scarf handling. Assign both to 21.1 and give each its look-fors, meeting and missing examples, and access options. Fixed in field 5. |
| s21.md:50 | FIRM | Daily evidence | No goal-map row or exit exists for any teaching day, including the closure watch required on 223. | Add five production exits with new movement cases, their practice shapes and contrasting examples of observable performance. Fixed in field 5. |
| s21.md:56 | FIRM | Marking and response | The empty error register and response allocation leave the six visits unbudgeted and day 225 without a way to act on each child's mark. | Link five errors to repairs, time the individual turns, carry encouragement from practice, and give all response time to 225 with a new-sequence retry and a one-child path. Fixed in fields 6 and 7. |
| s21.md:76 | FIRM | Cultural sources and use | The starter names two traditions without source lines, rights instructions or a way to teach the skills pending the sensitivity read. | Cite the dance federation teaching sheet and the American Folk Song Collection record, distinguish class additions, reserve names for use after the community-source check and provide original practice alternatives. Fixed in field 10. |
| s21.md:72 | FIRM | Family access | The bilingual active-break note required by the PE approach is missing in both languages. | Give the same short, adaptable home dance invitation in English and Spanish. Fixed in field 9. |
| s21.md:1 | SOFT | Title | “Unit 21: Unit 21” gives the teacher no topic. | Use the frame's title, “Dance sequences.” Fixed in the heading. |

Counts: 10 FIRM, 1 SOFT.

For the layer above: In frame.md:250, clarify the day 224 knowledge prompt by changing “one movement and one scarf movement” to “one traveling move, one in-place move and one scarf movement.” The same frame row's full outcome, the scope and days.csv already specify all three. The two blocking corrections are to the shared facts renderer, not to the progression or the day rows.

For the layers below: none.

Checked:

- The seven printed rows match days.csv word for word. Section 21.1, days 219 to 225, weeks 24 to 26, skills, codes, kinds, retrieval on 219 and 220, check on 224 and response on 225 agree. The short path retains 222. The year-end window on 226 and 227 carries this record unscored.
- Checked the two placed progression rows, the named one-hop handoffs, the grade 1 dance-ideas retrieval, all three named indicator descriptions and the cross-course division of work. Read the PE standard, approach, lens and shared unit fields. The course has no DEFAULTS.md.
- Checked each exit and both assessment items for a fresh performance, goal coverage, look-fors and sample answers. Checked the cultural source descriptions, partner formation, invented name, source-use conditions, access and no-contact paths. The specialist sensitivity read is still pending.
- Day 224 takes 3 + 4 + 18 + 5 = 30 minutes. Each of six visits allows five individual turns at 28 seconds each, leaving 40 seconds for directions and changeover. Day 225 has its own 30 minutes. These are planning allowances.
- Before edits, unitplan.py named s21.md at rendered lines 24, 25, 26, 27, 30 and 31 for writer placeholders (line 31 summarized 17 more), at 107 for the missing Spanish note, and in a separate exit-kind failure for the missing goal map. After edits it printed only “PASS docs/courses/physical-education-grades-k-to-2/s21.md” for this unit. It named no unit 21 section file.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked:

1. Fields 5 and 8 give space, weather, equipment and access arrangements.
2. Fields 2 and 3 lay out the motor-skill progression, cue withdrawal, closure and handoffs.
3. Field 4 supplies both retrieval prompts and repairs.
4. Field 5 supplies the two independently observable end tasks.
5. Field 5 maps all five teaching-day exits to their practice.
6. Fields 6 and 7 link marks to timed individual checks and next-day repairs.
7. Field 10 sources the dances and sets the conditions for using the names and materials.
8. Field 9 gives the home activity in English and Spanish.

The stored ownership label was also corrected and the carried model named. A fresh plan_facts.py render still gives the wrong owner timing at line 13 and denies the carried model at line 19. Those two findings remain open.

unitplan.py check: 0 failures on s21.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:21": {"docs/courses/physical-education-grades-k-to-2/s21.md": "3ee3f27e06b60b25"}} -->
