STATUS: PASS
Line: unit computer-science-grade-10 1

I read the rendered unit plan against the progression and its handoffs, the frame, the scope and sequence, the day rows, and the computer science standard, approach and lens. The first read found one FIRM in the day 5 exit. The corrected unit passes the contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:96 | FIRM | Transfer case | A new test row could still reuse the saved search used in practice. | Give the exit a new counting program, an expected result of 3, an observed result of 2, and a key that identifies the subtraction. The practice search keeps its own missing-item and empty-list cases. |

Counts: 1 FIRM, 0 SOFT.

For the layer above:

- The sensitivity cell in the unit 1 row of `frame.md:241` still says “The guessing game uses numbers only, no names.” The hook in the same row and `days.csv:2` is a bus timetable lookup. Change the sensitivity sentence to “The timetable uses invented departure times and no identifying data.”
- The unit 1 row and Seams at `frame.md:171` and `frame.md:172` describe the grade 9 readiness items for students without grade 9. The scope and sequence’s earlier-grade paragraph and day 1 in `days.csv:2` explicitly seat everyone. Clarify that everyone answers these items, with grade 9 alumni using them as retrieval and others as readiness. Keep the extra opening retrieval for grade 9 alumni and the worked examples on days 2 and 3. Use the same wording for Unit 2 readiness in the unit 1 frame row, consistent with `days.csv:12`.

For the layers below: carry the offline editor and library as spec only. The course has no TOOL-ASKS.md, so the plan links the existing instrument entry. Keep separate renderings for the untouched student assessment and the teacher key. Preserve individual run and step evidence and the paper-only partial credit note.

Checked:

- Confirmed section 1.1, days 1 to 11 and their kinds, and compared all eleven Day list rows with the generated starter. Checked the grade 8 readiness, the grade 9 retrieval and readiness distinction, and the next-unit handoff on day 11.
- Verified both standards' statements, boundaries and rights at the source. Worked the readiness and assessment answers. Executed the fifteen-line assessment program and confirmed the output is 52. The reference call should leave 65 and the debugger case shows 138 where 162 is due. Confirmed the decision, call, return and list behavior in the language documentation. [2026 CSTA PK-12 standards](https://csteachers.org/2026-csta-pk-12-computer-science-standards/), [Control flow](https://docs.python.org/3/tutorial/controlflow.html), [Lists](https://docs.python.org/3/tutorial/introduction.html#lists).
- Checked the read, modify and make order, independent work before day 10, two unplugged teaching days, distinct daily practice and exit shapes, and samples and error letters for the teacher-judged assessment. Day 9 receives feedback and revision. Day 10 scores a separate unseen case. Re-added days 9, 10 and 11 to 45 minutes each.
- Checked the equipment days, all four room paths, student privacy, and the saved sample with no live generator. `check_safety.py` passed. The editor and library are still to make. No source needed a browser check. The error register's anticipated responses are marked from memory.
- The unit plan is UTF-8 with LF endings. The course-wide `unitplan.py check` exited 1 on the separate `s02.md` starter, which still has writer placeholders and no goal map. It printed `PASS` for `s01.md`. The runner owns the baseline and full gate runs.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:

1. Gave day 5 an unseen counting excerpt with its own result and error letter.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.
<!-- read-hashes {"unit:computer-science-grade-10:1": {"docs/courses/computer-science-grade-10/s01.md": "cbe89788a0550e1f"}} -->
