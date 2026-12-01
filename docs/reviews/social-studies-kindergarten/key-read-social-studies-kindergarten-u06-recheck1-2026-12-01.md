# Key read recheck: social studies kindergarten, unit 6 (2026-12-01)

Reader: a new, blind Claude worker for Curio Class. Brief: docs/pipeline/briefs/key-read.md, Part 1 and Part 2.

- Run: social-studies-kindergarten-u06-20261201-2
- Items: 28 (s06-X53e, X56a, X56b, X56c, X58b, X59a, E1 to E20, E20b, X61b)
- Solved cold: 28. Unsolved: 0. Exposed: 0.
- Result: fail on 2 blocking faults (s06-E4, s06-E18).

## Exposure

None. No page showed a key before reveal. The day 59 source card page prints a model claim (Puppet Pip's answer, "People work to help others, because Work Around Us shows Mr. Lund building a wall for a school"). That is teaching on day 59, a day before s06-E19, so by the job's rule it is not a give-away.

Files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; a listing of the run folder (file names only, run.json not opened); my helper folder _scratch/l87/tmp/social-studies-kindergarten-read-u6-r2/ (fill.py). Pages seen only through `keyread.py view ... --for`:

- u06-3/d060.md (E1 to E20b)
- u06-3/d061.md (X61b)
- u06-3/pages-day59-source-cards.md (E19, E20, E20b)
- u06-1/readaloud-work-around-us.md (E1, E2, E3, E19, E20, E20b)
- u06-1/pages-jobs-book-davi-mina.md (E19, E20, E20b)
- u06-3/sheet-station-sheets-and-store-record.md (E19, E20, E20b, X58b)
- u06-3/d059.md (X59a, E19, E20, E20b)
- u06-1/pairs-farm-strip.md (X53e)
- u06-2/cards-day56-goods-services-chain.md (X56a, X56b, X56c, E16, E17, E18)
- u06-2/readaloud-jobs-book-stall-and-ride.md (X56c, E13, E15, E18)
- u06-2/cards-day54-needs-and-wants.md (E8, E9, E10)
- u06-2/cards-day55-one-space-and-stickers.md (E11, E12, X58b)
- u06-3/sheet-price-tags-tokens-envelopes.md (X58b)
- u06-3/d058.md (X58b, E1), u06-1/d052.md (E19), u06-1/d053.md (X53e), u06-2/d056.md (X56a to X56c)
- u06-1/cards-know-do-use-icons.md (E5, E6, E7, X59a, X61b)

After reveal I opened AGENTS.md, reveal.md, courses/social-studies-kindergarten/u06-3/pages-day60-assessment.md, courses/social-studies-kindergarten/u06-3/cards-day61-fresh-tries.md (the held page), and grepped four rows of data/plans/social-studies-kindergarten/items.csv (E4, E18, E20, E20b).

## Invented data

- s06-E2: the child's own school job is not on any page. I invented "watering our class plant". The key ("a classroom action named") lets a teacher mark right or wrong against it.
- s06-E19 to s06-E20b: Our Store Record holds real class strokes. I imagined a record with some strokes at each station. The keys score the claim, the card named and one detail it shows, so no number from the record is needed. A teacher can mark against them.
- s06-E4, E5, E7: I could not see photograph fsa.8b23599. I judged from the caption and from E5 naming pies. My answers (pie tins, dough, oven, worktable) match the keys.

## Comparison

Every answer I gave matches its key. No item was my error.

## Faults

### Blocking

1. **s06-E4: the printed page asks a different task from the item.** courses/social-studies-kindergarten/u06-3/pages-day60-assessment.md line 28 ends "Spoken: What work is happening in the picture? Point to a clue." The item (items.csv line 196) and its key score only a point: "Mark: point to a clue that shows what work is happening." The page also leaves out "its title is not read". So one item has two printed forms, and the page puts two questions in one. A child who says "they make pies" but does not point could be marked shown from the page and not yet from the key. Stage: page.
   Change line 28 to: "The withheld photograph, read aloud with only its maker, place and date: San Angelo, Texas, by Russell Lee, November 1939, a Library of Congress print from the Farm Security Administration and Office of War Information collection; its title is not read. The teacher also reads a new caption: These people work in a bakery. No child handles baking equipment or food. Mark: point to a clue that shows what work is happening."

2. **s06-E18: the answer and the steps disagree on money that is not earned.** data/plans/social-studies-kindergarten/items.csv line 210: the answer ends "Money also comes in other ways", but the steps read "says the money comes from work | uses earn or paid". The day 56 read-aloud teaches "Some money comes in other ways too", and s06-X56c in this unit accepts "money saved or given". A child who says "he saved it in a jar" gives a true answer that the steps mark not yet, and a teacher cannot tell from the key which way to go. Stage: data.
   Change the steps to: "says the money comes from work, earned or paid; money saved or given also meets, since it came from someone's work | not that money just appears". (Or, if only work is to count, drop "Money also comes in other ways." from the answer and change the stem to "Look at the picture of the grown-up at work. Where does the owner get that money?")

### Small

1. **s06-E20 and s06-E20b share n 20** (items.csv lines 212 and 213). Two items with one number can be mixed up on the class sheet. Change E20b's n to 21, or mark it 20b in the n column if the column allows it. Stage: data.
2. **s06-E20: sample and wrongs row differ.** items.csv line 212, sample wrong is "Because people just do." while the wrong answer row reads "Names no card and says I just know." Use one: change the sample to "Names no card and says I just know." Stage: data.
3. **s06-E19: the frame is shorter than the one taught.** pages-day60-assessment.md line 88 says "Say I think ___, because ___." Day 59 taught "I think people work ___, because the ___ shows ___." Not wrong, since E20 and E20b then ask for the card. Suggest "Say I think people work ___, because ___." Stage: page.
4. **s06-E5 and s06-E6 overlap on dough.** The E5 key's "how to make the dough" (know) is close to the E6 key's "shape or roll the dough" (skill). A teacher may hesitate on "make dough" for either. The steps say they are recorded apart, which helps. Unsure it would change a mark, so I list it as small. Stage: data.
5. **s06-X61b: the day 61 student page says "A fresh try {sketch} Scored from the work you handed in."** X61b is spoken. A teacher may look for a sketch that the item does not ask for. Suggest adding "Spoken items are heard, not drawn." on courses/social-studies-kindergarten/u06-3/d061.md under that heading. Not opened as a file, only through `view`; stage: page.

## Held page check

courses/social-studies-kindergarten/u06-3/cards-day61-fresh-tries.md was held for s06-X61b. It is a teacher sheet: the teacher reads each card aloud and its key is under "Key (teacher)". No child holds it. Not a fault.

## Packet note (tool, not the course)

The packet said s06-E13, E14 and E15 print on pages-day60-assessment.md, but its copy of that page skipped their sections. The real file has them at lines 62 to 72 with the same words as the items. I solved them from the item stems.

## What I did not check

- The photograph itself (fsa.8b23599): I could not see it, and did not open the Library of Congress record. Whether the print shows pie tins, crusts and a worktable is a browser check (the page asks the teacher to check it too).
- Source rows, ledger reuse and rule 4: not part of a recheck.
- Items outside this list, including the rest of day 61.

## Rules

I broke none that I know of. I ran no git, no record, settle or accept, and edited no course, data or plan file.
