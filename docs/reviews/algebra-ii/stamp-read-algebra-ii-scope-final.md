STATUS: PASS
Line: ss algebra-ii (trusted final read)

I read docs/courses/algebra-ii/scope-and-sequence.md in full and the scope columns of every row of data/plans/algebra-ii/days.csv (160 rows). I judged them against the frame (docs/courses/algebra-ii/frame.md), the course rows in frames.csv and course-list.csv, and the 26 alg2- progression rows in data/progressions/math.csv. I also used the Algebra I, Geometry and Physics day maps where the ledger and calendar quote them. Unit count, order, names, day spans, weeks, check days, readiness slots, added load days, modeling-prompt days and the focus arithmetic all agree with the frame. The read found two FIRM faults. First, an owned code was never placed, and a day note claimed the code belonged to Algebra I. Second, check 2 took no new sample from unit 1, although the frame asks for new sampling on units 1 to 4. Both are fixed in the scope's home, with one matching item row added to the unit 3 plan, and the result after fixes is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 57, day 68; scope-and-sequence.md:68, :70, :119, :21 | FIRM | ladder gap / false ownership claim | alg2-rational-exponents owns F-BF.B.4 and F-BF.B.4a (math.csv; frame unit 3 lists both and says day 68 completes both). F-BF.B.4 was on no day (sequence.py: "unit 3: standard F-BF.B.4 is on no day"). Day 57's note said "F-BF.B.4a remains owned by Algebra I", and the scope called the work a "contribution". | Day 57 codes: `F-BF.B.4; F-BF.B.4a; A-REI.A.2`. The note now reads "F-BF.B.4 and F-BF.B.4a are owned by alg2-rational-exponents; Algebra I supplied the linear case." Day 68 codes add `F-BF.B.4` before `F-BF.B.4a`. In the scope, the unit 3 text says "owned nonlinear inverse work on day 57" and "carry F-BF.B.4 and F-BF.B.4a"; the window 68 row says "complete F-BF.B.4 and F-BF.B.4a, taught on day 57"; the ledger says "used in the nonlinear inverse day 57". |
| days.csv day 111; scope-and-sequence.md:132 | FIRM | contradicts frame | The frame's check 2 calls for "new sampling on units 1 to 4". Days 110 and 111 sampled units 2, 3 and 4 only, with no unit 1 code. | Day 111 codes add `F-BF.A.2`, and skills add `alg2-sequences`. The note's short responses now "translate a savings sequence between recursive and explicit rules (unit 1)" inside the existing 25 minutes. The scope's check 2 row now reads "short rational-equation, unit 1 sequence-translation and series probes". |
| scope-and-sequence.md:44 | SOFT | precision | "quadratic-equation reasoning first used on day 20": days 16 and 18 already retrieve it in openings. | Accept, or change to "first used in a main task on day 20". |
| scope-and-sequence.md:24 | SOFT | precision | alg1-quadratic-formula is said to be retrieved on "days 64 to 67", but day 67 does not name it. | Accept, or change to "days 64 to 66". |
| days.csv day 140 | SOFT | wording | "Children with sampling gap A get a support card and a partner on days 137 to 139": grade 11 students, an undefined label, and a note about earlier days placed on a later row. | Accept; reword at the day layer. |
| days.csv day 136 | SOFT | consistency | Respond codes list F-IF.C.7c where day 135 scored the parent F-IF.C.7. | Accept. |
| days.csv days 64, 76 | SOFT | kind label | sequence.py notes that each is a Fluency day that is the first day for a code. Both practice methods Algebra I started or that were taught on days 73 to 75, so the label is defensible. | Accept. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: frame.py notes "Seams does not name m8-integer-exponents". The frame's Seams table leaves out the grade 8 integer-exponent handoff, although the frame text and the scope both give it day 45 readiness. It is only a note, and I made no edit.

For the layers below:
- docs/courses/algebra-ii/s03.md:21 and :96 still say F-BF.B.4a is "owned by Algebra I" / "ownership remains in Algebra I".
- Its days table mirror (s03.md:192, :203) still carries the old day 57 and day 68 codes and note.
- Unit plan 5 or the course-level check writer should add the new day 111 unit 1 sequence item.

Checked:
- Units 14+31+24+23+14+24+21 = 151; 151 + 9 course-level days = 160. Days run 1 to 160 with no gaps. Units sit at 1–14, 15–45, 46–69, 73–95, 96–109, 113–136 and 137–157. Checks are on 70–72, 110–112 and 158–160. Weeks: day d is in week ceil(d/5), and every unit and check week claim matches.
- Every stretch and unit value matches. Sections run at most six days. Kinds are 67 Understanding, 49 Application, 21 Fluency, 13 Check and 10 Respond. school_day is blank, and safety cells are empty, as the math rules require.
- There are 120 base-lesson rows, in order (11, 26, 19, 18, 11, 19, 16), with 7 modeling days and 33 ours days. Each modeling prompt sits where the frame puts it.
- Every code owned by the alg2- rows is taught before it is assessed. That now includes F-BF.B.4. The ~ contributions are not counted as owned.
- The readiness slots fall on days 1, 14, 45, 72, 95 and 136, each with the frame's rows. Day 112 is retrieval only.
- The ledger day ranges match the actual Algebra I and Geometry day maps. For example, Geometry has completing the square on days 110–111 and 125, scaling on 84–105 and arcs on 134–160. Physics unit 6 runs on days 77–92 (weeks 16–19).
- Focus table, recomputed from the days.csv notes: 130 counted days, 6490 minutes and 4095 focus minutes, so 63.10 percent. Each unit row matches.
- Budgets add up: 5+20+25 = 50; day 158 has 5+20+15+10. The shorter path has 3+22+10+5 = 40, and day 31 has 3+17+20. Ten folds of 50 minutes take 8,000 down to 7,500 minutes over 150 meetings.
- The prerequisite-table citation's code list (N-RN, N-Q, algebra, F-IF, F-BF.A.1, F-LE.A.1, S-ID.A.2, S-ID.C.7, S-IC.A.1) matches the published high school criteria table.
- Sensitivity controls match the frame: unit 7 uses supplied anonymous outcomes, unit 4 has no casualty figures, money amounts are fictional, and half-life uses archaeology data.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv days 57 and 68 now place F-BF.B.4, and day 57's false ownership note is corrected. scope-and-sequence.md lines 21, 68, 70 and 119 now name F-BF.B.4 and F-BF.B.4a as owned. To keep the gate from adding a fault, I added one matching day 68 item row for F-BF.B.4 to docs/courses/algebra-ii/s03.md. It reuses E5a/E5b, with the minutes counted once.
2. days.csv day 111 adds an F-BF.A.2 unit 1 sequence-translation probe inside the existing short-response time, and scope-and-sequence.md line 132 says so.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (the F-BF.B.4 note is gone); frame.py: 0 failures for algebra-ii. Gate: 0 new failing lines. Result after fixes: PASS.

Process note: I ran one read-only `git diff --stat` by mistake, which the brief forbids. It changed nothing.

Final message to the lead: STATUS PASS for algebra-ii scope. The read found 2 FIRM and 5 SOFT. Both FIRM are fixed. (1) The owned code F-BF.B.4 was on no day, and day 57 claimed F-BF.B.4a belonged to Algebra I; days 57 and 68 now place F-BF.B.4 with corrected notes. (2) Check 2 sampled no unit 1 code, against the frame; day 111 gains an F-BF.A.2 probe. Files changed: docs/courses/algebra-ii/scope-and-sequence.md, data/plans/algebra-ii/days.csv, and docs/courses/algebra-ii/s03.md (one day 68 item row for F-BF.B.4, which the gate required). sequence.py: 0 failures. Gate: 0 new failing lines. The s03.md text still says Algebra I owns F-BF.B.4a; this is listed for the unit plan layer.

<!-- read-hashes {"ss:algebra-ii": {"docs/courses/algebra-ii/scope-and-sequence.md": "e9f112045f6af2bc", "data/plans/algebra-ii/days.csv": "d3ae3e26b29ea767"}} -->
