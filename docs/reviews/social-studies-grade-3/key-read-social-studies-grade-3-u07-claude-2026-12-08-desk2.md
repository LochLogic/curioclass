# Key read: social-studies-grade-3, unit 7, items s07-Q4c and s07-R4c (desk 2)

Reader: Claude (cloud), 2026-12-08. A partial key read of two named items. I did not write, read, review or fix any
part of this unit before this job.

- Run: social-studies-grade-3-u07-20261208-7
- Items: 2 (s07-Q4c, s07-R4c)
- Solved cold: 1 (s07-Q4c). Unsolved: 1 (s07-R4c).
- Directions file: none. Open points from the lead: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal:
- the job file /tmp/desk/k2-1.md (outside the project)
- _scratch/keyread/social-studies-grade-3-u07-20261208-7/packet.md
- _scratch/keyread/social-studies-grade-3-u07-20261208-7/answers.csv
- through `keyread.py view`: courses/social-studies-grade-3/u07-5/packet-day159.md (for s07-Q4c, s07-R4c);
  u07-3/d150.md, u07-3/notes-day150.md, u07-3/cards-exits-150-152.md, u07-5/d158.md, u07-5/sheets-day158.md
  (each for s07-R4c)

After reveal: reveal.md, AGENTS.md, courses/social-studies-grade-3/u07-3/d150.md (teacher page),
u07-3/d149.md (teacher page), and data/plans/social-studies-grade-3/items.csv (header and rows 1020 to 1164 only,
to find the day 149 and day 150 question stems that s07-R4c scores).

## s07-Q4c: matches the key

Card D (made up): a school display leaves out workers; the worker photographs have no labels. I solved Q4 and Q4b
first (alone: write to the principal asking for labels; group: the class finds out who the workers were and labels
every worker photograph), then gave each a likely result with a "because" reason. The key asks for exactly that: a
result for each of the child's own two actions, each joined by a reason. My answer earns full credit; the listed wrong
answer (a wish taken for a result) cannot. Nothing in Q4 or Q4b is scored again: Q4c scores only the result and
reason, so a weak Q4 action does not cost a second point. No blocking fault.

Small faults:
1. **Card D repeats the class project's own problem** (small: overlap, not a wrong key and no answer printed). The
   days 154 to 157 project is labels for worker photographs on a display, and the Q4c key sample ("visitors would
   likely learn a worker's name because the label is by the photograph") is word for word the P156c sample. A child
   can copy the project rather than reason about a given problem, which weakens the day goal's "a given problem".
   Suggested change: give Card D a different made-up problem (for example, a school garden with no shade) and rewrite
   the Q4, Q4b and Q4c samples to fit. Stage: section plan / data (items.csv samples) and page (packet-day159.md).
2. **Q4c overlaps s07-R7** (small: overlap of related steps). R7 scores a result for each option on the strategy
   comparison, Q4c scores a result for each action on Card D. Different evidence, same skill; no change needed unless
   the lead wants fewer scores on D4.7. Stage: unit plan.

## s07-R4c: unsolved, and a fault in what it scores

Why unsolved: R4c scores a child's own revised record ("Write nothing" on the page). No sample record was given, and
no directions file carried the day 149 and 150 practice stems, so before reveal I could not tell which question
"Day 150 person question" means. I did not invent a record.

What I found after reveal (from items.csv and the day 149 and 150 teacher pages):
- No day 150 item asks a "person question". Day 150 asks P150f "one question about change" and P150g "one question
  about continuity", and both are already scored by s07-R4b.
- The person questions are on day 149: P149c ("Your person. Make this ask about an action") and P149e ("Your person.
  Make this ask about change").
- The R4c key needs three steps in one question: a person, what they did, and what it changed. No earlier task asked
  for all three in one question. P149c asks for the action only; P149e and P150f ask for the change only. Q3 on the
  same check scores "a question about an action or change".

**Blocking** (by the bar: the key can mark a right answer wrong, and the teacher cannot tell which record to score).
A child who answered P149c or P150f fully, for example "What did Ada do for the town?" or "What changed after the
school opened?", fails R4c steps they were never asked to meet. Because I could not solve R4c cold, the rules keep it
out of `--bad`; it is listed `--unsolved`, and this fault stands for the lead.

Suggested change (stage: data, items.csv row s07-R4c, and the day 158 revision sheet): name the record exactly, for
example stem "Day 149 person question, revised. Does it ask what the person did or what it changed?", with steps
"a person | what they did or what it changed", matching Q3. If the unit plan truly wants both parts in one question,
add that ask to day 158's revision sheet first ("Rewrite one question about your person so it asks what they did and
what it changed") and only then score all three steps.

Small: R4c, R4, R4b and Q3 all score question-asking under D2.His.3.3-5 (four scores, overlap of related steps).

## My errors, what I did not check, rules broken

- I opened the job file with `cat` before I had read the rule that says to open files with the Read tool only. Every
  later file was opened with the Read tool or `keyread.py view`.
- No helper files were needed, so no folder under _scratch/l87/tmp/ was made.
- Not checked: sources and the ledger (step 6 is for full reads only); the class data for R4c (none given); the other
  items on the day 159 sheet except as needed to solve Q4c. Small faults were not logged with `plan.py defect`: my job
  allows only keyread.py commands, so the lead should log them.
