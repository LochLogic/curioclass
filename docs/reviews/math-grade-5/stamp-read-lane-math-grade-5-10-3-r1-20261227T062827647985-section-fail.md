STATUS: FAIL  
Line: section math-grade-5 10.3

I read the complete section plan, all five pieces, the full unit plan, the relevant course rules and CSV records, and the three day pages. The mathematical progression is sound, and the assessment papers preserve independent work. The section needs corrections to its practice cases, its day 145 makeup schedule and its compressed-year schedule before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-3.md:106,126 | FIRM | content | The planned practice cases contradict the course data. Day 144 starts at 3 and 9, while `items.csv:784` and `ledger.csv:1180` start at 5 and 15. Day 145 supplies (0,3), (3,9), (6,15), while `items.csv:792` supplies (1,5), (4,11), (7,17). `LESSON-DAY.md:350-351` explicitly directs correction of the plan when the data overrules it. | On line 106 use starts 5 and 15, followed by 7 and 21, then 9 and 27. On line 126 use (1,5), (4,11), (7,17). Retain both existing relationships and the scale check. |
| u10-3.md:126,131 | FIRM | timing | The first twelve solo minutes for owed H1T consume all ten minutes promised for the preceding exit repair. A student who submitted X144 with error M but missed H1T gets no gap repair. `handbacks.csv:169` reserves ten minutes. With the graph, the minimum is 12 + 10 + 9 = 31 minutes against 24, even before separate tens work. The same collision affects the 45-minute path. | Keep the twelve-minute makeup and nine-minute graph. Reserve a separate supervised ten-minute gap repair for any student owing H1T who also needs M. Give any additional tens repair its own five minutes, with independent axis preparation during plotting. Carry this exception into d145. |
| u10-3.md:112 | FIRM | timing | The short-year fold works in a 60-minute meeting only. Its allocation is 5 + 10 + 5 + 15 + 4 + 12 + 9 = 60. `scope-and-sequence.md:181-183` also expressly provides for folding the meetings in a 45-minute timetable. Neither this plan nor d144:88 supplies that path. The shortfall is fifteen minutes before any makeup. | Add a distinct 45-minute combined schedule. For example, use five minutes of retrieval, five of aligned modeling, six of guided transfer with the individual board check, four of independent transfer and explanation, four of H1Q revision, twelve of H1T and nine across the two exits. Use the first exit as the independent generation case. Explicitly retain separate repair and makeup appointments. Reconcile the shorter-period selections with the lead as described below. |
| u10-3.md:30,44 | SOFT | content | The quoted E143 and E145 prompts are incomplete copies of `items.csv:688,690`. E143 omits the instruction to use the table. E145 omits the grid instruction and the explicit requirement to label both axes with evenly spaced units. The actual item rows contain the directions. | Replace each quotation with its complete CSV stem, including the axis-label requirement. |
| u10-3.md:85,121 | SOFT | other | The two Hard to see statements paraphrase their corresponding data rows. Their meaning is substantially preserved. | Copy `hard-to-see.csv:144,146` verbatim, including “while keeping their positions together” and “in a single row.” |
| opener.md:10-18 | SOFT | content | The opener explains correspondence and transfers but leaves most of the adult explanation of graphing and scale in the section plan. `LESSON-DAY.md:32-33` assigns the adult explanation and error register to the opener. | Add the distinction between position and coordinate, the equal-interval test, and short descriptions of A and C. Explain why a half-unit can occupy several grid spaces. |

Counts: 3 FIRM, 3 SOFT.

Data fixes for the lead: Keep the existing practice items and keys. In `materials.csv:434`, change `used_days` for Green and Gold from `143` to `143 144`. In row 437, change Reading strips from `145` to `145 146`. These are the actual response sheets returned for correction. The day 143 and 145 instructions explicitly leave the corresponding exit slips blank or direct all answers onto the separate sheet.

For the layer above: Reconcile `scope-and-sequence.md:164,181-183` for the 45-minute compressed year. The ordinary shorter-period allocation already occupies 5 + 10 + 15 + 10 + 5 = 45 minutes. The combined meeting additionally protects two exits and sixteen minutes of hierarchy work. Specify that the combined meeting replaces the ordinary shorter-period allocation, with a reduced practice and synthesis allocation and both assessment products preserved. No change to the standards or full-year calendar is needed.

For the layers below: Carry the corrected practice cases and day 145 makeup exception into the day instructions. Restore the late H1Q handoff, the planned F contrast and the missing shorter-period transfers identified below. Give the combined meeting its own workable late-paper route.

Checked / not checked:

- Read `lessons.txt` first, followed by the section plan, opener, Growing rows, Reading strips, Green and Gold, Triangle groups and days 143-145 in order.
- Compared the section against unit 10, the applicable frame and scope lines, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN, AGENTS and the relevant course data. Checked all three instrument IDs.
- Both verbose `dayshape.py report` runs completed. Neither named this section or its days. Their findings concerned days 52, 75, 76 and 97.
- The filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. `frame.py check math-grade-5` returned zero failures. Direct read-only `check_piece` and `new_piece_gates` checks returned no failures for all five pieces.
- Verified the public preparation pages for [Generate Patterns](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-9/preparation.html), [Interpret Relationships](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-10/preparation.html) and [Patterns and Ordered Pairs](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-11/preparation.html). The sequence, lesson purposes and stated CC BY 4.0 credits agree.
- Checked the opposite strip arrows, fractional values, twelve-by-twelve blank grid, three-row exit table and triangle measurements in source. Rendered pagination was unavailable.
- The anticipated misconceptions are marked from memory in the plan and data. The timing estimates are untested. No outside factual finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.3": {"courses/math-grade-5/u10-3/opener.md": "ffb4b8f5743e32c7", "courses/math-grade-5/u10-3/rules.md": "34383d8eac9d40a7", "courses/math-grade-5/u10-3/strips.md": "06dcbbc750364442", "courses/math-grade-5/u10-3/table.md": "47eaf6f36dfc0764", "courses/math-grade-5/u10-3/triangles.md": "2fd461b15e248ba7", "docs/courses/math-grade-5/u10-3.md": "aa5fbf82a0144060"}} -->
