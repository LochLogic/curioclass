# Key read recheck: math grade 2, unit 1 (2026-12-01)

Run: math-grade-2-u01-20261201-1. Items: 4 (s01-X11b, s01-X17, s01-G3, s01-G4). Solved cold: 4 (G3 and G4 on an
invented class record, see below). Exposed: none. Unsolved: none.

Result: pass. No blocking fault.

## Exposure

None. Files I opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and
through `keyread.py view`: courses/math-grade-2/u01-4/survey-tally.md, survey-bars.md and drawing-mark-ballot.md
(each `--for s01-G3,s01-G4`) and survey-picture.md (`--for none`). I made the helper folder
_scratch/l87/tmp/math-grade-2-read-u1-r1/ but wrote nothing in it. None of these pages showed an answer.

## Cold answers and comparison

- **s01-X11b** (exit-11.md): my question "How many more ridged treads than smooth treads?", answer 12 - 5 = 7. The key says 7
  and also accepts the right answer to the child's own question. Match.
- **s01-X17** (exit-17.md): I counted 6+6+6+6+5+6+4 = 39 (seven fives and 4 more). The key says 39, with correct groups of
  fives or tens. Match. The label 40 is a fair distractor, and wrong answer G covers it.
- **s01-G3** (survey-calculations.md): no class tally is printed, and the job gave no sample data. As the lead told
  me to, I made up a plausible group tally: Circles 7, Squares 5, Triangles 6, Stars 4, total 22. This is my own
  sample for checking keys only, not class results. I wrote 7 + 6 = □, □ = 13. The key accepts circles + triangles = □
  or total - squares - stars = □, with every number taken from one source. A teacher could mark my work, and a
  difference such as 7 - 6, right or wrong against that record. Match.
- **s01-G4** (survey-calculations.md): on the same made-up tally I wrote 22 - 7 = □ (or 5 + 6 + 4 = □), □ = 15.
  The key accepts both, and also circles + □ = total. It rejects total + circles. Match.

I checked each set as a whole. X11b scores only the answer, and X11a scores the question, so nothing is scored
twice. In G3 and G4 the graph error is scored only in G2, and an answer from a faulty graph is still accepted. Each
item asks for everything full credit needs (an equation with □ and the value), and each one tests its day's goal.

## Faults (all small)

1. **s01-X11b, small, data stage.** In data/plans/math-grade-2/items.csv line 17, the samples column ends with "Asks how
   many more are ridged than smooth and writes 17." It does not say whether that earns credit, while the sample
   before it does. Wrong answer E covers it, so a teacher would most likely still mark it right. Replace with: "Asks
   how many more are ridged than smooth and writes 17, which earns no credit."
2. **s01-X11b, small, data stage.** In the same line, the answer column says "accept the difference or none". A teacher
   could read "none" as "accept nothing" when it means the child's answer "none". Replace with: "accept the
   difference, or the answer none (0)." I am not sure a teacher would misread it, so I list it as small.
3. **s01-G3 / s01-G4, small, data stage.** In items.csv lines 37 and 38, the key says "leave ... open" for zero-count
   cases. It never tells the teacher what "open" means: right, wrong, or ask the child. This comes up only when a
   category has 0 votes. Add after the first "open" on each line: "(do not mark it right or wrong; ask the child
   which votes each number stands for and score from that)." It is small because the case is rare and does not
   come up with ordinary data. It is listed because I am not sure what "open" means.
4. **s01-G3 / s01-G4, small, page stage.** courses/math-grade-2/u01-4/survey-calculations.md does not say which
   record to use (the group tally or the child's bar graph). The key accepts either, so no score changes. Add the
   line "Use our survey tally or your bar graph." under the title.
5. **s01-X17, small, page stage.** "Bookplates" may be a new word in grade 2, and ▱ does not look like a book label.
   This does not affect the count.

## Not checked, and rules

- I did not open the day 11, 17 or 18 teacher directions, the key pages or wrongs.csv beyond what reveal.md showed.
  I did not check sources or the ledger (this is a recheck, not a full read).
- I found G3 and G4 using an invented class record, as the job told me to. The brief's own rule is to leave items
  with no class data unsolved. I followed the job, and I say so here.
- I broke no other rule. I ran no git, and no record, settle or accept, and I edited no course, data or plan file.
