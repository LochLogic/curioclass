STATUS: FAIL
Line: unit computer-science-grade-6 2

I read s02.md in full with its generated facts, then checked the unit against its frame, scope, eleven ledger rows, progression handoffs, three standards, subject guidance and unit-plan requirements. As found, the schedule was accurate, but the starter placeholders left no assessment to give or teaching sequence that could prepare students for it. Seven of eight hard faults are fixed. The remaining fault is visible when the plan is read with its facts: the shared renderer inserts all three standards statements verbatim, contrary to the computer science standard's quoting rule. The table uses line numbers from the original file unless it identifies the rendered view.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:47-49 and rendered s02.md:13-15 after fixes | FIRM | Standards wording | The three authored “own words” labels copied the complete CSTA statements. The generated field 2 separately supplies the same statements every time the plan is read. | The authored fields now give the three tasks in original words. Make the shared computer science facts renderer use those descriptions or print only the IDs beside the authored field 2. |
| s02.md:47-51 | FIRM | End-of-unit assessment | All three item cells were writer prompts. No item, key, sample pair or sitting time supported the day 25 claims. | Supply an unseen dispatch routine to model twice, a binding rule to verify, and a librarian case to analyze. Assign all three to 2.1 and provide the keys, look-fors, samples and minutes. |
| s02.md:11-23 | FIRM | Build sequence | The anchor, model withdrawal, limits and handoffs were blank. Students were to make two models without a worked example or a repair to prepare them. | Trace the library routine, turn it into indented lines, repair the misplaced call and withdraw the model for the independent recycling task. Place verification and worker pseudocode after modeling. |
| s02.md:36-38 | FIRM | Retrieval | The three opening tasks lacked prompts, keys and a response to a miss. The return to grade 5 debugging on day 22 appeared only in data. | Supply the trace, strategy choice, first divergent step and four-role match on days 16, 20, 22 and 23, with a key and repair for each. |
| s02.md:53 | FIRM | Daily evidence | The goal map and all nine teaching-day exits were absent. There was no individual evidence for tracing, modeling, testing or explaining a worker's choices. | Pair each ledger goal with a distinct practice and a fresh, keyed exit. Give the teacher a meeting and missing response for each. |
| s02.md:59-67 | FIRM | Error response | The assessment required a new form for every miss on day 26, but no errors, repairs, new forms, or marking and response budgets existed. | Define six error letters with corresponding repairs, three fresh keyed forms, simultaneous groups, a one-child route and separate marking time. |
| s02.md:71 | FIRM | Day 21 paper path | The ledger required two given programs and sealed outputs. Without the editor, the plan supplied neither program nor outputs, so pairs had nothing to run against their predictions. | Supply sorting and drawing programs in two views, a complete sealed sort grid, drawing results, role switch, timing and print supplies. |
| s02.md:79-81 | FIRM | Career evidence | The lesson called for four worker cases, yet had no case details, dated duty sources or second views from which students could draw their claims. | Give the nurse, farmer, carpenter and musician cards two work perspectives, source them to dated occupational profiles, reserve the librarian case for assessment and state the sensitivity controls. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: In the shared computer science unit-plan renderer, replace the three verbatim field 2 statements with the IDs and the original task descriptions now in s02.md. Keep the source statements in the standards lookup. Re-render unit 2 and re-read against that output. No change to the frame, scope, days.csv or progression is needed.

For the layers below: none.

Checked:

- All eleven day-list rows matched days.csv word for word. Section 2.1, the day kinds, skill and code placement, retrievals, day 25 assessment and day 26 response match the frame and scope. Day 38 samples all three skills, followed by response on day 39.
- Traced both branches and the return from the library call. Executed 36 sorting inputs and six drawing inputs against the stated outcomes. The drawing routine deliberately rejects four where four squares are expected. Traced the day 25 binding key at both limits and the day 26 shelf rule at its lower limit.
- Checked the nine teaching exits, fresh check and response forms, look-fors, sample answers, paper path, 10 scheduled unplugged days, device rules, school math timing and grade 5 to 7 handoffs. No grade 6 defaults file was present.
- Checked the “What They Do” pages and revision dates for the five Bureau of Labor Statistics profiles credited in field 10. The specific classroom routines are identified as original examples. No personal or clinical data are needed.
- Day 25 takes 3 + 15 + 12 + 10 + 5 = 45 minutes. Day 26 takes 5 + 8 + 30 + 2 = 45 even for students repeating every item. Teacher marking outside class is budgeted at 30 papers × 3 minutes = 90 minutes.
- The initial checker named s02.md for writer placeholders and a missing goal map. The final checker printed `PASS docs/courses/computer-science-grade-6/s02.md` and no unit 2 section-file diagnostics. The facts view still reproduced the statements at field 2 lines 13 to 15.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now holds three timed, independently scorable assessment items.
2. Fields 2 and 3 now supply the modeling sequence, named practices, boundaries and handoffs.
3. Field 4 now places and keys the retrievals, including day 22.
4. Field 5 now ties each teaching day to distinct practice and individual evidence.
5. Fields 5 to 7 now connect errors to marking, repairs and fresh individual forms.
6. Fields 5 and 8 now supply the day 21 paired programs, paper outputs and room arrangements.
7. Fields 9 and 10 now supply the family note, worker cases, dated sources and sensitivity directions.

The standards wording was fixed in the authored fields 2 and 5, but the generated field 2 still quotes the statements. This finding remains open.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:computer-science-grade-6:2": {"docs/courses/computer-science-grade-6/s02.md": "5a88e87eab89e0d0"}} -->
