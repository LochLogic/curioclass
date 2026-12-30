# Job: write the course frames for {courses}

A course frame (PRODUCTION-PATH step 2) says what a course is: its grades, the standards and
progression skills it owns, its days, its units in order with a reason for each, its seams with the courses before
and after, and (where there is a base text) the source map. Its scope and sequence (step 3) then sets every day in
order, so a frame names no single day. You write the frames for adjacent courses so the seams between them line
up; other writers do the other bands at the same time, and the seam with a course outside your band is read
afterwards.

## Read first (in S:\CurioClass)
1. AGENTS.md, then docs/PRODUCTION-PATH.md, steps 2 to 4 only.
2. docs/agents/lenses/{subject}.md (the subject lens) and the subject's bar: {bar}
3. docs/pipeline/briefs/frame-read.md: what the two readers will check. Write to pass it.
4. The progression: data/progressions/{subject}.csv. Your courses own these rows: {rows}. Read the rows of the
   grade before and after your band too (the seams).
5. The standards: {standards}
6. The decisions: docs/agents/decisions/DESK-ANSWERS.md, entries dated 2026-11-12 and 2026-11-13 for {subject}.
7. What the progression reads left for the frames: the "For the course frames" sections of
   docs/reviews/progression-cross-2026-11-13.md and docs/reviews/progression-cross-codex-2026-11-13.md, and the
   progression reviews for {subject} (docs/reviews/progression-{subject}-*2026-11-13.md), and the "For the lower
   layers" sections of the newer progression reports in docs/reviews/progressions/ for {subject}. The frame aligns
   up to the progression rows (AGENTS.md, "Layers align up"): where a row cannot be fitted honestly, write it in
   the frame's notes as "For the layer above" with the reason, and do not bend the row's meaning to fit.
8. {extra}

## The file
One page per course: `S:\CurioClass\docs\courses\<slug>\frame.md`, where <slug> is given below. Sections, in order:

1. `# Course frame: <title>`, then one line: course id, grade or grades, "draft frame", and that the scope and
   sequence sets the days later.
2. `## The course in brief`, bullets, each starting with its bold label:
   - **Units.** the number of units (a bare number first, then any words).
   - **Days.** the number of teaching days (a bare number first), then the split: days in units, and days for
     course-level checks and respond days. The yardstick: a full-year course has 160 teaching days (a school year of
     about 180, less testing and breaks), a half-year course 80. A course may set fewer when what it owns does not
     need them (likely in kindergarten to grade 2, where social studies shares the day): say so and give the time a
     week it assumes. Never more without a reason. The bullet also gives the minutes a lesson and the lessons a week
     ("One lesson of about 50 minutes a day, five a week, 32 weeks"), and says "Each unit's days include its
     end-of-unit assessment (and, in units over 25 days, its mid-unit assessments)". These are course days: the school
     calendar (docs/courses/CALENDAR.md) places them on school days and weeks.
   - **Standard.** how the course meets its standard (anchor, skills, check set, values rule).
   - **Base text.** the base text and its source map, or that the course has none and how sources are chosen.
   - Any other course-wide rule a unit writer must know (the inquiry arc, informed action, the reading level).
3. `## Seams`: two tables. "Picked up from <the course before>" (what it hands on, where this course picks it up)
   and "Handed on to <the course after>" (what this course hands on, what the next does with it). Take them from
   the progression's assumes and hands_on, not from memory. Kindergarten has no course before; the last course of
   the subject says where its threads end.
4. `## Models carried`: every model in the rows' model_in and model_out: where it comes from, the unit that
   introduces or first uses it, the units that use it again.
5. `## Units`: one table, columns exactly
   `| # | Unit and compelling question | Days | Skills | Owned standards | C3 | What students learn | Why this unit, here | Check set adds | Sensitive topics and teacher notes |`
   For ELA, replace C3 with Texts in this header; for science, head the C3 column Practices and crosscutting
   concepts.
   - **Skills:** the skill_id of every progression row the unit teaches, `; `-separated. Every row the course owns
     sits in exactly one unit. A unit that revisits an earlier row's skill names it in the text as review, never in
     this column.
   - **Owned standards:** the codes those rows own, as written in the rows.
   - **Why this unit, here:** why it is a unit and why it sits at this point (order of time, a skill or model it
     needs from an earlier unit, a seam).
   - **What students learn:** a lettered part of an owned standard (RL.4.1a, MA.WHII.T1.1a) is named by its code in
     the unit that teaches it, so the gate can see every part placed (standards in full).
   - Units in an order that uses a skill or model before it is taught fail the read.
6. `## Course-level checks`: one table, columns exactly
   `| Check | After unit | Check days | Respond days | What it checks |`, one row per check (mid-year, year-end), each
   with at least one respond day. A row with "review" in its Check cell holds review days (Check days counts them,
   Respond days is 0). In K to 8, place the checks on the target weeks of docs/courses/CALENDAR.md, so no week (K to 5)
   or day (6 to 8) holds two subjects' checks.
7. `## Cross-subject`: every row's cross_subject lean, grouped by the other subject and grade: what this course
   needs, and when in this course's year. Same-year leans form the availability calendar: which unit of this
   course uses it and the earliest unit of the other course that may teach it, so the other subject's frame can
   honour it. Where the other subject's frame is not written yet, record the need and do not guess its unit
   numbers. A citation of another frame's unit gives its course days as that frame states them
   ("math grade 4 unit 3 (days 30 to 47)"); the gate notes a citation more than 3 days off that unit's place in
   data/plans/calendar.csv.
8. `## For the lead`: anything that would change what a grade teaches beyond what the decisions settle, with your
   pick. Scope, money, people or audience questions go here, never decided by you.

## Lessons from the frame reads
These faults came back course after course in the expert and Codex reads of the 15 social studies frames
(docs/reviews/frame-*-fixes-2026-11-13.md). Write so none of them comes back. `scripts/frame.py` checks lessons 1, 2,
3, 4 (lettered parts, a note), 12 and 14, the one Course-level checks table, the Seams, Models carried and
Cross-subject ids, and outside-reader wording:
1. **A respond day after each course-level check,** counted in the course's days.
2. **Check-set cells start "Candidate: ...":** the unit plan settles them.
3. **The time a day is stated** (minutes per lesson, lessons a week), and why the day total fits it.
4. **Standards in full.** Every lettered part and every clarification a standard names is taught somewhere, and the
   unit that teaches it says so. A standard is never quietly narrowed to its headline.
5. **Each thread starts where it is first used.** A readiness check or retrieval task (lesson 16) on an earlier
   grade's skill sits in the first unit that needs it; a model is introduced before any unit uses it.
6. **"First" claims are checked against the grade before** ("the first full sourcing step", "introduces"). One
   thread keeps one wording across grades.
7. **Both ends of every handoff.** Where the frame needs a link the progression lacks, write it under "For the
   lead" with the row change; the fixer edits both rows.
8. **Same-year cross-subject leans carry an "if later" line:** what the unit does if the other subject has not
   taught it yet (for example, the unit teaches the percent it needs itself).
9. **Days by load.** Weigh each unit's rows and notes; the readers named units short for what they own.
10. **Questions answerable from the unit.** A unit's compelling or driving question can be answered from the
    evidence the unit itself studies.
11. **Picks named, not left open,** where the standard allows (a worked case, a country, a text, a phenomenon), and
    chosen so they do not repeat another grade's picks.
12. **Sensitivity.** A "Sensitivity reads" line in the brief: every unit gets the fresh sensitivity agent's read
    (docs/pipeline/briefs/sensitivity-read.md); units with cultural, Native, hard-history, health or disability
    content name the community and the sources the agent must study first. No outside human reader is planned
    (settled 2026-11-14, see DESK-ANSWERS); safety reads and answer-key reads are agent reads too.
13. **No math ahead of math.** A unit uses no number work the math progression has not taught by then (coin values,
    percent, negative numbers, scale).
14. **A paper path** beside any electronic tool, and no student account: a "Paper path." bullet in The course in brief.
15. **No status lines about other files.** Stale wording in shared docs goes under "For the lead" with the
    replacement text.
16. **Readiness or retrieval.** A row used the year before, or earlier the same year, opens as a retrieval task
    inside a day; every other earlier-grade row the unit assumes (last used two or more grades back) gets a readiness
    check, in the same words as sequence-write.md rule 2. It is given before the unit opens, so its results shape
    day 1: the last ten minutes of the previous unit's last day, or of the respond day or course-level check respond
    day between the two units, a few days ahead at most; unit 1's takes the last ten minutes of day 1, after the
    hook. Day 1 of any other unit stays clean for the hook and the compelling question (one timing in every course,
    settled 2026-11-14, see DESK-ANSWERS).

## Lessons from below the frame
Found 2026-11-16 in the core courses' scope and sequence reads, unit lens findings, data/plans/unit-rejections.csv
and the lead rulings (evidence and counts: docs/reviews/frame-unit-lessons-2026-11-16.md). A frame fault rarely shows in
the frame read: the scope writer guesses in days.csv, the unit fixer cannot change days.csv, and the fix lands on the
lead. Say these things in the frame so nobody below it has to guess:
17. **Day kinds defined.** A "Day kinds." bullet in The course in brief, using the definitions of docs/GLOSSARY.md
    (row "teaching day"; first teaching is Understanding, Fluency only practises, drafting and editing are
    Application). Say what Fluency looks like in this course, or that it has little or none.
18. **Readiness evidence, not verdicts.** Each assumed earlier-grade row gives the grade and course of its last use
    (with the core course's unit or days where its scope exists) and the treatment that follows from lesson 16's
    count. The scope gate's count governs, and the scope fix pass updates the frame. No "kept in use" or "maintained"
    without a day or unit behind it. A course open to more than one grade says which grade the count starts from and
    what changes for the other; a course with routes says which route the rows assume.
19. **Scored evidence placed.** Each unit names its end-of-unit evidence form: a sitting with unseen items, or a
    product whose draft day, written feedback and revision before the score are counted in the unit's days. No score
    from a day a topic is first taught. An end day holds at most one full performance; a unit owning many standards or
    a long product budgets more end days.
20. **Checks claim samples.** "What it checks" names the units sampled, the task forms and any recent unit record
    reused unscored, never "every code"; a check right after a unit's end draws that unit's items from earlier units.
21. **Inside the period.** The Days bullet says the minutes hold set-up, clean-up and collecting work; a lab or field
    unit names its clean-up time; readiness checks take ten minutes; a Shorter path fold-in never takes a feedback or
    revision day.
22. **Safety named.** The Safety read bullet names the guides by title with a free link (a state or professional
    laboratory, field work or field trip guide), never a student sign-off form. The last Units column gives each
    hands-on or field unit's hazards and controls in the words days.csv will copy; any teacher demonstration is one
    the safety read would pass.
23. **Facts sourced.** Anchors, cases, named figures and data sets carry a free source (an agency page, an archive,
    the study itself), an "as of" date where they can change, or the words "invented for practice". No constructed
    value is passed off as a measurement.
24. **Depth and devices.** "What students learn" names what is out (a proof method, a mechanism kept qualitative, a
    lettered part left to a later course). A "Devices." bullet gives devices per student (class set, pairs, one
    shared), which owned codes need technology, and how a paper-path student meets those parts in full.
25. **Tools, texts and costs per unit.** Each unit names its key tools by generic name with their job (the scope
    writes TOOL-ASKS.md from them) and what Curio Class must write itself (readings, cases, data cards, maps), so one
    writing step is planned. A course with supplies gives a provisional cost per unit for a class of 30 (consumables,
    reusable items counted once, printing), with any ceiling question under "For the lead".
26. **Literacy and other side standards.** Claimed in full only with the units that teach and check each lettered
    part; otherwise "practised, not owned".
27. **Textbook source maps.** Where the base is a textbook placed by section: a section is not a lesson (days are
    ours, adapted, credited once a day); check days are `ours`, never a kept section; goals are in our words; students
    read our adapted text, with a reading load a day at the course's level.
28. **One focus method (math).** The frame states how the course meets the subject bar's focus rows, what counts and
    whether a unit reports a share (high school math: RUBRIC-MATH-HS as settled in DESK-ANSWERS for L49).
29. **Owned, begun and revisited, one way.** Owned codes sit in Owned standards; a begun code is named in What
    students learn with its later owner; a revisit is named as review in the text; the course that finishes a code
    checks it.
30. **Sensitivity by unit.** Each flagged unit names the communities its days touch and their own sources (lesson 12),
    matched to what those days teach.
31. **Grade 12 calendar.** A course taught in grade 12 says whether its last weeks hold teaching, where its year-end
    check sits, and which days fold if seniors leave early.
32. **Lean on core courses only.** A cross-subject or same-subject lean names a core course; a course never assumes an
    optional course was taken (a lean on one is a bridge the unit teaches, or a "by course order" seam with its
    fallback).

## Rules
- The progression rows are the contract: place every owned row, change none. If a row is wrong, list it under "For
  the lead" with the fix; do not edit data/progressions/.
- Days fit what a unit owns: the read names a unit far over or under its share. Weigh the load notes in the rows,
  not equal shares per row.
- Sensitive content: name it in the unit's last column with a teacher note, following the lens and the values rule.
  No role play or simulation that puts a child in a victim's or perpetrator's place.
- No em dashes; "Curio Class" in full; no company names. Edit only your frame files. No git.
- Base texts: where the subject has one (IM for math, OpenSciEd for middle school science, EL Education for ELA K to
  5), the frame ends with a `## Source map` section: a table placing every base unit (and its lesson range) in one
  of the course's units, from the source store (S:\CurioClass-sources) and docs/sources/BASE-TEXTS.md; a base lesson
  left out is named with the reason. The day-level data/plans/<course>/source-map.csv comes with the scope and
  sequence (step 3), not now.
- Stale notes: a note that waits on other work starts `Pending(<file>, <file>#<text> or <plan node>):`; other
  work-status wording ("not yet placed", "to come") fails the gate. Run `python -X utf8 scripts/stale.py check`
  on your files before finishing.
- Run `python -X utf8 scripts/frame.py check <slug>` (the gate: sections, placement, owned standards, days, the
  lessons above; `python -X utf8 scripts/frame.py sync` writes data/plans/frames.csv, data/plans/calendar.csv and the
  table in docs/courses/CALENDAR.md) and fix every FAIL. Read its notes too: each names a lesson.
- Check your own work with a short script in the scratchpad before finishing: every owned skill_id placed exactly
  once, every code in Owned standards found in those rows, days in units plus check days equal the total.

Final message, short: per course the units and days, the check result, the "For the lead" items, what you were
unsure of.

## After-core courses (added 2026-11-25)
The after-core subjects (arts, health, physical education, computer science, career education, SEL, ELD, library)
use this brief with these changes. Their own pages outrank the core lessons above where they differ.

- **Read first, in place of items 2, 6 and 7:** the subject's docs/courses/<subject>/STANDARD.md and APPROACH.md in
  full, docs/agents/lenses/<subject>.md, the subject's row in docs/ADOPTION-BAR-SUBJECTS.md ("Before a scope and
  sequence in this subject") and its bar part, every DESK-ANSWERS.md entry that names the subject, and the
  subject's stage 1 and progression reviews (docs/reviews/prework-<subject>-*, progression-<subject>-*). The core
  frames the course leans on are read at their Units tables only (docs/courses/<core course>/frame.md).
- **The rows:** the course's `rows` cell in data/plans/course-list.csv selects them (`file:` the progression file,
  `grade:` the grades, `strand:` the strand, `|` between values). `python -X utf8 scripts/frame.py check <slug>`
  checks every one is placed once.
- **Arts and Music** (Lemay, 2026-12-29): one frame for each course in docs/courses/arts/COURSES.md, never a band frame. The
  "Band courses" bullet and the bridge units below do not apply. Read docs/courses/arts/PROGRAM.md, STANDARD.md,
  APPROACH.md, FRAME-SHAPE.md and the course's block in COURSES.md first. FRAME-SHAPE.md holds the section order,
  the length and the parser words, and it wins over this part. Do not open an old arts frame.
  - **Rows:** the course's `rows` cell reads `placed:<course id>`. Its steps are its rows in
    data/progressions/arts-courses.csv, with their role (lead, check, opening). Place each step in one unit, the unit that
    first teaches it. Where a later unit uses it again, say so in that unit's text. A safe-start step that every unit of an
    optional set checks sits in the first unit of its art and is named in each of the others.
  - **Size and order:** units and lessons follow the block's lead, check and opening steps and the unit layouts in
    APPROACH.md, "The shape of a unit". If they do not fit, a lead becomes a check in the order the block's Fit line gives.
  - **Owned standards:** only the ids the placed steps own (`CODE`, never `~CODE`). A unit that owns none says `None`. An
    optional set owns none.
  - **The course in brief** also has these bullets: the page test level and its limits, word for word; what is left out; the
    free path, or that there is none; the item that marks each artistic process; the ids checked (planned), taught in part
    and not taught; the short plan (short year, weekly studio or lowest lesson count) with the units left out and the ids
    that change state; one child at home; and who may enter.
  - **Course-level checks:** the number and lessons in STANDARD.md, section 3.4, inside the course's total. An optional set has
    none. In its Course-level checks section write "None: each unit ends in its own check."
  - **Optional sets:** every unit is whole on its own, with its safe start, easier and harder way in, and whose time it
    suits. Say "optional" in the first line.
- **Band courses** (one course for several grade years, such as health or SEL): one frame file for the
  band. The Units table gains a `Year` column right after `#` (`K`, `1`, `2` and so on), units are
  numbered through the band (unit 1 of year 2 follows the last unit of year 1), and each year is whole on its own:
  its own units, its own end-of-unit assessments and its own mid-year and year-end course-level checks. The
  **Days.** bullet gives the band's total first, then the days a year ("192: 64 a year for three years").
  `frame.py` spreads the band's days over that many school years and notes the unit days by year. A subject page
  that says "one frame per grade year" is met by this shape: each year's part of the file is that year's frame, and
  the scope and sequence later writes one year at a time.
- **Doses:** use the minutes, sessions a week and days a year the subject's STANDARD.md and APPROACH.md settle; never
  the core 160-day yardstick unless the subject sets it. A smaller course means fewer minutes a week, never fewer
  units (Cory 2026-11-15).
- **Course-level checks:** grades K to 8 after-core checks do not take the core subjects' target weeks; place them
  so they do not fall in a week (K to 5) where docs/courses/CALENDAR.md shows a core check for that grade, and say
  which weeks.
- **The seventh Units column** (lead 2026-11-25, from the pilot fix passes): arts heads it "Processes, anchors and
  works", physical education "Cues and settings", health "Skill steps", SEL "Core link and routines", computer
  science "Practices and concept areas", career education "Practices", ELD "Host unit and key language uses", library
  "Inquiry phases".
- **Owned standards cell:** a unit that owns no code (a carry-only or removable sensitive unit) says `None`; the
  check reads `None` and an empty cell alike. A bridge or review unit that owns no row leaves Skills empty and says
  `None` in Owned standards (lead 2026-11-26).
- **A course-level check right after a unit** is that unit's end-of-unit assessment when it covers the unit, as in
  the core frames; say so in the unit's row and the check's "What it checks" cell. Units not followed by a check end
  in their own end-of-unit assessment.
- **Grades 6 to 12:** the year-end check may sit in week 32, the finals week (CALENDAR.md stagger rules 3 and 4).
- **After-core stagger:** each after-core course counts on its own in `frame.py calendar` (in grades 6 to 8 the arts
  studios count as one, since a student takes one at a time). Writers keep checks off core check weeks; the lead runs one calendar pass across
  the after-core frames for clashes among them.
- **Gates the subject sets:** a subject page that holds building until a condition is met (ELD: C11 proven in the
  core courses) still gets its frame now (Cory 2026-11-25: "please see if you can get them all completed"); the
  frame says in **For the lead** which later stage the condition holds.
