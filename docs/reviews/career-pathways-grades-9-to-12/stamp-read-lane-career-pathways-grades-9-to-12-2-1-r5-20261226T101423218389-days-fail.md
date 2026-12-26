STATUS: FAIL
Line: days career-pathways-grades-9-to-12 13-20

I read d013.md through d020.md in full and in order, including teacher, student and At home instructions, the matching section blocks, materials, exit variants, keys and returns. All eight days have the required engine structure, visible retrieval, a teacher response to the showing, independent work and an individual exit. Day 16 loses a specific practice step required by both plans. The shared Education schedule and evidence faults are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d016.md:42–48,54–56,66 | FIRM | lost | `s02.md:463` specifies “Predict where a different design would fail.” `u02-1.md:437` requires that prediction before the showing. The lesson explains a worker's adaptation and shows selected fragments, then asks students to name their own test condition. Neither that question nor the later comparison of two already failed attempts asks for the prediction. The latter is also the first part cut on the short path. | Within the existing two instructional minutes, give a separate causal example. For instance, a dispatch plan sends every request to one desk that can handle eight when ten arrive. Have students predict the failure point before revealing the result. Then retain the last minute for each student's own test condition and the teacher's scan. Add the prediction as a practice row and include it before P16-2 on the student and home paths. |
| d013.md:60–62 | SOFT | timing | The five-minute partner schedule allocates 120 + 45 + 45 + 90 = 300 seconds. It leaves no separate interval for revisiting the interview, reading the access paragraph, identifying the barrier and reviewing the sentence frame. Some of that work could occur during inspection, but the page does not say how. | Allocate 45 seconds to the account and frame, 75 seconds to inspect the column, 45 seconds each to exchange explanations, and 90 seconds to record the limit. Total 300 seconds. |
| d014.md:70,76–84 | SOFT | engine | The Education exception gives two minutes for its order and five to collect, while the subsequent general instructions tell everyone to use four minutes for the order. The special schedule can be reconstructed from the section, but its endpoint is unclear on the teacher page. | End the Education paragraph with “This replaces the remaining Groups and Exit ticket timings. Stop after the five-minute collection.” Keep its individual order and full collection. Apply the section's planning correction at the same time. |
| d015.md:43–45,110–112 | SOFT | other | The survey teaching sequence checks P15-4 before the universal showing P15-2. The student page prints them in reverse order. | Move the surveys-only P15-4 line above P15-2. |
| d017.md:46–48,115–117 | SOFT | other | The ecology demonstration checks P17-3 before P17-2, while the student page places the general showing first. | Move the ecology-only P17-3 line immediately above P17-2. |
| d019.md:45–49,112–114 | SOFT | other | The web demonstration checks P19-3 before P19-2, while the student page prints the general showing first. | Move the web-only P19-3 line immediately above P19-2. |

Counts: 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 1 |
| 14 | 0 | 1 |
| 15 | 0 | 1 |
| 16 | 1 | 0 |
| 17 | 0 | 1 |
| 18 | 0 | 0 |
| 19 | 0 | 1 |
| 20 | 0 | 0 |
| **Total** | **1** | **5** |

**Data fixes for the lead**

Add a practice row `s02-P16-6` to `items.csv`, day 16, stretch 2, unit 2.1, teacher-judged guided practice, skill `g10-cd1-steering-habits`, version 1. Suggested stem: “A practice dispatch desk can handle eight requests before closing. Ten arrive. Where will this plan fail, and why?” Key and positive sample: “The desk runs out of capacity before closing. Two requests remain.” Negative sample: “The plan will probably work.” Keep P16-2 and all scored exit versions unchanged. Increase the day version when its question set changes.

**For the layer above:** none beyond the findings already counted in the section report.

**Checked / not checked**

- **Mechanical checks.** `dayshape.py shape` returns a 45-minute block, 11 solo minutes for explicit teaching and five daily solo minutes plus 20% across a project run. The two verbose reports found zero exceptions. The frame check passed. The full lesson check could not create its temporary directory. The read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` functions returned zero failures and ten notes for this section. No rendered-page or physical printing test was possible.
- **Timing.** The arithmetic below uses the actual scheduled parts. The home totals come from the lesson parser. The five-minute optional comparisons use simultaneous pairs. They do not require the teacher to hear 30 successive explanations.

| Day | Classroom minutes | Independent work and alternate paths | At home |
|---|---|---|---:|
| 13 | 8 + 6 + 6 + 11 + 5 + 9 = 45 | Eleven-minute independent block includes the three-minute E12 group. Drop Partners first. | 37 |
| 14 | 1 + 2 + 10 + 13 + 5 + 14 = 45 | Even a student needing all ten readiness minutes has the subsequent 13-minute work block. Non-equipment paths move five cleanup minutes into work. Education has 10 simultaneous trios and one 15-minute teaching turn. See the section finding. | 40 |
| 15 | 5 + 2 + 25 + 5 + 8 = 45 | The ordinary work block is 2 + 19 + 4. Education substitutes two 15-minute turns for work and Groups. Each turn is 2 + 6 + 5 + 2. The two application intervals give ten individual minutes. The shortened concurrent route uses 15 + 10 work minutes and drops five optional minutes. | 36 |
| 16 | 5 + 3 + 18 + 5 + 14 = 45 | Work is 2 + 12 + 4. The equipment exit is 4 + 5 + 5. Paper paths move five minutes to work. | 34 |
| 17 | 5 + 3 + 18 + 5 + 14 = 45 | Same allocation as day 16. The buyer exchange takes 90 seconds within the task. The twist trial precedes the five-minute cleanup. | 34 |
| 18 | 5 + 5 + 21 + 5 + 9 = 45 | Work is 2 + 15 + 4. The buyer exchange consumes 90 seconds where assigned. | 34 |
| 19 | 5 + 5 + 21 + 5 + 9 = 45 | Work is 2 + 15 + 4. The exit preserves four minutes for the answer and five for collection. | 34 |
| 20 | 5 + 4 + 22 + 5 + 9 = 45 | Revision is 10 + 6 + 6. The earlier exit group meets during the first three minutes. The fresh notice and filing take 5 + 4. | 38 |

- The project run requires 63 independent minutes across its seven 45-minute days. Even a conservative Education route counting only the two five-minute application/planning intervals on day 14, ten application minutes on day 15, 16 minutes each on days 16 and 17, 19 each on days 18 and 19, and 19 on day 20 gives 109 minutes. The run clears its solo floor. The regular short paths remove optional comparisons and retain the independent work, showing and collection.
- The daily marking allowances are explicit. Day 13 has 30 × 70 seconds = 35 minutes. Days 14–19 each have 30 × 60 seconds = 30 minutes. Day 20 has 30 × 20 seconds = 10 minutes. These are after-class allowances. The 30-minute field-day allowance matches `s02.md:505`. Actual marking speed was not observed.

**Exit and check coverage**

The following references identify the teaching and the material inspected for each assigned ticket. Each numerical range includes every version in that range. I matched its individual order to the selected field, the question in `items.csv`, the teacher key and the corresponding replacement where applicable.

| Day and items | Where the skill is taught | Where I checked for the answer |
|---|---|---|
| 13, X1 | d013.md:44–58 teaches routes, credential time, wage units and comparisons. | `model.md:16–24`, all 14 comparison sheets, the three practice prompts and d013.md:64–66,114–118. The map-cabinet deadline is fresh. The evidence issue is counted above. |
| 14, X3–X16 | d014.md:43–47,51–68,70–74. First-turn briefs 01, 07, 12, 16, 21, 27, 33, 37, 41, 47, 52, 58, 62 and 67 supply the worked fragments and decision constraints. | Orders 001–014, the selected first-turn model and task, retry sheet, teaching master, station record, returned comparison and student instructions. The individual orders require a different decision. |
| 15, X17–X30 | d015.md:43–59 teaches evidence selection, record checking, sampling, measured exceptions and responses. The corresponding second-turn briefs are 02, 08, 13, 17, 22, 28, 34, 37, 42, 48, 53, 59, 63 and 68. | Orders 015–028, field records, teaching slips, employer sheet, feedback contrasts and d015.md:106–118. The invitation example and the refill-poll ticket use different cases. |
| 15, X31–X32 | d015.md:49–53 and the deeper-63 and route-63 records teach comparing available capacity and training loads with the requirement. | Orders 029–030 and both replacement sheets. The route key wording is noted above. |
| 16, X33–X46 | d016.md:44–58,119–121 teaches identifying failure, adapting and retesting. Briefs 03, 09, 13, 18, 23, 29, 35, 38, 43, 49, 54, 60, 64 and 69 supply individual cases. | Orders 031–044, covered reveals, trial sheet, earlier work and teacher examples. The support's sliding-foot problem is distinct from the earlier flat-card load test. The missing prediction is recorded above. |
| 16, X47–X48 | d016.md:54–56 and deeper-64/route-64 teach revising after an uncovered requirement. | Orders 045–046, replacement records and the turn log. Neither record prints the new counter or training-center solution. |
| 17, X49–X62 | d017.md:44–58,117–124 teaches combining ideas and testing them. Briefs 04, 10, 14, 18, 24, 30, 35, 39, 44, 50, 55, 60, 65 and 70 supply the applications. | Orders 047–060, field sheets, trial and twist records, staffing displays and ecology demonstration. The ecology lists each contain 1–12 once. The demonstration's two-per-set draw does not supply the required five-per-set selections. The twist fallback gives observations after the sketch and still requires a verdict. |
| 17, X63–X64 | d017.md:54–56 and deeper-65/route-65 teach combining and checking separate quantities. | Orders 061–062 and both replacement sheets. The new capacities must be combined and checked against the requirement. |
| 18, X65–X78 | d018.md:43–57,112–116 teaches changing a method, preserving comparable evidence and judging its effect. Briefs 05, 10, 14, 19, 25, 31, 36, 40, 45, 51, 56, 61, 66 and 71 apply that routine. | Orders 063–076 and all corresponding task records, including the military account. Every order supplies equal opportunities and a detection objective. The learner must choose from the results. No earlier worked verdict supplies that choice. |
| 18, X79–X80 | d018.md:43–53,57 and the two 66 replacements teach comparing method results. | Orders 077–078, the replacement records and field log. The two records use the intended permit and training contexts. |
| 19, X81–X94 | d019.md:43–61,114–120 teaches dated evidence, constraints, accessible navigation and checking a shorter procedure. Briefs 06, 11, 15, 20, 26, 32, 36, 40, 46, 51, 57, 61, 66 and 72 supply the applications. | Orders 079–092, the continuing field work, dated perspectives, practice voices, keyboard example and grid example. The practice keyboard path does not contain the new host's capacity or release decision. |
| 19, X95–X100 | d019.md:53–61 and the 66, 57 and 46 deeper/route sheets teach checking a dated shortfall or completed amount on the replacement path. | Orders 093–098, replacement program calculations and earlier saved hours. The route-specific wording issue is counted above. |
| 20, X2 | d020.md:42–52,106–110 teaches acting on comments, revising a decision, reviewing evidence and changing a plan line. | `model.md:26`, `revision.md:14–50`, prior drafts, the calendar example and d020.md:58–62. The grant delay is fresh. The missing figure requirement is counted above. |

- Verified the carried E12 correction and grade 9 readiness exception against d012.md:49–51,79 and d013.md:36–38,56,96. Verified the R1–R4 retry and E13 return at d014.md:51–70. The subsequent warm-ups return the preceding work and the named small groups verify its repair. The employer sheet returns on day 16.
- Day 20 correctly reserves the marked notice for day 22 or day 31 on the short path. Days 21, 22 and 31 are unwritten in this checkout. Their receiving instructions cannot yet be verified. The section schedule and handback records give the intended destinations.
- Checked seated cutting, counted supplies, card loading limits, paper-only substitutes, disclosure instructions, private plans and adult leave-out choices. No additional safety FIRM found. No physical trials, independent classroom observations or rendered-image review were performed. No finding relies solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:career-pathways-grades-9-to-12:13": {"courses/career-pathways-grades-9-to-12/u02-1/d013.md": "30f9b530d5c38f16"}, "day:career-pathways-grades-9-to-12:14": {"courses/career-pathways-grades-9-to-12/u02-1/d014.md": "6915dfd1a2056f2d"}, "day:career-pathways-grades-9-to-12:15": {"courses/career-pathways-grades-9-to-12/u02-1/d015.md": "9b92d19b8817134e"}, "day:career-pathways-grades-9-to-12:16": {"courses/career-pathways-grades-9-to-12/u02-1/d016.md": "a72c1bbcba1b4bfc"}, "day:career-pathways-grades-9-to-12:17": {"courses/career-pathways-grades-9-to-12/u02-1/d017.md": "eee2c969cb339bbf"}, "day:career-pathways-grades-9-to-12:18": {"courses/career-pathways-grades-9-to-12/u02-1/d018.md": "8c2a09008d17d148"}, "day:career-pathways-grades-9-to-12:19": {"courses/career-pathways-grades-9-to-12/u02-1/d019.md": "044d5df5c4378337"}, "day:career-pathways-grades-9-to-12:20": {"courses/career-pathways-grades-9-to-12/u02-1/d020.md": "bc06cc82e097ff16"}} -->
