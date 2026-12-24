# Blind key read: math grade 2, unit 1, 2026-12-23

- Run: `math-grade-2-u01-20261223-1`
- Course math-grade-2, unit 1, all items (full read, not `--changed`)
- Items: 56. Solved cold: 56. My answers that differ from the key: 0. Unsolved: 0.
- Blocking faults: 2 (s01-X18b and s01-X13)
- Pages held back at reveal: none. Pages that print an answer as a choice: none.

For s01-G1 to s01-G5 the answers depend on class votes. I used three made-up sets of votes, one with a graph mistake. The key scored all three correctly.

## Exposure

None. Before the answers were locked I opened only the job file, the brief, the run's packet, answer sheet and nine pictures, and the pages the tool gives for s01-G1 to s01-G5 (survey tally, ballot and the day 18 student page). The two CLAUDE.md files load on their own and hold no answers.

## Blocking faults

### 1. s01-X18b, day 18 exit: the votes are hidden when the child needs them

Where: `courses/math-grade-2/u01-4/d018.md`, Exit ticket.

The page says: "Children draw the bars (2 minutes). Fold that part under. Read [[s01-X18b]]". That hides the vote table and the child's bars. The question, "How many more chose spin than slide?", gives no counts. The child cannot answer it from what is printed or said.

The key's answer, 11, is right. The fault is in the day page.

Smallest fix, day page:

- The slips already come with the second question folded under, so replace "Fold that part under." with "Children unfold the second question, with the table and bars still in view."

Days 11, 12 and 16 already do this. Day 18 was missed. Made at the day page stage.

Smaller point on the same item: the key lists 9 as wrong for a child whose own slide bar has four cells. That scores one graph mistake twice, in X18a and in X18b. Either tell children to use the vote table, or accept the right difference from the child's own bars, as G3 to G5 do.

### 2. s01-X13, day 13 exit: the key wants numbers the question does not ask for

Where: the s01-X13 row in `data/plans/math-grade-2/items.csv`, which feeds `courses/math-grade-2/u01-3/key-exits.md`.

The question says "label them". The slip prints the names Cones and Hoops. The key's second step is "names and given lengths match the report", and its answer is "Cone tape 16, hoop tape 5". A child who draws both strips from one start, longer for cones, labels them by name and puts the square on the extra has done all that was asked. The key can mark that child wrong.

The case against: in class that day children label strips with the numbers 13 and 4, so many will write numbers. I still count it as blocking, because the slip itself points to names, and s01-X15 already needed the same fix ("Numbers aren't needed on the tape").

Smallest fix, either one:

- Key: change the step to "each strip is named; numbers aren't needed, and any number written is 16 for cones or 5 for hoops".
- Question: change "label them" to "label each one with its name and number".

Made at the items stage.

## Small faults (none of these block)

- **s01-R2.** The key asks for the part removed and the part that stays. A child may explain with the related sum: "8 + 9 = 17, so 17 - 9 = 8". That names both parts, so a careful marker should accept it. Add it as an accepted sample. This was a close call.
- **s01-X2a.** "Write an addition sentence with the total first" also fits 6 = 5 + 1. The printed 6 + 0 = 6 and the dots point to 6 and 0. Add "for this picture".
- **s01-X12b and s01-X16b.** A misread in the first part can cost a second mark. Each second part can still be answered fresh from the slip.
- **s01-F7.** "Efficient mental strategy" does not say whether counting on from 9 counts. Its first step is a direction to the teacher, not something to score.
- **s01-S11b.** "Common start" is scored but not asked for. It is taught, and the names are printed at the left.
- **s01-S1 to s01-S14.** One-step stories carry the skill `m2-two-step-problems`. The exits use `m2-one-step-problems`.
- **s01-X17.** The code is 2.NBT.A.2 but the skill is `m2-fluency-within-20`.
- **s01-S15 and s01-S16.** The sheets ask for a tens-and-ones drawing, but only the total is scored.
- **s01-X6c.** It prints on the day 6 student page and again in `exit-box-06.md`. The day uses only the student page.
- **Directions file.** For X12 and X16 it still says "They turn the slip over so that answer is hidden". Days 12 and 16 now say to unfold the second question with the bars or story in view. No answer changes.
- **Packet.** It shows no "printed on" line for s01-S11c, though the item prints on `assessment-stories-11.md`.

## What I compared after the reveal

- All 19 day pages, the exit keys for the four sections, the assessment, short, survey and facts keys, and the graph report card.
- The unit 1 practice and warm-up rows in items.csv. I found no scored fact or case used in practice before its check.
- The course ledger for zipper, envelope, bookplate, spool, cone and tape. I found no earlier lesson that uses the same scored case.

## Not checked

- The ledger for the other story settings (folds, treads, maps, tickets, covers, and the assessment stories). A search for all reserved cases was too long to read in full.
- The source lessons. I judged the credit lines only and opened no sources.
- Picture print quality.

## Rules broken

None that I know of. Nothing was fixed.
