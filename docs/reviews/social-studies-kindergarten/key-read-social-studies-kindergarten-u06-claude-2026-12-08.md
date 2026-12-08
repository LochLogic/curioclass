# Key read: social-studies-kindergarten unit 6 (named items), 2026-12-08

Reader: Claude (cloud). I had not written, read, reviewed or fixed any part of this unit before.

- Run: social-studies-kindergarten-u06-20261208-1
- Items: 32 (s06-X52a, X52b, X53a-d, X54a-b, X55a-b, X58b, E1-E12, E19, E20, E20b, X61a, X61c, X61d, X61h, X61i, X61j)
- Solved cold: 30. Unsolved: 2 (s06-E4, s06-E7).
- Directions file: none. Open points from the lead: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file (/tmp/ss-sec/key-social-studies-kindergarten-u6.md), packet.md, answers.csv, and these pages through `keyread.py view`:
- u06-3/d061.md (--for the six X61 items)
- u06-3/d060.md (--for E1-E12, E19, E20, E20b)
- u06-3/pages-day59-source-cards.md (--for E19, E20, E20b)
- u06-1/readaloud-work-around-us.md (--for E19, E20, E20b, E2)
- u06-1/pages-jobs-book-davi-mina.md (--for E19, E20, E20b)
- u06-3/sheet-station-sheets-and-store-record.md (--for E19, E20, E20b)
- u06-2/readaloud-jobs-book-stall-and-ride.md (--for E19, E20, E20b)

I also wrote one helper script in _scratch/l87/tmp/social-studies-kindergarten-read-u6/ to save answers.csv.

## Result of the comparison

All 30 solved answers match the key, the steps and the samples. I found no key error, and none of the listed wrong answers would get credit under the steps.

- X52a/X52b, X61a, X61i, E1, E3: work counts paid or not. The keys and wrong answers A/I fit the Work Around Us definitions.
- X53a-d: know/do/use. Each row has exactly one right picture, and the wrong-answer rows match the mix-ups a child would make.
- X54a/b, E8-E10, X61c, X61j: needs and wants. The keys are context-based and the needs/wants split is clear.
- X55a/b, E11, X61d: the limit. Each key asks for the limit, never the preference. X58b scores only the reason, and the key says the limit is scored in X58a. That clears up the question I wrote down before reveal (whether X58b needs the token limit): it does not.
- E12: open choice, and either choice meets.
- E19/E20/E20b, X61h: claim, source and detail. These match the day-59 claim frame and the source cards.
- E2: the key's answer (a classroom action) and my answer (a school job such as caring for plants) both meet the steps.
- E5/E6: my general-knowledge answers (dough and baking knowledge; rolling and shaping crusts) match the keys.

## Faults

1. **Blocking (page): the key sits on the same page as the cards.** The page is courses/social-studies-kindergarten/u06-3/cards-day61-fresh-tries.md and covers every X61 item. Reveal listed it as held back because it prints an answer, and it holds both the card stems and a "Key (teacher)" section. The other exit card pages keep their keys in a separate teacher-only file ("The key for these cards is in key-exits-54-56.md (teacher only)"). This one is a cards page that is printed and used with children, with the key on the same page, so a key could go out with the cards. Kindergartners will mostly not read it, but I am not sure it never reaches a child's hands, so by the rule it is blocking. The stage that made it is the page.
   Suggested change: move the "## Key (teacher)" section into a teacher-only key file (for example key-cards-day61.md, following key-cards-62-63.md). Add the line "The key for these cards is in key-cards-day61.md (teacher only)." I filed this as a unit-level --open point, not --bad on the items, because the stems and keys themselves are right.

2. **Small (data): the X61c steps name a different card from the stem.** The steps in the data say "not the badge", but the stem and the page key say "a sparkly rain sticker" / "not the sticker". The teacher can tell which card is meant, so no score changes. The stage that made it is the data.
   Suggested change: in the X61c steps, change "not the badge" to "not the sticker".

3. **Small (data): no printed page for the X61 items in the packet.** The packet showed no "printed on" for X61a/c/d/h/i/j, and the page the items print on (cards-day61-fresh-tries.md) was not in the viewable list, only in reveal's held-back list. d061.md's student page is only a sketch: "Scored from the work you handed in. Write nothing here". The six items were still solvable from their stems. The stage that made it is the data.
   Suggested change: set the printed-on page for the X61 items to cards-day61-fresh-tries.md once its key is split out (fault 1).

4. **Observation, not filed: E19 already records the card for E20.** The teacher scribes the E19 answer beside the card the child picks, so the E20 answer ("which card helped you decide?") is partly recorded during E19. Nothing is scored twice, since E19's steps need only a claim and a because-reason, so this is not a fault.

## Unsolved and not checked

- **s06-E4 and s06-E7 were unsolved.** Both are pointing items on the withheld Russell Lee photograph (LoC fsa.8b23599). No image or description was in the packet or any viewable page. The keys name pie crusts, pie tins and a worktable. I did not check that the print shows these. The page puts that check on the teacher before day 60, so it remains a **browser check** against the Library of Congress record. E5 and E6 were answered from general baking knowledge and did not depend on the image.
- This was a named-item read, not a full read, so I did not run the step-6 checks (ledger reuse, source rows, early printing of held material).
- I did not open the day pages (d052-d059) or the teacher keys beyond what reveal showed, except cards-day61-fresh-tries.md after reveal, to check fault 1.
- I broke no rules, ran no git, and edited nothing in courses/, data/ or scripts/.
