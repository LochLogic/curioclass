# Worksheets: printable practice sheets (plan)

Status: LIVE 2026-11-03, 1,008 sheets built across 204 classes; concept lists for all 215 classes (7,116 sheets after the 2026-11-04 trim, from 8,947).
Started 2026-11-01 (Cory). Track 2, Supply Closet, item 6 in docs/ROADMAP.md.

## What it is

A Supply Closet shelf of print-ready student worksheets a teacher can hand out tomorrow: **about 30 hand-written per
class** (40 to 50 until the 2026-11-04 trim), plus generator sheets, for
every class Curio Class covers, K-12. Each worksheet is hand-designed around one skill or idea from a topic, prints
on US Letter in black and white, and comes with a teacher page (answer key and notes).

This is not the Worksheet Generator (docs/SUPPLY-CLOSET-PLAN.md, "Generators"). The generator makes endless
random practice from templates; these are authored sheets, each one designed. Since 2026-11-03 (Cory, after reviewing
the 15 generators) the generators come first for procedural practice: a concept-list row a generator can make is
backed by it rather than written (the row keeps its title and its place in the year; its link opens the generator with
the right settings), and writers spend their time on the sheets a generator cannot make: K-2 picture sheets, passages,
sources, hard history, arts, health and SEL. By type, about one planned sheet in six is a generator candidate; the
layout types (organizers, planners, frames, logs, reflections) are covered when they do not name a particular text.
The first 15 generators went live as a test group on 2026-11-03 (/closet/worksheets/make/, docs/SUPPLY-CLOSET-PLAN.md
"Generators"); the worksheets shelf links to them.

## One list per class (`unit` in the code)

Cory chose "by class" (2026-11-01): a list for each class a teacher actually teaches.

| Subjects | One class per | Classes |
|---|---|---|
| ELA, Health, PE, Visual Arts, Music, Theater, Dance, Media Arts, Computer Science, SEL, ELD, Library | grade, K-12 | 156 |
| Math, Science, Social Studies | grade, K-8 (grade 6-8 Social Studies is its course: World Geography, World History, US History to 1877) | 27 |
| High school courses | course: Algebra I, Geometry, Algebra II, Precalculus, Statistics, Calculus; Earth and Space, Biology, Chemistry, Physics, Environmental; World History, US History since 1877, Government, Economics, Economics' Personal Finance list (units 8 and 9), Psychology | 17 |
| CTE | grade 6-8 (Career Exploration), then course: Career Pathways | 4 |
| World Languages | proficiency level, not grade: Spanish and ASL Novice (K-5), Novice (6-12), Intermediate, Advanced; French Novice, Intermediate, Advanced | 11 |
| **Total** | | **215 classes, 7,116 worksheets** (8,947 before the 2026-11-04 trim) |

`python scripts/check_worksheets.py --units` lists them all; `--modules <unit-id>` lists the topics a class covers.
The classes come from `data/courses.csv` and `data/modules.csv`, so a new topic shows up in its classes automatically.

## The concept lists

`docs/worksheets/<subject>.md`, one file per subject (Arts split by discipline, Health and PE split). Each class is a
section, in course order:

```
## ela-3: Grade 3 English Language Arts

| # | Worksheet | Type | Topic | Students |
|---|---|---|---|---|
| 1 | Who Is Telling? Point of View Sort | Practice | Point of View | Sort 12 short passages by narrator (first or third person), then rewrite one from the other view. |
```

- **Worksheet:** a specific, teacher-friendly title. Never "Fractions Practice 2".
- **Type:** one of the types below.
- **Topic:** the topic title from `data/modules.csv` (the sheet links to its topic page, and through it to the
  standards, tools, Word Wall and chart). "-" only for a class with no topics yet (French).
- **Students:** what students actually do on the sheet, in one sentence (6 to 30 words), concrete enough that a
  writer can build the sheet from it.

### Rules for a class's list

1. **30 to 45 rows** (about 30 hand-written, generator rows on top, since the 2026-11-04 trim). Every topic gets at
   least 1 (2 where it fits; ELA's small topics are a roadmap item), roughly in proportion to its size. Row numbers
   are ids: never renumber, gaps are fine.
2. **In teaching order:** the order a teacher would use them across the year, topic by topic, with a few review
   sheets at natural checkpoints.
3. **A real mix of types.** At least 4 types per class, no type over 60%. Math leans on Practice and Apply; history on
   Source analysis, Timeline and Map; science on Lab, Diagram and Data and graphs; arts on Critique, Planner and Log.
4. **Grade-right.** K-1 sheets are mostly pictures, tracing, circling, cutting and gluing, and drawing, with a few
   words a teacher reads aloud. Reading load grows with the grade.
5. **Distinct.** No two sheets in a class do the same thing. Consecutive grades build on each other rather than
   repeating (grade 4 fractions are not grade 3 fractions).
6. **Paper is the product.** Nothing needs a device. Sheets that pair with a Curio Class tool say so in the Students
   line ("after the tool", "while using").
7. **No busywork.** Word searches and coloring-only sheets are out. A Puzzle sheet must make students use the
   skill: a color by code where each space's color comes from solving its problem, a cross-number with real
   computation, a maze you escape by choosing right answers, a logic grid built on the content.
8. **Vocabulary sheets sparingly** (at most 3 per class): Word check on the Word Wall shelf already does matching.
   A Vocabulary sheet here does something more (sort, use in context, draw it, word map).
9. **House rules:** no em dashes, "Curio Class" never "Curio" alone, hard history and health guardrails
   (docs/agents/STANDARDS.md), and nothing that needs a student's personal or family information.

### Types

| Type | What it is |
|---|---|
| Practice | Focused skill practice with a worked example at the top |
| Apply | Word problems, scenarios or real-world tasks that use the skill |
| Read and respond | A short passage (original, or public domain) with questions |
| Organizer | A graphic organizer: Venn, cause and effect, story map, claim and evidence |
| Diagram | Label, draw or complete a diagram |
| Data and graphs | Read, make or interpret a table, chart or graph |
| Lab | Record sheet for an experiment or investigation: question, prediction, data, conclusion |
| Map | Map reading, labeling or making |
| Timeline | Build or read a timeline, sequence events |
| Source analysis | Read a primary or secondary source (text, image, chart) with guiding questions |
| Writing frame | Scaffolded writing: sentence starters, paragraph frame, outline |
| Vocabulary | Use words in context, sort, word maps, draw it (not plain matching) |
| Review | Mixed review or quick check across a topic or several |
| Planner | Plan a project, performance, design or investigation |
| Reflection | Self-assessment, goal setting, journaling prompt |
| Log | Practice log, fitness log, listening log, observation log over time |
| Critique | Look at a work (art, performance, code, writing) and respond with criteria |
| Puzzle | Logic puzzle, cross-number, code, riddle that requires the skill |

## The sheet (for when they are built)

Not part of the concept lists; this is the layout every built sheet will share.

**Student pages (1 or 2 Letter pages):**

1. Header: Name, Date, Class lines; the worksheet title; grade and subject in small type.
2. **I can** line, from the topic.
3. **Directions** in plain words. K-2 directions are short, with a small picture, and the teacher reads them aloud.
4. **Example** box: one worked example or model answer (Practice, Apply, Writing frame).
5. **Part A, warm up:** 2 to 4 easy items.
6. **Part B, main:** the core of the sheet, 6 to 12 items or one extended task.
7. **Part C, stretch:** 1 or 2 harder or open items.
8. **Check yourself:** a short self-rating ("I can do this: on my own / with help / not yet").
9. Footer: "Curio Class, CC BY 4.0, curioclass.org/..." like every closet item.

**Teacher page** (the same page with the key switched on): answer key (or a model answer and a short rubric for open tasks), the topic and its standard
codes, time (10 to 30 minutes), materials (scissors, glue, crayons), the tool it pairs with, and one line on common
mistakes to watch for.

## Formats teachers love

Sheets are built from item formats, each drawn by the shared viewer from a few lines of text; the viewer handles
layout, lines, boxes and the answer key. The table is a starting set of examples, **not a limit** (Cory, 2026-11-01):
variety is the goal, and any format a teacher would enjoy that prints well gets added to the viewer when a sheet
needs it.

| Format | Looks like | Good for |
|---|---|---|
| Fill in the blank | Sentences with blank lines; optional word bank box | Vocabulary in context, grammar, science and history facts, math facts |
| Cloze passage | A short passage with every so often a word missing | Reading, spelling patterns, content review |
| Short passage and questions | An original passage (K-2: 40-80 words, 3-5: 120-250, 6-8: 250-400, 9-12: 400-700) with multiple choice, short answer and "find the sentence that shows" | ELA reading, content-area reading, ELD |
| Color by code | A line drawing split into numbered spaces; solve each problem, its answer picks the color from a key | Math facts, parts of speech, sorting (noun = blue). Key uses color names, and the answer key shows numbers, so it works on a black and white printer |
| Draw and label | Empty frames, shape outlines or a partly drawn diagram | Science diagrams, story scenes, art planning |
| Shapes and geometry | Generated shapes, grids, dot paper, tangram pieces, symmetry halves to finish | Geometry, patterns, art, early math |
| Cut and sort / cut and glue | Cards with dashed cut lines and labeled sorting columns | K-5 sorting (living or not), sequencing, matching |
| Match | Two columns to connect with lines | Terms and pictures, cause and effect |
| Circle, mark, trace | Pictures or words to circle, X out or trace on dotted lines | K-1 letters, numbers, beginning sounds |
| Maze | A maze whose turns are answers; right answers lead out | Any skill with clear right answers |
| Number line, ten frame, clock, place-value chart, coordinate grid, fraction strip, hundred chart, music staff, map outline, timeline | Generated from one line of spec | Math, music, social studies |
| Cross-number, crossword with real clues, secret code, riddle | Answers fill a grid or spell a message | Review that checks itself |
| Organizer | Venn, T-chart, story map, frames | Thinking and writing |
| Write it | Lines with sentence starters, word count box | Writing at every grade |

**Pictures:** one shared library of a few hundred simple black line-art SVG icons (animals, food, objects, people,
tools, science gear), named so a sheet can say `count: 7 apple`. Color by code drawings are vector line art with
numbered spaces, kept in the same library, so a new picture is added once and reused across grades. Everything is
outline art with no fill, which prints clean and leaves room to color.

**Passages:** short originals written for Curio Class and stored as plain text inside the sheet, or public-domain
texts by name. Each passage is checked for grade-level readability and never reused across grades.

## Size and delivery

Agreed 2026-11-01 (Cory): keep the collection light by storing text, not pages, images or PDFs.

- **Source is text.** One file per class, `data/closet/worksheets/<unit-id>.md`, holding its sheets as
  `key: value` headers and format blocks (above), with answers inline. About 2 to 4 KB per sheet, so 25 to 40 MB for
  the whole collection, and an edit is a one-line diff.
- **No raster images and no PDFs.** Pictures come from the shared SVG icon library and generated diagrams. A teacher
  makes a PDF with the browser's Save as PDF if they want one.
- **About 450 deployed files, not 10,000.** One static page per class lists its sheets (indexable: every title and
  description), one compact data file per class (about 20 to 40 KB compressed), and one shared viewer page
  (`/closet/worksheets/sheet/#<unit-id>/<n>`) that draws a sheet in the print layout. This keeps the site far under
  the host's file-count limit (Cloudflare static assets: check the current cap, about 20,000 files on the free plan).
- **One page, two copies.** "Show answer key" flips the same page between the student copy and the teacher page.
  Print defaults to the student copy, so a key never goes out by accident.
- **Print sets.** "Print all sheets for this topic" sends several sheets in one print job.
- **No new libraries or fonts.** The viewer is one small shared script with the site's print CSS, nothing from other
  hosts.
- **Search:** the class pages carry search. If single sheets need to rank later, the most used few hundred can be
  pre-rendered as static pages and still stay well under the limit.

A checker verifies every answer key (computed for math, looked up for facts, a human pass for open answers).

## Pilot (2026-11-01)

Ten sheets built end to end, one per band and format family, live on the shelf with `--closet`:

| Class | Sheet | Tests |
|---|---|---|
| Kindergarten Math #1 | Count the Caterpillar | trace, number chain, read-aloud directions |
| Grade 1 ELA #1 | Blend Builders | icon pictures, word blanks, cut and sort |
| Grade 3 Math #11 | Odd and Even Products Color by Code | computed color by code |
| Grade 3 SEL #7 | Comic Strip Choices | comic panels, cut-and-glue replies |
| Grade 4 ELA #1 | Theme Hunt | original passage, multiple choice, written response |
| Grade 4 Math #48 | Lines of Symmetry: Find and Finish | vector shapes, dot-paper halves |
| Grade 5 CS #22 | Binary Mystery Picture | computed hidden picture |
| Grade 7 Science #11 | Melting Ice Temperature Log | lab data table, graph grid with a sample key line |
| Grade 8 US History #31 | What to the Slave Is the Fourth of July? | primary source, hard history |
| Algebra I #19 | Spot the Solving Mistake | fix the mistake, answers checked by substitution |

**How it works now**

- **Source:** `data/closet/worksheets/<unit-id>.md` holds a class's built sheets. A sheet is a `# N. Title` heading
  (matching its concept-list row), header lines (minutes, materials, ican, directions, mistakes, notes, pairs), then
  `## Part` sections of blocks. The block kinds and their syntax are documented in `scripts/worksheets.py`: text,
  example, fill, choice, write, lines, draw, trace, chain, picword, count, sort, table, chart, graph, passage, source,
  colorcode, binary, symmetry, halves, comic, replies, fixit, match, numberline, tenframe, clock, venn, timeline, cards,
  maze, code, staff, rate. `python scripts/worksheets.py --preview <unit> out.html` renders a class's sheets to check by eye. `{answer}` anywhere is a blank on the student copy and the
  answer on the key.
- **Check:** `python scripts/worksheets.py` (also run by the build, which stops on a bad sheet): titles match the
  concept list, required headers, every choice has one right answer, every written prompt has a model answer,
  color-by-code and binary keys are computed, fix-the-mistake answers are substituted into the equation or
  inequality, passage length is in range for the grade, no em dashes.
- **Site:** `/closet/worksheets/` (classes by grade, ready counts), `/closet/worksheets/<unit-id>/` (all 215 class
  pages: the year in teaching order, ready sheets linked), `/closet/worksheets/sheet/#<unit-id>/<n>` (the viewer:
  Student copy or Answer key and teacher page, Print, previous and next). Data: one JSON file per class with built
  sheets. Pictures: one file per icon in `data/closet/worksheets/icons/`, joined by the build into `/assets/ws-icons.svg`. The shelf adds 227 files.
- **Print:** student copies print on 1 or 2 Letter pages (kindergarten 1, the rest 2); the key prints the same pages
  with answers in red, then the teacher page. Checked in headless Chrome, not yet on a real printer.

**What the pilot taught**

- Rendering found real bugs a checker could not: a doubled trace numeral that read as "11", accepted answers printed
  on the student copy, smiling faces on a sad comic character, two icons nobody could name (clam, flashlight). Every
  new format needs one look at the printed page before it scales.
- Picture words for K-1 need unambiguous icons. The word's printed ending helps ("__am"), but each new icon should be
  checked by someone who has not seen its label.
- Most sheets run 2 pages. That suits grades 3-12 (front and back); if Cory wants one page as the norm, trim Part C
  or tighten spacing.
- Facts in keys need sources: the Douglass excerpts follow the 1852 pamphlet and carry a note to check them against
  a scan before printing; one unverified claim was cut from the key.

**For Cory**

1. Look at the ten sheets (both copies) and say what to change in the layout before more are built.
2. One page or two as the norm?
3. The viewer needs JavaScript to show a sheet; class pages work without it. Fine for teachers, or also pre-render
   the most used sheets as plain pages later?

## Build waves

| Wave | Sheets | Which | Status |
|---|---|---|---|
| Pilot | 10 | one per band and format family | done 2026-11-01 |
| 1 | 398 | each class's first sheet and one from mid-year (world languages held) | done 2026-11-01 |
| 2 | 700 | three or four more per class, spread through the year | done (1,108 built; the last 100 brought in from a branch 2026-11-24) |

Each wave: writers grouped by subject build from a shared brief, check with `scripts/worksheets.py`, measure the real
printed length (kindergarten 1 page, others 2), look at their renders, and report adaptations and facts to verify.
Format problems found in a wave are fixed before the next one (after wave 1: equal-width blanks, taller tables, chart
row labels, the staff, graphs that print for students, code listings, teacher-only notes, italics and escapes).

## Order (proposed)

1. **Concept lists** for all 215 classes (this step). Cory reviews the lists.
2. **Pilot:** DONE 2026-11-01, ten sheets (above). Cory's review of them comes next.
3. **Build waves** by subject and band, core subjects first, with the answer-key check.
4. **Site:** `/closet/worksheets/` by grade and subject, a sheet page that prints the student pages, and a separate
   teacher page with the key (the key never prints on the student copy). Topic pages get a Worksheets row (done
   2026-11-03: the topic's authored sheets, ready ones linked, plus up to four generators preset for it).
5. **Spanish** for the student pages, then the native-speaker review (closet rule 6).
6. **Held collections** keep their holds: ASL sheets wait for the ASL sign-strip sample, hard history sheets get the
   fresh review, Spanish-language sheets the native review.
