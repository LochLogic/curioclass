# Engines: how a lesson day runs, in every subject

Settled by Lemay, 2026-12-14 (eleven decision cards in the thread "Refine day structure from research"; DESK-ANSWERS,
"The lesson day end state"). Plan and evidence: https://claude.ai/artifact/JunQ2EvzNfPqdxTnzX1C41, built on a review
of a research report (https://claude.ai/artifact/F7fYBcw8oMmwSw1mRZVzog). LESSON-DAY.md, "The day shape", points
here. The data behind this page is data/kits/engines.csv, data/kits/engine-defaults.csv and data/kits/day-blocks.csv;
`scripts/dayshape.py` reads them. A new engine or a changed floor is a row there, not code.

Evidence labels: **Strong**, **Moderate**, **Weak** describe research; **Ours** marks a number or order we chose with
no finding behind it. Sources marked (m) were cited from memory and must be opened before any public page quotes them.

## The words

- **A day** is one course's lesson on one school day: one file, the fixed teacher page headings, At home, the student
  page (LESSON-DAY.md). Nothing here changes those.
- **A block** is a stretch of the day that runs one engine. Most days are one block. A course whose frame splits its
  day (ELA kindergarten to grade 5) has its blocks in data/kits/day-blocks.csv; each block is checked alone.
- **A part** is a timed step inside a block, `#### N min. Role` on a day and `- **N min. Role.**` on a section plan.
  Its name **starts with one of twelve role words**; a label may follow a colon (`#### 12 min. Together: class data
  table`).
- **An engine** is a named order of roles with floors. The default comes from the course's subject, band, the day's
  kind and its block (engine-defaults.csv), so most days carry no tag. A section plan names any other engine for a
  day and says why.
- **A run** is a set of days that share one engine cycle (an investigation, a writing piece, a project). Floors are
  met across the run, with a small floor each day.

### The twelve role words

| Role | What happens |
|---|---|
| `Warm-up` | Recall of earlier work: mixed fluency, retrieval, yesterday's data or text. Holds one repair of 5 minutes at most |
| `Launch` | A problem, phenomenon, question or demonstration set up; each student predicts or commits |
| `Teach` | The teacher models, explains or demonstrates in small steps (I do) |
| `Together` | The class works it together and every student shows each answer before the next (we do) |
| `On your own` | Every student works alone; the teacher circulates and pulls the small group the last exits flagged (you do) |
| `Partners` | Two students compare, explain, rehearse or play on the same skill |
| `Groups` | Three or four students on one task, each with a job and a record of their own |
| `Rotation` | Stations the class moves through, each a taught skill with a product the teacher can check; the teacher's group is one station |
| `Share` | Students show work or talk as a class: critique, a structured discussion, a gallery |
| `Set-up` | Materials out, safety, space (science, arts, PE) |
| `Clean-up` | Materials away |
| `Exit ticket` | The day's exit, as LESSON-DAY.md and DEFAULTS.md say |

Check and Respond days keep the part names they have now (`Check`, `Return and repair` and the like).

## The four invariants

Every block of every engine meets these, kindergarten to grade 12, except where an engine's row says otherwise.

| | Invariant | Passes when |
|---|---|---|
| I1 | Retrieval | The block opens with a `Warm-up` (after `Set-up` where the engine has one) in which every student retrieves something the teacher can see (a `Show:` move, a line on paper, a mark); naming a sheet or hearing a few is not retrieval. Not on a Check day |
| I2 | Every student shows | Before students are released to work alone or in pairs, a part the engine names carries a `Show:` line from the list below, and the part's text says what the teacher does with what students show |
| I3 | Individual work | `On your own` minutes meet the engine's floor: per block, or per run where the engine is a run |
| I4 | Exit drives tomorrow | The block ends with an `Exit ticket` (before any `Clean-up`), and Tomorrow carries the two-sided hand-off the gate already checks |

**`Show:` lines.** One line inside the part, `Show: boards` (several may be joined: `Show: jot, then boards`). The
list is closed: `boards` (a whiteboard, or a sheet held up on the paper path), `fingers`, `cards` (response or letter
cards), `say together` (choral, the teacher scanning), `jot` (a written line the teacher reads on the walk),
`mark the page` (a mark the teacher scans), `try it on the signal` (PE, arts, rehearsal: everyone does it at once,
the teacher scans one cue). A `Show:` with no move by the teacher behind it ("check every board before the next",
"if fewer than most, reteach with ...") fails a read: the form without the check is the failure we are guarding
against.

**Rules across engines**

- **Teach is short.** No `Teach` part runs past 8 minutes (K to 2), 12 (3 to 5) or 15 (6 to 12) without a `Show:`
  check inside it. Ours; the reason is checking understanding (Rosenshine 2012), not a claimed attention span.
- **Teaching first stays the default** (UNIT-PLAN rule 13). `problem-first` is the one named exception.
- **Flexible small group** from the last exit, during `On your own` (or the teacher's `Rotation` station), never
  fixed sets.
- **Alone, then partners** is the default order; a section plan may swap them for a day and say why.
- **Interleaving (math, grade 3 and up).** `On your own` ends with 1 or 2 items from earlier units, of a different
  problem kind, answered with the rest and checked at the end. Report-only for now (`dayshape.py report`, "no
  earlier-unit item"). Strong for grade 7 (Rohrer et al. 2020: 54 classes, 787 students, d = 0.83 on a delayed test);
  grade 3 to 6 and every other subject are ours (optional there).
- **A heard six is not every child.** A "rotating six" talk round is fine as Share or Partners content, but it never meets I2, and an exit only some children answer does not meet I4 (R3 sample read; `dayshape.py` names such exits).
- **One adult.** An exit, check or assessment part where the teacher hears or watches children one at a time costs children times minutes per child for one adult, at the frame's class size. If that does not fit, split it across days, move it into the small group, or make it a move every child shows at once (retrofit first units, 2026-12-15: the most common FIRM).
- **Repairs fit the warm-up.** One repair of at most 5 minutes sits in the Warm-up; anything longer goes to the small group during `On your own`.
- **Screening three times a year** (K to 5 reading): the oral reading and decoding screens run in fall, winter and spring, not at every unit; groups move each week on the exits and cold reads (Lemay, 2026-12-15). Cold reads always use a new passage of equal difficulty, never the practised one. A child two or more years behind needs intervention time outside the block; the teacher page says so.
- **Shares are floors and caps, not targets.** A read treats a share within 5 points as SOFT.

## The engines

"IW" is the I3 floor, a share of the block (or of the run). "K1" is a kindergarten or grade 1 course. Status
`proven` binds where a course binds; `provisional` reports only until one proof section passes a cold read
(Lemay, 2026-12-14: "provisional until a proof"; the non-core day hold lifts subject by subject on a proof).

| Engine | Applies to | Parts in order | Floors | I2 in | Evidence | Status |
|---|---|---|---|---|---|---|
| `explicit` | Math K to 12 by default; skill days in any subject (grammar, map skills, CS trace, library show-me, CTE skill) | Warm-up, Teach, Together, On your own, Partners, Exit ticket, Clean-up? (only when equipment is out, as on a science explain day) | Warm-up 8 to 17%; Teach and Together 25 to 35%; IW 25% (K1 20%); Partners 8 to 15% | Together | Parts Strong (Rosenshine 2012; WWC math intervention guide 2021 (m)); response cards raise participation (Marsh et al. 2021, secondary summary). Shares Ours | proven (math) |
| `problem-first` | Math 6 to 12 Understanding days a section plan marks; at most 1 in 4 Understanding days a unit; never K to 5 | Warm-up, Launch, On your own (attempt), Partners (compare), Teach (built on planned student solutions), Together, On your own, Exit ticket | Launch up to 10%; IW 30% in total | Launch (jot), Together (boards) | Moderate for concept and transfer in secondary (Sinha and Kapur 2021, d = 0.36; weak in elementary); contested (m). Cap Ours | provisional |
| `foundations` | ELA K to 2 foundations block | Warm-up (sounds, taught words), Teach? (the new pattern, up to 5 minutes), Together (blend, map, dictation), Rotation (decodable reading and practice: the teacher meets 2 or 3 groups chosen by the last exit, at least 10 minutes each, the lowest readers every day; every other station has a written product the teacher can check), Exit ticket (dictation or words heard; its items are rows in items.csv) | Teach and Together at least 30%; Rotation at most 50%, counted as IW | Together | Strong for explicit phonemic awareness and decoding; Moderate for daily connected text (WWC Foorman et al. 2016 (m)). Rotation share Weak, Ours | provisional |
| `skills` | ELA 3 to 5 skills block (30 minutes) | Warm-up (earlier word parts; two days a week sentence combining on a sentence from the anchor), Teach? (one word part or the routine, up to 3 minutes), Together (one long-word routine all year on 5 or 6 words, then dictation: words and one sentence), Partners (repeated reading of the week's unit passage: model, three rereads with a purpose, feedback; top half of the class paired with the bottom half), On your own (the unit's text set or a word sort, ending in one written line; one free-choice slot on Friday), Exit ticket (two dictated words with the day's word part and one word split and explained; rows in items.csv). The teacher's group runs across Partners and On your own: the catch-up group at least 10 minutes every day (the K to 2 `foundations` sequence), then three cold one-minute reads on new passages; on Friday the fluency group | Teach and Together at least 30%; Partners and On your own at least 45%, On your own at least 20%; Exit at least 2 minutes | Together (`Show: boards`, then `say together`; reteach if fewer than most are right; a child wrong twice joins today's group) | Strong for long-word routines and purposeful fluency practice, grades 4 to 9 (WWC 2022 intervention guide); Moderate for morphology on word reading and spelling, not comprehension (Colenbrander et al. 2024) and for formal spelling teaching (Graham and Santangelo 2014); wide reading of grade-level text (Kuhn et al. 2006). Whole-class use, shares and the order are Ours. Expert check: docs/reviews/day-engines/skills-engine-3-5.md | provisional |
| `text` | ELA topic block K to 2; ELA unit lesson 3 to 12; reading days in science and social studies | Warm-up (knowledge and words), Teach (purpose, up to 5 new words, model the move), Together (shared or close reading; in K1 it ends with 1 or 2 minutes of each child saying the frame to a partner before the solo part), On your own (read and write to the text; draw or dictate in K1), Share, Exit ticket (in K1 a move every child shows, not the rotating six) | IW 20% (K1 15%) | Together (jot or mark the page) | Moderate: explicit vocabulary and strategy teaching strong, discussion moderate 4 to 12 (WWC Shanahan 2010, Kamil 2008 (m)). Shares Ours | provisional |
| `writing` | Writing days in any subject; usually a run | Warm-up (sentence work), Teach (model text or strategy), Together (shared sentence), On your own (draft or revise; teacher confers), Partners (feedback on one look-for), Exit ticket (the marked sentence or revision note) | IW 40% | Together | Strong for teaching strategies and process explicitly (Graham and Perin 2007; WWC Graham 2012, 2016 (m)). Shares Ours | provisional |
| `seminar` | ELA and social studies 6 to 12; a light form in 4 and 5; at most one day in six | Warm-up, On your own (written claim with evidence), Share (structured discussion, turns tracked), On your own (revise the claim), Exit ticket (the revised claim) | IW 25% across both solo parts | On your own (jot: the claim, collected or scanned) | Weak to Moderate: many formats raise talk, few raise comprehension (Murphy et al. 2009 (m)). The pre-write and post-write are Ours and are the point | provisional |
| `investigation` | Science K to 12; engineering design; labs are its explore phase. A run of 2 to 6 days, phases engage, explore, explain, apply, evaluate | Per day: Set-up?, Warm-up, Launch or Teach, Groups or Together, On your own (the record), Exit ticket, Clean-up?. Groups have named jobs (watcher, counter, recorder); when only an adult handles the apparatus the part is `Together` with views in turns. The explain day runs `explicit`, its Teach starting from the class data table, with `Clean-up?` when equipment is out | Run IW 20%; each day IW 10% and a Warm-up of at least 3 minutes; an explain day before any Check | Launch (each child predicts: jot) or Together | Moderate (Furtak et al. 2012: 37 studies, d = 0.50, teacher-guided 0.65, secondary summary; Polanin et al. 2024 5E, 61 RCTs, large but very mixed; Lazonder and Harmsen 2016). K to 5 thin | provisional |
| `sources` | Social studies K to 12; library inquiry days | Warm-up (context), Teach (model the move on one source), Together (guided source), On your own (a written claim on a source each child holds), Partners (check against the source), Exit ticket (fresh stimulus). K to 5: a true second source on the same topic, compared point by point, at least once a section, not daily | IW 25% (K1 15%) | Together (mark the page) | Weak to Moderate (Reisman 2012, one grade 11 quasi-experiment (m); lateral reading, Wineburg et al. 2022 (m)). K to 5 Ours | provisional |
| `project` | A run: social studies, science design, CS make days, CTE, arts products, library inquiry | Each work day: Warm-up, Teach (one mini-lesson for today's milestone), On your own or Groups (work time), Share (critique one piece), Exit ticket (progress against the milestone) | Work time at least 50%; IW 20% of the run; every student has one part judged alone | Teach (jot: today's plan line, checked before work time) | Moderate for tightly specified projects with explicit lessons (Duke et al. 2021, grade 2 RCT, secondary summary); Weak for loose ones | provisional |
| `code` | Computer science Fluency (modify) days | Warm-up (trace), Launch (predict a given program), Together (run and investigate), On your own or Partners (modify in small checked steps), Exit ticket | IW 20%; driver and navigator swap if paired | Launch (jot: the prediction) | Weak to Moderate (Sentance et al. 2019, secondary summary) | provisional |
| `language` | English language development, tied to its host unit | Warm-up (an earlier form), Teach (the form on host content), Together (echo and build), Partners (structured talk with frames, by level), On your own (write with the form), Exit ticket | Partners at least 25%; IW 15% | Together (say together, then boards) | Moderate (WWC Baker et al. 2014 (m)) | provisional |
| `people-skill` | Health skills, SEL, CTE interviews | Warm-up (scenario), Teach (why, steps, model), Together (the class runs the steps on one case), Partners (rehearse new scenarios with a look-for), On your own (my words or my plan), Exit ticket (a new scenario) | Partners at least 25%; IW 15% | Together (fingers or cards: which step is next) | SEL Strong at program level (Durlak et al. 2011 (m)); health Moderate. Shares Ours | provisional |
| `studio` | Visual and media arts | Set-up, Warm-up (an earlier technique), Teach (demonstration, at most 20%), Together (everyone tries the step once), On your own (at work), Share (describe, ask, suggest), Exit ticket, Clean-up | IW 50% | Together (try it on the signal) | Weak, descriptive (Hetland et al., Studio Thinking (m)). Ours | provisional |
| `rehearsal` | Music, dance, theater | Warm-up (technique), Teach (model the phrase or cue), Together (all echo; the teacher scans by section), On your own or Partners (the marked spot), Together (run it), Exit ticket (self-mark on one cue, or a rotating six heard) | IW 15%: the ensemble is the point | Together (try it on the signal) | Weak. Ours | provisional |
| `movement` | Physical education | Warm-up (instant activity on an earlier skill), Teach (one cue, at most 10%), Together (all try on the signal), On your own or Partners (stations, own equipment, no lines), Groups (small-sided game), Exit ticket (one cue watched, or one spoken question) | Moving at least 50% of the lesson; no elimination; IW 15% (on your own or partners at stations) | Together (try it on the signal) | The 50% line is a public health target, not a learning finding (m). Cue-based practice Moderate. Ours | provisional |
| `check` | Every subject's Check days | As today: settle, the check done alone, collect | No I1, no I2, no exit | none | Already settled (LESSON-DAY, "Assessment days") | proven |
| `respond` | Every subject's Respond days | Return and sort by error letter, Groups (at most four, the teacher with the largest), On your own (a parallel case, never the same item), Exit ticket | IW 25% | the sort, on the display | Moderate (corrective teaching in mastery learning, Kulik et al. 1990 (m); formative assessment about 0.20, Kingston and Nash 2011 (m)) | provisional |

**Not engines, on purpose.** High school uses `explicit`, `problem-first`, `text`, `writing`, `seminar`,
`investigation`, `sources` and `project` in its own minutes. A lecture is an `explicit` day with a `Show:` check inside
each Teach stretch. Library maps its show-me, practice and inquiry days to `explicit`, `sources` and `project`. A
90-minute block schedule is two of our days.

**Merging.** Seventeen is the upper bound. If a proof shows two engines write the same day (`language` and
`people-skill`, `studio` and `rehearsal` are the likely pairs), merge them before either binds.

## The default map

From data/kits/engine-defaults.csv; the section plan overrides per day and says why.

| Subject | Understanding | Fluency | Application |
|---|---|---|---|
| Math | explicit | explicit | explicit |
| ELA topic or unit block | text | text | writing |
| ELA foundations block (K to 2) | foundations | foundations | foundations |
| ELA skills block (3 to 5) | skills | skills | skills |
| Science | investigation | explicit | investigation |
| Social studies | sources | explicit | sources |
| Arts: visual and media / music, dance, theater | studio / rehearsal | same | same |
| PE / health, SEL / ELD | movement / people-skill / language | same | same |
| CS / library / CTE | explicit / explicit / explicit | code / explicit / people-skill | project / sources / project |

`problem-first` (math 6 to 12) and `seminar` (ELA and social studies 6 to 12) are never defaults: a section plan
names them.

## Where it is written

- **Section plan.** Under a day's kind line: `Engine: sources` only when not the default; `Run: d020 to d024,
  investigation` on the first day of a run and `Phase: explore` on each of its days; `Blocks: Topic 60; Foundations
  60` only when the day differs from day-blocks.csv. Part lines start with a role word and carry `Show:` where I2
  needs it.
- **Day.** Header fields `engine:`, `run:` and `blocks:` (printed by scripts/day_skeleton.py from the plan, and only
  when not the default); part headings start with a role word; the `Show:` line sits in the part's text. `continues:`
  stays as LESSON-DAY.md describes it.
- **Nothing goes in days.csv.** It is the scope's file; how a day runs is the section plan's call.

## How it binds

- `python -X utf8 scripts/dayshape.py report [--course C] [--plans|--days] [--verbose] [--triage]` lists days and
  plans off their engine, per block and per run. `--triage` sorts written days into the retrofit classes below.
- **Gate.** unitplan.py and lesson.py fail a shape finding only for a course in `dayshape.BINDING` and an engine whose
  status is `proven`. The lead adds a course to BINDING when its section plans start being written or re-timed under
  this kit; math binds from grade 1 once grade 1's first unit passes.
- **Reads** (Lemay, 2026-12-14): a missing I2 or I3 is FIRM on a section plan or day written under this kit, SOFT on
  one written before it until its course's retrofit. Share ranges are SOFT everywhere.
- **Lanes** (Lemay, 2026-12-14): section and day lanes write under this kit only (merged 2026-12-14, KIT-VERSION 19, then 20).

## Reassessment gates

**Passed:** R1, 2026-12-15 (Lemay: "Go, with the rule changes"; docs/reviews/day-engines/R1-R3-reassessment.md and r1-cold-read.md). The rule changes are in the engine table and rules above. Engines stay `provisional` until R4.

**Status, 2026-12-16:** R3 passed (retrofit plan approved; the retrofit of written core days ran on 2026-12-15). R2 passed for science and social studies, not yet for math and ELA. Every non-core subject passed its proof unit. R4 is open. Cleared keys are in data/lanes/cleared.txt.

Hard stops (Lemay, 2026-12-14: "lock in a few hard gates where we do a full reassessment of this implementation").
At each gate the work named stops until Lemay reads a short reassessment and says go. The reassessment always asks
the same four questions: are the days better for a teacher (reads and any teacher feedback), is the checker right
(false flags and misses, on a hand-read sample), what did it cost against the estimate, and should the engines, floors
or plan change. It ends with a recommendation: go on, adjust, or roll back.

| Gate | When | What stops until go | What is reassessed |
|---|---|---|---|
| R1. Proofs | The phase 2 proofs have cold reads (three days each in `foundations` plus `text`, `investigation`, `sources`), before any section or day lane writes in those engines | Core section and day lanes outside math | The proofs' reads; dayshape v2 on the proof days against a hand read; whether the role words read well on the page |
| R2. First lane units | Each core subject's first two units written by the lanes under this kit | That subject's section and day lanes | Read pass rates and findings (above all a `Show:` with no real check behind it); cost a day against the plan; checker agreement with the reads |
| R3. Sample read | The 60-day sample read of days written before this kit | Every retrofit of written days | The triage split per subject; whether retrofit, re-plan or leave-as-is is worth its cost; the token estimate replaced by the measured one |
| R4. Teacher and grade | The grade 2 teacher's review of the ELA and science proofs, and again when one grade has every core subject written under this kit | Binding any provisional engine to `proven` after R1 in that subject; the K to 5 week view build | Her answers against the floors and engines; the whole grade read as a teacher's week (load, pairings, prep) |

Non-core subjects pass the same gate as R1 and R2, each on its own proof and first units, before their day hold
lifts. The lead records each gate's reassessment and Lemay's answer in DESK-ANSWERS.

## Days written before this kit

No day is rewritten on a guess. Signed-off days (science K to 3) take a class like any other and Lemay re-signs them after (2026-12-15: the sample read found 9 of 12 sampled signed-off days in class C). A 60-day sample read (10 per core subject and band) sets the split, then each written
day takes one class (`dayshape.py report --triage` proposes it; the day's read confirms it):

| Class | Test | Action |
|---|---|---|
| A. Rename | All four invariants met, names differ | Role prefixes and `Show:` lines added in the fix pass before the day's pending final read |
| B. Re-time | Parts present, a floor missed | Section plan line first, then the day's minutes and item counts; delta read |
| C. Rewrite parts | I2 or I3 missing | Rewritten from the re-timed section plan; full read |
| D. Re-plan | Wrong engine or blocks (every ELA K to 5 day until blocks exist; a day that is all partner work) | Section plan first, then class B or C |

The retrofit job is docs/pipeline/kit/retrofit.txt (one per unit). The job classes each day itself; `--triage` is a hint, not the sort (it agreed with the R3 hand read on 37 of 50 days). Chain order holds: this page and the kit first, then section plans, then days. A day is never re-timed ahead of its
section plan.

## Combining subjects and the K to 5 week

- **Courses stay separate and line up in time.** A pairing will be a row in data/plans/pairs.csv (to come, with its
  `school_year.py` warnings) (two units of different
  courses that share a topic or a text, the order, one sentence on what is shared). It is in no chain node's stamp, so
  it never turns a layer orange; `scripts/school_year.py check` warns when a pair drifts apart. A day never needs the
  other course to be taught; that would be a lean, through the progression row. Math is never paired by topic, only
  by `applies` (the cross_subject leans progression.py already enforces). Evidence: Moderate for sustained,
  knowledge-building literacy over years (MORE; the Core Knowledge lottery (m)); integration effects shrink on
  standardized measures (Hwang, Cabell and Joyner). Nothing shows merged lessons beat aligned ones.
- **The K to 5 week view** (to come; built after day pages show for a grade: math, ELA and one more course): a generated page per
  grade and week, each course's block and that week's days, pairings side by side, a merged materials and print list,
  and "print this week". Three fixed presets (Standard, Short, Home) and a per-course "where I am" day pointer kept in
  the URL. No free day length, no bell times, no composer, no new content. It is a usability feature: no study shows a
  full-day schedule improves learning.

## Review by a teacher

After the first proofs, the grade 2 teacher who reviewed math grade 2 unit 1 is asked, kindly, to look at one ELA
two-block day and one science run (Lemay, 2026-12-14). Her answers move floors in engines.csv; they do not need a
rewrite.
