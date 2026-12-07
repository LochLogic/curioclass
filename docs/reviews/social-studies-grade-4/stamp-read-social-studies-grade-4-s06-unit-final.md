STATUS: PASS
Line: unit social-studies-grade-4 06 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/s06.md in full, against the frame (unit 6 row, seams, models, check 3, cross-subject leans), the scope and sequence (unit 6 section, mid-unit and end-of-unit lines), days.csv rows 107 to 132 including check_min, progression rows ss4-states-and-statehood, ss4-state-maps, ss4-regions-resources and ss4-national-capital with one hop to ss3-state-constitution, ss3-levels-of-government and ss5-constitution, the lens, STANDARD.md, DEFAULTS.md and the standards text for the codes named. As found, the plan left out the day 112 retrieval task that days.csv names (grade 3 ss3-state-constitution, an assumed row of ss4-states-and-statehood). Three copies of days.csv text were stale: the Day list note for day 112 and the Note lines under days 120 and 131. Day 131's four map-part prompts asked for about twelve atlas additions with key entries in 4 minutes, and F1 asked for five Pacific matches inside a 5-minute block. The days.csv note asks for "one short prompt each", and neither prompt could run in its minutes. All were fixed in the plan. Facts, dates, spans, region groupings, the inquiry arc and the sensitivity controls otherwise hold. Verdict as found: FAIL. After fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:48 | FIRM | retrieval days vs days.csv | days.csv day 112 names a retrieval task on grade 3 ss3-state-constitution; the plan's retrieval table had no day 112 row | Added a day 112 row: prompt, answer and miss handling (done) |
| s06.md:294 | FIRM | generated table stale | Day list day 112 note was missing the retrieval clause that days.csv now carries | Note cell replaced from days.csv (done) |
| s06.md:58, 77 | FIRM | agreement with days.csv | Note (days.csv) lines for days 120 and 131 were missing the current trailing clause of the days.csv notes | Both replaced with the days.csv notes verbatim (done) |
| s06.md:82, 87, 89, 93, 244 | FIRM | minutes | Day 131 gives the four map-part prompts 4 minutes (days.csv "Map evidence 13" less F3d 9). They asked for 3, 3, 3 and 3 atlas additions with key entries: about 12 transfers in 240 seconds, 20 seconds each for a 9-year-old reading an atlas page. That also contradicts the note's "one short prompt each" | Each prompt now asks for two additions, with the third feature or the title placed already (F3a Albany and the Hudson; F3b scale and compass; F3c soil and processing; F3e park and historic site). Line 244 states the arithmetic: 8 additions, about 30 seconds each (done) |
| s06.md:92 | FIRM | minutes | F1 asked for all five Pacific territories to be matched, inside "Locate and date 5" that also holds 13 placements, five timeline cards, a span and F2c and F2d: about 6.5 minutes of work in 5 | F1 matches two Pacific names (Guam, American Samoa). The full set stays on M1 day 120 (done). The remaining fit is tight: see SOFT 1 |
| s06.md:83, 244 | SOFT | minutes | Even after the trim, "Locate and date 5" holds 15 placements, five cards, a span and two short written answers (F2c, F2d): about 5.5 minutes estimated | See "For the layer above" |
| s06.md:244 | SOFT | minutes | Day 120 M5c gets 2 minutes to tell four dated layer types apart and identify two settlements on an unseen map | Give M5c 3 minutes from orientation or the locate block when days.csv is next revised |
| s06.md:236, 268, 282 | SOFT | sources | The frame names the Navajo Nation's own account of the Long Walk for this unit; the plan still records it as not reached, so day 117 rests on Mescalero Apache pages and the museum history | Reach the Navajo Nation's account before day 117 is written |
| s06.md:83 | SOFT | item | MA.4.T4a.3 gets three prompts on 131 (F2, F2c, F2d) where the note says one short prompt per first-half code; the parts file holds three parts, so the conflict sits in the data | See "For the layer above" |

Counts: 5 FIRM, 4 SOFT.

For the layer above: days.csv day 131 check_min: change "Orient 2; Locate and date 5; ...; Collect and reflect 5" to "Orient 2; Locate, date and statehood 7; Map evidence 13; Inquiry and claim 9; Economics 3; Capital 3; Collect and reflect 3". This lets F1, F2, F2c and F2d run unhurried. Also reconcile the day 131 note's "one short prompt each" with parts.csv, which gives MA.4.T4a.3 three parts (timeline, institutions, limits): either say "one short prompt per part" or drop F2d from 131, since M3 asks it on day 120.
For the layers below: items and the section plans u06-1 to u06-7 should take up the trimmed F1 (two Pacific matches) and the F3a, F3b, F3c and F3e prompts (two additions each, the rest placed already). The section plan for 6.2 should carry the day 112 retrieval as written here. days.csv school_day is blank for every row.

Checked:
- Day span 107 to 132, seven sections, kinds (11, 2, 10, 2, 1), goals and codes per day, the mid-unit (120) and end-of-unit (131) days and their codes, all against days.csv (Day list compared by script).
- Retrieval rows 107, 108, 112, 119, 121, 124, 126, 130 against the days.csv notes and the progression's assumes list.
- Minutes: day 117 (40), 119 (40), 120 (35 + 5), 131 (35 + 5), 132 (40), and day 131 item load as above.
- Facts: ratification and admission dates, the spans (109, 125, 69, 83 years), the five-region counts (9, 14, 12, 4, 11 = 50), capitals and their positions, territories and delegate voting limits, Tama and Antigo state soils, the Anza 1774, Dominguez and Escalante 1776, Mescalero 1863 to 1865 and Navajo 1864 to 1868 dates, the 1872 Yellowstone act section 2, Executive Order 14172. Web: the NPS Middle Passage page lists Belinda Sutton only as a heading (adequate for the study list).
- The compelling question has more than one defensible answer; F4 asks for a qualified claim from two makers.
- Sensitivity: day 117 note, no role play, territories' and D.C.'s vote stated as a fact of law.
- No em dashes; unitplan.py check.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:48, day 112 retrieval row added (ss3-state-constitution).
2. s06.md:294, Day list day 112 note from days.csv.
3. s06.md:58 and 77, Note lines for days 120 and 131 from days.csv.
4. s06.md:82, 87, 89, 93 and 244: the four day 131 part prompts cut to two additions each, with the arithmetic stated.
5. s06.md:92, F1 Pacific matching cut to two names.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-4:6": {"docs/courses/social-studies-grade-4/s06.md": "6578184f16efbb85"}} -->
