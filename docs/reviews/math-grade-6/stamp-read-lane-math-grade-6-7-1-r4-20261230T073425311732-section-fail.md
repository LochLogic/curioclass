STATUS: FAIL
Line: section math-grade-6 7.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 13 non-day pieces, the unit plan and the applicable course rules and ledger rows. The regular and shorter schedules add up, including the combined days 122 and 123. One recheck window cannot accommodate the stated many-miss branch. The section needs a timing fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-1.md:81,181; d123.md:48-50 | FIRM | timing | Day 123 requires a scan of each replacement on the many-miss branch. The initial answer, scan and revision consume 60 + 150 + 40 = 250 seconds. The remaining 50 seconds accommodate 16 single-position checks at three seconds each. With 17 misses, the block needs 250 + 51 = 301 seconds. With 30 it needs 340. The day caps the recheck at ten, leaving additional flagged papers unchecked. Both classroom lengths retain this block. | Give 20 seconds to write the initial fraction, 150 to scan while everyone draws and explains, 40 to model and revise, and 90 to scan replacement positions. Keep the five-minute total. Remove the ten-paper cap on the many-miss branch in d123.md. |
| u07-1.md:79; d120.md:28; d121.md:29; d122.md:28; d123.md:28 | SOFT | timing | The three setup minutes give 180 ÷ 30 = 6 seconds per student to file a private return and lay out practice, supplies and a covered numbered exit, before allowing for writing the opening. Day 120 also prepares individual records. This is tight even with papers in seat order. | File slips in numbered folders during the previous marking session and count that time. Arrange pencils and scrap in reusable desk sets. Give day 120 separate counted preparation time for the 30 records. |
| u07-1.md:83,161-163; opener.md:10,16; d122.md:96-98 | SOFT | timing | The ordinary makeup allowance is five minutes for a missing slip. The combined calendar has two independent five-minute slips. A student missing both needs 2 × 5 = 10 supervised minutes. The combined directions do not explicitly distinguish that case. | State that a student missing both combined exits receives ten supervised minutes before feedback, five per slip in order. A student missing one receives five. Carry this instruction into the opener and day 122. |
| u07-1.md:83,171; d123.md:66,96 | SOFT | timing | E123 requires checking the chain and three neighboring reasons. Four written checks at five seconds apiece consume the entire 20-second allowance, leaving little opportunity to sort and cue a miss. Thirty slips take ten minutes just for those four checks when the reasons are written separately. | Allow 30 seconds per slip, 15 minutes total, including sorting and the cue. Update the day header, marking explanation and combined-calendar marking budget to 10 + 15 = 25 minutes. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: none. The proposed reallocation preserves both Together blocks and the existing days.csv minutes.

For the layer above: none.

For the layers below: Days 120 and 122 have additional timing faults detailed below. Day 123 needs the section-level recheck fix above, counted once.

Checked / not checked:
- Checked the 50- and 45-minute paths, combined calendar, individual home routes, preparation, marking, private returns, parallel repairs, partner turns and exits.
- Checked the section pieces against the materials and handback rows, including the generated exit and key arrangements.
- The course meets five times weekly. No separate once-a-week route is specified.
- Checked the course shape with `dayshape.py shape`. Mechanical reports, question quality and cross-page instructional promises were outside this assigned read.
- Timing judgments use the brief's stipulated rates and calculated classroom allocations. No classroom trial or outside source was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the section plan, all 13 supporting pieces, the unit plan, the relevant course and ledger rows, and the question-writing rules. I checked the questions against their teaching, keys, drawings and reserved assessment cases. The section is ready for final reading within the assigned question scope. One drawing merits clarification.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u07-1/insert-121.md:12,16` | SOFT | content | E121 calls the two scales aligned. The horizontal drawing uses 105 SVG units per whole number and the vertical drawing uses 65. Each scale is internally correct, but a student transferring a measured interval directly between them will misplace the point. `LESSON-DAY.md:215` calls for a common scale when comparing strips side by side. | Use 65 SVG units per whole number in both drawings. Center the horizontal ticks at x = 105, 170, 235, 300 and 365, moving their labels with them. Preserve the five whole-number labels and leave fractional positions unmarked. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Day 123's home card question follows the answer check. See the days report.

Checked / not checked:

- Checked all four planned exits, their keys and error examples against the unit plan and corresponding item rows.
- Read the SVG drawing code for the practice sheets and exit inserts. Confirmed the printed dots, tick intervals, reference labels and available plotting ranges.
- Verified source rows 120A through 123A against [Positive and Negative Numbers](https://im.kendallhunt.com/MS/teachers/1/7/1/preparation.html), [Points on the Number Line](https://im.kendallhunt.com/MS/teachers/1/7/2/preparation.html), [Comparing Positive and Negative Numbers](https://im.kendallhunt.com/MS/teachers/1/7/3/preparation.html) and [Ordering Rational Numbers](https://im.kendallhunt.com/MS/teachers/1/7/4/preparation.html).
- Verified the freezing reference in source 120B against [NIST, SI Units – Temperature](https://www.nist.gov/pml/owm/si-units-temperature). The error predictions are identified as from memory in the plan and register.
- Mechanical checks, timing and hand-off review were assigned to the other readers. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan and the relevant course and ledger rows. The section retains the four daily goals, their assessment connections and the planned repair sequence. Three discrepancies remain in the promised materials and teacher guidance. The section needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-1.md:33`, `insert-120.md:14` | FIRM | lost | `s07.md:232` specifies the middle diagram label as “bridge deck, zero meters.” Both the section plan and the actual insert supply only “Bridge deck.” The numerical reference that the unit plan explicitly supplies has disappeared from the diagram. | Restore “Bridge deck, zero meters.” in the section's diagram specification and the middle SVG label. Keep both sign explanations and the question about sea level. |
| `materials.csv:265`, `record.md:14` | FIRM | handoff | The Component record row sets `per=room`, while its own note, the record instructions and `d120.md:28` require one private record per student. These give different preparation counts for a class of thirty. | Set `per=student` for Component record. Specify thirty individual component records for thirty students, kept in the teacher file. Retain the generated class register separately. |
| `opener.md:10-21` | FIRM | lost | `LESSON-DAY.md:32-33` assigns the section opener the error register in plain words. `u07-1.md:59-69` supplies five contrasts and their repairs. The opener gives scheduling instructions and later retries but omits the actual register. A teacher reading the opener cannot identify what B, P and L distinguish or which first repair each needs. | Add a compact five-row register covering A, lost direction, B, stopping after one reflection, P, denying zero an opposite, L, changing unit length, and C, ordering negatives by magnitude. Give each contrast and its first repair day from field 4. Retain the existing second-try instructions. |
| `u07-1.md:192`, `items.csv:1389-1390` | SOFT | other | The planned spoken question “What does this zero name?” survives in substance through the two-scale explanation, but its exact wording appears only in the plan. The home wording also differs slightly. | Use the planned question as the teacher's prompt when students explain the zeros in P120-9. Keep the existing item and key. |
| `days.csv:123`, `s07.md:63-64,90-91` | SOFT | other | The day 122 goal trace includes M3 and F4 for a thermometer-specific goal. Those two items test horizontal order. M4 and F5 carry the contextual thermometer evidence. The daily exit itself is correctly matched. | Narrow the day 122 `shows` mapping to `s07-X122 s07-M4 s07-F5`. Retain M3 and F4 in the day 123 order trace. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead:
- `materials.csv:265`, Component record, change `per` from `room` to `student`.
- Optional precision change in `days.csv:123`, set `shows` to `Use positions on a thermometer to defend comparisons between signed readings = s07-X122 s07-M4 s07-F5`.

For the layer above: none.

For the layers below:
- Days 121 and 122 need the promised tracing alternative.
- The combined calendar's return of E122 and the second repair opportunities on days 124 and 125 need receiving-page instructions and matching material records.
- Day 123 needs the promised check of every replacement on the many-miss path. These findings are counted in the days report.

Checked / not checked:
- Read the complete section, unit and piece files, relevant frame and scope lines, course defaults, lesson and engine rules, and applicable CSV rows.
- Traced the four exit stems to `items.csv:1320-1323`. All four match the section's quoted questions.
- Checked the family note, individual practice sheets, retry sheets, exit inserts, component record, source assignments and grade-to-grade ledger entries.
- Both day-shape reports returned zero engine mismatches. `frame.py check math-grade-6` returned zero failures.
- The filtered repository-wide lesson check exited 1 without producing section results. Direct read-only calls to the lesson check functions found no failures across the 17 files. Printed pagination was not verified.
- This was the assigned promises read. Independent timing and blind question solving belong to the other readers. No outside research was required for these findings. The error predictions are identified as memory-based in the unit plan and error register.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:7.1": {"courses/math-grade-6/u07-1/family.md": "e5071a85299c73bd", "courses/math-grade-6/u07-1/insert-120.md": "0fafab3b64d5db1f", "courses/math-grade-6/u07-1/insert-121.md": "b81835059ff7f069", "courses/math-grade-6/u07-1/insert-122.md": "4695bf5a0b3b04e9", "courses/math-grade-6/u07-1/opener.md": "c12429ea66d9349d", "courses/math-grade-6/u07-1/practice-120.md": "722e68da62322efa", "courses/math-grade-6/u07-1/practice-121.md": "1320fdfcabd9edbc", "courses/math-grade-6/u07-1/practice-122.md": "54754bc64a1158a3", "courses/math-grade-6/u07-1/practice-123.md": "c506a2a2e7052647", "courses/math-grade-6/u07-1/record.md": "b882337244ccc4f2", "courses/math-grade-6/u07-1/route-121.md": "3d9fe8e83b945125", "courses/math-grade-6/u07-1/route-122.md": "a5b4ec0f08a93b89", "courses/math-grade-6/u07-1/route-123.md": "06a9513554c83160", "docs/courses/math-grade-6/u07-1.md": "22b5e85c3cf4718b"}} -->
