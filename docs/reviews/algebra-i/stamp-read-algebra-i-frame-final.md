STATUS: PASS
Line: frame algebra-i (trusted final read)

I read the whole Algebra I frame against itself, its frames.csv and course-list.csv rows, all 28 alg1- progression rows, and the m6-, m7-, m8-, geo-, alg2- and grade 12 rows it hands to or from. Units, days, ownership, hand-offs, models and the week calendar all hold. The read fails on one hard fault, the frame timing left open at t145#2: the frame's own minute budget has no slack, so the 20-minute mid-unit assessments and the day 1 readiness check cannot fit in it as written.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/algebra-i/frame.md:8 (with :254, :261, :266) | FIRM | part cannot run in its minutes | Line 8 fixes every day as a 5-minute opening plus the base lesson, "written for a class period of at least 45 minutes": 5 + 45 = 50, with no minutes to spare. The same line puts a 20-minute mid-unit assessment "inside a lesson" in units 2 and 7, with "no day moves". Units 2 and 7 have no free day: unit 2 is 26 kept lessons + 3 = 29 and unit 7 is 24 kept lessons + 3 = 27. The Source map marks those lessons "keep (the lessons are adapted as they stand)". So the host day needs 5 + 20 + 45 = 70 minutes in a 50-minute day. The frame names no lesson that gives up the 20 minutes. | In line 8, name the host lesson in each unit (for example "unit 2 base lesson n, unit 7 base lesson m") and state its split: "5-minute opening, 20-minute mid-unit assessment, 25 minutes of base lesson n with activities x and y cut". In the Source map rows for Alg1.2 and Alg1.7, split that lesson out of "keep" with the decision "adapt: trimmed to 25 minutes for the mid-unit assessment". |
| docs/courses/algebra-i/frame.md:8 and :13 (with :258) | FIRM | part cannot run in its minutes | Day 1 holds kept base lesson 1 (Source map: Alg1.1 lessons 1 to 5 "keep") with the hook, plus a 10-minute readiness check in its last ten minutes. By line 8's own day, that is 5 + 45 + 10 = 60 minutes. Even with no opening on day 1 it is 45 + 10 = 55 minutes, over the 50 in frames.csv. Days 17 and 83 are respond days the course writes itself, so they can fit the check. Day 1 cannot. | In line 8 (and line 13), state day 1's split: "Day 1 has no spaced opening. Base lesson 1 runs in 40 minutes (activity x cut), then the 10-minute readiness check." In the Source map, mark Alg1.1 lesson 1 "adapt (trimmed to 40 minutes for the readiness check)" instead of keep. |
| docs/courses/algebra-i/frame.md:158 | SOFT | completeness of begun list | Unit 4's "Begun here, completed by the later owners" list omits F-BF.B.4 and F-BF.B.4a. The prose above it covers them, and alg1-inverse-functions carries both as begun codes. | Make the list read "A-REI.D.11; F-BF.B.3; F-BF.B.4; F-BF.B.4a; F-IF.B.4; F-IF.C.7b". |
| docs/courses/algebra-i/frame.md:155 and :159 | SOFT | wording | "Readiness day:" in units 1 and 5 reads as a whole day. Lines 8, 13 and 267 make readiness a ten-minute check, on day 1 and day 83, and the day counts include no readiness day. | Replace "Readiness day:" with "Readiness check (ten minutes, day 1 after the hook):" in unit 1 and "Readiness check (day 83's last ten minutes):" in unit 5. |
| docs/courses/algebra-i/frame.md:159 and :281 vs :247 | SOFT | internal tension | Unit 5's "Check set adds" cell and the Source map keep the savings-plan prompt as a candidate extension, but For the lead item 5 says the scope and sequence drops it. | Drop the savings-plan candidate from line 159 and line 281, or add "(dropped in the scope and sequence; For the lead 5)" after each one. |
| docs/courses/algebra-i/frame.md:34 and :41 | SOFT | citation | m7-two-step-inequalities is cited as "IM 7.6, lessons 13 to 16". The row's notes say "IM 7.6, lessons 13 to 17". | Change both cells to "IM 7.6, lessons 13 to 17". |
| docs/courses/algebra-i/frame.md:14 | SOFT | day reference to check | By the frame's own count, unit 3's days 47 to 56 are base lessons 1 to 10 (day 57 is the modeling prompt and day 58 the end-of-unit assessment), so day 53 is base lesson 7. The rows place lesson 7 under alg1-correlation-causation (lessons 7 to 10) and residuals under alg1-scatter-linear-models (lessons 4 to 6, days 50 to 52). The "day 53 residual plot" may therefore be off by a day. | Confirm the day of the residual-plot product. If it is base lesson 6, write "day 52 residual plot and fit judgment". |
| docs/courses/algebra-i/frame.md:156 | SOFT | wording | Unit 2 says it "starts A-CED.A.3 ... each finished later and named in its owner", but A-CED.A.3 is owned and finished in this same unit (alg1-inequalities-two-variables) and is listed in its Owned standards cell. | Write "starts A-CED.A.1, A-CED.A.2, A-REI.A.1 and N-Q.A.2, each finished later and named in its owner; A-CED.A.3 begins in the opening section and is finished in this unit's inequalities section". |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none. Every alg1- row fits the frame honestly. Two rows deliberately split a code across units: alg1-linear-vs-exponential owns F-LE.A.3, which is finished in unit 6, and alg1-scatter-linear-models owns the parent S-ID.B.6 with part a in Algebra II. The frame states both splits openly.

Checked:
- frames.csv (7 units, 160 days, 50 to 50 minutes, 5 a week, 32 weeks) and course-list.csv (grade 9, prefix alg1-, catalog algebra-1). The frame matches both.
- Unit days: 17 + 29 + 13 + 21 + 24 + 20 + 27 = 151, plus 9 check and respond days = 160. Each unit is its kept lesson count + 3: unit 1 is 14 days (lessons 6 to 8 merged), then 26, 10, 18, 21, 17, 24. 132 base lessons and 128 supports lessons sum correctly.
- Every named day sits where it belongs: days 10, 17, 18, 23, 26, 29, 45, 52 to 58, 82, 83, 106, 128, 153, 156, 158 and 159.
- The week ranges for units and checks are correct at 5 days a week. The ELD (days 43 to 46, 84 to 99) and SEL (week 23) timings are correct.
- All 28 alg1- rows are placed once in the units, and each unit's Owned standards cell equals the rows' bare codes. No row of another grade is claimed.
- No alg1- row assumes another alg1- row, so the assumes chain permits any unit order. Every assumes entry appears in the pickup table, and the IM citations match the rows (one SOFT noted).
- Every later row that assumes an alg1- row is in the hand-off table, and each target assumes its source.
- Each begun code's later owner exists as named: A-SSE.A.1 and A-SSE.A.1a, A-SSE.A.2, F-IF.B.4, F-IF.C.7b, F-BF.B.3, F-BF.B.4 and F-BF.B.4a, S-ID.B.6a, A-REI.D.11, A-REI.C.7, A-REI.B.4b, the N-Q codes, F-IF.C.7d and S-CP.B.8.
- The content stated for each owned code covers that code's CCSS text: S-ID, A-REI, A-CED.A.4, F-IF, F-LE.A.1 to A.3, A-SSE.B.3a and B.3b, N-RN.B.3 and F-IF.C.9.
- The model origins in Models carried match the rows' model_in and model_out.
- Every cross_subject lean on the 28 rows appears in Cross-subject.
- `python -X utf8 scripts/frame.py check` gives algebra-i 0 failures (note: 7 units, 160 days, 151 + 9).
- Lens docs/agents/lenses/math.md, docs/RUBRIC-MATH-HS.md, AGENTS.md "Reads and stamps" and DEFAULTS.md.

Not checked: scope and sequence, days.csv, unit plans, days. Also not checked: the base text itself (the Windows source path is not on this machine), other subjects' rows and frames behind the cross-subject weeks, and the Algebra II day numbers (57, 68) the frame quotes.

The read found 2 FIRM (the frame timing left open at t145#2). Both fixed in the frame and re-checked:
1. Units 2 and 7 name the host lesson of the mid-unit assessment (unit 2 base lesson 13, unit 7 base lesson 12) and its minutes: the day's opening and the lesson's warm-up and cool-down give way to the 20-minute assessment, and the activities and synthesis keep 30 minutes. The source map marks both lessons adapted (trimmed).
2. Day 1 no longer holds a readiness check after a full base lesson: unit 1's checks sit in the 5-minute openings of days 2 and 3, after day 1's hook (lines 8, 13 and the respond-days row).
SOFT fix applied: "Readiness day:" now reads "Readiness check:" in units 1 and 5. Other SOFTs accepted. No other line changed. `frame.py check`: 0 failures. Result after fixes: PASS.
<!-- read-hashes {"frame:algebra-i": {"docs/courses/algebra-i/frame.md": "dbae171e732b5a12"}} -->
