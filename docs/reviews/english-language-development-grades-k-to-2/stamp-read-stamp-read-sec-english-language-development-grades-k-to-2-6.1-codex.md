STATUS: FAIL
RIPPLE: yes (assessment scoring, shorter schedules, teaching materials and the affected day pages need corresponding fixes)

# Section 6.1 independent read

**English Language Development, grades K to 2. Kindergarten, Unit 6, Shapes and groups. Days 139 to 160.**

The instructional sequence is coherent, and the principal assessment pictures support their intended answers. The section needs corrections to scoring, scheduling and several classroom directions before it is ready.

## FIRM faults

1. **The shorter schedules cannot run as written.** `u06-1.md:304-326,364-376,391-442,457-468`. The shorter year requires day 152's sentence cards in the first ten minutes of day 153 (`s06.md:29`, `scope-and-sequence.md:198-209`). Those minutes are already occupied by the return and host reading. The 20-minute path requires visits across days 156 through 160. The section gives ten visits on each of 157 through 159, consuming all 20 minutes before setup, listening, independent work or collection.

   **Fix.** Supply both alternate schedules in field 6. For the folded day, use five minutes for E151 and five for sentence cards and a brief E152 turn, followed by five for the host reading and E152 correction, four for partner retelling, five for individual work and six for E153. Carry the cards and mats into 153. For 20-minute periods, distribute the 30 two-minute visits across 156 through 160, for example 6, 8, 5, 6 and 5. Specify the concurrent work, remaining minutes, protected listening and revision time, final feedback and reduced response rounds. Update the alternate material and return arrangements accordingly.

2. **Item 2 can penalize the same copying mistake twice.** `u06-1.md:29-37`, `record.md:16`. The section assigns equality to D and reversal to C without the qualification in `items.csv:411`. A child who draws six squares and six triangles and accurately reports equality has made a reproduction error. The comparison is accurate for that drawing. The current section key can send that child to the wrong group.

   **Fix.** Add the following to the item 2 key and record directions. “Check the drawing against the source first. Judge later labels, features, counts and comparisons against the child's own drawing, including ties. Record a linked error once.” Keep the original six-square, eight-triangle key for an accurate reproduction.

3. **E148's illustrated response cannot be completed literally.** `u06-1.md:78`, `scene-148.md:8,12`, `items.csv:397`. The proposed answer crosses out a link from the flag to the plain mat. The supplied illustration contains no such link. The flag, two mats and empty response space are separate.

   **Fix.** Draw the adult's proposed link from the ringed flag to the plain mat before the child responds. Leave the dotted mat unlinked. Accept a crossed-out proposal with a connection to the dots, an equivalent independent drawing, or an exact dictated rejection with evidence.

4. **E157 assigns a wrong answer to the wrong error.** `u06-1.md:96`, `s06.md:106`, `errors.csv:86`, `wrongs.csv:476-477`. Two feature names without a comparison are assigned E. E describes a speaker who says *more* without naming the comparison group. A child saying “four corners, three corners” has supplied both referents and omitted the relation. That needs a different repair.

   **Fix.** Keep E for “More four-corner ones” without the second referent. Remove the additional E assignment for two feature names alone. Record that response as an incomplete comparison and probe on a fresh pair before assigning a cause. If it is retained as a separately diagnosed error, give it its own register row and repair.

5. **Day 147 retrieves a vote that did not happen.** `u06-1.md:247`. Section 5.1's class vote concerned thanking the plant helper or book helper (`u05-1.md:298-300`, `s05.md:146`). There was no music-or-movement vote to recall.

   **Fix.** Replace the opening sentence with “Recall the plant-helper and book-helper vote. Say which helper you would thank and give one reason.” Then introduce the square and circle sign choices exactly as planned.

6. **The response lesson requires a missing sorting mat.** `u06-1.md:470,473`, `mats.md:8,12`, `materials.csv:289`. The supplied mats sort by size and by dotted or plain appearance. The day 160 demonstration requires size and shape. Following the printed headings gives the teacher a different contrast from the one the repair names.

   **Fix.** Put a triangle and a rectangle heading on the reverse of the lower mat. Specify that day 160 uses this reverse side for the size-versus-shape demonstration. Retain the existing face for days 147 through 152.

7. **Two supposedly fresh response pictures repeat teaching pictures.** `u06-1.md:19,98-99,464`, `scene-160.md:12`, `bank.md:12`, `deck.md:12`, `mats.md:12`. The first response row reproduces the upright cone from the word bank. The last reproduces the three-dot rectangle from the sorting deck and mat. I compared their drawing paths directly. Only positioning and scale change. These are isolated target pictures, so there is no new arrangement to distinguish the cases.

   **Fix.** Draw a different cone resting on its side with its base visible for R160a. Give R160d a tall rectangle with a different dot arrangement. Keep both prompts, the intended features and the accepted alternate reasons. Reserve both new pictures for the response tickets.

8. **The source inventory statement is false.** `u06-1.md:505`. “No course sources table yet” contradicts the existing course `sources.csv`, including the Unit 6 records at lines 114-137.

   **Fix.** Delete that sentence and point to the existing sources file. Replace the list of pages still to make with the remaining preparation and review work.

## SOFT notes

- **Hidden target on E146.** `u06-1.md:74-75,239`, `scene-146.md:8,12`. Both partners prepare from the same upper picture. The second listener can remember the target. Judge the uniqueness of the spoken clue independently of a successful pick. A second private target would make the exchange more informative.
- **Change of audience.** `u06-1.md:286`. Six volunteers can address the class within five minutes. Make the public relay explicit for everyone else, with a private alternative. The unseen-listener exchange already gives all children useful practice.
- **One projector.** `u06-1.md:130,499`. Qualify the board-frame direction by entry point and withdrawal date. In a mixed room, distribute eligible frames privately once levels 5 and 6 have stopped using them.
- **Record design.** `record.md:14-18`. Four independent listening results and several component judgments have no dedicated cells. Add four small listening columns and a compact component checklist. This would reduce transcription pressure during visits.
- **Practice coding.** `wrongs.csv:519,523,525` uses `x` for three practice responses. The checking script explicitly permits this for ungrouped slips (`scripts/plan.py:881-898`). The exit and end-of-unit rows all have registered letters. Keep the ungrouped practice responses separate from diagnostic group assignments.
- **Header.** `u06-1.md:3` repeats the 30-minute period despite `UNIT-PLAN.md:237-238` assigning that fact to the scope and sequence. Remove the duplication when revising.

## For the layer above

- **Listening item 1d.** `s06.md:49` makes reading the strip aloud available on request. `items.csv:410` directs the teacher to track it aloud and read twice. Settle one administration rule. The supported reading approach fits the kindergarten access provisions. State exactly which words the adult reads and repeat the same rule in the section.
- **Dictation and revision.** `s06.md:72,115`, `materials.csv:317`. Ensure every child using dictation has a recorded initial message on 158 before feedback. Reserve the five late dictations on 159 for revisions. A first caption dictated during the final self-check cannot have received the promised earlier feedback.
- **Handback across grades.** `handbacks.csv:167` carries all four day 160 responses into a ten-minute return on grade 1 day 162. The item records require immediate feedback, and the grade 1 opening already allocates those ten minutes to retrieval. Reconcile the placeholder handback with an immediate response and the private record transfer.
- **Plan organization.** `UNIT-PLAN.md:288-298` calls for a merged plan for a single-section unit. This course has separate unit and section documents, both accepted by the structural checker. Resolve that convention centrally before requiring a file move.

## For the lower layers

These observations do not determine the section verdict independently.

- `d147.md:26` repeats the nonexistent music-or-movement vote. Carry the corrected helper retrieval through.
- `d148.md:42,60` should use the corrected proposed link in both rooms.
- `d153.md:24-42,64-66` needs the folded sentence-card opening. The shorter directions on `d156.md` through `d160.md` need the actual alternate visit schedule.
- `d158.md:34` saves dictation requests. Ensure an initial message exists before feedback. Preserve the useful own-drawing scoring instruction already present in `d159.md:40`.
- `d160.md:34,42` needs the shape mat and fresh response pictures. Reconcile its immediate feedback with `u07-1/d162.md:26`.

## Late leans

None for Unit 6. The school-year pack reports no late or overlapping host link within this section. The two kindergarten mathematics leans precede their use.

## Sources and sensitivity

The host mathematics records support the shape work and the four-over-six dot panel with three supplied links. The external lesson narratives support describing solid attributes and comparing collections. The section appropriately retains its ten-per-group limit. See [Compare and Sort Solid Shapes](https://im.kendallhunt.com/k5/teachers/kindergarten/unit-7/lesson-11/preparation.html) and [Count and Compare Collections](https://im.kendallhunt.com/k5/teachers/kindergarten/unit-8/lesson-2/preparation.html).

The sentence routine is supported by the [2017 design guide](https://eleducation.org/documents/1741/ELED-How_to_Design_Your_Language_Dive-1017.pdf). The [curriculum rights statement](https://eleducation.org/documents/1619/Curriculum_Tools_K2_Skills_Block_Resource_Manual-0124.pdf#page=2) specifies the curriculum license and exceptions. The [older guide linked in the unit](https://curriculum.eleducation.org/sites/default/files/curriculumtools_languagedives_072017.pdf) needs a browser check. The alternative design guide opened successfully.

I checked the [kindergarten standards framework, pages 31 and 34](https://wida.wisc.edu/sites/default/files/resource/WIDA-ELD-Standards-Framework-2020-Edition-Kindergarten.pdf) and [copyright policy](https://wida.wisc.edu/policies#copyright). The section uses the relevant mathematics language functions and treats classroom argument as review.

The home-language provisions are consistent with the experiences described in [Sonia Nieto's account](https://www.colorincolorado.org/video/advice-my-mother-ignored) and [Catalina Fortino's interview](https://www.colorincolorado.org/catalina-fortino). The family note preserves language choice in both versions. Its Spanish accents and comparison wording are correct. No required personal disclosure, family inventory, child-as-mistake example, reliance on color alone or unsafe activity was found.

## What I checked and did not check

- Read all 46 named section pieces and the section plan in the requested order. Checked the reference plans, relevant frame and scope provisions, 22 day rows, 59 item rows, 92 wrong-answer rows, 17 error entries and 44 applicable material rows.
- Parsed all 43 embedded SVGs. Checked displayed counts, shape features, comparison directions, reply targets and listening choices. The listening keys are second, fourth, first and middle. The drawing source has six squares and eight triangles. Both visit cards have the intended groups and stripe counts.
- All 22 full schedules total 30 minutes and match their recorded part allocations. The kind totals are correct. The section has approximately 1,102 counted words outside fields 3, 4 and 6, within the 1,600-word cap.
- **Gates.** Frame, sequence and unit-plan checks passed. The course-filtered plan check stopped on missing Python `markdown` after the sequence check. The full gate writes output files and was excluded by the read-only instruction.
- I did not render print pages, conduct a classroom trial, time actual children, perform a separate blind key read or complete the separate specialist sensitivity and Spanish reads. Timing recommendations are planning judgments, untested. No factual finding rests solely on memory. No files were changed.

<!-- read-hashes {"section:english-language-development-grades-k-to-2:6.1": {"courses/english-language-development-grades-k-to-2/u06-1/bank.md": "caf944acb6c75d49", "courses/english-language-development-grades-k-to-2/u06-1/build.md": "d7ff4d6d3314e16c", "courses/english-language-development-grades-k-to-2/u06-1/caption.md": "8f63166a9b5273a0", "courses/english-language-development-grades-k-to-2/u06-1/chunks.md": "ca53ebf29e913048", "courses/english-language-development-grades-k-to-2/u06-1/compare.md": "cef5b41540f86740", "courses/english-language-development-grades-k-to-2/u06-1/deck.md": "2c5944630f0d467d", "courses/english-language-development-grades-k-to-2/u06-1/family.md": "033c2d61cb0aada3", "courses/english-language-development-grades-k-to-2/u06-1/frames.md": "bb9b32351a3dd6d4", "courses/english-language-development-grades-k-to-2/u06-1/helpers.md": "391b2640ec3bd749", "courses/english-language-development-grades-k-to-2/u06-1/listen.md": "fe97105f592c9843", "courses/english-language-development-grades-k-to-2/u06-1/map.md": "cf2c3f8e97a62517", "courses/english-language-development-grades-k-to-2/u06-1/mats.md": "03dac7abee049515", "courses/english-language-development-grades-k-to-2/u06-1/opener.md": "08be227f63891baa", "courses/english-language-development-grades-k-to-2/u06-1/other.md": "46702b3c57793a3d", "courses/english-language-development-grades-k-to-2/u06-1/patch-page.md": "b2e8eab1b652030e", "courses/english-language-development-grades-k-to-2/u06-1/patch.md": "435f5db1454c083a", "courses/english-language-development-grades-k-to-2/u06-1/path-words.md": "f0bf29bffa058d64", "courses/english-language-development-grades-k-to-2/u06-1/paths.md": "2366be39489f55fb", "courses/english-language-development-grades-k-to-2/u06-1/pieces.md": "8efb3a7b9385a38c", "courses/english-language-development-grades-k-to-2/u06-1/record.md": "6c9303ca6019bb84", "courses/english-language-development-grades-k-to-2/u06-1/reply.md": "c523e2f103405eee", "courses/english-language-development-grades-k-to-2/u06-1/review.md": "93f254165a2480f0", "courses/english-language-development-grades-k-to-2/u06-1/scene-139.md": "b02f085f58e439a1", "courses/english-language-development-grades-k-to-2/u06-1/scene-140.md": "23861c6b20c7fc22", "courses/english-language-development-grades-k-to-2/u06-1/scene-142.md": "a25b357d10c3b3a8", "courses/english-language-development-grades-k-to-2/u06-1/scene-143.md": "7b0346d6ab7bfd2f", "courses/english-language-development-grades-k-to-2/u06-1/scene-144.md": "d7f89ab8686b1b80", "courses/english-language-development-grades-k-to-2/u06-1/scene-145.md": "ea2548e9c659a4a1", "courses/english-language-development-grades-k-to-2/u06-1/scene-146.md": "8a2f568d0c92ec61", "courses/english-language-development-grades-k-to-2/u06-1/scene-147.md": "b8eca81eab55a7e7", "courses/english-language-development-grades-k-to-2/u06-1/scene-148.md": "765da027f14a683c", "courses/english-language-development-grades-k-to-2/u06-1/scene-149.md": "c7e4be32a6dc9057", "courses/english-language-development-grades-k-to-2/u06-1/scene-150.md": "728ccf2742164af4", "courses/english-language-development-grades-k-to-2/u06-1/scene-151.md": "328a3795e00a8564", "courses/english-language-development-grades-k-to-2/u06-1/scene-152.md": "c666056eb0388fe9", "courses/english-language-development-grades-k-to-2/u06-1/scene-155.md": "efeb0a4c7abb22c0", "courses/english-language-development-grades-k-to-2/u06-1/scene-157.md": "39307a48e957e84f", "courses/english-language-development-grades-k-to-2/u06-1/scene-160.md": "386be2e01a4b9257", "courses/english-language-development-grades-k-to-2/u06-1/self.md": "6bc918ae66b6767b", "courses/english-language-development-grades-k-to-2/u06-1/sequence.md": "7542032812e6c9d0", "courses/english-language-development-grades-k-to-2/u06-1/sort.md": "dc066747d441f4f6", "courses/english-language-development-grades-k-to-2/u06-1/strip.md": "fb7b2f70998f6b22", "courses/english-language-development-grades-k-to-2/u06-1/tray.md": "e524851d8309a9c4", "courses/english-language-development-grades-k-to-2/u06-1/twice.md": "06f8407f78c62427", "courses/english-language-development-grades-k-to-2/u06-1/visit-158.md": "bdc3c5054ce292dc", "courses/english-language-development-grades-k-to-2/u06-1/visit-159.md": "de82869ec4439525", "docs/courses/english-language-development-grades-k-to-2/u06-1.md": "55bb493f651ed6ba"}} -->
