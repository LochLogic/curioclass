STATUS: PASS
Line: unit us-history-ii 09 (trusted final read)

Read cold: docs/courses/us-history-ii/s09.md in full, against the frame's unit 9 row and lines naming unit 9 (seams, sensitivity reads, senior calendar, ELA pairing), the scope and sequence's unit 9 section and readiness table, days.csv days 113 to 123, the progression rows us2-social-movements, ss8-protest-change, wh2-decolonization, us1-native-west and us1-reform-movements, the lens, STANDARD.md, DEFAULTS.md and MA.USII.T4.8 with T4.8a to f, D2.Civ.14 and D2.His.5. The plan agrees with the layers above on span, sections, kinds, codes, readiness (day 113, station day 115), retrieval (116, 120), assessment design (P120, W121, A122 and five survey items) and the capstone question on day 123. Its inquiry arc is honest, with opponents' own words for each option. Facts checked, including recent deaths and rulings (Huerta on October 28, 2026; Steinem; B.P.J. and Hecox on June 30, 2026; the NCD 1986 report). As found, it had two FIRM faults: the generated Day list and field 5's days.csv note were out of step with the data, and the plan wrongly said the course defaults were absent. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/us-history-ii/s09.md:56, 227-230 | FIRM | mechanical field vs data | Field 5 "Note (days.csv)" and the Day list (marked "from days.csv, do not edit") for days 120 to 123 read "are scored after day 123."; days.csv says "are scored." | Replaced "five per record, are scored after day 123. Sitting" with "five per record, are scored. Sitting" (5 places). Field 5's own line "Score these revised versions after day 123" is kept as plan prose |
| docs/courses/us-history-ii/s09.md:215 | FIRM | plan contradicts the repo | "Defaults and subject approach page are absent." DEFAULTS.md and the social studies lens both exist. Section writers would skip the course defaults (exit length, student page cap) | Now reads "Course defaults are in DEFAULTS.md; the subject lens is docs/agents/lenses/social-studies.md." The same line's "Uninspected details are from memory." became "Any detail not linked above is a source to check." (a SOFT on a line already being edited) |
| docs/courses/us-history-ii/s09.md:240 | SOFT | exit shape | Day 116's exit has two asks (compare aims; then demands, tactics and targets of two campaigns) and four exit-only readings in 8 minutes | Split it: keep one ask (the walkout and hotel demands) or move the sovereignty comparison into synthesis |
| docs/courses/us-history-ii/s09.md:244 | SOFT | exit is not a new case | Day 120's exit is labeled "invented for practice" but it describes the real 1977 Section 504 occupation, which was taught on 115 and is used in W121's sample | Use a truly invented case, or label it as the historical event and swap it for an untaught one |
| docs/courses/us-history-ii/s09.md:243, 245 | SOFT | thin exits | The exits for 119 and 121 give no actual record ("a dated record shows partial access"), so a student can answer with the rule alone | Supply a short dated invented record and a quoted objection |
| docs/courses/us-history-ii/s09.md:104-111 | SOFT | defaults | The A122 packet (statement up to 180 words, advocacy about 120, card up to 100, five strips up to 40 each, plus prompts) goes past DEFAULTS' 450-word student page | Trim the context strips or print as a separate source booklet named in the day |
| docs/courses/us-history-ii/s09.md:26 | SOFT | time | Day 116 gives 2 minutes of synthesis for every student to choose a movement for study in depth | Name where the choice is made (for example the last 5 source-comparison minutes) |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section plans should use the same prose as days.csv for the scoring line, and keep the A122 packet within the student-page limit (or name a source booklet).

Checked:
- Span 114 to 123, weeks 23 to 25, sections, kinds and codes per day, against days.csv
- Readiness on 113 (items, minutes), station on 115, retrievals on 116 and 120, against scope and progression
- Assessment parts (T4.8 and each of a to f), with revision and scoring rules as in days.csv
- Minutes for every day (survey days, 117 to 121, 122, 123), with the arithmetic summing to 50
- Compelling question, supporting questions, opponents' records per option, and the values rule notes (Roe and Dobbs, LGBTQ, Native present tense)
- Facts and dates: Title IX, the ERA, Roe and Dobbs, O'Connor, Goodridge, Obergefell, the 504 sit-in, EHA and IDEA, the ADA, Carson's 1963 testimony, the 1970 clean air amendments, EPA's December 2, 1970 founding, Itliong, the ICRA, Alcatraz and Wounded Knee, the 1975 self-determination act, and the case citations (Roe, Obergefell, Garrett, Sackett, Lechmere, Lyng)
- Web checks: Huerta's death and statement, Steinem's death, B.P.J. and Hecox, and the NCD Toward Independence page
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s09.md lines 56 and 227 to 230: the scoring sentence now matches days.csv ("are scored.").
2. s09.md line 215: the false "defaults absent" claim is replaced with pointers to DEFAULTS.md and the lens; the unsourced-from-memory sentence now reads "source to check".
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:us-history-ii:9": {"docs/courses/us-history-ii/s09.md": "bbfb7663e8025a7b"}} -->
