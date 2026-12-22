# T5. Three designs for the tools, and one pick

Written 2026-12-22, changed the same day after [T7](T7-challenge.md) argued against it. Nothing here is built. The need numbers come from [T2](T2-need.md), the teaching test from [T3](T3-teaching.md), the searches from [T4](T4-people.md) and the played scores from [T1](T1-sort.md).

## What any design has to answer

1. About 1 main-subject day in 4 would gain a lot from a moving picture. That is roughly 2,200 of the 9,400 planned days in math, science, ELA and social studies, though the range is wide on a sample of 120.
2. **How far the needs repeat is not settled.** I sorted the 36 days (of 150) that would gain a lot into 18 pictures. A second reader, who had not seen mine, needed **33**. We agreed on only three pairs. The two sorts are side by side in [T5-second-sort.csv](T5-second-sort.csv). Stretched over all 2,200 days, mine would mean roughly 25 pictures and theirs roughly 200. That is a rough sum from few pairs, but it is enough to say that nobody should promise "20 tools cover it".
3. **Many needs are for watching, not changing.** The second reader marked 21 of the 36 as "a good film or simple animation would do as well": a bee and pollen, a plant's year, a snow band on radar.
4. A tool teaches best with a short task: guess, try, say why (T3). One screen for the class must be enough.
5. No written lesson sends a class to a tool today. Fourteen grade 4 math days name a tool file in their header, most as "when it exists", but no lesson gives a web address.
6. Faults must be fixable once. Today 47 of 81 live tools shrink a picture of fixed size to fit the window, which is why they are unreadable on an upright phone. 34 of those 47 carry their own copy of that code, so one fault means 34 repairs.

## Design A. One strong picture per big idea, with many starts

**How it is organized.** About 20 tools, each a moving picture of one big idea: Particles, Fraction Line, Map Through Time. Each opens at different **starts**. A start is a saved setting plus one short task for one lesson: "cap on or off, grade 7, day 5". The same Particles picture serves melting in grade 5, sealed bottles in grade 7 and gas laws in high school.

**Names.** The tool has the plain name of its idea. The start has the name of its question. No mascots or theme names.

**How a lesson points to it.** The lesson page shows a small **start card**: a still picture, the question to ask first, minutes, what children do, the short address, and what to do with no screen. The card and the tool's own page, the topic page and search all read one table of starts.

**What is shared.** One frame holds the four steps (guess, try it, say why, now you), the phone layout, read aloud, slow and step buttons, class view, and printing. Tools hold only the picture and its rules. A fault in the frame is fixed once.

| | |
|---|---|
| Tools | about 20 to begin with, about 160 starts. More if the second sort is right |
| Cost | about 65 million tokens: frame 1.5, tools 24 (1.2 each), starts 40 (0.25 each with review and lesson edit) |
| Today's tools | strong ones that fit get starts and the new frame; other good ones stay on the site as they are; weak ones leave the main list |
| Weakest point | one picture stretched over many grades can suit none of them. A grade 2 child and a grade 10 student do not want the same Particles |

## Design B. One small moving picture per lesson

**How it is organized.** Each lesson that needs one gets its own short, simple picture, made with the lesson: 30 to 90 seconds, two or three controls. No catalog; the lesson is the home.

**Names.** The lesson's name.

**How a lesson points to it.** It sits in the lesson page. Search finds the lesson.

**What is shared.** The frame, plus a small box of parts (particles, bars, lines, maps).

| | |
|---|---|
| Tools | 500 for the strongest needs, up to 2,200 |
| Cost | about 135 million tokens for 500, at 0.27 each with one review; about 600 million for all |
| Today's tools | the 10 best stay on a shelf; the rest leave |
| Weakest point | nothing is met twice, so children learn a new screen each time, and hundreds of small things must be checked for facts and kept working. T3 found simulations used over four to six sessions taught best |

## Design C. Open benches, one per subject area

**How it is organized.** About 10 large, open instruments: a graph bench, number bench, shape bench, map bench, microscope, sky, circuit, sound, code and data. The teacher sets up what the lesson needs.

Six already exist, built and not published: Graph Studio, Microscope Bench, Living Earth, Voice Lab, Sky Dome and Circuit Bench. I opened each. They are the handsomest work in the repository. Each first screen also shows a dozen or more controls and asks no question.

**Names.** The instrument's name.

**How a lesson points to it.** A written recipe: open the bench, set these four things, then ask this.

**What is shared.** Little beyond the header. Each bench is its own machine.

| | |
|---|---|
| Tools | about 10 |
| Cost | about 15 to 30 million tokens: 4 new benches at about 3 each, and finishing 6 |
| Today's tools | most leave the main list; a few models stay |
| Weakest point | an empty bench teaches those who already know what to try. T3 found guidance the steadiest help, and T4 found that people arrive with a task, not an instrument |

## The three against the findings

| Test | A. Big pictures | B. One per lesson | C. Benches |
|---|---|---|---|
| Covers the 36 drawn needs | 35, with 18 tools (my sort) or 32 (second sort) | 35 with 35 | about 25 with 10, my reading |
| Cost for each lesson day served | about 0.4 million | about 0.27 million | not known |
| Guess, try, say why is built in | yes | yes | no, left to the teacher |
| Met more than once | perhaps once a year | no | yes |
| Suits ages 5 to 10 | yes, if starts are simple | yes | no |
| Suits high school and free play | yes, less deep | no | best |
| A search for a task finds it | yes, each start is an answer | through the lesson | only by instrument name |
| A frame fault is fixed once | yes | yes | no |
| Facts to check and keep right | about 160 starts | 500 or more | about 10 large machines |

## My pick: use what we have first, then grow toward Design A

My first pick was to build about 20 big pictures. The second sort and the cost per start took away its two main reasons. What still stands:

- the four steps (guess, try it, say why, now you), which match T3's steadiest finding
- the start card in the lesson, since today no lesson sends anyone to a tool
- one shared frame, so a fault is fixed once
- good tools already paid for: 43 live ones pass T1's bar, and so do 19 of the 30 unpublished ones we played

So the order changes. **Connect and repair first. Build one new picture only as a test. Set no number of tools.**

| Step | What | Tokens, my estimate |
|---|---|---|
| 1. Connect | 10 good tools, two starts each, start cards in 20 lessons, the shared frame, and those 10 working on a phone | about 9 million: frame 1.5, starts 5, phone and first-question repairs 2.5 |
| 2. Test one new picture | Fraction Line with 3 starts, tried against a folded paper strip | about 2 million |
| 3. Decide | with the test in hand | none |

**Where a lesson only needs watching,** use real film or photographs with a guess card. Build nothing.

**A start may change** the look, words and controls for its age. If it needs new rules, it is a new tool and must earn its place.

**How a new tool earns its place:** it passes T3's five questions, three lessons ask for it, and no tool we have can do it. A lesson needs no reason to have no tool. About three days in four should have none.

### Existing tools that may already meet a drawn need

From the plans and the tools' own text. I have not tried them in the lesson.

| Need | Tool | State |
|---|---|---|
| Values changing line by line in code (grade 12, day 30) | Code Tracer | live |
| The Moon's shape over many days (grade 1, day 56) | Moon Phase Model | live, covers half the need |
| Which moves land one figure on another (grade 8, day 14) | Rigid Motion Twins | unpublished, played |
| Traits shifting over generations (grade 8, day 148) | Bug Hunt | unpublished |
| A crystal that repeats, a molecule that ends (grade 7, day 65) | Molecule Forge | unpublished |

That is 5 of 36. (Theory Gym was listed for naming chords by ear and has been removed: the full audit found it can be solved by cycling a counter.) So most strong needs still have no tool, and step 1 will not close the gap by itself. It tells us whether lessons, teachers and children use tools at all before more are built.

## How the earlier evidence tests this

**Correction, 2026-12-22.** The three audits in `tools-rethink/` were read only in part when this section was written (the first few pages of each). They have since been read in full. [T8](T8-compared.md) holds the full comparison, and [STUDY.md](STUDY.md) replaces the pick on this page: the tool work waits for the unit plans, and the practice engine, workbenches and map maker stay in.

Read only after T1 to T4 were done, mainly the review of 2026-12-08 and the counts in `data/instruments.csv`.

- **It agrees** that one themed tool per topic was the wrong shape, that reuse is what pays, and that plain words beat themes. It reached this from code; T1 played the tools and T2 read the lessons without knowing it.
- **It differs on the number of kinds.** It proposed six classes, including a practice engine and eight writing and research benches. T2 found almost no picture need in ELA, so those are not in this pick. Practice sets may still be worth having, but they are a separate question with a separate reason.
- **It lists 61 science models, and they show a gap in my list.** Grouped by the picture they need, about half fit pictures already named here. About 20 more need two that my drawn days missed: **populations** (food webs, fishing, spread) and **what goes in and what comes out** (carbon, energy, matter). They are worth keeping in mind if Design A grows. A few, such as reading the DNA code, fit nothing and would wait.
- **It counted number lines, area pictures and bars on over 1,000 math days** and said most are best drawn by hand. T2 agrees: only 9 of 30 math days gained a lot from a screen.

## What I am not sure of

- **The costs are estimates.** Past tools cost about 0.9 to 1 million tokens each: 0.2 for the plan, 0.13 to 0.24 to build, 0.15 for each of three reviews, about 0.1 for the last check, and art. The 0.25 for a start (building 0.05, review 0.15, voice and lesson edit 0.05) and 1.2 for a tool are my guesses. Step 1 would replace them with real numbers.
- **18 pictures or 33?** The second reader was strict and I was loose. The truth is probably between, and only building shows it.
- **"Watching would do" is one reader's view.** Good free film for each of those days may not exist.
- **The 2,200 days could be 1,500 or 3,000.** It comes from ten drawn days per group.
- **No child has used any of this.** T3's evidence is weakest for ages 5 to 8.
- **Whether teachers will open a start card at all.** A trial with one teacher is a small test of a large question.
