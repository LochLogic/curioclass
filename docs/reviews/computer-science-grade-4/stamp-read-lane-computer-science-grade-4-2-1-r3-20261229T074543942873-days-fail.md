STATUS: FAIL  
Line: days computer-science-grade-4 7-10

I read all four day files in order, including their headers, teacher instructions, student pages, home versions, shorter paths and handoffs. Each ordinary session totals 40 minutes and each stated short session totals 30. The four daily exit questions are taught and use fresh cases. The day pages need correction where the practice key is released and where the printed materials disagree with the supply ledger. The separate engine and revision faults originating in the section plan are counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d007.md:61` | FIRM | content | The teacher is told to reveal the practice key after the bead entries. `opener.md:18` says to keep that key private. The single file also contains the exact future pattern prediction, sums, clap locations, library classifications and team and park answers at `key-practice.md:22-26`. Revealing the named sheet exposes later questions students are meant to answer themselves. | Replace the final instruction with “After both entries are in, write only the two restored bead destinations on the board. Keep the practice key private.” Use the same restriction for the earlier self-check at line 53. |
| `d007.md:47,51` | SOFT | content | The modeled trace performs the event, repeat and choice, but does not explicitly have children identify the function of each line as requested in `days.csv:8`. The numerical trace itself is present. | During the model point to 1 as the event, 2 as the repeated action, 3 as the choice and 4 as the routing instruction. Ask navigators to name those functions during replay. |
| `d008.md:38,65-68` | SOFT | key | The slide check gives only the preferred routine, while `items.csv:89` accepts another safe sequence that identifies the fault and tests the change. The single circled-column signal can look like a rejection of such a response. | State that the circled 4 checks the class routine. Inspect another safe sequence before treating the response as a misconception. |
| `d009.md:91,107` | SOFT | handoff | The radio result is to be recorded under Life, but the day omits the section's direction to collect the response on the retained strip. A student could leave it in a notebook that the teacher never receives. | Specify that the child labels the radio on the saved strip, hands it in with the folder and receives any Life flag on the day 12 card. |
| `d010.md:19,31,41` | SOFT | mechanical | The day requires the laptop strip that day 4 saved for this lesson. `materials.csv:13` confirms its day 10 use, but the `days.csv:11` supplies cell omits it. The strip is actually available, so this is a data discrepancy without a missing classroom resource. | Append `laptop strip` to the day 10 supplies cell and retain the existing header and preparation instructions. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 7 | 1 | 1 |
| 8 | 0 | 1 |
| 9 | 0 | 1 |
| 10 | 0 | 1 |

Data fixes for the lead:

- `days.csv`, day `10`, `supplies` cell. Set it to `algorithm folder, algorithm record, algorithm slips, rule cards, rule sheet, laptop strip`.

For the layer above: The early pair release, shortened revision and folded closing check are reported once in the section report. No additional higher-layer change is required by the day-only findings.

Checked / not checked:

- Both day-shape reports returned zero deviations. The combined report checked eight written teaching days and 22 planned teaching days.
- The requested lesson check could not create temporary print files. With printing disabled, the filtered checks reported zero failures for all four days. `frame.py check computer-science-grade-4` returned zero failures.
- The remaining lesson notes concern section-plan numbers and the unwritten receiving days 11 and 12. Their actual receipt of materials and flags cannot yet be confirmed.
- Checked the full and short schedules, role order, prior-day promises, 15-pair exchange arrangement, student slips, figures, teacher moves, classroom safety and home alternatives. Day 9's disclosure wording carries the steps in `docs/courses/health/APPROACH.md:80-83`.
- Used `lesson.words()` on the ordinary student page, assigned practice pieces and exit prompt together. The resulting base totals were 296, 242, 250 and 299 words respectively, before excluding teacher-read text. Additional retained panels are used selectively. The course cap is 350 independently read words. Printed dimensions and actual reading or writing speeds remain untested.
- Applied the current kit 21 teacher-prose rule in `voice.txt:1-4` and `lesson.py:602-606`. The four teacher counts are 814, 846, 960 and 944 against the applicable 960-word ceiling.
- Verified the two park statements against the [National Park Service timed-entry page](https://www.nps.gov/romo/planyourvisit/timed-entry-permit-system.htm) and [October 30, 2023 public correspondence](https://parkplanning.nps.gov/showFile.cfm?projectID=100042&sfid=739720#page=1). The simulations remain clearly identified as invented. The predicted error patterns rest on the unit author's memory.

**Engine and timing review**

| Day | Retrieval and teacher check | Solo work and exit | Arithmetic |
|---|---|---|---|
| 7 | Kite and walking-path retrieval at lines 37-41. Boards and correction at 53. The pair-release ordering fault is recorded above. | Ten minutes of individual pad decisions and stories, or two five-minute stories. Kite and prior decision misses receive coaching. E7 and Tomorrow at 69,102. | Full 7 + 5 + 8 + 10 + 4 + 6 = 40. Short 7 + 3 + 7 + 10 + 3 = 30. Together uses 165 + 240 + 75 = 480 seconds, or 105 + 240 + 75 = 420. |
| 8 | Remote, sign and stand retrieval at 36-40. Prediction jot, full scan and correction at 44-46. | Two five-minute individual rounds for B and C, including open kite flags. E8 and Tomorrow at 76,107. | Full 7 + 5 + 7 + 10 + 4 + 7 = 40. Short 7 + 3.5 + 5 + 10 + 4.5 = 30. Short Launch uses 15 + 120 + 75 = 210 seconds. |
| 9 | Individual library classifications at 38. Destination jots and correction at 42-44. The folded radio and stand alternatives are at 91-97. | Twelve minutes of divided individual authorship and testing, eight on the short route. B and C have separate rounds. E9 and Tomorrow at 66,107. | Full 3 + 5 + 12 + 11 + 4 + 5 = 40. Short 3 + 3 + 8 + 5 + 6 + 5 = 30. Six exchanges of two pairs plus one circle of three covers all 15 pairs. The seven-minute full revision discrepancy is counted above. |
| 10 | Gate histories and tray retrieval at 39-41. Count-off jot and corrective action at 45-47. | Ten minutes of individual comparison and repairs, with A in Warm-up and B and C in separate solo rounds. E10 and Tomorrow at 76,105-107. | Full 8 + 4 + 10 + 10 + 4 + 4 = 40. Short 8 + 3.5 + 5 + 10 + 3.5 = 30. The B inspection takes 10 children × 2 cards × 3 seconds = 60 seconds. Larger groups self-check. |

The ordinary large-mark scans allow 30 seconds to respond and 30 × 3 = 90 seconds to inspect. The 75-second retry allocation allows 15 seconds to model, 30 to respond and 10 × 3 = 30 to inspect the smaller group. On the two project days, 22 of 80 minutes are allocated to individual work, or 27.5%. Their combined work periods are 23 and 20 minutes respectively. Ordinary exit sorting is 30 × 20 seconds = 10 minutes per day. The conditional after-class library scan adds 90 seconds on the combined short day 9 route.

**Individual exit review**

| Exit | Teaching evidence | Answer search and judgment |
|---|---|---|
| `s02-X7` | `d007.md:45-53,57-61` teaches the starting cue, repeated action, jump, unused path and stop. | Checked trail, kite, rearranged trail, ink, beads, package sketch, student page and spoken model. None supplies the parcel trace. Correct sequence is 1, 2, 3, 5 with two rings and delivery only. |
| `s02-X8` | `d008.md:44-59,63-68` teaches counted compression, conditional action, testing successive results and stopping. | Checked both strips, the clap table, student prompts, flag pictures and worked rewrite. The flag specification provides the required behavior. Students still construct the shorter algorithm and demonstrate both trials. The key correctly requires lowering both flags and bowing only for stripes. |
| `s02-X9` | `d007.md:47-61`, `d008.md:50-68`, `d009.md:42-58` teach numbered starts, counted actions, separate landing lines, feedback, revision and rerunning both choices. | Checked the route sheet, retained trail, signal pictures, student instructions and reader-note example. Neither ending is supplied. The key accepts distinct working endings and successful first attempts. |
| `s02-X10` | `d010.md:39-53,55-68` teaches running both rules from reset, identifying winners and exclusions and explaining the causal rule. | Checked the tray, team and park cards, chart headings, both dated views and the preceding discussion. No practice sheet gives the puzzle allocations. Elm wins by size and Oak by trade. Either side of a correct comparison can justify the result. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-4:10": {"courses/computer-science-grade-4/u02-1/d010.md": "1190a31033f39f66"}, "day:computer-science-grade-4:7": {"courses/computer-science-grade-4/u02-1/d007.md": "c4025df812ed09b5"}, "day:computer-science-grade-4:8": {"courses/computer-science-grade-4/u02-1/d008.md": "ab915bab7fe4902a"}, "day:computer-science-grade-4:9": {"courses/computer-science-grade-4/u02-1/d009.md": "4415e1de5c6fb8f7"}} -->
