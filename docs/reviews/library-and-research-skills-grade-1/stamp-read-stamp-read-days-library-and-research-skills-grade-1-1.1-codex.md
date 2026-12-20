STATUS: FAIL
RIPPLE: none

# Grade 1 Library and Research Skills, section 1.1, days 1 to 6

## FIRM faults

1. **`d002.md:12,35` | Too few skill cards for paired practice.** Day 1 prints one skill card for the room (`d001.md:12`). Day 2 says to reuse the cards and requires all 15 pairs to hold one simultaneously. `materials.csv:4` specifies one per pair, and `u01-1.md:106` requires both drawing rounds with the card in hand.

   **Exact fix.** Replace “Reuse the private record and skill cards” with “Reuse the private record. Print 14 more skill cards. Give each pair one.”

2. **`d002.md:33-47,65-67` and `d003.md:31-51,69-71` | The shorter teaching path does not fit.** The scope and sequence (`203-205`) provides for approximately 20-minute sessions. Both days already allocate 20 minutes after their five-minute warm-ups. Shortening posting or fetching cannot recover five minutes while retaining kindergarten retrieval. On day 2, the two practice rounds take exactly eight minutes, including all 15 visits per round. The two exit rounds consume six more.

   **Exact fix.** Supply complete shorter schedules in the existing part order. For day 2, use **3, 7, 5, 5 minutes**. In each 210-second practice round allow 10 seconds to name, 40 to draw, 20 to scan, 10 to reveal, 120 for visits and 10 to switch. For each exit allow 45 seconds for the independent mark, 90 for partner turns and 15 for collection. Preplace the returned slips face down. For day 3, use **3, 3, 3, 6, 5 minutes**. Keep the entire six-minute return slot. Cost the exit at 60 seconds for reading and choice, 90 for telling, 45 for sketching, 90 for explaining and 15 for collection. Preserve both independent responses.

3. **`d004.md:65-69` | The home inquiry omits the child's finding.** The child draws prior knowledge, a wonder and a search target. The adult then looks at “the new drawing,” although nobody has asked the child to make it. The goal in `days.csv:5` requires each child to check a know and draw a found fact. The section plan explicitly requires that drawing at `u01-1.md:132`.

   **Exact fix.** Replace the six-minute Share directions with “Unfold the first drawing. Circle a match, add a change beside it or leave it alone if the book cannot settle it. Have your child draw one fact the book showed and name the book. Take turns naming one change for next time.”

4. **`d006.md:38,42` | The common-miss rule reaches only the second repair block.** The first block directs everyone outside the fact and wonder groups to sort at seats. Only the subsequent book-corner block says to include everyone above ten misses. `u01-1.md:58,160` requires whole-class repair for a common miss in either block.

   **Exact fix.** Move “Over ten misses? Include all.” to the beginning of the first repair block and replace it with “In either block, include everyone for a miss shared by more than ten.” Retain the independent rematch and the existing five-minute repair allocations.

## SOFT notes

1. **`d002.md:12,45-47`.** The generated drum ticket has one name line above both prompts. Cutting it apart leaves the second reminder unidentified. Mark both halves with the same private seat code before distribution.

2. **`d003.md:45`.** Make the whole-class umbrella comparison explicit before concentrating on the return group. The section plan asks everyone to distinguish the statement from the question and the teacher to check every gesture.

3. **`d004.md:73`.** The combined lesson preserves the five-minute opening and the substitute hand-back. Spell out that the teacher checks every height jot, keeps the skill card hidden and retrieves the labeled bin during the first 30 seconds of reading. The section plan supplies these details.

4. **`d004.md:59-69` and `d006.md:56-65`.** Add a short spoken reminder that the practice scenes are invented. The classroom versions already carry it. The parent receives a separate view.

5. **Credit blocks on all six days.** Original authorship is identified correctly. Add short “Informed by” references for the factual background recorded in `sources.csv:2-8`, following `LESSON-DAY.md:292-293`. Keep `credit: ours` and trim other teacher prose where necessary to stay within 375 words.

## For the layer above

- **Private record, `record.md:9-16`.** The instructions promise separate day 2 and day 3 spaces. The generator (`scripts/lesson.py:3300-3312`) produces one combined column for each because the header lacks `exitlooks`. Add `exitlooks: 2;3`. This produces separate columns for X2a, X2b, X3a and X3b. Preserve the separate Heard and Draw columns.

- **Error D, `errors.csv:15`.** The register describes choosing a story for a question about snail movement. The generated keys also append that description to *Pumpkin Seed Parade* and *Clock Takes a Nap*. Generalize the register wording to “Chooses the made-up story for a fact question because the topic matches.” Keep the item-specific wrong answers and the existing letter.

- **Short assessment, `s01.md:44`, `d005.md:45,67`.** Thirty 14-second turns consume all seven minutes. Carrying over the prescribed 30 seconds to start and finish produces 20 minutes 30 seconds overall. Specify whether that overhead moves into setup and cleanup. Otherwise authorize 13 seconds per seat plus 30 seconds of overhead. Preserve collection before the reveal and every child's private reason.

- **Short response, `u01-1.md:157-161`, `d006.md:26-50,69`.** The two five-minute repairs, five-minute self-check and five-minute retry already consume 20 minutes before returning work or switching. Shortening switching alone cannot deliver a 20-minute version. Reconcile the shorter-session expectation with the protected response allocations above the day layer.

- **Print defaults.** `DEFAULTS.md:8` specifies 18-point student type. `scripts/lesson.py:1060,1073` sets standard student pages to 14 points, large print to 18 and slips to 12. Check the shared grade-band print settings before release. This is a generator issue, outside the day files.

## Late leans

- **`g1-story-or-fact-book` → `ela:e1-stories-and-information`** stands as written. Day 3 teaches the distinction directly using both sunflower books.
- **`g1-what-i-know` → `ela:e1-shared-research`** stands as written. Day 1 models the sheet and day 2 supplies guided practice.
- **`g1-what-i-know` → `science:s1-parent-offspring`** stands as written. The animal-parent connection is deferred to unit 4. Day 4 has independent host and sunflower options.

The remaining late lean belongs to unit 2.

## What I checked

- Read the rules, lesson-day specification, section and unit plans, applicable scope and sequence, all six days in order, all 45 supporting pieces and the relevant ledger rows.
- All 14 item IDs resolve. The four retry masters reproduce their assigned stems exactly. The six full schedules total 25 minutes each. Home schedules total 20, 21, 22, 20, 25 and 20 minutes respectively. Teacher, student and home prose counts are within their caps.
- Checked the progression from modeled sunflower work through the leaf, drum, seed, anonymous-note, snail and clock checks. The reserved cases remain distinct. I found no printed child-facing answer key, required personal disclosure or child presented as the mistake.
- Verified the factual examples against [sunflower height](https://extension.usu.edu/productionhort/research/sunflower-cut-flower-production-in-utah), [leaf color](https://harvardforest.fas.harvard.edu/education-opportunities/classic-outreach-resources/autumn-foliage-color/leaf-science/leaf-process/), [drum vibration and sound](https://www.acs.psu.edu/drussell/demos/membranecircle/circle.html), [sun position and shadow length](https://scied.ucar.edu/activity/sunshine-shadows), [tree-root anchorage](https://extension.colostate.edu/resource/understanding-tree-roots/), [snail movement and slime trails](https://ipm.ucanr.edu/home-and-landscape/snails-and-slugs/) and [mechanical clock parts](https://hk.heritage.museum/en/resources/e_materials/masterclock.html).

**Gates.** `frame.py check` passed with zero failures. The school-year pack ran. The day-shape report flagged only day 10, outside this read. The full gate writes files and the ordinary plan check lacked `markdown`. Read-only checks of the underlying plan, day and piece functions with rendering disabled found no structural failures in scope.

## What I did not check

I did not render pages, measure printed fit, judge artwork or conduct a classroom trial. The timing findings use the written allocations and arithmetic. The anticipated errors are the plans' memory-based examples, with no independent classroom evidence established here. No files were changed.

<!-- read-hashes {"day:library-and-research-skills-grade-1:1": {"courses/library-and-research-skills-grade-1/u01-1/d001.md": "a3ff2342f03b7268"}, "day:library-and-research-skills-grade-1:2": {"courses/library-and-research-skills-grade-1/u01-1/d002.md": "1a4a3e1018aba0a2"}, "day:library-and-research-skills-grade-1:3": {"courses/library-and-research-skills-grade-1/u01-1/d003.md": "a28c01e1bf68fe7d"}, "day:library-and-research-skills-grade-1:4": {"courses/library-and-research-skills-grade-1/u01-1/d004.md": "4a0adf4a6e72be9b"}, "day:library-and-research-skills-grade-1:5": {"courses/library-and-research-skills-grade-1/u01-1/d005.md": "35d5314e0842f812"}, "day:library-and-research-skills-grade-1:6": {"courses/library-and-research-skills-grade-1/u01-1/d006.md": "96bbe324580efbd5"}} -->
