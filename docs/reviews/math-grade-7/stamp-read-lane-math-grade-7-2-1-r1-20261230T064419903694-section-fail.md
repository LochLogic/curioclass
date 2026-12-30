STATUS: FAIL
Line: section math-grade-7 2.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, the relevant course rules and data rows, and days 13 through 16. The section needs a timing revision before final read. The common repair has no protected time in the teaching core, and the procedure for checking written responses leaves the class without work during several long scans.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:72,91,132,155,179` | FIRM | timing | `s02.md:121` requires a five-to-ten-minute repair in the next teaching core when more than a third miss, preserving retrieval and the exit. The section puts the first five-minute repair in the opening instead. On days 14 to 16, that opening already needs 60 seconds for folders, 120 for calculation and at least 150 for reading the written results. That is 330 seconds against 300 before a common repair. The section reserves replacement practice in the core only for a second need. | Keep the private return and retrieval in the opening. On the many-miss path, designate five minutes of the next teaching core for the common repair, identifying the parallel practice it replaces on each day. Use the original cart rows on day 14, the three-row test on day 15 and the gap comparison on day 16. Retain a separate small-group slot for another need. Carry these allocations into the opener, day pages and handback rows. |
| `u02-1.md:91,109,133,157` | FIRM | one-adult | The common procedure has everyone hold up a completed answer while the teacher scans every response before continuing. Day 13 requires a labeled division statement, day 14 three quotients, and day 15 a total and marked group. Even allowing only five seconds for each complete written response, 30 × 5 = 150 seconds. A student checked first has 145 seconds left without named work. A ten-student recheck adds another 50 seconds when needed. This also applies on the shortened paths. | Split each display into successive single-feature checks, with students completing the next calculation or annotation between scans. Alternatively, read the responses in rows while the other rows continue named written work. Give the checked rows a specific comparison or revision and reserve the recheck for the students who missed. |
| `u02-1.md:139-160` | SOFT | timing | The shorter-year calendar in `scope-and-sequence.md:150-154` folds day 14 into day 15 with ten minutes of rate/table repair. The section gives no combined schedule. Adding ten minutes to the ordinary day gives 60 minutes. The existing 40-minute day 15 offers a feasible starting point. | Give the combined day explicitly. Use the 40-minute day 15 with ten minutes of day 14 rate/table work before the constant-ratio examples. Return the day 13 cart paper at this opening and identify which practice is omitted. |
| `u02-1.md:85,199`; `opener.md:16` | SOFT | other | The section offers raised intervals or raised marks, but the materials rows and preparation budget describe ordinary printed paths and checked scales only. The oral-length alternative is available, so the ordinary measurement path can run. | Name the raised-mark material and its preparation time if offered. Identify the existing spoken-length alternative for a room without it. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: In `handbacks.csv` rows `13,14,s02-X13`, `14,15,s02-X14` and `15,16,s02-X15`, retain the private opening return and revise the note to distinguish it from the five-minute common repair in the teaching core. Add the corresponding repair routing using the selected core slot. If raised marks remain, add a `materials.csv` row for day 13 specifying the prepared tactile copy and quantity.

For the layer above: none. The unit plan already permits replacement of parallel practice. The shorter calendar already specifies the ten-minute fold.

For the layers below: The day pages need the revised repair and scan procedures. The additional day-level findings concern the opening budgets, the day 13 fallback and the day 14 partner check.

Checked / not checked:

- Checked one adult with 30 students, fifteen simultaneous pairs, return and makeup arrangements, preparation, marking, and the paper and display paths.
- Checked the section pieces, the carried measuring kit, the relevant materials, handbacks, practice and exit rows, and the course schedules.
- The course meets five times a week. There is no separate once-a-week path.
- Mechanical reports, question quality and cross-page content promises were assigned to the other readers. The read-only course shape command ran successfully.
- Timing estimates use the brief's scan allowances. No outside or memory-derived evidence was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all four supporting pieces, the unit plan and the relevant course and assessment records. Two independent practice sequences reuse answers established during guided work. The day 15 lesson and its item rows already avoid the repetition that remains in the section plan. The section needs correction before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u02-1.md:110–111,134` | FIRM | content | Together establishes that doubling 17 mm gives 34 mm. The first independent arm pair and its product are exactly that answer. Day 14 then asks for the identical doubling calculation with centimeters substituted. Students retain the completed calculation in their notebooks. This breaks the independent-case rule in `lessons.txt:43–44`. | Use 19 mm and 38 mm for day 13 Together. Keep the actual path measurements unchanged. Use a 29 cm edge doubling to 58 cm for day 14's independent review. Change the corresponding day instructions and item rows. |
| `docs/courses/math-grade-7/u02-1.md:157–158` | FIRM | content | Together establishes 70 tiles for five panels. The plan immediately assigns that same row independently, contrary to `lessons.txt:43`. It also gives a different second record from the one in `ledger.csv:263` and `items.csv:143–144`. | Replace the independent inputs with 2, 6, 9 and 13, the panel totals with 28, 84, 126 and 182, and the second outputs with 14, 18, 21 and 25. Use 7 × 6 = 42 versus 18 for the first failure. Preserve the existing day 15 questions and numerical keys. |

Counts: 2 FIRM, 0 SOFT.

**Data fixes for the lead**

- `items.csv:130`, `s02-P13-4`. Replace 17 mm with 19 mm, set `answer` to `38 mm.`, `compute` to `19*2` and `value` to `38`. Change `wrongs.csv:125` to `9.5 mm`.
- `items.csv:138`, `s02-P14-6`. Replace 17 cm with 29 cm, set `answer` to `58 cm.`, `compute` to `29*2` and `value` to `58`. Change `wrongs.csv:133` to `14.5 cm`.
- `ledger.csv:267`. Replace `Use 17 doubled` with `Use 29 doubled`. Retain the other reminders. Preserve item IDs and advance changed versions.

**For the layer above:** none.

**For the layers below:** Carry the first finding into `d013.md:48` and `d014.md:48`. The separate day-level question and key findings follow.

**Checked / not checked**

- Checked all section questions and reserved M2/M3 cases against the unit plan and item records. Verified the proposed replacement calculations.
- Read the SVG in `batches.md:29`. Its calibration bar is 100 mm. The paths measure 17 and 31 mm, and 34 and 62 mm. Neither arm length is labeled on the drawing. The diagram-only printing instruction protects the recipe prediction.
- Verified the mathematical source descriptions against [lesson 1](https://im.kendallhunt.com/MS/teachers/2/2/1/preparation.html), [lesson 2](https://im.kendallhunt.com/MS/teachers/2/2/2/preparation.html) and [lesson 3](https://im.kendallhunt.com/MS/teachers/2/2/3/preparation.html). The practice cases are original. The skipped-row and missing-label error hypotheses are identified as memory-based in the plan.
- Read the course shape. Mechanical reports, timing and handoffs were outside this reader's narrowed assignment. No physical print test was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, Batches and bends, the bilingual family note, opener and private record against the unit plan, applicable course rules, ledger rows and receiving pages. The four exit questions and the four owned mid-unit prompts agree with their item rows. The section needs corrections to its repair arrangements, one practice table and the shorter-calendar instructions before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:72,91`, `opener.md:18` | FIRM | handoff | `s02.md:121` requires a five-to-ten-minute repair in the next teaching core when many miss, preserving retrieval. The section instead puts the common five-minute repair inside the five-minute retrieval opening. The opener sends the group to independent work only when the common repair is unnecessary. These instructions give teachers different destinations for the same group. | Keep the private handback and retrieval in the opening. Assign the common repair to the first five minutes of the teaching core, replacing parallel practice. Keep a distinct small-group opportunity during independent work. Specify the same routing in the opener, day blocks and receiving pages. |
| `u02-1.md:158` | FIRM | content | Day 15's second input is 5 in the plan, with outputs 70 and 17 and a failed product of 35. `ledger.csv:263`, `items.csv:143-144` and `d015.md:54` use 6, outputs 84 and 18, and a failed product of 42. A teacher following the plan would give feedback against a different table. | Change the plan to inputs 2, 6, 9 and 13, tile totals 28, 84, 126 and 182, and comparison outputs 14, 18, 21 and 25. Use `7 × 6 = 42`, which differs from 18. Retain the gap of 12. |
| `u02-1.md:117-162,203` | FIRM | lost | `scope-and-sequence.md:150-154` folds day 14 into day 15 on the shorter-year calendar, explicitly retaining ten minutes of rate/table repair before the constant-ratio examples. There is no receiving block for that work. The existing day 15 opening also expects a day 14 slip that this calendar never produced. | Add the folded-calendar branch to the section plan and days 13 to 15. Route the cart slip directly to the combined meeting. Allocate 5 minutes for opening retrieval, 10 for the retained rate/table work, 10 for Teach, 5 for Together, 15 for independent comparison and 5 for exit 15. Name the retained day 14 questions and feedback, including the rate verdict, and say when that evidence is returned. |
| `u02-1.md:93-185,203` | FIRM | lost | `scope-and-sequence.md:148` specifies a 45-minute meeting with 3 minutes of retrieval, 32 of main work, 5 of synthesis and 5 of original exit evidence. The section gives only the 50-minute blocks and `drop_first: Partners`. Simply dropping Partners leaves a five-minute opening and removes the named explanation exchange without identifying the replacement synthesis. | Give a 45-minute branch for all four days. Identify the three minutes of retrieval, the remaining handback and main work, the five-minute synthesis and the original five-minute exit. Name the parallel examples deferred and preserve the model-to-symbol explanation, feedback and repair. Carry the same branch onto the day pages. |
| `u02-1.md:199`, `opener.md:12-18` | SOFT | lost | The promised extension constructs a third length that breaks a pattern. Neither the opener nor any day's longer path identifies that construction. The longer paths offer other useful comparisons. | Put the third-length extension on day 13 after the two measured products. Ask students to construct a pair that fails the common factor and justify the failure. Give the question its own practice row if it requires a student response. |

Counts: 4 FIRM, 1 SOFT.

Data fixes for the lead: None to the existing numerical rows. `ledger.csv:263` and `items.csv:143-144` already agree. Preserve `handbacks.csv:12,21-24` as the standard-calendar handbacks. The shorter-calendar branch needs explicit alternate routing without replacing those standard rows.

For the layer above: None. The higher plans supply the required repair, practice and calendar commitments.

For the layers below: The day report identifies the missing repair follow-through, conflicting day 13 printing instructions, day 14 retrieval response, home materials and duration, and incomplete-slip arrangements. Apply the section's calendar corrections on the affected day pages as well.

Checked / not checked:

- Read the specified kit, planning rules, section pieces, unit plan, applicable frame and scope lines, defaults and relevant CSV rows.
- Traced M2 and M3 through `items.csv:107-110`, Two directions, day 21's printed questions and day 22's return and comparison. The table entries, three bags of five, item order and return minutes agree.
- Checked the private record's component counts against the item rows and the record-generation rules.
- Both requested `dayshape.py` reports found zero engine mismatches. The scoped lesson check with printing disabled found zero failures in all four pieces.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-7` returned zero failures. Printed pagination remains unverified.
- This was the assigned cross-page read. Independent question solving and general timing review belong to the other readers. No outside source was needed for the findings. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.1": {"courses/math-grade-7/u02-1/batches.md": "85eb20a0b0b53e63", "courses/math-grade-7/u02-1/family.md": "9ef5cc8d1df84af7", "courses/math-grade-7/u02-1/opener.md": "0732209913387cfe", "courses/math-grade-7/u02-1/record.md": "c04250cfcb2720ed", "docs/courses/math-grade-7/u02-1.md": "9561892292aacf7f"}} -->
