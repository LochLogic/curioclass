STATUS: FAIL  
Line: days physical-education-grades-k-to-2 229-240

I read all twelve day files in order, including their headers, teacher directions, home versions, student sides, exits and handoffs. The standard 30-minute totals agree with the data. The teaching sequence supplies the assessed water and reflection skills. One additional hard fault begins on day 240. The shared timing and engine faults already counted in the section report also affect these days and require correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d240.md:31-37,49-63 | FIRM | handoff | The page promises an absent child an original supervised assessment before feedback but gives that assessment no time or place. `lessons.txt:30`, lesson 52, explicitly requires both. Four clarifications consume 4 × 45 = 180 seconds, and balance retrieval consumes the remaining 60 seconds of the opening. The repair takes all 300 seconds. The independent watch takes 30 + 15 × 48 + 30 = 780 seconds. Even one original three-minute skill visit and six-minute knowledge visit cannot fit. Dropping the rhythm round frees only three minutes, and the shortened route already drops it. | Book an additional supervised makeup before day 240 feedback, naming the dry assessment area and private response spots. Allocate the revised original assessment times, including clarification, for each makeup group. If no meeting is available, explicitly defer that child's feedback and response, retain their closed materials and transfer the pending assessment to a named supervised opportunity. Give the absent child the same independent check before any coaching. |
| d229.md:56-60,72-76 | SOFT | ladder | The exit looks for a test of the buckle already joined. Teaching tells children to match ends and trace straps, but the action used to verify an already joined clasp is less explicit than the arm-raise fit test. | During the existing demonstration, show checking that a joined clasp is securely engaged as the label directs. Distinguish that check from the final snug-fit check. |
| d234.md:64-66 | SOFT | other | The late-release scarf trial elicits a reset and a suggested change for 45 seconds each. The practice rows cover the earlier sock roll, while the exit rows cover the balance turn. The two scarf responses are left as implicit prompts. `LESSON-DAY.md:54-56` calls for student questions in the ledger. | Supply two practice rows for the late-release case and reference them in the 90-second rehearsal. Keep the balance case reserved for the exit. |
| d238.md:52-66; d239.md:52-66 | SOFT | key | The page protects children outside a visit from hearing the assessment. It does not expressly say where the other four children in the current visit wait while one child recalls both routines. With sequential audible answers, later children could hear the very answer they must recall. The page does not require that exposure, so this is a precaution alongside the assessment timing repair. | Specify that children awaiting their turn remain out of hearing and sight of the response, with independent recall given simultaneously or privately under the revised schedule. |
| d238.md:88-92; d239.md:88-92 | SOFT | other | The home direction says to read the questions below and ask for safety words immediately after the reach. The generated home view sorts the assessment by item number, placing recall item 11 last. A parent following the printed order can miss the intended placement. | State the order explicitly in parent language, directing the parent to the last safety-words question immediately after the two skill tasks, then back to the pond and floor questions. Update that wording to match the final assessment schedule. |

**Counts: 1 FIRM, 4 SOFT.**

Shared findings are counted once where they begin. The two findings shared by days 238 and 239 are counted on day 238.

| Day | FIRM | SOFT |
|---|---:|---:|
| 229 | 0 | 1 |
| 230 | 0 | 0 |
| 231 | 0 | 0 |
| 232 | 0 | 0 |
| 233 | 0 | 0 |
| 234 | 0 | 1 |
| 235 | 0 | 0 |
| 236 | 0 | 0 |
| 237 | 0 | 0 |
| 238 | 0 | 2 |
| 239 | 0 | 0 |
| 240 | 1 | 0 |
| **Total** | **1** | **4** |

**Data fixes for the lead**

- `items.csv`, add `s22-P234-4`, day 234, practice, `SHAPE.S4.2.5`, part `snag`, spoken. Stem “What calm step could you pick after that late toss?” Accept an indicated calm step from the shared card. The reset itself remains voluntary.
- `items.csv`, add `s22-P234-5`, same day, kind, code, part and path. Stem “What could I change to give myself more time to catch it?” Accept releasing earlier or another adjustment that addresses the late release.
- `wrongs.csv`, add corresponding practice examples for an unrelated response and repeating the late release unchanged. Use `x` and `M`, respectively.
- `handbacks.csv`, rows 374-375. Add the approved makeup arrangement to each `note`, including the location, minutes and withholding of feedback for children whose original checks remain incomplete. Preserve the existing six- and seven-minute allocations for completed checks.
- Apply the assessment item changes identified in the section report only after the lead resolves the unit schedule.

**For the layer above**

The shared faults at `u22-1.md:126-146,313-323,325-328` affect the shorter periods, partner release, conduct observation and assessment timing. They are counted in the section report. The unit's prescribed individual reach-and-recall allocation needs an upstream decision.

**Checked / not checked**

- All twelve files were read in full, including the day 228 handoff into 229. The twelve days total 360 minutes. Each individual total is 30 minutes.
- Checked the opening retrieval, Together demonstration and teacher response, independent work, closing evidence and next-day use. The movement days meet the five-minute independent-work floor on paper. Day 237 releases partners before its required check.
- Checked the 64-session omissions of 231 and 233, the corresponding repair routes through 232 and 234, and the retained practice on 237. Checked the one-lane and equipment-deferral instructions separately.
- The day 236 private visits total exactly 6 × (5 × 45 + 5) = 1,380 seconds. The assessment knowledge rounds total 2 × (6 × 50 + 60) = 720 seconds. Day 240's paired watch totals 780 seconds. None provides spare time for the missing makeup.
- The check-day written marking calculation is 15 × 6 × 15 = 1,350 seconds, or 22.5 minutes, rounded to 23. Day 239 adds 30 × 10 seconds for reminders, giving approximately 28 minutes. The pages name both sittings.
- The student sides contain 14 to 22 words. Teacher read-aloud directions and spoken assessment paths keep independent reading below the 60-word limit. The Kit 21 teacher-prose ceiling supersedes the older DEFAULTS wording.
- Both shape reports had no in-scope findings. The filtered lesson check reported zero failures for all twelve days and all 21 pieces. Its two notes on 238 and 239 concern response groups, which are supplied on 240. The global command exited 1 outside the filtered scope. The structural frame and Kit 21 checks passed. Printed sides were not measured.

**Exit and assessment evidence**

The following lists the teaching locations and the places inspected for answers. Item numbers refer to the corresponding `s22-X` or `s22-E` rows. Each assessment item was checked for both cohorts.

| Day and items | Where taught | Answer exposure checked |
|---|---|---|
| 229, X1 | d229:54-66, closure tracing and fit demonstration | Jacket picture and fully open model withdrawn before the partial reset. The joined-clasp point is noted above. |
| 230, X1 and X2 | d230:44-56, calling, prone extension, distance and floating toss | Rescue picture, fixed disk and square, spoken modeling and concealed crescent and sun. The two shifted problems require new performances. |
| 231, P1, X1 and X2 | d229:54-76, d230:44-70, d231:46-60 | Helper picture removed before the unscripted pause. Partner prompts withdrawn before the returned jacket and far patch. |
| 232, X1, X2, X3 and X4 | d232:46-72 for kick, float and purpose. d229:38-46 and d232:62-68 for adult supervision. | Floor pictures, canal, launch, trail slip and shell scene. Practice pictures and drawings withdrawn. The shell scene does not supply the decision. |
| 233, X1, X2, X3, X4 and X5 | d232:46-86, d229:46, d230:44-70 | Floor, rule and rescue cards turned down. Checked the gate scene, new facing, far triangle and offset bar. |
| 234, X1, X2 and X3 | d234:38-66, difficulty, calm choice and useful adjustment | Sock trial, scarf demonstrations, calm and goal cards. The new balance difficulty is personal and the cards are withdrawn. |
| 235, X1 | d235:50-68, event and connected reason | Teacher's beat memory and station gestures. The child supplies the meaning of a different experience. |
| 236, X1 | d234:48-76, d235:50-74, d236:38-52 | Cards filed, folder closed and starting point changed only at the private visit. No complete model story is supplied. |
| 237, X1 and X2 | d229:54-76 and d230:44-70 | Closed jacket, diagonal target, partner cards and helper withdrawal. The required actions are performed independently. |
| 238 and 239, E1 | d229:54-76 and d237:56-64 | Unused departure, open gear and teacher-only guide. |
| 238 and 239, E2 | d230:44-70 and d237:64-68 | Fresh near mark and long aid. No rescue card or modeled response during the check. |
| 238 and 239, E3 | d229:38-46 and d232:62-86 | Pond picture and drawing prompt 1. No adult or safety equipment appears in the reserved picture. |
| 238 and 239, E4 | d232:48-60 | Separate floor spot and spoken float invitation. |
| 238 and 239, E5 | d232:50-60 | Separate kick invitation after the rest. No floor card visible. |
| 238 and 239, E6 | d232:48-50,80-86 | Drawing prompt 2 and blank covered panel. No explanation supplied during the assessment. |
| 238 and 239, E7 | d234:48-76 and d236:56-62 | Drawing prompt 3. Earlier reflection record withheld. |
| 238 and 239, E8 | d234:52-76 and d236:56-62 | Drawing prompt 4 linked to the child's own difficulty. |
| 238 and 239, E9 | d235:50-74 and d236:56-62 | Drawing prompt 5. A new personal occasion is invited. |
| 238 and 239, E10 | d235:52-74 and d236:48-62 | Drawing prompt 6 linked to the preceding experience. No supplied reason. |
| 238 and 239, E11 | d229:54-60, d230:44-56 and d237:38-44 | Both routines previously taught. Checked teacher key, family picture card, prompt sheets and assessment directions. The within-group hearing concern is noted above. |
| 240, X1 | d240:49-63, priority repair and changed starting point | Folded reminder and returned sheets reclosed before the final independent demonstration. |

No further demonstrable answer giveaway, wrong key, missing scored item or factual picture contradiction was found. Safety references were checked as listed in the section report. Anticipated errors remain curriculum judgments from memory. This was a document and data read, with no live classroom, equipment or rendered-art trial.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:229": {"courses/physical-education-grades-k-to-2/u22-1/d229.md": "a9af2dd5303d69e4"}, "day:physical-education-grades-k-to-2:230": {"courses/physical-education-grades-k-to-2/u22-1/d230.md": "95e9ce84b3db47e7"}, "day:physical-education-grades-k-to-2:231": {"courses/physical-education-grades-k-to-2/u22-1/d231.md": "f0d4de606ed0ef94"}, "day:physical-education-grades-k-to-2:232": {"courses/physical-education-grades-k-to-2/u22-1/d232.md": "ddff713dbc8a2f85"}, "day:physical-education-grades-k-to-2:233": {"courses/physical-education-grades-k-to-2/u22-1/d233.md": "6d0a94d270de20c8"}, "day:physical-education-grades-k-to-2:234": {"courses/physical-education-grades-k-to-2/u22-1/d234.md": "be87cd591f9032fa"}, "day:physical-education-grades-k-to-2:235": {"courses/physical-education-grades-k-to-2/u22-1/d235.md": "e1a7ea38f4fd4f37"}, "day:physical-education-grades-k-to-2:236": {"courses/physical-education-grades-k-to-2/u22-1/d236.md": "ea3d281f0241437a"}, "day:physical-education-grades-k-to-2:237": {"courses/physical-education-grades-k-to-2/u22-1/d237.md": "813d5e7f4159ebad"}, "day:physical-education-grades-k-to-2:238": {"courses/physical-education-grades-k-to-2/u22-1/d238.md": "c9dde2bd5e6dae93"}, "day:physical-education-grades-k-to-2:239": {"courses/physical-education-grades-k-to-2/u22-1/d239.md": "429af2d387ca86b6"}, "day:physical-education-grades-k-to-2:240": {"courses/physical-education-grades-k-to-2/u22-1/d240.md": "67cdf656294eb2d9"}} -->
