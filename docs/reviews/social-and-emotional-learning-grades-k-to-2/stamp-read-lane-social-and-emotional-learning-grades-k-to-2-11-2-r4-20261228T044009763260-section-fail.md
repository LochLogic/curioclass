STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 11.2

Read the complete section plan, all ten non-day pieces, the unit plan, relevant course rules and ledger rows, and the adjoining handoffs. The ordinary teaching sequence covers both friendship repair and truthful disclosure with a cost. The once-weekly route has two FIRM problems with the placement of feedback and repairs. The assessment cases themselves are distinct from the teaching cases.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u11-2.md:112, opener.md:45 | FIRM | handoff | The weekly route explicitly keeps ribbon feedback closed through all six assessment panels. Consequently a child who omitted the cost in X110b answers E4 on the same skill before receiving feedback. This breaks s11.md:102, which requires practice feedback before assessment, and lessons.txt:62, which requires collected work back before the skill is scored again. | Move the two existing ribbon feedback minutes immediately after Kai's setup minute. Give the separate Oli and May retries, then remove the cues before revealing any assessment panel. This still takes 60 + 120 + 6 × 135 + 30 + 60 + 60 + 60 = 1,200 seconds. Update the weekly handback note. |
| u11-2.md:108, opener.md:36 | FIRM | engine | The next combined opening contains two separate repairs, Ned's truth and the drawing's repair. ENGINES.md:31,79 and DEFAULTS.md:15 allow one repair in a Warm-up. Distinct 45-second turns fit the clock but remain two repairs in the same opening. | Keep Ned's 45-second return in the opening. Reserve the other 45 seconds as a separate individual retry during the next combined session, with the drawing group using Oli and other children independently retrieving the game comparison. Preserve the remaining 150 seconds of retrieval and bridge work. Name the separate slot in the receiving weekly plan and both handback notes. |
| u11-2.md:73,88,103 | SOFT | engine | All three nominal three-minute solo parts include reading and a group intervention. The group gets 180 − 15 − 45 = 120 seconds on 108 and 110 and 180 − 20 − 40 = 120 seconds on 109. That is 10% of the session against the 15% floor. Real independent work remains, and ENGINES.md:81 treats a share within five percentage points as SOFT. | Protect three full independent minutes. One workable revision is a four-minute opening and four-minute solo part, retaining completion, calm and feedback and shortening the two opening exchanges. Keep the group intervention in the first solo minute. Synchronize the day blocks and timing rows if adopted. |
| u11-2.md:23–25 | SOFT | content | The first ribbon prompt is headed E110, RS2 and SA4, although the two ledger items separately judge RS2 and SA4. The scoring instructions themselves separate the responses correctly. | Label the first entry **E110a, RS2, spoken** and retain **E110b, SA4, spoken** for the second. |
| u11-2.md:124 | SOFT | content | The vocabulary support asks the teacher to show May setting the star aside. The supplied May sequence shows her using it on the project, and the admission depends on that action. | Say “Show May promising to save the star, then using it on her project.” |

Counts: 2 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `handbacks.csv:109`, `108,109,s11-X108` — change the weekly portion of `note` to “Weekly, return Ned during the first 45 seconds of the next combined opening. Retry May's admission and its cost.”
- `handbacks.csv:110`, `109,110,s11-X109` — change the weekly portion of `note` to “Weekly, give the drawing group a separate 45-second individual Oli retry after the combined opening. Other children independently compare the two games.”
- `handbacks.csv:111`, `110,111,s11-X110a s11-X110b` — replace the final sentence with “Weekly, return after Kai's setup and before the shared panels, one minute per message including retry. Remove feedback before assessment.”
- If adopting the SOFT timing revision, change `days.csv` rows 108–110 `check_min` from `Warm-up 5` to `Warm-up 4` and `On your own 3` to `On your own 4`, retaining the other parts. Change `handbacks.csv` rows 107→108, 108→109 and 109→110 `minutes` to `4` accordingly.

**For the layer above:** none.

**For the layers below:** Day 110's promised private completion time is not carried by the receiving day 111. See the days report. Coordinate the weekly route with `u11-3.md:165`, which still schedules 3b in the shared Check instead of completing both repair cohorts in Application as `frame.md:15` requires.

**Checked / not checked:**

- Read all eleven section fields and every non-day piece, including SVG content, teacher notes, response spaces, coverage and concealment instructions.
- Checked standards against `parts.csv:69–70`, the unit goals, original story records, materials, error register, handbacks, ledger and source map. The expected errors are explicitly from memory. The section's stories and illustrations are originals. No outside factual source was required for these three days.
- Checked the section's assessment items individually. **3a** is taught in d108:44–46,54 and d109:44–52. The puppy and smear remain unseen in the practice pieces. **3b** uses the same taught steps on a fresh folded kite. Neither repair view supplies an apology or a fix. **4** is taught in d108:48–54,62 and d110:51–61. The crown scene supplies the event, while the student supplies the truthful message and its cost. No matching completed answer appears on its view.
- Checked one-adult timing. The combined 108–109 route totals 60 + 120 + 200 + 60 + 340 + 40 + 180 + 200 = 1,200 seconds. Shared Application totals 300 + 300 + 120 + 90 + 210 + 180 = 1,200 seconds. Its board inspections require 10 × 6 = 60 seconds inside each of three 70-second drafts. The shared Check and Respond also totals 1,200 seconds.
- Both requested `dayshape.py` reports produced no finding for this section. The sole reported plan finding concerns day 27. `frame.py check` returned zero failures.
- The ordinary lesson check stopped because the sandbox had no usable temporary directory. The full rerun with rendering disabled reported zero failures for all ten pieces and all three days. The overall repository command exited 1 outside the filtered section. The course-specific check independently confirmed zero failures.
- Did not render pages, test physical print fit, conduct a classroom trial or perform a blind key read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:11.2": {"courses/social-and-emotional-learning-grades-k-to-2/u11-2/choices.md": "7e24858f5f52e62d", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/may.md": "49725221c09462a9", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/oli.md": "a167ca08334aef42", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/opener.md": "aa6273a947b23f43", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/stamp.md": "8c749673b90afe4e", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/turn.md": "8d9156c002349922", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/viewx108.md": "7655bcf2104f40bc", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/viewx109.md": "b980511bcf839a32", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/viewx110a.md": "cf63597c62931ea6", "courses/social-and-emotional-learning-grades-k-to-2/u11-2/viewx110b.md": "4da052dfebcbb99c", "docs/courses/social-and-emotional-learning-grades-k-to-2/u11-2.md": "8153789cf42bd40f"}} -->
