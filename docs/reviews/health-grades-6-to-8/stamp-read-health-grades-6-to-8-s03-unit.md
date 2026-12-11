STATUS: PASS
Line: unit health-grades-6-to-8 3

I read the full Unit 3 plan with its rendered facts, the frame, scope and sequence, day rows, standards, and the owned progression rows and immediate handoffs. As first drafted, two prompts fell short of the evidence the plan required. Both were corrected in the plan. The unit passes the contributor read on the text identified below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:68 | FIRM | Evidence | The day 11 rewrite could show a better message without showing why the change helps. The health Understanding exit calls for a reason. | Ask why the rewrite will land better. Key the answer to the context a private reader needs and keep the rewrite itself. |
| s03.md:56 | FIRM | Assessment | The help item originally asked where Jae should go. Its scoring guide also required evidence that the worry was interfering. A student could answer the stated prompt correctly and lose credit. | Ask for Jae's first request and score the trusted adult and the reason expressed in that request. |

Counts: 2 FIRM, 0 SOFT.

For the layer above: In `docs/courses/health-grades-6-to-8/frame.md:336`, change Unit 3's `Day 4 (Fluency)` to `Day 4 (Understanding)`. The scope and sequence Unit 3 arc and `data/plans/health-grades-6-to-8/days.csv:14` explicitly place first instruction in NHES.S4.8.2 on course day 13. The plan follows those two sources.

For the layers below: none.

Checked:

- Matched the six generated day-list rows to days.csv field for field. Checked days, kinds, section ownership, both retrieval days and the day 25 and 47 samples. Confirmed that day 14's observation is carried once, with separate written prompts on fresh cases on day 15.
- Checked both NHES communication indicators, the limit on carried NHES.S1.8.2, all six HECAT outcomes, and the handoffs from grade 5 and to units 11, 19, 24 and 26. Both step cards are withdrawn on day 14.
- Solved the two check cases, compared the prompts to the look-fors and checked the wrong samples against the error register. The valuing score follows the use of a fact. Checked the five teaching-day exits against practice and found no reuse of earlier units' cases.
- Verified the stress and coping facts against NIMH and CDC, the 87.4% figure and its measure against the 2026 NCHS brief, and the communication background against Kruger and colleagues and UNICEF. No cited fact is marked browser check. The anticipated errors are from memory. Local help details were unavailable.
- Checked fictional cases, the private alternative and disclosure route, the English and Spanish note, and paper participation at the three seated stations. Day 14 allows 15 pairs at two minutes each, with 4 + 30 + 5 + 4 + 2 = 45. Day 15 uses 4 + 27 + 3 + 9 + 2 = 45, with 10 minutes of first-slip scanning during independent work when access support allows.
- `unitplan.py check` printed `PASS docs/courses/health-grades-6-to-8/s03.md`. The course invocation returned 1 for the out-of-scope Unit 4 starter. `check_safety.py` passed. The runner owns the course gate.

Not checked: section plans, days, items in their separate files, and delivery with students.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. The day 11 exit asks for an adapted message and the reason the change helps.
2. The help item asks for an actual request that can show whom to tell and why help is warranted.

unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.
<!-- read-hashes {"unit:health-grades-6-to-8:3": {"docs/courses/health-grades-6-to-8/s03.md": "f73c0aede3f4a0f3"}} -->
