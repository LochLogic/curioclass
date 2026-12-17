# Rethinking the tool collection

Dec 8, 2026 · @Lemay

## Bottom line

The catalog's architecture is wrong, and most of the built work is better than feared. One themed tool per catalog topic matches nothing the written curriculum asks for. Of 1,937 days that name a tool, none names a catalog tool outside the old grade 4 math pilot.

The curriculum asks for something much smaller and plainer:

- **Math:** 12 instrument families cover 99% of 2,196 tool mentions (number line, tape diagram, area model, grapher, place value, data displays and so on). Most K to 8 uses are drawn on paper by design.
- **Science:** about 60 one-phenomenon models, about 26 of them marked key, all unbuilt.
- **ELA and social studies:** four plain tools across 211 unit plans (a writing page, a closed reference set, a recorder, a map maker). 190 plans say "Tools: None".
- **Computer science:** one editor with a few toy pages.

Three findings should change the plan:

1. **The instruments the days ask for by name were built outside the catalog.** Graph Studio, Microscope Bench, Living Earth, Circuit Bench, Sky Dome and Voice Lab sit under "Curiosities", built and not signed off. Graph Studio alone answers the largest screen-only ask in math (189 days).
2. **"Worksheets in a widget" is true in one corner only.** K to 8 language, social studies, and K to 2 health and SEL are mostly themed quizzes on shared shells. The STEM tools and the 153 mid-stage builds are bespoke and well engineered. Their problem is that no day asks for them.
3. **The fun is in Recess and the Curiosities.** No live catalog tool in ELA, social studies, ELD, library or CTE scored a 3 for fun; six of 18 built Recess and curiosity pieces did. They ask no questions, and the consequence is the feedback.

Recommendation: stop treating the 800-row catalog as a build queue. Replace it with six classes of tool, each pulled by a plan and joined by skill id, and put the fun inside the instruments and on the Recess shelf. FOUNDATION section 6 already says this. What is missing is the list and the check that enforce it.

Limits of this review: nothing was played or rendered, so fun scores are estimates from code. About 500 unbuilt specs were judged from their concept paragraph alone.

## Inventory

The repository holds 823 tool folders: 92 live, 153 built but not live, 564 specs or ideas, and 23 Recess games and Curiosities outside the catalog. Each was judged on what the student does over and over, whether that loop forces the target thinking, whether feedback is a consequence or a mark, fun (0 to 3), sameness, and fit to a real day.

| Slice | Count | What it is | Verdict |
| --- | --- | --- | --- |
| Live math, science, computer science | 31 | 10 models, 8 games where the idea is the mechanic, 5 instruments, 1 themed quiz. Seven of 14 math tools sit in Algebra II | Keep 27 (6 with a named rework), shelf 4 |
| Live arts, health and PE, SEL | 30 | 13 real studios, instruments or models. 12 are a quiz in whole or part. Eight K to 2 health and SEL tools share one three-mode shell | Keep 13, shelf 8, rework 7, harvest 2 |
| Live ELA, ELD, social studies, CTE, library, languages | 22 | 8 themed quizzes, all K to 8. Six K to 2 tools are one shell with six skins. The three economics and money models are good | Keep 12, rework 5, harvest 3, shelf 2 |
| Recess games and Curiosities | 23 | 9 live games, 9 built and unsigned, 1 unread outside build, 4 idea cards | Keep the shelf. Promote 6 curiosities to course instruments |
| Built, not live | 153 | Bespoke single-topic builds with real engines. No two share a round-and-score loop; median shared code is 4.5%. 61% sit in subjects with no written course (arts 58, computer science 20) | Finish about 10, rework 26, freeze 113, retire 10 |
| Specs: ELA, social studies, ELD, library | 292 | 15 mechanics under 292 themes. Three families hold 75%: classify against a key, walk a script, fill a frame | Keep 24, fold 138 into about 20 shared instruments, drop 130 |
| Specs: math, science and the rest | 272 | 15 mechanics. Every K to 8 math spec read is one template: mascot, fixed rounds, a trick round, a printed album. About 10 of 111 math specs accept your own numbers | Keep 33, rework 86 (59 math ones collapse into about 14 instruments), shelf 76, drop 77 |

### What the curriculum uses today

- **The grade 4 math pilot** names six catalog tools on 17 of 60 days. Its own verdicts were mostly "partly fits" or "does not fit". Only Community Plot Planner got "Fits".
- **Ferris Wheel** matches an Algebra II ask exactly (days 122 to 124). **Beat Buddies** matches the music K to 2 frame almost word for word. **Egg Carton Factory** is the one mid-stage tool a plan adopts as key.
- Nothing else is named by any plan.

### What the best ones share

Motion Graph Match, Smoothie Lab, Undo Machine, Two Trains, Poll Workshop, Game Remix, Beat Lab, Germ Spread Sim and Concert Ticket Market are the strongest. The pattern is reusable:

- A free mode first, with challenges optional.
- Feedback says what happened, not right or wrong.
- Two linked views, or indirect control of the quantity being judged.
- "It cannot be done" is a legal answer.
- No lives, and no timer except an optional rush mode.

### What the weak ones share

- **Tap to hear, then pick one of three.** The language the standard wants is spoken off screen; the tool checks a tap.
- **The screen does what bodies should.** Habit Hero, Safety Street and Lunch Tray Builder offer obvious choices where the health rows ask children to wash, buckle and fit a helmet.
- **The tool does the thinking.** Field Lines, Outbreak Model and Decision Tree compute what the student should reason out.
- **Content at the wrong grade.** Moon Phase Model is catalogued grade 6 for a grade 8 skill. Factor Forge teaches a method and number range the grade 6 row does not use. Label Detective opens on calories, which the health rows rule out.

### How the collection got this way

Specs were written one per catalog module, for a student working alone, with format variety set by quota. The 153 mid-stage tools were then built one fresh Codex chat each, mostly on 2026-11-09, and reviewed only by Codex. No child or teacher has played any of them. The modules were skill topics; the courses that came later are knowledge units built on anchor texts, sources and a few representations reused for years.

Per-tool tables for the mid-stage builds and both spec sets are in the project files under `tools-rethink/`.

## Fit against the curriculum

The curriculum reuses a few representations for years, and the catalog gives each topic a new picture used once. That mismatch, more than quality, is why almost nothing joins.

### Math: demand against supply

Counts are tool mentions in `days.csv` across 15 math courses.

| Instrument family | Mentions | What exists | Gap |
| --- | --- | --- | --- |
| Calculators | 415 | Nothing, and no plan asks us to build one | None. A device the room has |
| Coordinate plane and grapher | 367 | Graph Studio (built, unsigned); `kit/graphing.js` inside 10 tools | No inequalities, no predict-then-reveal, no linked table |
| Number line, double number line, fraction strip | 313 | A documented engine that is not in the kit; one class inside Roller Coaster Rounding | The whole instrument. The pilot's largest ask |
| Area model and array | 269 | Marching Band (stops at 5 by 5); Algebra Tile Studio (mid-stage) | Fraction, decimal and symbolic sides |
| Tape diagram | 227 | Nothing built or specced | Everything |
| Place value, base-ten, ten-frame | 208 | Nothing open | Everything |
| Data displays | 138 | `kit/data-desk.js`; Box Plot Builder (mid-stage, takes your own data) | Linked displays of one data set |
| Statistical simulation, normal curve | 76 | Poll Workshop covers sampling | Re-randomization, power, normal areas |
| Ratio table, geometry drawing, spreadsheet, equation balance | 167 | Compass and Straightedge (built, appears static) | A dynamic construction view |

Two cautions keep this from becoming a new build list:

- **Most K to 8 mentions are paper on purpose.** 71 of 76 K to 8 math unit plans say no digital tool. The student making the drawing is the point.
- **Screen manipulatives barely beat physical ones.** The main meta-analysis gives d = 0.15 against physical, 0.00 for one-day use and about 0.5 past six days ([Moyer-Packenham and Westenskow 2013](https://blogs.sd38.bc.ca/sd38mathandscience/wp-content/uploads/sites/14/2020/06/VMMetaAnalysisPaper.MoyerPackenhamWestenskow.pdf)). Reuse is what pays.

A digital instrument earns its place where print cannot follow: cuts that cannot be folded (thirds, fifths, tenths), zoom between two decimals, a table linked live to a graph, thousands of samples, feedback on each try.

### Math: the ask nobody named

Practice with feedback is the largest unnamed need. "Warm-up" appears in the day note on 153 days of grade 2 and 134 each of grades 3 and 4. Multiplication fluency is listed on 240 days. The pilot asked for a column-practice template and a missing-number set and found neither. This is also what a skill-keyed Tier 3 overlay would run on.

### Science

The demand is real and thin per tool: 207 simulation mentions across 62 names, with the median model used on 3 days in one course. Biology and chemistry plan whole sections around a model. Physics marks all eight of its asks light.

- Of 36 screen-tool asks in the eight science ask files, 3 are answered or nearly, 22 partly, 11 not at all.
- The catalog guessed the phenomena before the units existed. Collision Lab is a grade 11 build of something grade 8 lists as a key tool that does not exist.
- Every ask carries the same rules: predict before reveal, model output is never evidence, a printed run for every screen case, and the teacher judges explanations.
- The evidence supports this class best: g = 0.62 against no simulation, and more with guidance ([D'Angelo et al. 2014](https://www.sri.com/wp-content/uploads/2021/12/simulations-for-stem-learning-executive-summary.pdf)).

### ELA and social studies

The course owns the text and the sources, so a themed tool has to bring a second curriculum with it. The plans refuse that on purpose.

- **Asked for:** a plain offline writing page, a closed reference and search set, an audio recorder (the one key tool in ELA), and a map maker. The map maker serves about 20 progression rows from grade 2 to grade 10, including the Region Map Maker issue and the World History I layer editor.
- **Unasked, with real room:** a word builder for the K to 3 foundations stations, where two of three stations run with no adult and no feedback; and a sentence combiner, which the ELA approach allows by name.
- **Should be refused:** comprehension and vocabulary games, tools that judge writing, and role play on hard history. At least 12 progression rows already ban simulation in their notes.

### Other subjects

- **Computer science:** the tool is the subject. One editor (blocks and Python, trace, tests) plus toy pages. Several standards are part met until it exists.
- **Arts:** a keyboard, a beat and notation tool, a color mixer, a frame player. Real studios fit; artist quizzes do not. Every frame says no student device.
- **Health:** at most a label and source check on one teacher screen.
- **PE and SEL:** effectively nothing. The work is bodies, voices and conversation.
- **Library:** one closed invented web, the same build as ELA's reference set.
- **ELD:** replay of a model sentence, and nothing that records or scores.

### Where tools are forced

- 93 of the 153 mid-stage builds are in subjects with no written course.
- 291 ELA and social studies concepts stand against four asks.
- The older coverage ledger (`data/coverage.csv`) still credits catalog tools with teaching standards. It is generated from the catalog and its unit column is empty on all 2,399 rows.

## Architecture

Six classes of tool replace the per-topic catalog. Each has its own bar, and a plan pulls a tool in by skill id. Nothing is pushed from a catalog row.

### The six classes

| Class | What it is | Bar it must clear | Rough size | Saved from existing work |
| --- | --- | --- | --- | --- |
| Open instruments | A representation the student thinks with, used across grades: number line, tape diagram, area model, place value, grapher, data desk, sampling simulator, map maker, word builder | A free mode, accepts your own numbers or material, and challenge sets keyed to skill ids and days. Has a paper twin | About 15 to 20 | Graph Studio, `kit/graphing.js`, `kit/data-desk.js`, Poll Workshop's sampler, Box Plot Builder, Algebra Tile Studio. About 100 math specs become presets and challenge sets |
| Science models | One phenomenon the room cannot show: too small, slow, large or dangerous | Written from the unit's ask. Predict before reveal, output labelled as a model, a printed run, teacher judges explanations | About 26 key first, then light ones | Microscope Bench, Living Earth, Circuit Bench, Sky Dome, Voice Lab, Moon Phase Model, Collision Lab, Punnett Predictor, Bug Hunt, Living Pond |
| Mechanic games | A hard idea that is itself the game's move | The eight tests below, plus children choosing a second go | A handful per subject | Motion Graph Match, Smoothie Lab, Undo Machine, Two Trains, Robot Dance, Egg Carton Factory |
| One practice engine | Short spaced practice keyed by skill id, drawing on the course's own items | Feedback names the error. No public score; timing only against your own last run, after accuracy | One engine, a few templates | Nonsense Words, Sight Words, the pilot's column-practice ask. Also runs the Tier 3 overlay |
| Workbenches | Plain production surfaces for ELA, social studies, library and computer science: writing page, reference set, recorder, source desk, timeline, code editor | Real material comes in from the lesson, the student makes a product, it prints or saves, the tool never grades open thinking | About 8 | Poet's Workbench, Game Remix's interpreter, Code Tracer, Hamburger Paragraph's write-your-own mode, Wonder Wall's class board |
| Recess shelf | Real games and open sandboxes that claim no standard | Fun and craft only | As it grows | Chess, Go, Untangle, Ripple, Farlight and the rest. The good off-course builds move here |

The honest caveat on the practice engine: it is the class most likely to become a worksheet in a widget. It should be plain and say so. Where the feedback can be a consequence on a representation (the cut appears, the arrow lands), the practice belongs inside that instrument as a challenge set.

### Where the fun goes

Fun lives in two places, kept apart: playful challenges inside the instruments, and the Recess shelf. Nothing sits in between.

- A game where the idea was the mechanic taught more than the same game with a quiz between levels, and children stayed about seven times longer in free choice (Habgood and Ainsworth 2011, read through a [press account](https://www.kqed.org/mindshift/20765/whats-the-secret-sauce-to-a-great-educational-game)).
- Games against ordinary teaching average g = 0.33, falling to 0.08 for a single session ([Clark et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4748544)). A tool met once a year is the weakest case.
- Points, streaks and mascots are not shown to cut learning. The case against them is later interest and decoration that distracts.

### The admission test

The technical contract (one offline file, no network, nothing collected) stays. A spec must also pass these before any build:

1. **Loop sentence.** One sentence says what the student does over and over, and its verb is the target thinking. "Pick an answer" fails.
2. **Swap test.** If another topic's questions could be dropped in without changing the loop, it is a themed drill.
3. **World feedback.** A wrong try shows its consequence in the model. A mark alone fails.
4. **Guess-proof.** A random clicker cannot pass faster than a thinker. A script can measure this.
5. **More than one way** to be right, or usefully wrong, in at least half the challenges.
6. **Ladder and fade.** Difficulty rises, help fades, and there is honest content for three sessions or more.
7. **Nothing bolted on.** No points, badges or countdown as the reason to continue.
8. **Bridge out.** The day plan carries the step from play to standard notation, with a paper exit.

Before a game goes live, five children try it, free to stop. The record is whether they choose a second go.

### Refusals, written down

- No student-facing tools for PE or SEL, and no solo screen tools in K to 2.
- No comprehension-skill or isolated vocabulary games, and no tool that judges writing or talk.
- No role play or simulation on hard history.
- A refused instrument gets a row in the instrument list, so it is not proposed again.

### How tools get mapped

Today nothing tells a section writer which tools exist, and nothing checks a tool name. The sequence brief points at a "tools file" that was never made. The fix is small and can land before more sections are written:

1. **`data/instruments.csv`** becomes that file: id, class, subjects, the progression models it serves, state (exists, asked, refused), tool folder, issue, paper twin.
2. **The `tools` column** in every `days.csv` takes instrument ids only. One pass normalizes the 151 strings in use now.
3. **`data/plans/<course>/tool-asks.csv`** holds each ask as data (instrument, skill, day, key or light, job, minutes). `TOOL-ASKS.md` is generated from it.
4. **A demand script** writes one table of skill, instrument, days and items, and joins the gate. It fails on an unknown name, an ask with no row, and a "does not exist" with no pending marker.
5. **One paragraph in the kit** tells writers to name a tool only by instrument id, or to write "does not exist" and add an ask. Most days need none.

The join already half exists. Every check item carries a skill id, every day lists its skills, and the progression's model columns are a checked vocabulary. Where math days use those model ids, they agree with the day's skills on 93% of days. No progression row has to change.

### What happens to the catalog

- **Live tools** stay live. The 52 keeps hold their place; quiz-shell tools give up their art and audio as print cards.
- **Mid-stage builds** freeze. About 10 are finished against real asks, and the rest wait for a plan or move to the shelf when good.
- **Specs** are never deleted. Keeps stay; reworks become presets and challenge sets on an instrument; drops are marked so no queue picks them up.
- **`data/coverage.csv`** is retired in favor of the generated demand table.

### Order of work, once tool work restarts

1. The instrument list and gate check, in note mode on math and science. This is curriculum plumbing and can go ahead of the tool restart.
2. Sign off the six curiosities that answer named asks.
3. The number line and the practice engine, since the pilot asked for both.
4. The map maker, which is the one key build in social studies.
5. Key science models, one course at a time, as each course reaches its finish.
6. Tape diagram, area model and place value, where a plan marks a day that print cannot serve.

## Decisions for Lemay

Nine calls, in the order they unblock work. Each has a recommendation.

| # | Decision | Recommendation | Why |
| --- | --- | --- | --- |
| 1 | Replace the per-topic catalog with the six classes as the only build queue | Yes. Freeze the catalog; delete nothing | Zero days name a catalog tool; reuse is where the evidence is |
| 2 | Land the instrument list and gate check now, before more sections are written | Yes, in note mode first | It is curriculum plumbing. Every new section otherwise adds free-text tool names to clean up later |
| 3 | May a plan name a free, account-free outside tool (as grade 7 math already names GeoGebra)? | Yes for light uses with a paper path; never as a key tool. Prefer our own where one is built | It touches the offline promise. Graph Studio exists, so the grapher need not go outside |
| 4 | Promote the six curiosities that answer named asks to course instruments, and sign them off first | Yes | They are the closest work to real demand and the best craft in the repository |
| 5 | Build one plain practice engine keyed by skill id, in place of themed practice tools | Yes, and accept that it is plain | It is the largest unnamed need, and the Tier 3 overlay needs the same thing |
| 6 | Adopt the refusals: no student tools for PE or SEL, no solo K to 2 screens, no comprehension or vocabulary games, no judging of writing | Yes. Harvest the art from the K to 2 quiz-shell tools as print cards | The plans and frames already say this; the catalog does not |
| 7 | Fate of the 153 mid-stage builds | Finish about 10 against real asks, freeze the rest, move the good off-course ones to the shelf later | 61% are in subjects with no written course |
| 8 | Require the eight-point admission test and a five-child play test before a game goes live | Yes | No child or teacher has played any mid-stage build |
| 9 | Rescope the contract audit issue (#121) | Audit only tools that survive decisions 1 and 7 | Auditing 190 folders against the old contract mostly checks tools no plan will use |

### Open questions this review could not settle

- **Does the fun hold up in play?** Every fun score here is read from code. A short play pass on the top 15 would confirm or overturn the ranking.
- **Is Compass and Straightedge static?** Its notes suggest it cannot drag a point, which Geometry's ask needs. Not checked in code.
- **How much math demand is missing?** Kindergarten names no tools on any day, and grade 2, grade 8 and geometry under-fill the column. Five high school courses have no unit plans, so 422 of their tool-days carry no job or minutes.
- **Applets per year in comparable programs.** Counts for Illustrative Mathematics and OpenSciEd were not found.

### Small faults found on the way

- `tools/sight-words/notes.md` has unresolved merge conflict markers.
- Tether Drift is built and marked Recess but missing from `data/recess.json`.
- World Geography I unit 9 names a key tool that does not exist and has no tool-asks file.
- Star Life Story has an empty source file, and Dancers on Tour's own record says its goal cannot be completed.
- Blend Bakery plays tones in place of phonemes until voice is recorded.
