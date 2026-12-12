STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 10

Read cold, in full: s10.md with its plan_facts output, against the frame (unit 10 row, seams, models carried, grade 7 mid-year check, sensitivity and the e7 lean rows), the scope's unit 10 section, readiness table and check rules, the 23 days.csv rows (days 186 to 208), the progression rows g7-la-inform and g7-si-inform with one hop (g6 and g8 inform rows), APPROACH, UNIT-PLAN, DEFAULTS, the ELD lens and the WIDA words for the three codes. Kinds (6 understanding, 5 fluency, 9 application, 2 check, 1 respond), codes, retrieval on day 187, the SI plan report on days 186 to 190 before the Dust Bowl text from day 191, the change of audience on day 190, talk about language on day 202, help withdrawn on days 190 and 205, the two-day end-of-unit assessment on a new soil text and the respond day all match. The end test fits (6 + 34 + 5 = 45 each day; 15 turns x 2 = 30 of the 34; a day 207 speaker keeps 32 minutes for the 30-minute writing). One FIRM as found: the header gave "school days 26 to 48", while the scope defines school_day as the band day and the file's own day list shows school days 186 to 208. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:3 | FIRM | mechanical field contradicts the data | "school days 26 to 48" disagrees with days.csv school_day (186 to 208) and the day list in the same file; the scope says school_day is the band day | Changed to "(23 days; grade 7 days 26 to 48, weeks 6 to 10)" ("course" dropped to stay inside the 1600-word cap) (done) |
| s10.md:5 | SOFT | host not named | Days 186 to 190 name "grade 7 science lab plans" but not the unit; science grade 7 unit 2 (days 24 to 41, the meal-heater design unit) is the one running on grade 7 days 26 to 30 | Name "science grade 7 unit 2 (days 24 to 41)" as the lab-plan host |
| s10.md:29 | SOFT | host note | "To the host teacher" is one note for two hosts (science, then ELA) | Address "To the host teachers" and give one line to each |
| s10.md:49 | SOFT | item validity | The talk cards are in reverse work order ("After drawing: Dee / sleeve / file. Ren / ..."), so item 2 is partly a decoding puzzle beyond the plan-report form | Give the notes in loose order (materials and names mixed) so the student orders and sections them, not decodes them |
| s10.md:106 | SOFT | exit key | The exit-key samples all use the museum-label alternate; on host-text days (191 to 205) the reserved Dust Bowl details are still to choose | List "reserved host details: to choose with the host passages" under Still to make |
| s10.md:135-138 | SOFT | error sources | Sources read "anticipated error" and name no home-language transfer reason; UNIT-PLAN asks for a source or "from memory" | Mark each "from memory"; add a transfer note where it holds (e.g. C: Spanish "a diferencia de" also joins uneven features, from memory) |
| s10.md:164 | SOFT | field 10 | Field 10 does not say what is from memory | Add: error forecasts and the timing estimates are from memory |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no section plan exists yet)

Late leans:
- g7-la-inform leans on ela:e7-text-organization (ELA grade 7 unit 6, week 27): (a) already applied; the frame, day 194's note and s10 field 3 map organization on the Dust Bowl text only, so the row stands without the host lesson.
- g7-si-inform leans on ela:e7-present-salient (ELA grade 7 unit 3, week 17): (a) already applied; day 186's note and s10 have the unit teach its own order-and-audience moves for the plan report.
- g7-la-inform leans on ela:e7-informative-writing (ELA grade 7 unit 2, week 10, during the unit): (d) it stands as written; the host runs alongside, and s10 field 3 says students build one cited comparison on day 195 without the longer ELA piece.

Checked:
- Day list against days.csv (unitplan.py); header kinds and counts; weeks 6 to 10.
- Codes and parts in our own words; owners (LA grade 8, SI grade 4); both modes.
- Retrieval-only field 4 on day 187 (g6-si-inform, g6-la-inform), five minutes each, a miss handled in day 188's first ten minutes.
- Help off: 5 and 6 on day 190; 3 and 4 and the 1 and 2 cloze on day 205; word bank kept for 1 and 2 through 207. These match the frame, scope and progression.
- Items 1 to 3: new invented soil text and talk cards (grep unused in docs/ and data/), taught before assessed, look-fors and two samples per entry point, error letters, accommodations, the entry-point move rule as the frame gives it, goal map for all 20 teaching days, a reserved exit for every teaching day.
- Response allocation: marking 60 minutes each day stated; day 208 4 + 32 + 9 = 45, at most four groups.
- Sensitivity: the Dust Bowl move stays in the text, no family-move question, an alternate on request, family note in English and Spanish previews it and says how to ask quietly; disclosure steps in field 10.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s10.md line 3: header "school days 26 to 48" changed to "grade 7 days 26 to 48" (and "23 course days" to "23 days" to keep the word cap).
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-6-to-8:10": {"docs/courses/english-language-development-grades-6-to-8/s10.md": "44be82a5a96564c6"}} -->
