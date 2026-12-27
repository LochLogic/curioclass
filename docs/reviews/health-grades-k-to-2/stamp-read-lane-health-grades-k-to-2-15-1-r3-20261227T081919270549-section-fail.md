STATUS: FAIL  
Line: section health-grades-k-to-2 15.1

I read the complete section plan, all 19 non-day pieces, unit 15, the relevant course rules and ledger rows, and the three teaching days. The section builds a coherent sequence from inviting a peer through carrying out and reflecting on a movement goal. The standard schedule supports the intended evidence. The alternate calendar leaves the observation and revision dates inconsistent with the actual lessons. This needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u15-1.md:129,147,149,168`, `record.md:70` | FIRM | handoff | The observation and revision instructions use fixed school days even when the section moves. `scope-and-sequence.md:19,278-279` puts day 77 in week 23 when either sensitive unit is omitted. That is school day 393, ten school days after the prescribed revision on 383 and nine after the feedback return on 384. With both omitted, day 77 falls on 403. The required second-week revision cannot precede the exit that produces it. | Define 378 and 383 as the standard calendar only. Anchor week one to the actual day 76, the initial revision to the actual day 77, and feedback and revision to the following school day. Give the corresponding five-day observation windows for each shifted schedule. Apply the same rule to `record.md` and both teaching pages. |
| `noor.md:8,13-17` | SOFT | content | The teacher note directs cutting the second strip, which contains the calendar, two checks and a blank. The movable break, desk and rug required in `u15-1.md:141-143` are on the third strip. The individual response sets help, but the pair preparation is unclear. | Keep the first two strips intact as the illustrated record. Cut apart the third strip for the movable schedule and break. Specify the additional individual response sets separately. |
| `u15-1.md:194-196` | SOFT | other | The final field still says there is no course source table and lists pictures, cards, charts and a roster as unmade. `sources.csv:185-188` and the existing pieces establish otherwise. | Cite source rows 15A through 15D, remove completed pieces from the outstanding list, and retain the unfinished assessment sheets, local checks and pending specialist reads. |

Counts: 1 FIRM, 2 SOFT

**Data fixes for the lead:** In `handbacks.csv`, rows 371-374, and `materials.csv`, row 366, qualify routine 384 as the first school day following the actual day 77. Retain 384 as the standard-calendar example.

**For the layer above:** none. The scope and sequence supplies the alternate weeks. The section needs to apply them.

**For the layers below:** Carry the corrected observation windows into `d076.md:100` and `d077.md:95-99`. The days report also identifies an advance-notice handoff, a helper key and the exit classifications.

**Checked / not checked:**

- Read fields 1 through 11, the day 78 assessment plan, all supplied pictures and teacher notes, the family materials, chart, feedback note and observation record.
- Checked the five assessment groups individually.

| Assessment item | Teaching evidence | Answer exposure checked |
|---|---|---|
| 1a, invitation | `d075.md:44-56` | The Imani playground scene is reserved. The invitation card is withdrawn. |
| 1b, usable role | `d075.md:44-56` | The clapping pattern and its possible roles are absent from rehearsal. |
| 1c, encouragement | `d075.md:44,48,56` | `play.md:8` reserves the attempted response. No cheer is supplied. |
| 2a, identify goal | `d076.md:46-50,68`, `d077.md:95` | The child's unannotated goal is the permitted evidence. |
| 2b, describe attempt | `d076.md:46-50,70,94,100` | The teacher's dated record stays private. The chart alone cannot establish doing. |
| 3a, what worked | `d077.md:43-51,65` | The assessment uses both weeks, with the halfway note covered. |
| 3b, difficulty | `d077.md:43-47,65,97` | Noor's explanation is absent. A blank does not supply a cause. |
| 3c, next decision | `d077.md:43-51,65,95-99` | The updated record is permitted. Earlier advice and the note are covered. |
| 4, indoor activity | `d075.md:42`, `d076.md:46-50,68-70` | `rain.md:8-13` supplies the weather problem without an activity answer. |
| 5a, timing choice | `d076.md:68-70`, `d077.md:43-51` | `art.md:8-13` shows drawing materials. Either time is accepted. |
| 5b, reason | `d076.md:46,70`, `d077.md:43,65` | The drawing-time reason is reserved. Only the reason is scored. |

- The ordinary assessment totals 2 + 7 + 8 + 6 + 2 + 3 + 2 = 30 minutes. Six private hearings require 6 × 45 seconds = 4½ minutes embedded in 21 minutes of parallel work. The short schedule transfers ten minutes to routines. Day 84 uses 5 + 4 × 5 + 5 = 30 minutes.
- Verified the goal-setting and encouragement indicators against the [2024 National Health Education Standards](https://shapeamerica.org/standards/health/new-he-standards/). Verified the activity context, goal action and peer encouragement against [HECAT Physical Activity, PA-1, PA-43 and PA-59](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_pa.pdf), and hygiene, rest and available help against [HECAT Personal Health and Wellness, PHW-1 and PHW-45](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf). The opportunity claim is supported by [Strategies for Classroom Physical Activity in Schools, page 6](https://www.cdc.gov/physical-activity-education/media/pdfs/2019_04_25_Strategies-for-CPA_508tagged.pdf#page=6). The section appropriately excludes a duration or intensity target from scoring.
- Anticipated errors are marked from memory in the plan. Classroom timings remain untested estimates. No outside factual conclusion in this read rests solely on memory.
- Both `dayshape.py` reports returned zero mismatches. `frame.py check health-grades-k-to-2` returned zero failures. The filtered lesson command reported zero failures for all 19 pieces. The repository-wide command had not finished beyond the requested paths. Print rendering was disabled for the read-only sandbox.
- Day 78 is unwritten. Its eventual student sheets, delivery and handback implementation could not be checked. Visual polish and local supervision arrangements were outside this read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:15.1": {"courses/health-grades-k-to-2/u15-1/art.md": "63d356bd66f6c87d", "courses/health-grades-k-to-2/u15-1/chart.md": "35e6d01bef7e7c9a", "courses/health-grades-k-to-2/u15-1/dance.md": "29c514c6f010e4f8", "courses/health-grades-k-to-2/u15-1/faces.md": "11e46d1c4daee136", "courses/health-grades-k-to-2/u15-1/family.md": "fc611c0f1b7d3526", "courses/health-grades-k-to-2/u15-1/goal.md": "da78d7a95fbcbb76", "courses/health-grades-k-to-2/u15-1/invite.md": "20c84327a433d312", "courses/health-grades-k-to-2/u15-1/leave16.md": "96d2614e7272c1ee", "courses/health-grades-k-to-2/u15-1/leave17.md": "d41a357c38559ace", "courses/health-grades-k-to-2/u15-1/noor.md": "525b7a726a5f645d", "courses/health-grades-k-to-2/u15-1/note.md": "aade92aa2ce84c8f", "courses/health-grades-k-to-2/u15-1/opener.md": "c414744d2f27dbce", "courses/health-grades-k-to-2/u15-1/park.md": "4be4d937855f02bd", "courses/health-grades-k-to-2/u15-1/play.md": "bdae226aa08dbca6", "courses/health-grades-k-to-2/u15-1/rain.md": "2f8435840d8816db", "courses/health-grades-k-to-2/u15-1/record.md": "c3153dec8db2c0cc", "courses/health-grades-k-to-2/u15-1/repair.md": "3fcc6ea2264bc2b2", "courses/health-grades-k-to-2/u15-1/routines.md": "54220ea85c3186e2", "courses/health-grades-k-to-2/u15-1/symbols.md": "8e8605a6c30eda6c", "docs/courses/health-grades-k-to-2/u15-1.md": "bfa04dc5729a4e9d"}} -->
