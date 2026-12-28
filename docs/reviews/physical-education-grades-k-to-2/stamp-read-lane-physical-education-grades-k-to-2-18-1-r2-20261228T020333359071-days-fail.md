STATUS: FAIL
Line: days physical-education-grades-k-to-2 191-200

I read days 191-200 in order, including their headers, teacher pages, home versions, student pages, item references, instructional dependencies and returns. The published parts, minutes, role names and `Show:` lines match the section plan. Each movement day has retrieval and a teacher response to the class demonstration. Day 199 uses the assessment exception. Day 200 has a private sort and an eight-minute independent retry. One additional hard fault concerns independent picture work that is absent from the item ledger. The section-level scheduling, staffing and blank-answer faults also prevent these pages from running as a complete sequence. They are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d196.md:54-58`; `d198.md:84`; `d200.md:57-63` | FIRM | lost | `LESSON-DAY.md:54-56,291-294` requires a data row for every student question, including practice and wrong answers to fix. The teacher checks all three independent original route choices on 196, but `s18-P196-2` asks and keys only the location of a pause. The private ribbon correction on 198 has no item row. The coached kite choice and independent flag retry on 200 likewise have no practice rows for the assigned decisions. `s18-P200-1` covers the opening movement match only. The exit rows describe different scenes and cannot stand in for these answers. | Add separate practice rows for the original route's snack, starting drink and break drink, retaining the existing gap item. Add a ribbon correction row and distinct kite and flag rows for each assigned food, starting-drink or break-drink decision. Give each the appropriate picture reference, spoken direction, look-fors and wrong-answer mapping. Reference the new IDs where the child responds. Retain the original cases and the independent flag retry. |
| `d191.md:42`; `u17-1/d190.md:77,109` | SOFT | handoff | Day 190 sends the physical reminders home. Day 191 says to march with them but does not list them in materials. The earlier promise is private recall, which can still run from the teacher's list. | Say “Recall your reminder privately while marching. Use the teacher's list for children who need a prompt.” |
| `d193.md:94` | SOFT | one-adult | “All children answer privately on one signal” is ambiguous for spoken answers. The following six 45-second visits allow nine seconds per child and can accommodate sequential one-word replies. | Distinguish committing silently on the signal from whispering once when the teacher reaches the child. Keep the existing private sign and communication options. |
| `d193.md:102-108` | SOFT | ladder | The home practice models orange and water but never explains why suitable milk can be used before play or why caffeinated soda is excluded. Both appear in the home exit. | During the eight-minute practice, briefly contrast suitable plain milk and caffeinated soda before the walk. Keep the puppet set hidden until the exit. |
| `d197.md:84-86` | SOFT | handoff | The skipped-day home alternative supplies a new route and misplaced drink, but the next step asks the parent to check yesterday's drawn coil. The replacement drawing is missing. | Add a sketch of a stopped rope beside the route to the skipped-day alternative. Ask the child to correct any loop crossing the path. |
| `d198.md:62-66,82` | SOFT | engine | The cue recall is described as preceding rope handling, but groups two through six may already have practiced with the rope. The actual observation is still unaided because the cue pictures are withdrawn. | Say “Before taking the rope at the watch” if prior practice is intended. If recall must precede all handling, gather the private cue gestures before live station practice. |
| `d200.md:39-45` | SOFT | engine | `Show: cards` names a card response, but children keep their reminders closed and respond by gesture. The teacher does scan all gestures and redirect mismatches, so the substantive check exists. | Change the day and section plan to `Show: try it on the signal`. Keep reminders folded through the scan. |

Counts: **1 FIRM, 6 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 191 | 0 | 1 |
| 192 | 0 | 0 |
| 193 | 0 | 2 |
| 194 | 0 | 0 |
| 195 | 0 | 0 |
| 196 | 1 | 0 |
| 197 | 0 | 1 |
| 198 | 0 | 1 |
| 199 | 0 | 0 |
| 200 | 0 | 1 |

Data fixes for the lead:

- `items.csv`: add `s18-P196-4` through `s18-P196-6` for the three original route choices, `s18-P198-2` for the ribbon revision, `s18-P200-2` through `s18-P200-4` for the kite decisions and `s18-P200-5` through `s18-P200-7` for the corresponding flag decisions. Use `check=practice`, `code=SHAPE.S2.2.11`, `part=fuel`, `judged=teacher`, `path=spoken`, `skill=g2-foods-energy`. Preserve independent and coached evidence separately.
- `wrongs.csv`: map those new snack, starting-drink and break-drink rows to E, F/I and G/L as applicable. Map the ribbon's misplaced milk to L.
- `handbacks.csv:316,318,320`: include the new practice IDs where feedback or the original strip is returned, distinguishing immediate practice feedback from the independent flag work returned on 201.
- Apply the timing and alternative-answer changes listed in the section report.

For the layer above: the section report identifies the shared calendar, staffing and response-preservation conflicts. The prose counts reported by `lesson.py` exceed the older 450-word default, but `scripts/lesson.py:602-606` explicitly applies the kit 21 ceiling to these files. No prose-cap FAIL was returned. Reconcile the written defaults with the current kit separately.

Checked / not checked:

- Both engine reports were clear for these ten days. The three other reported movement-engine findings concern days 73, 75 and 76. The frame check passed.
- The original lesson check stopped at temporary-file creation. The scoped text-only check returned zero failures. Its day 196 note about 45 seconds is resolved by the review directions in `d196.md:21`. Its two day 200 notes concern unwritten receiving pages.
- Checked the class-size arithmetic below. These are the scheduled observations and changes, before the unfunded extensions identified in the section report.

| Day | Counted work |
|---|---|
| 191 | 6 × (5 × 25 + 25) seconds = 15 minutes. Each observation allocates 7 + 10 + 8 seconds. |
| 192 | 6 × (5 × 13 + 15) = 480 seconds, plus two minutes of water. Exit watches use 6 × 60 seconds. |
| 193 | Each picture check uses 30 + 90 + 30 = 150 seconds. Practice uses 6 × (5 × 8 + 10) = 300 seconds, plus water. Exit uses 420 seconds. |
| 194 | Return uses 90 + 45 + 30 + 6 × 22 = 297 seconds. Practice and exit watches follow day 192's schedule. |
| 195 | 6 × (5 × 17 + 15) = 600 seconds, plus water. Silent watches use six minutes. |
| 196 | The separate review uses 6 × 65 + 30 = 420 seconds. Drawing uses 30 + 90 + 15 + 90 + 15 = 240 seconds. Both are outside the printed 30 minutes. |
| 197 | Return uses 30 + 6 × 35 + 60 = 300 seconds. Practice uses 6 × (5 × 15 + 15) = 540 seconds, plus water. |
| 198 | 6 × (5 × 30 + 30) = 1,080 seconds. Individual allocation is 3 + 6 + 8 + 13 = 30 seconds. Water and ribbon rotations do not overlap the assigned watch. |
| 199 | 6 × (75 + 30 + 45 + 30) = 1,080 seconds. Closure has one 45-second extended reply. |
| 200 | Opening uses 90 + 30 + 90 + 30 = 240 seconds. Coaching uses 6 × (5 × 18 + 10) = 600 seconds. Independent retries use 6 × (5 × 14 + 10) = 480 seconds. Closure uses 120 + 60 + 90 + 30 = 300 seconds. |

- Checked each exit and assessment question against its teaching and the material available to the child. The following locations identify the teaching and the answer exposure examined.

| Item | Teaching evidence | Answer exposure checked |
|---|---|---|
| `s18-X191` | `d191:52-60` | Separate switch and spare patch. Card turned away at line 66. |
| `s18-X192` | `d191:52`; `d192:52-66` | Partner calls and card end before the independent start, lines 74-78. |
| `s18-X193a` | `d193:50-66` | Chalk and Mara sets hidden. Fresh garden food pictures in `bag.md`. |
| `s18-X193b` | `d193:60,120` | Full mixed array retained with duplicates. Blank-answer issue reported above. |
| `s18-X193c` | `d193:60,74-78` | Supplies hidden. `bench.md` contains no drink. |
| `s18-X194` | `d191:52`; `d194:56-74` | Open practice runs precede the fresh two-jump request. Pictures and beat removed. |
| `s18-X195` | `d191:54`; `d195:54-70` | Fresh center, silent turn and no timing gesture at lines 74-78. |
| `s18-X196a` | `d193:60-66`; `d196:54` | `pinwheel.md` supplies new foods and a changed route. |
| `s18-X196b` | `d193:60,120`; `d196:54` | Full new array, unmarked start. Blank-answer issue reported above. |
| `s18-X196c` | `d193:60,74`; `d196:56-66` | Either unmarked gap is available. No solved placement on the new strip. |
| `s18-X196d` | `d191:52-60`; `d192:52-66`; `d196:54-64` | The changed first sign identifies the station. The child performs the move. |
| `s18-X197` | `d196:54-64`; `d197:44-64` | Reversed arrows and destination signs in `signs.md`. No printed movement sequence. |
| `s18-X198` | `d191:52-60`; `d194:56-68` | Cue card withdrawn. Prior rehearsal noted above. |
| `s18-X198a` | `d194:56-74`; `d197:58-60` | Fresh base and no fixed count or displayed cue. |
| `s18-E6` | `d191:38,54,78`; `d196:66-70` | Relocated basket. The spoken ending gives no coiling instruction. |
| `s18-X198b` | `d195:54-78`; `d198:76-80` | One counted practice followed by two separate uncued restarts. |
| `s18-E1` | `d191:52`; `d194:56-74`; `d198:66-70` | New mark, no triple model, pictures hidden and peers facing away. |
| `s18-E2` | `d195:54-78`; `d198:76-80` | Fresh pace and center, no preview or chant. |
| `s18-E3` | `d193:50-66`; `d196:54-58` | Fresh `sidewalk.md` array with two acceptable foods and an empty pouch. |
| `s18-E4` | `d193:60,120`; `d196:54-58` | Separate unmarked `drinks.md` array. No solved choice displayed. |
| `s18-E5` | `d193:60,74-78`; `d196:58-66` | Both arrays face down before the halfway prompt. |
| `s18-X200a` | `d200:51-63`, supported by the earlier movement lessons | Reminder and examples hidden. Independent live retry supplies clearance evidence. |
| `s18-X200b` | `d193:60`; `d196:54-66`; `d200:57-63` | Checked `comparison.md`, `kite.md`, `flag.md` and `lantern.md`. The exit uses a fresh unmarked walk after the comparison is covered. |

- No additional directly copyable scored answer or demonstrably incorrect key found. Checked private grouping, disclosure language, food sensitivity, equipment boundaries, home alternatives and the day 190 return. Days 201 and 202 have ledger entries but no written pages, so receipt of the promised folder return cannot yet be verified.
- Student frames contain 16 to 24 words. The teacher reads the remaining directions aloud. Home blocks are 15 minutes and within the reported word ceiling. Printed dimensions, actual movement intensity, individual adaptations and classroom execution were not tested. External source checks and their limits are recorded in the section report. No finding relies on remembered outside facts.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:191": {"courses/physical-education-grades-k-to-2/u18-1/d191.md": "606ad87f2da094d5"}, "day:physical-education-grades-k-to-2:192": {"courses/physical-education-grades-k-to-2/u18-1/d192.md": "8c878193b215c489"}, "day:physical-education-grades-k-to-2:193": {"courses/physical-education-grades-k-to-2/u18-1/d193.md": "f74d048b8c7ce98c"}, "day:physical-education-grades-k-to-2:194": {"courses/physical-education-grades-k-to-2/u18-1/d194.md": "332791f74f38ce8f"}, "day:physical-education-grades-k-to-2:195": {"courses/physical-education-grades-k-to-2/u18-1/d195.md": "0cb673497afcb987"}, "day:physical-education-grades-k-to-2:196": {"courses/physical-education-grades-k-to-2/u18-1/d196.md": "601735466154ab58"}, "day:physical-education-grades-k-to-2:197": {"courses/physical-education-grades-k-to-2/u18-1/d197.md": "d5c2004783672e12"}, "day:physical-education-grades-k-to-2:198": {"courses/physical-education-grades-k-to-2/u18-1/d198.md": "ac239ca8ba9ba8b5"}, "day:physical-education-grades-k-to-2:199": {"courses/physical-education-grades-k-to-2/u18-1/d199.md": "a7a4a0e367c4b0cd"}, "day:physical-education-grades-k-to-2:200": {"courses/physical-education-grades-k-to-2/u18-1/d200.md": "31001035bc979428"}} -->
