# Supply Closet: teacher resources (plan)

Status: concepts AGREED by Cory 2026-10-26 (decisions at the bottom). This file is the implementation plan.
Phase A and Phase C's words (all 586 topics at the time; 762 of 797 on 2026-10-27; data/modules.csv had 814 topics on 2026-11-22) went LIVE 2026-10-27; deploy builds now use `--library --closet`.
Phases B, D and E went LIVE 2026-10-27 overnight (status notes under each phase). Phase F, the Teaching map, was built 2026-11-03 (status under Phase F).

The Supply Closet is the teacher-resources side of Curio Class: things to print and put up that go with the tools.
It is organized like a real supply closet, as shelves:

| Shelf | What | Keyed to | Phase |
|---|---|---|---|
| **Sub Day** | A print-ready packet for a substitute, one per tool | tool | B |
| **Word Wall** | Vocabulary cards and a student glossary | topic | C |
| **Posters and Anchor Charts** | Anchor chart per topic (finished and fill-in), a small set of year-long posters per band | topic / band | D |
| **Family Game Night** | Low-materials games to play at home, 2-3 per subject per grade | grade + subject | E |
| **Break Box** | Screen-free 1-2 hour projects for kids home on school breaks, 30 per grade (the Break Box section below) | grade | Live |
| **Brain Breaks** | Classroom resets of 30 seconds to 4 minutes, one card each (the Brain Breaks section below) | grade band | Live |
| **Teaching map** | A visual map of topics, with tools and closet items as pins, and suggested unit trails | topic | F |
| **Worksheets** | Authored print sheets, 40-50 per class, with keys (docs/WORKSHEETS-PLAN.md) | class | Pilot |
| Worksheet Generator | Generated practice sheets with answer keys; 26 generators live 2026-11-04 at /closet/worksheets/make/ | skill and grade | Test group |

## What the site already has (checked 2026-10-26)

- **797 topics** (2026-10-27; 814 on 2026-11-22) in `data/modules.csv` (586 when this plan was written, with about 10 per subject and grade in 252
  subject-grade rows). Each topic lists
  its standard codes at the **cluster** level (`3.NF.A`, not `3.NF.A.1`): 836 distinct codes across CCSS Math and ELA,
  NGSS, C3, NCAS, CSTA, WIDA, NHES and others.
- **Tools map to topics** through `data/tools-concepts.csv` (800 concepts, 83 built; 586 concepts and 74 built when this plan was written).
- **Standards pages exist**: `/standards/` lists codes by framework, `/standards/<code>/` lists the tools for one code.
  The code pages are noindex "until more tools are built", and most of them show only bench tools today.
- **There are no topic pages.** The tool page crumb shows the topic title with no link. Every closet shelf is keyed
  to the topic, so topic pages are the first thing to build (Phase A).
- **Search** (`/search/`) matches every typed word as a substring of the tool's title, topic, grade, subject and
  codes. A teacher who types the full code `3.NF.A.1` gets nothing, because the data holds `3.NF.A`.
- **Lesson plans** (`docs/LESSON-PLANS.md`) already end with a timed **Exit ticket**, and rule 3 already says a
  substitute who has never seen the tool should be able to run the plan. Print CSS for one-page plans is in
  `site/assets/curio.css`.
- **The build** is `scripts/build_site.py` (Jinja2, static, about 1,550 pages, nothing loaded from other hosts,
  checked by `check_site.py`). The Reading Room shows the pattern for a section that stays out of deploy builds until
  it is ready (`--library` flag, `library_live` in templates).

## House rules for everything in the closet

1. **Print first.** Every item prints on US Letter from the browser, black and white friendly (color is a bonus,
   never the only signal), with a small "Curio Class, CC BY 4.0, curioclass.org/..." footer.
2. **Specific or nothing**, as with lesson plans. An item that could belong to any topic is not worth printing.
3. **Static.** Built by `build_site.py` from files in the repo. No accounts, no saved data, no outside hosts.
4. **Checked.** Every shelf gets a checker in `scripts/` that the site build runs, like `check_plans.py`.
5. **Words rules** from `docs/agents/STANDARDS.md` and LESSON-PLANS.md rule 7: no em dashes, "Curio Class" never
   "Curio" alone, grade-level language in anything students read, hard history and health guardrails.
6. **Spanish** is built alongside English from Phase C on (Cory changed Q1, 2026-10-26). A native-speaker review is
   still recommended before the closet is deployed; until then each page with Spanish says it is a first draft.
7. **Review tiers** as for tools: Cory reviews every K-2 item and every sensitive one; others are spot-checked about
   one in four, plus anything a checker or verifier flagged.

## Site structure

```
/closet/                         Supply Closet home: the shelves, what's new
/closet/sub-day/                 Every tool that has a Sub Day packet
/closet/word-wall/               Word wall by grade and subject
/closet/anchor-charts/           Anchor charts and posters
/closet/game-night/              Family games by grade and subject
/topics/<module-id>/             NEW: everything for one topic (tools, closet items, standards)
/tools/<id>/sub/                 NEW: the Sub Day packet for one tool
/map/                            The Teaching map (Phase F; hidden for now)
```

- **Nav:** "Supply Closet" joins the main nav after Subjects once Phase B ships, gated like the Reading Room until
  then (`--closet` flag, `closet_live` in templates).
- **Topic page** (Phase A) is the hub every shelf links into: title, grade, subject, strand, standard codes, its
  tools (built and on the bench), and one row per closet shelf that has something for it. A shelf with nothing yet
  is simply not shown.
- **Tool page:** a **Sub Day** button after **Lesson plan**, and a "Print for this topic" line under the Teacher
  notes that links to the topic page.

---

## Phase A: Foundation (small, first)

**DONE 2026-10-26.** Topic pages (`module.html`, 74 in the sitemap), standards pages list topics first
(`standard.html`), tool and bench crumbs and the grade/subject topic cards link to topic pages, a "More for
{topic}" line under the teacher notes, search indexes topics and widens a full code to its cluster, and the closet
scaffold (`closet/home.html`, `closet/shelf.html`) builds only with `--closet` or `--preview`.

1. **Topic pages** at `/topics/<module-id>/` (template `module.html`), in the sitemap once the topic has a
   built tool or any closet item, noindex otherwise. Fix the tool page crumb to link to it.
2. **Standards pages point at topics.** `/standards/<code>/` lists the topics for the code first, then the tools.
3. **Search handles full codes.** In `search.html`, a term that looks like a code also matches its cluster prefix
   (`3.nf.a.1` matches `3.NF.A`). Add topic pages to `search-index.json`.
4. **Closet scaffold:** `/closet/` home and empty shelf pages behind the `--closet` flag, `closet.html` and a
   `closet` section in `curio.css` print rules (page breaks, the footer).
5. `check_site.py` covers the new pages (links, no outside hosts).

Done when: every tool crumb links to a real topic page, `3.NF.A.1` finds Fraction Trail's topic in search, and
`build_site.py --closet` builds an empty closet.

---

## Phase B: Sub Day (ships with every new tool)

A one-click packet a teacher prints and leaves on the desk. A skeleton with blanks, not a script.

**Status (2026-10-27): LIVE.** All 74 tools with plans have `exit.md` and a Sub Day page; each prints as five Letter
pages (checked in headless Chrome, not yet on a real printer). The cover has the QR code (Q2) beside the written link.
Shelf: `/closet/sub-day/`. Still owed: Cory's review of the K-2 checklists and the sensitive tools.

### The packet (in print order)

| Page | What | Source | New work |
|---|---|---|---|
| 1. Cover | Blanks for the teacher (below), plus the tool's name, URL, a QR code to open it, who drives, minutes, and the steps to open it full screen | template + `tool.json` | none per tool |
| 2. Lesson plan | The existing one-page plan | `plan.md` | none |
| 3. Teacher notes | How each button works | `notes.md` | none |
| 4. Exit tickets | Four tickets per page to cut apart; K-2 gets a class checklist instead | `exit.md` (new) | small |
| 5. Backup sheet | If the tool will not open: a generic "do the worksheet instead" sheet, auto-filled from the topic | template + topic + plan | none per tool |

**Cover page blanks:** date, class and period times, where the devices and the projector remote are, helpers,
"watch for", what to do with early finishers, where to leave the exit tickets. Lined space, nothing saved online.
Prefilled lines read from `tool.json`: "Students on their own devices" or "You drive it on the big screen", the
minutes, and "If the tool will not load, use page 5."

**QR code:** generated at build time as an inline SVG by a small Python encoder in `scripts/` (no package from the
web, nothing loaded at view time). Q2: worth it, or is the printed URL enough?

### Exit tickets: `tools/<id>/exit.md`

A short structured file, written by the plan agent in the same pass as `plan.md`:

```
kind: ticket            (or "checklist" for K-2)
---
1. Show me: Put 3/4 on the number line. | (between 0 and 1, three of four equal parts)
2. Explain: Why is 3/4 bigger than 2/4? | (same size parts, more of them)
3. Rate it: I can place a fraction on a number line.
```

- 1 to 3 items, written to the student, in the spirit of the plan's **Exit ticket** (the plan's part and the ticket
  must ask the same thing).
- Grades 3-12: a "show me", an "explain", and a self-rating (1 to 4). Answers in parentheses go on a teacher key strip
  at the bottom of the page, upside down, not on the tickets.
- K-2 (`kind: checklist`): the exit ticket stays oral or physical, so the page is a class list grid (names left
  blank) with the checks as columns and "got it / almost / not yet" boxes. The sub marks it while calling on children.
- Print: four tickets per Letter page (quarter sheets) with cut lines; one page of checklist for K-2.
- Checker: `check_plans.py` grows an `exit.md` check (kind, item count, answer key present for tickets, words cap,
  no em dashes, the plan's Exit ticket shares at least one bold term or key word with the ticket).

### The backup sheet (generic fallback)

One template per band that fills itself from the topic and the plan, so it needs no per-tool writing:

- **K-2:** "Draw it" box for the topic, "Show me with your fingers" prompts read aloud by the sub from the
  plan's Exit ticket, and a color-the-faces self rating.
- **3-5 and 6-8:** a frame sheet: what I know about {topic title}, two key words and what they mean (from the plan's
  bold terms, later from the Word Wall), one question I still have, then the exit ticket items as written work.
- **9-12:** a short written response built from the plan's goal ("Explain in your own words: {goal}"), the focus
  standard's topic, and the exit ticket items.

When the Word Wall ships, the backup sheet pulls the topic's words. When the Worksheet Generator ships (late
roadmap), the backup sheet becomes "print a generated practice sheet for this topic" and the generic frame stays as
the fallback for topics the generator does not cover.

### Pages and load

- One page per tool at `/tools/<id>/sub/` (`subday.html`), noindex (its content repeats the plan and notes). Print
  CSS forces a page break between the five parts. The button reads **Sub Day** and is only shown when `exit.md`
  exists.
- 72 tools with plans today means 72 new static pages on a 1,550 page site. Nothing runs on a server and nothing new
  loads at view time beyond one HTML page. The build stays a few seconds longer at most.

### Pipeline change (from now on)

- `docs/agents/PLAN.md`: step 9, write `exit.md` after the plan; report it with the plan.
- `docs/LESSON-PLANS.md`: a "Sub Day" section describing the packet and `exit.md`.
- `scripts/board.py`: a **Sub** column next to **Plan**.

### Backfill

The 72 existing plans get `exit.md` in one batch of plan agents (one tool each, they only write `exit.md`), grouped by
band. Cory reviews the K-2 checklists and the sensitive tools, spot-checks the rest.

Done when: every tool with a plan has a Sub Day button, the packet prints as five clean Letter pages, and new tools
arrive with `exit.md`.

---

## Phase C: Word Wall

**FULL COLLECTION LIVE 2026-10-27.** The grade 3 pilot (2026-10-26: 34 topics, 215 cards) was
followed by every other grade and subject: **all 586 topics, 3,533 cards, English and Spanish**, in 12 subject files
(`data/closet/words/<subject>.txt`, about 880 KB). `scripts/check_words.py` reports 0 problems and the closet build
runs it. A closet build makes 591 word pages (about 9.3 MB, roughly 16 KB each, before pictures); `check_site.py`
passes at 11,373 files against the 20,000 limit.
Print page per topic at `/topics/<id>/words/` with three formats (wall cards two to a landscape page, mini cards
eight to a page, a "My words" glossary) and three languages (English, Español, both), chosen on the page and
remembered, or set by link (`?format=mini&lang=both`). `/closet/word-wall/` lists the topics by grade; topic pages
get a Word Wall row. Checked in print preview (headless Chrome PDF) and at phone width.

Pictures (2026-10-27): every card has one in `closet/words/art/<module_id>/<word-slug>.webp`. Paintings come
from the local FLUX model through `scripts/wordart.py` (one flat house style, no text, never people; better prompts
in `closet/words/art/prompts.json`; contact sheets reviewed and misses redrawn). Cards showing a child doing an action (`people:` pictures, the K-2 movement words) are drawn by Codex gpt-image-2 through `scripts/wordpeople.py`, each image reviewed; so are `gpt:` cards, pictures the
local painter failed twice (Gemini after Codex if needed). `svg:` cards are diagrams drawn in
code by `scripts/wordsvg.py` from specs in `data/closet/words/diagrams.py` (1,672 specs; a spec of
`paint('prompt')` hands a card back to the painter). Still open: the **Spanish
review** (neutral Latin American, first draft, the print page says so), a real-printer test, and Cory's review of the
word lists. Signed languages (ASL) show hands and faces only as simple outlines, never photos of people. The finance
cards (grades 9-12 careers) are general definitions, not advice. The minutes-per-topic measure is for words only.

### The card

| Field | K-2 | 3-5 | 6-12 |
|---|---|---|---|
| Word | yes | yes | yes |
| Kid-friendly definition | 12 words max | 15 words max | 20 words max |
| Picture | required | required | optional (diagrams for science and math) |
| Example sentence | optional | yes | yes |
| Spanish word, definition and example | yes, first draft | yes, first draft | yes, first draft |

### Data: `data/closet/words/<subject>.txt`

One card per line, pipe-separated (definitions have commas, so not CSV):
`module_id|word|definition|example|picture|es_word|es_definition|es_example`. Spanish definitions may run five words
over the English cap. Spanish is neutral Latin American.

- 5 to 8 words per topic. 586 topics means roughly 3,500 cards; 196 topics are K-5, so roughly 1,200 pictures.
- **Source of words:** the bold terms already in each tool's `plan.md` and `notes.md`, the topic description, and the
  framework's own wording. An agent drafts a topic's list, a checker holds it to the table above.
- **Pictures:** the existing local art pipeline (`scripts/localart.py`), one shared style per band so a whole wall
  looks like a set, with the subject color (`SUBJECT_COLOR`) as the card band. Simple object pictures, white
  background, no text in the image.

### Prints, per topic

1. **Wall cards:** two per Letter page, landscape, big type.
2. **Mini cards:** eight per page, for pocket charts, games and word sorts.
3. **My words:** a one-page student glossary with the definitions blank for older grades, filled for K-2.

### Pages

The topic page gets a **Word Wall** row. `/closet/word-wall/` is a grade picker: a card per band with a chip for each
grade and an "All" chip for the band, plus an "Across bands" card for K-12 and 6-12 topics. Each chip opens
`/closet/word-wall/<grade or span>/` (19 pages), with topics grouped by subject and a subject sidebar (a jump menu on
phones). Print pages at `/topics/<id>/words/`, whose breadcrumb leads back to their grade's list.

### Pilot

Grade 3, all subjects (about 40 topics, 250 cards, 250 pictures). Measure minutes per topic for words, pictures and
review. Decide the wave size after it, as with tools.

Checker: `scripts/check_words.py` (field caps, word count per topic, picture present where required, no duplicate
words in a topic, no em dashes, the definition does not use the word itself).

---

## Phase D: Posters and Anchor Charts

**Status (2026-10-27): LIVE.** 74 anchor charts (every topic with a built tool and plan) and 54 posters (13 K-2,
13 for 3-5, 12 for 6-8, 16 for 9-12, including the US Constitution, checks and balances, how a bill becomes law,
supply and demand, the cell cycle and Newton's laws), all in English and Spanish, finished and fill-in (drawn posters: finished only),
color or ink saver, one page or tiled 2x2 / 3x3 (page counts checked in headless Chrome). Files:
`data/closet/charts/`, `data/closet/posters/`; drawing in `scripts/charts.py`; shelf `/closet/anchor-charts/`.

Looks: three themes (classic, bold, soft) in the chart's color. Topic charts take the subject color and a theme
picked by id, so a wall of them varies; posters set `color:` and `theme:` in their header. Ink saver draws every chart
with white boxes and dark lines. Layouts: steps, parts, cycle, compare, big-idea, list (6-12 numbered items in two
columns), and `grid` for drawn posters: hundred chart, times table, number line (`range:`), fraction wall, coordinate
plane, unit circle, coins, US map (shapes from Me on the Map), world map (Equal Earth land from Art Passport) and the
periodic table (data from Elements Inspector). The two maps and the periodic table are landscape (`orient:
landscape`, printed on a landscape page).

### Anchor charts (one per topic)

An anchor chart is the topic's big idea on one page. Each one is written once as structured text and rendered into
one of a few layouts, so there is no bespoke design work per chart:

| Layout | Fits | Example |
|---|---|---|
| `steps` | a procedure | How to add fractions with like denominators |
| `parts` | a labeled whole | Parts of a plant, parts of a paragraph |
| `compare` | two or three things side by side | Weather vs. climate |
| `cycle` | a loop | Water cycle, the writing process |
| `big-idea` | a statement plus examples and non-examples | What makes a fraction |

**File:** `data/closet/charts/<module-id>.md`, a header (`layout`, `title`), then the parts. Marking a word or line
as `[[blank]]` makes it a blank on the **fill-in** version, so one source gives both versions: **Finished** (to post)
and **Fill-in** (to complete with the class during the lesson; teachers usually build anchor charts live, so this
version may get the most use).

### Posters (a small set per band)

Year-long classroom posters, not per topic: number lines and hundred chart, place value, the periodic table, a US
map, a world map, the writing process, the scientific method, the engineering design process, the rights in the Bill
of Rights, and similar. About 10 to 15 per band, roughly 50 in all, chosen by Cory from a proposed list (Q3).

### Printing big

- Every chart and poster is an SVG built by the build script, so it scales cleanly.
- **Sizes:** Letter (one page), **2x2 tiles** (17x22 in, four Letter pages with overlap marks), and **3x3 tiles**
  (25.5x33 in, nine pages). Tiling is the same SVG shown with a different viewBox on each printed page, so no extra
  files.
- A plain "print at a copy shop" PDF is out of scope for now (it would need a PDF step in the build).

### Pilot

The 72 topics that already have a built tool with a plan, so each chart can be checked against a real lesson. Then
waves by band.

Checker: `scripts/check_charts.py` (layout known, part counts per layout, blanks only in fill-in-able places, words
cap per part, no em dashes).

---

## Phase E: Family Game Night

**Status (2026-10-27): LIVE.** 104 games, 2 per core subject per grade K-12, in English and Spanish; shelf
`/closet/game-night/`, and a Games row on each topic page. Not play-tested yet.

### Scope

2 to 3 games per subject per grade for the four core subjects (math, ELA, science, social studies), K-12. 52 core
subject-grade pairs means about 100 to 150 games. Electives later, only where a game makes sense (Q4).

### The game card (one page; Spanish on the back once reviewed)

- **Header:** title, grade, subject, players, minutes (15 to 20), what you need.
- **Before you start:** setup in two or three short sentences.
- **How to play:** numbered steps a parent can follow without knowing the subject.
- **Sample round** (with Ana and Leo) and **It went well when:** what one round looks like and how to tell it worked.
- **For the grown-up:** one shared tip line from the template (read once, practice round, check answers together).
- **What your child is learning:** one or two sentences, plain words, no standard codes.
- **Make it easier / Make it harder:** one line each.
- **Loved it at school?** a link to the matching tool when one is built (shown on both the card and the tool page as
  "Play at home").

### Rules

- **Materials allowed:** paper, pencils, crayons, a deck of cards, dice, coins, a timer, and ordinary household
  objects. Nothing to buy, nothing to print beyond the card itself (a small printable board is allowed as page 2).
- 15 to 20 minutes, 2 or more players, works with one adult and one child.
- No reading needed by the child for K-1 games.

### Data: `data/closet/games/<game-id>.md`

Header: `grade, subject, module_ids, players, minutes, materials, tool_id (optional)`; sections as above.

### Pilot

10 games: one per core subject at K, 3 and 7, plus one wildcard. Cory (and a family or two) play-tests them. Then fill
in by band.

Checker: `scripts/check_games.py` (materials from the allowed list, minutes and players in range, section order (14 sections, English then Spanish),
words caps per section, no teacher jargon, no em dashes, K-1 games have no reading step).

---

## Phase F: Teaching map (last)

**Status (2026-11-03): built.** Tucked away for teachers and admins: "Teaching map" in the footer (Browse), not the
top nav. 94 pages: /map/ plus one page per region (93). `data/sequence.csv` holds a drafted order for all 797 topics
(math from the IM first-edition unit order, science 6-8 from Appendix K, the rest by the rules in docs/reviews/map-research-2026-10-27.md),
with `builds_on` computed from the standards codes for math, science and ELA. Drawn by `scripts/teaching_map.py`.
The standards view is a small strip of the region's stops on each /standards/<code>/ page. A topic with no row is
drawn at the end of its region and the build prints a warning. Waiting on Cory: a spot-check of one region per subject.

### What it shows

- **Regions** are subject and grade pairs (Grade 3 Math). Inside a region, **stops** are its topics, grouped by
  strand (about 10 stops per region, at most 19).
- **Pins** on each stop: a built tool, Sub Day, Word Wall, anchor chart, game. A stop with a built tool is filled in;
  a stop with only planned work is drawn as an outline, so the map doubles as a "what's ready" view.
- **Trails** connect stops in a suggested teaching order for the year, and a dotted line marks "builds on" links to
  the previous grade's region (2nd grade place value leads into 3rd grade rounding).
- Clicking a stop opens its topic page.

### Data: `data/sequence.csv`

`subject, grade, module_id, order, builds_on` (builds_on: topic ids, semicolon separated, any grade)

The topic order in `modules.csv` follows the frameworks' own order, which is not always a teaching order. An agent
drafts `sequence.csv` per subject and grade from the frameworks and common pacing; Cory spot-checks one region per
subject. Q5 research is done (2026-10-27): see `docs/reviews/map-research-2026-10-27.md`. In short, math leans on two CC BY 4.0
sources (the CCSS Progressions and IM K-12 first edition), middle school science on NGSS Appendix K, and the rest on
framework order plus a few rules. NonCommercial sources are cross-check only. The file gains a `basis` column so
every order says where it came from, and `builds_on` is computed from the standards codes where it can be.

### Build

- Drawn at build time in Python as inline SVG (no chart library, nothing loaded from other hosts), one map page per
  subject-grade region (`/map/<subject>/<grade>/`) plus an overview at `/map/` that shows the regions as a grid by
  grade and subject, shaded by how much is ready.
- Keyboard and screen reader friendly: every stop is a real link with its topic title, and the region page also
  lists its stops in order as plain text below the map.
- On phones the region map becomes a vertical trail.

### Standards view

The `/standards/<code>/` page shows a small map of where the code's topics sit, with links into the region.

Done when: every topic appears on a region map, every region has a trail, and the map's shading matches the build
board.

---

## Brain Breaks: a reset in the middle of class

Asked for and approved by Lemay, 2026-12-25, and tripled 2026-12-27: 180 cards at `/closet/brain-breaks/`. A teacher picks one, runs it from the
screen or a cut-out card, and is back to the lesson in 30 seconds to 4 minutes. Break Box is the other shelf: one to two
hour projects for home.

- **Spread:** 5 kinds (jokes, tongue twisters, call and response, leader games, stretch and calm) x 4 bands (K-2, 3-5,
  6-8, 9-12) x 9 cards, three of each length: Quick (30 seconds), Short (1 to 2 minutes), Full (3 to 4 minutes). Every
  box has at least two quiet cards and two done at desks. No joke, twister or call is on two cards.
- **Every card:** no materials, a few short steps, a seated way, noise and space labels, and a landing line that brings
  the class back. Times come from walking through the steps (the `walk` line) and are estimates until teachers try them.
- **Rules:** nobody is ever out and anyone may pass. No required touching, and no jokes about people, bodies, families,
  food at home, accents or groups. Calm cards never ask for closed eyes and make no health claims. No card promises
  better focus or scores. Say each twister fast, slips included, before it goes in.
- **Sources:** original where possible, otherwise traditional; the card's `source` line says which, and a familiar joke
  is called familiar.
- **Files:** `data/closet/brain-breaks/<id>.md`, checked by `scripts/check_brain_breaks.py`, which the site build runs.
  `- setup || punchline` keeps the punchline closed on the card's page; the print pages show it.
- **Pages:** the shelf folds each kind up inside its grade band and opens the ones a filter fits. The print pages hold three
  cards each and can print one kind alone.
- **Spanish:** English only so far. Each card's `spanish` line says whether it translates; puns and twisters need new
  ones written in Spanish.
- **Next:** a projector page that picks one, and Spanish versions.

---

## Break Box: school-break activities

Status: LIVE 2026-11-03 (commit c4210abb), 390 sheets on the Break Box shelf. Added 2026-10-31 (Cory). Track 2,
Supply Closet, in docs/ROADMAP.md. Moved here from docs/BREAK-BOX-PLAN.md, 2026-11-25.
"Break Box" is a working name.

### Why

When school lets out for a week, two weeks or the summer, many parents still work. Kids end up at home, bored, and
on screens. The Break Box is a shelf of one-page activity sheets a family can print or hand over. Each sheet is
something a child can do in **one to two hours**, built on **fun and imagination**, with things already in the house.

It is the home cousin of Sub Day. A Sub Day packet lets a substitute run a lesson with no prep. A Break Box sheet lets
a kid (or, in K-2, the grown-up at home with them) start a real project with no prep.

### What it holds

- **30 ideas per grade, K through 12: 390 sheets.** The drafts are in `docs/break-box/`, one file per grade
  (`grade-k.md`, `grade-1.md` ... `grade-12.md`). Each file opens with an index of its 30 ideas.
- No idea repeats across grades. A theme can come back later only as a clearly older project (a K box rocket, a
  grade 7 trebuchet).
- `python scripts/check_breaks.py` checks every sheet against this section (below).

### Who reads the sheet

| Grades | Written to | Reading level |
|---|---|---|
| K-2 | The grown-up or older sibling at home, who reads it and runs it. A short **Read aloud** part speaks to the child. | Plain adult prose. Read-aloud lines are short, simple sentences. |
| 3 | The child | Short sentences (about 10 words), everyday words, one action per step. |
| 4-5 | The child | Sentences under about 15 words. A new word gets a quick meaning in the same sentence. |
| 6-8 | The child | Natural middle-school voice. Clear, a little playful, never babyish. |
| 9-12 | The teen | Talks to them like a capable near-adult. Real techniques and real vocabulary. |

Every sheet ends with a **For the grown-up** part written to the parent, at any grade.

### The sheet

Every sheet has the same parts, in this order. This is the framework the site page will be built from later.

```
## 7. Ice Rescue

| Kind | Time | Where | Mess | Grown-up | Players |
|---|---|---|---|---|---|
| Science | 60-90 min | Indoors | Medium | With you | 1+ |

**Materials:** small plastic toys, a muffin tin or plastic containers, water, a freezer, salt, a squeeze bottle or cup, warm water, a towel

**Nice to have:** food coloring, a turkey baster, a magnifying glass

**Get ready the night before:** ...        (only when needed)

### The big idea
### Goals
### Objectives
### Get ready
### Steps
### Make it yours
### Stuck?
### Show it off
### Clean up
### For the grown-up
```

#### The info row

| Column | Values |
|---|---|
| Kind | Build, Story, Art, Pretend, Science, Game, Puzzle, Music, Move, Outside, Kitchen, Kindness |
| Time | A range inside 45 to 120 minutes, written `60-90 min`. The center of the range is 60 to 120. |
| Where | Indoors, Outdoors, Either |
| Mess | Low, Medium, High |
| Grown-up | **With you** (a grown-up does it alongside), **Nearby** (a grown-up is home and checks in), **On your own** (fine alone; tell someone what you are doing) |
| Players | `1`, `1+` (works alone, better with others), `2+` (needs a partner) |

#### The parts

1. **The big idea.** The hook, 2 to 4 sentences, written to the child at every grade (in K-2 it is labeled
   "Read aloud:"). It should make a kid want to start.
2. **Goals.** 2 or 3 bullets: what the child will have made or done by the end. The fun outcome.
3. **Objectives.** 3 bullets that start "I can" (grades 3-12) or "Your child can" (K-2): the skills the project
   builds, each one something you could see.
4. **Get ready.** Setup, about 5 to 10 minutes: clear a space, gather materials, anything to do first.
5. **Steps.** 5 to 9 numbered steps, with rough times in parentheses on the longer ones. The middle steps leave room
   for the child's own choices; they never turn into "copy this".
6. **Make it yours.** 3 imagination twists that change the project, not just decorate it.
7. **Stuck?** 2 or 3 fixes for the most likely problems ("The tower falls over: ...").
8. **Show it off.** How it gets shared: a show for the family when they get home, a photo, a tour, a performance.
   Never online.
9. **Clean up.** One or two lines. Cleanup is part of the project.
10. **For the grown-up.** Written to the parent: what this builds (school subjects and skills, in a sentence or two),
    any safety notes, and one **Ask at dinner** question that gets the child talking about it.

### Rules for every sheet

1. **Fun first.** Imagination, play and making things lead. Learning rides along; the sheet never feels like
   homework. No worksheets, quizzes or drills.
2. **Stuff from home.** Materials a typical house has: paper, tape, scissors, cardboard and recycling, kitchen
   staples, old clothes, outdoor things. Nothing to buy. Anything less common goes under **Nice to have**, and the
   project still works without it.
3. **Screen-free.** No device needed. A phone may appear only as a nice-to-have (a timer, a photo for the family),
   never as the core of the project.
4. **Works alone.** At least 20 of each grade's 30 are `1` or `1+`. A `2+` sheet names who the partner can be
   (sibling, grown-up after work, a friend over).
5. **Safe for the age.**
   - K-2: a grown-up is present for every sheet (they cannot be home alone). Grown-up does any cutting with sharp
     tools, any heat, and anything with small parts for kindergarten. No balloons under 8 (choking risk).
   - 3-5: "Nearby" at most for anything with scissors, glue guns (grown-up only), the oven or stove (grown-up with
     you), or going outside past the yard.
   - 6-8: stove, oven and kitchen knives with permission and a grown-up checking in. Leaving the yard only with
     permission.
   - 9-12: tools and cooking on their own with permission; tell someone before going out.
   - Never: fire, matches or candles, button or coin batteries, chemicals beyond normal kitchen and laundry items
     (no mixing cleaners), climbing on roofs, or meeting strangers. Kitchen sheets remind the grown-up to check
     allergies. Nothing with peanuts by default.
6. **Variety.** Each grade's 30 cover at least 3 Build, 3 Story, 3 Art, 3 Science, 3 Pretend (or drama), 3 Game or
   Puzzle, 3 Move or Outside, 2 Music, 1 Kitchen and 1 Kindness. At least 6 can be done outdoors (Outdoors or
   Either). At least 18 are Low or Medium mess.
7. **Inclusive.** Any child, any family: no assumptions about a yard, siblings, two parents, money, holidays or
   religion. An outdoor sheet gives an indoor or balcony version where it can.
8. **Original.** No brand names, characters, shows or games owned by someone else ("building bricks", not a brand).
9. **House words rules** (docs/agents/STANDARDS.md, LESSON-PLANS.md rule 7): no em dashes, "Curio Class" never
   "Curio" alone, grade-level language in anything a child reads.
10. **Specific.** Real numbers, real examples and real tips ("fold the wing tips up a pencil's width"), never
    "decorate it however you like" as a whole step.

### Later, to put it on the site

Not part of this draft; for when Cory says go.

- **Site:** `/closet/break-box/` (shelf by grade), `/closet/break-box/<grade>/<id>/` (one sheet, prints on one or two
  Letter pages like Game Night). Gated with the closet flag until ready.
- **Data:** split each grade file into `data/closet/breaks/<id>.md`, one sheet each, with the info row moved to
  `key: value` header lines like `data/closet/games/`. `check_breaks.py` moves to that format and the build runs it.
- **Extras worth building:** a "pick for me" filter on the shelf (time, mess, alone or with others, indoors or out),
  a printable "Break week" pack (five sheets for a week, mixed kinds), and a blank "My own idea" sheet in the same
  layout.
- **Spanish:** written alongside when the sheets move to data (closet rule 6), then the native-speaker review.
- **Review:** Cory reads all K-2 sheets and any with heat, tools or going out; spot-checks one in four of the rest.

## Teacher-guide links (planned 2026-10-27; Part 1 built 2026-10-27)

Should closet items link to each tool's teacher guide? Yes. A teacher holding a word card or an anchor chart is one
click from the lesson it supports, and the guide already exists for every built tool: the teacher notes (the tool
page's Teacher notes tab, `/tools/<id>/`), the lesson plan (`/tools/<id>/plan/`) and the Sub Day packet
(`/tools/<id>/sub/`).

What links today: the topic page lists lesson plans, the anchor chart names its tools with a lesson plan link, and
Sub Day links each packet. The Word Wall pages and the Game Night teacher hint do not link to any guide, and no tool
page links back to the closet.

**Part 1, closet side (built 2026-10-27):** a "Teach it with" box (`site/templates/closet/_teach.html`) on 76 topic
word pages, 74 anchor charts and 14 Game Night pages. Notes link to the tool page's notes tab (`#p-notes`).


- One macro, `teach_strip(tools)`, in a closet template file: for each built tool of the topic, its title, then
  "Teacher notes · Lesson plan · Sub Day" (each shown only when it exists). Screen only (`no-print`), so printed
  cards, charts and family games stay clean.
- Placed on: the topic word page (`/topics/<id>/words/`), the anchor chart page (replacing its inline sentence),
  and the Game Night page's teacher hint. Not on the printed family game sheet itself, which keeps only "Play it at
  curioclass.org/tools/<id>/".
- Topics with no built tool show nothing (no "coming soon" line).
- `check_site.py` already fails on broken internal links, so a guide link to a missing plan cannot ship.

**Part 2, tool side (waits for the tools chat; do not start from the closet):**

- `tool.html` and `plan.html` gain a small "From the Supply Closet" line: Word Wall, anchor chart and games for the
  tool's topic, shown only when they exist and the closet is live.
- These templates belong to the tools work, so Part 2 is a handoff note for that chat, or a change made after it
  finishes, never edited from here while it is running.

Done when: every closet page for a topic with a built tool links to that tool's notes, plan and Sub Day, and (after
Part 2) every tool page links back to its topic's closet items.

---

## Review: unmet teacher needs (2026-10-27)

A pass over the four shelves asking "what does a teacher or family still have to do by hand?" Numbers are from the
2026-10-27 build. Ranked by value for effort; nothing here is started.

**Coverage on 2026-10-27.** Word Wall covers 762 of 797 topics (4,413 cards). Anchor charts cover 74 topics, Game Night 104
games, Sub Day 76 packets: all three follow the built tools, so a topic without a tool gets words and nothing else.
1411 cards still print "Draw it" (779 of them in 9-12), waiting for the GPU or for more diagrams.

| # | Need | What a teacher does today | Proposal | Effort |
|---|---|---|---|---|
| 1 | A quick vocabulary check | Writes a quiz by hand from the cards | A fourth Word Wall format, "Word check": match words to meanings, plus fill the blank from each example sentence, answer key on page 2, English or Spanish. Built from card data, no new content. A first slice of the parked Worksheet Generator | Small |
| 2 | Find closet items by search | Search finds tools and topics, not word pages, charts or games (0 closet entries in `search-index.json`) | Add word pages, charts, posters and games to the search index, tagged by shelf | Small |
| 3 | Send vocabulary home | Copies words into a newsletter | A take-home half sheet per topic: the words with short meanings in English and Spanish, and one "ask your child" line. Uses card data | Small |
| 4 | Use the words in other apps | Retypes them into Quizlet, Gimkit or flashcard apps | A "Download words (CSV)" link on each word page: word, definition, example, and the Spanish columns | Tiny |
| 5 | Prep a whole topic at once | Opens and prints three or four pages | A "Print the topic kit" list on the topic page: words, chart, game, Sub Day, each a checkbox, printed in one go | Medium |
| 6 | Pictures on 9-12 cards | Leaves "Draw it" boxes (fine for older students, thin for ELD) | Another diagram pass on 9-12 cards (math, science and CS terms suit code drawings); the rest wait for the GPU | Medium |
| 7 | A Sub Day for topics without a tool | Writes their own | "Sub Day lite": words (mini cards for a sort), the chart if any, a game if any, and a generic plan around them | Medium |
| 8 | Charts for every topic | Makes their own | Anchor charts for topics without tools. Now planned as a step in the tool build (docs/ROADMAP.md, Track 2, item 2) | Large |

Still open from earlier phases: a real-printer test, Spanish native review, family game play-tests, Part 2 of the
teacher-guide links (waits for the tools chat), and drafting the Map (`docs/reviews/map-research-2026-10-27.md`).

Suggested order: 4, 2, 1, 3 (all small and data-only), then 6, then 5 and 7 together, then 8.

**Built 2026-10-27:** 1 (Word check: matching plus fill-in from the example sentences, separately shuffled per topic,
key on page 2; Spanish fill-in uses a stem match and skips sentences where the word changes form too much), 2 (762 word
pages, 74 charts, 48 posters and 104 games in `search-index.json`), 3 (Take home: one page, words with pictures and
meanings, a five-minute practice idea) and 4 (`<module>-words.csv` on every word page, UTF-8 with BOM for Excel).

---

## Roadmap

The closet roadmap (9-12 diagrams, anchor charts in the tool build, links Part 2, the topic kit) lives in the
main roadmap: docs/ROADMAP.md, Track 2.

---

## Generators: the Worksheet Generator (26 live 2026-11-04, /closet/worksheets/make/)

**Reviewed 2026-11-03 (Cory): better than expected; the generators come first for procedural practice from here**
(the old ROADMAP Now list, item 4, in docs/archive/ROADMAP-history-2026-11-11.md; docs/WORKSHEETS-PLAN.md says what that does to the authored lists). Decisions and
rules from that review:

- **Names in problems** are short, common classroom names a child reads at sight (word-problems.js, fractions.js). A
  mix is fine; reaching for variety is not the point of a math sheet.
- **Print length is checked**, not assumed: `python scripts/check_gen_print.py` (after a `--closet` build) opens every
  generator's real page in headless Chrome, tries each setting alone and the highest item count with every other
  setting, prints the student copy to PDF and counts pages. The limit is the worksheets' own: kindergarten 1 page,
  everything else 2. `--quick` tries the defaults and the top count only. Run it before adding a generator to the
  shelf; `node scripts/check_generators.mjs` still checks the answers.
- **Found from the topic:** every topic page lists the generators that fit it, settings filled in
  (`scripts/gen_links.py`: by subject, strand and grade, at most four, skills first, then the topic's Word Wall words,
  then an organizer with the topic as its title), and its Sub Day page links the same. A new generator gets a rule
  there, or nobody finds it.
- **Backed rows, done 2026-11-03:** a concept-list row a generator truly makes is listed in
  `data/closet/worksheets/generated.csv` (unit, n, generator, query, note; `python scripts/ws_generated.py` checks it,
  the build refuses a bad row). The class page keeps the row's title and place in the year and its link opens the
  generator preset. `scripts/ws_gen_propose.py` sifts candidates by type and keywords for a reviewer.
- **What the first sift found:** three reviewers read 746 candidate rows in math, science and social studies against
  GEN-OPTIONS.md and the generator code and kept 26 (math 14, science 10, social studies 2: about one row in thirty).
  Almost every planned row names a specific scenario, data set, text, place, criteria list or picture task, so the
  generators as they stand rarely replace a written sheet. The remaining 14 subject files were not sifted: the rate
  would be lower still. The gain was on the other side: settings the reviewers wished for, each backing several rows.
- **Settings built 2026-11-04 (Cory: settings first):** number-ops estimate-first, within-100 at grade 2, a
  missing-number skill, grade 6 decimal division and multiplication; word-problems grade 4 remainders; fractions
  mixed numbers with unlike denominators and grade 3 unit-fraction copies; measure-shapes missing side, grid-count
  area, cylinders-cones-spheres, triangular prism surface area; equations exponents, like terms, expand and factor,
  no-solution and identity cases; science-calc a second topic on one sheet, wave speed, momentum conservation,
  circuits; punnett counts to 8; graph-reading a data-set picker with science packs, teacher-typed data, picture-graph
  key, build-the-graph; organizer typed row labels and column headers, 3- and 4-subject compares, T-chart with cut-out
  cards; writing-frame persuasive letter and case brief; planner-log design planner and trial/week/day log; timeline
  year range, custom events, geologic time, civil rights and World War II sets; vocabulary cloze passages; crosswords
  of 12. Plus a new **coordinate-plane** generator (grades 5-8: plot and name, distance, reflect, shapes,
  transformations). Every setting and value: docs/agents/GEN-OPTIONS.md, written by `node scripts/gen_options.mjs`.
  The engine now seeds a sheet from the sheet code and the non-default settings only, so a generator can gain a
  setting without changing the sheets old links print (a one-time break on 2026-11-04 for links made the day before).
- **Second sift, same day:** with the new settings, reviewers kept 57 more rows (math 11, science 12, social studies
  32, ELA 3), 83 in all. Social studies compare charts carry the row's own subjects and criteria through the organizer's
  typed labels, which is where most of the gain came from. ELA rows almost always name a text, so they stay authored.
  Still wished for, in rough order of rows unlocked: a reading log with genre, difficulty and strategy columns and a
  week count; trial logs with typed column headers; a presentation planner and self-check; writing-frame reason
  count, counterclaim toggle, heading lines on 6-12 informative bodies, a single-scene narrative mode, single-paragraph
  argument frames; organizer compare without the band's extra column and capped at the typed rows, a three-column sort,
  separate cause and effect labels; timeline Reconstruction, Road to Revolution and Holocaust sets; graph-reading custom
  data up to 12 pairs with decimals and teacher-typed questions; coordinate-plane rigid-only transformations and
  shapes at grade 6; punnett dihybrid to 4 or 6; vocabulary cloze from a typed word list.

- **Ten more generators, 2026-11-04 (Cory: assess, then build 10 at the biggest gaps):** the assessment is
  docs/agents/WORKSHEET-GAPS.md (all 7,856 unwritten rows classified; about 4,900 need a writer whatever we build). Built
  from it: **statistics**, **algebra** (grade 8 to precalculus), **finance**, **early-number** (K-2 ten frames, dot
  cards, blocks, clocks, coins), **grammar-words** (with an English-learner frames mode), **world-language** (Spanish and
  French; ASL stays with writers), **music-notation**, **code-logic**, **rubric-checklist** and **project-frames**, plus
  typed columns, more units and 12 entries on planner-log trial logs. A generator may load a word or fact bank from
  `<id>-data.js` before its own file. gen_links.py has rules for all ten. A strict sift kept 593 rows (rubric-checklist
  138, project-frames 122, finance 67, statistics 48, algebra 46, grammar-words 44, code-logic 38, early-number 30,
  music-notation 30, world-language 30), 676 backed in all. The build brief and per-generator target rows are in
  docs/agents/gap/. Next by the same data: fitness and health calculations, unit reviews mixed from other generators,
  angles and geometry, calculus and trig, chemistry calculations, drawing drills, citations and library skills.

**Update 2026-11-03: test group built.** Cory asked for 15 full generators covering every area and generator type, live for
his review before deciding the build-out. They are organized by skill and grade rather than one recipe per topic:
`site/assets/gen/engine.js` (seeded random, ws-* sheet style, student/key switch, a sheet code in the URL) plus one file
per generator, listed in `data/closet/generators.json`, checked by `node scripts/check_generators.mjs` (thousands of
sheets each: every answer re-worked, no blanks without answers, same code gives the same sheet). Math (5), science (2),
data, vocabulary and puzzles from the Word Wall, map skills, timelines, and three layout generators (organizers,
writing frames, planners/logs/reflections). Next: Cory's review, then decide how far to build out and what it does to
the authored worksheet backlog (docs/WORKSHEETS-PLAN.md). The design notes below are the earlier parked plan.

Agreed as a concept, held until the shelves above are in place. The design so far, so it is ready when its turn
comes:

- **Clicks only.** Pick grade, subject and topic (or arrive from a topic page), then level (Support / On-level /
  Stretch) and type (Practice / Apply / Quick check). Generate, then Print, with the answer key on page 2. Optional:
  number of items, name and date line, "new set". A **seed code** in the corner brings back the same sheet.
- **3 levels x 2-3 types per topic.** The three levels look the same (same layout, same title); a small mark in the
  corner (1, 2 or 3 dots) tells the teacher which is which.
- **Three tiers of content:**

  | Tier | Subjects | How | Share of topics (rough) |
  |---|---|---|---|
  | A. Procedural | math, phonics and spelling patterns, grammar, CS logic, balancing equations | templates with random numbers or words; answers computed | about 30% |
  | B. Fact-based | science, geography, civics | question templates over a fact bank; reuse the data tools already hold (State Quest, Elements Inspector) | about 35% |
  | C. Interpretive | reading, writing, arts, health, SEL, hard history | frame sheets (organizers, sentence starters, claim and evidence) and short curated pools; Reading Room texts as passages | about 35% |

- **One engine, one recipe per topic.** The engine (one JS topic: the controls, seeded random, print layout, the
  key page) is built once. Each topic gets a small recipe file naming its tier, templates and levels.
- **The risk is a wrong answer key.** A checker generates many seeds per recipe and verifies every key (exact for
  Tier A, fact-bank lookups for Tier B, human review for Tier C).
- **Pilot when it starts:** one grade of math (Tier A), then one Tier B and one Tier C topic. Time a recipe in each
  tier before committing to all 586 topics. If Tier C is too slow, frame sheets alone cover those subjects.
- **Hooks already planned:** the Sub Day backup sheet and the topic page both get a "generate a sheet" link when it
  ships.

---

## Order and dependencies

```
A Foundation ──> B Sub Day ──> (ships with every new tool from here on; so will its anchor chart, see docs/ROADMAP.md)
            ├──> C Word Wall ──┐
            ├──> D Charts ─────┼──> F Teaching map ──> Late: Worksheet Generator
            └──> E Game Night ─┘
```

- A comes first: every shelf needs topic pages and the closet scaffold.
- B comes next: it is small, uses what exists, and starts riding along with each new wave of tools.
- C, D and E are independent of each other once A is done. Suggested order C, D, E (the Word Wall also feeds the Sub Day
  backup sheet and the fill-in charts), but they can overlap, one pilot at a time.
- F is last because its pins are worth more once the shelves have content.
- The Supply Closet joins the main nav when B ships.

## Pilots and what they measure

| Phase | Pilot | Measure before scaling |
|---|---|---|
| B | Sub Day for 10 tools across bands, then the backfill | print quality on a real printer, minutes per `exit.md`, Cory's send-back rate |
| C | Grade 3 word wall, all subjects (done; words now cover 762 of 797 topics) | minutes per topic for pictures and review, picture reject rate |
| D | Anchor charts for the 72 topics with plans | which layouts cover which subjects, tile print alignment |
| E | 10 games | play-test notes, how often a game needed a rewrite |
| F | Grade 3 regions for the four core subjects | does the trail read right to a teacher, phone layout |

## Open questions for Cory

- **Q1.** Spanish: launch the Word Wall and Game Night in English first and add Spanish after a native-speaker review,
  or hold them until both languages are ready?
- **Q2.** QR code on the Sub Day cover: worth building, or is the printed URL enough?
- **Q3.** Posters: approve a proposed list of about 50 before any are made?
- **Q4.** Game Night: core four subjects only at first, or include electives (arts, health and PE, CS) from the start?
- **Q5.** The Teaching map's teaching order: research published progressions and pacing guides first (license check), or
  draft from the frameworks alone?

## Decisions (Cory, 2026-10-26)

- Name: **Supply Closet**.
- Worksheet Generator: agreed as a concept, moved to the late roadmap; a 15-generator test group went live 2026-11-03.
- Sub Day comes with each new tool. The packet is: cover page, lesson plan, teacher notes, exit ticket sheet, and a
  generic "do the worksheet instead" fallback.
- Word Wall, Posters and Anchor Charts, and Family Game Night (2-3 per subject per grade): agreed as concepts.
- The standard-to-tool visual map is the last piece, tied to unit sequencing.
- Q1: English first; Spanish follows after a native-speaker review. **Changed 2026-10-26:** Phase C ships with a
  Spanish version too (the pilot has it); a native-speaker review is still recommended before deploy.
- Q2: yes to the QR code, always printed with the written-out link beside it.
- Q3: no approval needed for the poster list.
- Q4: Game Night starts with the core four subjects.
- Q5: research published progressions and pacing guides (and their licenses) before drafting `sequence.csv`.
  Done 2026-10-27: `docs/reviews/map-research-2026-10-27.md`.
