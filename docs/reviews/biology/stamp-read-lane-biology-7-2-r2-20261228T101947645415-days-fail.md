STATUS: FAIL  
Line: days biology 99-101

Read all three days in order, including the teacher, student and home paths, their referenced pieces, all 26 item rows and corresponding wrong answers, and the available preceding and receiving material. The three exits test fresh applications of taught ideas. The engines run in substance on the ordinary schedule. The blocking issues are the missing data records for questions used to judge guided repairs and the incomplete handoff into day 102.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d099.md:59`, `d100.md:58`, `d101.md:58` | FIRM | lost | `LESSON-DAY.md:54–56,291–294` requires every question students answer to have an item row. Day 99 checks a prediction, two independent tests and a challenge. Day 100 checks which of two surviving adults contributed more. Day 101 checks which parental feature tracks offspring. None has its own matching practice row. P99-7, P100-9 and P101-7 are different, deliberately reserved retry cases. The first repairs cannot be recovered from their data keys. Counted once where this repeated omission starts. | Add the three guided practice rows specified below and reference them in the respective five-minute parts. Keep all six existing independent retries separate. Use the same references on the short paths. |
| `d101.md:94`, `u07-2.md:44`, `../u07-3/d102.md:35,55,59,85` | FIRM | handoff | The section requires two retry needs to reach day 102 separately from the two first repairs. Tomorrow explicitly promises both. Day 102 has D in Warm-up and C in Partners. “Recheck the day 101 group first” supplies neither a fresh D nor a fresh C decision. `handbacks.csv:142–143` contains only the first repairs. On the short path the first five minutes of On your own already receive C. The remaining 12 minutes are assigned to two six-minute translations. Adding two serial two-minute retries would require 5 + 4 + 12 = 21 minutes in a 17-minute part. | Add separate D and C retry rows and fresh spoken choices on day 102. Move one minute from Together to On your own on both schedules. Use three Together rounds of 40 seconds to respond and 60 seconds to scan, then one minute for correction. In the resulting 18-minute independent part protect the first five minutes, use two 30-second marks, and scan each for 90 seconds during the 12 minutes of translations. This costs students 5 + 1 + 12 = 18 minutes. Teacher scans take 180 seconds for retries plus 300 seconds for the two translation checks, within the 720 seconds of translation work. Update the receiving section block and short path together. |
| `d099.md:59` | SOFT | content | The B repair asks for an access prediction followed by sequence and fossil tests of ancestry. Those tests cannot test the access prediction. The intended contrast between a prediction and an established explanation is recoverable, but the directions can make them look like one investigation. | Ask for a new prediction about a proposed ancestry branch, two independent types of evidence that could test it and a result that would challenge it. |
| `d100.md:46` | SOFT | engine | The teacher accepts any access-based forecast, appropriately, but the section plan specifically calls for revisiting the original advantage when many assume it must continue. The day names only omitted access as the trigger. | Add “If many predict that the advantage must continue, retrace which step originally depended on opening strength.” Use the existing final minute. |
| `d101.md:48` | SOFT | content | The general direction offers supported or proposed. The separate-cross direction then names only two supported responses. A teacher could inadvertently supply the transmission classification when explaining the alternative marks. | Say “For the separate cross, use a dashed mark for a proposed link, one solid stroke for support with a known DNA location, or two solid strokes for support with the location unknown.” Give the choices before students decide. |
| `d101.md:52` | SOFT | one-adult | The individual-cue allowance is 10 × 6 = 60 seconds. Three rounds can each have ten misses in different students, yielding as many as 30 distinct students while no single link exceeds one-third. The stated cue allowance would cover only ten. The class contrast can handle that case in the same minute. | Trigger the class contrast when more than one-third of students miss **any** link across the three rounds combined. Otherwise give the individual cues. Keep all three scans unchanged. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 99 | 1 | 1 |
| 100 | 0 | 1 |
| 101 | 1 | 2 |
| Total | 2 | 4 |

The missing guided-question rows affect all three days and are counted once on day 99. The outgoing handoff is counted once on day 101.

Data fixes for the lead:

Add these teacher-judged practice rows to `data/plans/biology/items.csv`, with `stretch=7`, the indicated day and section, `check=practice`, `path=spoken`, and matching negative samples in `wrongs.csv`. Keep the existing item IDs unchanged.

| Item and section | Stem | Needed for has it | Wrong answer and letter |
|---|---|---|---|
| `s07-P99-8`, 7.2, HS-LS4-1, `bio-evidence-common-ancestry` | A proposed fork places two living groups together. Give one prediction, name two independent kinds of evidence that could test it, and describe a result that would challenge the fork. | A testable prediction, two independent tests such as sequences and fossil order, and dependable conflicting evidence that warrants reconsideration. | A theory is only a guess, so no test matters. B |
| `s07-P100-10`, 7.2, HS-LS4-2, `bio-natural-selection-factors` | Two adults survive. One leaves no surviving young and the other leaves several. Which contributes more to the next generation? Explain. | The second adult contributes more surviving offspring despite equal survival. | Both contribute equally because both survived. E |
| `s07-P101-8`, 7.2, HS-LS4-2, `bio-natural-selection-factors` | Compare the tunnel and fast-water records. Which parental feature also appears in offspring raised alike? What does the other record leave unproved? | Fin stiffness tracks parents under common care. The pad record does not establish transmission of acquired thickness. | The acquired pads must pass to offspring. D |
| `s07-P102-6`, 7.3, HS-LS4-2, `bio-natural-selection-factors` | Under identical care, young resemble parental petal patterns but lack parental tears. Which feature has evidence of transmission? | Petal pattern. | The tears. D |
| `s07-P102-7`, 7.3, HS-LS4-2, `bio-natural-selection-factors` | Both stem forms were recorded before grazing began. Could grazing have produced the original difference? | No. The difference came first. | Grazing supplied the needed form. C |

Use each positive answer above as the meeting sample and the corresponding wrong answer as the nonmeeting sample. Prefix the `steps` cells with `Needed for has it:`. Label the two new retry records invented for practice and add their cases to the receiving section's ledger.

Add these rows to `data/plans/biology/handbacks.csv`:

| from_day | to_day | what | where | minutes | error | note |
|---|---|---|---|---:|---|---|
| 101 | 102 | Independent retry D | On your own | 2 | D | Minutes 6 to 7 on either path. If still due, s07-P102-6. Mark in 30 seconds and scan for 90 seconds during translation work. |
| 101 | 102 | Independent retry C | On your own | 2 | C | Minutes 8 to 9 on either path. If still due, s07-P102-7. Mark in 30 seconds and scan for 90 seconds during translation work. |

For the layer above:

- Resolve `s07.md:117` as specified in the section report. Retain the daily evidence required by `days.csv:100–102` and I4.
- The receiving section's `u07-3.md:91–93` needs the day 102 timing and retry amendment in the handoff finding. Preserve both graph translations required by `s07.md:115`.

Checked / not checked:

- **Day 99 engines.** I1 at lines 37–39 retrieves the fork and parental choices. I2 at lines 47–51 has every student jot, a teacher scan and both response branches. I3 at lines 61–63 and 87 preserves the independent chain and retry marks. I4 at lines 65–67 and 93–95 returns C and E to day 100. Day 98's actual page was absent from this checkout. Its plan, X98 row and recorded handbacks were checked instead.
- **Day 100 engines.** I1 at lines 36–38 retrieves timing and reproductive contribution. I2 at lines 42–46 requires a forecast with an access reason and a teacher response. I3 at lines 56–60 gives the E group its own slot and everyone else the output comparison. I4 at lines 66–68 and 94–96 routes C and D into day 101.
- **Day 101 engines.** I1 at lines 36–38 retrieves timing and the transmission route. I2 at lines 48–54 checks three individual classifications and each proposed count. The explicit explain phase starts from the pod comparison. I3 at lines 60–62 and 86 retains the individual fish revision. I4 at lines 64–66 and 92–94 supplies the exit and flags both needs, with the receiving-page fault above.
- **Day 99 arithmetic.** 7 + 8 + 15 + 15 + 5 = 50 minutes. Launch uses 270 + 150 + 60 = 480 seconds. The trio run takes 60 + 2 × 210 + 120 = 600 seconds, followed by the five-minute contrast. The short path takes 45 minutes. With a relocated repair, 15 − 5 − 2 × 0.5 = 9 minutes remain for Water, plus the two independent marks. Scans overlap the main task.
- **Day 100 arithmetic.** 7 + 7 + 10 + 16 + 5 + 5 = 50 minutes. Launch uses 120 + 90 + 150 + 60 = 420 seconds. The guided run again takes 600 seconds. Independent work allows five minutes of repair, one minute of marks and ten minutes for Feeders. Share takes 1 + 2 + 2 = 5 minutes. Dropping it gives 45 minutes.
- **Day 101 arithmetic.** 7 + 5 + 11 + 5 + 17 + 5 = 50 minutes. Together uses 3 × (30 + 90) + 60 + 45 + 45 + 150 = 660 seconds. The short path takes 45 minutes. A relocated five-minute repair leaves 12 minutes of individual work, including the marks, above 25% of that shortened block. The three ordinary independent allocations total 48 minutes. Even the paths with guided repairs protect the investigation run's 20% floor.
- **Shared logistics.** Each five-minute correction allows 150 seconds for opening, modeling and response, followed by 30 × 5 = 150 seconds for checking. Each retry allows 30 + 30 × 3 = 120 seconds. Preparation is 3 + 5 = 8 minutes. Marking is 30 × 20 = 600 seconds per day. Each exit reserves the final minute for collection. Home plans total 34, 35 and 38 minutes.
- **X99, `items.csv:599`.** Growth potential and competition are taught at `d099.md:43–45`, inherited access and differential reproduction at lines 55–57, and the independent chain at line 63. `d069.md:47–49` distinguishes survival and contribution. Checked the student page, Nectar, Water, earlier colony practice and spoken directions. Day 95's filled nest holes supply a related limit, but no head-width comparison, tied survival or forecast that answers X99.
- **X100, `items.csv:600`.** `d084.md:51–55` teaches transmission evidence, `d095.md:36,60` contrasts inherited instructions and environmental response, and `d099.md:43,57` supplies inheritance and reproductive contribution. `d100.md:42–60` tests changed access, equal production and a claim about use. Checked Pods, Feeders, student questions and the read-aloud. Neither the study choice nor the decisive pair is supplied before the ticket.
- **X101, `items.csv:601`.** `d099.md:43–57,63` teaches the causal chain. `d100.md:52,60` practices interrupting a causal link. `d101.md:38,44–58,62` distinguishes transmission evidence and applies the four factors. Checked both crosses, the fish outlines, Two ponds, the model directions and student page. No worked seedling chain or marked transmission break is given away.
- All existing practice and retry IDs were traced to their prompts and keys. No existing key was found to reject a defensible answer. The ordinary and fallback fish records support different levels of inference, which the key distinguishes.
- Using `lesson.words()`, the independently read frame, required prompts, individual record and applicable exit total approximately 166, 143 and 185 words respectively, excluding explicitly read-aloud material. All are within the 450-word course cap and the section's 200-word target.
- Both requested dayshape reports returned no finding for these days. The ordinary `lesson.py check` stopped at the unavailable temporary directory. The nonprinting run reported zero failures for all three days and only the three kit-number notes. Direct `check_day`, `check_piece`, `new_day_gates` and `new_piece_gates` checks found no target failures. The repository-wide nonprinting run had not finished at last observation. Printed pagination and physical classroom timing remain unverified.
- Source verification and its browser-check limitation are recorded in the section report. No additional factual claim here depends on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:100": {"courses/biology/u07-2/d100.md": "3b86b333bb487fb5"}, "day:biology:101": {"courses/biology/u07-2/d101.md": "29fba3c91c8c995e"}, "day:biology:99": {"courses/biology/u07-2/d099.md": "e1a125a12f6a14ff"}} -->
