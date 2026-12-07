STATUS: PASS
Line: frame world-history-i (trusted final read)

I read docs/courses/world-history-i/frame.md in full and checked it against the layers above. Those are the course's rows in frames.csv and course-list.csv (`grade:9`) and all 37 grade 9 rows of data/progressions/social-studies.csv. The excluded file holds nothing at grade 9. One-hop checks covered every `assumes` and `hands_on` row the frame names, the grade 4, 6, 7 and 8 frames it cites for "met in" claims, and every MA.WHI, C3 and CCSS literacy code it names. Context came from the social studies lens, DEFAULTS.md and the AGENTS.md rules. As found, the frame is sound in its arithmetic, placement, seams, handoffs, standards and hard-history controls. It had 2 FIRM faults. The models table gave branches-of-government the wrong source grade and row, so it contradicted the progression. Unit 6's reason for its placement called the Crusade accounts "the year's first multi-account set", which contradicts unit 3's two accounts of Mansa Musa and course-level check 1's two unseen sources. I fixed both in the frame. I also found 9 SOFT items.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/world-history-i/frame.md:101 | FIRM | contradicts layer above | The models table says branches-of-government was "Introduced in grade 4 (ss4-national-capital)". In the progression, ss3-state-constitution (grade 3) has it as model_out with no model_in, and ss4-national-capital takes it as model_in. The grade 3, 4 and 5 frames and US History I's frame also say grade 3. | "Introduced in grade 3 (ss3-state-constitution)" (done) |
| docs/courses/world-history-i/frame.md:126 | FIRM | frame contradicts itself | Unit 6's reason for its placement says "the Crusade accounts are the year's first multi-account set". Unit 3 already reads two accounts of Mansa Musa's pilgrimage (and travelers' accounts), and course-level check 1 (week 10) uses two unseen sources. | "the year's first set of accounts from several sides of one conflict" (done) |
| docs/courses/world-history-i/frame.md:3, 123, 124 | SOFT | US spelling | UK spellings: "catalogue", "travellers" (twice), "neighbouring", "labour". | catalog, travelers, neighboring, labor |
| docs/courses/world-history-i/frame.md:10 | SOFT | precision | The base text line says ETSU chapters 1 to 5 serve "units 7 to 10 ... and the 1450 to 1700 parts of unit 8". This is redundant (unit 8 is already in 7 to 10), and "1450" sits badly with a book that starts in 1500 and with unit 8's own line ("the 1500 to 1700 part"). | "can serve parts of units 7 to 10 (...), including the 1500 to 1700 part of unit 8" |
| docs/courses/world-history-i/frame.md:17 | SOFT | wording | "the paper path keeps every product off a device" overstates the paper path. Line 16 keeps a device route for the unit 1 map, and the paper path only means that no product needs a device. Not claiming WHST.9-10.6 is still right. | "WHST.9-10.6 is not claimed: no product needs a device (paper path)." |
| docs/courses/world-history-i/frame.md:123 | SOFT | precision | "an option met in week 19 or later cannot be chosen for a task due in week 10" covers only the unit 7 options. The unit 4 options (weeks 10 to 13) also come after the task. | "an option met in unit 4 (weeks 10 to 13) or unit 7 (weeks 19 to 22) cannot be chosen for a task due in week 10" |
| docs/courses/world-history-i/frame.md:124 | SOFT | precision | Unit 4's title says "1000 to 1500" but it teaches Classic Maya cities (about 250 to 900). MA.WHI.T3 carries the same label, so this is not a fault. | Add "(Classic Maya from about 250)" to the title, or name the earlier start in the overlap note at line 117 |
| docs/courses/world-history-i/frame.md:125 | SOFT | precision | Unit 5's reason for its placement says it "must come before unit 7" partly because "the Scientific Revolution needs" its astronomy. The Scientific Revolution is in unit 9. | "...before unit 7 (the Renaissance) and unit 9 (the Scientific Revolution, which needs...)" |
| docs/courses/world-history-i/frame.md:128 | SOFT | duplicate | MA.WHI.T5.3 is listed twice in unit 8's Owned standards, once per sharing row. | List it once, e.g. "MA.WHI.T5.3 (shared by wh1-colonial-americas and wh1-atlantic-slave-trade)" |
| docs/courses/world-history-i/frame.md:129 | SOFT | loose claim | Unit 9 says "the joint-stock company and the map of 1600s empires" are what World History II imperialism and US History I westward expansion build on. Only wh1-empires-1600s is in those rows' `assumes`; wh1-dutch-trade has no `hands_on`. | "the map of 1600s empires is what..." |
| docs/courses/world-history-i/frame.md:203 | SOFT | incomplete table | "Leans from the other subjects onto this course" leaves out rows that lean on wh1 rows: eld g9-ss-explain (wh1-geography-shapes-contact, wh1-scientific-revolution), eld g9-ss-argue (wh1-sources-and-interpretations, wh1-historical-argument), library g9-lateral-method (wh1-sources-of-the-past), library g9-fair-sides (wh1-sources-and-interpretations), spanish l4-conn-making (wh1-geography-shapes-contact) and science ess-relative-dating (grade 12, wh1-graphic-displays). | Add those rows, with each one's unit and weeks |

Counts: 2 FIRM, 9 SOFT.

For the layer above: none

For the layers below:
- none found. The scope and sequence, unit plans and days were not opened.

Checked:
- frames.csv: 10 units, 160 days, 50 minutes, 5 a week, 32 weeks, year. All match.
- Unit days 15+15+16+14+11+15+16+16+12+18 = 148. Checks (2+1)+(3+1)+(3+2) = 12. 148 + 12 = 160. 148/37 = 4.0 days a row. No unit is over 25 days, so no mid-unit assessment is required.
- Day ranges: U1 1-15, U2 16-30, U3 31-46, C1 47-49, U4 50-63, U5 64-74, U6 75-89, C2 90-93, U7 94-109, U8 110-125, U9 126-137, U10 138-155, C3 156-160.
- Every week label matches these day ranges: units 1 to 10, checks 1 to 3, the week 16 and week 31 due weeks.
- Every day reference falls in range: readiness checks on days 15, 30, 49 (check 1's respond day), 63, 74 and 109; day 52 in unit 4; days 8, 132 and 133 in the rows' notes.
- All 37 grade 9 rows are placed in exactly one unit. Each unit's Owned standards equal the union of its rows' standards. Every MA.WHI code in the standards file is owned. No other grade's row is claimed.
- No grade 9 row `assumes` another grade 9 row. Order dependencies named in notes hold: forms-of-power (U3) comes before european-kingdoms (U4) and philosophies-of-government (U10); italian-city-states comes before renaissance; mediterranean-encounters comes before black-death.
- Every earlier-grade `assumes` (25 row/target pairs) appears in the Seams table, with handoff kinds matching the rows.
- Every `hands_on` target exists and assumes back on the named wh1 row. Nothing in Economics assumes a wh1 row.
- All C3, MA.WHI and CCSS codes named exist and fit their content. No `~` partial codes are involved.
- MA.WHI.T1.5a-c, T2.5a-c, T3.2a-l, T4.1a-b, T6.2a-d and T6.3a-b are used as the standard words them. MA.WHI.T3.6 does name the 8th to early 10th century.
- The literacy-code list per unit matches the rows' `lit:` leans exactly. The outgoing cross-subject leans match every row's cross_subject.
- Models table: introduced and last-carried rows were checked against model_in and model_out. Only branches-of-government was wrong (fixed). The first-use and reuse units match the rows' model_in.
- "Met in" claims match the other frames: grade 6 unit 8 (Silk Roads) and unit 9 (Axum, Swahili, Ghana); grade 7 units 4 and 9 (Silk Roads; Persian roads and Alexander); grade 4 unit 4 (the Mexica capital); grade 8 unit 1 (Locke, Montesquieu, the English Bill of Rights).
- Facts checked:
  - Mongol invasions of Japan 1274 and 1281.
  - Magna Carta 1215. Kyiv fell 1240.
  - Umayyad emirate from 756. Norman Sicily from 1061.
  - Rhineland massacres 1096. Sack of Constantinople 1204.
  - Black Death 1347 to 1351, with returns into the 1400s.
  - Constantinople fell 1453.
  - Atlantic trade: about 12.5 million embarked, about 10.7 million survived the crossing.
  - Jews expelled from Spain 1492; Moriscos expelled 1609 to 1614.
  - Pueblo Revolt 1680. Afonso I's letters.
  - Banda conquest in the 1620s; Banda Eli in the Kei Islands.
  - Glorious Revolution 1688; English Bill of Rights 1689.
  - No NML codes at grade 9; they sit at grades 11 and 12.
- Sensitivity and safety controls match the rows' teacher notes:
  - No role play or simulation (units 6 and 8).
  - The devshirme, Luther's writings against Jews, the massacres, the Banda conquest and Mexica sacrifice are named plainly.
  - Present-tense communities are drawn from their own materials.
  - Informed action is optional and goes through an adult with adult contact details.
- Each unit fits its days at 50 minutes. The tightest are unit 5 (3 rows in 11 days) and unit 10 (5 rows plus the argument and action cycle in 18 days), and both fit.
- No em dashes, "Curio Class" is not shortened, and no product names appear.
- `frame.py check`: world-history-i 0 failures, before and after the fixes.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Models table, line 101: the branches-of-government source now reads "Introduced in grade 3 (ss3-state-constitution); last carried by ss8-state-local-government (grade 8)".
2. Unit 6 reason for its placement, line 126: it now reads "The one-to-two page claim sits here because the Crusade accounts are the year's first set of accounts from several sides of one conflict, and it gives the mid-year check's short argument a taught step."

`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:world-history-i": {"docs/courses/world-history-i/frame.md": "0758b1c901879730"}} -->
