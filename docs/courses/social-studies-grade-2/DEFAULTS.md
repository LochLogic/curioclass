# Grade 2 social studies: what holds every day

Generated 2026-11-18 by scripts/defaults.py (later.csv L76) from its band and subject blocks; edit any line that differs for this course and it is kept. A section plan or day writes only what differs from this.

- **The day.** 30 to 40 minutes (frames.csv); teacher prose at most 15 words a minute of the day's own length (600 at 40 minutes).
- **The day shape** (docs/courses/ENGINES.md; `python -X utf8 scripts/dayshape.py shape --course social-studies-grade-2` prints it): Understanding and Application days `sources` (provisional): Warm-up, Teach (optional), Together, On your own, Partners (optional), Exit ticket; On your own at least 10 min; `Show: mark the page` (or another word on the list). Fluency days `explicit`: Warm-up 3 to 7 min; Teach and Together 10 to 14, every student showing each answer (`Show: boards`: a sheet protector over card and a dry-erase marker; on the paper path a sheet held up); On your own at least 10, with the teacher's small group picked from the last exit; Partners at most 6; Exit ticket. Every part name starts with a role word; each block opens with a Warm-up, carries a `Show:` line before work alone and ends with an Exit ticket. A section plan names another engine for a day only with a reason. Check and Respond days keep their own shape.
- **Student page:** at most 150 words a student reads, everything printed included (ours, untested).
- **Children read little or not at all.** The student page is pictures, boxes to draw in and short labels; a line on the teacher page says what to read aloud (in English, the text the day teaches children to read is printed for them). 18 point type.
- **Stems are spoken.** An exit or end item asks one thing, aloud, in a child's words; three asks in one stem are three items. Exit and end items have `path` spoken in items.csv unless the plan names a drawing or a written word the child can make.
- **Turns are counted.** A part where each child takes a turn is children times turn length, and one adult hears one child at a time: an exit or check heard one by one costs children times minutes for one adult (25 children at 1 minute is 25 minutes), so it is split across days or replaced by a move every child shows at once. A rotating six heard is fine for talk, with a record column naming who was heard, but it never stands in for an exit or a `Show:` (docs/courses/ENGINES.md).
- **One marking scale:** shown, shown with help, not yet seen.
- **Stories:** one actor per scene, so a child can say who did what; practice cases are invented and the teacher says so aloud.
- **At home.** 15 to 30 minutes, one grown-up or older child, any day skippable; the exit is asked aloud.
- **Sources are free and checked once for the course** at plan data (status `checked: <date>`); a passage that cannot be checked is cut. A reserved source is never named before its day.
- **Sensitive topics** follow the frame's lines; no student reports on home, family, money, bodies or religion.
- **Repair slots fit what is routed to them.** Every hand-back lands in a named part of its day (handbacks.csv `where`) that holds its minutes; a warm-up holds one repair of at most 5 minutes, more goes to the small group during On your own (plan.py checks).
- **Exits ask a transfer:** a new case that needs the day's idea, not the worked example in new numbers.
- **Talk.** Every student may pass in public talk; no one is the example of a mistake.
