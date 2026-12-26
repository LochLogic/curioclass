# Cold answer-key read: science grade 5, unit 4 (2026-12-22)

Run: `science-grade-5-u04-20261222-1`. Full read, 28 items, all 28 solved cold. Directions file:
`_scratch/keyread/directions-science-grade-5-u04.md`.

**Result: 2 items have a blocking fault (s04-Q2 and s04-Q3).** The other 26 keys lead to the same science I reached.

## Exposure

None. No line in the packet, the directions or the pages gave me an answer before reveal.

Files opened before reveal: the job file KEY-FULL.md, docs/pipeline/briefs/key-read.md, the packets and pictures of
units 4, 5 and 6, this run's answers.csv, and with `view`: u04-1/d062.md, u04-1/actual-log.md, u04-1/d063.md,
u04-5/d081.md. The project CLAUDE.md was loaded by the harness; it holds no answers.

## Blocking faults

### s04-Q2: one printed form does not ask for 2 of the 10 points

- What is wrong: the key gives 2 points for rejecting records 3 and 4 because the tracks and ties constrain direction. The
  item itself asks only "Select reliable records for an argument about down at P and Q." The student page in d080.md
  adds "Argue for one meaning of down at P and Q. Explain why each record you reject cannot show it." The other
  printed form, end-day80.md, has no such line. Day 80 tells the teacher to "Prepare end-day80.md as the two-sided
  student page", and the no-printer and home routes copy only the stem. A child on those routes who picks records 1
  and 2 and argues well loses 2 points for something nobody asked.
- Why blocking: the key marks a full right answer short on a scored assessment.
- Exact change: in items.csv, make the last sentences of the s04-Q2 stem "Select reliable records. Argue for one
  meaning of down at P and Q, and give its cause. Explain why each record you reject cannot show it." Then delete the
  separate "Argue for one meaning..." line from d080.md so both forms print the same task.
- Stage: data (the stem) and page (two forms that differ).

### s04-Q3: a point for a fact the item never asks for

- What is wrong: the key gives 1 of 10 points for "sun is star". The stem asks the child to repair a display that puts
  the sun, R and S equally far away. It never asks what kind of object the sun is and never calls R or S a star. Day 80
  tells the teacher to "Give no category hint", so nothing said fills the gap. My own full answer (distances, lamp
  trial, light paths, size and brightness) loses this point.
- Why blocking: the key marks a full right answer short on a scored assessment.
- Exact change: add one sentence to the end of the s04-Q3 stem in items.csv: "Say what kind of object the sun is." Keep
  the point and error E. (The other choice is to drop the point and add it to the distances step.)
- Stage: data.

## Small faults

- **s04-X65, s04-R81-gravity:** a scoring step wants the cause (Earth's pull), but the stems ask only for "one meaning of
  down using both records". Small, because day 65 teaches claim, observation and reason the same day and a missing
  reason gets a descriptive note, not a score. Suggested: add "Give the cause." My answers left the cause out.
- **s04-R81-light:** the key wants spreading; the stem says only "Use this evidence". Small, because it is an unscored
  retry and "explain" fairly invites the reason. Suggested: add "Include what happens to the light as it travels."
- **s04-X77:** the look-for "sun category" is not asked. Small, because the stem's "Other stars" already places the sun
  among the stars, so a normal answer shows it. Suggested: accept "other stars" as showing the category.
- **s04-X69:** a shadow that is eastward and then northeastward late in the day does not fit a northern site like the
  other cases (there it swings from north toward east). Small, because the site is not named and no answer depends on
  it. Suggested: "northeastward, then 30 cm eastward".
- **s04-X68:** exactly west at 10:00 and exactly east at 14:00 is unlikely for a site whose noon shadow is north and
  22 cm. Small, because the child only graphs the numbers. Suggested: northwest and northeast.
- **s04-R81-sky:** "Display the hourly pattern" with no blank grid. Small, since a child can draw the bars.
- **Days 79 and 80, two printed forms:** end-day79.md and end-day80.md repeat the questions on d079.md and d080.md with
  different layouts. Day 79 asks the same thing on both. Suggested: keep one form.

## Other checks after reveal

- Every sum and direction in the keys was worked again and agrees. No listed wrong answer can earn credit. No point is
  given twice in Q1a to Q1d.
- UNIT-PLAN.md rule 4: ledger searches for "shadow" and "lamp" (`--before science-grade-5`). The shadow stick returns on
  purpose from grade 1 and is logged so. I found no reused exit or assessment case, and only ordinary number overlap.
- Sources: unit 4 facts have rows S04-gravity, S04-daylight, S04-stars, S04-distance, S04-light, S04-moon and S04-spin. I
  read the rows and judged the facts; I opened none of the web pages.
- No page I opened (days 62, 63, 65, 77, 79, 80, 81) prints a held case before its check.

## Not checked

The rest of the unit's day pages for early printing of held cases; the live web sources; the ledger beyond the terms above; the
day 81 exit marks s04-P81-rain and s04-P81-map, which the packet did not include.

## My slips

I used `cat`, `wc` and one `ls` of the job folder (names only) early on, before reading the rule about the Read tool.
Some commands went out several at a time instead of one at a time. No command was denied. I changed nothing except this report.
