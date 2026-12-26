# Visual Arts, grades K to 2: what holds every day

Generated 2026-12-24 by scripts/defaults.py (later.csv L76) from its band and subject blocks; edit any line that differs for this course and it is kept. A section plan or day writes only what differs from this.

- **The day.** 40 minutes (frames.csv); at most 600 words of teacher prose (15 a minute of the day).
- **The day shape** (docs/courses/ENGINES.md; `python -X utf8 scripts/dayshape.py shape --course visual-arts-grades-k-to-2` prints it): Understanding, Fluency and Application days `studio` (provisional): Set-up (optional), Warm-up, Teach (optional), Together, On your own, Share (optional), Exit ticket, Clean-up (optional); On your own at least 16 min; `Show: try it on the signal` (or another word on the list). Every part name starts with a role word; each block opens with a Warm-up, carries a `Show:` line before work alone and ends with an Exit ticket. A section plan names another engine for a day only with a reason. Check and Respond days keep their own shape.
- **Student page:** at most 60 words a student reads, everything printed included (ours, untested).
- **Children read little or not at all.** The student page is pictures, boxes to draw in and short labels; a line on the teacher page says what to read aloud (in English, the text the day teaches children to read is printed for them). 18 point type.
- **Stems are spoken.** An exit or end item asks one thing, aloud, in a child's words; three asks in one stem are three items. Exit and end items have `path` spoken in items.csv unless the plan names a drawing or a written word the child can make.
- **Turns are counted.** A part where each child takes a turn is children times turn length, and one adult hears one child at a time: an exit or check heard one by one costs children times minutes for one adult (25 children at 1 minute is 25 minutes), so it is split across days or replaced by a move every child shows at once. A rotating six heard is fine for talk, with a record column naming who was heard, but it never stands in for an exit or a `Show:` (docs/courses/ENGINES.md).
- **One marking scale:** shown, shown with help, not yet seen.
- **Stories:** one actor per scene, so a child can say who did what; practice cases are invented and the teacher says so aloud.
- **At home.** 15 to 30 minutes, one grown-up or older child, any day skippable; the exit is asked aloud.
- **Making comes first, and taste is never scored.** The check scores the technique and the look-fors the unit plan names, never talent, neatness or whether the work is liked; the step card is withdrawn before the check.
- **Set-up and clean-up have their own minutes** (docs/courses/arts/STANDARD.md 3.4), with a free or found-material option for every supply, and the unit plan's safe-use rules on the teacher page.
- **Nobody performs or shows alone unless they choose to.** Work is studied with its rights line; nothing sacred or ceremonial is copied, worn or acted out (docs/courses/arts/APPROACH.md, Sensitive ground).
- **Repair slots fit what is routed to them.** Every hand-back lands in a named part of its day (handbacks.csv `where`) that holds its minutes; a warm-up holds one repair of at most 5 minutes, more goes to the small group during On your own (plan.py checks).
- **Exits ask a transfer:** a new case that needs the day's idea, not the worked example in new numbers.
- **Talk.** Every student may pass in public talk; no one is the example of a mistake.
