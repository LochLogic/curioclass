# Cold key recheck 3: Grade 2 math, unit 1 (2026-11-30)

Run: `math-grade-2-u01-20261130-4`. 11 items, all 11 solved cold. X11a with X11b, S11a with S11c, and G2 to G5 were solved and compared as sets. I had done no earlier work on this unit.

Result: 8 items have no fault found. X11b, G3 and G4 each have a scoring gap. Every answer I worked out matches its key.

## Exposure

None. Nothing I opened before reveal showed an answer. The job text named no answers.

Project files opened before reveal:

- docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv. CLAUDE.md was shown to me automatically.
- With `view`: survey-tally.md (linked to G2, G3, G4, G5), survey-bars.md (G2, G3, G4, G5), survey-calculations.md (G3, G4, G5), assessment-stories-11.md (S11a, S11c) and survey-picture.md (`none`, only looking), all in courses/math-grade-2/u01-4/. The packet had already shown the whole of the three middle ones, so I printed only their first lines from `view`.
- The other four printed pages (exit-05, exit-box-06, exit-11, exit-15) were read in the packet.
- My helper script is `_scratch/l87/tmp/math-grade-2-read-u1/fill.py`. It saved all the rows, after I had solved each item.

## Results

| Item | My answer | Result |
| --- | --- | --- |
| X5 | 43, three drawings of tens and ones, one new ten | matches |
| X6c | 6 | matches |
| X11a | How many more ridged than smooth? | matches; the "fewer" form also means the same |
| X11b | 7, or the right answer to the child's own question | answer matches; scoring gap below |
| X15 | 17, with start on the whole, lost and left on the parts | matches |
| G2 | Group A bars: 6, 3, 5, 2 | matches |
| G3 | A 11, B 0, C 8, the made-up child's graph 9 | answers match; scoring gap below |
| G4 | A 10, B 11, C 0, the made-up child's graph 9 | answers match; scoring gap below |
| G5 | A 3, B 7, C 0, the made-up child's graph 2 | matches |
| S11a | 13 | matches |
| S11c | 8 + 5 = □, □ = 13 | matches |

The G data is made up for checking keys. None of it is class results, and nobody's real work was scored.

## Faults

### X11b: the rule for a backward question covers only one pair (data)

X11b accepts the right answer to a different question, and says X11a alone scores the question. For a backward question, it gives a rule only for smooth and ridged: accept 7 or none. A child could ask a backward question about another pair, such as "How many more are bumpy than ridged?" and write 10. Read literally, the key's only right answer is none. The child would lose X11a for the question and X11b for the same backward order, while a child with the smooth and ridged question may write 7. The backward mistake is scored twice for one child and once for the other. This is a rare case.

Suggested change to the X11b answer in items.csv, then the matching line in u01-2/key-exits.md: replace "If it asks how many more are smooth than ridged, accept 7 or none." with "If it compares any two bars backward, with “more” or “fewer,” accept the difference or none. For “How many more are smooth than ridged?”, accept 7 or none."

### G3: the "leave open" rules don't match each other or the cases that are unclear (data and page)

I listed the single-source cases with a short script, using counts 0 to 4 for each mark. A right method and the compare method share an equation only when all the votes are for circles, or all are for triangles. They share three kinds of equation, shown here with 8 votes: 8 - 0 = □, 0 + □ = 8 and 8 - □ = 0, with the usual swaps. Three things go wrong:

1. **The guide is too wide.** key-survey.md leaves G3 open when only one mark has votes and the equation "uses the total with a single 0." In Group C, 8 + 0 = □ is plainly circles + triangles. The item key accepts it, and it cannot be a comparison. Taken literally, the guide leaves it open. The guide's lead-in, about equations that fit both methods, points the other way, so two teachers could score this answer differently. A child in a group like Group C could easily write it.
2. **Both are too wide about which mark.** They say "only one mark." If all 8 votes are for squares or all are for stars, the right answer is 0. 8 - 0 = □ with □ = 8 is wrong by every accepted method, but both rules leave it open. With those votes, no equation fits both methods.
3. **The item key is too narrow.** It accepts related equations but leaves only two forms open. 8 - □ = 0 is related to both the right method and the comparison, so the listed wrong method could earn credit. The guide's wide wording does cover this form.

Suggested change to the G3 answer in items.csv, copied to its line in key-survey.md: replace the sentence "If the source shows votes for only one mark, ..." with "If all the votes in the source are for circles, or all are for triangles, leave total - 0 = □, 0 + □ = total and total - □ = 0 open. Either side of = may come first, and the numbers added may swap. circles + triangles = □, such as 8 + 0 = □, still fits."

Replace the guide's first G3 bullet with the same rule and the examples 8 - 0 = □, 0 + □ = 8 and 8 - □ = 0. Section plan u01-4.md points to this guide for the cases and does not need a change for this.

### G4: the "leave open" rule misses two related equations (data and page)

When circles and another mark both have 0, 11 + 0 = □ can be the other three counts, or the total plus circles. Both rules leave that open. The key also accepts related equations. □ - 0 = 11 and □ - 11 = 0 have the same parts and whole, so they have the same two meanings. Neither rule leaves them open, so total plus circles, a listed wrong method, could earn credit in those forms. This is rare, but the key accepts related equations, so its exception must cover them too. The same script found no other kind of single-source overlap for G4.

Suggested change to the G4 answer in items.csv, its line in key-survey.md, and the guide's G4 bullet: change "leave total + 0 = □ open" to "leave total + 0 = □, □ - 0 = total and □ - total = 0 open. Either side of = may come first, and the numbers added may swap." In the guide's bullet, use 8 + 0 = □, □ - 0 = 8 and □ - 8 = 0 as examples.

## Set checks with no other fault found

- **X11a and X11b.** X11b is covered until the question is saved. A total question with 17 loses only X11a. The rules also cover no question and a question the bars can't answer. 17 for a "how many more" question still misses X11b.
- **S11a and S11c.** S11c accepts 13 or the saved S11a number, so a number slip counts only in S11a. 8 - 5 = □ misses S11c because the equation does not fit. I judged this as separate evidence, not a second score for the number. The section plan tells the teacher to ask for a square, and the page prints the □ line.
- **G2 to G5.** Each G3 to G5 equation and value must come from one source, either the tally or the child's wrong graph. Only G2 scores the graph error. The page asks for both the equation and the value. The guide says which version of the graph to use after a revision. By hand, I checked both two-source examples in the guide (8 - 1 = □ and 8 + 1 = □), and they work.
- **G5.** I reasoned through the zero, equal-count and wrong-graph cases. A fitting equation never has the same form as a sum or a backward subtraction, so "never left open" holds.
- **X5, X6c and X15.** Every scored part is printed or asked for. X5 accepts any ten ones. X6c is scored before talk or help. X15 scores a wrong total only on the answer line and does not need numbers on the tape.
- The tested words, the length and each day's goal and standard fit. Each item has one printed form. No pages were held back, so there were none to check.

## My own errors, unsolved items, limits and rules

- **My errors:** no wrong answers. Before reveal, I did not notice the G3 and G4 equations that fit two methods. I found those gaps while comparing. For X11a, I did not list the "fewer" form, which the key rightly accepts.
- **Unsolved:** none.
- **After reveal I opened or searched:** AGENTS.md; key-survey.md; parts of the exit keys and key-assessment.md; rows of items.csv (including G1, S11b, S11d, X6a and X6b) and days.csv; and matching lines in section plans u01-1 to u01-4. I also ran searches for item and page names, and for scoring words, across docs/courses, data/plans/math-grade-2, courses/math-grade-2, docs/pipeline/kit and docs/COURSE-RUN.md. They were wider than needed and included other courses, and printed some file names and one matching kit line. I checked the names under docs/courses, and no path there contains "ela-6".
- **Not checked:** the full-read checks in step 6 (reused cases, source facts and day pages), because these are named items. I did not open the unit plan s01.md, so I did not compare it with these keys. I did not print or look at the built pages. The script checked single-source overlaps, not every pair of tally and wrong graph. I did not recheck S11b, S11d, G1, X17 or any other item.
- **Rules:** the wide searches above went beyond opening a page only to settle a difference. I know of no other broken rule. I edited nothing in courses/, data/ or scripts/, and I did not run git or the gate.

## Unit-level points still open

- s01-X17's standard code waits for the owner's scope decision.
- Number reuse between checks waits for the owner's rule 4 decision.

I did not mark any item bad because its numbers are reused.

## Lead check (November 30, 2026)

I agree with all three points. The lead fixed them in the rows and on the key pages.

- **X11b:** the "difference or none" rule now covers any backward comparison, with "more" or "fewer".
- **G3:** the item is left open only when all the votes are for circles, or all are for triangles, and the equation is total - 0 = □, 0 + □ = total or total - □ = 0, with the swaps. 8 + 0 = □ still fits. The guide's bullet says the same.
- **G4:** the item is also left open for □ - 0 = total and □ - total = 0, with the swaps. The guide's bullet says the same.
- I did not make the search for shared equations again. X17's code still waits for the owner, so the unit cannot pass yet.

A different new reader must solve X11b, G3 and G4, with the items they use.
