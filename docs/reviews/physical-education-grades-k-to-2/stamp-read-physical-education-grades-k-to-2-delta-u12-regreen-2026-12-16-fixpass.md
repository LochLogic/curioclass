STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:12
RIPPLE: none

The change switches the day 134 and 135 marking words to the DEFAULTS.md scale (shown, shown with help, not yet seen), rewrites the day 134 marking-time plan (motor watch in six fives, then knowledge items in half-class rounds with held signs and covered drawings), and adds an unscored muscle check to day 126's practice shape. The switched sentences keep their meaning and grammar and match DEFAULTS.md, frame.md line 68, scope-and-sequence.md line 51 and days.csv row 134. The day 134 minutes add up, and the heart content is correct. No FIRM. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s12.md:87 | SOFT | "shown with help (partial or prompted)" followed by "Note incomplete actions separately" reads as a double rule for partial work. | Say "Also note which part was incomplete." |
| s12.md:87 | SOFT | Items 4 and 5 are scanned as held signs across a half-class at once, so a child could copy a neighbor's sign. | Face children toward the teacher in a spaced line, or have them sign behind a folder. |
| s12.md:41 vs 87 | SOFT | Line 41 says "take quiet individual answers", but line 87 now uses simultaneous half-class rounds. These are compatible, but a teacher reading line 41 alone expects one-by-one talk. | Change line 41 to "take private answers (signs or covered drawings, field 7)". |
| s12.md:60 | SOFT | "Check each child ... at first feedback" does not say how 30 children are checked in the day 126 practice. | Add "as one held sign scanned across the class". |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 134 minutes: 2+2+3+18+2+2+1 = 30. Motor watch: 6 x (5 x 16 s + 20 s) = 600 s = 10 min. Knowledge: 2 half-classes x 4 rounds x (5 + 45 + 10 s) = 8 min. 10 + 8 = 18. Clarifications 2 x 45 s = 90 s fit in the 2-minute water slot.
- Day 135 minutes: 2+3+18+3+4 = 30. "Model for not yet seen, cue shown with help and vary distance for shown" is grammatical and keeps the old meaning.
- The scale matches DEFAULTS.md line 11, frame.md:68 and scope-and-sequence.md:51 (the middle mark covers partial or prompted). The day 134 table row matches days.csv row 134 word for word (codes, kind Check, school day 268).
- Facts: the heart is a muscle that squeezes, and regular activity strengthens the heart and bones. Item 4 ("What is the heart made of?") stays unaided on day 134, and day 126 now teaches it without scoring, so the item is taught before it is assessed.
Fixed and re-checked: none. unitplan.py check: PASS (s12.md, no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:12": {"docs/courses/physical-education-grades-k-to-2/s12.md": "ec616f33626779a9"}} -->
<!-- read-kind delta -->
