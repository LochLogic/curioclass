# Answer key read: Math Grade 4, unit 1 (full read)

Run `math-grade-4-u01-20261222-1`. 19 items, all 19 solved cold, none unsolved. Every number and every short answer matches the key. Three items have a blocking fault in how the reason is scored. No picture was needed.

## Exposure

None. Files opened before reveal: the job file, docs/pipeline/briefs/key-read.md, the directions file, packet.md and answers.csv. The directions file is also printed inside the packet. No page was opened with `view`: every item can be solved from its own words, and the packet lists the practice sheets for comparing shapes only.

## Blocking

**The odd-number reason: s01-X8, s01-E1b, s01-E5b.** Stage: data (items.csv, `steps`).

- The page asks for the numbers tested and why the student stopped.
- The key wants "every number" tested: 1 to 9 for 93, 1 to 8 for 77, 1 to 5 for 27.
- A right second answer for 93: "I tested 1, 3, 5, 7 and 9. 93 is odd, so no even number works. 10 × 10 is 100." The search is complete, but the scoring line as written refuses it. All three totals are odd, so children are likely to write this. s01-X3 and s01-E4a already allow skipped tests with a reason, so the unit is not consistent.
- Fix: add to `steps` of each item: "A number left untested also counts if the student gives a right reason that it cannot work, such as '93 is odd, so no even number works.'" Use 77 and 27 in the other two. Leaving a number out with no reason still does not count.

**A second way in that skips the search: s01-E5b.** Stage: data (items.csv, `steps`).

- The key says: "Saying that the tray sizes are exactly the factors of 27, and naming the numbers tested, also counts."
- "They are the factors of 27. I tested 1 and 3." meets that line. It has no full search and no reason to stop, and the page asks for that reason. This is error A, which the same key lists as wrong. The unit plan asks for tests through 5.
- Fix: replace the sentence with "Saying that the tray sizes are exactly the factors of 27 is welcome. The tests from 1 to 5 and a reason to stop are still needed."

## Small

- **s01-X2** (data): the same "every number" wording. 54 is even, so the odd-number reason does not arise, and skipping a test with a reason is unlikely. Add the same sentence when the others are fixed.
- **s01-X3 (a) and s01-E4a** (data): a student who names only 2, 3, 5 (and 7) must say why 4 and 6 are covered, but the page does not ask why a number was left out. Small because the page says "prove it" and the day 3 sheet prints "A prime number needs every test." Suggested stem addition: "If you skip a number, tell why."
- **s01-X8** (data): s01-X2 and s01-E1b accept stopping at a number already in a pair. s01-X8 does not say so. Add: "Testing on to 31 and stopping because 31 is already in a pair also counts."
- **s01-E2b** (data): say that "6 × 14 = 84" in that order also counts, since it is 6 groups of 14 and the page says to use the same equation.
- **s01-E5a** (section plan and page): the day 6 "Finished early" task can lead a child to list 1, 3, 9, 27, 81 for 81. That is the s01-E5a answer plus one number, and 27 is a held number. Suggested change: ask for a number up to 50 with exactly five factors, so only 16 fits.

## Scored as a set

- s01-E1a, E1b and E1c: a pair lost in E1a is not counted again in E1c, and E1b judges the search only. Fair.
- s01-E2a and E2b: the same swap gets one letter. Fair.
- s01-E5a and E5b: E5b judges the search, not the list. Fair once the fix above is in.
- s01-X5: part (b) follows the turns written in part (a). Fair.

## Full read checks

- **Reuse in the unit.** The practice sheets, openers and family note do not print a check item's total as a task. The number board leaves out all twelve held numbers. 72 is a day 1 fact and also a neighbor in s01-X4: number only.
- **Reuse from earlier grades.** Ledger searches, math before this course: "seedling" gave no rows. "paper squares" gave kindergarten materials and cases, none like s01-X4. For "counters" and "cards" I read only the first 20 lines of each result, and saw no matching case there.
- **Facts.** The items rest on arithmetic and definitions, which I judged myself. I opened no outside source. All stories are marked "Invented for practice."
- **Held cases.** No sheet I opened shows a check case before its check.

## Not checked

- The printed exit slips and the day 7 packet. I found no built copy, so the room to write is taken from the directions file. s01-X3 and s01-X5 are the longest for a half slip: look at those two when they print.
- Teacher day pages, other than the day rows in the section plans.
- The full ledger results for "counters" and "cards".

## My own errors and rules broken

- No wrong answers. My answers were locked before reveal.
- Before reveal I opened the job, brief and directions with `cat` instead of the Read tool. In the same command I listed file names in `_scratch/keyread` that match "grade-4". It showed only the directions file.
- After reveal I used file-name searches and one text search in the course folder, and ran the four ledger searches in one command, cut to 20 lines each.
