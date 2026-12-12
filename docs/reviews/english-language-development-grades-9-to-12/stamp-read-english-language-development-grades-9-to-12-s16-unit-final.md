STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 16

I read docs/courses/english-language-development-grades-9-to-12/s16.md in full, with its data facts from plan_facts.py. I checked it against the frame's unit 16 row and the lines that name the unit (SI review list, the "If later" list, the host-crossing table rows for chem-thermal-equilibrium and chem-earth-feedbacks, the claim chart carry, seams, safety and sensitivity), the scope's unit 16 section and grade 10 checks, days.csv days 261 to 278 (and 286, 318 to 320, 418 for handoffs), and progression rows g10-sc-argue and g10-si-argue, one hop to g9-sc-argue and g11. The day list, kinds (4/3/8/2/1), codes, SI review days (265, 271), retrieval days (262, 268), help withdrawal days (5 and 6 after 265, 3 and 4 and the 1 and 2 cloze on 275), the change of audience (274), the self-check (275), the host-teacher note and the two-day end test with a respond day all match. The ferry data set's keys are correct: B is the only supported caption, Hazel ended cooler, Willow warmer, Beech level, and Cedar and Ash first match at arrival with the timing unknown. Every teacher-judged item has look-fors and seen and not-yet samples at each entry point. As found, the read had one FIRM, a timing fault on day 276. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:124 | FIRM | time | On day 276, "Rehearse the routine on yesterday's chart before writing" has no minutes. The other parts already fill the day: 9 + 36 (six triads × 6) = 45, so the rehearsal does not fit. Rehearsal on a check day also cuts against "help as withdrawn". | Deleted the sentence. Fixed. |
| s16.md:124 | SOFT | time | On day 277 the 18 students heard the day before have nothing to do during the 24 seminar minutes. | Added "on 277 those already heard read silently" (same line, fixed). |
| s16.md:23 | SOFT | home language | "Pair *equilibrio* with *equilibrium*, *fuente* with *source*" reads as two cognate pairs. Row g10-si-argue says fuente and source are not cognates, so the word card carries *source*. | "Pair the cognates *equilibrio* and *equilibrium*; *fuente* is not a cognate of *source*, so the card carries it." |
| s16.md:46 | SOFT | wording | The day 273 row sits under the header "The row and task (days.csv)", but days.csv names no retrieval on 273. | Move it to the 273 prose or relabel the column. |
| s16.md:29 | SOFT | where it sits | "Comes back" leaves out day 286, where unit 17 practices g10-sc-argue again for three minutes. | Add "Unit 17 returns the limit form for three minutes on 286." |
| s16.md (item 1) | SOFT | error letter | Choosing caption C (Pine) is a misread of the arrival reading. It is filed under A ("true detail for the wrong comparison"), which fits it loosely. | Leave it, or add a letter for a misread reading. |
| s16.md:92-108 | SOFT | goal map | Several goal verbs are past or -ing forms ("rebuilt", "tried", "writing", "written"). They pass the gate but read oddly. | Use base verbs. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: The frame (Units row 16 and the host table line for chem-earth-feedbacks) places Chemistry unit 9 on Chemistry days 113 to 130, alongside ELD day 113 (week 23). On the reference year, school_year.py has Chemistry unit 9 first taught in week 25, after the unit ends. Suggested change to days.csv day 273 (course day 273), note: add "Just in time: the teacher traces the ice and albedo feedback on the diagram before the claim is tested (no Chemistry unit 9 needed)". Lean ruling (c) for data/plans/lean-rulings.csv.
For the layers below: no section plan u16-*.md exists yet. When it is written, it carries the 263 and 266 Language Dive credits and the panel 1 to 3 print sets.

Late leans:
- g10-sc-argue on science:chem-earth-feedbacks (Chemistry unit 9, week 25): (c). s16.md line 15 already supplies the Arctic record and teaches the feedback loop just in time on 273 ("even if Chemistry comes later"). The end test uses invented ferry data and does not need the host. Not FIRM.

Checked:
- Day list, kinds, codes and assess days against days.csv. unitplan.py PASS.
- Frame row 16, the If-later line, SI review, talk routine, entry points and the withdrawal days.
- Retrieval rows (262: g10-ma-argue and g9-sc-argue; 268: g10-ma-explain) and the day 262 minutes: 3+10+4+10+13+5 = 45.
- End test keys and samples; the timing on 276 (9+36) and 277 (3+24+16+2); marking 15+30 = 45 minutes; respond 5+32+8 = 45.
- Ice and albedo feedback statement; Spanish false friend *actual*; family note in English and Spanish.
- APPROACH fields 2 to 10, newcomer, long-term learner and disability notes, the language-need line, sources and from-memory marks.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s16.md field 7: removed the unbudgeted rehearsal on 276 and said what heard students do on 277.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:16": {"docs/courses/english-language-development-grades-9-to-12/s16.md": "627f42820276da80"}} -->
