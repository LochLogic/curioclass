STATUS: PASS
Line: section math-grade-1 6.4

Read in full: the section plan docs/courses/math-grade-1/u06-4.md and every piece in courses/math-grade-1/u06-4/ that is not a day file (opener, Rin's strip, story mats, bar mat, story inventory, exits 121 to 125, story records 1 to 9b, length records, the four keys). I judged them against s06.md, the days.csv rows for days 121 to 125, and the items, wrongs, handbacks and errors rows they use. The items are copied word for word and the math, picture counts and keys are right: 16 counters with 7 crossed out, 5 then 11 flowers, 15 flowers with 5 dark, rows of 17 and 11, a row of 16, and X, Y, Z tips at 7, 10 and 8. As found, the read failed on six faults: four places where the plan contradicted data or itself, and two one-adult timing faults on day 125. All six are fixed in the plan and in one piece.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u06-4.md:83 | FIRM | content | Day 121 Together says joining 9 + 3, but items.csv s06-T121-1 (and the day) is 8 + 4 = 12. | "joining 9 + 3" changed to "joining 8 + 4". |
| docs/courses/math-grade-1/u06-4.md:84 | FIRM | content | The day 121 On your own has each child "point to where the unknown sits in worked pictures" in the story inventory. story-inventory.md is a teacher table with no pictures, and the day runs the three read-aloud shell stories instead (s06-P121-o2 to o4). The block also leaves out error G, which wrongs.csv s06-X120b routes and the day pulls (s06-P121-rG). | Rewrote the block in the day's order: the inventory opens with three shell stories, each child circles Before, Change or After, then works 7 + 7. The pull now names C, D, K or G. |
| docs/courses/math-grade-1/u06-4.md:98 | FIRM | handoff | The day 122 small group order contradicts handbacks.csv 121 to 122: the plan had the retrieval group (10 min) first, but the data says "ten minutes after the first five reserved for the previous exit". | Changed to: I or J group for five minutes, then the retrieval group for ten. |
| docs/courses/math-grade-1/u06-4.md:107,112 | FIRM | content | The day 123 Tool line says the tape diagram is practiced in On your own for 15 min, but neither the block nor the day used a bar at all. The plan contradicts itself and field 5 ("practice with feedback on days 123 to 125"). | The On your own now covers the same parts "on one bar drawn for it", and the tool minutes are 12, the length of the tray work. Day 123 changed to match. |
| docs/courses/math-grade-1/u06-4.md:141-142; exit-125.md:7 | FIRM | one-adult | Day 125 Exit ticket had six private turns at 30 + 10 s, which is 4 min, inside a 5-min exit. In that same 5 min the one adult hands out, reads two stems, collects and hands out again (0.5 + 2 + 2 + 0.5 = 5 min). The turns and the exit cannot both run. handbacks.csv 125 to 126 already says "13 to 18 in Partners". | Moved the turns to Partners: 4 min of the 7. Removed the turns line from exit-125.md teacher_note. |
| docs/courses/math-grade-1/u06-4.md:140 | FIRM | one-adult | Day 125 Length record: 8 children x 1 private minute = 8 min, the whole 8-min group block. Nothing is left to read the stems or for the group to lay and draw before the first turn, so each block runs at least 9.5 min. | Both stems are read to children 1 to 16 first. Group 1 lays and draws while the S papers are handed back (3 min). Group 2 lays and draws while group 1 is heard. Total stays 26: 1 + 3 + 8 + 8 + 6. |
| docs/courses/math-grade-1/u06-4.md:59-63 | SOFT | other | Field 4 still uses the old part names (Retrieval, Practice, Rehearse). | Say Warm-up and the On your own small group. |
| story-record-9a.md:7, story-record-9b.md:7 | SOFT | timing | Each note says "its three minutes", but S9a and S9b share one three-minute turn. | Say "S9a and S9b share one three-minute turn". |
| docs/courses/math-grade-1/u06-4.md:47-54, 111, 139 | SOFT | rule4 | Exits sit close to taught cases. E123a (□ − 7 = 9) after Together □ − 7 = 8. E125b (16, four fewer, 12) after T125-3 (12, four fewer, 8). E124b (a part of two colors) after s06-E124-model. | See the data suggestion below. |

Counts: 6 FIRM, 3 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead:
1. days.csv day 125 note: "Private links: 13 to 18 in Exit ticket." changes to "Private links: 13 to 18 in Partners." This matches handbacks.csv and the fixed plan.
2. days.csv day 123 note: "Prepare the two tile slips and the S5 pocket pictures from section 6.4 field 3." changes to "Prepare exit slips 123-1 and 123-2 and story records 4 and 5 from section 6.4 field 3." Field 3 has no tiles or pocket pictures, and the S items have no picture of the quantities.
3. days.csv day 124 note: delete "Point to a missing number box and use different icons to show a plain and a printed stamp before the exit. Keep the added pieces outside the covered start frame during joining-start practice." Nothing on day 124 has stamps, and there is no joining-start tray practice.
4. items.csv s06-T122-2 path text: "with the short row starting two cubes in" changes to "with the short row starting two cubes before the long row's start, so the long row sticks out four at the far end". As written now, the ends line up and nothing shows the puppet's 4.
5. Optional, SOFT, rule 4: T125-1 to T125-3 bars of 13 and 8 (5, 13, 8) in place of 12 and 8. Day 123 tray 13, 5, 8 in place of 15, 7, 8 (T123-1, T123-2, P123-o1 to o3).

For the layer above:
1. s06.md field 5 retained story table: S10 still says 14 and 9, five, and S11 says 8 and 13, five. items.csv s06-AS10 and AS11, and the plan's data note of 2026-12-14, say 16 and 10, six, and 7 and 11, four.
2. s06.md exit table rows 123 to 125 no longer match items.csv s06-X123a/b, X124b (fifteen flowers, five red) and X125/X125b.
3. s06.md and days.csv give "one individual minute within each eight-minute group" for L, and M on day 127. That fills each block with private minutes, so it only runs if the group lays and draws before its turns. Say so. Day 126 (section 6.5) has the same arithmetic for its groups of 8 and 6.

For the layers below: day 122 Together 2 setup, day 123 bar use and day 125 Length record timing. Each is fixed in the day (see days-6.4.md).

Checked / not checked:
- Checked: plan fields against s06.md and the days.csv rows, item copies word for word, every piece's picture counts and math, keys against items and wrongs, and handbacks.
- Not checked: a blind solve of every item (left to the key read). The gate was not run, since other agents are writing this course now.

The read found 6 FIRM. Fixed and re-checked:
1. Plan day 121 Together now says 8 + 4.
2. Plan day 121 On your own matches the day and the inventory piece, with error G added.
3. Plan day 122 small group order now matches handbacks.csv.
4. Plan day 123 now uses a bar, with tool minutes of 12.
5. Plan day 125 roster moved to Partners, and the exit-125.md note fixed.
6. Plan day 125 Length record re-timed so it fits.

daycheck.py after fixes: clean (one NOTE on d124, information only).
