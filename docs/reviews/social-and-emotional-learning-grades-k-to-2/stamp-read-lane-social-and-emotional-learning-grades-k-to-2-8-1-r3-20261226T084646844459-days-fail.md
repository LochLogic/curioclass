STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 73-75

I read days 73, 74 and 75 in full and in order, including the home instructions, student pages, all 13 associated practice and exit rows, wrong-answer rows, materials, sources and neighboring handoffs. The classroom sequence meets the four engine invariants in substance. Two FIRM findings prevent a pass. The home versions omit materials needed to administer the same exits, and day 74 drops a specifically prescribed part of the E73 repair. The first finding affects all three days and is counted once where it starts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d073.md:73-79`, `d074.md:71-77`, `d075.md:69-75` | FIRM | lost | `LESSON-DAY.md:250-255,272-277` requires the home version to deliver the same selected items with the necessary substitutions. Day 73 tells the parent to read Nel's two lines, but those lines exist only in the classroom instructions and `tent.md:7`, a teacher-only note. The home view supplies neither line. Days 74 and 75 require the parade picture and the two relay views and frames. The generated home print instructions name only the student page and, on those two days, the ordinary ticket. I checked the generated home and ticket content in memory. Neither ticket contains its separate picture master. E74 cannot be answered as keyed without the spectator's face and event. | In each home `Swap` line, name the required picture master and give a drawing substitute. On 73, name The Wobbly Tower and View 73, supply the four new feeling words, and print “Nel wants to close the flap before the show. The zipper sticks halfway.” before `[[s08-X73]]`. On 74, tell the parent to attach View 74 or draw a wide-eyed grinning spectator and an arriving float beside a blank caption box. On 75, specify View 75 or separate drawings of the runner and a waiting teammate facing away, with two empty frames below. Keep every exit picture hidden until its prompt. |
| `d074.md:37-39` | FIRM | handoff | `u08-1.md:33,37-38` and `errors.csv:96-97` prescribe one combined demonstration with two specific contrasts. Error A gets the performed count. Error B gets a mimed breath before placing the block. The day contrasts both errors with five counts alone. Its later free choice of tools does not ensure the named B repair occurs for a child who immediately fixed the object. | In the existing first minute, show Kit saying “count” versus freezing and counting through five. Then replay the immediate stacking attempt, freeze the reach through a mimed breath and place the block. Keep the private feedback, more-than-a-third rule and subsequent rehearsal. |
| `d074.md:59`, `hard-to-see.csv:3` | SOFT | content | The data row calls the difficult idea “How the same face can fit different events,” but its own note and the lesson hold the crossing fixed and change the face. The lesson correctly exercises the intended two-clue skill, but the recorded description reverses what varies. | Change the row's `idea` to “How a changed face can suggest another feeling about the same event.” Retain the crossing and the face swap. |
| `d075.md:69` | SOFT | safety | The home game introduces loose buttons without specifying their size. The classroom already supplies a simple alternative using fingers or figures. | Use “Move two paper figures or your fingers for Kit and Jo.” |

Counts: 2 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 73 | 1 | 0 |
| 74 | 1 | 1 |
| 75 | 0 | 1 |

Data fixes for the lead: In `data/plans/social-and-emotional-learning-grades-k-to-2/hard-to-see.csv`, replace the day 74 row with the following. No item, wrong-answer, error or handback row needs changing.

```csv
74,How a changed face can suggest another feeling about the same event,picture is enough,Keep the crossing visible and change the builder's face.
```

For the layer above: none

Checked / not checked:

- **Day 73 engine.** Retrieval at lines 35-39 brings back the pause and breath. The card check at 47-53 requires every child's choice, a scan, correction and retry. The private figure task at 59-61 occupies three minutes with a one-minute support pull. Day 72 closes its own retries and promises calm practice at `d072.md:55-57,81-83`, so selecting the new group from the opening is reasonable. E73 and Tomorrow appear at 63-65 and 89-91.
- **Day 74 engine.** Lines 35-39 retrieve the performed routine and a feeling from a face. Lines 41-45 check every child's second clue and prescribe a repeat. Lines 57-59 give the class independent interpretation while the teacher works with the E73 group. Lines 61-63 and 87-89 close and route E74.
- **Day 75 engine.** Lines 35-39 retrieve the pause and two clues. Lines 41-45 check who makes the next choice and give a correction. Lines 55-57 assign independent figure work and the E74 support group. Lines 59-61 and 85-87 route E75 to the return and perspective switch actually present at `d076.md:35-39,61`.
- **One adult and timing.** Fifteen simultaneous pairs make one exchange 2 × 45 = 90 seconds. Day 73 allows two exchanges plus 120 seconds of further practice, totaling 300 seconds. Days 74 and 75 allow 30 seconds of setup plus three exchanges, totaling 300 seconds, then another 90-second exchange and 30 seconds of pointing. Six individual 45-second observations take 270 seconds of the five-minute observation window, leaving 30 seconds for changes. These are tight but possible with prepared materials and the stated concurrent practice. E73 uses 30 + 90 + 60 = 180 seconds, with repeating simultaneous performances and five rows of six to scan. The two paper exits each allow 120 seconds for responding and 60 for collection. Thirty slips at 20 seconds each give the stated ten minutes of marking.
- **Shorter paths.** The shortened-year day 75 opening is 1 + 1 + 2 + 1 = 5 minutes. Its replacement bus exchange takes 90 + 30 = 120 seconds. The main game, independent work and exit remain. The combined weekly day preserves the rehearsal, private interpretation and E74.
- **E73, `s08-X73`.** The pause before action was taught at `d012.md:36-40`. Both tools and their use before choosing are taught at `d073.md:43,53,57,61`. Checked the opening, tower, card, student mat, tent, prompt and teacher-only key. The tent gives the interruption without supplying Nel's response.
- **E74, `s08-X74`.** Face and event reasoning appears at `d009.md:42-44`, `d073.md:45,57` and `d074.md:39-59`. Checked the kite, both bridge events, alternate faces, loose symbols, student mat, parade picture, prompt and key. The parade supplies evidence to interpret. No completed caption or linked answer is exposed.
- **E75, `s08-X75`.** The link between one character's choice and another's response is taught at `d073.md:53-61` and rehearsed at `d075.md:43-57`. Checked the game, figure turns, mat, loose symbols, relay picture, prompt and key. The waiting teammate's expression is concealed and both ending frames are blank. The key permits a plausible unwelcome effect as well as a welcome one.
- **Mechanical checks.** Both day-shape reports were clear for 73-75. The full lesson check exited 1 outside the selected files. The filtered results and course-range check showed zero failures here. The day 75 NOTE about day 73 is explained by the shortened-year instructions at `d075.md:20`. The frame check passed. Browser printing and page-fit checks were disabled for this read-only run.
- Checked the source SVGs for factual consistency and generated the home and ticket text in memory. No rendered-page inspection, classroom trial or separate blind key read was performed. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:73": {"courses/social-and-emotional-learning-grades-k-to-2/u08-1/d073.md": "28780df0f71d2f09"}, "day:social-and-emotional-learning-grades-k-to-2:74": {"courses/social-and-emotional-learning-grades-k-to-2/u08-1/d074.md": "3c12a8d4d9e6f621"}, "day:social-and-emotional-learning-grades-k-to-2:75": {"courses/social-and-emotional-learning-grades-k-to-2/u08-1/d075.md": "4564c147c6c44e3d"}} -->
