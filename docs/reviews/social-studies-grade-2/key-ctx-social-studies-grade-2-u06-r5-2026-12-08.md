STATUS: FAIL

# Delta read, social-studies-grade-2 unit 6, round 5, 2026-12-08

Material: /tmp/ss-sec/g2ctx5-u6.md. Section (a) lists no pages waiting for a delta read, so no settle command was run. Section (b) lists one changed page. Read whole: courses/social-studies-grade-2/u06-3/key-assessment.md; also read courses/social-studies-grade-2/u06-3/packet-assessment.md to check the E15 answer against Memory M. Item rows s06-E6 and s06-E15 read in the material's diff of data/plans/social-studies-grade-2/items.csv.

## courses/social-studies-grade-2/u06-3/key-assessment.md (section b)

Changes:
1. Line 43 (s06-E6 answer, generated from the items.csv row): the bare model prompt (Could you explain that part?) now counts when the record shows it right after a teller's answer, or when the child names the part.
2. Lines 77 to 78 (s06-E15 stem and answer): the stem now asks for one thing from Canada the family had in their new home; the answer drops "or her weaving" and places the rug as woven on a visit to Canada.

Items checked: s06-E5, E6 (card note line 14, keys lines 39 to 46); s06-E9, E11 to E15 (card note line 15, keys lines 55 to 79). Card notes, item numbering and the packet's "items 11 to 15" underline instruction still fit.

E15 verdict: PASS. The new answer matches Memory M ("On a visit to Canada, I wove a long, colorful rug. It covered the floor of our parlor", packet-assessment.md:15). E13 still credits weaving as kept culture and E14 still credits mill work, so the three items stay apart.

E6 verdict: FAIL.

Fault 1, reaches s06-E6:
- key-assessment.md:46 still lists "Wrong: Could you explain that part? (error D, the model prompt with no part of the teller's words named)". The new answer at line 43 credits that same bare prompt when it sits right after a teller's answer. A teacher reading the key sees the bare prompt as both credited and error D, and could mark a child "not yet seen" for a question the answer now credits.
- Suggested change (in wrongs.csv, since this block is built by scripts/keypages.py): narrow the wrong to "Could you explain that part?, written with no teller's answer before it (error D, the model prompt not tied to anything the teller said)".
