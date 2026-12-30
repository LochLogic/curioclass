STATUS: FAIL
Line: days math-grade-7 4-6

## Reader: clock (its own verdict: fail)

I read days 4 through 6 in order, the section plan and all four section pieces, the unit plan, the applicable course rules, the relevant CSV rows and the adjoining pages for paper returns. I walked the 50-minute and 45-minute classroom paths for one teacher and 30 students, including repair branches, and the one-child home paths. The classroom plans underestimate individual checks on all three days. Day 4 also overruns its guided practice, and independent work needs more provision for students who finish early. These days need a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d004.md:35-39,87; d005.md:35-39,91; d006.md:35-39,85 | FIRM | timing | Each full opening gives 120 seconds to scan two answers from every student. Even treating each answer as one large mark, 30 × 2 × 3 = 180 seconds. The prescribed opening takes 60 + 60 + 180 + 60 = 360 seconds against 300. Each short opening gives 60 seconds for one mark per student, which requires 30 × 3 = 90 seconds. That makes 210 seconds against 180. Neither calculation includes extra teacher time for modeling a common miss. | On the full path, use minute 1 for folders and the common cue, minute 2 for writing, and minutes 3 through 5 for two successive 90-second scans of large results. Have students verify and correct during those scans. On the short path, reserve 60 seconds for folders and cues, 30 for the first large result and 90 for its scan while students finish the other result and check their work. Keep the modeled repair in minutes 4 and 5 on the short path. |
| d004.md:43-47,89-91 | FIRM | timing | P4-4 has three separate factor sets. Checking both arrow starts costs at least 30 × 2 × 3 = 180 seconds per set. Even retaining the page's own 50-second recheck allowance, the full path needs 120 + 3 × (180 + 30 + 20 + 50) + 120 = 1,080 seconds against 900. The short path moves the exchange but needs 120 + 60 + 3 × 280 = 1,020 seconds against 840. Both overrun by three minutes. | Keep all three sets. Prepare the displays together. Allow 180 seconds for each scan, 10 for changing displays and 30 for immediate correction and review. Keep the two-minute quiet attempt and two-minute exchange on the full path. Keep the two-minute repair and one-minute attempt on the short path. These total 900 and 840 seconds respectively. Move confirmation of corrected starts to independent minutes 10 through 13, after the ticket retries. Even 30 corrected pairs at six seconds each leave 60 seconds for moving. |
| d004.md:51-55,91; d005.md:53-59,95; d006.md:49,53-55,89 | FIRM | one-adult | The named work runs out for students who finish promptly. On day 4, after the first five minutes of forward rows and checks, the remaining table work is one reverse calculation and its explanation. Even allowing 120 seconds for that row, 120 for explaining and 60 for checking leaves 300 seconds unused on the full path and 180 on the short path. On day 5 the final 300 seconds cover one block on an existing grid. Allowing 20 seconds to outline, 9 × 5 to shade, 30 to label and 45 to identify the factors leaves 160 seconds. On day 6 the full guided path gives 180 seconds to retrace two already established 2 cm edges backward. At 30 seconds each that leaves 120 seconds. The independent table also gives 900 or 780 seconds for two spans, one explanation and one divider. Even allowing 120 seconds per span, 180 for the explanation, 120 for the divider and 60 for checking leaves 300 or 180 seconds. The teacher's sampling is not another task for everyone. | Give early finishers work on the paper already in hand. On day 4 have them reverse and verify every completed pair, then order the factors and justify the order. On day 5 move tracing and counting all fifteen enlarged blocks into the ordinary early-finisher directions. On day 6 have students annotate both directions of each notch conversion, check the divider from the opposite end and prepare the second decomposition of the floor. Name these continuations on both paths. Keep the cued retry in minute 6 and omit the extra repetition for students returning from repair. |
| d004.md:18-19,29; d005.md:18-19,29; d006.md:18-19,29; materials.csv:2-19 | SOFT | other | The special sheets, demonstration tiles and handwritten alternatives have material rows. The ordinary folder supplies, printed exit slips and private record used throughout these days lack corresponding unit 1 material rows. The day 3 copy grid is recorded only for day 3 although it is the reverse of the returned ticket. The papers exist, so this does not prevent teaching. | Record the common supplies and printed ticket returns in the materials ledger. Include the copy grid's day 4 return and name it in day 4's folder preparation. |

Counts: 3 FIRM, 1 SOFT. Repeated findings counted once.

- Day 4: 3 FIRM, 1 SOFT.
- Day 5: 2 FIRM, 1 SOFT.
- Day 6: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- In `materials.csv`, change `copy grid` `used_days` from `3` to `3 4`. Append `Return attached to the day 3 ticket in the day 4 folder.` to its note.
- Add the following rows in the existing column order, with the corresponding material names in the day headers.

```csv
folder,1,4 5 6,desk,student,"Pencil, notebook, scrap for showing answers and grid paper. Include tracing scrap on days 4 and 6.",no
private record,1,4 5 6,teacher folder,room,One unit record for 30 students and the daily teacher key.,no
exit slips,4,4 5 6 7,private folder,student,"One numbered half slip on each of days 4 to 6. Return each in the next opening.",no
```

For the layer above: none. The 45-minute allocation in `scope-and-sequence.md:148` allows the repairs by redistributing actions within the existing parts.

Checked / not checked:

- Checked the full and short classroom schedules, the three home schedules of 35, 37 and 40 minutes, and the no-printer preparation and distribution routes. The course has no once-a-week path.
- Checked the common, smaller and second repair groups. Ten independent retries at five seconds each require 50 of the available 180 seconds. The retry checks themselves fit.
- Checked simultaneous partner turns, filing, row distribution and collection, the five-minute exits, and marking at 30 × 20 seconds = 10 minutes.
- Verified the named section sheets and earlier measuring, tracing and record pieces against the source files and relevant material rows. No unsafe handling identified.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7`. Mechanical reports, question correctness and general hand-off review belong to the other readers under the narrowed assignment.
- Timing estimates are desk walkthroughs using the brief's rates, not classroom observations. No outside source or remembered factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all three days, the section plan and its four pieces, the unit plan, the relevant course records and the earlier lessons students can draw on. I solved all 21 item rows and checked the spoken prompts, retries, home versions and drawings against their keys. Three questions give away their answers. All three exit tickets use fresh cases, and their mathematics is correct. Day 6 passes this question read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d004.md:43-47,61 and items.csv:66 | FIRM | content | The Partners question repeats the last question of `s01-P4-4`. The words “partners check” at line 47 trigger the display's answer screen (`scripts/lesson.py:2738,3143-3164`). That screen gives the complete answer, “Returning from a reduction enlarges the copy because the reverse factor exceeds 1,” before line 61 asks when the return trip enlarges the copy. The same screen also contains all three sets of table answers, although the partner check starts after the first set. This breaks lessons 1, 29 and 50. | Have everyone finish the three sets and answer the return-trip question before displaying the key. Put the **Ask.** immediately before that answer reveal in Together. In Partners, have students defend their earlier answers by pointing to a forward and reverse pair. Keep the home question before the adult checks the answers. |
| d004.md:141 and items.csv:80 | FIRM | content | The entire requested response to retry `s01-P4-6` is **55°**, printed in its own stem. A student can copy it without distinguishing a change in arm length from a change in opening. The key adds “The turn stays the same,” but the question asks only for a label. This breaks lessons 1 and 55 on the independent retry for error B. | Keep the 55° angle and tripled arms. Ask whether a proposed 165° label is correct, require the correct measure and ask how a tracing would settle the disagreement. Require the unchanged opening or equivalent overlay evidence in the key. |
| d005.md:43-49,63-65 and items.csv:50 | FIRM | content | The Partners question repeats `s01-P5-3` word for word. The expected answer is specifically about the doubled array. By then the teacher has shown the extra rows and doubled row length, compared 2 × 4 with 4 × 8, explained both factors and replayed the same array. Students still hold that array. The answer to this exact question has already been demonstrated, including on the correction path at line 47. This breaks lessons 1 and 29. | Ask the existing question during the first prediction at line 43, before corrections and the demonstration. In Partners, have students use their own tripled array to explain which count supplies each factor and compare their explanations. Accept either orientation of the array. |
| d004.md:67 and items.csv:7 | SOFT | key | The first look-for for `s01-X4` says only “Accept equivalent forms.” The private record gives each look-for a separate mark (`u01-1/record.md:14`). That direction does not identify the first piece of mathematical evidence to mark. The correct answer is present elsewhere in the row. | Make the first look-for the correct copied length, 7/5 cm or equivalent. Make the second the reverse factor 4/7 and its use to check the student's copied length. Retain the protection against charging a carried slip twice. |
| d005.md:55-59,141-143 | SOFT | content | The independent task asks how much one old square covers. The teacher gives the total and the one-ninth relationship after predictions, then directs students to shade nine cells. The page does not clearly say that students commit their block count before hearing that explanation. A student who completed the table first has already done the work. | Have students write their block count and mark its rows and columns before the comparison at line 57. At line 59 have them shade their predicted block, count its cells and correct their label after checking. |
| d005.md:71 and items.csv:8 | SOFT | key | The Meets sample for `s01-X5` describes the two rows of three squares but contains no sketch. The prompt and the first look-for explicitly require one. The scoring directions themselves correctly accept rotation. | Include a two-row, three-column tile sketch in the Meets sample alongside the product, or explicitly identify the existing text as a description of the required student sketch. |

**Counts: 3 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 4 | 2 | 1 |
| 5 | 1 | 2 |
| 6 | 0 | 0 |

**Data fixes for the lead:**

- `items.csv`, `s01-P4-6`, `stem` → “Invented for practice. A scaled copy triples both arms of a 55° angle. A classmate labels the copied angle 165°. Is that correct? Give the correct measure and explain how a tracing would settle it.”
- `items.csv`, `s01-P4-6`, `answer` → “No. The copied angle measures 55°. Aligning the vertices and one ray makes the other rays coincide. Accept an equivalent explanation that scaling preserves the opening.” Retain `compute=55` and `value=55`.
- `items.csv`, `s01-X4`, `steps` → “Needed for has it: Find 7/5 cm or an equivalent copied length. | Give the reverse factor 4/7 and use it to check the copied length. Accept equivalent forms and do not charge a carried slip twice.”
- `items.csv`, `s01-X5`, first `samples` entry → “Sketch of the copy showing two rows of three unit squares, or its rotation. The product is 2 × 3 = 6 square units. Each side halves.” Retain the existing incorrect sample.
- Raise the changed item versions and corresponding day versions. The two repeated oral questions can be fixed through sequencing without changing their existing item rows.

**For the layer above:** none. The section plan's questions can be retained by asking them before the corresponding answers are revealed.

**Checked / not checked:**

- Checked every warm-up, guided and independent item, cued retry, partner question, exit and home prompt. Checked the earlier days and retained materials for repeated cases.
- Checked `s01-X4` against the reciprocal-factor teaching in `d002.md:42-44,60-62` and `d004.md:43-55`. The fractional round trip is new.
- Checked `s01-X5` against `d005.md:43-59`. The tiled reduction is new. The correct area is 6 square units.
- Checked `s01-X6` against `d005.md:49,57` and `d006.md:43-57`. Both actual dimensions and the squared conversion are taught. The garden gives 32 m, 15 m and 480 m².
- Inspected the SVG code for the equal fraction strips, 30 by 28 tile grid and calibrated hall outline. The hall has the stated 6 cm by 4 cm spans and missing 2 cm square. The divider is unmarked. Its correct position is 3 cm from the left, and the remaining floor area is 720 m².
- Checked the source records against [Scaled Relationships](https://im.kendallhunt.com/MS/teachers/2/1/4/preparation.html), [The Size of the Scale Factor](https://im.kendallhunt.com/MS/teachers/2/1/5/preparation.html), [Scaling and Area](https://im.kendallhunt.com/MS/teachers/2/1/6/preparation.html) and [Scale Drawings](https://im.kendallhunt.com/MS/teachers/2/1/7/preparation.html). The mathematical claims are supported. The numerical settings are invented practice cases. The error register identifies D, E and H as examples from memory. No finding depends on an unverified memory claim.
- Checked display sequencing from the generator source. Did not build or inspect rendered pages. Mechanical checks, timing and handoffs were left to the other readers as assigned. No unsafe question or activity was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read days 4 through 6 in order, the section plan and all four pieces, the unit plan, the applicable course rules and CSV records, and the incoming day 3 and outgoing day 7 handoffs. The three days carry their main goals and exits. The day 6 handoff needs correction before the final read. Day 7 changes the threshold for whole-class repair and leaves no scheduled individual retry for a persistent garden error. I also found missing promises in the day 4 partner check and day 6 teaching directions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-2/d006.md:97`, `u01-3/d007.md:39` | FIRM | handoff | Day 6 promises a whole-class repair when **nearly and not yet together** exceed a third. Day 7 requires more than a third to have missed **one feature**. With 30 students and four different students missing each of C, E and H, day 6 calls for a repair because 12 missed. Day 7 gives none because no feature has more than four misses. This contradicts `u01-2.md:51` and `u01-3.md:49`. | Replace the day 7 condition with “If nearly and not yet together exceed a third of the class, model the most common day 6 repair during retrieval. Everyone else follows the written cue on their ticket.” |
| `u01-2/d006.md:97`, `u01-3/d007.md:35-53`, `handbacks.csv:7` | FIRM | handoff | The garden exit can show C, E and H (`wrongs.csv:12-14`). Day 7 has an opening repair and a five-minute group for square labels. It never names a second independent attempt for a student whose correction still fails. The group also has no direction to help an E student label the map columns, as `u01-2.md:19` promises. Unlike X3 through X5, X6 has no retry row. This breaks `lessons.txt:26,69`. | In day 7's first five minutes alone, route E to drawing and actual column labels, C to both scaled dimensions, and H to shading and labeling coverage. Add one cued independent retry in minute 6, replacing a repeated route check. Check it in minutes 7 to 9 while others finish their tables. Carry the cue in day 6 Tomorrow, the retry in the day 7 student and teacher pages, and its slot in the ledger. |
| `u01-2/d006.md:43-47` | FIRM | lost | `s01.md:103,109` and `u01-2.md:60` require the wrong and right units to be shown side by side on day 6. The page presents the 12 cm versus 12 m contrast only if many students make that mistake. When few miss, they get a pointer to the headings and the required class contrast disappears. | After students show their rows, always display “2 cm on paper represents 12 m in the hall. Writing 12 cm keeps the paper unit.” Keep the two-step retracing for many misses and the individual heading cue for a few. |
| `u01-2/d006.md:43,93`, `ledger.csv:157,182-184` | FIRM | ladder | The ledger explicitly promises to distinguish the new meaning of **scale** from the numbered row on a protractor. Day 2 used that earlier meaning (`d002.md:52`). Day 6 defines a scale drawing and gives a numerical pair, but never makes the promised distinction or explicitly defines actual length as required by `u01-2.md:137`. | In the opening explanation of the hall, say “On a protractor, a scale is a row of numbers. A drawing’s scale tells which paper and actual lengths match. Actual length is the distance in the place itself.” Retain the 1 cm and 6 m table entry. |
| `u01-2/d004.md:51-63,87-91` | FIRM | handoff | The independent table goes into a partner check. The teacher has the expected entries at line 53, but neither path tells the teacher when to give partners those answers after both students have written. The final Partners block contains no item reference or answer release. `lessons.txt:61` requires a named answer-check minute on both paths. | At the start of the final comparison, after both have written, give the table answers of 10 cm, 15 cm and 15 cm and the reverse factor 3/5. Use the same answer release in the short synthesis. Keep the earlier check of the doubling table separate. |
| `u01-2/d004.md:87-91` | SOFT | other | The short path says to drop Partners, then describes the synthesis as retaining the “moved exchange.” The earlier exchange already occurs in Together. The wording leaves the teacher uncertain which exchange to omit. | Say explicitly that the first exchange stays in Together and the later partner exchange is omitted. Use individual checking, factor comparison, the return-trip question and equipment return in synthesis. |
| `u01-2/d004.md:18-19,29,63`, `u01-2/d006.md:18-19` | SOFT | other | The day pages use “distance tests” and “hall plan” where the sheets are titled **Distances and turns** and **School hall**. The intended sheets are identifiable from the dependencies, but a teacher matching printed materials has to infer the names. | Use “Distances and turns (distance tests)” and “School hall (hall plan)” on first mention and use the printed titles in subsequent directions. Keep the existing material identifiers. |

**Counts: 5 FIRM, 2 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 4 | 1 | 2 |
| 5 | 0 | 0 |
| 6 | 4 | 0 |

The two findings involving day 7 are counted once each against the outgoing day 6 handoff.

**Data fixes for the lead:**

- In `data/plans/math-grade-7/handbacks.csv`, retain the existing X6 opening row and add `6,7,s01-X6,On your own,1,,"Minute 6 replaces a repeated route check if the correction still misses. Use s01-P7-6 for E, s01-P7-7 for C or s01-P7-8 for H. Follow the private cue for one retry. Check during minutes 7 to 9."`
- In `items.csv`, add the following proposed day 7 practice rows under unit 1.3, each with `stretch=1`, `check=practice`, `judged=key`, `code=7.G.A.1`, `skill=m7-scale-drawings` and the practice designation “On your own, minute 6. One cued retry only.” These examples are original item-level proposals. Run the item checks when entering them.

| Item | n | Stem | Answer | compute | value |
|---|---:|---|---|---|---|
| `s01-P7-6` | 6 | Invented for practice. On a map, each centimeter represents 11 meters. What actual length does 3 cm represent? Include the unit. | 33 m. | `3*11` | `33` |
| `s01-P7-7` | 7 | Invented for practice. Each centimeter on a drawing represents 9 meters. Show the actual area represented by one square centimeter as a product. | 9 m × 9 m = 81 m². | `9*9` | `81` |
| `s01-P7-8` | 8 | Invented for practice. A floor has 17 tiles. Each covers one square meter. Write the floor’s area with its unit. | 17 square meters. | `17*1` | `17` |

**For the layer above:**

- `docs/courses/math-grade-7/u01-2.md:84` should say `new_print: 2`. The backed student sheet and half exit slip are two new items under `voice.txt:7`. Day 4 correctly counts both at `d004.md:9,19`.
- Replace the E6 prompt at `u01-2.md:41` with the current `s01-X6` stem from `items.csv:9`. The section wording omits the explanation of the scale’s effect required by `s01.md:166`. The current day and CSV retain that requirement. Preserve it.
- At `u01-3.md:88`, incorporate the X6 retry and differentiated group directions described above so that the receiving plan and page agree.

**Checked / not checked:**

- Read the requested plans, pieces, lesson rules, course defaults and relevant course records. Traced the questions, models, contrasts, sentence frames, materials, shortened versions, home substitutions and exits. All 21 day-specific practice and exit IDs are present on their respective day pages.
- Verified X3, X4 and X5 folder returns, opening repairs, minute-six retries and subsequent checks against `handbacks.csv:4-6,18-20`. Verified the X6 return in day 7's opening. The judged hall practice stays with students as stated at `d006.md:55`.
- Checked the three home paths and their independent exits. Their stated totals are 35, 37 and 40 minutes. All retain their respective exit items.
- Both verbose `dayshape.py` reports passed with zero engine mismatches. The interleaving notice is informational.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py math-grade-7 4 6` check with rendering disabled returned zero failures for all three days and four pieces. Its three notes concern the kit number 21. `frame.py check math-grade-7` returned zero failures.
- Print rendering, detailed timing feasibility and independent question solving were outside this reader's assignment. No outside source was needed for the promise comparisons. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-7:4": {"courses/math-grade-7/u01-2/d004.md": "12dca3a66127e3f1"}, "day:math-grade-7:5": {"courses/math-grade-7/u01-2/d005.md": "c2c4c7e6b34490b2"}, "day:math-grade-7:6": {"courses/math-grade-7/u01-2/d006.md": "1a5da29d41f7ca53"}} -->
