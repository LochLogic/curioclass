STATUS: PASS
Line: ss english-language-arts-grade-1 (trusted final read)

I read all of docs/courses/english-language-arts-grade-1/scope-and-sequence.md and every scope column of all 160 rows of data/plans/english-language-arts-grade-1/days.csv. I judged them against frame.md, the course's rows in frames.csv and course-list.csv, the 31 grade 1 rows of data/progressions/ela.csv (ela-excluded.csv has no rows), the course DEFAULTS.md and the CCSS file. The structure holds. Units, spans, totals, checks, responses, cycle and lesson placement, cross-subject dates and the evidence budgets all agree and add up. The read found four FIRM faults. In each one, the two files of the scope's home disagreed with each other or the scope left out something the frame places. All four are fixed in the scope's home. After the fixes, the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 38 and 88 | FIRM | scope and days.csv contradict | The notes say SL.1.1a to c are "scored from the discussion records on days 61 and 88". The scope's contract (and days 32 and 33) put the SL.1.1/SL.1.3 record in the six five-child groups on day 33. Day 61 has no SL.1.1 code, and day 88 cites itself. | In both notes, the sentence now reads: "SL.1.1a to c on this row are discussion practice, not scored from the cycle sample; the SL.1.1 and SL.1.3 record is the day 33 discussion observation." |
| scope-and-sequence.md:63 and :100; days.csv day 35 | FIRM | scope and days.csv contradict | The text record says g1-u2-03 is read "Whole on 36", and line 100 says days 36 to 48 read the tale. But days.csv day 35 lists g1-u2-03 as a topic read under its whole-at-first-reading rule, to set story against information. | The record now reads "Whole on 35 beside the sky information, rereads 36 through 48". Line 100 now says day 35 reads the tale whole as the story beside the information, and days 36 to 48 return to it. |
| scope-and-sequence.md:70; days.csv days 145 and 146 | FIRM | scope and days.csv contradict | Days 145 and 146 read g1-u4-03 for "why plants need birds" and "why animals need birds". The scope's record describes g1-u4-03 only as protection articles, placed on 131, 141 to 142 and 144. | Role now reads "...protection articles, with plant and animal pages on why birds are needed". Placement adds "plant page 145, animal page 146". |
| scope-and-sequence.md:120 and :138; days.csv days 82, 96, 102, 127, 138, 144 | FIRM | frame not carried | The frame's units 3 and 4 (Cory, 2026-11-24) place spaced review: two e1-word-relationships touches in unit 3, two more in unit 4 spaced from those, and e1-sentences conventions in unit 3 writing and in unit 4's opinion writing. Neither the scope nor days.csv placed any of it. | Notes added (review, not new ownership): word-relationship touches on 82, 96, 127 and 144; sentence conventions on 102 (beak draft) and 138 (opinion draft). One sentence in each unit's scope section names these days. |
| scope-and-sequence.md:57-73 (text record) | SOFT | stale status | The record says texts are "unwritten" with lengths pending. data/plans/ela-texts.csv now shows them written on 2026-11-19, with word counts (for example g1-u1-01 at 433 words). These are status lines only; no placement or teaching depends on them. | Lead: refresh the status column at the next scope edit. |
| days.csv days 73 and 152 | SOFT | precision | The frame wants W.1.6 to record "a publishing choice made with a peer". The days say each child chooses "alongside peers" or "collaboratively" but don't name the peer choice as its own entry. | Leave for the unit 4 and unit 2 plans to name the entry. |
| days.csv day 85; scope :118 | SOFT | weaker route | The frame has each child pick a menu entry or icon on a shared device, or direct the teacher, with paper as the alternate route. Days.csv makes the printed screen the main route and the live page "if available". | For the unit 3 plan. |
| days.csv days 116 to 118; scope :171 | SOFT | code precision | The contract counts silent-e evidence on 116 to 118 toward RF.1.3c, but those rows code only RF.1.3d/e/f (day 118's note does say "toward RF.1.3c"). | Optional: add RF.1.3c to those rows at the next edit. |
| days.csv days 150 to 152 | SOFT | code precision | No assessed row lists the parent L.1.1, though day 152's note says the combined 150 to 152 record completes L.1.1a to j. | Optional: add L.1.1 to day 152. |
| days.csv day 61 goal | SOFT | wording | "then read the discussion record" is left over from the old claim that SL.1.1 is scored on 61. | Optional wording trim. |
| scope-and-sequence.md:204 | SOFT | precision | The fold 45 into 46 says "keep ... the receiving sample", but day 46 is not a sample day (the samples are on 43 and 48). | Optional: drop "and the receiving sample". |

Counts: 4 FIRM, 7 SOFT.

For the layer above: none.
For the layers below:
- s04/u04-6 already name the plant and animal pages under g1-u4-03 on 145 and 146. The scope record now matches them.
- The unit 2 and unit 4 plans should name each child's peer publishing choice for W.1.6 as an entry.
- The unit 3 plan should give each child a shared-device menu or icon choice (or a direction to the teacher), with paper as the alternate route, as the frame describes.
- Section and day plans for 82, 96, 102, 127, 138 and 144 need the newly placed spaced-review touches.

Checked:
- Days 1 to 160 run with no gaps. Kinds and assess values are valid. Stretches 1 to 4 and C match the scope's units. school_day is blank because the course meets every day.
- Unit spans 33+42+41+38 = 154, plus checks 76-77 and 158-159 and responses 78 and 160, gives 160 days, matching frames.csv (4 units, 160 days, 120 minutes, 5 a week, 32 weeks). Weeks: unit 1 is 1 to 7, unit 2 7 to 15, check 1 week 16, unit 3 16 to 24, unit 4 24 to 32, check 2 week 32.
- Topic lessons: 31+40+39+36 = 146. One split (127/128) and seven response days (9, 20, 49, 62, 89, 107, 130) give 154. Foundations: 130 lessons plus 8+7+6+3 = 24 consolidation days gives 154. Cycle and lesson numbers match their days, and the sample lessons (30 to 60 by fives, 65 to 95, 100 to 130) fall on the named days.
- Unit loads: 8+10+13+2, 15+12+13+2, 10+17+12+2 and 10+1+10+17 each match their unit's days.
- Budgets: unit 1 rotation is 6x5 = 30 minutes a day over 5 days, 30 children; word groups are 3x5 children at 6 minutes on 29 and 30. Day 33 is 6x5 = 30 minutes inside 40; day 75 is 6x4 = 24. Unit 3 is 10x3 = 30 minutes over 3 days; unit 4 is 5x3 = 15 minutes over 6 days. Course-check days: 60+9+15+30+6 = 120. The 100-minute contingency: 45+55, and 45+9+10+30+6 = 100. Folds: 10x120 = 1,200 of 19,200 minutes, leaving 18,000 over 150 meetings.
- Codes: every code exists in the CCSS file. Every owned code (31 rows) is placed and assessed (L.1.1 by its lettered parts). No other grade's codes are used. Nothing is excluded at grade 1. There are 29 distinct assumed rows, all kindergarten, each retrieved on the day the table names (1, 21, 34, 79, 120).
- Cross-subject dates, read from the other courses' days.csv: science 1-ESS1-1 on school days 3 to 18, 1-LS1-1 on 20 to 43, parent-and-young on 118 to 128, check weeks 15 and 29. Social studies unit 2 starts day 18, unit 3 runs 33 to 51, check weeks 14 and 31. Math unit 2 starts day 17 and its checks fall on 93/94 and 147/148, which is 16 and 10 school days from the ELA checks.
- Facts: Dayrell, Folk Stories from Southern Nigeria (1910), Efik and Ibibio tale. Weaver girl and cowherd, Qixi. Pale Male, a red-tailed hawk nesting on a New York apartment building. The anchor count is 4 informational of 7 (57.1 percent), and the text record has 17 rows. Phonics examples check out: ou in out/cloud/found; y as long i; final y as long e (puppy); the three -ed sounds; dropping silent e without doubling. Shades of meaning use look/peek/glance and large/gigantic.
- Safety controls match the frame and progression rows: tools teacher-only with no blades; no questions about family jobs, yards or feeders; never look at the sun, with supplied observations; the digital book has no accounts or public names; non-graphic predators and injured-bird ending; never pick up wild birds; window or picture route; tradition-specific sensitivity read before the tales are used.
- sequence.py check english-language-arts-grade-1: 0 failures before and after. frame.py check: english-language-arts-grade-1 has 0 failures (note: 4 units, 160 days).

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv days 38 and 88: the SL.1.1 scoring sentence now points to the day 33 discussion observation.
2. scope-and-sequence.md text record g1-u2-03 and the unit 2 paragraph: the first whole reading is on day 35, with rereads 36 to 48, matching days.csv.
3. scope-and-sequence.md text record g1-u4-03: the plant and animal pages and their placement on 145 and 146 are added, matching days.csv.
4. days.csv notes on 82, 96, 102, 127, 138 and 144, plus one sentence each in the unit 3 and unit 4 scope sections, place the frame's spaced review of word relationships and sentence conventions.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-1": {"docs/courses/english-language-arts-grade-1/scope-and-sequence.md": "ea87abd61f8f1c3e", "data/plans/english-language-arts-grade-1/days.csv": "62dd6eccfa51f7e8"}} -->
