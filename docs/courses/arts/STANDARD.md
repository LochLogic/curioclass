# Arts: the standard, made usable

Status: the owner's settled rule (Lemay, 2026-12-29). It replaces the rules written for the old band courses. The
program is docs/courses/arts/PROGRAM.md, and each course's scope is in docs/courses/arts/COURSES.md. How an arts unit,
section and day are taught is docs/courses/arts/APPROACH.md. The bar is the arts part of
docs/ADOPTION-BAR-SUBJECTS.md. The lens is docs/agents/lenses/arts.md.

- **The courses.** The arts have the 51 courses named in PROGRAM.md, section 1, whose ids match the rows of
  data/plans/course-list.csv with subject `arts`. An id on neither list is not an arts course.
- **Old work is scrap** (Lemay, 2026-12-29). The 20 band courses are kept on the git branch
  `archive/arts-20-courses-2026-12-29`. Outline a new piece from the new scope first; only then may a writer look
  there. Anything reused is new text in its new course and gets a complete new read. No old read, sign-off, score or
  count holds.

| Question | Section |
|---|---|
| Which standard and edition | 1 |
| What may be reused from it | 2 |
| What a course may claim: checked, part, not taught | 3.1 |
| High school courses and the three high school levels | 3.2 |
| High school music and the strands we do not load | 3.3 |
| Lessons, short plans, course checks, time gaps, cost and the ordinary room | 3.4 |
| Mixed classes, studio order and one-room schools | 3.5 |
| Watching the national revision | 4 |
| What is left out, and what a school may leave out | 5 |
| Leans on the core subjects | 6 |

## 1. The standard

- National Core Arts Standards, 2014 (National Coalition for Core Arts Standards), the performance standards.
- Loaded in data/standards/ncas-performance-standards.txt as ids only, no wording, from the coalition's "at a glance"
  handouts (2021-11; fetched 2026-10-27, the high school music handout 2026-11-21). An id is one lettered statement.
  Format `DIS:<process><anchor>.<standard>.<grade><letter>`, for example `DA:Cr1.1.2a`. High school levels are `.Ia`,
  `.IIa`, `.IIIa` (media arts cells with one statement carry no letter, as `MA:Re9.1.I`). Our ids are tidied: the visual
  art handout prints `VA:Re.7.1`, and the media arts handout prints `MA:Re9.1.HS.I` and, by a misprint, `MA:Cn110.1`.
- Media arts connecting ids follow the coalition's corrected handout ("Media Arts at a Glance - new copyright info",
  opened 2026-12-30). The one-line reminders in ncas-performance-standards-words.txt are an index. Before a step claims an
  id in full, read the whole statement at its source.
- Eleven anchor standards in four artistic processes: creating (Cr1 to Cr3), performing, presenting or producing
  (Pr4 to Pr6), responding (Re7 to Re9), connecting (Cn10, Cn11). The bar asks for all four processes in every
  course (criterion 1).
- scripts/standards.py checks that an id exists. It cannot see whether a lesson teaches the id. A reader checks that.
- Music is loaded for general music to grade 8 and for the high school composition and theory strand (section 3.3).

## 2. Reuse terms (read at source, 2026-11-16)

Read on the coalition's own copyright guidelines (nationalartsstandards.org, "NCAS Copyright Guidelines", the
2025 posting of a document dated 2016). Research notes, not legal advice.

- The notice: the standards are copyright 2014 by the coalition, rights administered by Young Audiences, Inc., all
  rights reserved.
- Free and unlimited use covers only the eleven anchor standards and the blank framework matrix.
- Everything else (the performance standards, enduring understandings, essential questions, model cornerstone
  assessments, glossary) needs permission to reproduce, with set exceptions: teachers may copy the standards as
  shown on the site for their own teaching, and anyone may quote up to 250 words with the citation.
- Paraphrase is allowed in general, with the citation.
- What Curio Class does: the file and every plan carry ids and our own words only. No performance standard,
  enduring understanding or essential question is copied into a page, a day or a tool. Our own essential
  questions are written fresh. A page that names the standards gives the citation line in the notice's form.
- The model cornerstone assessments are not adapted. Our end-of-unit assessments are our own.
- A plan names a performance standard by id and states its action in one line of our own words. It never quotes
  the performance standards. The eleven anchors may be quoted in their real wording. Decided (owner, 2026-11-20):
  a one-line words file for the taught ids (id, tab, at most 14 words of what the student does, never a
  re-sentence of the standards' phrasing), written by one agent and read by a second, in the public repository
  (data/standards/ncas-performance-standards-words.txt): a plan cites the id and uses the file's line for the action.

## 3. What a course may claim

### 3.1 Three states, nothing silent (Lemay, 2026-12-29)

No arts course covers every national standard for its grade, and none says it does. Every id of a taught grade is in
exactly one of three states:

| State | What it means | Where it is written |
|---|---|---|
| **Checked** | A step taught in the course covers every part of the id, and a named check item shows every part | `CODE` in the `standard` cell of the step's row in data/progressions/arts.csv |
| **Part** | Taught, but not all of it, or not checked. Never claimed | `~CODE` in that cell. It needs no later owner |
| **Not taught** | No lesson teaches it | A row in data/progressions/arts-excluded.csv with a plain reason |

- **Which grade.** K to grade 5: the course's own grade. Studios 1, 2 and 3: the grade 6, 7 and 8 ids, whatever grade
  the student is in. High school first courses: Level I. Second courses: Level II. The optional sets: the grade 2 ids
  for K to 2 and the grade 5 ids for 3 to 5, as part only; no other K to 5 drama or dance grade, and no
  media arts grade below 3, is a taught grade. Pre-kindergarten ids and Level III ids are not
  taught in any course (sections 3.2 and 5). This rule covers them, so they need no row in arts-excluded.csv.
- **Which art.** Music courses hold music ids; visual art, visual art ids; and so on. Visual Art grades 3, 4 and 5
  also hold the media arts ids their one media unit teaches.
- **One owner.** At most one step owns an id in a grade, and at most one at each high school level. A step may sit in
  several courses (data/progressions/arts-courses.csv). A course checks an id only when it places the step that owns it.
- **Only steps that are taught.** A course claims from its lead, check and opening steps. A step that rides along is
  never claimed (PROGRAM.md, section 2).
- **A claim needs all three:** words in the step or the unit that teach the id; one named item in the unit's assessment
  (unit plan field 5) that shows every required part and can be marked; and, for a responding or connecting id, the work met and the step taught,
  both named. An id hung on a making unit that does not teach it is a false claim. When unsure, write `~`.
- **How many.** A unit claims at most 3 ids in up to 4 lessons, 5 in 5 to 12 lessons, and 8 in more than 12.
- **Planned, then final.** A claim is planned until the unit plan is written and a reader who did not write it passes
  it against the official wording, read on the coalition's own page. If the reader fails it, shrink the claim to part.
  Never weaken the item to save the claim.
- **No counts.** No page prints a number or a share of standards, for a course, a short plan, a pair of courses or the
  program. Scripts may print counts for our own checking.
- **What each frame and scope lists, by id:** checked (planned or final); part; and not taught, with the reason. A high
  school course lists only the ids of its own art and level, and for each one it does not teach says either which
  course checks it or why none does.
- **What a course page says:** "Each course page shows which national standards it teaches and checks, and which it
  does not. No course here covers every standard for its grade." The page never says that a course has full coverage,
  earns credit, raises test scores or replaces an arts teacher.

**All four processes, every course.** Each course marks at least one thing in each process: creating; performing,
presenting or producing; responding; connecting. So does the short year in music and in art. The frame names the item
for each process. A process may be marked where no id is claimed, and the frame then says so. An optional drama and
dance set meets this across its eight units; one unit alone does not have to. The Portfolio Year meets it through each
student's plan.

### 3.2 High school courses and levels

The national levels say what a student has done, not a grade. The national music association's descriptors, in our words
(read 2026-11-16): Proficient (I) is what most students reach in about 120 hours of high school study after good earlier
teaching; Accomplished (II) takes a further sequence of courses; Advanced (III) goes well past that. Our first courses
are 60 hours and take beginners. So:

- **A first course** (80 lessons) is open to a beginner and assumes nothing. It gives every entry step it relies on real
  opening lessons, counted. It may claim the Level I ids it fully teaches and checks. It never says that a student who
  finishes is Proficient.
- **A second course** starts where the first courses end. Its opening teaches, in counted lessons, the entry steps a
  student may lack. It may claim a Level II id only from a student's own work, assessed in that course.
- **The Portfolio Year** claims no id. Each student's written plan names the second-level steps and any Level II or III
  ids aimed at. An id is recorded for that student only, and only when the student's assessed work shows every part.
- **Entry.** The scope block of each course names who may enter (COURSES.md, "Assumes"). No entry depends on a talent
  test or on owning an instrument at home.
- **Names.** Write the course name and "first course" or "second course". Never write "Level 1 to 4", and never tie a
  course to one grade. In arts.csv the `grade` cell holds 9 for first courses and 10 for second courses. That is a data
  key, not a student's grade.
- **Credit.** Say "Planned as 60 hours, a half credit in many places; check yours." Choreography (30 hours), Sing
  Together (15 hours) and any course cut short are never called a half credit.

### 3.3 High school music

- Play an Instrument, Songwriting, Music Production, How Music Works, Music 2 and Sing Together draw only on the
  composition and theory strand, whose ids carry the letter `C` before the level (`MU:Cr1.1.C.Ia`; the connecting ids
  keep the anchor `.0`, as `MU:Cn10.0.C.Ia`).
- The ensemble, harmonizing instrument and music technology strands are not loaded and nothing in them is claimed.
  The course pages of the six courses say so. A strand is claimed only after it is loaded, the course is finished and a
  music-trained reader has read it. Loading them is an open decision (PROGRAM.md, section 8).
- **What a course needs is said before a school chooses it.** Play an Instrument needs one instrument for each student,
  or one between two at the least. Music Production needs a device, software and headphones. Neither has a free path
  without them, and each says so in the first lines of its frame and course page. How Music Works needs no instrument
  of the student's own. Songwriting and Music 2 count a software or recorded version in full.
- The companion strand for band, orchestra and choir students is about 24 cards a year beside a director. It is not a
  course, has no lessons and claims nothing.

### 3.4 Lessons, short plans, time and the ordinary room

**Lessons.** A lesson is one course day. Set-up and clean-up are inside it, and every section plan states their minutes.

| Courses | Lessons | Minutes | How they meet on our calendar | Other ways |
|---|---|---|---|---|
| Music and Visual Art, K to 5, each | 32 | 40 | One a week, 32 weeks | K to 2 music is written in two 20-minute halves, for one day or two |
| Optional Drama and Dance sets, each | 48: eight units of six | 40 | Not placed in a year | One a week for six weeks, or daily for six days |
| Studios, grades 6 to 8 | 40 | 45 | Five a week, 8 weeks | Every other day for a semester, or once a week for a year on the short plan |
| High school first and second courses | 80 | 45 | Five a week, 16 weeks | 60-minute periods: one lesson and 15 minutes of making. 90-minute periods: two lessons |
| Choreography | 40 | 45 | Five a week, 8 weeks | |
| Sing Together | 20 | 45 | Once a week, 20 weeks | Daily for four weeks |
| Portfolio Year | 48 written | 45 | Two a week, 24 weeks | The student makes work between them |

No course needs a daily arts period through grade 8 (bar criterion 9).

**Course checks, inside the lessons above** (sizes ours, untested). Units and course-level checks add up to the course's
total. Nothing is added on top.

| Course | Course-level checks | Lessons |
|---|---|---|
| K to 5, each course | One at the end of the year | 1 check, 1 respond |
| Studio | One at the end | 1 check, 1 respond |
| High school, 80 lessons | One near the middle and one at the end | The "showing and second tries" lessons in the course's scope block: 1 check and 1 respond at the middle, the rest at the end with at least 1 respond |
| Choreography; Sing Together | One at the end | The same lessons in their scope blocks (3; 2), at least 1 of them respond |
| Portfolio Year | One near the middle and one at the end | 1 check and 1 respond each |
| Optional sets | None. Each unit ends in its own check | |

A course-level check samples steps from several units: a making or performing item and a response to a work students
have not studied. Each student also compares an early kept piece with a late one against the same look-for.

**Short plans.** A short plan teaches fewer whole units, in an order the frame gives. It never squeezes every unit. When a
unit is left out, its lead becomes a check inside another unit's making, as one item with its own look-for. Practice
lessons may be joined in a kept unit. The critique, the showing and the second try may not.

- **K to 5 short year: 24 lessons** each of music and art. The course's "Short year" line in COURSES.md names the leads
  that become checks. No step drops to nothing, and every kept step keeps the step it rests on.
- **A studio once a week:** the frame's order comes down to 32 lessons, and says which units a class with 36 adds back.
- **A high school course cut short:** the frame states its lowest number of lessons. Below 80 it is not a half credit.
- **Each short plan lists** the units left out, the leads that become checks, and the ids that move from checked to part
  or to not taught. An id stays checked only if its item still shows every part.
- **Never cut in any plan:** in each unit taught, the look or listen at a strong work with the first step; one making or
  rehearsal lesson with a critique; the showing (the check); and the respond time with its second try. The course's
  final check and its respond lesson also stay.

**National time figures.** Each course page names its art's figure and our gap, so a school can add time. A figure not
read at source stays off the page. Each was read 2026-11-21 to 2026-11-26 in the association's own standards or
checklist. Gaps are figured on 32 weeks.

| Art and grades | The association's figure | Ours | Gap to state |
|---|---|---|---|
| Music, K to 5 | At least 90 minutes a week, general music, basic level (music educators' association, 2020) | 40 minutes a week | 50 minutes a week short; in the short year, 16 hours against 48 |
| Music, 6 to 8 | The same | 30 hours a studio | 18 hours short of 48 in a year with one studio; once a week, 45 minutes a week short |
| Visual art, K to 5 | At least 50 minutes a week through the year, taught by a certified art teacher (visual arts educators' association, 2025) | 40 minutes a week, media unit included, any adult | 10 minutes a week short; in the short year, 16 hours against about 27 |
| Visual art, 6 to 8 | No figure in minutes | 30 hours a studio | None to state |
| Dance, K to 5 | K to 2: at least 60 minutes a week, 90 at the quality level. 3 to 5: at least 90 (dance educators' association, 2017) | Optional units of 4 hours | Say it plainly: we offer no weekly dance course in K to 5. All four dance units of a set are 16 hours, once in three years |
| Dance, 6 to 8 | At least 90 minutes a week | 30 hours a studio | 18 hours short of 48 in a year with one studio; once a week, 45 minutes a week short |
| Dance, high school | Proficient and Accomplished: 60 to 90 minutes, at least three times a week. Advanced: a 90-minute class | 225 minutes a week while the course meets | Weekly minutes are inside 180 to 270, in shorter periods, for 16 weeks (Choreography, 8) |
| Theater, K to 5 | No figure found | Optional units of 4 hours | None to state |
| Theater, 6 to 8 | At least 45 minutes in the school day for at least one semester a year (theater educators' association, 2016) | 30 hours a studio | 30 hours short, reading the figure as daily for 80 days. That reading is ours, and is labeled so |
| Media arts, K to 8 | No separate figure | One unit a year in Visual Art 3 to 5; 30 hours a studio | None to state |
| Music and visual art, high school | The same schedule as other academic subjects; no figure in minutes | 60 hours a course | None to state |
| Theater and media arts, high school | Not read yet | 60 hours a course | None until read |

**Cost and the free path.** Every supply and instrument has a free or found option wherever a real one exists, and the
unit names it. Where none exists, the frame, the course page and the family note say so before anyone chooses the
course. A cost is never first met inside a lesson.

| Where | What is said first |
|---|---|
| Music, every grade | It needs its recordings, or a person who knows the songs. A room that never has pitch (no recording, singer or pitched instrument) does not teach the melody units, and their steps and ids are not claimed. Rhythm alone is never offered in place of the course |
| Music grade 3 | Bars, a keyboard, or sung and signed notes with a paper keyboard |
| Music grades 4 and 5 | One instrument for each child, ukulele by default; one between two at the least. With none, singing, rhythm and composing stand, and playing and chord steps are not claimed |
| Music Studios | An instrument for each student, or one between two. No fallback for a whole class. One student without one can still join, and each frame names the steps that student cannot earn |
| Play an Instrument | An instrument for each student, or one between two. No fallback |
| Music Production | Device, software, headphones. No fallback |
| Media units and media courses | A camera or device for each group. The frame says which steps its paper path reaches and which it does not |

**No sound that day,** in this order: a download made ahead and played from any phone; a person in the room who knows
the song; a rhythm lesson from the unit's printed cards, for that day only.

**The ordinary room (bar criterion 14).** A class of about thirty needs tables or a clear floor, paper, pencils and found
material, and what the table above names. A tool day has a printed version that does the same job. The teacher needs no
training in the art: each teacher page says what to say, what to play or show, and what to look and listen for, in plain
words. The page test (PROGRAM.md, section 4) decides what we do not ask of that teacher, and the course page says so.
**One child at home** is the second room: each step that needs a group follows its `one_child` cell, or is not claimed.

### 3.5 Mixed classes, studio order and one-room schools

- **K to 5.** Each course has one grade. A class of two or three grades follows the two-year cycle in COURSES.md,
  "One-room school": some strands every year at each child's own step, the others in turn for the whole room.
- **Studios outside music.** Studio 1 is the way in and assumes nothing. Studios 2 and 3 come in either order and rest
  only on Studio 1. Each opens with a counted unit that re-teaches the Studio 1 steps its leads rest on, safety step
  first. Neither may use a step taught only in the other.
- **Music studios** run in order. In a mixed room one piece is written at three part levels.
- **High school.** A first course takes any grade from 9 to 12 in one room. A returning student does the harder task.
- **What a student's record shows:** the steps, and the ids of the courses' own grade or level that the student was
  checked on. It never shows a grade's whole list, and never a step whose base was not checked for that student. A
  grade 8 student in Studio 1 is credited with Studio 1's grade 6 ids. A child in a cycled strand is credited with the
  step they showed, which may be a grade behind.

## 4. Watching the national revision

The coalition announced a review in February 2025. Its March 2026 update (read 2026-11-16) reports a field survey
with 3,490 replies, a wish for refinement rather than a rewrite, and five aims: arts learning for all, more
concise wording, student voice and choice, technology and artificial intelligence, and readiness for life after
school. No draft date is given.

- Look twice a year, in the first week of May and the first week of November: the coalition's site (the review
  resources page and news) and its contact address for updates.
- Record each look here in one line: date, what changed, and whether any loaded id or this rule is affected.
- If revised standards are published: do not reload until the reuse terms are read again and the owner says so. Units
  already planned keep their 2014 ids, named as 2014.

| Date | What was seen | Effect |
|---|---|---|
| 2026-11-16 | March 2026 update: refinement, five aims, no draft or date | None |

## 5. Left out, and why

- **What our pages cannot teach well or safely** is listed in PROGRAM.md, section 5, and each art's page says it in plain
  words: choir, band and orchestra as courses; dance technique; every kind of shared weight; stage fights; rigging and
  wall power; kilns, blades and oils; musical theater; fluent staff reading.
- **Ids not taught** each have a reason in data/progressions/arts-excluded.csv (section 3.1). A reason is one of: no
  lesson time in this course; cannot be checked from a page; unsafe without a trained adult; belongs to something we
  leave out; needs years of study. "Hard" is not a reason.
- **Strands not loaded:** high school ensembles, harmonizing instruments and music technology (section 3.3).
- **Pre-kindergarten ids:** we have no pre-kindergarten courses.
- **The coalition's protected text:** enduring understandings, essential questions, model cornerstone assessments and the
  glossary (section 2). We write our own.
- **State arts standards:** we follow one national set, and the course page says so. A state's placement may differ.
- **What a school may leave out** (owner, 2026-11-20). A school or family may leave out a unit or a work for its
  community's reasons, for example one that uses dance, masks or play-acting, or that studies a sacred or ceremonial
  tradition. The course page says so and names those units. Swapping one work for another keeps the ids met. When a
  unit is left out, the course page and the family note name the ids not claimed. If a later unit rests on a step in
  the unit left out, the frame names the lesson that replaces it.
- **Drama and dance in K to 5 are optional** (Lemay, 2026-12-29). A school that uses none has the full program. Nothing
  later rests on them.

## 6. Leans on the core progressions

An arts unit may lean on a core skill and never reteaches it. The list below says where to look. It is not a list of
leans in use. When a step rests on a core skill, its row in data/progressions/arts.csv names the row or code in the
`cross_subject` column, which scripts/progression.py checks. When only one unit uses it, the unit plan names it. A lean is to the same grade or
an earlier one. If the class has not met the skill yet, the unit says what it does instead.

- **Music and math.** Beat and note values lean on fractions (math 3.NF.A.1, 4.NF.A.1, 5.NF.A.1). Before those weeks a
  music unit uses beat counts only.
- **Visual art and math.** Shape, symmetry, scale and proportion lean on geometry and ratio (math 4.G.A.3, 7.G.A.1).
- **Theater and ELA.** Script and character lean on the reading literature standards (RL.K.3 to RL.7.3), and performing
  on speaking and listening (SL.K.6 to SL.8.4). Drama claims no reading standard, even in reading time. Responding in
  every art uses ELA's class talk and claim-and-evidence writing (SL.3.1, SL.6.1, W.5.1 to W.11-12.1).
- **Dance and physical education.** Dance in arts is making, performing, responding to and connecting dance. Physical
  education teaches the motor skill (SHAPE.S1), fitness and teamwork. Neither teaches the other's part. A PE teacher
  who hosts an optional dance unit teaches the dance steps in it. Units that sit side by side name each other.
- **Media arts and computer science.** A media unit teaches the one idea of privacy or copyright it needs and names the
  computer science unit that goes deeper (computer-science:g8-attribution). It does not wait for it.
- **All arts and social studies.** Works are taught with their time and place (bar criterion 7). In K to 5 the arts
  lesson gives the time and place itself. From grade 6 it uses social studies' sourcing habits (social-studies:ss6-paleolithic-neolithic, ss6-silk-roads-exchange).
