STATUS: FAIL
RIPPLE: none

# Library and Research Skills, grade 1
## Section 3.1, days 15 to 20

The full 25-minute sequence is coherent, and the assessment uses fresh cases. The printed materials, four teacher prompts and the shorter teaching paths need correction.

## FIRM faults

1. **`d016.md:12,51,68` and `d017.md:12,49–51,66` — The printed covers change the assessment cases.**

   Section plan lines 36–50 require *Loop* to begin with “by Jo” and *Tag* to place both maker credits above the title. The source files have that order. However, `scripts/lesson.py:3094–3101,3238–3268` extracts the heading and prints it first. I reproduced both transformations in memory. The resulting covers begin with the title, defeating the planned inverted-cover transfer.

   **Fix.** Specify that the adult assembles the printed panels with “by Jo” above “Loop,” and “Words by Kim West. Pictures by Ren Hill.” above “Tag.” Preserve these orders at home. Correct the underlying printable pieces so their titles remain in their intended positions.

2. **`d017.md:12,49–51` — The first picture can disclose the concealed title.**

   `tag.md` has no heading. The print generator supplies its filename stem, “tag,” as the heading and repeats it in the footer. The day says to reveal the close-up alone before uncovering the matching front. The untrimmed printable supplies the book's title during that first turn.

   **Fix.** Direct the adult to cut out the picture alone, excluding both heading and footer, before folding it separately from the cover and word bank. Apply the same preparation at home.

3. **`d018.md:55` and `d020.md:46` — Four spoken questions disappear from the teacher page.**

   Section plan line 30 requires the prompts to be read aloud from that page. `scripts/lesson.py:1194–1209` substitutes a short item label when an identifier follows a word without terminal punctuation. The generated text includes “Mural item X18a,” “Then item X18b,” “Picture item X20a” and “Helper item X20b.” The teacher must retrieve the questions from the separate key.

   **Fix.** Give each identifier a preceding sentence boundary. I verified that these forms expand to the complete questions and keys.

   - `Mural. [[s03-X18a]]` Keep the existing alternative cup question.
   - `Both routes. [[s03-X18b]]`
   - `Picture. [[s03-X20a]]`
   - `Helper. [[s03-X20b]]`

4. **`d015.md:78`, `d016.md:72`, `d017.md:70`, `d018.md:78`, `d020.md:69` — The shorter classroom paths do not recover five minutes as written.**

   The scope and sequence, lines 201–209, provides a 20-minute session. Day 17's two practice rounds alone contain 270 seconds of specified speaking turns. Cutting five minutes from those eight minutes leaves only 180 seconds. Days 18 and 20 suggest preseating, although their timed parts still consume 25 minutes. Day 20's assigned hand-backs already require 15 minutes before its six-minute exit.

   **Fix.** Replace the generic cuts with explicit shorter schedules and corresponding turn lengths. The following are proposed allocations in existing part order, preserving the assigned repair blocks.

   | Day | Minutes by part | Necessary adjustment |
   |---|---|---|
   | 15 | 3, 3, 3, 5, 1, 5 | Use brief descriptions and two 25-second partner turns. |
   | 16 | 3, 3, 3, 5, 6 | Use 30-second talking and delivery turns, three-second strip scans. |
   | 17 | 3, 6, 5, 6 | Use two three-minute rounds with 25 seconds per spoken move. Clear aids during the repair. |
   | 18 | 2, 1, 5, 3, 3, 6 | Shorten the search description and use 30-second teller turns. Keep all helper demonstrations and two minutes for reflection. |
   | 20 | 2, 4, 5, 5, 4 | Preseat groups, eliminate the separate switch minute, run copying alongside talk, and use 30 seconds for directions, 90 for turns, 90 for scans and 30 for feedback. |

   These allocations are arithmetic proposals, untested with children. Tighten existing prose to accommodate them within the teacher cap.

5. **`d020.md:11,46,65` — The fresh title cannot be copied exactly from the supplied word set.**

   `tree.md:9` reads *A Nest in a Tree*. `tree-words.md:9–18` supplies capital “A” but omits lowercase “a.” Two copies provide two capital A slips. Using both also exhausts that choice before the writer prompt, contrary to section plan line 91.

   **Fix.** Add a separate lowercase `a` to each shuffled set, retaining `A`, `in`, the other cover words and spare `Gate`. Keep the recognizable-title scoring rule.

## SOFT notes

- **`d016.md:35–43`.** Make the reason for credit explicit in the two-minute model. Suggested wording is “Someone made the words or picture that taught us this fact. We say where we found it.”
- **`d016.md:68`, `d017.md:63–66`, `d018.md:71`.** Tell the home adult to save the second strip and day 17 sketch. Supply a brief fallback when yesterday's work is unavailable, since the home path permits skipping a day.
- **`d018.md:57`.** Have children hold their identifying point and repeat the mime until scanned. A single simultaneous gesture is easy to miss across fifteen children.
- **Credit sections on all six days.** Original production is correctly identified, and the references are recorded in `sources.csv`. Add the relevant “informed by” references under Credit as specified in `LESSON-DAY.md:292–293`. Keep `credit: ours`.

## For the layer above

- **Printed pieces.** Resolve the cover-order and automatic-heading problems in the section pieces or shared print routine. Preserve the planned check cases and their existing item IDs.
- **`record.md:9–14`.** The record requests two day 16 look-fors through `lookfors`, but `lesson.py:3291–3337` applies that field to end items. Exit columns use `exitlooks`. Provide distinct day 16 title and writer marks alongside strip and heard evidence.
- **Day 21.** Its section plan opens the class-book work as promised. The day file is absent. The lesson checker requests hand-backs for X20c and X20d, although day 20 explicitly returns the retries and discards the checklist. Reconcile that checker expectation without retaining individual records beyond the unit.

## Late leans

The school-year pack reports four late leans, all originating in units 1 and 2. None originates in this section. Day 18's retrieval of `g1-find-in-a-book` stands as written because the contents and heading procedure is supplied locally, with a retry.

## What I checked

- Read all six days in order, both governing documents, the unit and section plans, all 38 section pieces, the two reused sunflower pieces and the relevant planning, item, wrong-answer, error, materials, hand-back and source rows.
- All 21 section items resolve, comprising four practice items, thirteen exit items and four end-of-unit items. Checked all 27 associated wrong-answer rows. Every listed dependency exists.
- All six full schedules match their section blocks and total 25 minutes. Home totals are 16, 17, 17, 18, 20 and 16 minutes. Day 19's ten stations correctly total 1,020 seconds on the full path and 780 seconds on the shorter path. The longer-turn staffing exception is explicit.
- Checked independent practice, case freshness, skill-card withdrawal, private feedback, access choices, paper alternatives, invented-case notices and sensitivity. Found no personal-disclosure demand, public correction of a child, or prohibited product name.
- Verified the robin colors and nest materials against [American Robin](https://www.audubon.org/field-guide/bird/american-robin), the hanging pouch and top opening against [Baltimore oriole](https://nationalzoo.si.edu/animals/baltimore-oriole), and the reused sunflower height fact against [Utah State University Extension](https://extension.usu.edu/productionhort/research/sunflower-cut-flower-production-in-utah).
- **Memory basis.** The anticipated slips, including register additions E, F and G, are identified as memory-based in the plans. Classroom pacing remains estimated. The species facts were independently verified.

**Gates.** Frame, course-filtered plan, unit plan, ledger, skills and six-day lesson checks returned zero failures. The full gate writes output and baselines, so I used its read-only checks and disabled browser printing.

**Not checked.** Physical pagination, actual classroom performance, rendered artwork and the unwritten day 21 page. No files were created, changed or deleted.

<!-- read-hashes {"day:library-and-research-skills-grade-1:15": {"courses/library-and-research-skills-grade-1/u03-1/d015.md": "2137e8ddcd8369ce"}, "day:library-and-research-skills-grade-1:16": {"courses/library-and-research-skills-grade-1/u03-1/d016.md": "475469deeffd892a"}, "day:library-and-research-skills-grade-1:17": {"courses/library-and-research-skills-grade-1/u03-1/d017.md": "2031e0400b551c68"}, "day:library-and-research-skills-grade-1:18": {"courses/library-and-research-skills-grade-1/u03-1/d018.md": "6053cc4b8bccf4d3"}, "day:library-and-research-skills-grade-1:19": {"courses/library-and-research-skills-grade-1/u03-1/d019.md": "540f6fce13ce2bd7"}, "day:library-and-research-skills-grade-1:20": {"courses/library-and-research-skills-grade-1/u03-1/d020.md": "f77a02eb2292b927"}} -->
