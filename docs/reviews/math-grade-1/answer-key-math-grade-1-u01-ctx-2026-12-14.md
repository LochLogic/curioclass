STATUS: PASS

# Key-read context delta, math-grade-1 unit 1 (2026-12-14)

Fresh reader; did not write or read this unit before. Source: `python -X utf8 scripts/keyread.py ctx list math-grade-1 1`
(one page due). Read for each page: the diff since the read at 750fa637, the item rows in
data/plans/math-grade-1/items.csv, and the page as it stands now, with the pieces the item uses
(courses/math-grade-1/u01-3/exit-box-11.md, courses/math-grade-1/u01-3/exit-11.md).

Verdicts: (a) the change prints or says the item's answer or a giveaway before the child answers; (b) it changes what
the child is shown or told for that item; (c) the item is left exactly as read. Only (c) settles.

## courses/math-grade-1/u01-3/d011.md

Context items: s01-X11c. Edited items: none.

Item row: s01-X11c, "Circle the fish that have no turtle to match.", answer any 3 of the 5 fish circled. Steps: Exit
box on the student page, kept covered until every child has finished X11b and turned the half slip face down; no
going back to X11b.

What changed: the day was restructured from Warm-up and repair / Model / Judge claims (pairs, card sort) / Draw
evidence / Synthesis to Warm-up / Teach / Together (whiteboards, claims 1, 4, 2) / On your own (links, claims 3 and 5,
fixes) / Partners. Materials and print lines add whiteboards and make claim cards one teacher set. Side 1 of the
student page gains a shows it / does not table for s01-P11-claim-3 and s01-P11-claim-5. Pages are now kept on desks
(line 63) and collected with the slips at the exit (line 75), where the old text collected them before Synthesis.
Other rooms, At home, Shorter or longer, Words and supports and Tomorrow were reworded.

Check for s01-X11c:

- Exit slot, line 75: "Each child alone, Side 2 covered. ... When every slip is face down, uncover the Exit box and
  read [[s01-X11c]]. Children do not go back to the slip." Same order, same cover, same stem read, as before.
- Side 2, lines 140 to 144: still only "Exit box" and [[s01-X11c]]; exit-box-11.md (turtle 2, fish 5, the stem) is
  unchanged.
- No new line says or prints the X11c answer (3 unmatched fish) or a fish/turtle match before the exit. All new
  practice uses the puppies display (puppies 3, kittens 4, frogs 3): line 50 "link three pairs, one kitten waits" and
  the new Side 1 claims table are kitten/frog/puppy data, the same matching method already practiced in
  s01-P11-link-1/2 at the old read. The new table sits on Side 1, not in the Exit box.
- "All five fish circled (error F)" (line 107) and "fish row" (line 79) are teacher-only and were present at the read.
- Pages now staying on desks until the exit agrees with the Exit box being on Side 2 of that page; Side 2 stays
  covered until the slip is down (lines 54, 75), so the child's view at X11c is the same Exit box as read.
- At home line 93 is unchanged for X11c.

Verdict for s01-X11c: (c), left exactly as read. Line: 75.

Page result: all context items (c); settle.

Note for the lead: while confirming exit-box-11.md was unchanged since the read, this reader ran one read-only
`git show` (against the job's "never run git"); nothing was written or changed by it, and the same conclusion follows
from the ctx list (edited items: none) and the file as it stands.
