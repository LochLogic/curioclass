STATUS: FAIL

# Key context delta read, social-studies-grade-2 unit 7, round 4 (2026-12-08)

Material: /tmp/ss-sec/g2ctx4-u7.md. Section (a) lists one page, d092.md. Section (b) lists the same d092.md diff plus the s07-E6 to s07-E8 rows of items.csv (path set to spoken).

Read whole: d092.md, u07-4/packet-assessment.md (the day 92 sheet), and items.csv rows s07-E1 to s07-E19 (lines 802 to 820).

## courses/social-studies-grade-2/u07-4/d092.md

Changes:
- Line 53, At home: "item 2's first three steps are marked on the sheet". The [[s07-E6]] to [[s07-E8]] tokens were dropped from the list.
- Line 79, student page side 1: the [[s07-E6]], [[s07-E7]] and [[s07-E8]] blocks were replaced by "Item 2, steps 1 to 3: mark them on your day 92 sheet, side 1."
- Line 87, student page side 2: "Page I and Postcard P are printed again here, for item 3." became "For item 3, use Page I and Postcard P on the day 92 sheet."

Items checked: the context items s07-E9 to s07-E13, plus s07-E6 to s07-E8.

Direction A:
- Line 79 matches the sheet. Side 1 prints Page I and the three cards beside steps 1 to 3 (packet-assessment.md:30 to 33). It gives nothing away, and s07-E9's "those answers" still points at those steps.
- Line 53 is a home line, not scored, and states no answer.
- The teacher's item 2 line (27) still lists s07-E6 to s07-E9, so the teacher's view is intact.

Verdict: FAIL, one fault.

1. Reaches s07-E11, s07-E12 and s07-E13. d092.md:87.
   - The new pointer sends children to "Page I and Postcard P on the day 92 sheet" without naming a side. The sheet prints Page I twice: side 1 carries the item 2 underlines and numbers, and side 2 holds the copy meant for item 3.
   - The packet says the item 3 marks must sit on their own copy and never be mixed with the item 2 underlines on side 1 (packet-assessment.md:38).
   - A child who follows line 87 and uses the side 1 Page I could put their item 3 marks beside the s07-E6 underlines: the s07-E11 maker mark, the s07-E12 heading circle and the s07-E13 underlines. Item 3's underlines (two fish facts) would then mix with item 2's underline of a fish fact, so the teacher cannot tell which underline belongs to which item.
   - Suggested change: line 87 should read "For item 3, use Page I and Postcard P on your day 92 sheet, side 2." This mirrors line 79's "side 1".

Note (no score effect): line 53's home Swap ("No sheet: write Page I and Postcard P on paper") leaves no sheet for "item 2's first three steps are marked on the sheet". This is home practice only and not scored, so it is not logged as a fault.
