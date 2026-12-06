STATUS: PASS
Line: ss english-language-arts-kindergarten (trusted final read)

Read cold: docs/courses/english-language-arts-kindergarten/scope-and-sequence.md in full and all 160 rows of data/plans/english-language-arts-kindergarten/days.csv (scope columns only), against frame.md, the frames.csv and course-list.csv rows, the 29 grade K rows of data/progressions/ela.csv (ela-excluded.csv has no K rows), the catalog rows in data/plans/ela-texts.csv and the written manuscripts. Unit structure, day spans, checks, calendar, minutes, source counts, row placement and safety controls hold. The read found five hard faults. The scope's course text record still described every unit 3 and unit 4 text as unwritten or as held source text, and 47 day notes said the same. The frame's added unit 1 RI.K.2 check on Bouncing Toys and its unit 3 comparison preview were not carried. On 26 assessed days the skills cell left out the row that owns the code being measured. All five are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:48, course text record rows gk-u3-01 to gk-u4-03, constituent table rows gk-u3-01/05, gk-u4-01/02, :102 | FIRM | wrong fact | Says unit 3 and 4 texts are "Not yet written", "Held source text; adapted manuscript pending", "eight on file, twelve to write"; credits Tree Texts to EL Education. ela-texts.csv and texts/ hold all 21 manuscripts with lengths (u3-01 695, u3-02 221, u3-03 130, u3-04 113, u3-05 478 as a Curio Class original, u3-06 133, u3-07 419, u4-01 550+519, u4-02 282+286, u4-03 375). | Rows rewritten to the catalog's lengths, paths and open tasks; line 48 now says all 21 rows are written; Maathai line says the account is written and the source study, source-line check and sensitivity read are pending. |
| days.csv days 80 to 157 (47 rows) | FIRM | wrong fact | Note says "Reserved text not yet on file: write/choose..." though every text read is on file. | Replaced with "The unit 3 (or 4) manuscripts and measures are on file (data/plans/ela-texts.csv). Follow the catalog's outstanding art and read tasks before use." |
| days.csv day 31; scope:56 | FIRM | frame check not carried | The frame's unit 1 "Check set adds" places an RI.K.2 check after the shared reading of Bouncing Toys (Folio B). Day 31's Read line and the scope did not name it, though days 33/34 refer to "Folio B" items. | Day 31 Read line adds gk-u1-folio-b and the frame's task. The scope's day 31 sentence names it. |
| days.csv day 108; scope unit 3 paragraph | FIRM | frame placement missing | The frame's unit 3 says to model one likeness and one difference between two familiar informational tree texts, with prompted practice before unit 4. Neither the scope nor any day placed it. | Day 108 note adds a ten-minute modeled and prompted comparison (gk-u3-03 and the Tree Texts selection), practice only. The scope's unit 3 paragraph records it. |
| days.csv days 28 to 31, 67, 68, 70, 72, 73, 75, 85, 86, 89, 91, 94, 95, 116, 117, 123, 129, 134, 148, 150, 151, 153, 156 | FIRM | internal contradiction | On assessed days, skills omit the row that owns the code being measured. Examples: days 150/151 record RL.K.9/RI.K.9 without ek-compare-two; days 148/156 record W.K.5/W.K.6 without ek-revise-publish; day 153 records SL.K.4 to 6 without ek-describe-aloud. | Appended the owning row(s) to skills on each of these rows. No other cell changed. |
| days.csv day 12 | SOFT | kind | A Fluency day whose note says "Teach L.K.5b ... explicitly" (sequence.py note) | none |
| days.csv days 67, 68, 85, 89, 91, 94, 101 | SOFT | clarity | Marked assess=observe, but neither the note nor the scope says what is observed. The detail lives in s02/s03. | none |
| days.csv days 150, 151 | SOFT | clarity | The Read line names only gk-u4-02 (day 150) or gk-u4-01 (day 151), while later sentences name both texts. | none |
| days.csv day 156 and some unassessed days (16, 38, 45, 83, 124, 135, 137) | SOFT | consistency | Day 156 skills still list ek-author-reasons and ek-compare-two although the note says there is no comparison. Some unassessed days carry a code whose row is not in skills. | none |
| scope distributed table, ek-story-elements/ek-retell row | SOFT | precision | Says day 75 "retains these", but day 75 codes RL.K.3 only (RL.K.2 closes at day 77/78) | none |
| scope (several), days.csv day notes | SOFT | style | UK "catalogue"; internal label "H1h"; stale "verify the final held selection titles" on Tree Texts days; boilerplate "onset-rime continued from cycle 5" on unit 1 days | none |

Counts: 5 FIRM, 6 SOFT.

For the layer above: The frame names "Tree Texts" among the base text's own texts to adapt. The catalog records gk-u3-05 as a Curio Class original that replaces the base text's Tree Texts image readings. This is an owner note for the frame, not a blocker.
For the layers below: s03/u03 section plan for day 108 should carry the frame's likeness/difference preview. The u01 plan for day 31 should name Bouncing Toys (gk-u1-folio-b) if it does not already. Section plans that still say "Reserved text not yet on file" for unit 3 and 4 texts should follow the catalog.

Checked:
- Units 4, in frame order and names; day spans 1-34 (34), 35-76 (42), 80-118 (39), 119-157 (39); 154 + 4 check + 2 respond = 160; 120 min, 5/week, 32 weeks match frames.csv; school_day blank (ELA daily); weeks 1-7, 7-16, 16, 16-24, 24-32, 32 correct at five days a week.
- Days 1..160 with no gaps; stretch/unit values match sections 1.1-1.7, 2.1-2.10, 3.1-3.9, 4.1-4.8 and C; kinds valid.
- All 29 K rows and their 66 codes are placed and coded; no row has assumes; no other grade's row is claimed; SL.K.1a/b and L.K.5a-d exist in the standards file; no `~` codes.
- Every assessed code is taught on an earlier day, for example RI.K.9 on days 123 to 131 before day 132, long e on day 151 before day 158/159, and RF.K.2c from day 24 before day 32.
- The mid-year and year-end code lists in the scope match days 77/78 and 158/159 exactly.
- Source counts: 30/40/35/34 topic lessons (139) plus 4/2/4/5 added (15). Foundations: 25 + 9, 35 + 7, 35 + 4 and 35 + 4 blocks (24 added; counted from day notes). source-map.csv has 344 rows: 269 keep, 53 ours, 20 cut, 2 merge.
- Cycle check days 12, 20, 26, 32, 39, 45, 52, 58, 65, 70, 75, 84, 90, 95, 100, 106, 111, 116, 123, 129, 134, 140, 145, 150 and 155 all appear in day notes.
- Arithmetic: 15 children x 5 min + 15 + 10 = 100. The 300-second ceilings add up (90+30+40+60+60+20 mid-year; 90+45+45+45+75 year-end). Also checked: 8 x 4 = 32; 30 x 45 s = 22.5 min; the day 64 15 + 30 split; the shorter route 15+8+12+5 = 40; the shorter day 65 3+5+5+7+5 = 25; nine folds give 151 meetings, 18,120 and 15,100 minutes, checks at meetings 71/72 and 149/150.
- Calendar facts match the other K days.csv files: social studies unit 1 days 3-23, unit 4 81-99, checks 73/75 and 146/148; math unit 2 days 19-44, checks 84/85 and 152/153; science unit 2 23-44, unit 4 73-98, checks 66/68 and 141/143. The ELA/math gaps of 6 and 5 days hold.
- Text lengths match the catalog and the manuscripts. Spot counts: gk-u1-01 485; gk-u2-03 1,292 (212+279+228+264+309); gk-u2-01 1,267; gk-u2-02 627; gk-u3-01-a 266. Anchor balance is 4 literary and 4 informational.
- The Maathai manuscript facts are right: Green Belt Movement 1977, Nobel Peace Prize 2004, first African woman to win it, 1940 to 2011. It gives no tree count and does not use "millions".
- Safety controls match the frame and progression rows: classroom toys only; safe-ending weather, no disaster photos, quiet alternative; temperature in words only; "a person you know"; tree photo default with an optional supervised visit after allergy checks, observe without tasting; no child accounts and no names or photos outside the class; no timer shown to a child.
- The RF.K.2d exclusion (no isolation words ending /l/, /r/ or /x/) is right.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md: course text record, constituent table, line 48 and the Maathai sentence updated to the catalog's written status, lengths and paths (Tree Texts credited as a Curio Class original).
2. days.csv: 47 notes on days 80 to 157 no longer say texts are not on file.
3. days.csv day 31 and scope unit 1: Bouncing Toys (Folio B) named as the frame's added RI.K.2 check.
4. days.csv day 108 and scope unit 3: the frame's likeness/difference preview placed as practice.
5. days.csv: owning rows appended to skills on 26 assessed days.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (the day 12 note remains); frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-kindergarten": {"docs/courses/english-language-arts-kindergarten/scope-and-sequence.md": "e30a3d9760580574", "data/plans/english-language-arts-kindergarten/days.csv": "5050a1f0345db94f"}} -->
