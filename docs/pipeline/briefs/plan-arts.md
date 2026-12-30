# Job: write unit {unit} plan of {course} (Arts and Music, outside contributor)

**No arts unit plan is open yet (2026-12-29).** The courses were rebuilt, and progressions and frames come first. Use this
brief only when an issue for {course}'s unit plans is labeled `chain: open`. The old arts plans are scrap: never open,
copy or fix one, and never count an old read (docs/courses/arts/STANDARD.md, "Old work is scrap").

[COURSE] = {course}, one of the 51 Arts and Music courses (data/plans/course-list.csv, subject `arts`). You write the
plan for unit {unit}: docs/courses/{course}/s{uu}.md only. You work from a fresh clone, through a pull request, as an
outside contributor (CONTRIBUTING.md, "Taking an issue" and "Arts and Music chain work"). Your own passing read makes
the unit ready for its final read; only Claude's final read turns it green.

## The lock: what you may touch

- Work only on a course whose unit plan layer is open: `python -X utf8 scripts/chain.py status {course}` shows
  "Scope and sequence green" and "Unit plans open" (the layer's issue is labeled `chain: open`). Never write a unit
  plan of a course whose scope is not green: the gate's course chain lock fails the pull request.
- You change only docs/courses/{course}/sNN.md files (and, to file your read, the report under docs/reviews/{course}/
  and data/plans/stamps.csv, both written by `stamp.py accept`, never by hand). Never edit the frame
  (docs/courses/{course}/frame.md), the scope and sequence (scope-and-sequence.md), data/plans/{course}/days.csv,
  data/progressions/arts.csv, arts-courses.csv or arts-excluded.csv, the standards files, scripts, briefs or AGENTS.md.
  A fault you find above your layer
  (a wrong fact in the frame, a day that cannot fit, a days.csv row that disagrees with the rules) goes in your pull
  request description and your read report under "For the layer above", with the evidence. Nothing above is edited
  from below (AGENTS.md, "Layers align up").
- Never commit the generated files under docs/courses/{course}/unit-skeletons/ (git ignores them).
- One pull request per course, or per few units of one course. Two pull requests never write the same course at once.

## Setup and commands

```
git fetch origin main && git checkout -b outside/<issue>-<course>-units origin/main
pip install -r requirements.txt
python -X utf8 scripts/gate.py --course {course}              # once before any change: stores the baseline
python -X utf8 scripts/unit_skeleton.py {course} {unit}        # writes the starter s{uu}.md and unit-skeletons/s{uu}.md
python -X utf8 scripts/plan_facts.py {course} s{uu}.md         # the plan with its facts from data (your read view)
python -X utf8 scripts/unitplan.py check {course}              # until s{uu}.md passes (unwritten units are skipped)
python -X utf8 scripts/gate.py --course {course}               # no new failures
python scripts/check_safety.py
```

The starter holds headings and `TODO(writer)` lines only. The mechanical facts of each field (the ids and their
own-word lines, the progression rows and discipline words, the frame's processes and works, days, kinds, minutes,
the earlier rows and their rule, the safety days, the day list) live in data and render from it; read them in the
skeleton or through plan_facts.py. Never copy a fact into the plan: a `<!-- skel -->` block in a written plan fails
the gate. Replace every `TODO(writer)` line with the content it asks for, keep the headings, and keep the Day list
table as generated. If a starter already exists, the script keeps it; to start over, delete the file first. Run
`python -X utf8 scripts/unit_skeleton.py --day-lists {course}` only if the lead changes days.csv later.

## Read first

AGENTS.md (whole; "Reads and stamps", "Course chain", "Layers align up", "Rules that bind every job"),
docs/GLOSSARY.md, docs/courses/UNIT-PLAN.md (the fields; the math-only parts do not apply),
docs/courses/arts/PROGRAM.md (roles, page test, what is left out), the course's block in docs/courses/arts/COURSES.md,
docs/courses/arts/APPROACH.md (what an arts unit carries, field by field), docs/courses/arts/STANDARD.md (what may be
claimed, high school levels, lessons, cost and the ordinary room), docs/agents/lenses/arts.md (what a reader catches),
docs/pipeline/briefs/plan.md and plan-read.md, then the course's frame (unit {unit}'s row, seams, models carried,
cross-subject leans, "For the lead"), scope-and-sequence.md (unit {unit}'s section) and unit {unit}'s rows of
days.csv. Where an earlier unit plan of this course exists, read it first, keep its shape and voice, and keep or
change its carried list.

## What every arts unit plan carries (APPROACH.md; unitplan.py checks the starred words)

APPROACH.md has the full rule for each field. Write field 2 in its order, with its labels.

- **Field 2, steps and ids:** the unit's steps by id and role; then each id the unit checks in full, with its parts, one
  part per action, in our own words, with its limit; then the ids taught in part and what is missing. Claim only what
  the unit teaches and one named item shows in every part (STANDARD.md, section 3.1). Use the id and the line of
  data/standards/ncas-performance-standards-words.txt; never quote the standards, enduring understandings, essential
  questions or model cornerstone assessments (STANDARD.md, section 2).
- **Named in field 2:** the **technique***, the **works studied*** (at least one; two or more in a unit of 8 lessons or
  more), the **showing*** (what, to whom, on which day, and a way to take part without performing alone), and the easier
  and harder ways in.
- **Each responding or connecting id** has its work named and the lesson that teaches the step.
- **Each work on its own line:** work, maker, place, date, purpose, its label (make or perform, or look, listen and
  learn) and its **rights*** line (public domain, the open license, or "described and linked, not copied", with the
  page where it was checked). Public domain does not settle permission. A living maker gets "As of <month year>: ..."
  after a check of the last 24 months.
- **Cn10:** every task that ties art to the student's own life offers an **invented*** or **public*** option beside it (an
  invented person, a story character, a public figure), marked the same.
- **Sensitive ground:** the four rules in APPROACH.md. No student plays a character by an accent or a stereotype, and a
  sacred or ceremonial work is never performed or imitated.
- **Words of the art:** three to five taught in depth, with a picture, movement or sound and a sentence frame.
- **Field 5:** one to four watched items, each with its **look-fors*** (met, partly, not yet; never talent, speed,
  neatness, effort, identity or a comparison); up to four response lines; the watch group list for each lesson after the
  first; samples at two levels; the unseen work for a response item; the baseline look and the same look at the check;
  the kept piece. Write the **Goal map** table the starter asks for (`python -X utf8 scripts/unitplan.py check` reads
  it): one row per teaching day (goal verb, exit kind produce or recognize, exit shape, a different practice shape).
- **Day list:** the days in days.csv should follow APPROACH.md, "The shape of a unit", with the critique and its revision,
  the showing and the second try all there. If one is missing, that is a fault for the layer above.
- **Field 8, supplies and recordings:** the free or found option beside each supply, or the cost line from STANDARD.md,
  section 3.4, where there is none. Every recording by name. A tool never judges a work or a performance.
- **Field 8, safe use:** for every hands-on or moving day the clear space, surface, equipment and hazard, with the rules
  from APPROACH.md, "Safe use", each marked "from memory" unless a source page is named. The step's page limits and its
  one-child line, as written.
- **Section field 9 matter that belongs to the whole unit:** the equal ways, for a deaf student, a blind student, a
  student who works seated or with one hand, and a student new to English. Written for this unit. None of them only
  watches or helps.
- **Field 9:** the family note in English and **Spanish*** (label them "English:" and "Spanish:"), asking the family's yes
  for any showing outside class and any recording, and saying what it costs.
- **Field 10:** each work's source page (url), the community's own sources for any tradition, any work labeled leave
  out and why, what the sensitivity and safety reads must study (docs/pipeline/briefs/sensitivity-read.md), and what was not seen.

## Settled (apply; do not raise)

- Facts are checked on source pages today, never from memory: a work's maker, date, place, purpose, license and
  whether a group is still active. A page that refuses an automated read (403, bot wall) is never fetched another
  way: try one other solid source; if none opens, keep the fact with its url and "browser check" and list it in your
  pull request. Anything left unchecked is marked "from memory".
- Write UTF-8 with LF line endings; a "?" standing for a lost apostrophe or accented letter fails the gate. No em
  dashes; "Curio Class" in full; US spelling; no company or product names in anything a student, teacher or family
  reads; no claim that anything was reviewed, approved or endorsed.
- Day numbers in prose match days.csv. No day is added beyond the frame's totals. Lessons are 40 minutes in K to 5
  and 45 minutes in grades 6 to 12; set-up and clean-up sit inside them. A K to 2 student says the daily line to the teacher
  or a partner instead of writing it.
- High school names the course and "first course" or "second course", never a grade or a "Level 1 to 4". In arts.csv the
  grade keys 9 (first) and 10 (second), and 6, 7 and 8 for Studios 1, 2 and 3, are data keys, not the student's grade
  (STANDARD.md, sections 3.1 and 3.2).
- An optional drama or dance unit assumes no other unit. Its lesson 1 teaches the safe start, and its first line says
  "optional".
- No music unit plan is written before its recordings exist (PROGRAM.md, section 7).
- Nothing the owner has not decided is written as settled (PROGRAM.md, section 8).
- Readiness: unit 1's start-of-year check, where there is one, is the last ten minutes of day 1 after the hook; any
  other unit's check is given before it opens (the previous unit's last day). Day 1 opens on the hook. Where the
  skeleton's field 4 says days.csv and rule 2 disagree, plan what the plan can inside existing time and list the
  disagreement in your pull request; never change days.csv.
- A section the skeleton flags as over 15 days: propose the breaks in your pull request; never change days.csv.
- Error register: one misconception per letter, with its source or "from memory".
- Three lists of faults that failed most arts units in final reads (2026-12). The units are retired; the faults are the
  ones to expect. In music:
  - Safe-use lines list every singing, playing, playback and moving day in the Day list, check and respond days
    included, never a sample. Found sticks and pencils always carry the "never near a face" rule.
  - A wrong answer goes under the error letter whose text describes it; add a new letter rather than reuse a near one.
  - Field 4 never says "no retrieval" when days.csv's `retrieves` names one for a day of the unit (the skeleton line
    can be wrong here): check the column and write the retrieval prompt and what to do on a miss.
  - A respond, check or concert day shows its minutes with set-up and clean-up inside the 40 (for example
    3 + 12 + 20 + 5).
  - Each work names one specific piece and date, never a collection, archive home page or whole album; when any track
    of an album is sacred or ceremonial, name the one track used. Where a days.csv note says the plan checks a
    recording's rights, name the recording and its rights page: "browser check" does not meet it.
  - A traditional song performed for families names its text, its tune and a checked rights basis. Keep the frame's
    hedged origin for a traditional song; never state a disputed origin as fact.
  - An item asks every part its id and the frame's evidence line name: "or" and "if" in a prompt drop a part.
  - "Builds on" comes from the progression's `assumes` and the frame's Seams row; the showing line copies the frame's
    audience and the day days.csv gives it.
- In media arts and theater:
  - "Browser check" or a home page never meets a frame, scope or days.csv line that says the plan records or checks a
    page: name the item page you opened. If none can be found, write "to be named" and why; never a title no checked
    page shows.
  - A series, exhibition or body of work is not a work: name one piece and check the rest for content unsuitable for
    young children. Read or watch the end of every tale and film studied; add a content note or swap it.
  - Copy the frame's safety rules word for word (the screen rule included) and list every day the risk is in
    children's hands: acting, film, sound replay and found sound-maker days too. Kindergarten shakers are sealed by an
    adult and never mouthed; puppet sticks are sticks.
  - "Carried" copies the frame's Models carried row; "Builds on" comes only from the progression's `assumes` and the
    frame's Seams rows; Field 4's last-use days come from the skeleton table (check and respond days count).
  - Every showing day shows its minutes; a showing outside the class (partner class, hall, library) asks the family's
    yes. The unseen work in a check is never one the unit studied.
  - A family note dates a work by the work itself, not by the edition used for its rights; a living maker's "As of"
    line says what was found and where.
- In dance:
  - Date a work by its first performance, and give an archive item its own title. Read every picture book and film to
    the end, and a double bill's or program's warnings, before writing "no content note"; check a work's age advice
    on its own page. A contest, a festival or a tradition is not a work: name one dance.
  - Never name a piece, a teacher or a "confirmed" check from memory or from a later read: write "to be named" and use
    the frame's leave-out line. Never give a living artist a heritage no source states.
  - The Showing line names which look-fors the seated or one-limb version shows. Teacher's-spot timings are per child
    and must fit the frame's minutes per group; check days score the dance that was critiqued and revised.
- Scored work is made on an earlier day than the score and has had its critique and revision first.
- Leans on other subjects (STANDARD.md 6) are named, never retaught: music note values lean on math fractions, dance
  on PE motor skills, theater on ELA reading and speaking.
- No pipeline notes in the plan (skeleton, gate, run or reviewer remarks); they go in your pull request.
- Keep under the word cap (UNIT-PLAN.md "Length"; unitplan.py counts it) by choosing less, not by compressing words.
  Plain full sentences for a teacher reading quickly; no slash chains or shorthand.

## File your read (contributor read, never final)

When s{uu}.md passes `unitplan.py check`, read it cold as plan-read.md and the arts lens ask, against the layers
above (progression rows, frame, scope and sequence, days.csv). FIRM is a hard fault only (unsafe, wrong content or
key, a part that cannot run in its minutes, a claim no source supports, a contradiction with the layer above);
taste is SOFT and never fails a read. Fix what you find and read again until it passes. Then:

```
python -X utf8 scripts/stamp.py line "unit {course} {unit}"      # prints the node and the file hashes
python -X utf8 scripts/stamp.py accept ../reads/{course}-s{uu}-unit.md --reader gemini
```

Write the report outside the repository (here ../reads/{course}-s{uu}-unit.md); `accept` files a copy as
docs/reviews/{course}/stamp-read-{course}-s{uu}-unit.md and appends the stamps.csv row.

The report starts `STATUS: PASS` (or `STATUS: FAIL`), then `Line: unit {course} {unit}`, what you read, a table
(file:line, FIRM or SOFT, kind, what is wrong, the exact fix), "For the layer above" where needed, the
`unitplan.py check` result, and ends with the `<!-- read-hashes ... -->` line that `stamp.py line` printed. Edit the
plan after the read? Its hashes no longer match: read again. Never pass `--final`, never edit or remove a
stamps.csv row, and never stamp by hand: the gate fails each.

Commit the plans, the filed reports and stamps.csv in one pull request (`Closes #<issue>`), with a fresh main merged
in and every stamps.csv row from both sides kept; list the checks you ran and their results, the facts marked
"browser check" or "from memory", and anything for the layer above.

Never open (data/homes.csv kinds never-touch, state, blind; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*.
