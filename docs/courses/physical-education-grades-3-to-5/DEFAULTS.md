# Physical Education, grades 3 to 5: what holds every day

Generated 2026-12-11 by scripts/defaults.py (later.csv L76) from its band and subject blocks; edit any line that differs for this course and it is kept. A section plan or day writes only what differs from this.

- **The day.** 35 minutes (frames.csv); at most 525 words of teacher prose (15 a minute of the day).
- **The day shape** (docs/courses/ENGINES.md; `python -X utf8 scripts/dayshape.py shape --course physical-education-grades-3-to-5` prints it): Understanding, Fluency and Application days `movement` (provisional): Set-up (optional), Warm-up, Teach (optional), Together, On your own/Partners, Groups (optional), Exit ticket, Clean-up (optional); On your own and Partners at least 5 min; `Show: try it on the signal` (or another word on the list). Every part name starts with a role word; each block opens with a Warm-up, carries a `Show:` line before work alone and ends with an Exit ticket. A section plan names another engine for a day only with a reason. Check and Respond days keep their own shape.
- **Student page:** at most 350 words a student reads, everything printed included (ours, untested); 14 point type; no sentence over 15 words.
- **Test and check days are held by time,** not by the word limit: a slow reader, at 60 words a minute, reads everything and still finishes the questions in the minutes given. What does not fit is shortened or split (docs/courses/LESSON-DAY.md, "Tests and new passages are held by time").
- **At home.** 30 to 40 minutes, one parent and one child, at most 170 words; no timer, grade or score.
- **Safety and space first:** every activity fits the space, equipment and weather the frame names, with a low-equipment and a wet-weather version; a new skill is first tried with the teacher watching.
- **Repair slots fit what is routed to them.** Every hand-back lands in a named part of its day (handbacks.csv `where`) that holds its minutes; a warm-up holds one repair of at most 5 minutes, more goes to the small group during On your own (plan.py checks).
- **Exits ask a transfer:** a new case that needs the day's idea, not the worked example in new numbers.
- **Talk.** Every student may pass in public talk; no one is the example of a mistake.
