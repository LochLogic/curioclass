# Key read recheck 2: social studies kindergarten, unit 4 (2026-12-01)

Run: social-studies-kindergarten-u04-20261201-3. Items: 5 (s04-X40a to s04-X40e, the day 40 fresh tries). Solved cold: 5. Exposed: 0. Unsolved: 0.

Reader: a fresh, blind reader for Curio Class, with no earlier part in this unit. Brief: docs/pipeline/briefs/key-read.md, Part 1 and Part 2.

## Exposure

None. No page I opened before reveal printed a key answer.

Project files opened before reveal:
- docs/pipeline/briefs/key-read.md
- _scratch/keyread/social-studies-kindergarten-u04-20261201-3/packet.md and answers.csv
- Through `keyread.py view`: u04-2/d039.md (--for s04-X40d,s04-X40e), u04-2/cards-day40.md (--for all five), u04-2/d040.md (--for all five), u04-2/sheet-drawings-and-stand-in.md (--for none), u04-2/response-rows.md (--for none), u04-2/pairs-page.md (--for none, then --for s04-X40d,s04-X40e)

I wrote answers.csv with a script in my session scratchpad, outside the repository. I did not use the _scratch/l87 helper folder.

After reveal I opened reveal.md and AGENTS.md. I also opened data/plans/social-studies-kindergarten/items.csv, using grep for lines 115 and 116 only, to find the fault lines. I also used grep on pairs-page.md line 14.

## Item by item

- **s04-X40a (order).** My answer matches the key: take out, build, put back. No fault.
- **s04-X40b (time word).** My answer matches the key: after today's marker, in the next month part. No fault.
- **s04-X40c (changed and stayed).** My answer matches the key: hands to a wheeled cart, and chairs still get moved. One small fault, listed below.
- **s04-X40d (point to a clue).** My answer matches the key on a visible detail. I also allowed the read-aloud date as a clue. The key credits only a part of the picture. The stem says "point to a clue" in a picture, and the date is only spoken, not something to point to. So this was my own over-generous reading, not a key error. One small fault, listed below.
- **s04-X40e (what it helps us learn).** My answer matches the key: stored food on shelves there then, or children walking to school there then, and not "everyone". No fault.

## Faults

No blocking faults.

Small faults:

1. **s04-X40c, data/plans/social-studies-kindergarten/items.csv line 115, steps column.** The child is asked for "one thing that stayed the same". The step scores "a continuing purpose", which is narrower. A child who says "they still move chairs at school" fits the step. A child who says "they are still at school" answers the question but may not fit it. I call this small because the sample and day 40 Group 4 make the purpose the clear target. I am not sure a teacher would mark the other answer wrong. Stage: data.
   - Suggested change: replace `a continuing purpose` with `a thing that stayed the same, such as a continuing purpose (chairs still get moved)`.
2. **s04-X40d, data/plans/social-studies-kindergarten/items.csv line 116, samples column.** The sample says "Points to the jars on the shelves in Canned Goods". pairs-page.md line 14 tells the teacher to "describe the shelves as stored food ... and do not name jars or cans unless the child can see them". The key answer on the same row already says "stored food". Stage: data.
   - Suggested change: replace `Points to the jars on the shelves in Canned Goods.` with `Points to the stored food on the shelves in Canned Goods.`
   - The wrongs row for x also says "a place to point at one jar or one child". Suggested change: `a place to point at one shelf or one child`.
3. **pairs-page.md line 14, and Pair 2 on the same page (check, not sure).** The page prints each photograph's full title, and Pair 2's title holds the s04-X40e answer ("walking to one-room schoolhouse with lunch pails"). The stem for s04-X40d says the title is never read aloud. The page reads as a teacher list, so I call this small. Still, I cannot tell whether the printed pair that children see carries these titles as captions. Kindergarten children mostly cannot read them, but a reading child or an adult helper could.
   - Suggested change: add after "Read aloud only each maker, place, and month and year.": `The printed pictures children see carry only maker, place, and month and year, never the title.`

## Own errors, unsolved, not checked, rules

- **My own error:** on s04-X40d, I counted the spoken date as a clue to point to. This was not a key fault.
- **Unsolved:** none.
- **Not checked:** I did not see the two Library of Congress photographs. The run gave no pictures, so I judged their content from the titles and the teacher notes. That needs a browser check: confirm that jars are visible in the Russell Lee Pie Town print, and that lunch pails are visible in the John Vachon Nebraska print.
- **Not checked:** this was a recheck, so the full-read checks in step 6 were not done: the ledger, source rows, and held passages.
- **Class records:** none were needed, and none were invented.
- **Rules:** I broke none. I ran no git and no record, settle or accept. I edited no course, data or plan file.
