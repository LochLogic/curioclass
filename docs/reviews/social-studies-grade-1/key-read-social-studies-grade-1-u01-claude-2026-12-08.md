# Key read: social-studies-grade-1, unit 1 (Claude, 2026-12-08)

Run: social-studies-grade-1-u01-20261208-1. Full read (ids = all), no directions file, no open points given.
Items: 31. Solved cold: 27. Unsolved: 4 (s01-E3, s01-E3b, s01-E5, s01-E8). Exposed: none.

Every one of my 27 cold answers matched its key. The faults below come from comparing items with each other, with
their pages and with the source row, not from a wrong key line.

## Exposure

None. No answer was seen before reveal.

Files opened before reveal: my job file; packet.md; answers.csv; and through `keyread.py view` only:
u01-3/d009.md, u01-1/cards-exits-1-2.md, u01-1/cards-subjects.md, u01-1/d001.md,
u01-1/pictures-two-mural-panels.md, u01-1/d002.md, u01-2/cards-exits-3-5.md, u01-2/d003.md,
u01-2/cards-rules-purpose.md, u01-3/cards-exits-6-10.md, u01-3/d008.md, u01-3/cards-tidy-up-roles.md,
u01-3/sheet-rule-duty-card.md, u01-3/summary-trashbusters.md, u01-3/pictures-bean-row.md,
u01-3/pictures-fire-library.md, u01-1/cards-fact-word.md, u01-3/d010.md, u01-3/cards-roles.md,
u01-3/cards-who-does-what.md. The packet had no picture files and held back no pages.

After reveal I opened: reveal.md, the first part of AGENTS.md, the 7B, 9A and 9B rows of
data/plans/social-studies-grade-1/sources.csv (found with grep), and u01-3/d009.md in full. I also listed
data/plans/social-studies-grade-1/ and u01-3/, and ran one grep over the three u01 folders for the held case's names.

## Blocking faults

1. **s01-E1: the subject pictures don't match the cards the children learned.** cards-day9-check.md describes
   the subject pictures as history (a clock and an old photograph), geography (a globe), civics (people at a
   meeting) and economics (coins). cards-subjects.md, which children use on day 2, says the same four cards come
   back on day 9 ("each child has the same four cards"), and d009 gives each child "the four small subject cards".
   Those cards show a backward arrow over a wall, a pin on a classroom map, two hands held together and a hand
   holding crayons. So two different printed forms exist, and a child who learned "two hands" may not find civics.
   Change: in cards-day9-check.md, replace the subject-picture line with the cards-subjects pictures, or say "the
   four small subject cards from day 2". Stage: page.
2. **s01-X3, s01-X4, s01-X6, s01-X7, s01-X10: a mark and a spoken ask are scored as one item, but only six
   children are heard.** Each exit card says the spoken question is "heard from the day's rotating six". The keys
   for these five items need both the mark and the spoken part (for example, X3 needs "names something the members
   get"). So for about 24 of 30 children, one scoring step has no evidence. X1/X1b, X2/X2b, X5/X5b and X8/X8b
   already split the two parts. Change: split each into Xn (the mark, every child) and Xnb (the spoken part, the
   six heard), as those items do. X7's spoken part also asks two questions; keep both in Xnb or ask them
   separately. Stage: section plan or data.
3. **s01-E7b: the same fact is scored twice (with s01-E6).** E6 joins the park worker to "checks the patch is safe
   and gives each volunteer an area". E7b asks who "assigns the areas and checks that it is safe". A child who mixes
   up the worker's part loses twice, and both are error C on day 10. Change: drop E7b, or make it ask something E6
   doesn't, for example who decides where Ivy starts, with a card that isn't printed on E6. Stage: section plan.

## Unsolved, and the point that stops a pass

- **s01-E3, s01-E3b:** these are scored from the class's real day 8 tidy-up chart, and no sample data was given.
  The keys fit the chart and the rule-and-duty card.
- **s01-E8:** needs the photograph and the class tidy-up record. With neither, I could write only what full credit
  needs (a claim, a detail from each source, a because), which matches the key.
- **s01-E5:** needs the photograph. Source row 9A says the image file "was not opened by the writer, so the keys
  rest on the caption and on what the print shows". The E5 key's example ("the worker to shows a plant") assumes
  the print shows a worker, which nobody has checked. Its caption-alone line also accepts "points out a plant". The
  caption ("Group volunteers take a close look at non-native species in the Coastal Trail.") supports only
  "looks closely to learn". Change: someone opens the NPS image and writes the two actions into the key. Then,
  for the caption route, either accept only "looks closely to learn" or say why "points out a plant" fits.
  Browser check: https://www.nps.gov/cabr/getinvolved/group-volunteering.htm. This goes under `--open`.

## Small faults

- s01-X2b: the wrong-answer note "(a place name with no link to before)" is a history gloss that doesn't fit this
  item. Suggested: "(a place name, not who has the job)". Stage: data.
- s01-X5: its wrong answer "Because it is a rule. (no reason tied to joining)" is a spoken reason. It belongs on
  X5b, not the mark item. Stage: data.
- s01-E8: code D4.1.K-2 is not in the day goal's list of standards. Add it to the day goal, or recode. Stage: unit plan.
- s01-E4c: the purpose card "the plants we keep stay safe" doesn't fit the caption well, since the group is looking
  at non-native plants that it removes. The key accepts either card when the reason fits, so no score changes.
  Suggested: "the trail plants stay safe". Stage: page.
- s01-E4, s01-E4b: the wrong cards (members who all look the same; an empty box) are so weak that I solved both
  items without the photograph. They don't test reading the photograph. Consider stronger wrong cards. Stage: section plan.
- s01-E1: the key also accepts another subject "when its idea card fits", for example geography with a map of the
  hall. It should name which pairs other than civics meet, so teachers score alike. Stage: data.
- cards-day9-check.md and d009 time "the unit plan's items 1, 2, 4 and 5". Those are unit-plan numbers, not item
  ids, so a teacher can't tell which items they mean. Name the E ids. Stage: page.
- chart-tidy-up.md: the "Duty" column doesn't say it records whether the duty was done after the retry, which E3
  scores. Suggested heading: "Duty done after the retry". Stage: page.

## Full-read checks

- Rule 4 (reuse): the social-studies ledger is empty ("the social-studies ledger is empty so far"), so there's
  nothing earlier to compare with. Within the unit, the invented park case (9B) has the same shape as the day 7
  Trashbusters summary (staff supervises, volunteers do parts). It is a new case, not a reused one.
- Sources: I opened the 7B, 9A and 9B rows. The Trashbusters facts match the 7B note. The caption read on day 9
  matches 9A. 9B is ours. I did not open any web page, so the photograph's content is a browser check (above).
- Held material: grep found the park case names, the caption text and "field day" only in cards-day9-check.md and
  d009.md. cards-day10-fresh-tries.md quotes the caption, but it is for day 10, after the check. No earlier day page
  printed the held case.

## Own errors, what I did not check, rules

- No mismatches with any key that came from my own errors.
- Not checked: the photograph itself; the record sheet (u01-1/record.md); the unit plan and section plan text; the
  readiness record. I read only the first part of AGENTS.md.
- Rules: my job file says to fill answers.csv with the Edit tool, so I did that instead of using Python's csv
  module. After reveal I listed two folders and ran one grep, as described above. I broke no other rule.
