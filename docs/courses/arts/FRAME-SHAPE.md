# Arts frames: the shape

Every arts frame says these things in this order, in 1,800 to 3,200 words. Anything true of every arts course lives in `docs/courses/arts/PROGRAM.md`, `STANDARD.md`, `APPROACH.md` or `COURSES.md` and is linked, not repeated. No history, no defense of decisions, no count of standards. Ids are the repo skill ids, never plan ids.

## Sections and parser words (exact)

1. `# Course frame: <title>`, then one line: course id, grades, "Draft frame", the scope and sequence sets the days later. An optional set says "optional" here.
2. `## The course in brief`: bullets, bold label first, in this order.
   - **The promise.** "Written so a teacher or parent with no arts training can teach it." What a student makes and can do. The page test level and its limits, word for word from the course's block in COURSES.md. What is left out. Who may enter.
   - **Units.** A bare number, then the order in a sentence.
   - **Days.** A bare number, the split (lessons in units, check, respond), then "N lessons a week, M minutes each", and the minutes on each kind of day (routine, set-up, clean-up, what is left).
   - **Short plan.** Named for the course: **Short year** (K to 5), **Once a week** (studios), **Routes** and **Cut short** (high school). It names the units left out, the leads that become checks and where they move, and the ids that change state. It never squeezes every unit. Not used by optional sets or Sing Together.
   - **Standard.** One line. **Standards list.** `IDLIST` (a script fills ids checked, in part and not taught).
   - **Four processes.** The item that marks each (creating; performing, presenting or producing; responding; connecting), with its unit number.
   - **Unit rhythm and day kinds.** The six things below, and any layout the course changes, with the reason.
   - **Works and rights.** How many, the range of years and places. Then **Cost and the free path**, or that there is none, said before anyone chooses the course. **Paper path and devices** (keep the words "paper path").
   - `**Safety read.**` and `**Sensitivity reads.**`, two bullets.
   - **One child at home.** **A student who joins late.**
3. `## Seams`: "Picked up from" and "Handed on to" tables, from the rows' `assumes` and `hands_on`.
4. `## Models carried`: the routines that return in every lesson (APPROACH, "What returns in every lesson").
5. `## Units`: `| # | Unit and compelling question | Days | Skills | Owned standards | Processes, anchors and works | What students learn | Why this unit, here | Check set adds | Sensitive topics and teacher notes |`
   - Owned standards holds the token `IDS(<skill_id>; <skill_id>)` for the unit's steps; a script fills it, or writes `None`. Never `Pending(...)`.
   - Check set cells start "Candidate:".
6. `## Course-level checks`: `| Check | After unit | Check days | Respond days | What it checks |`
7. `## Cross-subject`, then `## For the lead` (only picks the lead must make; nothing a unit plan "should add").

## Every unit

- **A question or project** a student would care about, and a reason to be where it is: the step it rests on came first.
- **Steps.** One or two leads and its checks. Each step sits in one unit, the one that first teaches it; a later use is named as review. A unit may gather the year's work around one check, if it names the lead it reviews.
- **Six things, in this order:** a strong work and the first step; practice; making; critique and revision; the showing, which is the check; a respond lesson with the second try. Lessons follow the 4, 6, 8 and 10 lesson layouts in APPROACH, "The shape of a unit". Work made one day is scored on a later day. In K to 2, one project of up to four lessons, after practice pieces.
- **What students learn** is written lesson by lesson, ends with "Harder way in:" (a harder task on the same step) and "Out:", and gives the easier way in where the step's row does not.
- **Works.** Each named with maker, place, date, holder and rights before the frame passes; "to check on the holder's page" where a page would not open. Two or more in a unit of 8 lessons or more. In each course: a living maker, a woman, more than one region, and no maker twice.
- **Checks are samples that fit the lesson.** Name the units tested, walk the minutes, say how every student is heard, and test nothing the short plan cut.
- **Last column:** one line of safety or sensitivity where it matters. Common problems, other ways and newcomer moves stay in the step rows.

## What changes by shape

| Shape | Lessons | Units and checks | Says, beyond the list above |
|---|---|---|---|
| **Music, K to 5** | 32, one a week, 40 minutes | 4 to 6 units; one course check at the end (1 check, 1 respond) | Songs return all year, so a unit has a set of songs, not a project. The showing is "sing or play it for each other"; kindergarten has no audience. A live performance is scored as given, after a rehearsal with a note; pitch is never graded. K to 2 in two 20-minute halves, each whole. Recordings by song, version and length, each with its rights label, and the no-sound plan. Grades 3 to 5: the instrument, and what is not claimed without it |
| **Visual Art, K to 5** | The same | The same | Wet days and dry days timed apart; clay tested and fixed in the lesson it is made. Grades 3 to 5: one media unit, which holds the media arts ids, with its device and what the paper path does not reach |
| **Optional set** | 48: eight units of 6, any one, in any order | 4 drama, 4 dance. No course check: write "None: each unit ends in its own check." Seams: "None in or out" | Leads with whose time it suits. Lesson 1 of every unit holds the look, the first step and the safe start; the safe-start step sits in the first unit of its art and is named in the rest. Floor, footwear and the page limit. Owns no ids |
| **Music Studio** | 40, five a week, 45 minutes | 4 or 5 units; one check at the end. Studios run in order: 2 needs 1, 3 needs 2 | One piece at three part levels; an instrument each, no free path; how two share; changing voices |
| **Other Studio** | The same | Studio 1 assumes nothing. Studios 2 and 3 come in either order and open with a counted unit, safety step first; neither uses a step of the other | From grade 5; new here in grade 7 or 8; theater and dance assume nothing below |
| **80-lesson course** | 80, five a week, 45 minutes | Counted opening units, then the leads; checks near the middle (1, 1) and at the end, together the block's "showing and second tries" lessons | Routes only if the block has an "If you have had another course" line, and what the returning student does in the same room. The lowest lesson count, and what its end check tests. Dance: warm-up and cool-down minutes, the body rules, a recording for each set phrase |
| **Choreography** | 40 | The block's 3, 4, 30, 3 split; one check at the end | Safety reset first; whose leave a dancer's image needs |
| **Sing Together** | 20, one a week | One check at the end (2 lessons, 1 respond) | Says first what it is not: not a choir, no blend or tuning judged. Claims little |
| **Portfolio Year** | 48 written, two a week | No steps: units are phases (plan, make, middle check, make, choose, show). Skills blank, `IDS()` empty. Checks at the middle and end, 1 and 1 each, leaving 44 | The entry look, the written plan, one outside person for four to seven students, work made between lessons with its hours and an open room, and limits taken from the second course in the student's art |

## Before a frame is called written

Taught by the first 51 frames and their readers:

- **Count the lessons, then walk the minutes** of the tightest one with 28 students, and one more round for thirty: wet paint, clay, turns at one camera, spoken answers, showings, changeovers.
- **No one is marked before the lesson that teaches the item**, and every part of the step's `can_do`, its last sentence included, has a lesson and a look-for.
- **The adult can watch everyone.** Groups are 7 or 4 in a class of 28, in sight, and not all sounding or filming at once.
- **Every new clip, picture, song or scene in a check is on a materials or recording list.**
- **A newcomer in a second or third Studio** is taught the first moves (holding, tuning, safe use) and has items of their own.
- **Lesson 1 of anything with moving bodies** has the floor, own space, the stop signal and the right to say no.
- **A short plan moves a step and says what is lost.** It never leaves a course without one of the four processes marked.
- **The final check sets an early piece beside a late one.**
- **A course that follows another does not reuse its main works**, unless the frame says the second look is on purpose.
- **Describe a work only from its holder's page**, and check that a living maker is living. If the page refuses, write "to check on the holder's page".
- **Songs:** name the people and place; the song, the arrangement and the recording each have their own rights. Three versions are voice alone, voice with backing, and backing alone. Read every verse, including the ones left out, and say in a clause why.
- **Say what is needed, not what is missing.** A child's recording needs the family's yes.

## Words

Lesson, unit, section, scope and sequence, exit ticket, showing, second try, look-fors. "Curio Class" in full. No em dashes. First course or second course, never a level number or a grade. "Optional" on every drama and dance page in K to 5.
