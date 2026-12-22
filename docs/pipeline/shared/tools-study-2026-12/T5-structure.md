# T5. Three designs for the tools, and one pick

Written 2026-12-22. Nothing here is built. The need numbers come from [T2](T2-need.md), the teaching test from [T3](T3-teaching.md), the searches from [T4](T4-people.md) and the played scores from [T1](T1-sort.md).

## What any design has to answer

1. About 1 main-subject day in 4 would gain a lot from a moving picture. That is roughly 2,200 of the 9,400 planned days in math, science, ELA and social studies, though the range is wide on a sample of 120.
2. The needs repeat. I sorted the 36 days (of 150) that would gain a lot by the picture they need. **18 pictures cover 35 of them; the top 10 cover 27.** The last one wants a film of real dancers, not a tool. The sorting is in [T5-needs-to-tools.csv](T5-needs-to-tools.csv).
3. A tool teaches best with a short task: guess, try, say why (T3). One screen for the class must be enough.
4. No written lesson holds the address of a tool today. A search of every file in `courses/` found none.
5. Faults must be fixable once. Today 47 of 81 live tools shrink a picture of fixed size to fit the window, which is why they are unreadable on an upright phone. 34 of those 47 carry their own copy of that code, so one fault means 34 repairs.

## Design A. One strong picture per big idea, with many starts

**How it is organized.** About 20 tools, each a moving picture of one big idea: Particles, Fraction Line, Map Through Time. Each opens at different **starts**. A start is a saved setting plus one short task for one lesson: "cap on or off, grade 7, day 5". The same Particles picture serves melting in grade 5, sealed bottles in grade 7 and gas laws in high school.

**Names.** The tool has the plain name of its idea. The start has the name of its question. No mascots or theme names.

**How a lesson points to it.** The lesson page shows a small **start card**: a still picture, the question to ask first, minutes, what children do, the short address, and what to do with no screen. The card and the tool's own page, the topic page and search all read one table of starts.

**What is shared.** One frame holds the four steps (guess, try it, say why, now you), the phone layout, read aloud, slow and step buttons, class view, and printing. Tools hold only the picture and its rules. A fault in the frame is fixed once.

| | |
|---|---|
| Tools | about 20, with about 160 starts |
| Cost | about 35 million tokens: frame 1.5, tools 24 (1.2 each), starts 8 (0.05 each) |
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
| Cost | about 60 million tokens for 500, at 0.12 each; about 260 million for all |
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
| Covers the 36 drawn needs | 35 with 18 tools | 35 with 35 | about 25 with 10, my reading |
| Guess, try, say why is built in | yes | yes | no, left to the teacher |
| Met more than once | yes | no | yes |
| Suits ages 5 to 10 | yes, if starts are simple | yes | no |
| Suits high school and free play | yes, less deep | no | best |
| A search for a task finds it | yes, each start is an answer | through the lesson | only by instrument name |
| A frame fault is fixed once | yes | yes | no |
| Facts to check and keep right | about 160 starts | 500 or more | about 10 large machines |

## My pick: Design A, taking the six benches from C

Build about 20 big pictures with starts, in one frame. Where a finished bench already holds the picture (sky, circuit, microscope, earthquakes, graphs, sound), use it for high school and free play, and add starts that hide the controls a lesson does not need.

**Go in steps, and stop if the first step fails.**

1. **Trial, about 6 million tokens:** the frame, three tools (Fraction Line, Particles, Map Through Time) and 15 starts. One each from math, science and social studies.
2. **Look:** Cory plays them. One teacher uses a start with a class, and five children try each tool with no help. Go on only if children can say why it happened, not just what.
3. **Next seven:** Number Pieces, Shape Mover, Life Up Close, Land and Slice, Earth, Moon and Sky, Sums and Powers, Ear and Voice. With the first three, these ten cover 27 of the 36 drawn needs.
4. **The rest only when three lessons ask.** The other eight pictures each served one drawn day. That also means about 1 new need in 4 would call for a picture not on this list, so the list should stay open.

**The answer to A's weak point:** a start may change the look, words and controls for its age. If one picture needs two sets of rules to suit two ages, it is two tools. Fraction Line and Number Pieces are apart for that reason.

**How a tool earns its place:** it passes T3's five questions, and three lessons ask for it. A day needs no reason to have no tool. About three days in four should have none.

## How the earlier evidence tests this

Read only after T1 to T4 were done, mainly the review of 2026-12-08 and the counts in `data/instruments.csv`.

- **It agrees** that one themed tool per topic was the wrong shape, that reuse is what pays, and that plain words beat themes. It reached this from code; T1 played the tools and T2 read the lessons without knowing it.
- **It differs on the number of kinds.** It proposed six classes, including a practice engine and eight writing and research benches. T2 found almost no picture need in ELA, so those are not in this pick. Practice sets may still be worth having, but they are a separate question with a separate reason.
- **It lists 61 science models, and they show a gap in my list.** Grouped by the picture they need, about half fit pictures already named here. About 20 more need two that my drawn days missed: **populations** (food webs, fishing, spread) and **what goes in and what comes out** (carbon, energy, matter). Adding those two to the 18 gives the 20 in Design A. A few, such as reading the DNA code, fit nothing and would wait.
- **It counted number lines, area pictures and bars on over 1,000 math days** and said most are best drawn by hand. T2 agrees: only 9 of 30 math days gained a lot from a screen.

## What I am not sure of

- **The costs are estimates.** Past tools cost about 0.9 to 1 million tokens each: 0.2 for the plan, 0.13 to 0.24 to build, 0.15 for each of three reviews, about 0.1 for the last check, and art. The 0.05 for a start and 1.2 for a tool are my guesses. The trial would replace them.
- **I sorted the needs into pictures myself.** Another person might make 15 groups or 25.
- **The 2,200 days could be 1,500 or 3,000.** It comes from ten drawn days per group.
- **No child has used any of this.** T3's evidence is weakest for ages 5 to 8.
- **Whether teachers will open a start card at all.** A trial with one teacher is a small test of a large question.
