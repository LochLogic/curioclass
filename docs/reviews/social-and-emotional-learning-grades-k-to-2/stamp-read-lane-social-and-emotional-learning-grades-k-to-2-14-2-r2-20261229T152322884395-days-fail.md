STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 140-142

I read each day in full and in order, including preparation, alternative calendars, home instruction, student text, item stems, keys, wrong answers and receiving handoffs. The ordinary days meet the four invariants in substance. One additional FIRM remains in the weekly follow-up, where a new individually checked retry lacks an item record. The alternative-calendar faults originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| 1. `d140.md:23`, `opener.md:32` | FIRM | lost | The weekly follow-up asks an individual child to show a move and the cost of another move when a kite catches in a tree. The teacher checks that response before clearing the outstanding mark. No `items.csv` row holds this independently judged question. `LESSON-DAY.md:54-56,291-294` requires a row for each question, including practice. The existing kite row `s14-P137-1` concerns Pat's expression and finished kite, a different task. | Give the weekly supervised retry its own teacher-judged practice row and wrong-answer row. Refer to that row in the follow-up directions and retain the one guided minute, one independent minute and additional guided minute for a miss. |
| 2. `d140.md:76-81` | SOFT | safety | The home bridge tells families to practice stopping and slowly breathing out for ten minutes. The option to point appears afterward in ordinary practice. The opener at `opener.md:12` expressly makes breathing optional. | Add the alternative directly to the bridge sentence. “Practice stopping and slowly breathing out, or have a figure show the steps. Your child can point instead.” |
| 3. `d141.md:37`, `items.csv:798,800` | SOFT | ladder | The opening asks almost exactly yesterday's question about Kit scattering the game pieces. It is legitimate retrieval with the endings covered, but it gives weaker evidence of the intended return to day 73's choice-and-effect skill. | Use a changed game situation, such as Kit putting the pieces away while another pair waits to play. Ask what happens to their game. Keep the original scattering contrast for the repair after the scan. |
| 4. `d142.md:62-64` | SOFT | one-adult | The first minute directs the other children to draw while the second repair group works. The two spoken drawing prompts follow that minute. A teacher following the printed order can start the group before giving the rest of the class its assignment. | Read the front and back prompts as the lunch-line change is introduced. Then begin the 30-second cue and 30-second uncued retry. Keep all three subsequent independent minutes. |

Counts: 1 FIRM, 3 SOFT.
- Day 140: 1 FIRM, 1 SOFT.
- Day 141: 0 FIRM, 1 SOFT.
- Day 142: 0 FIRM, 1 SOFT.

Data fixes for the lead:
- Add `items.csv` row `s14-P146-2` if available, using the next unused practice id on 146 otherwise. Set `stretch=14`, `unit=14.2`, `day=146`, `check=practice`, `code=CASEL.Self-Management.1`, `part=cost`, `judged=teacher`, `path=spoken`, `skill=g2-sm-big-feelings`, `version=1`. Use the next practice sequence number. Stem “A kite catches in a tree. What could the child do to avoid trouble another choice might cause?” Answer “Ask a grown-up for help. Pulling hard could tear the kite.” Steps “Needed for has it: A workable choice and a specific consequence of a different choice. Accept any fitting contrast.” Include a meeting sample and “Ask for help because it's good” as the E sample. Add the latter to `wrongs.csv` under the same id with error E. Reference it in the weekly-only follow-up on 146, without adding it to the ordinary assessment.
- If finding 3 is adopted, update `s14-P141-1` in `items.csv:800` and `wrongs.csv:959` together. Retain the id, raise the version to 3 and preserve the requirement for a plausible consequence.

For the layer above: See the section report's findings 1-3. No additional unit-plan change is needed.

Checked / not checked:
- **Day 140.** Retrieval at lines 36-40, cards and teacher response at 48-52, individual work and yesterday's group at 62-64, exit and handoff at 66-68 and 93-95. Full time is 4 + 5 + 3 + 2 + 3 + 3 = 20 minutes. Dropping the replay leaves 18. Fifteen simultaneous pairs use two 90-second exchanges. The regular home route totals 17 minutes.
- **Day 141.** Retrieval and E repair at lines 35-39, cards and retry at 41-47, independent work at 59-63, exit and D/I routing at 65-67 and 92-94. Full time is 5 + 3 + 5 + 1 + 3 + 3 = 20 minutes. Three rounds of 10 + 45 + 45 seconds fill five minutes. The short route uses two rounds of 15 + 45 + 45 + 15 seconds, giving 18 minutes overall. Home totals 18.
- **Day 142.** Retrieval and differentiated repair at lines 36-40, the finger scan and correction at 42-52, individual work at 60-64, exit and return at 66-68 and 93-95. Full time is 5 + 2 + 1 + 4 + 4 + 4 = 20 minutes. The spill scan takes 30 + 30 × 3 = 120 seconds. Correction, recheck and comparison take 10 + 30 + 20 = 60 seconds. Shortening the unaided turns to 15 + 45 + 15 + 45 seconds leaves 18 minutes overall. Home totals 18.
- **X140.** The teacher models the choice and lost search time at `d140.md:44-52`. Partners trace the rejected ending at line 56. Checked the puppet narration, game endings, chair view, student directions and home wording. Nothing supplies the marble response before the exit.
- **X141.** The pause and tool are taught at `d140.md:44-52`, practiced across settings at `d141.md:43-57` and applied to reduced space at lines 61-63. Checked the calm card, microphone view, figure, student directions and spoken scene. The microphone answer remains open, including a request for a break.
- **X142.** The alternative's cost is taught at `d140.md:52-56`, contrasted at `d141.md:37-39` and rehearsed at `d142.md:54-64`. Checked the spill views, fold, sticker picture, spoken advice instruction and home wording. Nothing supplies the borrowed-sticker answer.
- Verified the incoming Ren and Sal return against `d139.md:95` and `handbacks.csv:142`. Verified X140, X141 and the fold/advice transfers against `handbacks.csv:143-145,152`, `d143.md:37,63` and `d147.md:38`. The weekly Min return and deferred feedback are recorded separately.
- Marking arithmetic holds at 30 × 20 seconds = 10 minutes per exit, plus 30 × 10 seconds = 5 minutes for the spill folds. All three student pages are below 60 words, with directions read aloud. The kit 21 teacher ceiling is 480 words for these days, which the measured 477, 476 and 465 words meet.
- All three days and eight pieces returned zero local lesson failures. Both shape reports had no in-scope findings. The full lesson command exited 1 elsewhere. Print rendering and live classroom timing were not tested.
- No files were changed. No outside sources were required for these original scenes.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:140": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d140.md": "368433b9ab1780da"}, "day:social-and-emotional-learning-grades-k-to-2:141": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d141.md": "dba94bd6095a7740"}, "day:social-and-emotional-learning-grades-k-to-2:142": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d142.md": "d455e84705a417dc"}} -->
