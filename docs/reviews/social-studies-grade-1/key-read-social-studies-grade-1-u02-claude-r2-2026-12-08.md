# Key read: social-studies-grade-1, unit 2 (named items), Claude, round 2, 2026-12-08

- Run: social-studies-grade-1-u02-20261208-2
- Items: 6 (s02-X15b, s02-X17, s02-X17b, s02-E3, s02-E5, s02-E5b). Solved cold: 6 of 6.
- Directions file: none. Open points given: none.
- Reader: Claude (cloud). I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. Before reveal I opened only: the job file, packet.md, answers.csv, and these pages through `keyread.py view`:
courses/social-studies-grade-1/u02-2/cards-day18-packet.md (--for s02-E3,s02-E5,s02-E5b),
courses/social-studies-grade-1/u02-2/cards-exits-14-19.md (--for s02-X15b,s02-X17,s02-X17b),
courses/social-studies-grade-1/u02-1/pages-month-and-year-strip.md (--for s02-E3),
courses/social-studies-grade-1/u02-2/cards-kinds.md (--for s02-X17,s02-X17b,s02-E5b),
courses/social-studies-grade-1/u02-2/cards-questions-sources.md (--for none).
The packet named no pictures. After reveal I read AGENTS.md, reveal.md, d015.md (teacher page), d017.md and d018.md.

## Results by item

All six of my answers match the keys in substance. No key error.

- s02-X15b: match. No fault in the item itself (see the unit point on home forms).
- s02-X17: match (the gate card).
- s02-X17b: match (the recording; the person went to Cedar).
- s02-E3: match (April 11, September 15, December 8).
- s02-E5: match (the front-sign photograph, because it could show the sign).
- s02-E5b: match in kind (letter, account, school book); I also named an object, which fits "school book".

## Faults

### Blocking

1. **s02-X17, a scored step nothing asks for.** Steps: "circles the gate photograph | does not treat Cedar's record as our school's", with wrong answer J "Cedar's photograph shows our gate." The item is a circle-only mark about Cedar's own gate; nothing asks the child about our school, so the second step has no prompt and no evidence. A teacher marking each step could record "not yet seen" and cut the score. Change: drop the second step and wrong answer J from s02-X17 (J belongs on an item that asks about our school, such as s02-E5, where it already sits). Stage: data (items.csv / wrongs.csv rows).

2. **s02-X17b, the reason rests on a label a child cannot read.** The card's only cue that the speaker went to Cedar is the printed label "a former Cedar pupil." The exit card says only "These cards are made up" aloud, and d017 does not say the cards are read aloud. "Former pupil" is beyond most grade 1 readers, and the key's reason ("someone who went to Cedar could remember") needs that fact. Change: in cards-exits-14-19.md, day 17 card, add "Read each card aloud: 'a photograph of Cedar's gate, with its date' and 'a recording of a person who went to Cedar School long ago.'" and change the label to "went to Cedar long ago." Stage: page.

3. **s02-E5b, credit for two of the five printed choices is unclear.** The paper part offers letter, object, map, building, story people tell. The key lists a person's account, a letter, a school book or a school record, and the step says "a kind ... that fits lessons." It never says whether map or building can earn credit (for example "the old building shows the rooms where lessons were"). Teachers could score the same answer differently. Change: add to the s02-E5b answer: "A building or map earns credit only with a lessons link, such as the rooms where lessons were; a map of the yard alone does not." Stage: data (item key).

### Unit-level point (blocking, given with --open)

4. **The At home forms are different items.** d015 at home for s02-X15/X15b: "Draw two sources for one question" (no yard, no photographs). d017 at home for s02-X17/X17b: "Draw a photograph and a person talking ... circles one for a question you ask" (no Cedar, no gate, no lessons question). d018 at home for s02-E5: a photograph and a letter, not the lunch recording about another school, so wrong answer J cannot arise; s02-E3 and s02-E5b have no home form. A home child is scored on a different task than the one keyed, so only one printed form is not used. This looks like a course-wide pattern, so it needs the lead's ruling: either home forms copy the class cards' wording, or home marks are kept apart from these items. Stage: page (day At home sections), possibly section plan.

### Small

5. s02-X17 stem calls the left card "a dated photograph of its gate"; the printed card says "a drawing of a school gate ... a date in the corner" and never labels it a photograph. The answer is the same card. Change: on the card, "a photograph of a school gate, with a date in the corner." Stage: page.
6. s02-E3 stem, key sample and d018 say "a music day"; the packet card has only music notes and "December 8," while the other two cards carry their event words. Change: packet card text "music day, December 8." Stage: page.
7. s02-E3 has no "printed on" page in the packet although it prints in cards-day18-packet.md, item 3. Stage: data.
8. s02-X17 and s02-E3 have path "spoken" though each is a paper mark or placement. Stage: data.
9. The packet heading says "items 1 to 5" while s02-E5b has n 7; harmless but confusing to a teacher matching rows. Stage: data or page.
10. s02-E3: a school-year reading (September first) would give September, December, April. The January-to-December strip settles it and wrong answers cover the read-order trap, so I judge it small.

## My own errors, what I did not check, rules

- No errors of mine against the keys.
- Named-item read, so step 6 (ledger reuse, sources, held pages) was not done. I opened no source rows; the Johnston photograph facts were not checked.
- I did not view any picture (none named); I did not open items.csv or wrongs.csv directly, only reveal.md.
- No rule broken. I edited nothing but answers.csv (before reveal) and this report.
