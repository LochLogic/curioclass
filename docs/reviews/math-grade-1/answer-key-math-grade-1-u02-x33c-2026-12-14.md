# Cold key read: math-grade-1 unit 2, item s02-X33c (2026-12-14)

Reader: Claude (cloud agent), a new cold reader. I did not write, read, review or fix any part of this unit before.

- Run: math-grade-1-u02-20261214-1
- Items: 1 (s02-X33c). Solved cold: 1. Unsolved: 0.
- Directions file: _scratch/keyread/directions-math-grade-1-u02.md (shown inside packet.md).
- Open points from the lead: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the job file /tmp/m1/key2-u2.md (outside the
project); _scratch/keyread/math-grade-1-u02-20261214-1/packet.md; its three pictures (1ec9f301d1ba85e1.png,
bec5002d1ea422b5.png, 1d599cd9f908d5df.png); answers.csv; and my own helper script
_scratch/l87/tmp/math-grade-1-read-u2/save_answers.py. No `view` was run before reveal (the item uses only the two
pages printed in the packet, d033.md Side 2 and exit-box-33.md).

After reveal I opened reveal.md, AGENTS.md, courses/math-grade-1/u02-4/d033.md (teacher page, to settle the
difference below) and courses/math-grade-1/u02-4/key-exits.md (the exit key, same reason).

## My solve

The Exit box shows a Pins row (19 pins) above a Tags row (18 tags), lined up one under another, and the label bank
Take away, Parts, Comparing. The teacher reads "eighteen plus box equals nineteen." Two different kinds of things in
matched rows, nothing leaving, no single whole split: Comparing. The box is 1, the one pin with no tag partner.
Take away and Parts do not fit (pins and tags together are 37, not 19).

## Compare with the key

Key: "Comparing. Mark the 1 unmatched pin." Wrong answer E: "Rings all 19 pins."

The label matches. The difference is the second half of the key.

## Faults

1. **Blocking. s02-X33c: the key scores a mark the child is never asked to make.**
   What is wrong: the stem is "Which label fits the pins and tags?" and the teacher words (d033.md, Exit ticket) are
   only: uncover the Exit box, read "eighteen plus box equals nineteen," the labels and the stem. Nothing asks the
   child to mark a pin, a group or a clue. The key answer still requires "Mark the 1 unmatched pin", and its error E
   (rings all 19 pins) can only appear if the child marks pins without being asked. A child who circles Comparing
   alone has fully answered what was asked but does not meet the key's answer, so the key can mark a right answer
   wrong. Compare s02-X31a and s02-X31b, where the teacher says "Children put the label's mark by its clue", and
   E33a in the same key, which only "accepts" marks by the group that leaves.
   Suggested change (pick one, the first is smaller):
   - Key (item answer, and key-exits.md E33c): "Comparing. A mark on the 1 unmatched pin is welcome but not needed."
     Keep E as a note to record only when the child's own marks show it.
   - Or ask for the mark: add to the d033.md Exit ticket, after [[s02-X33c]]: "Children circle the label and mark its
     clue in the picture." (and the same words in the piece's teacher note).
   Stage: data (the item's answer row, carried into key-exits.md), with the day page as the alternative fix.

2. **Small. s02-X33c: the teacher words give no response form or repeat.** Unlike every other exit in the unit, the
   X33c read has no "repeat on request" and no "Children ..." line saying how to answer (circle the label, point).
   Children used "circle a label" all day, so this should not stop them. Suggested change: end the Exit ticket line
   with "once; repeat on request. Children circle a label (and its clue, if fix 1 takes the second route). Collect
   both." Stage: page (d033.md).

No other faults found. The item tests the day goal (sort stories by the relationship their equations express,
1.OA.A.1); its words suit grade 1; one printed form is used; the rows line up so the one unmatched pin is clear;
reveal withheld no pages.

## My errors, what I did not check, rules

- My errors: none found in the label. I did not mark the unmatched pin as part of the answer, since nothing asked for
  it; that is the fault above, not a solve error.
- Not checked: step 6 (ledger reuse, sources, held pages) because this is a named-item recheck, not a full read;
  s02-X33a and s02-X33b, which share the slip but are scored separately; whether items.csv and key-exits.md agree
  word for word beyond what reveal.md shows.
- Rules: I read the job file with `cat` in Bash before I had read the brief's rule to open files with the Read tool
  only. It was the job file, not a project file. When I wrote my helper script, the tool reported "updated" rather
  than "created"; I could not check whether the helper folder already held files without listing it, which the brief
  forbids, so I used the given path as is.
