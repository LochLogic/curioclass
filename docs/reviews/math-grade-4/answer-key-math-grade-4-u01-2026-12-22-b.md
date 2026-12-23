# Blind key read: math grade 4, unit 1, changed items (second read of 2026-12-22)

Run: math-grade-4-u01-20261222-2. Items: 16 (`--changed`): s01-X1, X2, X4, X8, E1a, E1b, E1c, E2a, E2b, E3a, E3b, E4a, E4b, E4c, E5a, E5b. Solved cold: 16. Every number, pair and yes or no in the keys matches the blind answers.

Result: 6 items have a blocking fault (X1, X2, X8, E1b, E4a, E5b). The other 10 pass.

## Exposure

None. Files opened before reveal: the job file KEY-READ.md, docs/pipeline/briefs/key-read.md, the directions file, packet.md, answers.csv, and exit-01.md through `view`, linked to s01-X1. The packet showed exit-02.md, exit-04.md, exit-08.md and the student page of d007.md.

Opened after reveal: reveal.md, AGENTS.md, and days d001, d002, d003, d004, d007 and d008.

## Blocking faults

### 1. s01-X2, s01-X8, s01-E1b, s01-E5b: the stopping reason (stage: data, scoring notes)

The page asks: "Tell which numbers you tested. Tell why you stopped."

**A vague reason can pass.** The notes ask only for "a reason to stop." Read as written, "I tested 1 to 7. I stopped because there were no more" earns full credit on X2. That sentence gives no proof. Day 8 tells the teacher to look for a reason that names numbers, but the key never says so.

**A right search can fail.** The notes require "every number from 1 to ..." and excuse a missing number only with a reason. A child who writes "I tested 2 to 8" for 77 has done the full search, since 1 is a factor of every number and the pair 1 and 77 is on the list. As written, that child loses credit. The key of E4a itself starts at 2.

Fix. In the notes of each item, replace the words "and gives a reason to stop" (E5b: "with a reason to stop") with "and gives a right reason to stop", then add these sentences, using the numbers in the table:

> A right reason to stop says that the next number times itself is more than [N], or that the next number is already in a pair, or that every number up to [N] was tested. "I was done" or "no more numbers work" is not a reason to stop. Starting the tests at 2 also counts, because 1 is a factor of every number.

| Item | N | Next number times itself | Already in a pair |
|---|---|---|---|
| X2 | 54 | 8 × 8 = 64 | 9 |
| X8 | 93 | 10 × 10 = 100 | 31 |
| E1b | 77 | 9 × 9 = 81 | 11 |
| E5b | 27 | 6 × 6 = 36 | 9 |

In E5b, also change "The tests from 1 to 5 and a reason to stop are still needed" to "The tests up to 5 and a right reason to stop are still needed." No stem or printed page changes.

### 2. s01-E4a: a reason is scored but not asked for (stage: data and page)

The page asks: "Is 59 prime, composite or neither? Use its factors to prove it. Tell which numbers you tested." It prints three lines: "Kind of number:", "Its factors:", "Numbers I tested:".

Key: prime; only 1 and 59; 2 to 7 tested. "Testing only 2, 3, 5 and 7 also counts if the student says why 4 and 6 are covered."

Blind answer: prime, 1 and 59, tests 2 to 7. The shortcut 2, 3, 5, 7 is also right. A child who uses it answers everything printed and still loses credit, because nothing asks why 4 and 6 were left out and there is no line for it.

Fix, keeping the key's demand:

- Stem: add at the end, "If you skipped a number, tell why it cannot work."
- Page d007.md, item 4a: add a fourth line, in the same style as the others, labeled "Why I skipped any:".
- Scoring notes: replace the 2, 3, 5 and 7 sentence with "A number left untested also counts if the student gives a right reason that it cannot work, such as '2 does not work, so 4 and 6 cannot work' or '59 is odd, so no even number works.'"

### 3. s01-X1, part (b): a true reason is marked down without warning (stage: data and page)

The page asks: "Explain why 65 is a multiple of 5."

Key: 5 × 13 = 65. The notes and day 1 mark "65 ends in 5" as nearly (1 of 2).

Blind answer: 5 × 13 = 65. "It ends in 5" is a true reason that shows 65 is a multiple of 5, and the print does not say which kind of reason is wanted. The same unit accepts "86 is even" in E3a and "54 does not end in 0 or 5" in X2.

Fix, keeping the key's demand: print the demand. Stem and exit-01.md, both copies: "(b) Use your rectangle or an equation to explain why 65 is a multiple of 5." Then "65 ends in 5" alone is fairly nearly. The notes and day 1 stay as they are.

## Small faults (logged, not blocking)

- **E1a, X2, X8:** a turned pair listed as a second pair loses credit, but the print does not say "once each." Day 2 teaches it, so a child has been told. Suggested: "List each pair once." (data)
- **X8:** the notes lack X2's sentence "Judge the reason alone when a pair is missing only because of a wrong product." Copy it in. (data)
- **E1b, E5b:** the notes lack "Testing further than needed is not a mistake." E5b also lacks the "already in a pair" case; the fix in fault 1 adds that. (data)
- **E2a, E2b:** the notes do not name 84 ÷ 6 = 14 or 84 ÷ 14 = 6 with none left over. Both mean the same as the groups the key accepts. Name them. (data)
- **X4:** a full skip count by 3 to 75 is 25 numbers and will not fit on the one "Multiples of 3" line. The two spare lines are under "What they prove." Move one of them up. (page)

## Checks with no fault

- Labels: none gives an answer away. "Prime or composite" and "Kind of number" repeat the choices already in the question.
- Room: each asked part has its own line, except E4a above, and the lines are 0.33 to 0.35 inch tall. This was judged from the page code. No slip was seen as a printed picture.
- E1c, E3a, E3b, E4b, E4c, E5a: every right form tried earns credit, and the listed wrong answers do not.
- Carried errors: E1b and E5b judge the search and not the list, and E1c allows for a short list in E1a, so no error is counted twice there.

## Own errors, unsolved items, what was not checked

- Own errors: none. Unsolved: none.
- Before the read, `keyread.py draw` printed "made 0, already there 0, failed 0", so it drew no slip pictures.
- Not checked, because this was a partial read: case and number reuse, source rows, the practice sheets, and items outside the 16.
- Rules broken: before reveal, one shell command printed the job file and listed the unit 1 names in _scratch/keyread/ (two directions files and three earlier run folders). The brief asks for the Read tool and no listing there. None of those run folders was opened, and no answer was in what was printed.
