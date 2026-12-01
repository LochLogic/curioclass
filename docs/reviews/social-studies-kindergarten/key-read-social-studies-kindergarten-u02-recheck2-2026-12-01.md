# Key read recheck 2: social studies kindergarten, unit 2 (2026-12-01)

Run: social-studies-kindergarten-u02-20261201-3, a recheck of 10 items: s02-X11, s02-X11b, s02-X12, s02-X12b,
s02-X13, s02-X14, s02-X16, s02-E1, s02-E3, s02-E4. Directions file: _scratch/keyread/directions-social-studies-kindergarten-u02.md
(sample class records for Child A, labeled "Sample for checking keys only. Not class results.").

Solved cold: 10 of 10. Every answer matched its key in substance. Result: fail, on five blocking faults in what is
scored with s02-E1 and s02-E4 (the record sheet, the day 18 page and the response sheet), not in the keys' answers.

## Exposure

None. No page shown before reveal printed a key. Reveal listed no held-back pages.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, CLAUDE.md (loaded by the session), the run's
packet.md and answers.csv, and these pages through `keyread.py view`:

- u02-1: d011.md, cards-class-jobs.md, readaloud-job-left-unfinished.md (for X11, X11b; class jobs also E1), d012.md
  and cards-sorting-cards.md (X12, X12b), cards-paintbrush-helper.md (first with --for none, then linked to X11, X11b)
- u02-2: d013.md, cards-cushions-problem.md, pictures-cushion-puppets.md, cards-class-problem-spots.md,
  pictures-paper-box-puppets.md (X13); d014.md, cards-count-plan-step.md (X14)
- u02-3: d016.md, pictures-class-book.md (X16); d015.md, cards-spare-apron.md, readaloud-lion-and-mouse.md,
  readaloud-paper-workshop.md (--for none, context only)
- u02-4: d018.md (E1, E3, E4), cards-response-rows.md and readaloud-puppet-basket.md (E4), d017.md (E3); d019.md and
  pictures-rhythm-sticks.md (--for none)

The view tool showed only the student side of each day page. After reveal I read AGENTS.md, reveal.md, and searched
(grep only) d012, d013 to d018 and u02-1/record.md for job, respect and dated-note directions, and items.csv and
cards-response-rows.md for line numbers.

## Item by item

| Item | My answer | Key | Result |
| --- | --- | --- | --- |
| s02-X11 | empty napkin basket | same | match; small fault 6 |
| s02-X11b | the waiting children, the class | same | match |
| s02-X12 | picture B | same | match |
| s02-X12b | all cards in, asks or takes turns, never grabs | same | match; small fault 7 |
| s02-X13 | cushions card; hear reasons, find a way both accept, vote if not | same | match |
| s02-X14 | counting card; drawing of carrying the basket, not the vote | same | match |
| s02-X16 | Teacher Okoro | same | match; small fault 8 |
| s02-E1 | job named, who counts on it, finished look; two dated occasions | same | match; blocking faults 1, 2 and 3 |
| s02-E3 | all four day 17 parts; judges help from a seen detail | same | match |
| s02-E4 | fair and putting right Mo (scene 3), caring Rae, responsible Jo, in charge Teacher Lena | same | match; blocking faults 4 and 5 |

## Blocking faults

**1. s02-E1: the respect step rests on a note nobody is told to keep. Blocking (affects a score).** Stage: page
(record sheet). The key's third step needs "dated notes show respectful treatment on each of the two occasions ... a
note that nothing disrespectful was seen counts". The only place job occasions are recorded,
courses/social-studies-kindergarten/u02-1/record.md line 15, says only "write the date and a tick when a child finishes
it". No day page from 13 to 17 asks for a respect note (d015 says only "The job routine runs in its usual place"). A
teacher following the sheet holds ticks with no respect note, so a respectful child fails step 3. The sample shows it:
Child A's day 13 note says nothing on respect.
Change in record.md line 15: replace "write the date and a tick when a child finishes it." with "write the date and a
tick when a child finishes it, and an R beside the tick when the child treated others respectfully (an R also stands
for "nothing disrespectful seen")."

**2. s02-E1: six children a day cannot give every child two occasions. Blocking (a right answer marked wrong).**
Stage: page (record sheet). record.md line 15: "on days 13 to 17 the six chosen that day are the children watched at
their job". Five days of six is 30 watches, and two each for a class of more than 15 needs more (the sample class has
19 voters, so 38). Children past the 30th watch cannot meet E1 however well they do the job.
Change in record.md line 15: replace "on days 13 to 17 the six chosen that day are the children watched at their job
in routines;" with "on days 13 to 17 watch the six chosen that day first, then any child with fewer than two ticks, so
every child is watched at their job in routines at least twice;".

**3. s02-E1: day 18 says "two questions each", but E1 scores three spoken answers. Blocking (unsure, so blocking).**
Stage: page. courses/social-studies-kindergarten/u02-4/d018.md line 39: "Hear the children not heard on day 17, two
questions each: [[s02-E1]] with Our Jobs Chart, ...". E1 asks three questions (job, who counts on it, what finished
looks like) and its first step needs all three. A teacher who stops at two questions cannot award it. It is also not
said where the spoken E1 answers come from for children heard on day 17.
Change in d018.md line 39: replace "Hear the children not heard on day 17, two questions each: [[s02-E1]] with Our Jobs
Chart, [[s02-E1b]] [[s02-E1c]], [[s02-E2]] with Our Decision Record, or [[s02-E6]]." with "Hear the children not heard
on day 17. Each answers all three questions of [[s02-E1]] with Our Jobs Chart, then one of [[s02-E1b]] [[s02-E1c]],
[[s02-E2]] with Our Decision Record, or [[s02-E6]]." (The lead should confirm how E1b, E1c, E2 and E6 are meant to be
shared out; I did not read those items.)

**4. s02-E4: the record sheet and the key disagree on caring and responsible. Blocking (affects a score).** Stage:
page (record sheet) against unit plan key. record.md line 15: "End 5 has one cell each for fairness (with putting
right), caring or responsibility, and in charge", so one of caring or responsible earns the cell. The s02-E4 key
step says "marks a fitting scene in the caring row and in the responsible row", so both are needed. A teacher using
the sheet would tick a child the key does not credit. Pick one rule. To match the key and the stem (which asks each
row), change record.md line 15 "caring or responsibility," to "caring and responsibility (both rows),". If the "or" is
meant, change the key step instead to "marks a fitting scene in the caring row or in the responsible row".

**5. s02-E4: the "fair" row picture matches no scene. Blocking (could confuse a child).** Stage: page.
courses/social-studies-kindergarten/u02-4/cards-response-rows.md line 10 gives the fair row "a pair of hands sharing".
No scene in The Puppet Basket shows sharing; the key's fair answer is Mo setting the turn line right (scene 3), the
same scene as the putting-right row. A child led by the picture hunts for sharing and may mark scene 2 or 4; the key's
catch-all ("a different actor with a pictured action that fits the quality") leaves that to the teacher's judgment.
Change "a pair of hands sharing (fair)" to "a balance with two even sides (fair)", which names fairness without
pointing at a scene.

## Small faults

**6. s02-X11 key: "Another safe finish shown in the picture also meets."** There is no other unfinished part in the
snack picture (marks are the basket, the cups, the smiling child), so the line invites a teacher to credit the cups.
Stage: unit plan key, data/plans/social-studies-kindergarten/items.csv row s02-X11 (line 29). Change the answer to "The
empty napkin basket." Small: the steps line ("not the row of cups or the smiling child") still holds the teacher.
Also small: the snack card lives in u02-1/cards-paintbrush-helper.md, a file name that no longer matches its
content ("Exit card 11: the snack helper"); rename to cards-snack-helper.md when the unit is next edited. The pretend
child Nell shares a name with Nell in The Paper Workshop (day 15); a different name would keep the two apart.

**7. s02-X12b setup wording.** items.csv line 32 stem: "(a child who does not want to be reached for keeps theirs in a
closed envelope)" reads oddly when the cards are shared. Change to "(a child who does not want a partner reaching
near them may keep their own cards in a closed envelope)". Small: it is an access note and does not change what is
scored.

**8. s02-X16 sample and wrong answer.** items.csv line 36 uses "Circles the child with the book, because she has it"
and "she has it", but Jun is drawn as "a child with short curly hair" with no gender, and the passing line children
also hold the book. Change both to "Circles Jun, because Jun has the book." The same point applies to Jo in the s02-E4
key ("she will fold the cloth"): the picture gives no gender; write "Jo says Jo will fold the cloth and does" or
"Jo says, 'I will fold the stage cloth,' and does". Small: wording only.

## My own errors, unsolved items, what I did not check

- No errors against the keys. No item left unsolved. The sample records hold Child A's answer to only one of E1's
  three spoken questions and none of E3's spoken answers; I wrote what full credit needs and said so in answers.csv.
  That is a gap in the sample data, not in the items.
- Not checked: rule 4 reuse and sources (a recheck, not a full read); items s02-E1b, s02-E1c, s02-E2, s02-E5, s02-E6;
  the teacher side of day pages except the lines grepped after reveal; wrongs.csv beyond what reveal.md printed.
- Rules: none broken. I used `view --for none` once on cards-paintbrush-helper.md before learning it was the X11 card,
  then viewed it again linked to s02-X11 and s02-X11b.
