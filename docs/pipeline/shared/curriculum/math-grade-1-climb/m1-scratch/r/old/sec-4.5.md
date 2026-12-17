STATUS: PASS
Line: section math-grade-1 4.5

Read cold: the section plan docs/courses/math-grade-1/u04-5.md in full and all 18 pieces in courses/math-grade-1/u04-5/ (opener, exchange-mat, exchange-clue-cards, checked-comparison, estimate-practice, exit-87 to exit-91, feedback-slip, packet-values, packet-relations, packet-mental, fresh-comparisons, fresh-subtraction, key-exits, key-packet), judged against s04.md, days.csv rows 87 to 92, the items, wrongs, materials, errors and handbacks rows for those days, DEFAULTS.md, UNIT-PLAN/LESSON-DAY rules and the math lens. Every picture was counted (exit-88: 72 given, 72/62/27 choices; exit-89: 56 against 55; exit-91 scatter: 49; estimate-practice: 22; trade-and-check rows 25, 32, 75, 91 and the clue 32; checked comparisons 25/23, 32/30, 75/71, 86/89, 50/44; unit-ten panel: 10 loose squares) and all agree with the keys and items.csv. Both keys copy items.csv and wrongs.csv word for word. As found, the plan had 5 FIRM faults, all of them stale or self-contradicting copies of data: three repair retries in field 4, the day 91 retrieval number, and field 2's E91 return day. The pieces had 1 FIRM, the daycheck FAIL on packet-mental's title. All are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u04-5/packet-mental.md:9 | FIRM | mechanical | daycheck/keyprep FAIL: the title "Place-value record: private tags" hides the whole page from blind key readers ("private" matches KEYHEAD). | By the time I fixed it, the concurrent data-fix job (datafix-u3u4.md step 3) had already retitled it "Place-value record: tags in your head". I kept that title and changed the three day pages that name the sheet (see the days report). What the page asks of a child is unchanged. |
| docs/courses/math-grade-1/u04-5.md:45 | FIRM | content | Field 4 row A says the next day's A retry is "32". The day 88 retry in data is s04-P88r-1, "Open one ten in 44"; the day 91 A retry is s04-P91r-2 (32). | "retry: open one ten in 44 (day 88), or three sticks and two dots, 32 (day 91)." |
| docs/courses/math-grade-1/u04-5.md:46 | FIRM | content | Field 4 row H says to retry with "2 tens and 12 ones". Data: s04-P89r-1 is 7 tens and 16 ones (86), and s04-P90r-1 is 4 tens and 14 ones beside 5 tens. 2 tens and 12 ones is also the day 88 practice case s04-P88-2. | "retry with 7 tens and 16 ones (day 89), or 4 tens and 14 ones beside 5 tens (day 90)." |
| docs/courses/math-grade-1/u04-5.md:49 | FIRM | content | Field 4 row C says to retry C with "86 and 89". Those have equal tens, so they cannot repair C (ones deciding when tens differ). The data retry is s04-P91r-1, 91 and 85. | "retry with 91 and 85." |
| docs/courses/math-grade-1/u04-5.md:128 | FIRM | content | The day 91 block's retrieval names 42. That breaks the plan's own field 3 list of practice numbers, and the data item s04-R91a is 54 (daycheck NOTE). | "a grouped drawing of 54." |
| docs/courses/math-grade-1/u04-5.md:18 | FIRM | handoff | Field 2 says "Marked work and E91 return on day 95". The plan's own day 92 block and handbacks.csv (91 to 92, Directions, 2 min) hand E91 back on day 92, with a follow-up on day 95. | "E91 is handed back on day 92 (Directions) and followed up on day 95; the marked record and Fresh traces return on day 95 with the course-level check." |
| docs/courses/math-grade-1/u04-5.md:64 and day 90 block | SOFT | content | Field 3 E90 says practice "fixes drawings that already carry labels" and the day 90 block says "label repair rounds", but all three printed round cards (75 > 71, 86 < 89, 50 > 44) are right, so nothing is ever fixed. | Optional data change, listed below. |
| courses/math-grade-1/u04-5/feedback-slip.md:7 | SOFT | other | teacher_note says "Write one short cue", but days 89 to 91 say feedback is "a ring or an arrow ..., never words" (grade 1 children cannot read a cue). | Make the note say "Draw one ring or arrow cue privately." |
| docs/courses/math-grade-1/u04-5.md:181 | SOFT | other | Field 11 lists "private number cards" to make, but no piece is one: the days whisper the numbers from key-packet.md. | Drop "private number cards" from field 11, or make the piece. |

Counts: 6 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- materials.csv: rename the material "Place-value record: private tags" (made 89, file packet-mental.md) to "Place-value record: tags in your head", to match the page title (skip this if the datafix-u3u4 job has already done it). The day and section skeletons regenerate from it.
- Optional (SOFT): make one of s04-P90-1..3 a wrong drawing or sign (for example print 86 > 89 with a key of "Fix it: 86 < 89") so that the day 90 "label repair" rounds have something to repair. Raise its version.
For the layer above: none
For the layers below: the day faults are in the days report: one-adult tray and bag counts on days 87, 88, 90, 91 and 92; no read-aloud of the practice asks on days 89, 90 and 91. All are fixed there.
Checked / not checked:
- Checked: every field of the plan against s04.md and the days.csv rows (days, kinds, goals, codes, minutes, exits, rosters, the record rotation, tools, supplies, safety, family note); the practice-number list against every practice item; every picture count; both keys against items.csv and wrongs.csv; that no child's page prints a key.
- Not checked: other sections' pieces beyond the leans_on uses (u04-1 record.md and key-practice.md, u04-2 place-mat.md were not opened); the blind key read of every item (left to the key reader).
The read found 6 FIRM. Fixed and re-checked:
1. packet-mental.md title: the concurrent data-fix job retitled it "tags in your head"; daycheck no longer FAILs.
2. u04-5.md field 4 row A: retries now match s04-P88r-1 and s04-P91r-2.
3. u04-5.md field 4 row H: retries now match s04-P89r-1 and s04-P90r-1.
4. u04-5.md field 4 row C: retry now 91 and 85 (s04-P91r-1).
5. u04-5.md day 91 retrieval: 42 changed to 54 (s04-R91a).
6. u04-5.md field 2: E91 is handed back on day 92 and followed up on day 95.
daycheck.py after fixes: clean (NOTEs only: day 93 and 95 are not yet written; the plan's "16" in the day 92 block is the minutes of the Fresh traces, not a number)
