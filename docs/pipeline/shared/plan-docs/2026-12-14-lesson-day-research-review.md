<div>

<div>

# Lesson day research: keep the math shape, bind other subjects on what matters, build a small K-5 week view

A review of the Gemini Deep Research report "K-12 Lesson Day Architecture" against our lesson day as of main 9bd481c (the day shape approved 14 Dec, PR 1323). Analysis only: nothing in the repo is changed.

</div>

</div>

<div role="main">

[Bottom line](#bottom)[Trusting the report](#trust)[Report vs us](#compare)[Day shape](#shape)[Combining subjects](#combine)[K-5 full day](#k5)[Cost](#cost)[Decisions](#decide)

<div id="bottom" class="section bl">

**Bottom line**

1.  **The math day shape you approved this morning is what the report recommends.** Keep it, and let the grade 1 redraft go on as planned. Add one thing: in grade 3 and up, end *On your own* with 1 or 2 questions from earlier topics (interleaving).
2.  **Before binding any other subject, change how the rule binds.** Check four things in each block (retrieval, a check of every child, time working alone, and an exit that shapes tomorrow) instead of the five slot names. Let each subject use a named engine: an investigation, a source analysis, or the two ELA K-2 blocks. Today 1,437 written non-math teaching days fail on names alone, and the ELA defaults wrongly apply one 5-slot shape across a 120-minute, two-block day.
3.  **Combining subjects: keep separate courses and line them up on the calendar**, which is mostly what we already do. Add a "pairs with" link at the unit level. Never fold new math into another subject. Skip the CASE standards IDs.
4.  **K-5 full day: yes, but small.** Generate a "week in grade N" page from data we already hold. Don't build a day composer and don't write new content. This makes the site easier to use; nothing shows it helps learning.

</div>

## How far to trust the report

Its cognitive-science core is sound, and it is more careful than most reports of this kind: it flags heterogeneity and calls formative-assessment effects modest. Three things weaken it. Its ratings are inflated in a few places. Two sources are used for claims they don't make. Its citations are poor: many of its roughly 120 citations are blogs, vendor pages or a Reader's Digest list. Treat any number not traced to a primary paper as unverified.

| Claim                                                                                                   | Report's rating              | What I found                                                                                                                                                                                                                                                                                                 |
|---------------------------------------------------------------------------------------------------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Retrieval, spacing and interleaving work in real classrooms                                             | Strong                       | <span class="g">Agree.</span> This is the best-replicated finding in the report.                                                                                                                                                                                                                             |
| Explicit teaching beats unguided discovery; guided inquiry is fine                                      | Strong                       | <span class="g">Agree</span> (Alfieri 2011, Lazonder & Harmsen 2016).                                                                                                                                                                                                                                        |
| 5E model g = 0.82 (Polanin 2024)                                                                        | Strong                       | <span class="g">Checked:</span> 61 RCTs, about 70% meeting WWC standards, τ = 0.56. The authors themselves urge caution. It is real, but the true effect is probably well below 0.82.                                                                                                                        |
| Literacy integrated with science and social studies: vocabulary 0.91, comprehension 0.40 (Hwang et al.) | Strong                       | <span class="w">Accurate but incomplete.</span> On standardized measures, comprehension falls to 0.25 and vocabulary is not significant. The report leaves both out. The strong evidence for knowledge-building comes from the multi-year studies (MORE, the Core Knowledge lottery), not from single units. |
| About 20% of US teachers use a curriculum "by the book" (RAND)                                          | Survey                       | <span class="g">Checked:</span> 30% use one curriculum, and two thirds of those use it mostly as written. That is about 20%.                                                                                                                                                                                 |
| Productive failure d = 0.36 (Sinha & Kapur 2021)                                                        | Strong                       | <span class="g">Agree</span>, and the report rightly says it is weaker in elementary grades.                                                                                                                                                                                                                 |
| Maths Mastery (England)                                                                                 | Moderate to strong           | <span class="w">Overstated.</span> The EEF primary trial found +2 months at 3/5 security, which is a small effect.                                                                                                                                                                                           |
| Japanese structured problem-solving                                                                     | Strong                       | <span class="w">Overstated.</span> The support is observational (TIMSS video) plus a meta-analysis that is mostly secondary school. The Western RCT base is thin, as the report admits.                                                                                                                      |
| Reading Recovery's "3 of 202 studies" as evidence against the workshop model                            | Strong                       | <span class="w">Misused.</span> Reading Recovery is one-to-one tutoring, not a classroom structure, and the WWC actually rates it "potentially positive" for literacy.                                                                                                                                       |
| The "10-minute attention span" debunked (Bradbury 2016)                                                 | Strong                       | <span class="w">Misused.</span> It is an editorial about adult lectures. It tells us nothing either way about 6-year-olds.                                                                                                                                                                                   |
| Exit sorting cut-offs (80% / 50%), Compact/Standard/Extended timings, four day templates                | Presented as recommendations | <span class="w">Invented.</span> These are reasonable design ideas, not findings.                                                                                                                                                                                                                            |
| CASE IDs give "automatic coverage maps" for any jurisdiction                                            | Presented as a solution      | <span class="w">Oversold.</span> Public cross-country crosswalks are thin, so the map would be only as good as crosswalks nobody has built.                                                                                                                                                                  |

Gaps in the report: almost nothing on students with disabilities or English learners, nothing on homeschool or one-to-one teaching (our At home block), and nothing on what each choice costs a teacher to prepare.

## The report against what we have

| Report says                                                             | We have                                                                                                                         | Verdict                              |
|-------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Spaced retrieval starter                                                | Warm-up, 8 to 17% of the day                                                                                                    | Have it                              |
| Small-step modelling, then guided practice with every student answering | Teach + Together with whiteboards                                                                                               | Have it                              |
| Independent practice with earlier topics mixed in                       | On your own, at least 25%, with no mixing rule                                                                                  | Add mixing (grade 3+ math)           |
| Exit with a rule for what happens next                                  | Exit plus Tomorrow plus a small group picked from the exits, with the hand-off checked by the gate                              | Ours is stronger                     |
| A choice of engines by subject and day                                  | "Other day kinds keep their own shape", but undefined and unchecked                                                             | Gap                                  |
| Teacher notes on what is essential and what can be cut                  | Section opener, plus Shorter or longer                                                                                          | Have it                              |
| Times as shares of the day, not clock times                             | Shares of the course's day                                                                                                      | Have it                              |
| Print first, not screens                                                | Print pages and a display page; no slides                                                                                       | Have it                              |
| K-2 literacy split into foundations and knowledge blocks                | ELA K-2 frames already do this (a 60-minute topic block and a 60-minute foundations block)                                      | Frames yes; the day shape ignores it |
| ELA knowledge topics lined up with science and social studies           | Partly. Grade 1 ELA covers sky and birds alongside 1-ESS1 and 1-LS1, and the cross_subject leans plus the late-lean check exist | Mostly have it                       |
| Phonics and math protected from thematic dilution                       | Separate foundations block; math is its own course                                                                              | Have it                              |

### The real problem the report exposes

`dayshape.py report` on main flags every written teaching day outside math as off shape:

<div id="bars" class="bars">

</div>

Teaching days only (Check and Respond days excluded). Source: `scripts/dayshape.py report --days`, main 9bd481c.

Most of these days already run the engines the report recommends. Their parts just aren't named as slots:

- **ELA grade 1, day 30.** A topic block (word observation, text talk, revising writing, exit), then a foundations block (oral sound work, map and read, letters and dictation, a 30-minute small-group rotation). Those are two 60-minute lessons. Yet `DEFAULTS.md` tells the writer to fit the whole 120 minutes into one warm-up, one 30-to-42-minute Teach and Together, and so on. That is wrong for this day.
- **Science grade 3, day 20.** Question, plan, investigate, class data table, revise model, exit. It is a 5E Explore day.
- **Social studies grade 3, day 20.** Model a reading of a question, then the student's own question record, two sources and an exit. This is the source-investigation pattern, which already maps to I do, we do, you do.

The wording check also finds that almost none of these days name an every-child check or solo work. That may be a real gap, since the grade 2 teacher found exactly that in math. It is a question for a sample read, though, not a reason to rename everything.

## Recommendation 1: the day shape

### Math: no change except mixing

Keep the five slots and the grade 1 redraft as they are. Add: in grade 3 and up, *On your own* ends with 1 or 2 questions from earlier units, answered with the rest and checked at the end. This is cheap because the questions already exist as rows in items.csv. The best classroom evidence for it is a grade 7 RCT, so K-2 is optional.

Later, for grade 6 and up only: a **problem-first** variant that a section plan can mark on concept days (launch, solo attempt, compare methods, teach, practice, exit). It is not the default, and it is rare in K-5, where the evidence is weak.

### Other subjects: bind on four checks per block, not slot names

| Check                    | What passes                                                                                                                                         |
|--------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Retrieval            | The block opens by recalling earlier work (a warm-up, a word review, or the last investigation's data)                                              |
| 2\. Every child checked  | During guided work, every child shows an answer (whiteboard, a sheet held up, a choral response with the teacher scanning, or a spoken answer in K) |
| 3\. Solo work            | At least 20 to 25% of the block, or across a run of days for an investigation (the notebook entry counts)                                           |
| 4\. Exit drives tomorrow | We already have this: Exit plus Tomorrow                                                                                                            |

Named engines that `dayshape.py` would learn to recognize:

- **ELA K-2: two blocks**, each checked on its own. The foundations block is explicit phonics plus a small-group rotation; the topic block is read-aloud, talk and writing. ELA 3-5 keeps the reading day in APPROACH-ELA.
- **Science investigation:** a run of days (`continues:`) tagged by 5E phase. Explain days use the explicit shape.
- **Social studies source investigation:** model the move, a guided document, solo writing, exit.

Leave out: the report's exit cut-offs, the timing profiles and its K-2 minute table. None of these are findings.

A small error to fix while we're there: the LESSON-DAY table labels its 30-minute column "K, 1", but frames.csv gives math K and grade 1 60 minutes. Only science K-1 runs 30.

## Recommendation 2: combining subjects

- **Keep separate courses, lined up in time** (the report's "multidisciplinary, parallel" model). This fits the chain: each course is gated alone, so no combined course has to be gated twice, and a school with separate periods runs the same days.
- **Make the alignment visible.** Each ELA K-5 topic unit names the same-grade science or social studies unit it pairs with ("pairs with: science grade 1, unit 2"), and `school_year.py` warns when a pair falls in different terms. The site shows the link, so a teacher with a 120-minute literacy block and no science time can use it. The benefit comes from sustained, coherent topics, not from merging lessons.
- **Math is never folded in.** Science and CS days may *apply* math taught earlier, and `progression.py` already enforces that.
- **Standards:** our owned standards and leans already give the report's primary/secondary split. Skip CASE IDs until someone actually asks for them.
- **Worth a look, not a change:** K social studies is 40 to 60 minutes a week. A correlational study (Tyner & Kabourek) links more social studies time to better reading, but our ELA topic block already carries much of that knowledge.

## Recommendation 3: a K-5 full-day layer

**Build it small: "A week in grade N"**, generated and with no new writing. For any week of the reference year it shows Monday to Friday, each course's block and that week's days (linked), and the unit topics side by side, so pairings are visible. It offers two layouts: a standard day of about 6.5 hours, and a short day of about 5 hours showing what to compress, with science and social studies alternating. Our K-5 load already averages 281 to 312 teaching minutes a day, close to the roughly 300 minutes in US data, so it fits without cuts.

**Why it's worth building:** it's the only place a self-contained K-5 teacher, or a parent teaching every subject, sees the whole week. It is also where topic pairing becomes visible. It costs one script and one page, from `calendar.csv`, `frames.csv` and `day-budget.csv`.

**Don't build:** a drag-and-drop composer, authored morning routines (the SEL course covers those), bell times, or a country-labelled template. The report found no evidence that a full-day schedule improves learning, so treat this as a usability feature. Its risk is that it reads as a lockstep pace, so label it a reference, as `/ops/year/` does.

## Cost to existing days

| Days                                                | Written | If we bind on slot names                | If we bind on the four checks                                                                |
|-----------------------------------------------------|---------|-----------------------------------------|----------------------------------------------------------------------------------------------|
| Math K                                              | 166     | One re-time pass, already planned       |                                                                                              |
| Math grade 2 unit 1                                 | 19      | Already redone in the shape             |                                                                                              |
| Math 4                                              | 48      | Re-time when grade 4 climbs             |                                                                                              |
| ELA, science and social studies K-5 (teaching days) | 1,437   | Rewrite the parts of nearly all of them | Most likely pass on structure; fix only the days that lack an every-child check or solo work |

A rough guess from one data point: the grade 2 redo cost about 1M tokens for 19 days, about 50K a day. Rewriting 1,437 days would be on the order of 70M tokens. A read against the four checks, with fixes on perhaps a third of days, would cost well under half that.

**Order:** no retrofit now. Bind math as planned. Teach `dayshape.py` the block split and the engines in report-only mode, run it, and have the curriculum-expert read 10 days per subject. Then decide on any retrofit with real numbers.

## Decisions for you

| \#  | Question                                                                      | My call                              |
|-----|-------------------------------------------------------------------------------|--------------------------------------|
| 1   | Bind non-math subjects on the four checks plus named engines, not slot names? | Yes                                  |
| 2   | Give ELA K-2 two blocks, each with its own shape, and fix its DEFAULTS?       | Yes                                  |
| 3   | Add the mixing rule to grade 3+ math *On your own*?                           | Yes                                  |
| 4   | Add a unit-level "pairs with" link plus a calendar alignment warning?         | Yes                                  |
| 5   | Build a generated "week in grade N" page?                                     | Yes, small                           |
| 6   | Problem-first math variant for grade 6+?                                      | Later, when those grades are written |
| 7   | CASE IDs, a day composer, the report's timing profiles?                       | No                                   |

Sources checked: Polanin et al. 2024, AERA Open (doaj.org/article/1cb8d26439d249b4ab45c81a1f080399); Hwang, Cabell & Joyner, abstract with standardized-measure results; RAND RRA134-30 via EdWeek, July 2025; EEF Mathematics Mastery primary project page; WWC Reading Recovery intervention brief; Bradbury 2016, Adv Physiol Educ (PubMed 28145268). Repo: AGENTS.md, docs/courses/LESSON-DAY.md, scripts/dayshape.py, scripts/school_year.py, data/plans/day-budget.csv and frames.csv, ELA grade 1 frame and DEFAULTS, sample days.

</div>
