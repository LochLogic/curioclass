# Job: write the section plans of unit {unit} of {course}

Written 2026-11-17 for the kindergarten social studies probe (COURSE-RUN stage 5; written under PRODUCTION-PATH step 7, "How section plans are
authored", with a Sonnet writer while Codex is out of quota). One run writes every section of one unit, so the
shared context is loaded once and the handoffs between sections are seen together.

## Read, in this order

1. AGENTS.md (the rules for every worker), then docs/GLOSSARY.md only for a word you are unsure of.
2. docs/courses/UNIT-PLAN.md: "The rules", "The section plan: fields, in order", "Length" and "Blank copy: section
   plan". These are the rules card; nothing else defines a section plan.
3. The unit plan docs/courses/{course}/s{uu}.md, whole.
4. The skeletons docs/courses/{course}/section-skeletons/u{uu}-*.md. Every line between `<!-- skel -->` markers is
   data, rendered beside the plan: never copy it into the plan (a marker in a written plan fails the gate); the
   plan holds your prose, under the skeleton's headings. Every `TODO(writer)` is yours.
5. For shape only, one finished section plan from another course: docs/courses/world-history-i/u03-4.md. Do not
   copy its content or its length; it is a high school section.
6. The course frame docs/courses/{course}/frame.md: only the row and notes for unit {unit}, and its Sensitive
   topics lines.

Never open (data/homes.csv kinds never-touch, state, blind, pilot; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, data/docs-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*, any path containing math-4, docs/courses/*-spine.md, docs/courses/NEXT-SPINES.md, docs/courses/math-3-5-progression*.md, docs/reviews/*science-4-spine*.

## Write

One file per section, docs/courses/{course}/u{uu}-{n}.md, in the fields of the blank copy, every TODO filled.

- **Defaults first.** docs/courses/{course}/DEFAULTS.md says what holds every day (minutes, caps, type size, exits,
  At home). A section plan writes only what differs from it.
- **Kindergarten first.** Children do not read yet. Evidence is spoken, drawn, pointed to, sorted or acted out and
  seen by the teacher; an "exit question" is asked aloud with picture cards, and its wrong answers are what a
  five-year-old actually says. Days are 20 to 30 minutes; the `- **N min. Part.**` lines must add up inside that.
- **The day's engines** (docs/courses/ENGINES.md; Lemay, 2026-12-14). `python -X utf8 scripts/dayshape.py shape
  --course <course>` prints the course's blocks, the engine each day kind runs and its minutes. Every part line
  starts with a role word; each block opens with a `Warm-up`, carries a `Show:` line from the closed list in the part
  the engine names (with what the teacher does with what students show), gives `On your own` at least its floor with
  the small group the teacher pulls from yesterday's exits, and ends with an `Exit ticket`. Name another engine only
  with a reason (`Engine:` under the kind line); runs take `Run:` and `Phase:` lines. Check and Respond days keep
  their own shape. Use the cheapest material that does the job and give its cost.
- **Read-alouds are ours.** The unit plan names original picture read-alouds and picture sequences (field 10).
  Name them as it does; never name, quote or depend on a copyrighted picture book. A public-domain folktale may be
  named with its source.
- **Sensitivity.** Homes, families, money, bodies, religion and names differ. No child is asked to report on home,
  share about themselves in public, or be the example of a mistake. Follow the frame's Sensitive topics lines.
- **Rule 4:** no taught case, number or picture reappears in an exit or check.

## Rules from the probes (2026-11-18; each one a fault found in every subject so far)

1. **A repair slot fits what is routed to it.** Every hand-back, retry and error repair sent to a day lands in a
   named part of that day (handbacks.csv `where` is a word of the part's name) whose minutes hold all of it. A
   warm-up holds one repair of at most 5 minutes; more goes to the small group during `On your own` (`where` = `own`),
   and a "Return and repair" part is kept for Respond days. When the receiving
   day is in the next section, give that day the slot too. An error letter's `if_many` minutes fit the slot it
   names. `plan.py check` fails a planned day whose part cannot hold its hand-backs.
2. **Shared equipment fits the minutes.** Count it: groups times minutes a turn must fit inside the part. One scale
   for six groups in 11 minutes does not; add stations, make it a demonstration with readings shared, or widen the
   part. The same holds for one reading per child (a shadow stick, a turn at a tool) and for a teacher who must hear
   each child.
3. **Real readings, with a fallback.** Where the class can measure, it measures. An invented record is the named
   fallback, said aloud to be invented, and the plan says what happens when a reading fails (no gain on a
   whole-gram scale, a cloudy day). Safety notes name the equipment actually used.
4. **Notation and terms are taught before they are tested.** No exit, check or At home asks for a symbol, rule
   form or term before the day that teaches it, across section edges too.
5. **Exits ask a transfer.** An exit is a new case that needs the day's idea, not the worked example again in new
   numbers.
6. **Set-ups for later units** (soil to dry, a plant to grow, a monthly reading) take at most 5 minutes of a day
   and are named as set-ups, so the day's own storyline holds. Start one only as early as its lead time needs.

Added after the confirm probe (L78, docs/reviews/probe-confirm-2026-11-18.md):

- Rule 3 also means **a reading inside the instrument's step**: a 1 g scale cannot show a 0.7 g change. Name the
  instrument's step beside each planned reading; where it cannot resolve the change, the reading is a demonstration
  on a finer instrument or the invented record is the plan, said so.
- Rule 2 also covers **clean-up**: goggle cleaning, handwashing and spills have supplies named and minutes counted
  (thirty students at two sinks is not two minutes).

English, in addition:

11. **Content notes name what the texts contain** (death, execution, violence, slavery, racism, religion, abuse,
    addiction, slurs left out), not only the topic the unit is about.
12. **Reading fits the minutes:** about 120 words a minute read in class, alongside the day's other parts. More goes
    to a teacher read-aloud or home reading, named.
13. **One word, one sense at a time:** a word the day checks in one sense, which a text the class reads uses in
    another, gets a line saying so.
14. **A passage used on several days keeps its terms:** states, implies and suggests mean the same on every day.

Kindergarten to grade 2, in addition (kindergarten probe, L74):

7. **Stems are spoken.** An exit or end item asks one thing, aloud, in a child's words; three asks in one stem are
   three items or one.
8. **Minutes are counted as turns.** A part where each child takes a turn is children times turn length; "five
   groups of six, two minutes a group" in a 10-minute part does not fit. Hear a rotating six a day, with a record
   column naming who was heard.
9. **One marking scale** per record: shown, shown with help, not yet seen. Do not mix it with points or
   "insufficient evidence".
10. **One actor per story scene,** so a child can say who did what; a puppet speaks one line at a time.
- **One wrong answer, one letter.** Each wrong answer is tagged with exactly one error letter from the unit's register.
  When a likely wrong answer on an exit fits no letter there, do not force it onto a near letter: add a new letter
  after the unit's last one (one misconception, what it shows, its source, a worked example and its `if_many`
  action), give it in the section plan's error table, and list it in your report under "Plan points" as "register
  add". The data step writes it to errors.csv with the unit's letters; the unit plan's field 6 takes it at the unit's
  next read (lead call, 2026-12-08, from the science grade 6 and 7 run: many exits fit no existing letter).
- **Caps:** 1,600 words per section plan, not counting fields 3, 4 and 6 (UNIT-PLAN "Length"; cut in its order).
- No em dashes. Write "Curio Class" in full if you name it. No company or product names in teacher-facing text.
- Where the unit plan is wrong or silent, decide, write it in the section plan, and list it in your report under
  "Plan points". Do not edit the unit plan, days.csv or any other file (in a ladder run, `scripts/ledger.py add` is the one
  exception).

## In a course run (docs/COURSE-RUN.md; a subject written grade by grade from kindergarten up)

The job names it when it is one (the kit in docs/pipeline/kit/). Continuity across sections and grades is the point of the run.

- **Read the ledger first:** `python -X utf8 scripts/ledger.py show <subject> --before {course}` lists what the
  earlier grades and this course's earlier sections teach. Also read this course's section plan just before yours,
  if one exists.
- **Build on it.**
  - A term, model or routine the ledger shows is review here: name it as review, in the same words, and do not
    teach it as new.
  - A case or investigation an earlier grade used may come back as a reminder, never as an exit or check (rule 4
    holds across grades).
  - Where the unit plan and the ledger disagree on wording, keep the ledger's wording and list it under "Plan
    points".
- **Add what you plan,** one call per entry, day left blank:
  `python -X utf8 scripts/ledger.py add <subject> {course} u{uu}-<n> "" <kind> "<entry>" "<note>"`.
  - Kinds are term, notation, model, case, investigation, material, routine, text and skill.
  - Add `--student-word` to a term row only when the section teaches that word to students as vocabulary (they
    say, read and use it, and need a student-facing definition); every other term row is for teachers and writers.
  - Add every new term and every case, investigation, model and routine the section teaches. Add a material only
    when students handle it for the first time.
  - Add review entries too, with the note "review of <course> <where>". If the cited entry is still at stage planned
    (not yet written), add "planned only" to the note and do not build on its wording.
  - Never edit the CSV by hand.
- **A fresh read of the grade's plans follows** (COURSE-RUN stage 5), then one fix job. The gates below still must
  pass.

## Gates

`python -X utf8 scripts/unitplan.py check {course}` must pass for your files (the caps and the letter gate).
Search your files for "TODO(writer)" and for the em dash character: none may remain.
Each check item's plan line asks for exactly what its key will score, one ask per item, and names where every source
the child needs is printed or read aloud (docs/agents/DAY-WRITER.md rules 18 and 19 list what blind key reads fail).

Do not commit or push. Last message (under 250 words): files written with word counts; plan points you decided;
anything a reader should look at first.
