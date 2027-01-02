# Grade 3 math: what holds every day

Generated 2026-11-18 by scripts/defaults.py (later.csv L76) from its band and subject blocks; edit any line that differs for this course and it is kept. A section plan or day writes only what differs from this.

- **The day.** 60 minutes (frames.csv); at most 900 words of teacher prose (15 a minute of the day).
- **The day shape** (docs/courses/ENGINES.md; `python -X utf8 scripts/dayshape.py shape --course math-grade-3` prints it): Understanding, Fluency and Application days `explicit`: Warm-up 5 to 10 min; Teach and Together 15 to 21, every student showing each answer (`Show: boards`: a sheet protector over card and a dry-erase marker; on the paper path a sheet held up); On your own at least 15, with the teacher's small group picked from the last exit; Partners at most 9; Exit ticket. Every part name starts with a role word; each block opens with a Warm-up, carries a `Show:` line before work alone and ends with an Exit ticket. A section plan names another engine for a day only with a reason. Check and Respond days keep their own shape.
- **Student page:** at most 350 words a student reads, everything printed included (ours, untested); 14 point type; no sentence over 15 words.
- **Test and check days are held by time,** not by the word limit: a slow reader, at 60 words a minute, reads everything and still finishes the questions in the minutes given. What does not fit is shortened or split (docs/courses/LESSON-DAY.md, "Tests and new passages are held by time").
- **At home.** 30 to 40 minutes (up to 50 on a Check day), one parent and one child, at most 170 words; no timer, grade or score.
- **Notation is taught before it is tested,** across section edges too. The key opens with the line lesson.py picks by standard.
- **Every tool has a paper path,** and every question is an items.csv row with a computed key.
- **Repair slots fit what is routed to them.** Every hand-back lands in a named part of its day (handbacks.csv `where`) that holds its minutes; a warm-up holds one repair of at most 5 minutes, more goes to the small group during On your own (plan.py checks).
- **Exits ask a transfer:** a new case that needs the day's idea, not the worked example in new numbers.
- **Talk.** Every student may pass in public talk; no one is the example of a mistake.
