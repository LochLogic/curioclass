STATUS: FAIL
Line: days physical-education-grades-k-to-2 229-240

I read all twelve day files in order, including their preparation, materials, teaching, home, shorter-path, support, Tomorrow and student blocks. The teaching sequence supplies the principal knowledge and movements later assessed. The mechanical checks found no failure in these files. Day 235 loses an explicit earlier handoff, and the section-level timing faults also affect the teaching and assessment pages. I count those shared faults only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d235.md:18-23,32-48` | FIRM | handoff | Day 160:106 saves the children's star-and-wish cards for 173 and 235. Day 173:41 specifically has each child refold the earlier card for 235. `materials.csv:161,187` preserves the same promise. Day 235 recalls the routine but never supplies or opens the saved card. Its listed cards are the calm-down and goal cards. The existing opening already consumes 25 + 90 + 15 + 45 + 5 = **180 seconds** before the three-minute march. The shortened path removes that march. | Preplace each child's folded `u14-1/reflection.md` card, with a blank replacement for newcomers. Allow 30 seconds to open, privately recall and refold it before the new paper carry. Keep the new carry, both prompts and the retry. Use 30 seconds of the ordinary march and explicitly retain those 30 seconds on the short path. Update the section block, supply records and `leans_on`. |
| `d230.md:62-70` | SOFT | key | The crescent invitation allows both aids but asks for a rescue without naming the reach. The key requires the reach. A child who calls first and safely throws floating foam toward the near mark has demonstrated a possible rescue without supplying the required reach evidence. The two-task design establishes why both actions are needed. | Keep the choice attempt. If a safe throw was offered at both marks, record that the reach is still unobserved and give a fresh near mark with only the long aid. Do not describe the safe throw itself as unsafe. |
| `d233.md:20,38-42` | SOFT | safety | Ten full floor spots are supplied. The opening can call for a whole-class repair of a resting float or alternating kick when more than a third missed it. The hand-model accommodation is available at line 112, but the opening does not say how to keep all 30 off the ten mats simultaneously. | Specify simultaneous seated hand models on the personal spots for the opening repair, followed by the real floor movement in the ten-child station. Keep the 45-second station observation. |
| `d234.md:64-66` | SOFT | other | The late scarf release elicits a reset and a suggested change. The practice rows `s22-P234-1` through `-3` describe the earlier sock roll. The new scarf response is not separately represented in the question ledger. | Add two practice rows for indicating a reset and suggesting a change to the late scarf release, with their look-fors. Reference them at line 66 while retaining the two 45-second intervals. |
| `d237.md:60-62` | SOFT | one-adult | The five throwers have only 15 seconds explicitly assigned to the call and toss. The preparation and retrieval can make this a continuous 45-second equipment turn, but the teacher is still watching the jacket helpers during the preparation. The observation boundary is unclear. | Define the throw turn as the full 45 seconds from taking the empty-handed position through stopped retrieval. Specify that no release begins until the adult has finished the helper watch and signaled the five throwers. |
| `d238.md:52-66` | SOFT | safety | The other groups are directed out of hearing. The four children awaiting individual turns within the visiting five are not explicitly separated from the first child's spoken recall. Hearing both routines could supply the very answer those children will be asked to recall. | In the revised schedule, have each child give private signs or a covered response, or keep every waiting child outside hearing until called. Preserve separate records for performance and recall. Apply the same correction on 239. |
| `d238.md:88-94`; `d239.md:88-94` | SOFT | other | The home instructions call for the safety words immediately after the reach. The generated home question list follows the numerical item order, in which recall is item 11 and the reach is item 2 (`lesson.py:2549-2551`). A parent following the list straight through would give recall last. | Tell the parent to take the final safety-words question immediately after the second question, then return to the pond picture and continue through the remaining questions. Keep the existing item IDs. |

**Counts: 1 FIRM, 6 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 229 | 0 | 0 |
| 230 | 0 | 1 |
| 231 | 0 | 0 |
| 232 | 0 | 0 |
| 233 | 0 | 1 |
| 234 | 0 | 1 |
| 235 | 1 | 0 |
| 236 | 0 | 0 |
| 237 | 0 | 1 |
| 238 | 0 | 2 |
| 239 | 0 | 0 |
| 240 | 0 | 0 |

The repeated home-order and recall-privacy observations are counted at their first occurrence on 238. The five FIRM findings originating in the section schedule are not counted a second time here.

**Data fixes for the lead:**

- Add a `materials.csv` use row with `material=star and wish card`, `made_day=235`, `used_days=235`, `kept_in=private folder`, `per=student`, `note=Return the saved day 160 card refolded on day 173. Supply u14-1/reflection.md for newcomers. Open privately for 30 seconds and refold before the paper carry.`, `scored=no`. Follow the existing day 173 reuse-row convention.
- Append `star and wish card` to `days.csv` day 235 `supplies` and the matching day header. Add `courses/physical-education-grades-k-to-2/u14-1/reflection.md` to `leans_on`.
- For the additional practice on 234, add `s22-P234-4` and `s22-P234-5`, both `stretch=22`, `unit=22.1`, `day=234`, `check=practice`, `code=SHAPE.S4.2.5`, `part=snag`, `judged=teacher`, `path=spoken`, `skill=g2-difficulty-lookback`. Use “Which calm step could you choose now?” with credit for indicating an offered reset, and “What could I change about when I let go?” with credit for an adjustment that makes the catch reachable. Add corresponding wrong examples for no reset and repeating the late release unchanged.
- Apply the section report's approved timing and handback changes to the affected day rows. No change to the assessed outcomes is proposed.

**For the layer above:**

The section report identifies the necessary changes to the assessment timing, short-period provision, daily phase budgets and retry capacity. In particular, neither check-day writer can independently resolve the 20-second reach-and-recall requirement in `s22.md:95` without changing the receiving schedule above the day.

**Checked / not checked:**

- All twelve printed day totals equal 30 minutes. The teaching days carry visible retrieval, a permitted `Show:` with a teacher response, independent activity and an all-child closing response. The 21-minute assessment blocks retain the section's nine-minute and twelve-minute subdivisions. Check days have the assessment exception in `ENGINES.md:107`. Day 240 has the Respond shape, with a private sort and a new attempt.
- Checked the ordinary teaching-day calculations, including 229's 12 × 45-second baseline waves and 10 × 48-second wall waves, 230's two sets of 10 × 45 seconds plus two 30-second fetches, 231's 5 × 96-second partner visits and 10 × 54-second independent waves, and 232's 270 + 120 + 150 + 135 + 15 + 90 = 780 independent seconds.
- Checked 233's rotations, 234's 300 + 90 + 360 + 30 = 780 independent seconds, 235's 300 + 240 + 270 + 30 = 840 seconds, 236's 6 × (5 × 45 + 5) = 1,380 seconds, and 237's 45 + 15 + 15 + 90 + 5 + 10 = 180 seconds per half-round. The subminimum partner turns are reported above.
- Checked 240's 30 + 15 × 48 + 30 = 780 seconds of retry observation and 15 + 90 + 15 + 135 + 45 = 300 seconds of closure. The signed alternative avoids requiring the adult to hear both members of a pair at once.
- The two check-day marking allowances are honest. Fifteen children × six responses × 15 seconds = 22.5 minutes, rounded to 23. Day 239 adds five minutes for the 30 reminders.
- The full filtered lesson check could not finish in the read-only sandbox. The scoped nonprinting check reported zero failures and informational notes on the two check days about response groups. Day 240 explicitly supplies those groups. Frame and Kit 21 checks passed. The day-shape reports named no day under review.
- Applied the current Kit 21 teacher-page allowance in `voice.txt:1-4`, which expressly supersedes the older allowance in DEFAULTS. The student frames contain 14 to 22 words. Picture and prompt reading is assigned to the adult. The numbered drawing prompts are teacher-only.
- Verified the disclosure wording against `docs/courses/health/APPROACH.md:80-83`, and checked the home support references against [Childhelp's contact page](https://childhelphotline.org/contact-us/) and the [988 Lifeline](https://988lifeline.org/). Checked water content against the linked sources in the section report.
- No print rendering, classroom trial or physical equipment inspection was performed. No independent blind key pass is claimed.

**Exit and assessment teaching and answer-location check**

| Item | Where the required response was taught | Where I looked for an answer the child could copy |
|---|---|---|
| `s22-X229-1` | `d229.md:56-66` teaches matching, every closure and upward-slip testing. | Lines 38-76, `stream.md`, `jacket.md` and student side. The card goes away before the changed partial reset. |
| `s22-X230-1` | `d230.md:46-60` teaches the adult-first low reach. | Lines 38-70, `rescue.md` and student side. The shifted crescent is concealed until the turn. See the choice observation above. |
| `s22-X230-2` | `d230.md:46-60` teaches the call, span and floating toss. | Same materials, with the separate empty-handed restart at lines 66-68. |
| `s22-P231-1` | `d231.md:38-56` teaches waiting and useful pointing. `d237.md:38-60` supplies the alternate practice opportunity. | Jacket cue and helper model. The card is withdrawn before the unscripted observation. |
| `s22-X231-1` | `d229.md:56-76`, `d231.md:54-60`. | Jacket card, partner gestures and lines 64-68. The new single opening follows withdrawal. |
| `s22-X231-2` | `d230.md:46-70`, `d231.md:38-40,60`. | Rescue panels, practice gaps and the hidden far patch. Both aids are offered without a partner cue. |
| `s22-X232-1` | `d232.md:50-60` teaches alternating leg movement. | `moves.md`, `trail.md` and lines 68-78. Pictures and drawings are removed. |
| `s22-X232-2` | `d232.md:48-60` teaches face-up rest. | Same pieces and the stop between movements. |
| `s22-X232-3` | `d232.md:48` explains resting and breathing. | Teacher explanation, practice images and lines 74-86. This is recall after a changed movement sequence, with no answer provided at the question. |
| `s22-X232-4` | `d229.md:46`, `d232.md:62-68` teach waiting and adult supervision. | `rules.md`, `shell.md` and the student side. The shell scene contains no adult or printed solution. |
| `s22-X233-1` | `d232.md:48-60`, `d233.md:38-42`. | Floor pictures, partner cue and changed window-facing spot. Cards are turned down. |
| `s22-X233-2` | `d232.md:50-60`, `d233.md:38-42`. | Same materials. The independent change follows a pause. |
| `s22-X233-3` | `d229.md:46`, `d232.md:62-68`. | `rules.md`, `gate.md` and lines 64-68. The gate picture supplies the situation alone. |
| `s22-X233-4` | `d230.md:46-70`. | Rescue pictures, fixed disk and concealed distant triangle. |
| `s22-X233-5` | `d230.md:46-70`. | The fresh empty-handed start and offset near bar at `d233.md:74-78`. |
| `s22-X234-1` | `d234.md:48-50` distinguishes a movement difficulty from equipment. | The sock and scarf examples, `calm.md`, `goal.md` and the new balance turn. No personal answer is supplied. |
| `s22-X234-2` | `d234.md:52-54` teaches the grade 2 choices. | The calm card and lines 66-76. The card is hidden and a voluntary indicated choice is accepted. |
| `s22-X234-3` | `d234.md:38-46,50-60` teaches checking and changing a step. | Goal card, scarf model and fresh balance task. No balance adjustment is modeled for the child. |
| `s22-X235-1` | `d235.md:50-68` teaches linking an event to its personal importance. | Teacher beat memory, cards and fresh scarf or side-step station. The child supplies the reason. |
| `s22-X236-1` | `d234.md:50-66`, `d235.md:50-74`, `d236.md:38-52`. | Closed folders, movement choices, changed start and neutral follow-up questions at lines 58-62. No whole account is supplied. |
| `s22-X237-1` | `d229.md:56-76`, `d237.md:52-60`. | Jacket card, open practice jackets and separate closed reset. Helpers withdraw. |
| `s22-X237-2` | `d230.md:46-70`, `d237.md:52-62`. | Rescue cards and the short-wall diagonal mark. The child must produce the call and reach independently. |
| `s22-E238-1`, `s22-E239-1` | `d229.md:56-76`, `d237.md:60-68`. | Both check pages at lines 20-32, 52-58 and 116-122, the adult guide and open jacket. No worked departure is supplied. |
| `s22-E238-2`, `s22-E239-2` | `d230.md:46-70`, `d237.md:64-72`. | Both check pages at lines 58-62, the unannounced near mark and single aid. No demonstration is given. |
| `s22-E238-3`, `s22-E239-3` | `d229.md:46`, `d232.md:62-68`. | `pond.md`, both prompt sheets line 13 and the covered response panels. No adult or safety gear appears in the pond scene. |
| `s22-E238-4`, `s22-E239-4` | `d232.md:48-60`. | Check lines 68-76, blank panels and the unprompted floor spot. |
| `s22-E238-5`, `s22-E239-5` | `d232.md:50-60`. | Same check materials. The second invitation names the learned movement without describing the leg action. |
| `s22-E238-6`, `s22-E239-6` | `d232.md:48`. | Both prompt sheets line 17, floor actions and blank panels. No explanation is supplied during the check. |
| `s22-E238-7`, `s22-E239-7` | `d234.md:50-76`, `d236.md:58-62`. | Both prompt sheets line 21, covered panels and the instruction to choose another attempt. Earlier accounts remain private. |
| `s22-E238-8`, `s22-E239-8` | `d234.md:52-76`, `d236.md:52-62`. | Both prompt sheets line 25 and the paired personal drawing. No suggested solution is given. |
| `s22-E238-9`, `s22-E239-9` | `d235.md:50-74`, `d236.md:48-62`. | Both prompt sheets line 29, covered panels and the invitation to recall another occasion. |
| `s22-E238-10`, `s22-E239-10` | `d235.md:52-74`, `d236.md:48-62`. | Both prompt sheets line 33 and the child's own preceding response. No reason is printed or modeled during assessment. |
| `s22-E238-11`, `s22-E239-11` | `d229.md:56-66,110`, `d230.md:46-56`, `d237.md:52-72`. | Both check pages at lines 20-32 and 58-66, student sides, prompt sheets and `record.md`. The record is adult-only. The within-group hearing concern is listed above. |
| `s22-X240-1` | `d240.md:55-67` supplies a changed attempt for each repair and for children already secure. | Folded reminders, returned sheets, `bend.md` and lines 69-75. Reminders are parked, and the child recalls the adjustment away from the retry spot. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:229": {"courses/physical-education-grades-k-to-2/u22-1/d229.md": "a9af2dd5303d69e4"}, "day:physical-education-grades-k-to-2:230": {"courses/physical-education-grades-k-to-2/u22-1/d230.md": "95e9ce84b3db47e7"}, "day:physical-education-grades-k-to-2:231": {"courses/physical-education-grades-k-to-2/u22-1/d231.md": "f0d4de606ed0ef94"}, "day:physical-education-grades-k-to-2:232": {"courses/physical-education-grades-k-to-2/u22-1/d232.md": "ddff713dbc8a2f85"}, "day:physical-education-grades-k-to-2:233": {"courses/physical-education-grades-k-to-2/u22-1/d233.md": "6d0a94d270de20c8"}, "day:physical-education-grades-k-to-2:234": {"courses/physical-education-grades-k-to-2/u22-1/d234.md": "be87cd591f9032fa"}, "day:physical-education-grades-k-to-2:235": {"courses/physical-education-grades-k-to-2/u22-1/d235.md": "e1a7ea38f4fd4f37"}, "day:physical-education-grades-k-to-2:236": {"courses/physical-education-grades-k-to-2/u22-1/d236.md": "ea3d281f0241437a"}, "day:physical-education-grades-k-to-2:237": {"courses/physical-education-grades-k-to-2/u22-1/d237.md": "22b51a56316fe0f1"}, "day:physical-education-grades-k-to-2:238": {"courses/physical-education-grades-k-to-2/u22-1/d238.md": "55f6b27c8c5e87d9"}, "day:physical-education-grades-k-to-2:239": {"courses/physical-education-grades-k-to-2/u22-1/d239.md": "44867c7472a0b220"}, "day:physical-education-grades-k-to-2:240": {"courses/physical-education-grades-k-to-2/u22-1/d240.md": "29cea5f792ea0486"}} -->
