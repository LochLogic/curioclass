# Key read: social-studies-kindergarten unit 5, day 51 fresh tries (Claude, read 4, 2026-12-08)

- Run: social-studies-kindergarten-u05-20261208-4
- Items: 10 (s05-X51a to s05-X51j), all day 51 exit items, spoken path, judged by the teacher.
- Solved cold: 10 of 10. Unsolved: none.
- Directions file: none. Open points given: none.
- Reader: Claude cloud agent. I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file, the packet (packet.md), answers.csv, and these pages through
`keyread.py view` (only the first with `--for`, all ten ids; the rest with `--for none`):

- u05-3/cards-day51-fresh-tries.md (`--for` all ten items)
- the day pages d041 to d051 (student sides only, as `view` showed them)
- u05-1: cards-day41-holiday-board, cards-day42-record-and-questions, cards-day44-holidays-strip, cards-exit-41-44,
  pages-king-day43, readaloud-a-thank-you-wall, readaloud-two-presidents
- u05-2: cards-exit-45-47, pages-assessment-symbols, sheet-sort-bins
- u05-3: cards-day49-pictures, cards-exit-48-49, pages-day50-hearing, readaloud-two-celebrations,
  sheet-same-and-different-chart

`view` refused u05-2/readaloud-symbols-we-ask-about.md ("may print an answer"). I did not open it until after reveal.
Because of that I solved s05-X51e, X51f, X51g and X51i from the other pages plus my own knowledge of the 1777 flag
resolution, the 1782 Great Seal, the 1814 poem and 1931 law, and the meaning of "indivisible", and said so in each
method. After reveal I confirmed that the read-aloud teaches each of those facts.

AGENTS.md was read after reveal. A helper script was put in _scratch/l87/tmp/social-studies-kindergarten-read-u5-4/
(the plain folder and -2, -3 already existed).

## Comparison

All ten answers match their keys. No mismatch, no error of mine.

| Item | My answer, short | Key | Result |
|---|---|---|---|
| X51a | token on the folded flag, Memorial Day | same | match |
| X51b | card's detail: soldiers in Galveston announced enslaved people in Texas were free | same | match |
| X51c | point to stars / sticker / sentence; one star for each state | same | match |
| X51d | all the stripes, thirteen first states | same | match |
| X51e | the law did not say what the colors mean | gave no reason for the colors | match |
| X51f | Congress, the country's leaders, in 1782 | leaders picked it | match |
| X51g | a law (1931) made it the anthem, not popularity | a law chose it | match |
| X51h | not fair; saying the Pledge is a choice / everyone gets a turn | same, either reason | match |
| X51i | one country that stays together, not split apart | same | match |
| X51j | neighbors gather every year in both | same | match |

Set checks for each item: each asks for what full credit needs and nothing more; the listed wrong answers cannot
earn credit; nothing is scored twice; each scored step rests on something taught (Thank-You Wall and Two Presidents
for X51a and X51b; Symbols We Ask About pages 1 to 4 and the sort bins for X51c to X51i; the same-and-different chart
and day 48 to 49 cards for X51j). Wording and length suit kindergarten, since every prompt is read aloud.

## Faults

No blocking fault.

Small:

1. **X51j, day goal and code (data).** The item's code is MA.K.T3.2, but the day 51 goal names only MA.K.T3.1 and
   MA.K.T1.4. The item fits day 51's purpose (a fresh try on each missed part) but its standard is not in the goal
   line. Suggested change: add MA.K.T3.2 to the day 51 goal, "(MA.K.T3.1; MA.K.T1.4; MA.K.T3.2)". Stage: data (day row).
2. **X51g, X51h, X51i, puppet cases close to the teaching puppet lines (section plan / page).** The day 47 teaching
   puppet says "The song everybody cheered at the game is our anthem", "Only children who say the words may use the
   art table" and "I can say it fast, so I know what it means". The day 51 puppets change only the setting (a fair,
   line leader, learned by heart). Same error with a new setting is allowed by UNIT-PLAN.md rule 4, and the answers
   are facts the child must recall anyway, so no score changes; but the cases are thinner than "new story". Suggested
   change, if the page goes back to a writer for any other reason: give each fresh-try puppet a new kind of claim
   (for X51g, for example, "the oldest song is the anthem"; for X51i, "it is the first words in the book, so it means
   first"). Stage: section plan, then cards-day51-fresh-tries.md.
3. **X51d, steps against the answer note (data).** The steps list "names the stripes | says first states", while the
   answer note says "all the stripes" alone meets both steps. A teacher reading only the steps could withhold the
   second step from a child who says "the stripes" without "first states". Suggested change: write the second step as
   "chooses stripes for the first states (saying all the stripes meets it)". Stage: data.

## The page held back

Reveal names u05-2/readaloud-symbols-we-ask-about.md as held for s05-X51i. It is not a teacher or key page: it is the
teaching read-aloud children hear on days 45 to 47, and page 2 reads "The words mean one country, together, not
split apart." This is teaching that comes before the day 51 fresh try by design (day 51 re-teaches then re-checks),
so it is not a giveaway at the point of the check, and I do not count it as a fault. The lead should know the hold is
the tool's caution, not a sign that a key sits in a child-facing page.

## Not checked

- This was a named-item read, not a full read: I did not do step 6 (ledger reuse search, source rows for every fact,
  held passages printed early) for the unit.
- I opened no source page. The facts (1777 and 1818 flag laws, 1782 Great Seal, 1814 poem and 1931 anthem law,
  Juneteenth line, Memorial Day and Veterans Day) I judged from knowledge and from the read-aloud's own source notes.
- I did not open the teacher key pages, d051's teacher side, items.csv or wrongs.csv beyond what reveal.md showed.

No rule broken.
