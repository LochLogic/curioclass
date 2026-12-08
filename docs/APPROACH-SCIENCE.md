# The Curio Class approach to teaching science

This page says how science carries out the shared principles in [APPROACH.md](APPROACH.md). It does not repeat
that page; principle numbers point back to it. The same rules hold: nothing here has been tried with children,
every claim about research rests on a source opened for this page, and the rules are rules for plans. The page
describes rules the science frames, scopes and sequences and unit plans already follow. It adds no new rule. Where
a source suggests something the plans do not do, it is an open question for the owner at the end, not a rule.

First draft, 2026-12-08 (later.csv L27), not yet approved; revised once after the curriculum expert's cold read
([reviews/approach-science-2026-12-08.md](reviews/approach-science-2026-12-08.md)). It stands beside the science lens
([agents/lenses/science.md](agents/lenses/science.md)) and the rubric on file ([RUBRIC-SCIENCE.md](RUBRIC-SCIENCE.md));
where this page and the rubric differ, the rubric is the bar a read uses.

**The role of the standards.** Every science course from kindergarten to Physics is built on the performance
expectations of the Next Generation Science Standards (2013), kept in data/standards/ngss-pes.txt; the
Massachusetts framework is only a side-by-side match of codes, not a base. Earth and Space Science and Environmental
Science, the two electives, own Curio Class outcomes instead (CUR-ESS, CUR-ENV in
data/standards/curio-science-electives.txt): each unit names the core expectation it deepens and the course that
owns it, and checks only its own outcomes. The standards' own appendix says they are performance expectations, not
curriculum, and do not "predetermine how the three are linked in curriculum, units, or lessons"
(Appendix A, p. 2). So the order of the year, the phenomena, the investigations and the checks are ours. A plan
names each expectation by its code and states each part in our own words, with its practice, core idea and
crosscutting concept elements from data/standards/ngss-pe-dimensions.csv. The standards' name never appears in
student, teacher or family copy, and no page claims alignment, review or endorsement (stricter than the NGSS
trademarks and copyright page, which asks for the full name, no logo and no implied link).

**Three dimensions together (principles 1 and 2).** Each expectation joins a practice, a core idea and a
crosscutting concept. The Framework says the dimensions "must be woven together in standards," and in "curricula,
instruction, and assessments" (NRC 2012, pp. 29 to 30), and that students should "engage in the practices and not
merely learn about them secondhand" (p. 30). *Rule (as the plans do it):* each frame names, per unit, the practices
and crosscutting concepts it develops (in the column headed "C3", a name kept from the social studies template, or
"Practices and crosscutting concepts" in the electives), and the scope and sequence traces the year's practice and
crosscutting elements; each unit plan lists the three dimensions of every expectation or outcome it claims at
element level; coverage is counted by element, not by code (rubric S2, S11). Each expectation is taught in full,
every clarification example named, inside its assessment boundary. A science day is marked with the shared kinds
(understanding, fluency, application, check, respond) in days.csv; fluency days are few. Investigation days that
run long are joined as a run of days.

**Core ideas build across grades (principle 1).** The Framework asks for "sustained opportunities to work with and
develop the underlying ideas" and describes learning progressions as "a map of the routes" (p. 26); Appendix A says
"focus and coherence must be a priority" (p. 3). *Rule:* each frame's Seams section says what it picks up from the
grade below and hands on, row by row, checked against data/progressions/science.csv, and its "Models carried"
table says where each model is introduced and used again. A row last used the year before is retrieved; one last
used two or more grades back gets a readiness check in the last ten minutes before the unit (UNIT-PLAN field 4).

**A phenomenon drives the unit (principles 1, 4 and 10).** The NASEM report on grades 6 to 12 recommends that
teachers arrange instruction around phenomena or design projects (2019, Summary, recommendation 1, pp. 5 to 6) and
asks for "coherent sequences of lessons that include phenomena" (recommendation 3, p. 6), chosen to be "interesting
and engaging to students," locally and culturally relevant where possible (conclusion 2, p. 4). EdReports' K-5
criteria give their heaviest phenomenon indicator (1e) to phenomena and problems that drive learning through all
three dimensions (p. 5). *Rule:* every unit opens on an anchor phenomenon or design problem the class meets first
hand where it can: something students can see, measure or read as data, puzzling at the grade and explainable with
the unit's core ideas. The class builds a question board; each lesson set answers a question the last one raised; the
unit closes by explaining the anchor or with a working design. A teacher may swap in a local phenomenon that needs
the same ideas. High school anchors are not reused from another science course unless the unit says why.

**How a day opens (principle 4).** Days open on the anchor, a running record, safety set-up or a return and
repair. The anchor is met on a unit's first day as noticing and wondering. Procedures (safe handling, measuring, a
fair test's controls) are modeled before students use them. Ideas follow the storyline: students investigate, and
the teacher names the idea once the class has found the pattern, using UNIT-PLAN rule 13's allowance for ideas
(grade 4 unit 1 names "motion energy" on day 4). How this sits with principle 4's grades 2 to 5 default is open
question 1.

**Models are built and revised (principles 3 and 6).** The Framework: "Models can be evaluated and refined through
an iterative cycle of comparing their predictions with the real world" (p. 57), and students "should be expected
to refine their models as their understanding develops" (p. 59). *Rule:* the class draws a model early, revises it
at named points with named evidence, and uses its last version in the end task (rubric S4). What science carries
through a unit is revised, not withdrawn (UNIT-PLAN rule 12). The frames for grades 3 to 8 name a consensus model;
every frame names its early model or chart and the points where evidence changes it.

**Investigations, data and argument (principle 5).** The Framework: "Planning for controls is an important part of
the design of an investigation" (p. 59); "raw data as such have little meaning" until organized and interpreted
(p. 61); scientists "use evidence-based argumentation to make the case for their ideas" (p. 46); and the practices
are not "a linear sequence of steps" (p. 49). *Rule:* students help choose what to change, keep the same and
watch; data are recorded, graphed and read for patterns before a conclusion; claims rest on the class's data or a
named data set, with reasoning tied to a core idea ("I think ..., because I saw ..." from kindergarten). The class
measures where it can; an invented record is the named fallback, said aloud to be invented (each science
DEFAULTS.md). A reading sits inside what the instrument can show.

**Engineering as design.** The standards integrate engineering from kindergarten to grade 12 (Appendix A, pp. 4
to 5). *Rule:* engineering expectations are met through design problems (define the problem and its limits, try,
test, improve), never reading about inventions (rubric S13). In high school Biology owns HS-ETS1-1, -3 and -4,
Chemistry owns HS-ETS1-2, Physics owns none and uses them again, and Environmental Science owns one design outcome
(CUR-ENV.20). Each frame names its design units, and where how science works (the nature of science) is taught on
purpose (for example grade 5 units 2 and 6; Biology units 5, 7 and 8).

**Hands, paper or screen: three paths (principle 6).** NSTA calls hands-on investigations, explorations and
demonstrations essential to good science teaching from kindergarten to grade 12 (2024, p. 1). America's Lab Report
found typical labs "isolated from the flow" of teaching and studied integrated units, which "show greater
effectiveness," built on four principles: clear outcomes, "thoughtfully sequenced into the flow" of teaching,
content and process together, and "ongoing student reflection and discussion" (NRC 2006, pp. 5 to 6). It counts
work with real data from the material world, large data sets included, as a laboratory experience, but not data a
teacher made up (p. 3). *Rule:* every investigation has a hands-on path with classroom-cheap or household
materials (a stand-in only where it is as safe), a no-kit path from a provided data set, and, where no class could
run it, a Curio Class simulation listed per unit and built later. The no-kit and simulation paths are said plainly
to be weaker; in the Chemistry and elective frames a no-kit path is partial coverage where the expectation or
outcome says investigate or build, and the unit plan names the hands-on step still owed. Media never replace a
child's own investigation where the child can do it. Every simulation runs with no account and has a paper path;
every day runs on paper and objects. Each unit plan states its supplies, tiers and cost for a class of 30 (rubric
S6; UNIT-PLAN field 8 asks for supplies, and science adds tiers and safety); a one-child cost is stated where the
frame or scope and sequence sets it (open question 5).

**Safety.** NSTA asks that teachers "assess the safety risks" of "each proposed learning activity," use protective
equipment such as goggles, and keep safety data sheets at hand (2024, pp. 1 to 3); EdReports' indicator 3h asks
for clear safety guidance for teacher and student across the materials (K-5 criteria, p. 10). *Rule:* each course
has a year safety page that holds the room rules, states a stop rule and says the days it is practiced (only
kindergarten to grade 3 have one on file so far); every hands-on day has a teacher's Safety and set-up section
(materials per group, each hazard and its control, eye protection, set-up the day before, clean-up minutes). No
tasting; only household or classroom-cheap substances named in the frame, each read against its safety data
sheet, and nothing the frame rules out (for example Chemistry needs no open flame and meets reactive metals only by
simulation); living things handled humanely and no animal kept where a frame rules it out; a task that cannot be
done safely becomes a demonstration or the invented record. At home, a task that needs protection the home lacks
becomes the record or a drawing, said to be one. The safety agent reads every investigation against published
school science safety guidance and the safety data sheet of every substance named before a course is called
finished (FOUNDATION 7.3). Where a school's rules ask for more, the school's rules hold. A course that fails safety
is not read further (rubric S5).

**The daily evidence (principle 8).** The NRC report on assessing these standards asks for tasks with "multiple
components" that "reflect the connected use of different scientific practices" (NRC 2014, conclusions 2-1 and 4-1,
p. 3), and for classroom tasks "designed to be used to guide instructional decision making" (p. 4). *Rule:* the
student's record pages (the notebook) and the class model are the daily evidence; a section ends with an exit
ticket, and built days end each teaching day with one (LESSON-DAY.md); exits ask a transfer, a new case, not the
worked one. The end-of-unit assessment uses a phenomenon or problem the class has not met, and its items use a
practice with a core idea (rubric S3, S9). Teacher-judged items carry look-fors and two sample answers. Each frame
names its course-level checks.

**Practice that returns (principle 7).** Retrieval tasks open inside a day for rows used earlier in the year or the
year before; long records (the weather chart, living records, a shadow record) run in the background across
units, with set-ups capped at five minutes a day unless the DEFAULTS say otherwise.

**Every learner (principle 9).** Records in kindergarten are drawings, dots, tallies and picture charts, and the
teacher writes; later texts are short, at or a little below the grade band, with words taught when needed. No
task needs math the student has not been taught: a skill the math course teaches later in the year is avoided or
taught in the day as a named bridge (rubric S12; each frame's Cross-subject table). Grades 6 to 12 practice the
science literacy standards where the work already does them, adding no days.

**Plain facts and care.** Evolution, climate change and the age of the Earth are taught as the evidence shows,
without "some say" softening (BASELINE rule 5; values rule b). Every unit gets the sensitivity agent's read;
frames name the published voices it reads first (disasters with young children, unsafe water, genetic conditions,
evolution with students of faith, a Tribe's own account).

**How science reads its base references.** Grades 6 to 8 adapt OpenSciEd Middle School (CC BY 4.0) whole, in its
unit and lesson order after a loss check (a check of what the adaptation drops), with one short credit line per
adapted day; third-party photos and videos, character names, brand names and kit links are never carried over, and
the NonCommercial variants are never a base. Kindergarten to grade 5 and Biology, Chemistry and Physics are Curio
Class's own: OpenSciEd elementary and high school are read for order, pacing and ideas only, and no run of eight
words is shared. The two electives adapt open books named in their frames (CC BY or public domain), each figure
checked on its own license, with one credit line per adapted day. Data and pictures come from public-domain federal
science agencies, open-license material checked on its own terms, published numbers redrawn as our own tables, and
the class's own data (docs/sources/BASE-TEXTS.md; rubric S7, S8).

## What science adds to the unit plan fields ([courses/UNIT-PLAN.md](courses/UNIT-PLAN.md))

- Unit plan, field 2: the anchor phenomenon or design problem, the question board's groups, the three dimensions
  of each expectation at element level, and the class model with its revision days and evidence.
- Field 5: end-of-unit items on a case the class has not met, each using a practice with a core idea.
- Field 8: supplies per group and per class, the no-kit and simulation paths, the cost, and the safety lines.
- Each hands-on day: a Safety and set-up section and a data sheet (LESSON-DAY.md).

## Where the science evidence is thin

- Integrated investigation units. Favored by consensus reports; the 2006 report says most units "have been used in
  small numbers of science classrooms" and research on typical labs "is methodologically weak and fragmented"
  (America's Lab Report, p. 5).
- The 2019 report finds investigation and design "more effective ... than traditional teaching methods" (p. 4).
  That conclusion rests on studies the committee reviewed, which we did not read; it says its case studies alone
  "did not lead us to draw causal conclusions" (chapter 1, p. 20).
- Kindergarten to grade 5. The 2019 report covers grades 6 to 12 and America's Lab Report high school; no source
  opened studies investigation-centered teaching at these grades. NSTA and EdReports are not evidence of learning.
- Simulations against hands-on work. Nothing opened compares them; our "weaker" label is a judgment.
- Phenomenon-driven storylines as such. Argued in the reports; no study of them was opened for this page.
- Where the Framework sets grade endpoints, research "is uneven" and the committee also used its "judgment" (p. 33).
- Curio Class science itself. Untested.

## Sources

Opened for this page on 2026-12-08. Status is read in full, or read in part (which part).

| Source | Where | Status |
|---|---|---|
| National Research Council. A Framework for K-12 Science Education, 2012 | https://www.nationalacademies.org/read/13165/chapter/5 and /chapter/7 | Read in part (chapter 2, pp. 23 to 38; chapter 3, practices, about the first three quarters) |
| NGSS Lead States. Appendix A, Conceptual Shifts, 2013 | https://www.nextgenscience.org/sites/default/files/resource/files/Appendix%20A%20-%204.11.13%20Conceptual%20Shifts%20in%20the%20Next%20Generation%20Science%20Standards.pdf | Read in full (5 pp.) |
| NGSS trademarks and copyright page | https://www.nextgenscience.org/ngss-trademarks-and-copyright/ngss-trademarks-and-copyright | Read in full |
| National Academies. Science and Engineering for Grades 6-12: Investigation and Design at the Center, 2019 | https://www.nationalacademies.org/read/25216/chapter/2 and /chapter/3 | Read in part (Summary, conclusions 1 to 10 and recommendations 1 to 7; chapter 1) |
| National Research Council. America's Lab Report, 2006 | https://www.nationalacademies.org/read/11311/chapter/2 | Read in part (executive summary) |
| National Research Council. Developing Assessments for the Next Generation Science Standards, 2014 | https://www.nationalacademies.org/read/18409/chapter/2 | Read in part (summary conclusions) |
| EdReports. Science K-5 Review Criteria v2.0, updated 07/2025 | https://cdn.edreports.org/media/2022/09/Science-K-5-Review-Criteria_2.0.pdf | Read in part (indicators 1a, 1e, 1f, 1i, 2d, 3f, 3h). All rights reserved; nothing kept |
| NSTA. Safety and School Science Instruction, position statement, 2015, revised 2024 | https://www.nsta.org/sites/default/files/NSTA_position-statement_Safety-and-School-Science-Instruction_v2.pdf | Read in full (5 pp.) |

## Open questions for the owner

1. **How a day opens in grades 2 to 5.** Grade 4 unit 1 names the energy idea on day 4, after three days of
   investigation. APPROACH principle 4 asks for a source when grades 2 to 5 leave teaching first; this page has none
   for K to 5. *Recommendation:* keep the storyline (procedures are already taught first) and record the exception
   for ideas in principle 4 as a judgment with no study behind it.
2. **Class size in hands-on work.** NSTA says "classes containing more than 24 students engaged in science
   activities" are unsafe for one teacher to supervise (2024, p. 3). The frames plan for 30, with shared turns and
   demonstrations. *Recommendation:* no change to plans; when each safety page is next edited, add one line: a class
   over 24 runs any part with heat, chemicals or flying objects as a demonstration or with a second adult.
3. **Daily exit or section exit.** RUBRIC-SCIENCE.md row S9, its "How this differs" line and APPROACH principle 8's
   science clause say the daily evidence is the notebook and class model, not a daily exit; LESSON-DAY.md and every
   built science day end each teaching day with an exit ticket. *Recommendation:* reword all three to "at least one
   exit ticket a section", with the notebook and class model beside it.
4. **Consensus model below grade 3 and in high school.** The rubric (S4) asks for an early model revised with
   evidence, which every frame meets; only the grades 3 to 8 frames name a consensus model. *Recommendation:* keep
   it optional; no change.
5. **One-child cost.** Some grade 7, 8 and high school plans give it; no K to 6 plan does. *Recommendation:* keep
   the class-of-30 cost as the bar; add a one-child cost when each plan is next edited.
6. **Controls on the student sheet.** The science lens says every investigation sheet names hazards and controls;
   built days keep them in the teacher's section, and no kindergarten, grade 1 or grade 3 student page names them.
   *Recommendation:* from grade 3 up, add them at each day's next edit; below that, the teacher says them aloud.
7. **Evidence still unread.** The rubric's owed reads (the 6-8 and high school evidence guides, the multilingual
   learner criteria) and the 2019 report's chapters behind its conclusion 1 are not yet opened. *Recommendation:*
   read them before the next unit-plan reads in those bands; add what they say to "Where the science evidence is
   thin" only.
