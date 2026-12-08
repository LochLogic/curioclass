# Key read: social-studies-kindergarten unit 6, Claude, round 3, 2026-12-08

- Run: social-studies-kindergarten-u06-20261208-3
- Items: 21 (s06-E1 to s06-E20, s06-E20b), all on day 60. Named-items read, no directions file, no open points given.
- Solved cold: 19. Unsolved: 2 (s06-E4, s06-E7).
- Reader: Claude (cloud agent). I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. I saw no answer before reveal.

Project files opened before reveal: the job file (/tmp/ss-sec/key3-social-studies-kindergarten-u6.md), packet.md and
answers.csv of the run, and these pages through `keyread.py view`:

- u06-3/pages-day60-assessment.md (--for all 21 items)
- u06-3/pages-day59-source-cards.md (--for E19, E20, E20b)
- u06-1/readaloud-work-around-us.md (--for E1, E2, E3, E19, E20, E20b)
- u06-1/pages-jobs-book-davi-mina.md (--for E19, E20, E20b, E5, E6)
- u06-2/readaloud-jobs-book-stall-and-ride.md (--for E19, E20, E20b, E16, E17, E18)
- u06-3/sheet-station-sheets-and-store-record.md (--for E19, E20, E20b)
- u06-3/d060.md and u06-3/d058.md (the tool showed only their student pages)
- u06-2/cards-day54-needs-and-wants.md (--for E8, E9, E10)
- u06-2/cards-day55-one-space-and-stickers.md (--for E11, E12)
- u06-2/cards-day56-goods-services-chain.md (--for E13 to E18)

I also asked `view` for the bakery print (photo-bakers-fsa-8b23599.jpg); it refused ("no page shown in this run links
to this photo"). I checked by exact path whether my helper folder existed; `_scratch/l87/tmp/social-studies-kindergarten-read-u6/`
did, so I used `-2`.

After reveal I opened reveal.md, AGENTS.md (first part), and searched by name: u06-3/d060.md (for dot, mat, token,
point), u06-1/d052.md and u06-1/d053.md and u06-3/d058.md (for job chart and school).

## Comparison

My answers match the keys for E1, E3, E5, E6, E8 to E18, E19, E20 and E20b. The keys for E12, E13, E19 and E20 are
open and accept what I wrote. E18's key is wider than mine (saved or given money also counts), which is fair.

## Faults

### 1. Blocking: s06-E2 key is narrower than the question

- What is wrong: the question asks how the work is like "work you have seen at school". The key's answer is "a
  classroom action named" and its step is "links to a classroom action the child has seen". On day 52 children
  drew "one work done at school" for Our Jobs Chart, and the Jobs Book shows school helpers (secretary, music
  teacher). A child who says "like the lunch helper cooking for us" or "like the secretary helping" names work seen at
  school but not a classroom action, and could lose credit. The wrong-answer note sends the teacher to "the
  classroom job chart", but d052 calls it Our Jobs Chart.
- Why blocking: it could change a score.
- Change: answer "Names work the child has seen done at school (a class job, such as watering our class plant, or a
  school helper's work) and how it is like the scene (it helps or takes care of something)". Step "links to work seen
  at school". In wrong answer x write "Our Jobs Chart".
- Stage: data (the key row).

### 2. Blocking: s06-E8 has two forms

- What is wrong: the card (pages-day60-assessment) says "put each card that meets a basic need on the need mat";
  d060 says "All dot each need", and the student page box is "Cards: dot each need". The teacher has two procedures
  and it is unclear which mark is kept and scored. d060 also lists the need mat in materials.
- Why blocking: two printed forms of one scored item; could confuse the teacher and child.
- Change: use one form in both places, for example the card reads "Mark: dot each card that meets a basic need on
  your picture row" and the need mat is dropped from E8 (or d060 and the student page use the mat and drop the dot).
- Stage: page.

### 3. Blocking: s06-E17 (and s06-E7) have no place on the student page; s06-E4 and s06-E7 can share one mark

- What is wrong: d060 says "All dot a clue to the work (E4) and something the bakers use (E7)" and "All put a token on
  the good (E16) and on the service (E17)". The student page has only "Photo: dot a clue" and "Token on the good".
  So the E7 and E17 marks have no kept place. The key's sample for both E4 and E7 is "Points to the pie tins", so one
  dot can be credited twice, and the teacher cannot tell which dot answered which question.
- Why blocking: evidence is not kept for two scored items and one mark could score twice.
- Change: add two boxes to the student page, "Photo: circle something the bakers use" (a circle, not a dot, so it is
  told apart from E4) and "Token on the service". In E4's key, keep the pie tins as a clue only if E7 must name a
  different thing, or note that the same object may earn both only when marked twice.
- Stage: page (student page of d060), and data for the E4/E7 samples.
- E4 and E7 are unsolved by me, so they are not in `--bad`; the point is passed as `--open`. E17 is in `--bad`.

### 4. Small: s06-E4 and s06-E15 form differences

- E4: card says "point", d060 and student page say "dot". d060 says pointing counts, so the score is the same.
- E15: card says "Spoken: who is the buyer and who is the seller?"; d060 says "All point to the notebook buyer, then
  seller". Same evidence either way.
- Change: use d060's words on the cards. Stage: page.

### 5. Small: s06-E19 frame differs from day 59

- The card's frame is "I think ___, because ___"; day 59 taught "I think people work ___, because the ___ shows ___".
  The key asks only for a claim and a reason, and E20b collects the source detail, so no score changes.
- Change: print the day 59 frame on the E19 card. Stage: page.

### 6. Small: s06-E2 wording

- "How is this work like ..." uses "this work" for two scenes. A child may ask which one. Change: "How is this
  gardening like work you have seen at school?" Stage: page.

### 7. Small: s06-E3 asks two questions in one

- "Do both count as work? Why?" The key scores both together (yes for both, then the reason), which is fair. No
  change needed beyond noting it.

## Unsolved and not checked

- s06-E4 and s06-E7: unsolved. `keyread.py view` would not show the bakery print, so I could not find a clue or a
  tool in it, and I could not check that the print shows pie crusts, pie tins and a worktable as the keys say. This
  needs a look at the print (a browser or picture check). The assessment page says the teacher checked it on
  2026-12-08.
- E5 and E6 I answered from what bakers generally know and do, without the photo. They match the keys ("any
  defensible answer").
- Not checked: the full-read checks of step 6 (ledger reuse, sources, held passages), since this is a named-items
  read; standards alignment beyond what reveal shows; the other cards and day pages of the unit beyond those listed.
- Rules broken: none that I know of.
