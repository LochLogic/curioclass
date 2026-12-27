STATUS: FAIL
Line: section math-grade-5 10.4

I read the complete section plan, all nine pieces, the unit plan, the relevant course rules and ledger rows, and the four receiving day pages. The mathematical sequence is sound, and the assessment papers preserve the distinction between scored numerical work and unscored frame practice. The short schedule loses the required day 147 synthesis and moves work into a different day 149 slot. That needs resolution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-4.md:151–155,192` | FIRM | timing | `scope-and-sequence.md:164` requires ten synthesis minutes on the 45-minute teaching path. `source-map.csv:131` specifically retains synthesis on day 147 and moves five minutes of repeated independent practice to day 149's opening. The section assigns the synthesis to four independent comparison minutes and six partner minutes, then defers the comparison to day 149's application. `d147.md:94–98` drops both synthesis parts. Its remaining 5 + 5 + 5 + 5 + 16 + 4 + 5 = 45 minutes leave zero dedicated synthesis minutes. The missing ten would make 55. | Preserve the perimeter and area synthesis on day 147. Separate the repeated practice that may move from the synthesis that must stay. Obtain the short-period allocation decision described below, then synchronize the section, both days and source-map row. Preserve P1, the earlier return and the exit. |
| `u10-4.md:42–44,55,61,64,73` | SOFT | content | The quoted E147 and E149 questions 2, 4, 5 and 8 differ from their current item rows. The printed prompts include useful requirements omitted from the plan, particularly labeling and regular intervals on E147 and question 2. The student pieces themselves match the rows. | Replace those five quoted prompts with the exact stems from `items.csv:692,708,710,711,714`. Keep the present mathematical requirements. |
| `u10-4.md:36` | SOFT | key | The illustrative reversal `(13,7)` cannot be plotted within the supplied Tank grid, whose horizontal scale ends at ten. It remains a possible written reversal, but the teacher cannot expect to see that dot on this sheet. | Describe the error as trying to put 13 on the minutes axis, running beyond its scale, or writing the reversed pair. Retain the correct graph and key. |
| `u10-4.md:130,149,168,186` | SOFT | other | All four Hard to see sentences paraphrase the corresponding `hard-to-see.csv` ideas. Their meanings agree, but these are duplicate versions of the same recorded facts. | Use the exact `idea` wording from `hard-to-see.csv:147–150` in the four day blocks. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: `source-map.csv:131`, field `why`, needs to name the actual approved destination of the five repeated-practice minutes if the day 149 application slot is retained. Keep the source's first-teaching and same-day synthesis protections. No mathematical item or key change is needed.

For the layer above: `scope-and-sequence.md:164`, `s10.md:62–68` and `source-map.csv:131` need a reconciled short-period allocation for day 147. The generic allocation reserves 15 independent minutes, while the unit alone requires 16 numerical minutes and four context minutes. Even with the entire P1 window treated as independent work, 5 retrieval + 10 teaching + 20 P1 + 10 synthesis + 5 exit = 50 minutes before a separate area repair. Specify which activities can genuinely serve both purposes or authorize a different short-period allocation. Preserve the individual assessment times and the recorded evidence.

For the layers below: Day 147's short return and repair loses one promised minute. Day 148 needs a clearer release rule for unfinished cart graphs. Day 149's exit format needs reconciliation with its day row. The shared synthesis finding is counted here only.

Checked / not checked:

- Read `u10-4.md`, `opener.md`, `axes.md`, `cart.md`, `crossing.md`, `menu.md`, `patterns.md`, `rectangle.md`, `shadows.md` and `tank.md` in full, including the supplied SVG geometry and labels.
- Checked `s10.md`, relevant scope and frame lines, defaults, engine rules, lesson and section rules, and the relevant course CSV records.
- Verified the public preparation pages for [grade 5, unit 7, lesson 12](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-12/preparation.html) and [lesson 13](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-13/preparation.html). They support the stated graphing purposes and carry the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). The shadow readings are identified as invented.
- Both verbose day-shape reports ran. Their four reported exceptions concern days 52, 75, 76 and 97. No exception names section 10.4. The frame check returned zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. Direct read-only piece checks, including the additional piece gates, returned no failures. Printed page fit was not verified.
- Error prevalence rests on the plan's stated memory-based register. Classroom pacing remains untested. No prior reports, restricted folders or git history were consulted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.4": {"courses/math-grade-5/u10-4/axes.md": "0393075e48830514", "courses/math-grade-5/u10-4/cart.md": "32e8182f85406c70", "courses/math-grade-5/u10-4/crossing.md": "a61796c91c4969cc", "courses/math-grade-5/u10-4/menu.md": "bb37573a25196713", "courses/math-grade-5/u10-4/opener.md": "711ff981efe5831d", "courses/math-grade-5/u10-4/patterns.md": "4f21962b5bbeb0b8", "courses/math-grade-5/u10-4/rectangle.md": "4b22c7253d385fe6", "courses/math-grade-5/u10-4/shadows.md": "f665d1f7aea80245", "courses/math-grade-5/u10-4/tank.md": "f6df6b420a87a784", "docs/courses/math-grade-5/u10-4.md": "ac9ab196605a5c74"}} -->
