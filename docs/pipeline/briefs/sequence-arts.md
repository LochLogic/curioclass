# Add-on: scopes and sequences for the arts, kindergarten to grade 5

Read docs/pipeline/briefs/sequence-write.md first. This page wins where the two differ. The arts have no base text, so rule 8 (source map) does not apply, and the ELA, math and science notes do not apply.

## Read
AGENTS.md; docs/GLOSSARY.md (unit, teaching day, readiness check); the course's frame, all of it; its block in docs/courses/arts/COURSES.md; docs/courses/arts/APPROACH.md, all; STANDARD.md sections 3 and 4; docs/agents/lenses/arts.md; the course's rows in data/progressions/arts.csv (data/progressions/arts-courses.csv names them) and the rows they assume. Old arts courses are retired: do not open them, and do not look in the archive tag.

## What a scope adds to a frame
The frame already gives each unit's lessons in order. The scope sets every lesson as one row, proves the order, and proves one adult can teach and check it. Do not retell the frame.

- **days.csv** has only the ten columns through `note` plus `retrieves` if used (order: day,stretch,unit,kind,goal,skills,codes,assess,school_day,note,retrieves). No tools, supplies or safety columns: name a new material, a drying day or a hazard in the note.
- **unit** is `<unit>.1` for every lesson. Sections are set later.
- **kind** follows APPROACH.md ("The kinds of day"): first teaching of a step or studying a work is Understanding; repeated practice Fluency; making, rehearsing or revising Application; the showing Check; the second try Respond.
- **goal**: one plain sentence on what students do and come away able to do. Not a list of the lesson's activities.
- **codes**: only ids the frame lists as checked (planned). Put an id on the lessons that teach or check it. An id met in part is named in the scope text, never in `codes`.
- **assess**: `end` on the showing (`observe` may stand for it in K to 2), `course` on the year-end check lesson, `readiness` as below. When half a live check falls in the lesson before the showing, say so in both notes; `end` stays on the showing.
- **school_day**: 5 times the lesson number for a 32-lesson course (one lesson a week, on any day of that week). Blank for the optional drama and dance sets, which have no place in the calendar.
- **retrieves**: earlier steps brought back in the opening minutes.
- **Readiness** follows sequence-write rule 2 (used last year or earlier this year: retrieval; older: a check), with the arts exception in APPROACH.md: after a 4-lesson unit it opens the next unit's lesson 1, stated in the note, with `assess` left blank there if the gate refuses it. Optional units assume nothing taught.

## scope-and-sequence.md
Title and one line; then **How this course runs** (3 to 6 lines: weeks, the opening routine, the responding thread, what is met in part); one section per unit; **Course-level check**; **Shorter path**; **For the lead**. Aim for 1,200 to 1,800 words. Per unit:
1. Lessons and weeks; the arc in two to four sentences and why in this order.
2. **Who is watched when**: a small table, lesson by lesson: the item, how many students, live or kept. Class of 28, with thirty in brackets. No lesson passes 21 live marks. Every student is marked on every item by the end of the check. Nobody is marked for good before a lesson that teaches the item and a note. The safe start and the baseline use the shorter list of names and are not counted. Work out the minutes of the tightest lesson and print them.
3. Baseline look, readiness or retrieval, and the critique and second try, by lesson number.
4. Each "Candidate:" cell settled: kept, or changed with the reason.

**Shorter path** has two parts: the frame's short plan turned into lesson numbers (which lessons stay, fold or go; the total proved), and a 30-minute lesson. No critique, showing or second try is ever cut.

**For the lead**: anything in the frame that cannot work as written, with exact replacement words. Never change the frame or resize a unit yourself. A frame fault is a good find: look for one.

## Settled counting rules
- **One mark** is one student on one item, however many look-fors the item has, if they are all seen in the same go. If they need two goes, they are two marks.
- **Second looks count** toward the 21. Third looks move to the second-try lesson.
- **"A note first"** is met inside one lesson by: a go, one line of feedback, a second go, and the mark on the second go.
- **Year-end check:** the 21 holds there too. At most one live item, half the class in the lesson before and half in the check; everything else is kept work (a ringed sheet, a card, a drawing, a recording). Say which ids are sampled whole, in part or not at all.
- **New means new:** a check, showing or second try never reuses a work, clip or object the class has already met for that step. List the clips or works and prove there are enough.
- The short year keeps the 21 as well. Work it out.

The models are docs/courses/music-kindergarten/scope-and-sequence.md and docs/courses/visual-art-kindergarten/scope-and-sequence.md, with their days.csv: copy the shape, not the wording. The page may run to 2,000 words, "For the lead" apart.

## Before you hand over
`python -X utf8 scripts/sequence.py check <course>` with 0 failures. US spelling, "Curio Class" in full, no em dashes, plain words. Edit only your own files. No git.
