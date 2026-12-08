STATUS: FAIL

# Delta read, social-studies-grade-2 unit 6, round 1, 2026-12-08

Material: /tmp/ss-sec/g2ctx-u6.md.
- Section (a), waiting for a delta read: u06-1/cards-culture-chart.md (context s06-X72, X72b) and u06-3/packet-assessment.md (context s06-E16 to E19).
- Section (b): seven pages changed in the fix round.

Every page was read whole, with its items' rows in data/plans/social-studies-grade-2/items.csv. Reach checks also opened u06-1/cards-exits-72-75.md, u06-1/blank-interview-sheet.md and u06-3/d079.md.

## u06-1/cards-culture-chart.md (section a)

Change: the art card now reads "art: pictures, poems and made things".
Items checked: s06-X72, X72b. Reach: s06-P72-1, plus E11 to E13 (the chart stays up on day 80).
Verdict: PASS. Neither the day 72 token item (stew, tile, song) nor the holiday item is cued or contradicted. The weaving answers on day 80 still fit "made things". Note: "poems" was added for the old Memory M (Antin's poem), which is now gone. It is harmless, but no longer needed.

## u06-1/d075.md

Change: every child now asks a topic question (topics shared out) and a follow-up. At Record and reflect, each writes the follow-up on the interview sheet.
Items checked: s06-X75, X75b, X75c, P75-1, P75-2. Reach: s06-E5 and E6 on day 80.
Verdict: PASS.
- The interview sheet has a "My follow-up question" line (blank-interview-sheet.md:23).
- The day 80 E6 ("the follow-up question the child wrote") now has a record for every child.
- With topics shared out, all four topics are still covered. X75's error B wrong needs a topic repeated and another left out, so it is not triggered by design.
- The day 75 exit card text (cards-exits-72-75.md:35) still matches.

## u06-1/key-exits-72-75.md

Change: the X74b stem now reads "Mr. Quill said he came for a job".
Items checked: s06-X72 to X75c.
Verdict: PASS. The key matches items.csv row s06-X74b and the spoken line at cards-exits-72-75.md:31.

## u06-2/key-exits-76-78.md

Change: X78's card 1 and card 2 wrongs are now error L (they were "no letter").
Items checked: s06-X76 to X78c.
Verdict: PASS. Day 79's Return and repair (d079.md:24) sends errors G, K, L and M to the repair card, so the new label has a route.

## u06-3/packet-assessment.md (section a), with u06-3/key-assessment.md and u06-3/d080.md

Changes:
- Memory M is now Mrs. L.'s memories, replacing Mary Antin.
- Photograph P is now Marion Post Wolcott's Berlin, New Hampshire photograph, with a new caption and a description.
- The key's notes and E8 to E15 are rewritten to match.
- d080's credit is updated.

Items checked: s06-E1 to E20 (context E16 to E19), on items.csv rows 734 to 753. The key text matches the rows.
Verdict: FAIL.
- Fault 1 reaches s06-E10 and s06-E8, plus E9 in part. It does not reach the context items E16 to E19.
  - Where: packet-assessment.md:20. The caption for children, "Children of mill workers carry groceries home", is read aloud (d080.md:23).
  - Problem: E10's key gives "what was in the sack" as a thing P cannot tell (key-assessment.md:58, items.csv row s06-E10). E8's sample question is "What was in the sack in P?" (key-assessment.md:50). The spoken caption answers both, so a child who says "groceries" is right by the caption. A teacher marking by the key would score that child as wrong on E10.
  - Suggested change: drop "or what was in the sack" from the E10 answer, and use a different E8 example, such as "Where were the children going in P?". Or change the caption to "Children of mill workers carry a sack home in a New Hampshire mill town, about 1940". Either way, keep items.csv, the key and the packet in step.
- Context items E16 to E19: none is cued or contradicted by the new M or P. E16's answer list (work, a store) and E17 to E19 rest on no line of the changed cards.
- Note, not a fault: items.csv row s06-E8 still keeps "Who took P, and when?" as its passing sample. P now prints its photographer and date, so that question is answered on the card. Consider changing the sample to the key's new examples.

## Settle

Pages in section (a): cards-culture-chart.md, nothing reopened; packet-assessment.md, nothing reopened, because Fault 1 reaches no listed context item.
