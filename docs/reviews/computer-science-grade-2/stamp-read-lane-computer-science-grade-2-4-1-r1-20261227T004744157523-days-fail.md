STATUS: FAIL  
Line: days computer-science-grade-2 21-25

I read all five day files in order, including teacher directions, student pages, home routes, shortened routes, credits and Tomorrow, against their section blocks and CSV rows. All five have visible retrieval, a substantive all-child check, named independent work and an exit. The day 25 partner task requires movable sets that the print directions do not provide. The shared closing-time fault is counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d025.md:20,63` | FIRM | one-adult | Line 63 gives both partners a turn to shuffle the five examples and verify the result. Line 20 supplies one extra cut-apart strip for the class. `mixed.md:7` keeps the student strips whole. Fifteen pairs sharing one movable set need 15 × 2 × 45 = 1,350 seconds, or 22.5 minutes, for the verification turns alone. The second round has 90 seconds. | Have pairs use their intact strips. One child points to the examples in a new order while the other checks both groups. Switch after 45 seconds. Keep the single cut set for demonstration. If the section timing fix moves this rehearsal, retain the same pointing procedure there. |
| `d024.md:55` | SOFT | content | The four bare seats in `s04-P24-7` repair invitation error D. `items.csv:193` assigns the question to `g2-ai-training-data`, although it tests `g2-data-questions`. The actual task and repair are correct. | Change only the item's `skill` cell to `g2-data-questions`. |
| `d023.md:59-63` | SOFT | one-adult | The children outside the bookmark group can spend nearly nine minutes drawing two winners and repeatedly checking the same tallies. They have named work, but the second stretch gives them little further to produce. | During the observation, have each listener independently reconstruct both invitation totals from the six seats, then mark the four newly counted choices and check the result against the original sketch. Use the existing mat back and slips. |
| `d025.md:18-21,31` | SOFT | handoff | The page reserves private turns for unclear day 23 drawings, but the materials list and `materials.csv:77` omit those earlier bookmark sheets from day 25. The opener supplies the procedure and the private records have been saved. | List the previously collected bookmark sheets needed for clarification, keep them private and bring back only the relevant child's original sheet during that child's turn. Include day 25 in the bookmark sheet's `used_days`. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 21 | 0 | 0 |
| 22 | 0 | 0 |
| 23 | 0 | 1 |
| 24 | 0 | 1 |
| 25 | 1 | 1 |

**Data fixes for the lead:**

- `items.csv`, `s04-P24-7`, `skill` → `g2-data-questions`.
- `materials.csv`, `bookmark sheet`, `used_days` → `23 25 27`. Add “Bring an unclear earlier drawing back privately on day 25 if needed” to `note`.
- `days.csv`, day 25, `supplies` → add `bookmark sheet` for that conditional return. The timing change is listed once in the section report.

**For the layer above:** The final-four-minute scheduling conflict and proposed day 25 allocation are in the section report. No additional change is needed above the days.

**Checked / not checked:**

- **Day 21.** Retrieval lines 37-41, fingers and correction lines 53-55, independent build and day 20 group lines 59-61, exit and handoff lines 69-71 and 99. The parts total 3 + 5 + 3 + 8 + 4 + 7 = 30. X21 draws on asking, observing and measuring at lines 45-49. `span.md:11` supplies the two records without naming either collection method.
- **Day 22.** Retrieval lines 37-41, boards and recount line 53, independent work and A/B repair lines 59-61, exit and handoff lines 69-73 and 100. The parts total 3 + 3 + 5 + 8 + 3 + 8 = 30. X22 draws on refining and checking a question at lines 45-55. The shelf picture and slip supply the judgment and objects without supplying a revised question.
- **Day 23.** Retrieval lines 37-41, cards and corrective demonstrations lines 53-55, independent work and C repair lines 59-63, exit and handoff lines 71-73 and 100. The parts total 3 + 4 + 4 + 10 + 3 + 6 = 30. X23 follows the invitation comparison at lines 45-55. `visits.md:11` supplies the sequence. Connecting the departure to the opening of voting is the child's work. E1 follows day 22 lines 47-55 and 69-71. Neither bookmark version prints a checkable question.
- **Day 24.** Retrieval lines 37-39, cards and retracing line 49, D and J work lines 55-57, silent practice exit and handoff lines 65-67 and 94. The parts total 3 + 3 + 5 + 10 + 3 + 6 = 30. X24 follows lines 43-51 and 57. The four 20-second scans plus 40 seconds for the feature decision and two 90-second partner rounds total five minutes. Both routes remain available on `paths.md`, and `perch.md` withholds the label. The practice key matches all eight training examples.
- **Day 25.** Retrieval lines 37-39, all-child signals and correction line 47, independent predictions and J repair lines 51-53, observation lines 55-59, exit and handoff lines 67-69 and 96. The parts total 3 + 3 + 5 + 12 + 3 + 4 = 30. X25 follows lines 43-53. `mixed.md` and `broad.md` give the training evidence and supplied guess without stating the explanation. Both cover versions preserve E1's independent question task, taught on day 22. The five predictions and two sitter misses agree with `poses.md` and the key.
- **One adult and independent minutes.** The observation groups work simultaneously. Three private turns cost 3 × 60 = 180 seconds on day 23, and five cost 5 × 60 = 300 seconds on day 25. Those fit their drawing windows exactly. The observation group's independent task time is five plus three minutes on day 23 and five plus five on day 25, excluding directions, partner telling and filing. Day 25 listeners have five minutes of trials plus three minutes and 45 seconds of checking before packing. The other days provide eight, eight and ten minutes of individual tasks respectively, with the specified teacher groups.
- **Handoffs and marking.** Checked day 20's private return, all four within-section handoffs and the scheduled day 26 transfer and day 27 returns against `handbacks.csv:52-59`. Ordinary exit notes cost 30 × 10 seconds = five minutes. Shelf sketches cost 30 × 20 seconds = ten minutes. Fifteen observation drawings add five minutes on days 23 and 25. The receiving pages for days 26 and 27 remain unwritten.
- **Reading and safety.** Student page counts from `lesson.py` are 49, 40, 44, 48 and 45 words. The print directions require reading all words and pictures aloud. The additional sheets and prompts introduce no independent reading burden above 150 words. Home routes total 23, 20, 19, 20 and 20 minutes. The examples use classroom objects, fictional groups, anonymous choices and paper pictures. No personal disclosure or live poll is required.
- **Mechanical checks.** Both day-shape reports were clear for these days. The ordinary lesson check could not create its temporary rendering directory. The rendering-disabled check reported zero failures on all five pages and only the three notes about unwritten receiving days. The fallback frame check passed. Printed side counts and physical exit-slip fit were not verified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-2:21": {"courses/computer-science-grade-2/u04-1/d021.md": "c81b047a56f0adcf"}, "day:computer-science-grade-2:22": {"courses/computer-science-grade-2/u04-1/d022.md": "eb52fdd0819d711c"}, "day:computer-science-grade-2:23": {"courses/computer-science-grade-2/u04-1/d023.md": "0ec4b942e2230213"}, "day:computer-science-grade-2:24": {"courses/computer-science-grade-2/u04-1/d024.md": "a9d29a41cd10498c"}, "day:computer-science-grade-2:25": {"courses/computer-science-grade-2/u04-1/d025.md": "c0d36a2e71d0e8b9"}} -->
