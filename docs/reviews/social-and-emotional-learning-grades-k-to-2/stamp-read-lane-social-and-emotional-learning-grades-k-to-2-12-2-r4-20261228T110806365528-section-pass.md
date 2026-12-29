STATUS: PASS
Line: section social-and-emotional-learning-grades-k-to-2 12.2

I read the full section plan, all eight pieces, unit plan 12, the relevant course rules and ledger rows, and the adjoining handoffs. The section teaches both grade 1 skills, preserves the week-long goal comparison and reserves fresh situations for the exits and end-of-unit assessment. Both alternate schedules fit their stated minutes. I found no FIRM in the section layer. Two clarifications would improve the instructions before teaching.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-2.md:62; items.csv:646 | SOFT | key | The wiping question asks what the helper could clear. Moving the washable plate is also a reasonable answer. The key names the napkins and introduces the aim of keeping something dry, which the question leaves implicit. The look-for is broad enough to avoid a definite false rejection. | Ask “What could the helper move so the wet cloth won't spoil it?” Accept the paper napkins or another defensible choice with an explanation. Keep both result pictures hidden until everyone answers. |
| opener.md:16; u12-2.md:100 | SOFT | other | The weekly session needs *A photo and a frame*, ordinarily supplied on day 120. Its material and source rows name only day 120, which does not run separately before this weekly session. The opener names the piece, so the teacher can obtain it, but the day 121 preparation list does not surface it directly. | Add a weekly-only preparation instruction to day 121 to retrieve or print 15 copies of `u12-1/frame.md` before session two. Include the piece in that day's dependencies. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s12-P121-3`: change `stem` to “What could the helper move so the wet cloth won't spoil it?” Clarify `steps` to accept a defensible choice that protects an object from the wet cloth. Retain the napkins as the sample answer and update the corresponding `wrongs.csv` note. Advance the item version.
- `materials.csv:557`, *A photo and a frame*: retain `made_day=120` and change `used_days` to `120 121`, identifying the weekly use in `note`.
- `sources.csv:447`, `s12-1-frame`: change `days` to `120 121`.
- `days.csv:122`, day 121: append *A photo and a frame* to `supplies` and its existing `courses/social-and-emotional-learning-grades-k-to-2/u12-1/frame.md` path to `leans_on`. Match the day header.

For the layer above: none

For the layers below: The at-home lessons on days 122 and 123 depend on day 121 despite the course's skippable-day rule. The days report counts the shared fault once. It also identifies two smaller implementation issues.

Checked / not checked:

- Read `lessons.txt` first, followed by the named plans, eight pieces, day files, course rules, engine requirements and relevant CSV records. Checked the inherited goal card, neutral shapes, tower, record and teaching log.
- Verified the standard verbs against `data/standards/casel-5.txt:22,38`. The section's invented stories and pictures are credited as original in `sources.csv` and `source-map.csv`. No outside factual source was required for these cases. The error examples are explicitly from memory in the unit plan and `errors.csv`. I relied on no additional memory-based factual claims.
- Checked the five assessment situations individually.

| Item | Where the required skill is taught | Where I looked for the answer |
|---|---|---|
| E121 | `u12-2.md:62-65`; `d121.md:43,55,65` | Bin model, pocket task, goal card, student frames and `viewx121.md:7-13`. No completed easel inspection is supplied. |
| E122 | `u12-2.md:62-63,77-81`; `d121.md:43,55`; `d122.md:44-54` | Saved goal, practice bins, job pictures, frames and `viewx122.md:7-13`. The empty snack area gives neither a completed plan nor a quantity. |
| E123 | `u12-2.md:62-64,79,94-97`; `d123.md:47-63` | Sorting, wiping, delivery, books, envelope and `viewx123.md:7-13`. No lifting decision or benefit is shown. |
| End item 4 | `s12.md:16,59`; `d121.md:43,55,69-71`; `d122.md:38-40`; `d123.md:41` | Goal card, practice bins, easels, `viewe4.md:7-11` and `d127.md:59,128-130`. The two, one and zero pencils are the evidence to interpret. No answer is marked. |
| End item 5 | `s12.md:16,60`; `d121.md:45-61`; `d122.md:54`; `d123.md:55-69` | Table, stacking mats, books, drawing, `viewe5.md:7-11` and `d127.md:60,132-134`. The doorway decision remains new. |

- Checked all regular schedules against 20 minutes. Weekly session two totals `2 + 5 + 3 + 4 + 3 + 3 = 20`. The five-minute E118 return totals `60 + 20 + 120 + 100 = 300` seconds. Weekly session three and the first Application agree with `u12-3.md:166`.
- Checked the shortened year without day 122. The substituted opening totals `30 + 130 + 140 = 300` seconds. The two-minute mat check replaces Together. Day 124 receives the clay rehearsal at `d124.md:39`.
- Checked the original SVG content against the pictured tasks and keys. Visual polish and rendered layout were outside this read.
- Both requested day-shape reports completed. Their sole exception was day 27 in section 3.2. The frame check and Kit 21 check reported zero failures.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only course-range rerun with printing disabled reported zero failures across these days and pieces. Printed fit remains unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:12.2": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/choice.md": "3984693977b46463", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/jobs.md": "1f88d07ea90b1b98", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/opener.md": "1ae41a0d553cbd2b", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/pockets.md": "aa2f2bb7ab60b602", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/table.md": "50e743dc63c01be1", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/viewx121.md": "e677f386918b981a", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/viewx122.md": "438af02484642be9", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/viewx123.md": "79cb47dc02553b0b", "docs/courses/social-and-emotional-learning-grades-k-to-2/u12-2.md": "dac46360017a6607"}} -->
