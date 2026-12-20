STATUS: FAIL  
RIPPLE: none

# Independent read of section 3.1, days 15 to 19

Library and Research Skills, kindergarten

## FIRM faults

1. **`d018.md:65–67` and `d019.md:70–75` | The home assessment feedback disappears.** Day 18 defers listening practice to the next visit. Day 19 bases its repair on the rabbit sketch and never returns to the koala answer. A child who drew the correct bush but answered “It naps” on day 18 can miss the assessed skill and receive no correction. This breaks `s03.md:74–81` and `u03-1.md:165`.

   **Fix.** Replace day 19's five-minute home part with the following.

   > **5 min. Try together.** Recall the koala answer. It ate leaves. Revisit the rabbit sketch if available. The bush was its resting place. For either question, practice any missed move. For a different detail, ask about tortoise food and wait for flowers. For a guess, suggest beans and listen for fruit in the giraffe book.

2. **`d015.md:75–76` | The home model reads before posing the question.** The parent reads the tortoise book before asking what it eats. Holding the question during the first reading is precisely the move that `days.csv:16` and `u03-1.md:74` require the adult to model.

   **Fix.** End line 75 after “Hold the listening card.” Replace line 76 with the following.

   > **Say.** “What does a tortoise eat?” Expect flowers. Read the tortoise book. Wait past the burrow and signal at flowers. Ask again and reread. Let your child signal and retell. Go second.

3. **`d015.md:44–46` | The search-aloud task needs a panel the teacher has covered.** Line 44 covers the pictures. Line 46 asks children to point to the burrow without reopening that panel or directing the teacher to reread during the two waves. The supplied tracking spaces are blank. `u03-1.md:147` requires pointing during the rereading, with the food concealed.

   **Fix.** Replace “Review search aloud” with “Show only the burrow. Reread for each wave.” Have the five active trios point toward the shared panel and mark their own tracking strips. Keep the flower covered.

4. **`d017.md:43–49` | The final revision allowance is halved.** The section block at `u03-1.md:108` reserves a final minute. The day reserves 30 seconds. Its three-minute first sketch, two-minute hand-back and five 90-second visits already consume 12½ of the 13 minutes.

   **Fix.** Make the overlap explicit. Replace the final directions with “Children revise throughout the last minute, including the final two visits. Reserve the last 30 seconds for longer dictation. Keep both unscored.” Retain all 30 private visits and the folded first choices.

5. **`d015.md:93`, `d016.md:91`, `d017.md:86`, `d018.md:83`, `d019.md:91` | The daily credits omit the background sources.** The original writing and illustration credits are appropriate. The wildlife references are recorded in `sources.csv:39–47`, but none appears under the daily Credit heading as required by `LESSON-DAY.md:292–293`.

   **Fix.** Retain `credit: ours`. Add “Informed by” followed by the applicable titles below, without organization names or live links on teaching pages. Trim surrounding prose to preserve the caps.

   | Day | Source IDs from `sources.csv` |
   |---|---|
   | 15 | 15A, 15B |
   | 16 | 15A, 16A, 16B, 16C, 16D |
   | 17 | 15B, 16D, 17A |
   | 18 | 18A |
   | 19 | 15A, 15B, 16A, 16B, 17A, 18A, 19A |

## SOFT notes

- **`d015.md:40`.** The supplied tortoise book has no printed caption saying “It eats flowers.” Say “I could write ‘It eats flowers’” or demonstrate writing that caption.
- **`d016.md:11–22`.** Specify two copies of the cloud and drum marks per pair, one for the spines and one for the bins. The cutting master's teacher note permits copying.
- **`d019.md:46–50`.** Put the one-third threshold before both repair groups so it clearly governs A and B. Carry forward the section's instruction to take B first when larger.
- **`d019.md:60`.** Replace “air and fish guesses” with “Coming up for air tells another fact. Fish was a guess.” Preserve the distinction between errors A and B.
- **All five Shorter or longer blocks.** Presetting materials is plausible, but the blocks give no time saved. Name the shortened settling allowance and protect the independent response time. The day 19 exit is especially tight at 75 seconds for scanning and 45 seconds for collection.

## For the layer above

- **Day 17.** `s03.md:53` allocates 2, 4, 10 and 3 working minutes, plus settling and collection. `u03-1.md:106–109` allocates 3, 3, 13 and 6 minutes with transitions embedded. The day follows the section exactly. Reconcile the plans while preserving the five-table caption work and the two-minute hand-back in `handbacks.csv:24`.
- **Day 19.** `s03.md:76–81` specifies five minutes for reflection, nine for reteaching and retry, and three for collection. The section and `days.csv:20` specify four, eleven and two respectively. They also give the manatee retry five independent minutes. Reconcile this upstream.
- **Print generation.** `DEFAULTS.md:8` requires 18-point kindergarten print. `scripts/lesson.py:1060,1073,2302–2303` sets standard student text to 14 points, tickets to 12 and the separate large-print student view to 18. Address this in the shared generator. I did not measure rendered pages.

## Late leans

- **`k-listen-and-retell` → `ek-shared-research` | (d) Stands as written.** Day 15 teaches the move independently in week 15. The rabbit inquiry works without ELA, whose optional trees research begins in week 16. The unit 1 warning falls outside this section.

## What I checked

Read all five days in order, all 13 section pieces, the four borrowed pieces, both plans, course defaults, relevant ledger and hand-back rows, and adjoining hand-offs.

| Day | Class minutes | Home minutes | Teacher words | Student words | Home words |
|---|---:|---:|---:|---:|---:|
| 15 | 25 | 15 | 374 | 23 | 130 |
| 16 | 25 | 16 | 371 | 25 | 136 |
| 17 | 25 | 16 | 373 | 30 | 141 |
| 18 | 25 | 15 | 351 | 19 | 128 |
| 19 | 25 | 15 | 373 | 19 | 139 |

All 25 referenced items resolve uniquely. All have keys, look-fors and samples. I checked 37 wrong-answer rows. The five classroom schedules match their section blocks. All declared dependencies exist.

The exit passages and koala assessment remain distinct from teaching cases. The day 18 walk allows 450 seconds for 30 responses and 150 seconds for movement and longer turns. The child-facing text gives away no checked answer. I found no prohibited personal disclosure, public identification of a child's mistake, product name or unlabeled invented scene.

### Outside sources verified

The animal facts are supported by the following references.

- **15A–15B.** [Desert Tortoise](https://www.nps.gov/moja/learn/nature/desert-tortoise.htm) and [Eastern Cottontail](https://dnr.maryland.gov/wildlife/Pages/plants_wildlife/Eastern_Cottontail.aspx) support the food, shelter and appearance details.
- **16A–16D.** [Giraffe](https://animals.sandiegozoo.org/animals/giraffe), [What do giraffe eat?](https://giraffeconservation.org/facts-about-giraffe/what-do-giraffe-eat/), [Zebra](https://animals.sandiegozoo.org/animals/zebra) and [Beaver](https://nationalzoo.si.edu/animals/beaver) support the practice passages and flat-tail exit.
- **17A.** [Desert Cottontail](https://www.nps.gov/whsa/learn/nature/desert-cottontail.htm) supports resting under brush and brownish fur.
- **18A.** [Koala](https://animals.sandiegozoo.org/animals/koala) supports all three assessment details.
- **19A.** [West Indian Manatee](https://www.fws.gov/species/manatee-trichechus-manatus) supports surfacing to breathe and eating seagrass.

**Memory.** Error B is identified as originating from memory in `errors.csv:31`. I treated it as a proposed diagnostic example. No wildlife finding rests on memory.

### Checks and limits

`frame.py check` passed with zero failures. `school_year.py pack` completed. The advisory day-shape report flagged the setup headings on days 15 and 16 and the combined Teach and Together heading on day 16. The written signal and guided work are present.

The full course gate writes output and was excluded by the read-only restriction. The lesson module also lacked its Markdown dependency. I independently checked the source text, references, counts and arithmetic without writing files.

I did not build or print pages, judge images, or conduct a classroom trial. No files were changed.

<!-- read-hashes {"day:library-and-research-skills-kindergarten:15": {"courses/library-and-research-skills-kindergarten/u03-1/d015.md": "22253b550b6b176a"}, "day:library-and-research-skills-kindergarten:16": {"courses/library-and-research-skills-kindergarten/u03-1/d016.md": "05ce0175d134a40c"}, "day:library-and-research-skills-kindergarten:17": {"courses/library-and-research-skills-kindergarten/u03-1/d017.md": "a34eb9183b45d8f0"}, "day:library-and-research-skills-kindergarten:18": {"courses/library-and-research-skills-kindergarten/u03-1/d018.md": "dc6d9bf0f699085f"}, "day:library-and-research-skills-kindergarten:19": {"courses/library-and-research-skills-kindergarten/u03-1/d019.md": "47411543e223535b"}} -->
