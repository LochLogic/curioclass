STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 121-123

I read days 121, 122 and 123 in order, including teacher, student, home, preparation, support and hand-off instructions. I checked their practice and exit rows against the associated pictures, materials and neighboring days. The ordinary exits are taught and use fresh cases. The shortened day 123 substitutes a different all-student check without an item row. The separate day 123 sequencing fault is counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d123.md:45–49 | FIRM | lost | Without day 122, children answer the Together check by pointing to the mat corners kept in. The only cited row, `s12-P123-2` at items.csv:651, asks which book pile waits. No unit 12 item asks for the alternate mat response or supplies its look-for. LESSON-DAY.md:54–56 and 291–294 require every student question to have an item row. The shortened path replaces the required all-student check with an unrecorded one. | Add `s12-P123-7` and its wrong-answer row as specified below. At line 45 use that item only when day 122 was omitted, and use `s12-P123-2` otherwise. Preserve the finger scan and realignment response. |
| d121.md:37 | SOFT | handoff | The E120 return contrasts “Build it” with two rows and a builder but does not explicitly tell every child to mime both moves and the ask, as u12-2.md:61 and handbacks.csv:120 specify. The print instructions still provide a collective replay and a small-group repair. | End the one-minute contrast with “Everyone mimes spreading the first row, adding the next and turning to the builder.” Keep the rechecks in their existing first minute. |
| d121.md:31,43 | SOFT | content | The model calls for a puppet without identifying it among the named materials. The supplied loose person shapes are sufficient for the role. | Add “Use a loose person shape as your puppet” to Before class. |
| d122.md:54,62 | SOFT | content | Partners are told to choose different rows so none is missed immediately before the solo clay problem. The already-supplied row makes the solo situation different, but the decision is heavily cued. | During the partner delivery, have partners choose a route and trace its effect. Reserve the three-row arrangement and the need to work around a previous delivery for independent practice. |
| d123.md:37–41,61 | SOFT | handoff | A missing shared target on E122 has no explicit repair direction. The goal is required by items.csv:610, although the named errors A, B and E concern actions, help and comparison. Children have a repair slot and the saved card, so this does not meet the hard-fault threshold. | Include “For a missing target, point to the result both readers want” in the existing card replay and add the same option to the snack-group coaching line. |

Counts: 1 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 121 | 0 | 2 |
| 122 | 0 | 1 |
| 123 | 1 | 1 |

Data fixes for the lead:

- Add the following `items.csv` row, using the existing column order. Retain the original book item and all exit rows.

```csv
s12-P123-7,12,12.2,123,practice,7,~CASEL.Responsible Decision-Making.5,careful,,teacher,Which mat corners stayed inside the stack?,The corners that line up with the mat underneath.,,,spoken,,Needed for has it: Point to corners that do not stick out after the edges are aligned. Accept any correctly indicated aligned corner.,Shown: Points to an aligned corner. | Not yet seen: Points to a corner sticking out. (x),,1,g1-rds-careful-thinking
```

- Add the corresponding `wrongs.csv` row.

```csv
s12-P123-7,Points to a corner sticking out.,,,x,Identify a corner kept inside the stack by aligning the mat edges.
```

For the layer above: none beyond the day 123 I2 correction already counted in the section report. No change to the days.csv goals, minutes, assessment requirements or unit plan is needed.

Checked / not checked:

- **Day 121.** Retrieval at lines 37–39 returns the day 60 goal and first step. Together at 43–51 checks every point and demonstrates the consequence. The independent pocket case at 63–65 gives three minutes with a named bag-plan group. Lines 67–71 and 95–97 provide the individual exit and its return.
- **Day 122.** Lines 38–40 retrieve the earlier pause and inspect the pretend bins. Lines 44–48 check the next move and replay a missed step. Lines 60–62 give three minutes of independent delivery work with the easel group named. Lines 64–68 and 92–94 carry the individual snack plan into day 123.
- **Day 123.** Lines 37–41 retrieve a first move and compare the saved result. Lines 43–49 contain a genuine teacher response to every point, subject to the sequencing correction above. Lines 59–61 give an independent envelope case, a separate recall response and a named snack or easel group. Lines 63–67 and 91–93 carry E123 to day 124.
- **Exit X121.** Taught at d121.md:43,55,65 through comparing the target with actual contents and checking beyond one pocket. Checked the spoken scene, covered practice work, student frames, table and pocket materials, loose shapes and viewx121.md:7–13. The stands contain no preassigned brushes or inspection marks.
- **Exit X122.** The shared target, ordered actions, helper and comparison are taught at d121.md:43,55 and d122.md:44–54. Checked the saved goal card, practice frames, job pictures, spoken scene and viewx122.md:7–13. The snack area supplies neither a completed plan nor its quantity.
- **Exit X123.** The advance decision and benefit are taught at d121.md:45–51, d122.md:54–62 and d123.md:45–61. Checked the book task, envelope prompt, table recall, frames and viewx123.md:7–13. The separate portraits and wide drawing do not show a carrying strategy. The shortened route retains the book task and the earlier home example.
- **Timing.** Day 121 totals 5 + 3 + 4 + 2 + 3 + 3 = 20 minutes. Day 122 totals 5 + 2 + 4 + 2 + 3 + 4 = 20. Day 123 totals 5 + 2 + 5 + 2 + 3 + 3 = 20. Each first cut saves two minutes without removing the solo pull, exit or return. Home paths total 15, 16 and 15 minutes.
- **One adult.** Fifteen simultaneous pairs require 2 × 45 = 90 seconds per exchange. Two exchanges plus 60 seconds fit four minutes, and three plus 30 seconds fit five. Thirty single-cue scans at three seconds each take 90 seconds. The day 121 opening allows 20 + 4 × 10 = 60 seconds for opening and rechecks. Day 123's full opening totals 30 + 10 + 90 + 30 + 40 + 90 + 10 = 300 seconds. Marking totals 30 × 20 = 600 seconds on days 121 and 123, and 30 × 30 = 900 seconds on day 122.
- **Hand-offs.** Checked day 120's retained bag plans, the E121 and E122 returns, day 124's sorting or clay repair, the weekly E118 return and the combined weekly response against handbacks.csv:118–123.
- **Access and safety.** The stories are fictional, responses may be private, the record tracks steps, and no personal disclosure is required. The printed scenes involve paper substitutes. Student-page counts were 38, 36 and 42 words. The remaining prompts and materials are read or signed aloud. Kit 21 permits 480 teacher words in 20 minutes. The measured counts were 470, 429 and 423.
- **Mechanical checks.** Both day-shape reports had no in-scope failure. The frame check passed. The full lesson check stopped on the sandbox temporary-directory restriction. The scoped checker with printing disabled reported zero failures and one informational day 123 number note. Printed fit and actual classroom performance remain unverified.
- Sources were the named repository files and original materials. No external source or memory-derived factual claim was needed for this read. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:121": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/d121.md": "f0708bcf44d64488"}, "day:social-and-emotional-learning-grades-k-to-2:122": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/d122.md": "61e0398bb115339d"}, "day:social-and-emotional-learning-grades-k-to-2:123": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/d123.md": "ead18259ba96b399"}} -->
