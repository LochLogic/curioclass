# Key read: social-studies-kindergarten, unit 1 (2026-12-01)

- Run: social-studies-kindergarten-u01-20261201-1 (full read, `all`)
- Items: 26. Solved cold: 20. Exposed: 1 (s01-X10). Unsolved: 5 (s01-R2, s01-X6, s01-X7, s01-E2, s01-E5).
- Reader: a new cold reader that had not seen this unit before. No directions file, no class data, no open points given.

## Exposure

- **s01-X10, exposed.** I opened courses/social-studies-kindergarten/u01-3/cards-day10-fresh-tries.md through
  `keyread.py view ... --for s01-E3,s01-E3b,s01-E4,s01-E6,s01-E7` because the E3 stem says Garden Path is in "day 10's
  fresh tries". The page ends with "Key for the sorting table", which prints the X10 answer (the whole model sailboat,
  and the reason). I saw it before writing my X10 answer. The same page prints keys for the three fresh-try cards
  (boot mat, story book, reading corner), which are not check items in this run. This is the same route as the
  previous failed read: a card file that `view` shows prints keys, and reveal listed no held-back pages.
- Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through
  `keyread.py view`: u01-1/cards-exits-1-2.md, u01-1/d001.md, u01-1/cards-room.md, u01-2/cards-exits-3-5.md,
  u01-3/cards-exits-6-10.md, u01-3/d006.md, u01-3/cards-reply-cards.md (--for none), u01-3/cards-talk-rules.md
  (--for none), u01-3/cards-day9-check.md, u01-3/cards-day10-fresh-tries.md, u01-3/d007.md, u01-3/d008.md. My helper
  script is in _scratch/l87/tmp/social-studies-kindergarten-read-u1/. CLAUDE.md was loaded by the environment (it only
  points to AGENTS.md and HANDOFF.md; I did not open either before reveal).

## Unsolved items

- **s01-R2:** the stem says every child points to or marks a picture choice, but no page I could view shows the
  choice pictures. I wrote the spoken part only.
- **s01-X6:** the day 6 exit card (the scarves) is not in cards-exits-6-10.md (it covers days 7, 8 and 10 only),
  and cards-reply-cards.md says no reply card repeats it. The mark part cannot be done.
- **s01-X7:** neither the stem nor the day 7 card says which puppet (Moss or Wren) wants drawing and which wants
  listening, so the "line from each puppet to its reason" has no single right answer.
- **s01-E2, s01-E5:** both score behavior across the days 7 to 9 circles (a class record). No sample record was
  given, so I left them unsolved and wrote only the spoken model.

## Comparison and faults

All my cold answers for R1, R3, X1, X1b, X2, X3, X4, X5, X5b, X5c, X8, X8b, X8c, E1, E3, E3b, E4, E6, E7 and E8 match the
keys. Faults:

### Blocking

1. **s01-X6 (page: cards-exits-6-10.md; section plan).** The day 6 exit card is missing. The file title says "days
   6 to 8 and 10" but has no day 6 card. The key also has no answer for either mark (which picture answers the idea,
   which talks about something else), and wrong answer C names "the picture of sitting perfectly still", a picture
   that is described nowhere. Change: add "## Day 6 exit card: the scarves" to cards-exits-6-10.md with the teacher's
   idea and three circled pictures (a child who answers the scarves idea, a child talking about something else, a
   child sitting still), and add the mark answers to the key. Also, the stem asks two marks and a spoken reply in one
   item; split or drop "Show me the picture where a child is talking about something else" unless it is scored.
2. **s01-X7 (stem and cards-exits-6-10.md; data and page).** Step 1 scores "each puppet joined to its own reason",
   but no one tells the child which puppet holds which reason. Change the stem to "Moss wants drawing first because
   the paper is ready; Wren wants listening first because the room is quiet." and print the same pairing in the
   card's teacher note.
3. **s01-X8 (key and card; data and page).** Wrong answer x is "circles the picture of one child holding the
   bucket", but the card has no such distractor. The right picture (a) shows "one child scooping ... while the second
   child waits with a hand out, a bucket beside them", which a teacher could read as one child holding the bucket, and
   (a) does not show the turn card the sample names ("Circles the turn-card picture"). Change card (a) to "One child
   scoops with the blue bucket while the second child waits, pointing at the turn card on the table" (drop "a bucket
   beside them"), and change wrong answer x to "Circles the two hands pulling at the bucket, or the bucket on the high
   shelf."
4. **s01-E3 and s01-E3b (stems; data).** Both say Garden Path is "in day 10's fresh tries", but Garden Path is on
   cards-day9-check.md and cards-day10-fresh-tries.md has no Garden Path. Both keys need both settings on day 9.
   Change both stems to "Using the pictures School Doorway and Garden Path on the day 9 check cards, ask: ...".
5. **s01-E2 with s01-E8 (data; scored twice).** E2 steps 2 and 3 score "asks why a rule exists" and "answers a peer's
   why-question"; E8 scores the same why-question and answer in the same day 9 circle. A child who does not ask a why
   question loses in both items. Change: drop E2 steps 2 and 3 (keep E2 to the yes or no behavior note plus "says why
   the rule exists"), or state that E8 is heard in a different exchange from E2.
6. **s01-X3 (key steps; data).** Step 3, "a consequence on the shared thing, not on a person", scores something the
   child is not asked for ("What rule could help here, and why?"). Change it to "the reason is about protecting the
   clothes, not about punishing someone" or drop it.
7. **s01-R2 (readiness page; section plan).** The stem asks every child to point to or mark a picture choice, but no
   choice pictures exist. It is an access look with no score, but a child would be asked to mark nothing. Change: add
   the choice pictures to readiness.md (one puppet waits while one plays; both pull the puzzle), or change the stem to
   "The child says it or points to a puppet."
8. **cards-day10-fresh-tries.md prints the X10 key (unit-level; page).** "Key for the sorting table" and the three
   "Key:" lines sit in a card file that `keyread.py view` shows to readers, and reveal listed no held-back pages. This
   exposed X10 in this read and, by the job's note, the previous one. Move the keys to the day 10 teacher page or the
   items data, or have the tool hold this file back, before the next reader.

### Small

- **s01-X8b:** the card prints "Which rule helps this group? Why do you think so?" while the item stem says "Why do
  you think that rule helps this group?" Two printed forms. Use the stem's words on the card.
- **s01-X10:** the key sample says "so the pot does not get broken", but the object is a model sailboat. Change to
  "so the boat does not get broken".
- **s01-X5 card:** "the red hat came out of a hat bag drawn at random" cannot be drawn in the picture and invites a
  "fair because it was chance" reply the key does not cover. Delete the clause.
- **s01-R1:** the stem says "what the child wonders about this picture" but the teacher shows a toy. Change "picture"
  to "toy".
- **s01-E2:** "In the source conversation say" is unclear to a teacher. Change to "In the day 9 circle say".

## Full-read checks

- Rule 4 reuse: `ledger.py show social-studies --before social-studies-kindergarten` for doorway, bucket, museum,
  scarves, gate, garden, red hat, wet painting and playground ball found nothing (the ledger has no earlier course).
  Inside the unit, the museum exit card is reused as the day 10 sorting-table fresh try; the card file says so.
- Sources: all cases are invented practice scenes; I opened no source rows and judged every fact (cars are a danger,
  stepping on seedlings crushes them) myself.
- Held passages: the day pages shown by `view` were student pages only. I did not open teacher sections to check that
  no day before 9 shows the day 9 cards.

## Not checked, and my own errors

- Not checked: teacher directions and day pages beyond the student sides, read-alouds, cards-claim-frame,
  cards-rule-makers, cards-rules-day3, cards-two-views, cards-teaching-card, d002 to d005, d009 teacher side, d010; the
  standards codes against each item's day goal; source rows.
- My errors: none against the keys. I linked cards-room.md to s01-X1, which X1 does not use (harmless). I broke no
  rule knowingly; the X10 exposure came through a permitted `view`.
