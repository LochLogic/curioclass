# Cold key read: social-studies-kindergarten unit 6, day 60 items (Claude, r6, 2026-12-08)

Run: social-studies-kindergarten-u06-20261208-6. Items: 21 (s06-E1 to s06-E20, s06-E20b), all on the day 60
end-of-unit assessment. No directions file, no open points given.

I did not write, read, review or fix any part of this unit before this run.

## Result in short

- Solved cold: 19 of 21.
- Unsolved: s06-E4 and s06-E7. Both need the bakery photograph. `keyread.py view` refused it twice with
  "not shown: no page shown in this run links to this photo", although pages-day60-assessment.md (shown in this run
  and viewed with `--for` all items) links `photo-bakers-fsa-8b23599.jpg`. I did not open the picture before reveal.
- All 19 solved answers agree with their keys. No key error found.
- Blocking faults: none.
- Small faults: three (below).

## Exposure

- s06-E19, listed as exposed to be safe. The day 59 source-card page (shown by `view --for s06-E19,...`) carries the
  teacher note "Helping, caring and earning each support a claim". That is close to the E19 key ("A claim about
  caring or earning also meets"). I saw it before writing my answer. It is a teacher note on a teaching page, not a
  page a child reads, so it is not a fault; my answer (help others, with a source detail) would have been the same.
- Nothing else.

Project files opened before reveal: the job file /tmp/ss-sec/key6-social-studies-kindergarten-u6.md; CLAUDE.md
(given in context); the run's packet.md and answers.csv; a listing of the run folder
_scratch/keyread/social-studies-kindergarten-u06-20261208-6/ (it showed answers.csv, packet.md, run.json; run.json not
opened); an `ls` of the photograph path to see that it exists (not opened); existence checks of
_scratch/l87/tmp/social-studies-kindergarten-read-u6 and -2 to -8 (used -5). Pages shown with `view`:
u06-3/pages-day60-assessment.md (all 21), u06-3/pages-day59-source-cards.md (E19, E20, E20b),
u06-1/readaloud-work-around-us.md (E1 to E3, E19 to E20b), u06-1/pages-jobs-book-davi-mina.md (E19 to E20b),
u06-2/readaloud-jobs-book-stall-and-ride.md (E19 to E20b), u06-3/sheet-station-sheets-and-store-record.md
(E19 to E20b), u06-2/cards-day54-needs-and-wants.md (E8 to E10), u06-2/cards-day55-one-space-and-stickers.md
(E11, E12), u06-2/cards-day56-goods-services-chain.md (E15 to E18).

After reveal I opened AGENTS.md, reveal.md, the photograph itself (to check the E4 and E7 keys), and searched
three named files one at a time: u06-3/d060.md, u06-1/d052.md, u06-1/d053.md.

## Item by item

| Item | My answer in short | Key | Result |
|---|---|---|---|
| E1 | one plants seeds in a window box, one cares for the town garden | same | match (see small fault 1) |
| E2 | names school work (a school helper, a class job, caring for class things) | names work seen at school, class job or helper | match |
| E3 | yes, both help plants grow, paid or not | same | match |
| E4 | unsolved: photo not shown | dot dough, rolling pin, pie tins or floured table | unsolved; key checked after reveal against the photo: all four are visible |
| E5 | how to make dough/crust, how long and hot to bake | how to make the dough, how a crust should look | match |
| E6 | roll dough, make a crust, fill and bake | shape or roll dough, fill and bake | match |
| E7 | unsolved: photo not shown | circle pie tins, rolling pin or dough mixer, not dough | unsolved; key checked after reveal: the stacked pie tins, the rolling pin and the mixer are all visible |
| E8 | dot mittens and soup | same | match |
| E9 | soup: food for the hungry girl; mittens: warm in freezing weather | context-based reason | match |
| E10 | pinwheel or crown is for fun, not needed | same | match |
| E11 | not enough paper for both | same | match |
| E12 | any reason about the thing chosen | same, either choice meets | match |
| E13 | a real question about one scene | same | match |
| E14 | no swap, each keeps their own | same | match |
| E15 | payer is buyer, shopkeeper is seller | same | match |
| E16 | wooden spoon | same | match |
| E17 | bicycle repair | same | match |
| E18 | from working and being paid (or other ways) | from work; saved or given also meets | match |
| E19 | people work to help others, because Work Around Us shows Mr. Tran cooking so all can eat | claim with a reason joined by because; helping, caring or earning | match (exposed, see above) |
| E20 | names the card used | names a source card | match |
| E20b | a detail on that card that fits the claim | same | match |

Set checks: E4 and E7 are kept apart by their boxes (d060 line 29: "each in its box"), and the keys say dough counts as
a clue for E4 but not as a tool for E7, so nothing is scored twice. E5 and E6 are recorded apart. E13 asks, E14 and
E15 answer, recorded apart. E16 and E17 split the same two cards cleanly. E19, E20, E20b: E19 scores the claim and
reason, E20 the card, E20b the detail; a weak source detail is scored only in E20b. The E2 repair prompt names Our Jobs
Chart, which exists (d052, from unit 2). The wrong-answer letters match the Pip lines I saw (H on day 59, C on day
54, D and K on day 55). The photograph's page carries the teacher's catalog check, and d060 calls the assessment
cards a class (teacher) set, with children marking picture rows on a student page; reveal withheld no pages.

## Faults

1. Small. s06-E1 has two printed forms. items.csv and d060 (line 35) say "Tell me what each person does."
   pages-day60-assessment.md says "Tell me what work each person does." The meaning and the key are the same, so it
   should not change a score, but only one form should print. Change: in pages-day60-assessment.md, s06-E1, make the
   prompt "Tell me what each person does." Stage: page.
2. Small. The day 60 goal sentence (shared by all 21 items) lists sorting, money, know/do/use, the one-of-two choice
   and one question, but not the work items it also assesses: what work each person does and whether both count
   (E1 to E3) and the "Why do people work?" claim with a source (E19 to E20b). Their code MA.K.T4.1 is listed, so
   the standard is covered. Change: add "says what work two people do and whether both count as work, and makes a
   claim about why people work with a source card" to the day 60 goal. Stage: section plan / data (day goal row).
3. Small. The same goal quotes the choice prompt as "You can only pick one. Which, and why?" with "two want cards",
   while E11 and E12 print "enough paper to make only one... Why must you choose?" and "Why did you pick that one?"
   about two things to make. The items are fine for the standard; the goal's quoted words do not match what is
   asked. Change: reword the goal to "picks one of two things to make when there is paper for only one, and says why
   it must choose and why it picked that one". Stage: section plan / data.

Tool note, not a course fault: `keyread.py view` refuses the bakery photograph although a page shown in this run
links it (relative link `photo-bakers-fsa-8b23599.jpg` on pages-day60-assessment.md). That left E4 and E7 unsolved.
The lead may want to look at how view resolves a picture linked by a bare file name.

## My own errors, rules and what I did not check

- No errors of my own in the solved items.
- Unsolved: E4 and E7, for the reason above. I did not get around the refusal before reveal.
- After reveal I opened the photograph directly with an image reader to check the E4 and E7 keys. It shows two
  bakers in white caps and aprons at a floured table, with dough, a rolling pin, two stacks of pie tins, a scraper
  and a large mixer behind; the keys name only things that are visible.
- This was a named-items read, not a full read, so step 6 (ledger reuse, source rows, held passages on day pages) was
  not done. I did not check the Library of Congress catalog record for fsa.8b23599 (the page says the teacher checked
  it on 2026-12-08); that stays a browser check. I did not open the student page with the boxes or the record sheet.
- Rules: none broken that I know of. Listing the run folder before reveal showed only file names (answers.csv,
  packet.md, run.json).
