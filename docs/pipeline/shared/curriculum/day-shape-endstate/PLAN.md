# The lesson day: end state and roadmap


> **Reviewer's note (Claude, after reading the draft).** I agree with the plan and would adopt it as written, with three notes.
> (1) The most urgent finding is confirmed in the repo. `docs/pipeline/kit/section.txt` tells every subject's section writer to use the math slots, and PE K-2's DEFAULTS.md asks for "every child answering on a whiteboard" in a 30-minute gym lesson. If the Dec 18 lanes start on this kit, sections in seven subjects get written wrong. That makes decision 4, and getting phase 1 done by Dec 17, the real deadline.
> (2) Seventeen engines is the upper bound. I'd expect `language` and `people-skill`, and probably `studio` and `rehearsal`, to merge after their proofs.
> (3) Sources marked (m) were cited from memory. They're fine for internal design, but they need checking before any public page cites them.

Written 2026-12-14 against main 9bd481c. Read only: nothing in the repository was changed. Labels used below:
**Strong, Moderate, Weak** describe evidence; **Ours** means a design choice with no finding behind the number.
Sources marked (m) are cited from memory and were not reopened today; (s) means I checked a secondary summary only;
unmarked ones were checked today or in the earlier review.

## 1. End state in one page

**A day** is one course's lesson on one school day: one file, the nine fixed teacher page headings, At home, the
student page. None of that changes.

**A block** is a stretch of the day that runs one engine. Most days are one block. ELA K to 5 days are two, because
the green frames already say so (K to 2: topic 60 and foundations 60; 3 to 5: unit lesson 60 and skills 30). Each
block is checked alone. Today DEFAULTS.md stretches one five-slot shape over 120 minutes, which is wrong.

**A part** is a timed step inside a block. Every part name starts with one of twelve **role words**; a label may
follow a colon (`#### 12 min. Together: class data table`). The roles are the five approved math slots plus seven
more: `Warm-up`, `Teach`, `Together`, `On your own`, `Partners`, `Exit ticket`, `Groups`, `Share`, `Launch`,
`Rotation`, `Set-up`, `Clean-up`. Check and Respond days keep the part names they have now.

**An engine** is a named order of roles with a few floors. A subject uses the engines listed for it in section 2;
the default engine comes from (subject, band, day kind), so most days carry no tag. Lemay's five-slot math day is
the engine `explicit`, unchanged.

**Four invariants** hold in every block of every engine, K to 12:

| | Invariant | Passes when |
|---|---|---|
| I1 | Retrieval | The block opens with a `Warm-up` that recalls earlier work. Not on a Check day |
| I2 | Every student shows | Before students are released to work, a `Together` (or `Launch`) part carries a `Show:` line from a closed list: boards, fingers, cards, say together, jot, mark the page, try it on the signal (PE, arts) |
| I3 | Individual work | `On your own` minutes meet the engine's floor, per block, or per run where the engine says so |
| I4 | Exit drives tomorrow | An exit, plus the two-sided Tomorrow hand-off the gate already checks |

**A run** is a set of days that share one engine cycle (an investigation, a writing piece, a project). Floors are
met across the run, with a small floor each day.

**A pairing** is one row in a shared file saying two units of different courses share a topic or a text. It lives
in neither course, so neither course's chain node changes when the other moves. Courses are never merged, and new
math is never taught inside another subject.

**The K to 5 week view** is a generated page per grade and week: each course's block, that week's days, pairings
side by side, one weekly materials list, and "print this week". It has three fixed presets and a per-course "where
I am" pointer. It writes no content and composes nothing.

## 2. The spec

### 2.1 Where I push back on the earlier recommendations

1. **"Bind on invariants instead of slot names" is half right.** Drop the fixed five-slot sequence outside math,
   but keep a fixed vocabulary. dayshape.py today guesses from prose with regular expressions ("whiteboard",
   "alone"); that is why it flags 1,584 of 1,614 days in substance, and nobody knows how many are real. Role words
   plus a `Show:` line make all four invariants mechanical. Teachers also get the same dozen words in every subject.
2. **The 25% solo floor is ours, not a finding.** Rosenshine supports independent practice after guided practice;
   no study sets a share. It came from one teacher's review. Keep it for `explicit`, and set other floors per
   engine without pretending they are evidence.
3. **`pairs_with` should not be a line in the unit plan.** That makes one course's green layer depend on another
   course's calendar. Put it in a shared file (section 4).
4. **Do not put the engine in days.csv.** That file is the scope's; touching it turns 118 scopes "changed". How a
   day runs is decided in the section plan, so the tag belongs there.
5. **A static "week in grade N" is wrong for a real class by week 3,** because no class keeps the reference pace in
   every course. The end state needs a per-course pointer (section 5). That is still not a composer.
6. **The current kit is already wrong at scale.** defaults.py tells PE K to 2 that every child answers "on a
   whiteboard" in a 30-minute gym lesson, and section.txt gives every subject the math slots. If the lanes start on
   Dec 18 with this kit, sections in seven subjects get written to it.

### 2.2 Rules that hold across engines

- **Teach is short.** No `Teach` part runs past 8 minutes (K to 2), 12 (3 to 5) or 15 (6 to 12) without a `Show:`
  check. Ours. The reason is checking understanding (Rosenshine 2012), not a claimed attention span.
- **Interleaving.** From grade 3, in math, `On your own` ends with 1 or 2 items from earlier units of a different
  problem kind, answered with the rest. One mechanism, not three: the warm-up spaces, the solo set mixes, and both
  are planned in section field 8 ("practice that returns") and read by scripts/spacing.py. Strong for grade 7
  (Rohrer et al. 2020: 54 classes, 787 students, d = 0.83 on a delayed test); extending it down to grade 3 and out
  to other subjects is ours. Other subjects: optional.
- **Teaching first stays the default** (UNIT-PLAN rule 13). `problem-first` is the one named exception.
- **Flexible small group** from the last exit during `On your own`, never fixed sets (already approved).
- **Shares are floors and caps, not targets.** A read treats a share within 5 points as SOFT.

### 2.3 The engines

Floors are shares of the block. "IW" is the I3 floor.

| Engine | Applies to | Parts in order | Floors and caps | I2 inside it | Evidence |
|---|---|---|---|---|---|
| `explicit` | Math K to 12 by default; any skill day in any subject (grammar, map skills, CS unplugged or trace, library show-me, CTE skill day) | Warm-up, Teach, Together, On your own, Partners, Exit ticket | As approved: Warm-up 8 to 17%, Teach and Together 25 to 35%, IW 25% (20% in K and 1), Partners up to 15% | Boards after each problem | Parts Strong (Rosenshine 2012; WWC math intervention guide 2021 (m)). Response cards: 29 mostly single-case studies, more participation (Marsh et al. 2021 (s)). Shares Ours |
| `problem-first` | Math 6 to 12 Understanding days the section plan marks, at most 1 in 4 per unit; never K to 5 | Warm-up, Launch, On your own (attempt), Partners (compare), Teach (built on the planned student solutions), Together, On your own, Exit ticket | Launch up to 10%; attempt 15 to 20%; IW 30% in total | Jot before Partners; boards in Together | Moderate for concept and transfer in secondary (Sinha and Kapur 2021, g = 0.36; no gain shown in grades 2 to 5 (m)); contested (Ashman et al. 2020 (m)). Frequency cap Ours |
| `foundations` | ELA K to 2 foundations block; ELA 3 to 5 skills block | Warm-up (sounds, taught words), Teach (new pattern), Together (blend, map, dictation), Rotation (decodable reading and practice; teacher's group by need), Exit ticket (dictation or words heard) | Together at least 30%; Rotation up to 50%, every station a taught skill with a product the teacher can check | Every child writes or says each item | Strong for explicit phonemic awareness and decoding, Moderate for connected text daily (WWC Foorman et al. 2016 (m)). Rotation share Weak, Ours |
| `text` | ELA topic block K to 2; ELA unit lesson 3 to 12; reading in science and social studies | Warm-up (knowledge and words), Teach (purpose, up to 5 words, model the move), Together (shared or close reading), On your own (read and write to the text; draw or dictate in K and 1), Share, Exit ticket | IW 20% (15% in K and 1) | Jot or mark the text before talk | Moderate (WWC Shanahan 2010 and Kamil 2008 (m): explicit vocabulary and strategy teaching strong, discussion moderate at 4 to 12, minimal below). Shares Ours |
| `writing` | Writing days in any subject; usually a run | Warm-up (sentence work), Teach (model text or strategy), Together (shared sentence), On your own (draft or revise; teacher confers), Partners (feedback on one look-for), Exit ticket (the marked sentence or revision note) | IW 40% | Every child writes the shared sentence | Strong for teaching strategies and the process explicitly (Graham and Perin 2007; WWC Graham 2012, 2016 (m)). Shares Ours |
| `seminar` | ELA and social studies 6 to 12; light form in 4 and 5; at most one day in six | Warm-up, On your own (written claim with evidence), Share (structured discussion, turns tracked, or a structured controversy in fours), On your own (revise the claim), which is the exit | IW 25% across the two solo parts | The written claim, collected or scanned | Weak to Moderate (Murphy et al. 2009 (m): many discussion formats raise talk, few raise comprehension). Pre-write and post-write are Ours and are the point |
| `investigation` (a run of 2 to 6 days) | Science K to 12; engineering design; labs are its explore phase with Set-up and Clean-up | Per run: engage (Launch, each child predicts), explore (Groups; each child keeps a record), explain (an `explicit` day on the class data), apply, evaluate | Per run IW 20%; per day 10% and a Warm-up of at least 3 minutes (yesterday's data counts); an explain day before any Check | The written prediction; boards on the explain day | Moderate (Furtak et al. 2012: 37 studies, d = 0.50, teacher-guided 0.65 (s); Polanin et al. 2024 5E, large but very mixed; Lazonder and Harmsen 2016). K to 5 thin, as APPROACH-SCIENCE already says |
| `sources` | Social studies K to 12; library inquiry days | Warm-up (the context knowledge), Teach (model the move on one source), Together (guided source), On your own (second source and a written claim), Partners (corroborate), Exit ticket (fresh stimulus) | IW 25% (15% in K and 1) | Every child marks or answers on the guided source | Weak to Moderate (Reisman 2012, one grade 11 quasi-experiment (m); lateral reading, Wineburg et al. 2022 (m)). K to 5 Ours |
| `project` (a run) | Social studies, science design, CS make days, CTE, arts products, library inquiry | Each work day: Warm-up, Teach (one explicit mini-lesson for today's milestone), On your own or Groups (work time), Share (critique one piece), Exit ticket (progress against the milestone) | Work time at least 50%; every student has one part judged alone | Each student's plan line for today, checked before work time | Moderate for tightly specified projects with explicit lessons (Duke et al. 2021, grade 2 social studies RCT, effect 0.48 (s); Krajcik et al. 2023, Saavedra et al. 2021 (m)). Weak for loose ones |
| `code` | Computer science Fluency (modify) days | Warm-up (trace), Launch (predict a given program), Together (run and investigate), On your own or Partners (modify in small checked steps), Exit ticket | IW 20%; driver and navigator swap if paired | The written prediction | Weak to Moderate (Sentance et al. 2019: 493 students, 13 teachers, control group (s)) |
| `language` | ELD, tied to its host unit | Warm-up (an earlier form), Teach (the form on host content), Together (echo and build), Partners (structured talk with frames, by level), On your own (write with the form), Exit ticket | Partners at least 25%; IW 15% | Say together, then boards | Moderate (WWC Baker et al. 2014 (m): academic vocabulary and oral plus written language in content strong; structured writing minimal) |
| `people-skill` | Health skills, SEL, CTE interviews | Warm-up (scenario), Teach (why, steps, model), Together (class runs the steps on one case), Partners (rehearse on new scenarios, with a look-for), On your own (my words or my plan), Exit ticket (a new scenario) | Partners at least 25%; IW 15% | Fingers or cards on "which step is next" | SEL Strong at program level (Durlak et al. 2011 (m): sequenced, active, focused, explicit programs did better). Health Moderate. Lesson shares Ours |
| `studio` | Visual and media arts | Set-up, Warm-up (an earlier technique), Teach (demonstration, up to 20%), Together (everyone tries the step once), On your own (students at work), Share (critique: describe, ask, suggest), Clean-up | IW 50% | Try it, hold it up | Weak: descriptive only (Hetland et al., Studio Thinking (m)). Ours |
| `rehearsal` | Music, dance, theater | Warm-up (technique), Teach (model the phrase or cue), Together (all echo; teacher scans by section), On your own or Partners (the marked spot), Together (run it), Exit ticket (self-mark on one cue, or a rotating six heard) | IW 15%: the ensemble is the point | The echo, scanned | Weak. Ours |
| `movement` | Physical education | Warm-up (instant activity on an earlier skill), Teach (one cue, up to 10%), Together (all try on the signal), On your own or Partners (stations, own equipment, no lines), Groups (small-sided game), Exit ticket (one cue watched, or one spoken question) | Moving at least 50% of the lesson; no elimination | Try it on the signal, teacher scans one cue | The 50% line is a public health target, not a learning finding (m). Cue-based practice Moderate. Ours |
| `check` | Every subject | Settle, the check done alone, collect | No I1, no exit | Not applicable | Already defined in the repository |
| `respond` | Every subject | Return and sort by error letter, Groups (at most four, teacher with the largest), On your own (a parallel case, never the same item), Exit ticket | IW 25% | Sort shown on the display | Moderate (corrective teaching in mastery learning, Kulik et al. 1990 (m); formative assessment about 0.20, Kingston and Nash 2011 (m)) |

**Not engines, on purpose.** High school gets no shape of its own: it uses `explicit`, `problem-first`, `text`,
`writing`, `seminar`, `investigation`, `sources` and `project` in 50 minutes. A lecture is an `explicit` day with a
`Show:` check inside each Teach stretch. Library maps its show-me, practice and inquiry days to `explicit`,
`sources` and `project`. A 90-minute block schedule is two of our days.

**Default map** (the section plan overrides per day and says why):

| Subject | Understanding | Fluency | Application |
|---|---|---|---|
| Math | explicit (6 to 12: or problem-first) | explicit | explicit |
| ELA topic or unit block | text | text | writing (6 to 12: or seminar) |
| ELA foundations or skills block | foundations | foundations | foundations |
| Science | investigation, by phase | explicit | investigation or project |
| Social studies | sources | explicit | sources, project or seminar |
| Visual and media arts / performing arts | studio / rehearsal | same | same, or project |
| PE / Health, SEL / ELD | movement / people-skill / language | same | same |
| CS / Library / CTE | explicit / explicit / explicit | code / explicit / people-skill | project / sources or project / project |

## 3. Data and tooling end state

| What | Where | Note |
|---|---|---|
| The rule | docs/courses/LESSON-DAY.md: "The day shape" becomes "Blocks, roles, engines" (the math table stays as the `explicit` row; fix the "30 min (K, 1)" label, since math K and 1 run 60). "What changes by subject" points to the engine table. The table itself goes in a new docs/courses/ENGINES.md, with a row in HANDOFF's doc map | A foundation change: lands between runs, with the kit |
| Engine data | New data/kits/engines.csv (engine, role order, floors, status `proven` or `provisional`) and data/kits/engine-defaults.csv (subject, band, kind, block, engine) | Same idea as data/kits/subjects.csv: a new subject is a row, not code |
| Engine per day | Section plan field 6: an `Engine:` line only when not the default; `Run: d020 to d024, investigation` on the first day and `Phase:` on each. Day header: `engine:` and `run:`, printed by scripts/day_skeleton.py from the plan; `continues:` stays (documented today, used by 0 days) | Nothing added to days.csv |
| Blocks | A header line above a block's parts in the section plan and the day: `#### Block: Foundations, 60 min` | lesson.py sums minutes per block |
| Roles and `Show:` | Part headings and section plan part lines | The display page may print the `Show:` cue, as it does `Check:` |
| Checker | scripts/dayshape.py v2: reads engines.csv; checks role words, order, floors, I1 to I4 per block and per run; keeps an alias table (old names to roles) for report mode on legacy days; `report --triage` prints each legacy day's class (section 6). Hooks in scripts/unitplan.py and scripts/lesson.py exist already | |
| Binding | Replace the hand-kept `BINDING` set with: binds for every section plan and day written under the new kit; `provisional` engines report only. Legacy lines sit in each course's gate baseline, which already fails only new lines | No big-bang switch |
| Kit | docs/pipeline/kit/section.txt and day.txt, docs/pipeline/briefs/section-write.md, docs/agents/DAY-WRITER.md, scripts/defaults.py (per-engine shape line; regenerate every DEFAULTS.md), scripts/day_skeleton.py | Frozen while lanes run, so it lands before Dec 18 or waits for a grade break |
| Approach pages | One engine column in each "kinds of day" table: docs/APPROACH-MATH.md, -ELA, -SCIENCE, -SOCIAL-STUDIES and docs/courses/<subject>/APPROACH.md | Pointer only |
| Interleaving | scripts/spacing.py reports grade 3+ math days whose solo set has no earlier-unit item | Report first |
| Pairings | New data/plans/pairs.csv; scripts/school_year.py `check` gains `warn pair-apart` and `warn pair-gone`, never a gate | Section 4 |
| Week view | scripts/school_year.py `week`; scripts/course_pages.py (unit page "Pairs with"; grade week pages); docs/SITE-DESIGN.md and docs/courses/CALENDAR.md | Section 5 |

## 4. Combining subjects end state

- **One file, owned by the lead:** data/plans/pairs.csv with `kind` (topic, text), course and unit on each side,
  `order` (same weeks, a first, any), one sentence saying what is shared, and `status`. It is a shared file like
  later.csv, in no node's stamp. Two generated kinds are shown beside it and never hand-written: `applies` (from
  the progressions' cross_subject leans, already enforced by progression.py) and `host` (the host unit an ELD unit
  already names in its header).
- **Staying green:** a pairing can never turn a layer orange, because no layer hashes it. When one side moves,
  school_year.py warns and the lead fixes the row. Unit reads of ELA, science and social studies K to 5 carry their
  pair lines as background, the way ELD and library reads carry late leans.
- **The hard line:** a day never needs the other course to be taught (LESSON-DAY rule 5). If it does, that is a
  lean, and it goes through the progression row with the owner's OK. The site prints "Pairs with" on the unit page
  and one generated "Connections" line on the day page. No pairing prose is written into days.
- **Scope:** K to 5 ELA topic units with science and social studies first; ELA with history in 6 to 12 later
  through the same file. Arts pairings are optional links only: arts integration evidence is mixed. Math is never
  paired by topic, only by `applies`.
- **Evidence:** Moderate for sustained knowledge-building literacy over years (the MORE studies and the Core
  Knowledge lottery study (m)); Hwang, Cabell and Joyner's integration effects shrink on standardized measures.
  Nothing shows that merging lessons beats aligning them. Separate courses are also the only form the chain can gate.

## 5. K to 5 week view end state

- **Page:** `/grade/<g>/week/<n>/`, generated from calendar.csv, frames.csv, day-budget.csv, days.csv and pairs.csv.
  Rows are courses, columns Monday to Friday; each cell links that day; paired units sit side by side; ELA shows its
  two blocks apart, since schools often split them.
- **Three presets, fixed:** Standard (the frames), Short (each course's short path where its frame has one, science
  and social studies alternating), Home (the At home minutes). No free day length: we only know how to shorten a
  course where a frame or a day's "Shorter or longer" says how.
- **Where I am:** a per-course day pointer kept in the URL (math day 43, science day 20). Default is the reference
  calendar. No accounts, nothing stored on a server.
- **Print this week:** a cover sheet (the grid, one merged materials and print-count list from the days' header
  lines, the pairings), then the existing day print bundles in order. This is the join to the print bundles in
  SITE-DESIGN.md. The merged prep list is the one new thing a self-contained teacher gets.
- **Not built:** bell times, drag and drop, morning routines, new content. Label it a reference, as /ops/year/ is.
  Nothing shows a full-day schedule improves learning; this is usability.
- **When:** the data (blocks, pairs) lands now because it shapes what is written. The page ships when a grade has
  math, ELA and one more course shown; before that it would be a page of "Lessons coming".

## 6. Roadmap

Rough costs: Claude day rewrite about 50K tokens a day (the 19-day redo), a day read about 10K to 15K, a re-time
about 15K (my guess). Codex costs are in pool share; a day was 0.10 to 0.15% of a weekly pool.

| Phase | Deliverables | Who | Cost | Depends on | Done when |
|---|---|---|---|---|---|
| **0. Decide** (Dec 14 to 15) | Section 7 answered. Tell the grade 1 math redraft (PR 1322) to add `Show:` lines now | Lemay | An hour | This plan | Decisions logged in DESK-ANSWERS |
| **1. Rules and kit** (Dec 15 to 17) | ENGINES.md and the LESSON-DAY edit; engines.csv and engine-defaults.csv; dayshape.py v2, report only, with self-tests; kit files, defaults.py, day_skeleton.py; DEFAULTS regenerated; core skeletons rebuilt and compared (regression baseline) | Claude cloud, one `lead/` branch | 2M to 3M tokens | Phase 0 | Merged by Dec 17 evening; `gate.py --all --site` shows no new lines; `dayshape.py report` runs on v2 |
| **2. Proof** (Dec 16 to 18, beside phase 1) | Three days each in `foundations` plus `text` (ELA 1), `investigation` (science 3), `sources` (social studies 3), rewritten from existing days; math is proven by grade 2 unit 1 and the grade 1 redraft. A cold curriculum-expert read. Ask the grade 2 teacher to look at the ELA and science sets | Claude cloud; Lemay asks the teacher | About 1M tokens | Phase 1 drafts | Each engine has one passing read; its status flips to `proven` |
| **3. Lanes restart** (Dec 18) | Core-four lanes: a re-time job per section (roles, engines, blocks), one delta read, then days. Other subjects: sections only, engines `provisional`; the non-core day hold stays | Codex lanes; Claude reads | The pool | Phases 1 and 2. **If the kit is not merged, lanes do unit plans, DATA jobs and key reads, not sections or days** | First unit per core subject passes dayshape v2 and its read |
| **4. Sample read** (week of Dec 18) | 10 written days per core subject and band (about 60) read against I1 to I4, to calibrate the triage classes | Claude cloud | Under 1M tokens | Phase 1 | A table: share of days in each class, per subject |
| **5. Remaining engines** (Dec to Jan) | One proof section each for `movement`, `people-skill`, `code`, `language`, `studio`, `rehearsal` in the pilot courses; then `problem-first` and `seminar` when grade 6 math and ELA sections start | Claude cloud; Gemini for arts, briefed from the same table | About 0.3M each | Phase 1; each subject's section layer | Status `proven`; the day hold can lift subject by subject on Lemay's word |
| **6. Retrofit** (Jan on, lowest grade first) | By the triage rule below | Codex lanes in fill mode; Claude delta or final reads | Guess: 20M to 40M tokens against about 80M for rewriting all; phase 4 replaces the guess | Phase 4; each course's sections re-timed first | Each course's shape debt in debt.csv reaches 0 |
| **7. Pairs and week view** | pairs.csv seeded for K to 5 (about 60 rows); school_year.py warnings; then the week page and print | Claude cloud | 1M to 2M tokens | Day pages shown for a grade | The page builds for one grade with real days |

**Triage rule for written days** (dayshape v2 proposes the class; the day's read confirms it):

| Class | Test | Action |
|---|---|---|
| Leave | Signed off (science K to 3, 328 days), unless class D | Alias-mapped in reports; renamed at its next ripple edit |
| A. Rename | All four invariants met, names differ | Role prefixes and `Show:` lines added in the fix pass before the day's pending final read; no extra read |
| B. Re-time | Parts present, a floor missed | Section plan line first, then the day's minutes and item counts; delta read |
| C. Rewrite parts | I2 or I3 missing | Rewritten from the re-timed section plan; full read |
| D. Re-plan | Wrong engine or blocks (all ELA K to 5 days until blocks exist; a day that is all partner work) | Section plan first, then class B or C |

This keeps the standing call that days are kept and checked, not redone: a day is rewritten only when its read
fails or its section changed above it. Math K gets its planned single re-time pass (class B). The 48 math-4 pilot
days wait for grade 4's own section run.

**Chain order inside every phase:** LESSON-DAY and the kit first, then section plans, then days. A day is never
re-timed ahead of its section plan, and nothing above is edited to fit a day.

## 7. Decisions for Lemay

| # | Fork | My answer |
|---|---|---|
| 1 | Adopt role words plus `Show:` lines as the binding form, in every subject? | Yes. It is the only version a script can check and a teacher can learn once |
| 2 | Adopt the engine table as the end state, with `provisional` engines until each has one passing proof? | Yes |
| 3 | Is a missed I2 or I3 a FIRM read fault on newly written days? | Yes for new days; SOFT on legacy days until their course's retrofit. Share ranges stay SOFT |
| 4 | Start section and day lanes on Dec 18 only if the kit is merged? | Yes. Otherwise spend the pool on shape-free work |
| 5 | Keep the non-core day hold until each subject's engine is proven? | Yes |
| 6 | Interleaving in grade 3+ math now, report only first? | Yes |
| 7 | `problem-first`: allowed in math 6 to 12, capped at 1 in 4 Understanding days, never the default? | Yes. Our teachers are unknown and working from print; explicit is the safer default |
| 8 | Pairings in a shared file, not in unit plans? | Yes |
| 9 | Week view with three presets and a per-course pointer, built after day pages show? | Yes; no free day length |
| 10 | Rename signed-off science K to 3 days now? | No, unless the sample read finds class C or D days there |
| 11 | Ask the grade 2 teacher to review an ELA two-block day and a science run? | Yes. It is the cheapest strong signal we have |

## 8. Risks and what would change the plan

- **Phase 1 slips past Dec 17.** Then decision 4 applies. Writing a week of sections in seven subjects to the math
  slots costs more than an idle section lane.
- **The sample read finds most days in class C.** Then retrofit approaches a rewrite (60M tokens or more), and the
  right move is to retrofit only courses going live and let the rest be rewritten as their grades come up.
- **The sample read finds most days in class A.** Then the wording check was the problem and retrofit is cheap.
- **Teacher feedback.** If a teacher finds `Rotation` unworkable in K or 1, or 25% solo too long in K, change the
  floor in engines.csv; the design absorbs that without a rewrite. If she finds the role words confusing outside
  math, decision 1 is wrong and labels should lead.
- **Role prefixes read stiffly** on arts and PE pages. Fallback: keep roles in the section plan only and let day
  headings be free, at the cost of checking days through their plan.
- **Too many engines.** Seventeen rows is the upper bound. If a proof shows two engines write the same day
  (`language` and `people-skill` are candidates), merge them before binding.
- **Evidence is thin where we chose** (arts, PE, seminar, K to 5 sources and investigations, every share). These
  are sensible defaults, not findings, and no public page should claim otherwise.
- **Codex follows the form, not the intent:** days that carry a `Show:` line with no real check behind it. The
  read brief must ask what the teacher does with what students show.
- **Not rechecked today:** the grade moderator in Sinha and Kapur, and every source marked (m). Open them before
  any figure goes on a public page such as RESEARCH-BASIS.md.

Sources opened today: IES award page for Rohrer et al. 2020 (ies.ed.gov, "Efficacy study of interleaved
mathematics practice"); a TUM clearinghouse summary of Furtak et al. 2012; a university-press summary of Duke et
al. 2021; a foundation blog on Sentance et al. 2019; a teacher newsletter on Marsh et al. 2021. The last four are
secondary. Repository: AGENTS.md, HANDOFF.md, LESSON-DAY.md, COURSE-RUN.md, UNIT-PLAN.md, the subject approach
pages, scripts/dayshape.py, defaults.py, chain.py, school_year.py, frames.csv, the sample days, and today's
`dayshape.py report` and `school_year.py budget`.
