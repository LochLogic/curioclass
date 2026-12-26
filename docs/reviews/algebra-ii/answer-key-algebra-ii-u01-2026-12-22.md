# Blind key read: Algebra II unit 1, 12 items (2026-12-22)

Run: algebra-ii-u01-20261222-1. Items: s01-R1 to R3, s01-X1 to X5, s01-E1 to E4. Solved cold: 12 of 12.
Every number in the keys matched my own. Four items have a blocking fault, all in what the question asks or what the
key accepts: s01-X1, s01-X5, s01-E2, s01-E3. The other eight pass with small faults.

## Exposure

None. Project files opened before reveal: the job file (KEY-READ.md), docs/pipeline/briefs/key-read.md, the directions
file, packet.md and answers.csv.

## Blocking

### s01-X1 (stage: data)
- Asks: how many beads chain 4 has, and "Say which earlier chain you used."
- Key: 35, and look-for 1 "names chain 3 as the chain used".
- I got: 35 from chain 3, or 8 + 3 x 9 = 35 from chain 1. A student who used chain 1 and says so answers what is
  asked and misses the look-for.
- Fix: change look-for 1 to "(a) gives 35 beads for chain 4 and names the earlier chain used: chain 3 (26 + 9), chain
  2 (17 + 9 + 9) or chain 1 (8 + 9 + 9 + 9)". Add to the answer: "Starting from chain 1 or 2 is also right when that
  chain is named." The missing-chain row in wrongs.csv stays.

### s01-X5 (stage: data)
- Asks: "start, rule, domain (which stops count)", and "say if v(2.5) means anything".
- Key: look-for 2 needs the recurrence v(n) = v(n-1) - 8. Look-for 3 gives a reason for ending at stop 8. Look-for 4
  needs the reason that there is no stop 2.5.
- I got: v(0) = 70 with v(n) = v(n-1) - 8, or v(n) = 70 - 8n; whole numbers 0 to 8; v(4) = 38; no.
  The explicit rule is a right "rule" and misses look-for 2. A plain "no" answers part (b) and misses look-for 4.
- Fix, stem: "(a) Define v(n), the riders after stop n: starting value, recurrence, domain (which stops count, and
  why). (b) Find v(4). Say whether v(2.5) means anything, and why." These are the words day 5 teaches.
- Fix, key: add "The domain of v is the integers 0 through 8; the recurrence is used for n from 1 through 8." The
  answer now prints only 1 through 8, while practice item s01-P5-6 counts the start (0 through 6). Accept either when
  it ends at 8. Add the reason for stop 8 to the first sample.

### s01-E2 (stage: data)
- Part (c) asks: "Write both rules and find the number of places at stage 5."
- Key: look-for 3 needs "the start, the change and the domain" in both rules. The full-credit sample gives no domain
  in (c), so the key also disagrees with itself.
- I got: t(1) = 7, t(n) = t(n-1) + 4; t(n) = 7 + 4(n-1) = 4n + 3; t(5) = 23. No domain is asked for.
- Fix, stem (c): "Write a recurrence and an explicit rule, each with the integers n it is for, and find the number of
  places at stage 5." Fix, first sample (c): "t(1) = 7, t(n) = t(n-1) + 4 for integers n at least 2; t(n) = 7 + 4(n-1)
  for integers n at least 1; t(5) = 23." Say in the key that 4n + 3 is equal and right.

### s01-E3 (stage: data)
- Part 1 asks: "Choose a rule that fits the three counts and say why it fits."
- Key: look-fors 2 and 3 accept only the constant-ratio rule and T(3) = 72.
- I got: 9(2)^n and 72. A second rule also fits: the changes are 9 and 18, so the next change is 27. That is
  T(n) = T(n-1) + 9n, or 9 + 9n(n+1)/2, which gives 9, 18, 36 and then 63. It does all that is asked and is scored
  wrong.
- Fix, stem: "Choose an arithmetic or a geometric rule that fits the three counts and say why it fits." The student
  still chooses and still justifies.
- Same item, Part 2: look-for 5 needs the student to say doubling no longer holds, and the stem asks only to compare.
  Fix, stem: "Compare this with your prediction and say whether your rule still holds."

## Small

- s01-R3 (data): "Write p(n)" also allows p(0) = 40, p(n) = 0.25p(n-1). It is practice, not a grade. Add "as a rule that
  uses only n", or note the recursive form as right.
- s01-X2 (data): "Write the rule S(n)" also allows S(0) = 12, S(n) = 5S(n-1). Small because day 2 teaches only the form
  start x factor^position, recursive notation comes on day 5, and the key does not reject it. Write "a rule S(n) that
  uses only n".
- s01-X3 (data): P(3) = 10/3 has no rounding direction. Say "exact" in the stem, or list 3 1/3 and about 3.33 as right,
  and "divides by 3" as the same as the factor 1/3.
- s01-X4 (data): part (b) prints 80 and 64 and says only one point is wrong, so it helps with b(1) and b(2). The value
  that counts, 51.2, is not given away. Printing (b) below the work space for (a) helps.
- s01-E3 (data): "adds 24 tiles" can be read as 24 new tiles at that stage. Better: "uses 24 more new tiles than the
  stage before it". List other sound limits too, such as only one count supports the new rule.
- s01-E4 (data): write "check one point of each". The look-fors name the point checked (n = 1, 1, 2, 3): say any given
  point counts. Note 7 + 4(n-1), 11 + 4(n-2), -4 + 5(n-1) and 5(2)^n as equal right forms.
- s01-E4 (c) and s01-E2 (c) (data): both are the sequence 7, 11, 15, 19, 23 with rule 4n + 3, and E2 prints its start
  and step. Small because a student must still match it to h(2) and h(5). Changing (c) to h(2) = 13 and h(5) = 31, rule
  6n + 1, removes it; the check, samples and wrong rows change with it (18n + 1 replaces 12n + 3).
- readiness.md (page): it prints R1 to R3 a second time, and its teacher note puts the check after the hook with a sheet
  to hand out. Day 1 puts it after the talk, on the student page. Make the note match day 1.

s01-R1, s01-R2 and s01-E1: no fault found.

## Printed student pages

- Day 1, Side 2 carries R1 to R3 with work space. Nothing above them gives an answer.
- X1 to X5 are on paper exit tickets, not on the student pages of days 1 to 5. No student page, card or table for those
  days prints an exit's answer. No ticket layout was seen, only the items' words.

## What the day 13 page must print for the keys to hold

- E3 Part 2 on its own sheet, given out after Part 1 is written, with nothing on the Part 1 sheet that shows 60 or 24.
  Students need their own Part 1 prediction in view, and a direction not to change Part 1.
- E4 (a) and (b): dot graphs on labeled axes with only the three given dots readable. E4 (c): the table with n = 2 and
  n = 5 filled, n = 3 and n = 4 blank, and no h(1).
- A direction to put away earlier pages: day 5's two-seed example has the same structure as E1.
- Work space for each part, and the calculator rule from the section plan.

## My errors, unsolved items, not checked, rules broken

- Errors: none. Unsolved: none.
- Not checked: day 13 (not written), the drawn graphs and table for E4, any built or printed ticket, reuse against
  other courses, and practice items except those used to judge these twelve.
- Rules: I read the brief, the directions, and after reveal the course pages and the practice rows of items.csv with
  shell commands, not the Read tool. I made the helper folder without first checking that it was empty; it holds only
  my one script.
