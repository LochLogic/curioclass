STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-i 39-42

I read all four day files in order, including teacher, student and home work, and compared them with their section blocks, item rows, source pieces, error routes and adjoining handoffs. All four run the prescribed engine order and meet the scheduled minute floors. Days 39, 40 and 42 pass at the day-file layer, subject to the separate piece corrections above. Day 41 fails because it leaves part of its sole technology teaching assignment underdeveloped and gives inaccurate economics definitions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d041.md:29-39,111-117` | FIRM | lost | The day 41 goal requires how irrigation, the plow, wheel, sail, metalworking, copper and tin mining and animal power raised productivity. `s04.md:43,55,130` makes this the sole teaching day and calls for matching each technology to its productivity effect. The lesson explains irrigation, rolling and plowing, but merely traces imports, names metalworking and describes animal pulling. Each student then explains only one chosen motion. The mining-to-tool-to-output connection and the separate contribution of animal power can go untaught before the farm exit. | In Teach, explicitly connect distant copper and tin extraction to material for metal tools, then explain how a durable cutting edge can increase work completed in equal time. In Together, contrast a person pulling a load with an animal pulling it and explain the possible change in loads per worker-hour. Have everyone make short, separate method-to-task matches as the pictures appear, then complete the existing independent one-motion explanation. Keep the eight-row assessment chart withheld. |
| `d041.md:49,81` | FIRM | content | The lesson defines trade as moving goods from production to sale. That describes transportation. It also defines demand as what buyers want at a given price, omitting ability to buy. These distinctions matter because X41c assesses demand for workshop services. See [EconEdLink's Trade lesson](https://www.econedlink.org/wp-content/uploads/2021/08/Playful-Econ-Lesson-6-Trade.pdf#page=1) and the [Federal Reserve Bank of St. Louis economics glossary](https://www.stlouisfed.org/publications/page-one-economics/2021/03/01/the-science-of-supply-and-demand). | Replace the trade sentence with “Review trade, exchanging goods or services. Transport helps goods reach buyers.” Replace the demand gloss with “Demand describes how much buyers are willing and able to buy at different prices. Compare orders at the same price.” Give that gloss before discussing sail repairs. |
| `d039.md:49,137` | SOFT | other | The teacher says to use both accounts for P39-3. The actual item asks for one numbered clue, and its key accepts one supported role. Students receive different evidence requirements. | Say “Read both accounts. Choose one numbered clue to support your claim. Keep both accounts in the folder.” |
| `d039.md:85,135-141` | SOFT | other | The support frame is given to the teacher but absent from the student writing space. `LESSON-DAY.md:207-213` calls for the frame on the student page too. | Print “Clue ___ suggests someone had to ___.” beneath P39-3. Keep the practice sheet closed during the exit. |
| `d040.md:31-43,53` | SOFT | ladder | The teacher models the Uruk pointer, but the partner direction assumes the other practice sites are still identifiable on the unmarked river sketch. It is possible to reconstruct them from the notes, though the reference point is unnecessarily uncertain. | Have each student retain the removable site pointer after each guided location check. During Partners, point from that marker to the corresponding period note. |
| `d041.md:25,101`, `items.csv:271` | SOFT | key | The loom retrieval asks “What changed?” A student can correctly report four more cloth pieces without explaining productivity. That weakens the intended grade 5 diagnostic, whose key looks for a rate comparison. | Change the final question to “What changed in output per worker-hour? Explain using the workers and time.” Make the identical change in the section plan's retrieval quotation. |
| `d041.md:43-45` | SOFT | timing | On the whole-class repair branch, the 16-minute part contains 5 minutes of comparison, 3 of solo retry and 2 of checking. That leaves 6 minutes for the freight work, or 9 explicitly independent minutes including the retry. The scheduled role passes the 13-minute floor, but actual independent time is thin for this branch. | Let students begin their own freight reading and sketch during the two-minute collection scan. Make the five-minute comparison a brief teacher model followed by individual application to the assigned row. |
| `d042.md:25-27` | SOFT | timing | The final minute allows at most 60 ÷ 30 = 2 seconds per learner to collect, distinguish two marks and record a retry, before movement between desks. The binary marks make a rapid scan possible, but individual recording has little margin. | Have students display both marks simultaneously, collect by rows, and record individual results after class. Use the final minute for the instructional scan. |
| `d042.md:33,55`, `held-42.md:10` | SOFT | key | Learning a skill displaces a delivery in the model. Training displaces a market trip in the exit. The new pottery and distribution case provides genuine transfer, but the separate cost question closely repeats the modeled tradeoff. | Model the cost of learning through an afternoon spent practicing instead of repairing a roof. Preserve the exit's market trip and the unequal-access reasoning. Use a different task from the roof example reserved for the day 43 retry, such as sorting grain. |
| `d042.md:83,107-113` | SOFT | other | The causal sentence frame appears only in the teacher supports. The student sheet has the source organizer and space for the claim, but the offered language support is missing there. | Print “More ___ could let ___ spend time on ___.” under P42-1. Withdraw it with the practice papers before the exit. |

Counts: 2 FIRM, 9 SOFT

| Day | FIRM | SOFT | Verdict |
|---|---:|---:|---|
| 39 | 0 | 2 | PASS |
| 40 | 0 | 1 | PASS |
| 41 | 2 | 2 | FAIL |
| 42 | 0 | 3 | PASS |
| **Total** | **2** | **8** | **FAIL** |

Data fixes for the lead:

- `ledger.csv:515`, `u04-1`, day 41, term `trade`. Correct the entry through the ledger script to `trade: exchanging goods or services; transportation helps goods reach buyers`. Preserve the review provenance. The earlier identical wording warrants a separate consistency check.
- `ledger.csv:1928`, `u04-1`, day 41, term `demand`. Use `demand: how much buyers are willing and able to buy at different prices; compare orders at the same price`.
- `items.csv:271`, `s04-P41-1`, optional diagnostic improvement. Retain the opening loom sentences and replace “What changed?” with “What changed in output per worker-hour? Explain using the workers and time.” Retain the existing rate key and wrong-answer classification. Update the item and day versions if changed.
- Retain `s04-X41c` as the separately printed workshop response. Its `practice` classification, Exit box and handback row work together to preserve the third question without duplicating it on the half slip.

For the layer above: The day 41 trade definition repeats the inaccurate wording carried in `ledger.csv:515`. Correct the ledger entry as specified above. No change to the required unit goals, assessment coverage, standards or minutes is needed.

Checked / not checked:

- Both day-shape reports passed. The course shape specifies `sources` on days 39, 41 and 42 and `explicit` on day 40, with a 13-minute independent-work floor.
- The standard lesson check encountered the temporary-directory sandbox failure. Its nonprinting rerun reported zero failures for each assigned day. The structural fallback passed. Printed page count and half-slip fit remain unverified.
- Checked all four invariants. Day 39 retrieves map evidence, day 40 retrieves a river region, day 41 retrieves the two economics ideas, and day 42 retrieves and retries those ideas. Each Together part names an allowed `Show:` move and a teacher response. All four exits are individual and collected.
- Verified the following classroom allocations against both sets of files.

| Day | Warm-up | Teach | Together | On your own | Partners | Exit | Total | At home |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 39 | 6 | 10 | 8 | 15 | 5 | 6 | 50 | 40 |
| 40 | 6 | 6 | 10 | 17 | 5 | 6 | 50 | 40 |
| 41 | 5 | 10 | 8 | 16 | 5 | 6 | 50 | 39 |
| 42 | 6 | 6 | 8 | 19 | 5 | 6 | 50 | 39 |

- One-adult arithmetic uses 30 students and prepared paper. Fifteen simultaneous pairs need 2 × 45 = 90 seconds per pair, leaving 210 seconds for setup, checking, revision and filing. Day 40's four guided board rounds allow 600 ÷ 4 = 150 seconds each. At 2 seconds per board, each scan uses 60 seconds, leaving 90 seconds per round for the question, marking, explanation and retry. The other Together parts each allow 480 seconds, including a 30 × 3 = 90-second individual mark scan.
- Day 39's five-minute repair leaves 10 minutes for the pulled group to complete the common task. The ten-minute repairs on days 40, 41 and 42 leave 7, 6 and 9 minutes respectively for the new common task. The other students have named work. The six-minute exits use simultaneous writing. Allowing 30 seconds to distribute prepared papers and 60 seconds to scan and collect leaves 270 seconds of response time. Detailed marking is explicitly after class.
- Verified after-class marking arithmetic. Day 39 requires 30 × 40 seconds = 20 minutes. Day 40 requires 30 × 50 seconds = 25 minutes. Day 41 requires 30 × 60 seconds plus 30 × 20 seconds = 40 minutes. Day 42 requires 30 × 50 seconds = 25 minutes. These allowances are plausible estimates, untested in a classroom.
- Checked the incoming day 38 feedback and day 55 action-file hold, the internal returns, the separate loom and farm responses, and the day 43 distribution retrieval and C, D and L repairs. All eight section exit prompts and written key answers match their data rows.
- Checked source claims against the linked evidence in the section report, the economic definitions against the sources above, and diagram content against the associated questions. No safety, disclosure or additional key fault found. No blind solve of unrelated items, rendered-art quality review or classroom trial was undertaken.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:39": {"courses/world-geography-and-ancient-civilizations-i/u04-1/d039.md": "08470e0942ad6d6f"}, "day:world-geography-and-ancient-civilizations-i:40": {"courses/world-geography-and-ancient-civilizations-i/u04-1/d040.md": "a1663095a42d1dab"}, "day:world-geography-and-ancient-civilizations-i:41": {"courses/world-geography-and-ancient-civilizations-i/u04-1/d041.md": "6bb45d3e43080a68"}, "day:world-geography-and-ancient-civilizations-i:42": {"courses/world-geography-and-ancient-civilizations-i/u04-1/d042.md": "e6f55f71c728e964"}} -->
