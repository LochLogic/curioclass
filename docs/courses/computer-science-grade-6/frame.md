# Course frame: Computer Science, Grade 6

Course `computer-science-grade-6` (catalog id `cs-k12`), grade 6, one year. Draft frame, 2026-11-25, written on the shape of the kindergarten pilot (docs/courses/computer-science-kindergarten/frame.md and its fix report); the scope and sequence sets the days later.

## The course in brief

- **Units.** 6, in the order the ideas build: programs with memory (programming, where the text view arrives beside
  the blocks and every later device day uses it), models of an algorithm (algorithms, with the careers row, built on
  unit 1's procedures), data with care (data, the four rows grade 7's machine learning needs), learning machines and
  who they serve (algorithms, reusing unit 3's tables as a training set), packets and protection (networks and
  security), and systems, history and choices (systems and society, the year's closer).
- **Days.** 64 course days: 58 in units, 4 for course-level checks (2 after unit 3, 2 after unit 6) and 2 respond
  days (one after each check). Each course-level check takes two lessons: lesson one scores the unit right before it
  in full, standing for that unit's end-of-unit assessment, and lesson two samples earlier units with short new items
  (frame-write.md rule 20); the respond day follows. Two lessons a week of about 45 minutes, 32 weeks: the computer science default for
  grades 6 to 12 (docs/courses/computer-science/STANDARD.md section 2, Cory, Desk q-fix-cs-1), a real elective, so
  course days fall about 2.5 school days apart, spread evenly on either side of the pinned day 38 (scripts/frame.py,
  data/plans/calendar.csv), so course day n falls near week n/2. The 45 minutes hold set-up, clean-up and
  collecting work: a session opens with a retrieval trace or a predict task (three to ten minutes, APPROACH.md "How a
  day opens"), and device sessions keep three minutes at the start to get devices out and open the page and four at the end to save
  or print work and shut devices, so a device session teaches for about 33 minutes. Each unit's days include its end-of-unit assessment and end with a respond
  day, with one shape for a unit that a course-level check follows directly: in units 3 and 6 the check stands for
  the unit's own end-of-unit assessment and the check's respond day is the unit's respond day (the kindergarten
  pilot's pattern). Units 1 to 6 teach on 13, 9, 10, 5, 5 and 8 days, 50 teaching days. Days follow the load of the
  rows: unit 1 owns three device rows, introduces the text view and runs a team program with a draft, written feedback
  and a revision, so it gets 15, the largest; it gives the mid-year check's second lesson by tracing the choice and
  the count-controlled repeat, both met in grade 5, in one session. Unit 6 owns four single unplugged rows (system
  comparison, industry devices, eras, decisions) and gets 8; it gives the year-end check's second lesson by folding
  "who decided and who was affected" into the decision-cases session, since the check's lesson one now scores its
  four ids in a sitting of their own. Unit 5 owns one row and begins one, and gets 7. 58 unit days for 18 rows is
  about 3.2 a row. No unit runs over 25 days, so there are no mid-unit assessments.
- **Check weeks.** The grade 6 core checks fall on school days 59 and 60 (ELA, week 12), 71 and 72 (social studies,
  week 15), 80 (math, week 16), 90 (science, week 18), 109 and 110 (ELA, week 22), 114 and 115 (social studies, week
  23) and 118 (math, week 24), with week 32 the finals week (docs/courses/CALENDAR.md stagger rule 3,
  data/plans/calendar.csv). This course's mid-year check is course days 37 and 38, day 38 pinned (data/plans/course-list.csv `pins`, lead calendar
  pass 2026-11-26) to school day 89 and day 37 falling on school day 87, both in week 18 and off every core and after-core check day (science's
  day 90 is the next day); its respond day is course day 39, school day 92, week 19. The year-end check is
  course days 62 and 63, school days 155 and 158, weeks 31 and 32: day 155 is off every core check day, and day 158 is in the finals week, which may hold every
  subject's year-end check (CALENDAR.md rule 3);
  its respond day is course day 64, school day 160. Overlaps with other after-core
  subjects' check days were settled in the lead's calendar pass (For the lead 1).
- **Standard.** 17 of the 45 MS ids of the 2026 CSTA PK-12 Computer Science Standards, the grade 6 share of the
  middle school band set by the progression (STANDARD.md "Ownership of MS and HS ids", 17/15/13): MS-ALG-PS-02,
  MS-ALG-PS-03, MS-ALG-ML-06, MS-ALG-IM-09, MS-DAT-DC-21, MS-DAT-DC-22, MS-DAT-DC-23, MS-DAT-DC-24, MS-PRO-VD-16,
  MS-PRO-PD-12, MS-PRO-PD-15, MS-SOC-HI-38, MS-SOC-HU-43, MS-SOC-CE-44, MS-SYS-HW-30, MS-SYS-HW-31, MS-SYS-NT-34
  (ALG 4, DAT 4, PRO 3, SOC 3, SYS 3). Two more are begun here and owned in grade 7: MS-DAT-IM-28 (unit 3) and
  MS-SYS-SE-32 (unit 5). Each owned id is taught at the depth its owner row's notes and its boundary statement set,
  in our own words (STANDARD.md "Depth"; the boundaries were read in the source store,
  S:\CurioClass-sources\computer-science\csta-2026-11-21, for this frame and are never copied or quoted), and "What
  students learn" says what is out. Plans cite ids and state each action in a short phrase of our own (STANDARD.md
  "Quoting"); the credit line "Standards: 2026 CSTA PK-12 Computer Science Standards (CC BY-NC-SA 4.0)" goes on any
  day that leans on a statement. Check set: each unit plan checks itself against the computer science bar
  (docs/ADOPTION-BAR-SUBJECTS.md part 5, items 1 to 9) and the lens (docs/agents/lenses/computer-science.md), and
  reads the partial base unit it adapts for order; the "Check set adds" column names what the writer expects that to
  add. Values rule (DESK-ANSWERS 2026-11-12) holds. No Specialty id, and no X + CS id, is claimed. Days outside the
  standards (bar C1): none of its 50 teaching days (64 course days less 4 end-of-unit assessment days, 4 course-level
  check days and 6 respond days).
- **Practices and concept areas.** The Units table's Practices and concept areas column names, for computer science, the concept area each
  unit teaches and the CSTA practices it teaches inside the content, by code and our label (STANDARD.md section 3),
  as bar items 1 and 2 ask. Each unit plan names the practice's day and task. Across the year: CT7 abstract and find
  patterns (units 1 to 5), CT8 build and plan (units 1, 2), CT9 test, debug and refine (units 1 to 4), CT6 define the
  problem (units 2, 5, 6), IC3 explain and give feedback (units 1, 3, 5, 6), IC4 run a project (units 1, 2), IC5 be a
  reliable teammate (unit 1 and every pair session), HCD10 include different users (units 4, 6), HCD11 test and
  refine for use (units 2, 3), HCD12 keep users informed and in control (unit 6), ESR1 weigh who gains and who is
  harmed (units 4, 6), ESR2 respect people and protect their data (units 3, 6). Dispositions are named in the unit
  plans, not here.
- **Blocks to text.** Grade 6 shows blocks and Python text side by side (STANDARD.md "Blocks to text"): every program
  a student reads or writes this year is shown in both views in our own editor, and a student may build in either
  view. Unit 1 introduces the text view with a short program that already holds a loop and a choice (row
  g6-variable-types). Python is named on teacher pages as a subject term; student copy says "the text view".
- **Base text.** Partial: England's open computing curriculum, the Teach Computing Curriculum, archived edition
  (raspberrypi.org/curriculum/archived/key-stage-3, Year 7, resources dated 2023, with 2024 resource updates listed
  on the networks unit page), which its publisher no longer
  maintains; England's current lessons, on Oak National Academy, differ by unit. Year 7 is the grade 6 age (the
  kindergarten pilot maps Year 1 to kindergarten). License: the scout read the Open Government Licence v3.0 "unless
  expressly stated otherwise" on the publisher's terms page; the archived Year 7 pages carry no license line of their
  own (opened 2026-11-25), so each file's license line is read when the store folder is made. Adapted unit by unit and
  rephrased for an American audience (STANDARD.md section 2, Cory 2026-11-16): US spelling, school years named as US
  grades, no money in pounds, no product or company name, our own editor in place of the named block language and the
  named spreadsheet program. Three of its six Year 7 units feed units 1, 3 and 5; its two media units are left out
  (see Source map). Units 2, 4 and 6 are our own. The source's name appears only in a day's credit line, once a day.
  Pending(docs/sources/BASE-TEXTS.md#teach-computing-curriculum): the source store holds no copy of this base, so the
  Source map below rests on the public unit pages (lesson titles and unit overviews, opened 2026-11-25), and each
  adapted lesson's check for third-party images, text and tool screenshots waits on the store folder (For the lead 4).
- **Day kinds.** As docs/GLOSSARY.md (row "teaching day") defines them, in computer science's words (APPROACH.md):
  Understanding is an unplugged or trace session, the first teaching of a construct or idea (be the computer with a
  trace-table, packets on cards, a flowchart built from words, a case sort), a predict-and-watch session that makes nothing (unit 5
  session 3), and a worked session that introduces a new operation, programming pattern or math bridge (unit 1
  sessions 3 and 5, unit 3 session 6). Fluency practices
  previously taught constructs and operations: change a working program, model or table in small checked steps (unit
  1 session 8, unit 2 session 3, unit 4 session 3) plus the retrieval openings; there is no speed target. A session
  that introduces a new operation, programming pattern or math bridge is Understanding, even when students modify a
  working example. Application is a make, design or society session: build a program to a brief, model a new
  algorithm, answer questions of a table, evaluate a technology, or analyze a case with two views (unit 1 sessions 6,
  9 and 11 to 13, unit 2 sessions 4, 7 and 9, unit 3 sessions 7 and 10, unit 4 session 5, unit 5 session 5, unit 6
  sessions 2, 4, 6 and 8). Check is the end-of-unit
  assessment or a course-level check; Respond acts on it by error letter. Inside every unit: understanding before
  modify before make, and no make session before a trace or modify session on the same construct.
- **Evidence.** Daily evidence follows APPROACH.md "The form of daily evidence": an exit ticket on trace days ("what
  happens?", wrong answers by error letter), the program with two or three look-fors and one line "what I tested and
  what I changed" on modify and make days, the paper artifact on unplugged days, a short claim with two dated views on
  society days. Every end-of-unit assessment is a sitting with unseen items, never the unit's own anchor: read and
  trace items plus a short build, debug, model or audit task with look-fors and a paper version. Each owned id has its
  own look-for: a "use" or "develop" id (MS-PRO-VD-16, MS-PRO-PD-12, MS-DAT-DC-23) is met by the student's own
  program or tool steps (MS-DAT-DC-22's viewing part by the student opening a file's properties and using its
  metadata), an "explain", "analyze" or "compare" id by a written answer (MS-SOC-HI-38's comparison across two eras),
  a "hypothesize" id (MS-ALG-ML-06) by the student's own hypothesis, the new inputs they chose, the outputs obtained,
  whether those support it and the revision. MS-PRO-PD-15 is met by unit 1's team program, a product whose draft
  (session 11), written feedback from another team (session 12) and revision with the team's reflection (session 13)
  are counted in the unit's days before it is scored. Units 3 and 6 are assessed in the
  course-level check that follows them (Days). No score comes from a session that first teaches a row. The respond
  day reteaches by error letter and repeats the missed item in a new form.
- **Devices.** One device per pair is the default on a device day, never needed per student; pairs keep driver and
  navigator roles that switch at the halfway signal. Unit 1's team sessions 11 to 13 run teams of four on one device, with
  driver, navigator, tester and recorder rotating every eight minutes (the named exception for teams of four) (on paper the recorder writes and the same
  rotation holds). Device days: unit 1 sessions 2, 3, 5, 6, 8, 9 and 11 to 13 (our
  editor), unit 2 session 6 (a given program run on the test inputs), unit 3 sessions 3 and 5 to 7 and 10 (file
  properties, the table tool), unit 4 sessions 2 and 3 (a toy classifier in the page), unit 5 session 3 (a toy network
  in the page, one screen allowed), unit 6 session 4 (a toy sensor and controller loop, one screen). That keeps at
  least one unplugged session in every unit (APPROACH.md, Pacing). Every device day is written four ways
  (STANDARD.md "Devices and rooms"): one device per pair, a few devices at stations with the other pairs on the paper
  version, one screen with a student at the device for each step, or no device. Codes that need a device to be met in
  full: MS-DAT-DC-23 (a computational tool), the viewing-tool part of MS-DAT-DC-22 (viewing a file's metadata),
  MS-ALG-ML-06 (observing a real model's outputs) and the shared digital tool part of MS-PRO-PD-15. On the no-device
  path those days teach the idea in full on paper (a printed table sorted and filtered by hand, a printed properties
  panel, a hand-sorting card model, one shared paper program) and the course record marks the id "part met without a
  device"; the course never says it was met. MS-PRO-VD-16 and MS-PRO-PD-12 are met in full on paper: programs written
  in the text view on paper, traced with a trace-table and checked by a partner.
- **Paper path.** Every session runs on paper: trace-tables, programs printed in both views, flowchart and
  pseudocode templates, printed tables, packet cards and case cards. No tool asks for a student account, stores a
  student's name or sends anything off the device; work is saved on the device or printed (STANDARD.md "Privacy and
  safety").
- **Reading level and vocabulary.** Grade 6 readers; code read alone is twenty lines at most (APPROACH.md, Supports),
  and every error message is plain words we write. Each unit names five to eight words taught in depth, with the
  everyday words that have a computing meaning taught as two meanings (string, run, call, model, filter, packet). The
  word variable is taught as a named box that holds one value at a time, and its math meaning is named beside it
  (Cross-subject); assignment is read "score becomes score plus 1", never "score equals score plus 1". Sentence frames:
  "First the program ___, then it ___", "I predict ___ because line ___ says ___", "I am filtering ___ so that ___". A
  student may answer a trace in numbers, arrows or the home language.
- **Swap or leave out.** STANDARD.md section 3 lets a school swap or leave out a named unit for its community's
  reasons. Unit 4 may be left out (machine learning is ground some communities ask to skip): MS-ALG-ML-06 and
  MS-ALG-IM-09 are then not claimed that year, the family note names them, and grade 7's g7-pick-approach,
  g7-improve-training-data and g7-examine-algorithm-harm open with a readiness check in place of their retrieval. Days 40 to 46 then stay in the calendar for the school's own use, so units 5 and 6 and the pinned checks do not move, and the year-end check's two unit 4 items are swapped (Course-level checks).
  Unit 6's decision case set (sessions 7 and 8) may be swapped for another set of cases on the same id, not left out,
  since it carries two of the three society ids and the year-end check; society is still met through MS-SOC-CE-44
  in unit 2. Units 1, 2, 3 and 5 carry the models and the data rows the later units and grade 7 use and are not
  swapped or left out.
- **Safety.** No lab or field work, so no laboratory or field safety guide applies. Unit 5's packet game runs in a
  cleared room: students walk (no running), routes keep clear of desks and cords, and a student who cannot walk the
  route passes cards from a seat as a fixed router. Device cords stay behind the table. The scope and sequence copies
  these lines into each packet-game and device day.
- **Costs.** Provisional, for a class of 30, beyond the school's own devices: unit 1 $5 (printed programs in both
  views, trace-tables, the team rubric and feedback checklist), unit 2 $3 (flowchart and pseudocode templates, test
  tables, worker case cards), unit 3 $4 (printed tables and properties panels for the paper path, the messy table),
  unit 4 $3 (sorter card sets, screen printouts for the design audit), unit 5 $5 (eight sets of packet cards,
  masking tape for the routes, code cards), unit 6 $4 (system and device cards, the era source pack, case cards),
  about $24 in all.
- **Sensitivity reads.** Every unit gets the fresh sensitivity agent's read (docs/pipeline/briefs/sensitivity-read.md);
  no outside reader is planned (Cory, 2026-11-14). Unit 3 touches personal data (invented profile cards, metadata a
  device adds without asking), unit 4 has disability and language content (who a design leaves out, users with
  disabilities, multilingual users) and a classifier that fails for some inputs, and unit 6 touches online choices
  (sharing a private photo) and the history of who shaped computing, including women and Black mathematicians whose
  work was long uncredited. Before it reads, the agent studies a starting pack: the Autistic Self Advocacy Network's
  "Identity-First Language" page (autisticadvocacy.org/about-asan/identity-first-language/), one community's own
  account, not taken as every community's; the National Center on Disability and Journalism's Disability Language
  Style Guide (ncdj.org/style-guide/); NASA's own biography pages for the mathematicians unit 6 names
  (nasa.gov, Dorothy Vaughan); and the Federal Trade Commission's children's privacy guidance
  (ftc.gov, as of the scope's date) for unit 3's and unit 6's privacy cases. The agent widens the pack to the brief's
  five sources, two of them owned by the communities the units show, and records them. It then checks that unit 3
  session 4 and unit 6 sessions 7 and 8 carry health's "If a student tells you something" steps word for word
  (docs/courses/health/APPROACH.md; APPROACH.md, Sensitive ground), and that no session asks about a student's own
  data, devices, accounts or family. The course's checks get the answer-key agent's read. No unit is hands-on in the
  laboratory sense, so no safety agent read is planned beyond the Safety lines above, which the sensitivity read
  confirms are on each day.

## Seams

### Picked up from Grade 5 computer science

Every row here assumes a grade 5 row, the year before, so each opens as a three-minute retrieval task inside the
session that first uses it (frame-write.md rule 16), never as a readiness check or a reteach. No grade 6 row assumes a row from
grade 4 or earlier directly. The last use of each row is grade 5 computer science
(docs/courses/computer-science-grade-5/frame.md), at the unit and days named below; its handoff table names the same
grade 6 rows.

| Grade 5 row | Grade 5 unit | What it hands on | Row here | Unit here | How it opens |
|---|---|---|---|---|---|
| g5-variables-use | 3 (days 11 to 17) | A variable stored, compared and changed, traced in a trace-table | g6-variable-types | 1 | Retrieval: trace a five-line score program on paper, session 1 |
| g5-remix-program | 3 (days 11 to 17) | A working program modified and combined with part of another, credited in a comment | g6-procedures | 1 | Retrieval: what does this remixed part do, and where is its credit? Session 7 |
| g5-team-project | 3 (days 11 to 17) | One component each of a shared program, with a description another student could use | g6-inclusive-collab | 1 | Retrieval: read a partner's component note and say where it goes, session 10 |
| g5-visual-algorithm | 2 (days 6 to 10) | A flowchart that starts on an event, repeats and decides on a variable | g6-model-algorithm | 2 | Retrieval: trace one input through a given flowchart, session 1 |
| g5-visual-algorithm; g5-systematic-debug | 2 (days 6 to 10); 3 (days 11 to 17) | The flowchart, and three debugging strategies with a test-table | g6-verify-algorithm | 2 | Retrieval: which strategy finds this bug, three cards, session 5 |
| g5-professionals | 5 (days 27 to 32) | What a designer, a programmer, a tester and a user each add to a team | g6-careers-ct | 2 | Retrieval: match four roles to four jobs on a tool, session 8 |
| g5-collect-tools | 4 (days 20 to 24) | Data of more than one type collected with a tool and organized in a table | g6-precision-metadata; g6-sort-filter-tool | 3 | Retrieval: name the type of each column of a given table, session 1 |
| g5-data-benefits-risks | 4 (days 20 to 24) | A benefit-risk-chart for a technology that uses collected data | g6-data-about-people | 3 | Retrieval: one benefit and one risk for a route planner, session 4 |
| g5-variability | 4 (days 20 to 24) | How much values differ, outliers and where differences come from | g6-data-quality | 3 | Retrieval: mark the outlier in a short column and give a cause, session 8 |
| g5-train-model | 4 (days 20 to 24) | A small classifier trained and tested on new examples | g6-ml-hypothesis | 4 | Retrieval: why did the class's grade 5 sorter get this example wrong? Session 1 |
| g5-human-centered | 2 (days 6 to 10) | Four design ideas found in a given technology | g6-hcd-evaluate | 4 | Retrieval: name the design idea each of three screen features shows, session 4 |
| g5-network-parts | 1 (days 1 to 5) | The parts of a wired and wireless network on a network-diagram | g6-packets | 5 | Retrieval: label four parts of a network-diagram, session 1 |
| g5-cia-triad | 1 (days 1 to 5) | The three needs of protecting information as a triangle | g6-cia-practice | 5 | Retrieval: one story per side of the triangle, session 4 |
| g5-hardware-software | 1 (days 1 to 5) | The four-part system-diagram: input, processing, storage, output | g6-compare-systems; g6-devices-industry | 6 | Retrieval: place four parts of a saving-a-note task on the diagram, session 1 |
| g5-who-included | 5 (days 27 to 32) | Cases where leaving a group out or including it shaped a tool, on a timeline | g6-computing-eras | 6 | Retrieval: one included and one left-out case placed on the timeline, session 5 |
| g5-use-or-not | 5 (days 27 to 32) | When a computing technology is the right tool, on a benefit-risk-chart | g6-human-decisions | 6 | Retrieval: right tool or not, three task cards, session 7 |

Blocks to text: grades 3 to 5 used block programs with a text view of the same program (STANDARD.md "Blocks to text"),
so unit 1's side-by-side view is a step up, not a new idea; the lens's "text code with no bridge" is met by unit 1
sessions 1 to 3, which read text beside blocks before any student writes text.

### Handed on to Grade 7 computer science

| This course hands on | Unit here | Row that picks it up | What it does with it |
|---|---|---|---|
| g6-variable-types: variables of three types in both views, the text-program introduced | 1 | g7-design-with-variables; g7-analyze-code; g7-lists | An algorithm designed with variables of more than one type; a twenty-line text program's parts marked; a list as a box with numbered slots |
| g6-procedures: repeated code replaced by a named procedure and its calls | 1 | g7-analyze-code; g7-reference-docs | Procedures marked in a text program; a function found and used from a reference page |
| g6-inclusive-collab: a team program with roles, an agreement, feedback and reflection | 1 | g7-collab-text | Peer code review of short text programs with a kind, specific checklist |
| g6-model-algorithm: a given algorithm modeled as a flowchart and as pseudocode, with a procedure call | 2 | g7-design-with-variables; g7-pick-approach | Students design their own algorithm in both models; choose step-by-step, rule-based or learned approaches |
| g6-verify-algorithm: test inputs chosen and a test-table of expected against traced results | 2 | g7-test-refine | A program tested with a planned test-table, bugs fixed one at a time and logged |
| g6-careers-ct: computational thinking in workers' problems, written as pseudocode lines | 2 | g7-automation-work | Jobs changed by automation: tasks replaced, jobs created, what workers learned |
| g6-precision-metadata: precision, granularity and metadata, and what each lets a question answer | 3 | g7-personal-data | Benefits and risks of personal data and metadata, with ownership, privacy and sovereignty |
| g6-sort-filter-tool: a table sorted, filtered, grouped and summarized with a tool | 3 | g7-viz-choices; g7-sort-filter-groups | The same table graphed three ways; the same moves on a fifty-row table |
| g6-data-quality: options for a data quality problem and what each does to the answer | 3 | g7-improve-training-data | A classifier improved by refining its training examples |
| g6-data-about-people: a first look at what a record about a person holds, on invented cards | 3 | g7-personal-data | MS-DAT-IM-28 owned in full |
| g6-ml-hypothesis: a hypothesis for how a classifier decides, tested with chosen examples | 4 | g7-pick-approach; g7-improve-training-data | When a learned approach fits; training data built and improved |
| g6-hcd-evaluate: design principles marked present or missing in a technology, with evidence | 4 | g7-examine-algorithm-harm | Everyday algorithms examined for benefit and harm with two views |
| g6-packets: a message split into packets, encoded, routed and rebuilt, with loss and its causes | 5 | g7-internet-resilience | Trace a surviving path after a transit node or link is removed, or mark the destinations cut off |
| g6-cia-practice: problems sorted to the side of the triangle they hurt | 5 | g7-cia-effects | MS-SYS-SE-32 owned: the effects of ignoring a side |
| g6-compare-systems: two systems compared for users, requirements and impacts of each kind | 6 | g7-access-differences; g7-system-requirements | Access to one system by ability, internet, language, cost and place; requirements written for a budget |
| g6-devices-industry: industry devices on system-diagrams with their jobs | 6 | g7-access-differences | Who can and cannot reach a system |
| g6-computing-eras: who shaped three eras of computing, and how they interacted | 6 | g7-impact-history | One technology's intended and unintended effects |
| g6-human-decisions: the ethical and social consequences of people's choices in using and designing computing | 6 | g7-when-to-use-ai | When AI or another emerging technology suits a task |

Every hand-on above is answered by that row's assumes in data/progressions/computer-science.csv. Grade 6 is the year
before grade 7, so each grade 7 row above opens as a retrieval task inside its first day, except where unit 4 was
left out (Swap or leave out).

## Models carried

| Model | Where it comes from | Introduced or first used here | Used again here |
|---|---|---|---|
| block-program | Grades K to 5 (g5-remix-program, model_out) | Unit 1 session 1: the blocks view of each program, as review | Units 1 and 2 (every program shown in blocks beside text) |
| block-and-text-view | Grades 3 to 5 (g5-remix-program, g5-team-project, model_out) | Unit 1 session 2: the same program in blocks and in the text view, side by side in our editor | Unit 1 (every device session), unit 2 session 6, unit 4 session 2 |
| text-program | New in grade 6 (g6-variable-types, model_out) | Unit 1 session 2: the text view read line by line beside the blocks | Unit 1 (procedures and the team program), unit 2 (pseudocode compared with the text view), the mid-year check |
| named-box | Grade 5 (g5-variables-use, model_out) | Unit 1 session 1: a box with a name that holds one value of one type at a time | Unit 1 (sessions 3 to 6), unit 2 (variables in a flowchart where the logic needs them) |
| trace-table | Grade 5 (g5-variables-use, g5-systematic-debug, model_out) | Unit 1 session 1: one column per variable, one row per line run | Units 1 and 2, both course-level checks |
| flowchart | Grade 5 (g5-visual-algorithm, model_out) | Unit 2 session 1: a loop, a choice and a call to a named procedure | Unit 2 (sessions 2 to 7), the mid-year check |
| pseudocode | New in grade 6 (g6-model-algorithm, model_out) | Unit 2 session 2: plain-language lines, indented, built from the flowchart line by line | Unit 2 (sessions 3, 4 and 9, g6-careers-ct writes pseudocode lines) |
| test-table | Grade 5 (g5-systematic-debug, model_out) | Unit 2 session 5: typical, smallest, largest and should-fail inputs, expected against traced; first used as review in unit 1 session 6 | Unit 2 (sessions 6 and 7), unit 4 session 3 (a hypothesis tested), the mid-year check |
| data-table | Grade 5 (g5-collect-tools, model_out) | Unit 3 session 1: one record a row, one attribute a column, metadata in a header | Unit 3 (all sessions), unit 4 (the classifier's training set shown as a table) |
| data-visualization | Grade 5 (g5-variability, model_out) | Unit 3 session 7: a summary chart made by the tool from a grouped table | Unit 3 session 10 (two cleaning options charted side by side) |
| benefit-risk-chart | Grades 2 to 5 (g5-data-benefits-risks, g5-human-centered, g5-use-or-not, model_out) | Unit 3 session 4: who gains and who is at risk from a profile record | Unit 4 sessions 4 and 5 (the design audit), unit 6 sessions 7 and 8 (decision cases) |
| training-set | Grade 5 (g5-train-model, model_out) | Unit 4 session 2: the toy classifier's labeled examples, shown as a table | Unit 4 session 3, the year-end check (sampled) |
| network-diagram | Grade 5 (g5-network-parts, model_out) | Unit 5 session 1: devices, links and routers drawn for the packet game | Unit 5 (sessions 2, 3 and 5) |
| packet-strip | New in grade 6 (g6-packets, model_out) | Unit 5 session 1: numbered packet cards with a header and a part of the message in ones and zeros | Unit 5 (sessions 2, 3 and 5), the year-end check (sampled) |
| cia-triangle | Grade 5 (g5-cia-triad, model_out) | Unit 5 session 4: three cases sorted to the side they hurt | Unit 5 session 5 (a lost packet as an availability problem), unit 6 session 7 (a shared private photo as a confidentiality problem, as review) |
| system-diagram | Grade 5 (g5-hardware-software, model_out) | Unit 6 session 1: input, processing, storage and output for two systems | Unit 6 sessions 2 to 4, the year-end check |
| timeline | Grades K to 5 (g5-who-included, model_out) | Unit 6 session 5: three eras and today, with the actors who shaped each | Unit 6 session 6, the year-end check |

Sixteen go on to grade 7; block-and-text-view ends here, since grade 7 writes in the text view with blocks only as a stand-in (block-program).

## Units

| # | Unit and compelling question | Days | Skills | Owned standards | Practices and concept areas | What students learn | Why this unit, here | Check set adds | Sensitive topics and teacher notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Programs with memory. *How does a program remember, change and reuse what it knows, and how do we build one as a team?* Anchor: a short rain-gauge program shown in blocks and in the text view, which keeps a running total of a week of readings and says when a day was the wettest so far | 15 | g6-variable-types; g6-procedures; g6-inclusive-collab | MS-PRO-VD-16; MS-PRO-PD-12; MS-PRO-PD-15 | Concept area: programming. Practices: CT7 (a procedure as a reusable part); CT8 (plan the program before building it); CT9 (test with a test-table, change one thing, retest); IC4 (a team agreement, shared goals and checkpoints); IC5 (driver and navigator roles that switch on the timer); IC3 (written feedback to another team) | Session 1 (unplugged): be the computer on a paper program in both views; a variable is a named box that holds one value of one type at a time: a number, a string of text, a true or false value (Boolean); assignment read "becomes". Session 2 (device): our editor shows blocks and the text view side by side; a worked program is traced, then run; values stored and read back. Session 3 (device, worked then modify; first teaching): change and combine values (add to a number, join two strings, flip a Boolean); a typed "5" and the number 5 are not the same, shown by a quick error, and one value converted to another type. Session 4 (trace): a choice that reads a variable (if the total is over 20, if raining is true) and a count-controlled repeat that updates a variable each time round, both met in grade 5 and now traced row by row in both views. Session 5 (device, worked then modify; first teaching of the patterns): the anchor modified to count rainy days, track the largest and smallest reading and count down a timer (increment, decrement, running total, maximum and minimum, counting). Session 6 (device, make): pairs build a short program to a brief (a plant-watering log or a game score with a bonus rule) with three look-fors and a three-input test-table as review. Session 7 (trace, paper): a program with the same four lines written three times beside the version with one named procedure and three calls; a bad name and a good name. Session 8 (device, modify): fill the blanks in a procedure version, then replace repeated code in a second program with calls. Session 9 (device, make): find the repeated or grouped steps in a given program, make a procedure, call it, and write two lines on how it helps (less repeated code, one place to update). Session 10 (unplugged): the team agreement (every idea heard, everyone types, roles switch), feedback frames, and the team's plan on paper with each member's idea recorded. Sessions 11 to 13 (device, make; teams of four on one device, roles rotating every eight minutes): the team program to a brief (a class garden helper with variables of two types, a choice, a repeat and a procedure), drafted, given written feedback by another team with the checklist, revised and retested; the team writes who spoke, who typed and what they changed. Out: no lists or other collections (grade 7's g7-lists), no procedures with parameters or return values (high school's g9-optimize-procedures), no professional syntax beyond what the editor shows, no formal team methods. End-of-unit (day 14): unseen items: trace a program with a number, a string and a Boolean; predict a choice on a variable; finish a running-total trace; spot a type error; rewrite a repeated block as a procedure on paper, name it and say one way the new version is clearer or easier to reuse; a short build or debug task in the editor (paper version); the team program is scored from its revised version (session 13) against the rubric, with the reflection; respond day 15. Tools: our own editor (blocks and text view side by side, step-through trace, stated tests with "yes" or "not yet" per look-for; job: build, trace and test every program; tool ask for TOOL-ASKS.md). Curio Class writes: the anchor and every worked, blank-filled and buggy program in both views with tested solutions, trace-table sheets, the team brief, rubric and feedback checklist | First because every later device day runs in this editor and reads the text view, and the progression orders g6-variable-types (it introduces the text-program) before g6-procedures and g6-inclusive-collab, which use it, and g6-procedures before unit 2's g6-model-algorithm, which calls a procedure. The team program closes the unit because it needs variables, a choice, a repeat and a procedure together. Weeks 1 to 8. Base: archived Year 7 block-language programming part I, lessons 1 to 6, and part II, lesson 7 (Source map) | Candidate: kept, the partial base's operators lesson as the comparison and joining steps inside session 3, zero added days | Pairs are assigned, not chosen, and roles switch on the timer so no student holds the keyboard all period; feedback names the program, never the person. The brief's data are about things (rain, plants, a game), never a student. Devices: cords behind the table. Agent reads: sensitivity. |
| 2 | Models of an algorithm. *How can we show what an algorithm does, test it for given inputs, and see the same thinking in people's jobs?* Anchor: a library book-return routine written as a paragraph of words, which the class must turn into something a new helper could follow without asking | 11 | g6-model-algorithm; g6-verify-algorithm; g6-careers-ct | MS-ALG-PS-02; MS-ALG-PS-03; MS-SOC-CE-44 | Concept area: algorithms and design, with computing and society (careers). Practices: CT7 (the same algorithm in two models); CT8 (follow a template before modeling alone); CT9 (test inputs that might break it); HCD11 (refine the algorithm when a test fails); CT6 and IC4 (how workers break a problem into parts) | Session 1 (unplugged): the anchor's words turned into a flowchart with a loop (for each book), a choice (late or not) and a call to a named procedure (shelve the book), using unit 1's procedures; the three control structures named. Session 2: pseudocode introduced, built from the flowchart line by line, indented under each loop and choice. Session 3 (modify): a model with one wrong step against its words; trace one input through both models and fix the model that disagrees. Session 4 (make): model a new given algorithm (a recycling sort or a school bell schedule) both ways with the class template. Session 5 (unplugged): verify: choose test inputs (a typical case, the smallest, the largest, one that should fail), fill a test-table of expected against traced results. Session 6 (device): a given sorting program and a shape-drawing program in the editor run on the chosen inputs; a mismatch sends the student back to the algorithm, not the code. Session 7 (make): verify a given algorithm with a hidden fault and find the input that exposes it. Session 8: workers in four careers (a nurse planning medicine rounds, a farmer planning water by field, a builder planning a frame, a musician arranging a repeated chorus) and the problem each solves; students find the abstraction, the decomposition and the pattern in each, and the parallel with how they planned unit 1's programs. Session 9 (make): each student picks one worker case and writes its steps as pseudocode lines. Out: no designing an algorithm from nothing (grade 7's g7-design-with-variables), no efficiency, proof or comparison of algorithms, no converting pseudocode into running code, no professional notation. End-of-unit (day 10): model an unseen algorithm as a flowchart and as pseudocode (one loop, one choice, one procedure call); build a test-table for an unseen algorithm and say whether it is accurate; analyze a new worker case for two computational thinking moves; respond day 11. Tools: our own editor (job: run the given programs on the students' test inputs, session 6). Curio Class writes: the anchor routine and the new algorithms in words, the flowchart and pseudocode templates, the test-table sheets, the four worker cases drawn from the Bureau of Labor Statistics Occupational Outlook Handbook (bls.gov/ooh, job duties as of the scope's date) | After unit 1 because the flowchart calls a named procedure, which g6-procedures teaches first, and pseudocode is read beside unit 1's text view. Verify follows model because the test-table is filled against a model. Careers comes last because g6-careers-ct writes pseudocode lines, which g6-model-algorithm introduces. Weeks 8 to 13. Our own (the partial base's Year 7 has no flowchart or careers unit) | Candidate: kept, the verify sessions' sorting and shape examples as the boundary's own kinds of algorithm, zero added days | Worker cases show many kinds of work, rural and town, without ranking them; no student is asked about a family member's job, and a student's own offer is welcome. Agent reads: sensitivity. |
| 3 | Data with care. *What can a table tell us, what does it hide, and what do we do when it is messy?* Anchor: two weather logs of the same school week, one recorded each hour to the tenth of a degree and one once a day to the whole degree, and one question only one of them can answer | 10 | g6-precision-metadata; g6-sort-filter-tool; g6-data-quality; g6-data-about-people | MS-DAT-DC-21; MS-DAT-DC-22; MS-DAT-DC-23; MS-DAT-DC-24 | Concept area: data and analysis. Practices: CT7 (which detail a question needs); IC3 (say why each tool step helps the question); CT9 and HCD11 (try a cleaning option, check what it did); ESR2 (data about people kept invented and private) | Session 1 (unplugged): precision (how exact a value is) and granularity (how often or how finely it is recorded), with the anchor; at one time point a whole-degree and a tenth-degree reading are compared against a supplied reference reading, then, with the rounding held fixed, an hourly and a by-the-minute log are compared on a short afternoon peak; what each log can answer, how each affects accuracy (the whole-degree log rounds 20.4 to 20; the once-a-day log misses the afternoon high), what it costs to store (cells counted), and when more matters (a hospital monitor against a casual step count, told as a case, no student data) (MS-DAT-DC-21). Session 2 (unplugged): metadata is data about data (who, when, where, what unit); a table with and without its header; a question that cannot be answered without the metadata (MS-DAT-DC-22). Session 3 (device): the properties of a supplied photo of a school plant, where the time and place were added without anyone typing them; metadata can be collected without our knowing. Session 4 (unplugged): a first look at what a record about a person holds beyond what they typed, on invented profile cards; who might want it and for what, one benefit and one risk on a benefit-risk-chart; MS-DAT-IM-28 is begun here and owned in grade 7 (g7-personal-data). Session 5 (device, worked): a supplied structured table of school garden and weather records in the table tool, sorted and filtered in a worked example. Session 6 (device, worked then modify; first teaching of the summaries and the average bridge): group and summarize: count, total, smallest, largest and average (the total shared out evenly), each step explained in an "I am ___ so that ___" sentence. Session 7 (device, make): pairs answer three questions of the table and make one summary chart (MS-DAT-DC-23), then meet a fourth question the table's granularity or missing header cannot answer and say which recording or metadata would answer it and at what storage cost (MS-DAT-DC-21 and MS-DAT-DC-22 applied before they are scored). Session 8 (unplugged): a messy table (a missing value, a duplicate row, an impossible number, two spellings of one thing, a date in the wrong form) and the cause of each (a skipped reading, a typing slip, a faulty sensor). Session 9 (unplugged): the options for each problem (remove the row, fill with a typical value, reformat, ask again, leave as is), what each does to the answer, and how removing rows can leave one group out (MS-DAT-DC-24). Session 10 (device or paper, make): two options tried on a copy of the table and the answers compared; no option is marked the correct one. Out: no collecting data at several precisions (shown by the teacher), no metadata formats or hand-editing metadata, no cleaning in the tool-use sessions, no large data sets, no automatic error finders, no real personal data. End-of-unit: the mid-year course-level check (days 37 and 38; lesson one, day 37, scores this unit) stands for it. Tools: a table tool in the page (a spreadsheet-style grid that sorts, filters, groups and summarizes; job: answer questions of a structured table; tool ask for TOOL-ASKS.md); file properties on the school device or a printed panel. Curio Class writes: the two weather logs, the garden and weather table (invented for practice), the photo and its printed properties panel, the invented profile cards, the messy table and its option cards | After unit 2 because the table tool's steps are read as an algorithm (sort, then filter, then group) and test-table habits carry into checking a cleaning option. Before unit 4 because the progression puts all four data rows before grade 7's training-data row, and unit 4 shows its classifier's training set as a table. Its sort and summarize sessions fall in weeks 15 and 16, before math grade 6 unit 8 (see Cross-subject). Weeks 13 to 17, with the mid-year check in week 18. Base: archived Year 7 spreadsheets unit, lessons 1 and 4 for sessions 5 to 7; the sort, filter, group and average steps are ours (Source map) | Candidate: kept, the partial base's data-master lesson's summary functions as session 6's summaries, zero added days | Profile cards are invented and say so; no student enters or is asked for their own data, devices or accounts. The hospital monitor case is a told example. Session 4's teacher page carries health's "If a student tells you something" steps word for word. Agent reads: sensitivity (the FTC privacy guidance in the starting pack). |
| 4 | Learning machines and who they serve. *How does a machine decide, and who does a design work for?* Anchor: a sorter in the page that labels every striped leaf picture "oak", and a class that has to work out why | 7 | g6-ml-hypothesis; g6-hcd-evaluate | MS-ALG-ML-06; MS-ALG-IM-09 | Concept area: algorithms and design (machine learning; impacts of algorithms and design). Practices: CT7 (the pattern a model seems to use); CT9 (test the hypothesis, revise it); HCD10 (users who meet a design differently); ESR1 (who a design helps and who it leaves out) | Session 1 (unplugged): the teacher sorts picture cards by a hidden rule; students watch inputs and outputs, write a hypothesis for the rule and test it with cards they choose. Session 2 (device): a small trained classifier in the page with its training set shown as a table; students note its outputs on given pictures and write a hypothesis about which features it uses. Session 3 (device, modify): each pair chooses new examples to test its hypothesis, records results in a test-table and revises the hypothesis; the model is a rule learned from data, not a mind (MS-ALG-ML-06). Session 4 (unplugged): human-centered design principles as a checklist: empathy, accessibility, user needs, fairness, sustainability, accountability; how a multilingual user, a user with a disability and a user with slow or no home internet would meet the same technology. Session 5 (make): pairs evaluate an existing technology the class knows from printed screens (the school library catalog page or a bus timetable page, made generic) and the session 2 sorter, marking each principle present or missing with evidence and suggesting one improvement (MS-ALG-IM-09). Out: no explaining how a model works inside, no training or improving a model (grade 7's g7-improve-training-data), no formal user research, usability testing or accessibility standards, no designing a full technology. End-of-unit (day 6): from an unseen classifier's outputs, write a hypothesis, choose new inputs to test it, run them in the page (or, on paper, draw their outputs from a sealed card set, part met without a device), record whether the outputs support the hypothesis and revise it if needed; from unseen screens of a technology, mark two principles present or missing with evidence and name the user most affected; respond day 7. Tools: a toy classifier in the page (picture inputs, its training set visible, labels out; job: give outputs to reason from). Curio Class writes: the hidden-rule card set, the leaf and shape pictures and the training set (invented for practice), the printed generic screens | After unit 3 because the training set is read as a data table and its quality is unit 3's question; before grade 7, which assumes g6-ml-hypothesis for both g7-pick-approach and g7-improve-training-data. The design audit sits with the classifier so the sorter's failures become evidence of a design missing users. Weeks 19 to 23. Our own (the partial base's Year 7 has no machine learning unit) | Candidate: kept, a second sorter whose training set has few examples of one kind, as an extension on session 3, zero added days | Disability and language: talk is about what a design lets a person do, never about a classmate; use the wording the sensitivity read settles from its pack. No faces, voices or pictures of people go into the classifier. Some homes have slow or no internet: no student is asked about home access. Agent reads: sensitivity (the starting pack in Sensitivity reads first). |
| 5 | Packets and protection. *How does a message cross a network in pieces, and what keeps the information safe?* Anchor: a forty-word message that must cross the room, but each runner may carry only five words | 7 | g6-packets; g6-cia-practice | MS-SYS-NT-34 | Concept area: systems and security (networks; security). Practices: CT6 (what each packet must carry to arrive); CT7 (the packet-strip as a model of the trip); IC3 (explain the trip to a partner) | Session 1 (unplugged): the anchor message cut into numbered packet cards, each with a header (to, from, number) and its part of the message in ones and zeros from a supplied code card; students act as routers and send packets by different routes on the taped room network-diagram; the receiver rebuilds the message by number. Session 2 (unplugged): a packet is lost and the receiver asks again; causes of loss (a crowded link, interference, a broken part) and ways to lessen it (send again, take another route); the packet-strip drawn. Session 3 (device, one screen allowed): a toy network in the page sends a message, shows packets taking different routes and drops one when a link is crowded. Session 4 (unplugged): three short cases sorted to the side of the cia-triangle each hurts (a grade list sent to the wrong people, a score changed on the way, a school site that will not load); MS-SYS-SE-32 is begun here and owned in grade 7 (g7-cia-effects). Session 5 (make): pairs model a new message's trip for a given scenario with a loss, on a packet-strip and a network-diagram, and explain what the numbers and the resend are for and which side of the triangle a lost packet hurts. Out: no protocol names or detail, no configuring real routers or other hardware, no conversion of numbers to binary by hand (the code card does it), no effects of ignoring the triangle (grade 7), no scanning or testing of a real network. End-of-unit (day 6): model an unseen scenario's packets from send to rebuild, name a cause of a loss shown and one way to lessen it, sort one new case to the triangle; respond day 7. Tools: a toy network in the page (nodes, links and packets, a crowded-link switch; job: watch packets route and drop). Curio Class writes: the packet cards and code card, the room network-diagram, the triangle cases, the scenario sheets | After unit 4 so the year's two security and networking rows sit together and run in weeks 23 to 26, beside science grade 6 unit 5's digital signals (see Cross-subject); the progression puts g6-packets before grade 7's g7-internet-resilience. The triangle practice follows packets because a lost packet is an availability case. Base: archived Year 7 networks unit, lessons 3 to 5; session 4's triangle cases are ours (Source map) | Candidate: kept, the partial base's performance lesson as session 2's loss causes, zero added days | Walking routes: clear paths, no running, cords away; a student who cannot walk the route is a fixed router. Security cases use toy systems and invented schools, never a real school or home network. Agent reads: sensitivity. |
| 6 | Systems, history and choices. *Who shapes computing, and what follows from the choices people make with it?* Anchor: two systems that do the same job, a library kiosk and a home tablet, and a family and a library that each need one | 8 | g6-compare-systems; g6-devices-industry; g6-computing-eras; g6-human-decisions | MS-SYS-HW-30; MS-SYS-HW-31; MS-SOC-HI-38; MS-SOC-HU-43 | Concept area: systems and security (hardware and software), with computing and society (history; humans and computing). Practices: HCD10 (users with different needs); HCD12 (who is kept informed and in control of a system or a choice); CT6 (break a device's job into input, processing, storage, output); IC3 (explain a comparison); ESR1 and ESR2 (who gains and who is harmed by a choice; respect for others' data) | Session 1 (unplugged): the anchor's two systems compared on a system-diagram by features and requirements (storage, connectivity, accessibility features) and user needs (portability, cost, battery life), with one impact of each kind: societal (the cost gap between homes), environmental (energy use and discarded devices) and ethical (privacy on a shared kiosk). Session 2 (make): groups choose a system for an invented user and justify it, naming impacts of two different kinds and saying which kind each is (MS-SYS-HW-30). Session 3: computing devices in industries (a farm soil sensor, a factory arm, a hospital monitor, a store checkout, a car's control unit) on system-diagrams with input, processing, storage, output and any mechanical part; each student chooses an industry and a device from the set to study. Session 4 (one screen or cards, make): a toy greenhouse sensor, controller and fan loop in the page; students describe their chosen device's function and the task or problem it serves (MS-SYS-HW-31). Session 5 (unplugged): three eras and today on a timeline (counting machines, room-sized computers, personal and networked computers, computing now), with who shaped each by designing, funding, regulating and using it: an individual, a community, an organization, a government; their motivations and how they influenced one another. Picks: the Social Security Administration's punched-card records of the 1930s and its move to electronic computers in the 1950s (ssa.gov history pages; from memory, Pending(browser check: ssa.gov/history returned 403 to an automated read, 2026-11-26)), Dorothy Vaughan, who led the West Area Computing unit of mathematicians computing by hand for NASA's predecessor from 1949, was the agency's first African-American manager, and became an expert programmer in the language used on its electronic computers (nasa.gov biography, opened 2026-11-26), the network a US defense research agency funded (darpa.mil), and today's public library computer access (imls.gov reports; the card names the survey year it uses). Session 6 (make): pairs compare the roles of two kinds of actor across two eras from the short source pack, without ranking them (MS-SOC-HI-38). Session 7 (unplugged): case cards of people's choices in using computing (sharing a private photo of a friend, copying a classmate's code, reporting a bug) and in designing it (what data a school app collects, which rule a sorting system uses, how a result is read); the ethical and social consequences for fairness, equity, privacy and well-being, with two views and a dated source per real case; decisions, not the technology alone, shape each outcome, so for each card students say who decided and who was affected. Session 8 (make): a short written claim on one case with two views and a more responsible choice proposed (MS-SOC-HU-43). Out: no technical specifications (clock speeds, architecture), no building or programming devices, no memorized dates or ranking of people, no deep ethical analysis or positions on whether machines think, no advanced audits. End-of-unit: the year-end course-level check (days 62 and 63; lesson one, day 62, scores this unit) stands for it. Tools: a toy sensor and controller loop in the page (job: show input, processing and output in one device). Curio Class writes: the system cards and user profiles (invented for practice), the industry device cards, the era timeline and source pack with dated teacher source lines, the decision case cards (invented for practice where no real case is named) | Last because it gathers the year: unit 1's programs, unit 3's data choices, unit 4's design principles and unit 5's networks reappear as systems people choose, shaped and used. Its rows need nothing taught after them, and the year-end check in weeks 31 and 32 stands for its end-of-unit assessment. Weeks 27 to 31. Our own (the partial base's Year 7 has no systems or society unit) | Candidate: dropped, a visit by a local worker who uses an industry device; the cards carry the row and a visit needs a school's own arrangement, zero days | Companies are never named; government bodies and courts may be, with sources in the teacher source line only (STANDARD.md "Real cases in society days"). Dorothy Vaughan's story names the segregation she and her colleagues worked under as a fact with its source, keeping the talk on their work and its credit. The photo case: no student says whose photo or what happened to them; sessions 7 and 8's teacher pages carry health's "If a student tells you something" steps word for word. No student is asked about the devices or internet at home. Agent reads: sensitivity (the NASA page and the FTC guidance in the starting pack). |

## Course-level checks

| Check | After unit | Check days | Respond days | What it checks |
|---|---|---|---|---|
| Course-level check, mid-year (week 18, course days 37 and 38; it stands for unit 3's end-of-unit assessment) | 3 | 2 | 1 | Lesson one, day 37 (about 34 minutes, inside a device session's set-up and shut-down), scores unit 3 in full with unseen items: judge which of two recordings (precision and granularity) answers a given question, one effect on accuracy and what it costs to store, in writing (MS-DAT-DC-21; about 5 minutes); on the device, open a supplied file's properties, find the metadata that answers a given question and say what it added (MS-DAT-DC-22, about 5 minutes; the printed-panel version marked part met without a device); in the table tool, sort, filter, group and summarize a new table to answer two questions, with one "I am ___ so that ___" sentence per step (MS-DAT-DC-23, about 14 minutes, a table of at most 15 rows; paper version marked part met without a device); for a new messy table, name two problems and their causes, give two options for one and what each does to the answer, including whether a group could be left out (MS-DAT-DC-24, about 10 minutes). Unit 3 session 4's begun code MS-DAT-IM-28 is not scored (grade 7 owns it). Lesson two, day 38 (about 40 minutes), samples units 1 and 2 with five short new items: a ten-line trace with a number, a string and a Boolean (MS-PRO-VD-16), a repeated block rewritten as a procedure, named, with one way it is clearer or easier to reuse (MS-PRO-PD-12), a flowchart of a short given algorithm with a procedure call (MS-ALG-PS-02), a test-table that finds a fault (MS-ALG-PS-03) and one computational thinking move in a new worker case (MS-SOC-CE-44); units 1 and 2's end-of-unit records and the team program score are carried as scored in their units. Day 39, the respond day for unit 3 and the check, reteaches by error letter and gathers fresh evidence on the missed items |
| Course-level check, year-end (weeks 31 and 32, course days 62 and 63, week 32 the finals week; it stands for unit 6's end-of-unit assessment) | 6 | 2 | 1 | Lesson one, day 62 (about 40 minutes, about 10 an id), scores unit 6 in full with unseen items: compare two new systems for an invented user by requirements and needs, with impacts of two different kinds, each named by kind (MS-SYS-HW-30); describe the input, processing, storage, output and task of an industry device the student chooses from a new set (MS-SYS-HW-31); from two short new source cards from different eras, compare two kinds of actor's roles and motivations and how they influenced each other across the eras (MS-SOC-HI-38); for a new case, analyze how a person's decision shaped fairness or privacy, give two views and propose a more responsible choice (MS-SOC-HU-43). Lesson two, day 63 (about 40 minutes), samples units 1 to 5 with five short new items: a hypothesis and the inputs that would test it from a classifier's outputs (MS-ALG-ML-06), one design principle marked present or missing on a new screen with its evidence (MS-ALG-IM-09), a packet-strip for a short message with one loss (MS-SYS-NT-34), a procedure rewrite, named, with one way it is clearer or easier to reuse (MS-PRO-PD-12) and two options for a new data problem with what each does to the answer (MS-DAT-DC-24); units 4 and 5's end-of-unit records are carried as scored in their units; where unit 4 was left out, its two items become a ten-line trace (MS-PRO-VD-16) and a sort-and-summarize item on a printed table (MS-DAT-DC-23). Day 64, the respond day for unit 6 and the check, reteaches and records each student's support and gains for grade 7 |

## Cross-subject

All leans are to grade 6 courses in the same year, which meet every school day, so their course days are their
school days (data/plans/calendar.csv); this course's days fall about 2.5 school days apart around the pinned day 38, as data/plans/calendar.csv lists them.

### Mathematics, grade 6

| Row | Lean | Used here | Earliest math unit that teaches it | Bridge if math teaches it later |
|---|---|---|---|---|
| g6-variable-types | m6-expressions-variables (6.EE.A.2: expressions with letters standing for numbers) | Unit 1, sessions 1 to 6 (weeks 1 to 3) | math grade 6 unit 6 (days 96 to 117, weeks 20 to 24) | Math teaches it later. The unit teaches its own variable as a named box that holds one value and can change, and names the math meaning beside it (a letter that stands for a number in an expression); no unit 1 task writes or evaluates an algebraic expression, and the arithmetic is whole numbers and tenths from grade 5 |
| g6-model-algorithm | m6-expressions-variables (6.EE.A.2) | Unit 2, sessions 1 to 4 (weeks 8 and 9) | math grade 6 unit 6 (days 96 to 117) | Math teaches it later. Variables appear in a model only where the logic needs them (a count of late books), named as unit 1's boxes; no expression is simplified or solved |
| g6-sort-filter-tool | m6-summarize-data (6.SP.B.5: summaries of a data set in context) | Unit 3, sessions 5 to 7 (weeks 15 and 16) | math grade 6 unit 8 (days 142 to 157, weeks 29 to 32) | Math teaches it later. The summaries are count, total, smallest and largest, and the average as the total shared out evenly, worked with grade 5's whole-number and decimal division; median, spread and the mean as a measure of center stay with math unit 8, and no task asks which summary describes the data best |

### Science, grade 6

| Row | Lean | Used here | Earliest science unit that teaches it | Bridge if science teaches it later |
|---|---|---|---|---|
| g6-packets | s6-digital-signals (MS-PS4-3: digital signals carry information more reliably than analog) | Unit 5, sessions 1 to 3 (weeks 23 and 24) | science grade 6 unit 5 (days 116 to 135, weeks 24 to 27) | Taught in the same weeks, so either may come first. This unit needs only that a message can be written as ones and zeros: the code card does the encoding, and no session claims why digital signals are more reliable, which stays with science; if science has started, session 1 names the link in one line |

No row leans on English language arts or social studies. Writing an explanation of a program or a claim with two
views (units 1, 2 and 6) and reading the era source pack (unit 6) are practiced here, not owned.

## For the lead

1. **After-core check weeks (calendar pass), settled 2026-11-26.** The mid-year check shared school day 93 with
   music 6 to 8, so the lead pinned it to school days 87 and 89 (week 18); the year-end check stays on 155 and 158
   (weeks 31 and 32, week 32 the finals week). `frame.py calendar` shows no clash. Pending(data/plans/calendar.csv, the lead's frame.py sync): units now run 15, 11, 10, 7, 7 and 8 days, the
   checks on course days 37 and 38 and 62 and 63; unit 1 ends on day 15 (school day 36, week 8), one day earlier.
2. **Row changes.** The six grade 6 owner rows the boundary read widened now carry, in the progression, the depth
   this frame teaches, in US spelling; no application remains.
3. **Grade 7 seam.** Grade 7's Picked up table cites this frame's units and matches the progression handoffs. Its
   unit 4 readiness provision covers a school that omitted grade 6 unit 4.
4. **The partial base store folder.** As the kindergarten pilot's For the lead 4: the Year 7 units mapped here exist
   only in the archived edition; the lead loads them with the rest of the archive into
   S:\CurioClass-sources\teach-computing-curriculum, reads each file's own license line, and the per-unit third-party
   check runs then. The lesson-level topics of the block-language part II lessons 7 to 9 are read from the unit
   overview and public lesson pages: part II lesson 7 (subroutines, decomposition) is mapped, and lessons 8 and 9
   (condition-controlled loops, choosing a loop) are left out; spreadsheet lesson 2 (formulas) is left out and lesson
   4 supplies the summaries and chart; network lesson 6 is left out (its page's description and objectives disagree).
   Each is confirmed from the lesson files when loaded.
5. **Our own editor, grade 6 view (scope, Cory's).** STANDARD.md "Our own editor" starts the editor with grades 3 to
   5; grade 6 needs blocks and Python text side by side, both editable, with a step-through trace and stated tests.
   Pick: add the side-by-side mode to the editor's build list for grade 6. The paper path meets MS-PRO-VD-16 and
   MS-PRO-PD-12 in full without it, so the course does not wait on it.
6. **Three toy tools for TOOL-ASKS.md.** A table tool (sort, filter, group, summarize, one chart), a toy classifier
   with its training set visible, and a toy network with packets and a crowded-link switch; the sensor loop of unit 6
   may be a mode of the network tool. Each runs in one file with no account and sends nothing off the device.
7. **Source list.** docs/APPROACH-SOURCES.md, beside the kindergarten pilot's entries: the archived key stage 3
   address (raspberrypi.org/curriculum/archived/key-stage-3), the Bureau of Labor Statistics Occupational Outlook
   Handbook (bls.gov/ooh), the Social Security Administration's history pages (ssa.gov) on its punched-card records
   and its first electronic computers, NASA's biography of Dorothy Vaughan, DARPA's own ARPANET page (darpa.mil), IMLS public library reports (imls.gov) and the
   FTC's children's privacy guidance (ftc.gov).
8. **Shared-doc wording (docs/ADOPTION-BAR-SUBJECTS.md, the lead's).** Its introduction says no subject approach page
   exists; computer science's does. Replacement sentence: "Layer 3 requires a subject approach page before scope and
   sequence writing; the subject pages and the owed table below record their current status."
9. **Landed 2026-11-26.** Two-lesson course-level checks (lesson one the unit before, lesson two samples), with the
   days from unit 1 and unit 6; people and cases studied once: Dorothy Vaughan in place of Katherine Johnson, and the
   Social Security Administration's records in place of the 1890 census (grade 12 keeps Johnson and the census).
   Session numbering stays per unit, as in every K to 6 frame, with the scope and sequence setting course days;
   numbering by course day across grades 6 to 12 is the lead's band call.

## Source map

The partial base for grade 6 is the archived edition of England's Teach Computing Curriculum, Year 7 (six units;
raspberrypi.org/curriculum/archived/key-stage-3, resources dated 2023, with 2024 resource updates listed on the
networks unit page). Placed from the public unit pages (lesson
titles and unit overviews), opened 2026-11-25; each archived Year 7 unit lists six lessons, the second programming
unit numbered 7 to 12. The publisher teaches each unit's lessons in number order; where this frame splits or reorders
a unit, the row says why. Each adapted lesson keeps its idea, is rewritten in our words for an American grade 6,
replaces the named block language and spreadsheet program with our own editor and table tool, and is credited once a
day. Check days are ours, never a kept lesson.

| Base unit (Year 7) | Lessons | Placed in | How it is used | Left out, and why |
|---|---|---|---|---|
| Programming essentials, block language, part I | 1 Introduction to programming and sequencing; 2 Sequence and variables; 3 Selection; 4 Operators; 5 Count-controlled iteration; 6 Problem-solving | Unit 1, sessions 1 to 6 | Lessons 1 and 2: the worked program and variables (sessions 1 and 2); lesson 4: comparing and joining values (session 3); lessons 3 and 5: a choice on a variable and the count-controlled repeat, traced together (session 4), the repeat used again in session 5; lesson 6: the make session (session 6). Lesson 3 follows lesson 4 here so values are changed and combined before a choice reads them; each runs in both views, which the base does not | None |
| Programming essentials, block language, part II | 7 You've got the moves! | Unit 1, sessions 7 to 9 | Making and calling a subroutine, and decomposition (sessions 7 to 9) | None |
| Programming essentials, block language, part II | 8 Fly cat, fly!; 9 Loop the loop! | None | | Both left out: lesson 8 teaches condition-controlled loops and lesson 9 which kind of loop to use; this adaptation keeps part I's count-controlled repeat and does not take that sequence |
| Programming essentials, block language, part II | 10 Treasure those lists!; 11 Translate this! Part 1; 12 Translate this! Part 2 | None | | All three left out: lists are grade 7's (g7-lists), and MS-PRO-VD-16 says collections are not expected; the lists project is offered to the grade 7 frame |
| Modeling data using spreadsheets | 1 Getting to know a spreadsheet; 4 Become a data master! | Unit 3, sessions 5 to 7 | Lesson 1: the table tool introduced (session 5); lesson 4: the summary functions (count, total, smallest, largest) in session 6 and its chart in session 7. Sorting, filtering, grouping and the average as the total shared out evenly are ours, where these lessons do not supply them | None of 1 and 4 |
| Modeling data using spreadsheets | 2 Quick calculations; 3 Collecting data; 5 Level up your data skills!; 6 Assessment | None | | Lesson 2 left out: formulas, cell references and autofill are not needed for the tool's sort, filter, group and summarize steps; lesson 3 left out: MS-DAT-DC-23 asks for no collecting, and collecting with a tool is grade 5's; lesson 5 (charts) left out beyond session 7's one summary chart: chart design choices are grade 7's g7-viz-choices; lesson 6: check days are ours |
| Networks: from semaphores to the internet | 3 Packets and layers; 4 Routing; 5 Performance; 6 Privacy | Unit 5, sessions 1 to 3 | Lesson 3: packets (session 1), its layers left out; lesson 4: routing in the packet game (sessions 1 and 3); lesson 5: loss and congestion (session 2) | Layers inside lesson 3: protocol detail is not expected at this depth. Lesson 6 left out: its public page does not establish a lesson on protecting information (its description and objectives disagree), so session 4's triangle cases are ours unless the file read finds a usable part |
| Networks: from semaphores to the internet | 1 Networking hardware; 2 Addresses and protocols | None | | Both left out: network parts are grade 5's (g5-network-parts, met as session 1's retrieval), the roles of routers and servers are grade 7's MS-SYS-NT-35 (g7-internet-resilience), and protocols are not expected; offered to the grade 7 frame |
| Clear messaging in digital media | Lessons 1 to 6 | None | | All six left out: poster, brand and slide making, no CSTA id; outside bar C1's 10 percent if kept |
| Using media: gaining support for a cause | Lessons 1 to 6 | None | | All six left out: a blog made in a media app, no grade 6 id; judging sources is the library course's method and crediting others' work is grade 8's MS-PRO-PD-14 (g8-attribution), so lessons 2 and 3 are offered to those frames |

Units 1 (sessions 10 to 13, the team program), 2, 3 (sessions 1 to 4 and 8 to 10, and the sort, filter, group and
average steps of sessions 5 to 7), 4, 5 (sessions 4 and 5) and 6 are our own: the partial base has no flowchart and
verify unit, no careers unit, no precision, metadata or data quality lessons, no confidentiality, integrity and
availability cases, no machine learning or design audit, and no systems or society unit in Year 7.
