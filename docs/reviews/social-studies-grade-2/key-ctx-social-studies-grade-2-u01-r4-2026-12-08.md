STATUS: FAIL

# Key context delta read, social-studies-grade-2 unit 1, round 4 (2026-12-08)

Material: /tmp/ss-sec/g2ctx4-u1.md. Section (a) lists no pages waiting for a delta read, so no settle was run. Section (b) lists changes to two pages (plus the s01-E9 row in items.csv); both pages were read whole, with the item rows for every item they print.

## courses/social-studies-grade-2/u01-4/d015.md

Change: line 29, "Read each table's counters once" became "Tick each child's counter clue on the record sheet (or scribe it on line 8) before the next question." Line 40, "Mark nothing in the room" became "Mark nothing else in the room."

Items checked: s01-E1 to s01-E22 (all named on the page), with stress on s01-E7 to s01-E12. Context read: blank-response-page.md, key-assessment.md, u01-1/record.md.

Direction A: no giveaway. The tick is silent teacher work and states no answer; nothing new is read aloud or handed out. The change matches the key's new card note (key-assessment.md:15).

Verdict: FAIL, two faults.

1. Reaches s01-E7. d015.md:29 (with u01-1/record.md:13). The record sheet has no place for a clue. Its End columns hold one 2, 1 or 0 per look-for, scored after class, and its E columns are daily exits. A tick put into the s01-E7 End cell during class would clash with the 2/1/0 score written there later, and line 40 now permits in-room marking ("nothing else") without saying where. Suggested change: name the spot, for example "write the clue's first word beside the child's item 7 cell" and add that to record.md, or drop the record-sheet option and always scribe the clue on line 8 of the response page.
2. Reaches s01-E7 to s01-E12 (timing). d015.md:29. The block still allows 6 minutes for lines 8 to 13, but the teacher must now read and tick every child's counter (record.md allows 32 rows) before line 9 is asked. At a few seconds each, that takes about half the block. Suggested change: raise the Map X and Map Y time (for example to 8 minutes, taking 2 minutes from Set-up or the 5-minute hearing), or have a second adult or the scribe tick the clues while the teacher reads on.

## courses/social-studies-grade-2/u01-4/key-assessment.md (and items.csv s01-E9)

Change: the card note for s01-E7 (line 15) now has the clue ticked or scribed before the next question. In s01-E9 (line 49, items.csv:52), "item 7" became "line 8 (s01-E7)" in the answer and steps.

Items checked: s01-E1 to s01-E22, keys against items.csv rows 44 to 63, 77 and 78.

Direction B: the s01-E9 block now matches the response page (line 8 is "The Mercator map is: X Y"). The s01-E7 note agrees with d015.md:29.

Verdict: FAIL, one fault.

3. Reaches s01-E12. key-assessment.md:58 (built from items.csv:55, row s01-E12). The page now mixes two numbering schemes. s01-E9 counts by response-page lines, but s01-E12 still says "If the child chose the Mercator map on item 10 ... item 10 carries that error." On the response page, line 10 is the Peters question (s01-E9), and the "which map compares sizes" choice is line 11 (s01-E10). A teacher who follows the new line-based style would check the wrong line when scoring s01-E12. Suggested change: in the s01-E12 row of items.csv, write "on line 11 (s01-E10)" and "s01-E10 carries that error", then rebuild with scripts/keypages.py.
