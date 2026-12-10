# Job: write unit {unit} plan of {course} ({subjname})

[COURSE] = {course}, a {subjname} course (data/plans/course-list.csv, data/plans/frames.csv subject `{subject}`). You
write the plan for unit {unit}: docs/courses/{course}/s{uu}.md only. You work from a fresh clone, through a pull
request, as an outside contributor (CONTRIBUTING.md, "Taking an issue" and "Course chain work"), or as the lead. Your
own passing read makes the unit ready for its final read; only Claude's final read turns it green.

This brief is rendered from the kit (`python -X utf8 scripts/kit.py brief unit write {course} {unit}`); what is
particular to {subjname} comes from its profile in data/kits/subjects.csv and the documents it names.

## The lock: what you may touch

- Work only on a course whose unit plan layer is open: `python -X utf8 scripts/chain.py status {course}` shows
  "Scope and sequence green" and "Unit plans open" (the layer's issue is labeled `chain: open`). Never write a unit
  plan of a course whose scope is not green: the gate's course chain lock fails the pull request.
- You change only docs/courses/{course}/sNN.md files (and, to file your read, the report under docs/reviews/{course}/
  and data/plans/stamps.csv, both written by `stamp.py accept`, never by hand). Never edit the frame, the scope and
  sequence, data/plans/{course}/days.csv, {progression}, the standards files, scripts, briefs or AGENTS.md. A fault you
  find above your layer goes in your pull request description and your read report under "For the layer above",
  with the evidence. Nothing above is edited from below (AGENTS.md, "Layers align up").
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
own-word lines, the progression rows and their words, days, kinds, minutes, the earlier rows and their rule, the
safety and sensitivity days, the day list) live in data and render from it; read them in the skeleton or through
plan_facts.py. Never copy a fact into the plan: a `<!-- skel -->` block in a written plan fails the gate. Replace
every `TODO(writer)` line with the content it asks for, keep the headings, and keep the Day list table as generated.
If a starter already exists, the script keeps it; to start over, delete the file first.

## Read first

AGENTS.md (whole; "Reads and stamps", "Course chain", "Layers align up", "Rules that bind every job"),
docs/GLOSSARY.md, docs/courses/UNIT-PLAN.md (the fields; the math-only parts do not apply), {approach} (what a
{subjname} unit carries, field by field, and its sensitive ground), {standard} (ids, quoting, depth, pacing, rooms),
{lens} (what a reader catches), then the course's frame (unit {unit}'s row, seams, models carried, cross-subject
leans, "For the lead"), scope-and-sequence.md (unit {unit}'s section) and unit {unit}'s rows of days.csv. Where an
earlier unit plan of this course exists, read it first, keep its shape and voice, and keep or change its carried list.

## What every unit plan carries

- **Field 2, the ids and their parts:** each id with its parts, one part per action, in our own words, with its
  limit (from the profile's standards files: {standards}); never quote the standard's own wording. Every part has an
  end-of-unit item or a kept product. What {approach} adds to field 2 is there.
- **Carried:** what the unit carries (a model, card, frame or tool), the day it is shown, the days it is carried, the
  day it is withdrawn, and the day students first do it alone, before the check.
- **Field 5:** the end-of-unit assessment as {approach} describes it; every teacher-judged item has look-fors and two
  sample answers (one that meets them, one that does not); one line on accommodations; the **Goal map** table the
  starter asks for (`unitplan.py check` reads it): one row per teaching day (goal verb, exit kind produce or recognize,
  exit shape, a different practice shape).
- **Field 6:** one error or first idea per letter, with what it shows and its source or "from memory".
- **Field 8:** tools and supplies with a free or found option; the safety step for any hands-on or moving day; a
  paper path for any digital step. A tool never judges a student.
  Name a tool by its id in data/instruments.csv. A tool the unit needs that is not listed there is named anyway,
  with "does not exist", and gets one row in data/plans/<course>/tool-asks.csv (instrument, title, unit, days,
  mark, job, print_cannot, note). "Tools: None" is a full answer where print serves.
- **Field 9:** the family note as {approach} asks (in English and Spanish where it says so; label them "English:" and
  "Spanish:").
- **Field 10:** each source with its rights line and what was read, what the sensitivity read must study, and what
  was not seen.
- **Sensitive ground:** apply {approach} and {standard} on it, and the controls a reader checks: {controls}.

## Settled (apply; do not raise)

- Facts are checked on source pages today, never from memory. A page that refuses an automated read (403, bot wall)
  is never fetched another way: try one other solid source; if none opens, keep the fact with its url and "browser
  check" and list it in your pull request. Anything left unchecked is marked "from memory".
- Write UTF-8 with LF line endings; a "?" standing for a lost apostrophe or accented letter fails the gate. No em
  dashes; "Curio Class" in full; US spelling; no company or product names in anything a student, teacher or family
  reads; no claim that anything was reviewed, approved or endorsed.
- Day numbers in prose match days.csv. No day is added beyond the frame's totals; minutes are the frame's.
- Readiness: unit 1's start-of-year check, where the frame places one, is at the end of day 1 after the hook; any
  other unit's check is given before it opens. Where the skeleton's field 4 says days.csv and rule 2 disagree, plan
  what the plan can inside existing time and list the disagreement in your pull request; never change days.csv.
- Scored work is made on an earlier day than the score and has had its feedback first.
- Leans on other subjects are named, never retaught.
- From the Arts and Music pilot's final reads (music K to 2, 2026-12-09), faults that failed every unit:
  - The safety step lists every hands-on, moving or equipment day in the Day list, check and respond days included,
    never a sample.
  - A wrong answer goes under the error letter whose text describes it; add a letter rather than reuse a near one.
  - Field 4 never says "no retrieval" when days.csv's `retrieves` names one for a day of the unit: check the column.
  - A check or respond day shows its minutes with set-up and clean-up inside the session.
  - An item asks every part its id and the frame's evidence line name: "or" and "if" in a prompt drop a part.
  - "Builds on" comes from the progression's `assumes` and the frame's Seams row. Each named source is one specific
    work or page, never a collection's home page.
- From the generic pilot's final reads (library and research skills K, 2026-12-10; one FIRM in four units):
  - A retrieval or practice case never reuses an earlier unit's exit or check case; pick a new one and search the
    course's plans for it first.
  - Whole-class turns show their arithmetic for about 30 children (a circle of 30 at 30 seconds each is 15 minutes),
    and a revise step gives a time each child can use.
  - A picture, cover or caption shown before an exit never shows that exit's answer.
  - Remove every leftover skeleton line, and write the family note in full in English before any other language.
  - Links are plain: no tracking or referral parameters (`?oai_link_source=`, `utm_`); a phone line is `tel:988`.
  - An invented teaching case is never cited as a source: the error register's Source reads "from memory (met on
    day N)".
  - Items are scored where the frame takes the end-of-unit page (the Check session). An item met on an observe or
    Application day is that day's exit evidence, given feedback, and a later item scores the same part on a new case.
  - Re-add every session's minutes after a re-time and write the sum (4 + 13 + 3 = 20).
- No pipeline notes in the plan (skeleton, gate, run or reviewer remarks); they go in your pull request.
- Keep under the word cap (UNIT-PLAN.md "Length"; unitplan.py counts it) by choosing less, not by compressing words.
  Plain full sentences for a teacher reading quickly; no slash chains or shorthand.

## File your read (contributor read, never final)

When s{uu}.md passes `unitplan.py check`, read it cold with the read brief
(`python -X utf8 scripts/kit.py brief unit read {course} {unit}`) against the layers above. FIRM is a hard fault
only; taste is SOFT and never fails a read. Fix what you find and read again until it passes. Then:

```
python -X utf8 scripts/stamp.py line "unit {course} {unit}"      # prints the node and the file hashes
python -X utf8 scripts/stamp.py accept ../reads/{course}-s{uu}-unit.md --reader <your name>
```

Edit the plan after the read? Its hashes no longer match: read again. Never pass `--final`, never edit or remove a
stamps.csv row, and never stamp by hand: the gate fails each.

Commit the plans, the filed reports and stamps.csv in one pull request (`Closes #<issue>`), with a fresh main merged
in and every stamps.csv row from both sides kept; list the checks you ran and their results, the facts marked
"browser check" or "from memory", and anything for the layer above.

Never open (data/homes.csv kinds never-touch, state, blind; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, data/docs-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*.
