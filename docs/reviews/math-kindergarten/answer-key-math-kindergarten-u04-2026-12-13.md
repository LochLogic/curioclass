# Key read: math-kindergarten unit 4 (full read, round 1)

- Run: math-kindergarten-u04-20261213-1
- Reader: Claude (cloud agent), cold. I did not write, read, review or fix any part of this unit before this run.
- Items: 27. Solved cold: 18. Unsolved: 9. Exposed: 0.
- Directions file: none. Open points from the lead: none.

## Exposure

None. Files opened before reveal: docs/pipeline/briefs/key-read.md, the job file, packet.md and its pictures (all
PNGs that hold content; the blank frame PNGs were judged from their SVG), answers.csv, and two pages through
`keyread.py view`: courses/math-kindergarten/u04-2/d070.md (`--for s04-X70,s04-X71`) and
courses/math-kindergarten/u04-4/d079.md (`--for s04-X79`). Neither page printed a key or a reserved case. My helper
script is _scratch/l87/tmp/math-kindergarten-read-u4/save.py.

## Result by item

Every solved item matches its key.

| Item | Mine | Key | Result |
|---|---|---|---|
| s04-X64 | 6, join and count | Both groups, six | match |
| s04-X65 | 9 (3 foxes, 6 owls) | Nine, both groups | match |
| s04-X66 | 8, each boot once | Eight, each picture once | match |
| s04-X67 | unsolved | Eight (two then six sounds) | unsolved: sounds are performed, not given |
| s04-X68 | 10, take 3, 7 left | Ten, three moved, seven remain | match |
| s04-X69 | 1 boat, 9 join, 10 | One first, nine join, ten now | match |
| s04-X70 | unsolved | six puppets, two join, question | unsolved: story read aloud, not given |
| s04-X71 | unsolved | nine, six inside, three outside | unsolved: story read aloud, not given |
| s04-X72 | unsolved | eight, two away, six | unsolved: story read aloud, not given |
| s04-X73 | unsolved | seven, one joins, eight | unsolved: story read aloud, not given |
| s04-X74 | unsolved (read all three panels correctly) | first picture | unsolved: story read aloud, not given |
| s04-X75 | unsolved | ten, six moved, four | unsolved: story read aloud, not given |
| s04-X76 | unsolved | both change by seven | unsolved: stories read aloud, not given |
| s04-X77 | 2 and 8, total-unknown question, 10 | same | match |
| s04-X78 | A | first scene | match |
| s04-X79 | unsolved (panels 7/2, 6/3, 5/4 all nine) | seven/two panel | unsolved: equation is spoken only, not printed or given |
| s04-X80 | 10, remove 2, 8 | same | match |
| s04-X81 | still 6, nothing joins | same | match |
| s04-X82 | one actor, 9, 5 removed, how many left | same | match |
| s04-F2a | 10, four and six | same | match |
| s04-F2b | 3 remain | same | match |
| s04-F1a-expression | 3 + 5 | 3 + 5 | match |
| s04-F1a-equations | 3 + 5 = 8 and 8 = 3 + 5 | same | match |
| s04-F1b-expression | 9 - 4 | 9 - 4 | match |
| s04-F1b-equations | 9 - 4 = 5 and 5 = 9 - 4 | same | match |
| s04-A83-F1 | full credit = F1a/F1b answers above, from retained day 79 work (made-up sample) | same | match |
| s04-A83-F2 | full credit = F2a/F2b answers above, from retained day 79 work (made-up sample) | same | match |

The nine unsolved items are not item faults: each is asked from a story, sound burst or equation the teacher reads
aloud (the key's steps hold the exact words), and the job had no directions file. They need a rerun with a
`--directions` file carrying the read-aloud words, with no answers.

## Faults

No blocking faults. Small faults:

1. **s04-F1b (both items), picture, small.** The word "First" sits directly over a bracket that spans only the left
   four tiles, the four that move. A child can read "First" as naming four, not nine. The child can still solve it,
   and the key is right, so it is small. Change: put "First" over the whole row of nine, and draw the bracket for the
   moved four lower or without a label near it. Stage: page (picture).
2. **s04-X70, data, small.** Its "printed on" list names both exit-70.md and exit-71.md, but exit-71 prints only the
   X71 stem. That suggests two printed forms of X70. Change: drop exit-71.md from X70's print list (or say why it
   belongs there). Stage: data.
3. **s04-F2a and s04-F2b, data, small.** Both items are tagged unit 4.3 and print in u04-3/, but carry day 79 and
   the day 79 goal ("Connect expressions and equations to objects and drawings", K.OA.A.1). Their code is K.OA.A.2,
   and they test story solving, not expressions. Change: give them a goal that matches what they test (story
   problems, K.OA.A.2), or record why the day 79 goal applies. Stage: data.
4. **s04-X79, page, small.** The stem says "this equation", but the exit page prints no equation: the child only hears
   "Nine equals seven plus two." The day goal is linking equations to objects, so a printed card would test that goal
   better. Change: print the card "9 = 7 + 2" on exit-79 above the panels. Stage: page. (Not blocking: the teacher
   reads it, and every panel totals nine, so the child has to use the parts.)
5. **s04-F2a, wording, small.** "six triangular pieces" is harder for kindergarten than "six triangle pieces". It is
   read aloud, so it is small. Change: "six triangle pieces". Stage: page.
6. **s04-A83-F1 / s04-A83-F2, scoring, small (note only).** These record the same day 79 evidence that the four F1
   items and two F2 items already score. The key says to count each underlying error once and to use revisions beside
   the originals, so nothing is double-scored within the record. The lead should check that the day 79 rows and the
   day 83 record are not both added up in one grade.

## Step 6 checks (full read)

- **Reuse (UNIT-PLAN rule 4).** I searched the ledger with `ledger.py show math --before math-kindergarten` for
  bears, boots, ducks, beans, cups, boxes and shell. No case, story or picture is reused. Object reuse only:
  paper bears (u02 day 20, five bears spread; here eight bears on a bench, F2b), paper cups (u01 day 10, four hats
  and three cups; here six cups plus zero, X81), boxes (u01 day 3 and others as containers; here box pictures as
  counted objects, X77), and shells (u01 day 9, u02 day 27; here seven shells plus one, X73). The numbers differ.
  Small, listed for the lead. I did not search every object (puppets, trucks, ribbons, fans, badges, boats, corks,
  foxes and owls are not checked).
- **Sources.** Every item rests on counting within ten and on the meaning of +, - and =. I judged these myself and
  opened no source rows.
- **Held passages.** Reveal held no pages back. The two day pages I viewed (d070, d079) print practice with other
  numbers, not the reserved exit cases.

## My errors, what I did not check, rules

- No errors on solved items.
- Not checked: whether exit pages are really printed and handed out as written; the other day, practice and
  retrieval pages; teacher directions beyond the reveal steps; the objects I did not search in the ledger.
- Rules: none broken, as far as I know. I ran Python once outside keyread/ledger, to save answers.csv as the job
  file allowed.
