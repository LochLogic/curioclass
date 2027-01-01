STATUS: FAIL  
Line: section math-grade-7 3.1

I read the complete section plan, all nine pieces, the unit plan, the applicable course rules and the relevant data rows. The progression from repeated square measurements to circular boundaries is coherent. The section needs one correction before final read. Its fallback for exit 36 discloses the very measurements that students must subsequently demonstrate independently.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:165 | FIRM | key | The fallback supplies (4.2,13.2) after a failed measurement, then requires a deferred measurement on the same Rim graph master. Those are exactly the expected readings at line 52 and in `items.csv:353`. Hiding the first paper does not undo telling students the target lengths. This breaks AGENTS.md:114–116 and lessons.txt:90. | If neither thread nor strip works, retain the incomplete ticket without supplying the pair. Give the student a fresh verified master and the full five-minute supervised opportunity before day 37’s return, with the measurements and answers unseen. Score the completed evidence once. Carry this change into d036.md:68,96 and d037.md:32. |
| u03-1.md:75–77 | SOFT | timing | A student with consecutive misses can receive five minutes of immediate repair and two minutes of persistent-error work in the same independent block on days 36 and 37. That leaves 20 − 5 − 2 = 13 minutes for the main task, slightly below the two-thirds guidance in lessons.txt:88. The explicit engine’s 13-minute floor still fits. | Protect an additional minute of main-task work for students needing both interventions. Move one minute of the older retry into the opening return, retaining the independent attempt and feedback. |
| u03-1.md:87,98,122,147 | SOFT | timing | The handwritten fallback is disclosed, but the preparation headers describe only the printed route. Replacing seven minutes of copying with 120 minutes gives first-use preparation totals of 122, 127 and 128 minutes respectively. | Print those three first-use totals together in the opener and distinguish reusable kit preparation from ordinary daily preparation. |
| u03-1.md:66 | SOFT | other | “More than ten of thirty” gives the intended threshold only for a class of thirty. UNIT-PLAN.md:114 and the opener use a proportion that works for other class sizes. | Write “If more than a third of the class are nearly or not yet, use the contrast with everyone.” |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: none. The original exit 36 row and its expected measurements can remain unchanged.

For the layer above: none.

For the layers below: Apply the exit 36 correction to the two affected day pages. Retain the day 38 and 39 retry directions from `opener.md:20–25` and `record.md:16` explicitly in the receiving activities.

Checked / not checked:

- Read the section plan, opener, family note, record, three practice sheets and three ticket masters. Checked the SVG geometry, ruler ticks, axis scales and numerical labels from the source.
- Checked the section against s03.md, the applicable frame and scope lines, DEFAULTS.md, the engine and lesson rules, and the relevant course CSV rows.
- Both verbose day-shape reports returned zero engine faults. The section’s nine pieces returned zero failures from the nonprinting lesson checks.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The fallback `frame.py check math-grade-7` returned zero failures. Printed pagination and physical slip fit remain unverified.
- Verified the four cited open preparation narratives against the planned sequence: [How Well Can You Measure?](https://im.kendallhunt.com/MS/teachers/2/3/1/preparation.html), [Exploring Circles](https://im.kendallhunt.com/MS/teachers/2/3/2/preparation.html), [Exploring Circumference](https://im.kendallhunt.com/MS/teachers/2/3/3/preparation.html) and [Applying Circumference](https://im.kendallhunt.com/MS/teachers/2/3/4/preparation.html). Their activity purposes support these adaptations.
- The predicted radius, rate-direction and coordinate errors remain marked from memory in the plan. No classroom outcomes were assumed. I did not independently reopen the unit’s background progression or safety references.
- Applied the current Kit 21 teacher-length allowance in `voice.txt:1–4`, which supersedes the older DEFAULTS.md limit.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.1": {"courses/math-grade-7/u03-1/family.md": "b915ef493f77c69b", "courses/math-grade-7/u03-1/opener.md": "fd6e848f676ff20c", "courses/math-grade-7/u03-1/record.md": "19297d87367d2ebc", "courses/math-grade-7/u03-1/rims.md": "059ba4e3113628f3", "courses/math-grade-7/u03-1/spans.md": "0b5168988b71ef8e", "courses/math-grade-7/u03-1/squares.md": "1d32cdbb428c1687", "courses/math-grade-7/u03-1/ticket-34.md": "489e3c7bd5db8880", "courses/math-grade-7/u03-1/ticket-35.md": "f1eb68a34db9b30e", "courses/math-grade-7/u03-1/ticket-36.md": "0d9227df451cc666", "docs/courses/math-grade-7/u03-1.md": "fe47ddd90a7c8ac9"}} -->
