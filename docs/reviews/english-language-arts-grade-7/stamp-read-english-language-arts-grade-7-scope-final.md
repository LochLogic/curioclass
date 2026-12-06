STATUS: PASS
Line: ss english-language-arts-grade-7 (trusted final read)

I read docs/courses/english-language-arts-grade-7/scope-and-sequence.md in full and all 160 rows of data/plans/english-language-arts-grade-7/days.csv (scope columns: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against the frame, the course's rows in frames.csv and course-list.csv, the 28 grade 7 rows of data/progressions/ela.csv (ela-excluded.csv has no grade 7 rows), DEFAULTS.md, the ELA lens and the CCSS file. Unit count, order, names, day spans (30/26/26/22/22/22 = 148 plus 12 course-level days = 160), the check and respond days, weeks, minutes and safety controls all agree with the frame. All 28 owned rows are taught before they are assessed, and every code in days.csv exists. The read found 7 FIRM: four places where the scope and days.csv contradicted each other or the frame, two frame or progression requirements the scope missed or got wrong, and an inventory that misstated catalogue facts, including one false place name. All seven are fixed in the scope's home. The checks are clean and the gate shows 0 new failing lines. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:5 | FIRM | scope vs days.csv | Says "all sections remain `<unit>.1`", but days.csv uses sections 1.1 to 1.7, 2.1 to 2.6 and so on | Now reads: "its `unit` column holds the section ids the unit plans set (for example 1.1 to 1.7)" |
| days.csv day 19 (scope:49, 63) | FIRM | contradicts frame and scope | Week 4 (days 16 to 20) had only one 15-minute reading block (day 17). The frame requires two a week. Scope:63's no-home arithmetic counts eight reading-block days in days 1 to 20 (excluding 15), but the CSV had seven | Day 19 note gets the standard independent reading/conference sentence, with "The common novella uses this block first, giving week 4 its second weekly block." Blocks are now 1, 2, 6, 7, 11, 12, 17 and 19, so 8 block days plus 11 other days match the scope's 435/555/515 arithmetic |
| scope-and-sequence.md:64 | FIRM | contradicts progression | The Unit 2 budget allows a 1,200-word Black Sunday story. e7-fiction-and-history says "the complete 800 to 1,000-word Dust Bowl story" | Row now reads: "5,800: ... 1,000 story (the progression's 800 to 1,000 words) ... 4,600 / 1,200" (the parts add to 5,800; the 1,200-word home share is unchanged) |
| scope:88; days.csv day 38 | FIRM | frame comparison text not carried | The frame's RL.7.9 task compares the story with the National Weather Service Dodge City Black Sunday account. Neither the scope nor days.csv named it | Day 38 note names the NWS page and its paragraph on the dust cloud's arrival as the historical account beside g7-u2-01. Scope:88 adds that day 38 uses this account |
| scope:90, 34; days.csv day 34 | FIRM | scope vs days.csv; frame retrieval not placed | Scope:90 says pronoun reference is retrieved on day 34, but day 34 has no retrieval. The frame's Unit 2 retrieval of e6-revise-edit (recast a feature sentence before phrases and clauses) appeared nowhere | Day 34 note opens with unmarked e6-revise-edit retrieval (recast one feature sentence, explain the change in emphasis). Scope:90 now names e6-revise-edit on day 34 and pronouns on day 30. Table row at 34 reads "1 and 2; 14 and 34" |
| scope-and-sequence.md:108 | FIRM | claim the source does not support | Says the calendar differs from "the frame's approximate uninterrupted 87 to 101". The frame says days 87 to 100 plus held day 120 | Now reads: "..., as the frame states." |
| scope:112, 138, 140, 154, 178, 179, 188, 196 | FIRM | wrong fact; inventory not matching its source | The inventory claims to keep the catalogue's titles, authors and statuses, but: the g7-u3-05 title says "Letter from Constantinople" when the letter was written at Adrianople (frame and catalogue); g7-u3-04 said "to confirm" (catalogue: on file); g7-u4-06 said "on file", day 95 (catalogue: omitted, and day 95 says omitted); g7-u6-01 listed NOAA and Reclamation as authors (catalogue: US Geological Survey) | Title changed to Adrianople. Mather status changed to on file, and the text-record line now says his selection is named on day 67. Roosevelt marked "omitted; none (omitted from day 95)" in the inventory, the paired-placement line and the candidate cells, and line 138 now excepts it from "every row has a day". u6-01 author changed to US Geological Survey |
| scope:222, 246 and days.csv 69, 73, 84, 110 | SOFT | UK spelling | "specialised" (also "catalogue", "plough/ploughing" in prose, and "Summarise" on day 10). The novella title "The Plough and the Wind" is a title | Left as is (not on lines being edited) |
| scope-and-sequence.md:128 | SOFT | wording | "day 139 ... assesses argument, not science", but day 139 is a teaching day | Accepted |
| scope-and-sequence.md:13 | SOFT | precision | The "last-use ... day" column gives a confirming grade 6 day, not always the last use (for example e6-argument-writing is used through grade 6 day 150). Every row is still last used in grade 6, so the retrieval rule holds | Accepted |
| scope-and-sequence.md:55 | SOFT | consistency | Argument composition days 13, 14, 17 and 20 (the literary analysis) have no "Writing allocation: argument" tag in days.csv. The scope's 12/11/9 day counts still hold | Accepted |

Counts: 7 FIRM, 4 SOFT.

For the layer above: none. (Shared catalogue note for the lead: the g7-u6-01 title in ela-texts.csv says "(2022 to 2024)"; the dams came down in 2023 and 2024 after approval in 2022. The scope keeps "2023 to 2024".)
For the layers below:
- s02 and the Unit 2 days: write the e6-revise-edit sentence recast into day 34, and keep the 1,000-word cap on the Black Sunday story.
- Unit 1 days: day 19 now carries a 15-minute reading block, so its day plan needs to fit that block.
- Day 95: the Roosevelt recording stays omitted. The Unit 4 plan should not count it as placed.

Checked:
- Unit spans, weeks and totals: 30+26+26+22+22+22 = 148, plus 6 check days and 6 respond days = 160. 160 x 50 = 8,000 minutes, 5 sessions a week for 32 weeks. Checks fall on days 57-58, 109-110 and 157-158, in weeks 12, 22 and 32.
- All 28 grade 7 progression rows are placed and assessed after teaching (for example L.7.4c is taught on day 69 and assessed on days 73 and 84; SL.7.4-6 are taught on day 82 and assessed on day 83). No `~` codes. All 76 codes exist in the CCSS file.
- All 29 assumed grade 6 rows and their retrieval days match days.csv. Each confirming grade 6 day exists in the grade 6 days.csv and names the skill.
- Period budgets add up for days 29, 30, 55, 58, 61, 83, 84, 86, 96, 109 and 158, at both 50 and 40 minutes. Unit 1 no-home budget: 11x25 + 8x20 + 120 = 555 minutes, and 36,000 words at 70 words a minute is about 515. Days 14 and 16 also run at about 70 words a minute.
- Unit reading budgets for units 3 to 6 add up (6,000, 6,000, 5,000, 7,000).
- Writing: composition days 12/11/9 = 37.5/34.4/28.1 percent of 32. Named pieces 4/3/3.
- Anchors: 12 sets, 7 informational = 58.3 percent. By individual work, 10 of 22 = 45.5 percent. 33 catalogue rows.
- Formal discussion gaps are at most 10 days. The weekly three-minute word-part slots fall one per week from week 13, and new parts are taught on days 63, 65, 88 and 139.
- Two reading blocks every week after the fix (week 22 uses day 107, as the scope says). One partner reread every week.
- Facts checked: Black Sunday was April 14, 1935. The Plow That Broke the Plains is from 1936 (Lorentz, Resettlement Administration). Jowett 1881, Kenyon 1891, Myers 1874, Pheidippides 1879, Keats 1816, Jenner 1798. Montagu wrote from Adrianople on April 1, 1717 (published 1763). The Mather and Kittredge citation matches the catalogue. Herodotus' runner went to Sparta, and Breal proposed the 1896 race. Klamath removal was approved in 2022 and carried out in 2023-2024. Smallpox eradication was in 1980.
- Science grade 7 unit 4 (days 69-96) and unit 5 (days 97-128) overlap as the scope states. Math has course checks on days 45 and 119 and science on day 67, as the scope says.
- Safety controls match the frame: no disclosure; Onesimus is credited; Tribal pages are linked, not copied; no campaigning; the score is cleared before film sound is used; the legend is taught as legend; no one plays a person being harmed; the advertisement is labeled.

Not checked: unit plans, section plans, days, items.

The read found 7 FIRM. Fixed in the scope and re-checked:
1. scope:5: section-id sentence now matches the days.csv `unit` column.
2. days.csv day 19: second weekly reading block added. Week 4 and the Unit 1 no-home arithmetic now hold.
3. scope:64: Unit 2 story capped at 1,000 words; ceiling 5,800, class share 4,600.
4. days.csv day 38 and scope:88: the frame's NWS Dodge City Black Sunday account is placed.
5. days.csv day 34, scope:90 and scope:34: e6-revise-edit retrieval placed on day 34; pronoun retrieval stated as day 30.
6. scope:108: false statement about the frame removed.
7. scope:112, 138, 140, 154, 178, 179, 188, 196: inventory and Roosevelt placement match the catalogue and days.csv. Montagu's letter is now titled Adrianople.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (before and after); frame.py check: english-language-arts-grade-7 0 failures; gate: 0 new failing lines (7 old UK-spelling lines in s01 to s06 are unchanged). Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-7": {"docs/courses/english-language-arts-grade-7/scope-and-sequence.md": "9b6bc180a7ae6241", "data/plans/english-language-arts-grade-7/days.csv": "ace6bf2030a5eedb"}} -->
