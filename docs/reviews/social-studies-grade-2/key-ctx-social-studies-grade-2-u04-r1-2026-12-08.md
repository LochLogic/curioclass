STATUS: FAIL

# Delta read, social-studies-grade-2 unit 4, round 1 (2026-12-08)

Reader: a delta reader (not blind; keys read). Material: /tmp/ss-sec/g2ctx-u4.md. Every page named in (a) or (b) was read whole, with the items.csv rows of every item that prints on it (s04-X48 to s04-X57c, s04-E1 to s04-E21).

No fault reaches a context item of a page listed under (a). The faults below reach s04-E13, s04-E14, s04-E19 and s04-E20, which are not context items of any waiting page, so no --reopen applies.

## courses/social-studies-grade-2/u04-1/cards-exits-48-51.md (waiting)

- Change: Picture 2 (line 16) now says dashed lines run between the countries and the picture prints a key with a dashed line labeled border and a shade labeled one country.
- Items checked: s04-X48, X48b, X48c, X48d, X49, X49b, X50, X50b, X50c, X51, X51b, X51c.
- Direction A: the map key says the same as before (border, one country), so nothing new is given away for X48b or X48d; X48d's key (points to the dashed line in the key) still fits. X48c and the day 49 to 51 cards are untouched.
- Verdict: PASS. Note, not scored: line 10 says "The key is on the teacher's sheet only and is never printed on a child's card" (the answer key), and line 16 now says "Picture 2 prints a key" (the map key). A production reader could take line 10 to forbid the map key. If you want to make it clearer, change line 10 to "The answer key".

## courses/social-studies-grade-2/u04-2/blank-response-page.md (waiting)

- Change: line 51, "15. Made the cap" became "15. Wove the cap".
- Items checked: s04-E1 to E8, E10 to E12, E15 to E18, E21.
- Direction A/B: the line now matches the E18 stem ("write who wove the cap"). It gives away nothing the card does not already say. Numbering 1 to 16 and line 58 (arrows on the Trade Stories B map, claim on the student page) agree with the packet and d056.
- Verdict: PASS.

## courses/social-studies-grade-2/u04-2/cards-exits-52-57.md (waiting)

- Change: line 22, the day 53 spoken ask became "Say one reason a buyer in the United States might choose a basket made in Vietnam."
- Items checked: s04-X52 to X52d, X53 to X53d, X54, X54b, X55 to X55c, X57 to X57c.
- Direction A/B: the line now matches the X53c stem. Nothing else on the page changes.
- Verdict: PASS.

## courses/social-studies-grade-2/u04-2/packet-assessment.md (waiting; no base found, whole page read)

- Changes (from (b)): line 26 adds the named Trade Stories B card, which holds item 4's arrows; line 98 (E18) "made" became "wove"; line 101 (item 6) now has each child write alone or say it quietly to the teacher or scribe.
- Items checked: s04-E1 to E21.
- Direction A: the card text (line 25, "A cap woven by a workshop in Peru") was already there, and E18 and E17 are meant to be read from it. Line 26 states no answer. No context item (E3, E4, E5, E6, E8, E10, E11, E17, E21) is changed or given away.
- Direction B: faults F2 and F3 below.
- Verdict: FAIL (F2, F3; neither reaches a context item).

## Pages in (b) only

- u04-1/blank-four-row-chart.md:23, day 52 became day 54. This agrees with E9 ("day 54 revised chart"), packet:65 and d056:6. PASS.
- u04-1/key-exits-48-51.md:62, the X51b answer now adds "or unknown". This matches items.csv. PASS.
- u04-2/key-assessment.md: E2, E7, E12, E15, E16, E18 and E20 match items.csv. Line 15 adds the note that E13/E14 are scored from the named card. PASS, except F1.
- u04-2/d056.md: Item 4, Item 5, Item 6, Collect and At home lines changed, and the E13/E14 sketch boxes were removed from the student page. The student page now holds the frame and [[s04-E9]]. See F1 and F3.

## Faults

- F1 (s04-E13, s04-E14). packet-assessment.md:26 says the teacher writes each child's name on their Trade Stories B card, and d056.md:39 assumes the card "carries their name". No step says when the names are written: d056.md:17 (Before class) leaves it out. Unnamed cards cannot be matched to a child, so E13/E14 cannot be scored. Suggested change for d056.md:17: add "Write each child's name on their own Trade Stories B card."
- F2 (s04-E13, s04-E14, s04-E19, s04-E20). packet-assessment.md:10 ("Each child answers on their own response page") and :34 ("every child marks or writes the answer on their own response page") contradict :26 (arrows only on the named card) and :101 (frame on the student page, or said). A teacher following :34 may send children to draw the arrows on the response page. Suggested change for :34: "... on their own response page, or for item 4's arrows on their named Trade Stories B card, or for item 6 on the student page."
- F3 (s04-E19, s04-E20). packet-assessment.md:101 and d056.md:47 let a child say the frame quietly "to the teacher", but nothing says who writes it down. Marking is done after class from the written work (d056.md:51), so a spoken answer can go unrecorded and be marked not yet seen. Suggested change for both lines: add "; the teacher or scribe writes the child's words on the student page."

## Settle

The job's settle command names unit 5 (`ctx settle social-studies-grade-2 5 ...`), but this job's unit slot is 4. I did not run it, so the four waiting pages are not yet settled. Intended outcome for each: no --reopen.
