STATUS: FAIL  
Line: section science-grade-8 6.2

I read the complete section plan, opener, Ancient edges, West and East, Later searches, the complete unit plan, and the relevant course rules and data rows. The fossil sequence, anatomical comparisons and reserved assessment cases are coherent. Three FIRM findings prevent advancement to the final read. The section loses a promised return of earlier evidence, compromises independent work on one repair path and exceeds the unit's marking allocation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-2.md:82-84,148` | FIRM | handoff | `u05-4.md:16`, `d124.md:57` and `d136.md:100` explicitly send the retained flower drawing **and argument** to day 137. The receiving plan substitutes a fresh sketch and never reopens either paper. `materials.csv:290` also requires reopening the retained work. | Add the retained drawing and argument to day 137. In Launch, reopen both, trace anther to visitor and visitor to stigma, and locate subsequent fertilization. Use the fresh drawing as the fallback. Close both records before P3 revision. Carry this through the day and home instructions. |
| `u06-2.md:46-51,95-111` | FIRM | engine | Day 138 uses the explicit engine. Field 4 requires a five-minute whole-class demonstration for widespread D or C during On your own. That leaves 15 − 5 = 10 independent minutes, below the 13-minute floor in `DEFAULTS.md:6` and `ENGINES.md:54,91`. Dropping Partners leaves the same deficit on the short path. | Put the widespread fork and support comparison inside the existing 17 minutes of Teach and Together. Use five minutes for that comparison, five for modeling the chart and seven for the board responses and extinction discussion. Retain the first five minutes of On your own for a small group when only a few need help. Preserve independent chart work for everyone else. |
| `u06-2.md:99-100` | FIRM | timing | `s06.md:172` explicitly allocates 15 marking minutes after day 138. The section requires 30 × 40 seconds for P3 plus 30 × 14 seconds for X138, totaling 1,620 seconds, or 27 minutes. P3 alone takes 20 minutes. The section and day agree with each other but contradict the unit allocation. | Preserve the four-point scoring and ticket sort. Refer the explicit 27-minute exception to the lead for unit field 7. If the 15-minute allocation stands, obtain a revised scoring schedule that still returns P3 on day 139. |
| `u06-2.md:61,134` | SOFT | engine | The six groups of five depart from the three-or-four-student Groups description in `ENGINES.md:37`. There are five named jobs and individual records, so participation remains feasible. | Use ten groups of three for day 139, combining reader with date checker and counter with recorder, or explicitly explain the five-person adaptation. |
| `u06-2.md:22-26,31` | SOFT | content | The quoted M1, T1 and X137 questions differ from the actual `items.csv` stems at lines 933, 935 and 910. Their required reasoning remains substantially equivalent. | Quote the actual item stems wherever quotation marks imply a literal copy. Keep the explanations of scoring and withheld evidence separate. |
| `u06-2.md:152,160` | SOFT | other | The plan promises fewer than 250 independently read words per day without identifying which portions of reused sheets students must reread. Its list of pieces still to make also includes all three existing student sheets. | Specify the required excerpts and teacher-read text, especially for P3 revision, and update field 11 to distinguish completed pieces from outstanding work. |

Counts: 3 FIRM, 3 SOFT.

Data fixes for the lead:

- `days.csv`, day 137, `supplies`: insert `retained day 124 flower drawing and argument` after `folder`, matching day 136.
- `materials.csv`, `Flower views`, `used_days`: change `123 124 125 126` to `123 124 125 126 136 137` if this is the retained annotated drawing. Record the accompanying student argument's use on days 136 and 137 alongside it.
- Preserve the existing P3 and ticket handback rows. No changes to their scoring or item IDs are needed.

For the layer above:

- `s06.md:172`: replace the unconditional 15-minute marking statement with the ordinary allowance and an explicit day 138 exception of 27 minutes, subject to the lead's decision. The calculation is 20 minutes for the revised arguments and seven for the tickets. `AGENTS.md:142-143` permits additional time for scored long writing. The current unit promise cannot accommodate the section's independently stated rates.
- `s06.md:114`: remove “pollen-catching” from the description of the feathery surface in the actual question. That adjective supplies the mechanism students must explain. The current section and `items.csv:910` already withhold it. Preserve that protection when reconciling the wording.

For the layers below:

- Day 137 needs the retained flower evidence, a teaching bridge for airborne pollen and sufficient time for its Launch and fossil comparison.
- Day 138 needs the repaired whole-class route and the marking decision above.
- Day 139 needs a workable opening that protects both private returns and visible retrieval.

Checked / not checked:

- Read the specified kit lessons first, the named curriculum rules, the complete section and unit plans, all four pieces, relevant frame and scope lines, and linked course records.
- Both verbose day-shape reports returned no finding for section 6.2 or days 137 through 139. Their reported engine faults concerned days 99 through 102. The frame check returned zero failures.
- The normal lesson check could not obtain a writable temporary directory. The read-only rerun with browser printing disabled completed with exit 1 overall and zero failures in every scoped file. Printed page fit remains unchecked.
- The invented chart correctly yields one, two and one different forms. The last recorded occurrences are 44 and 33 million years ago. The later searches strengthen the extinction inference without proving it. The diagrams and search text support those conclusions.
- M1 and T1 retain distinct evidence and assessment demands. The P3 record preserves the three comparisons and four-point scale in unit field 5.
- [Clarke and colleagues, 2010, Figure 1](https://static.squarespace.com/static/5440102fe4b06dfc38466967/t/54594d99e4b07304c9c7b87f/1415138713518/fossil-evidence-for-evolution-of-the-shape-and-color-of-penguin-feathers.pdf) supports the real fossil's approximate age, location, scapula and humerus. The invented ages are kept separate.
- The [base unit page](https://openscied.org/instructional-materials/8-6-natural-selection-common-ancestry/) returned a verification screen. [EdReports' curriculum review](https://edreports.org/reports/detail/openscied-2023/sixth-to-eighth/gateway-two) independently supports the penguin comparison and ancestry context. Exact source-lesson allocations were checked against `source-map.csv:95-97`, without independent verification of the original lesson packets.
- Error forecasts are identified as from memory in the section and error register. No finding relies on an earlier review. Classroom timing remains untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:6.2": {"courses/science-grade-8/u06-2/opener.md": "20968d3649ad9393", "courses/science-grade-8/u06-2/plate.md": "ea37e2597bcb7c71", "courses/science-grade-8/u06-2/range.md": "7ff216165acd4065", "courses/science-grade-8/u06-2/search.md": "cc063c683c98e896", "docs/courses/science-grade-8/u06-2.md": "ce2483dfe8c0e491"}} -->
