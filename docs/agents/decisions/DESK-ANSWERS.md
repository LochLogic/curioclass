# The decision log

Who decided what, when and why: Cory's answers (from the Review Desk, chat and Remote Control) and the lead's rules.
This is the one home for the reasoning behind a rule. Living docs state each rule once, as it stands, with a short
pointer here, such as "(settled 2026-11-14, see DESK-ANSWERS)". The log is append-only: entries are never removed
or rewritten, and a later entry that changes an earlier one says so. Whether a decision is applied is tracked in
data/plans/later.csv and the docs, not here (settled 2026-11-15, see the entry of that date).

**Words:** entries before 2026-11-12's "course level names" (card 112) keep the words of their day. Read their
"unit" (the short package) as today's section, "stretch" as unit, "spine" as scope and sequence, "end check" as
end-of-unit assessment, "check day" as assessment day, "exit slip" as exit ticket, "module" as topic and the tool
role "lesson" as teach (docs/GLOSSARY.md).

## 2026-11-10

**Catalog direction (q-catalog-direction) and catalog pilot (q-catalog-pilot): Cory agrees with the assessment, in
chat; every pick stands.** Tool building is paused until the path in docs/ROADMAP.md ("The path from here") reaches
step 5. Now BASELINE rules 21 and 22. To apply, in the roadmap's order:
- Rule edits (docs/agents/catalog/judge/live-core.md, part C, six edits): SPEC.md "Explore first" (the mode that
  carries a "do" standard is on the main path), SPEC.md Standards map (quote the verb, list the parts, who does the
  verb; five differing checked items per "do" code, a predict before the reveal per "understand" code), SPEC.md "Can
  it be beaten?" (which-way feedback, running totals), REFINE.md Teaching lens item 1 (test by parts and key step; a
  code only in an optional mode, readout or plan.md is a blocker), docs/TOOL-CONTRACT.md (`role` and what the unit
  adds in tool.json; `outcome` claims main-path work only), data/modules.csv (standards, not clusters).
- Extract row: format 2 stays (already in docs/agents/CATALOG-EXTRACT.md), with the two wording changes from
  live-core.md part A (narrow `beatable` to "trial is cheaper than thinking"; add depth `explored` with `unit_adds`
  for understand, model and investigate verbs only). Re-run the 36 pilot tools as the test, then the full read.
- Year standards (RL.6.10, RI.6.10, W.6.10 and their like) are recorded as met by the year spine and the Reading
  Room, with tools as helpers.
- The six grades 6 to 8 tools that reuse one text get a text per grade, as spec additions before Build.
- Lettered parts of W.6.1 to W.6.3 each get a named, checked student action in the tool's draft step.
- climbing-reads: held; reshape as a climbing view over Reading Room texts after the ten-story pilot.
- recipe-scaler: one tool, two full modes (adding, multiplying).
- 4.OA.3: no new tool now; growth-spurt grows to all four operations and the year spine brings multistep problems
  back in three later units. Look again after the unit pilot.
- 4.NBT.4 fluency lives in the number-ops generator and the unit's daily practice; road-trip-logbook links to them.
- 4.MD.5b: one counted-steps job added to skate-park-angles at Refine.
- Built tools, in order: two-trains and smoothie-lab; sight-words (irregular words stay whole-word, decodable ones go
  through sounding out; check the word list's licence first); the six cheap "tool does the key step" fixes;
  moon-phase-model (seasons) and how-animals-see; three grade 11 fixes; then the code moves. Lists and sizes:
  docs/agents/catalog/judge/live-core.md, part B.
- Spec notes from the two pilot judge files (about 30 tools) are applied without asking.
- Amended the same day after the shelf survey (docs/ECOSYSTEM.md): modules are not split or renamed; their standards
  are spelled out in place and each tool carries its own codes. Math codes are written with the cluster letter
  (4.NBT.B.5); the judge files and this list use the short form and are read that way.
- Amended again the same day (Cory asked whether whole modules were the best choice or the easy one): a module is
  one teachable topic, split only when it holds two unrelated topics, and then properly (split script, redirects,
  Word Wall, chart and games divided by hand); never split just to reach standard-level detail. Candidates are
  flagged in step 2 and come to Cory as exceptions in step 4. Cory also agreed: Recess and Curiosities claim no
  standards; a course is a "course", a unit is the Track 7 package. Major-work marks: Cory has no preference, so
  they are filed (data/standards/ccss-math-focus.csv, ids and one-word marks only, licence note in its header).

## 2026-11-08

**Recess first collection (Go, Chess, Checkers, Cargo Hold, Untangle)**
- Cory takes the default on every open question in the five specs ("we'll tweak them later"). Each spec's Open
  questions section is marked "Owner: default accepted, Cory 2026-11-08; may tweak later." Untangle keeps its name.
- Computer opponents cover a real range in every board game, gentle to genuinely strong (applied to Chess, Checkers
  and Go, and in CODEX-RECESS.md).
- Chess: the top puppet (Lion) plays at about 2250 Elo, the ladder in even steps of about 300, calibrated against
  Stockfish at dev time (applied to the spec, 3cf5d85b). Chess is built first.
- Untangle and Cargo Hold: a progressive difficulty ladder with room for 500+ levels without a big file (generated,
  verified and packed). Cargo Hold is queued after its update; Untangle's design goes to Cory before it is queued, and
  it is the second build.
- front-line: the real-data day takes its default (a later round, already in the spec's "Later round (decided)").

## 2026-11-06

**Second spec test (estimation-station, which-way-is-down, box-plot-builder, story-graphs, illusion-lab)**
- box-plot-builder keeps Luka Doncic's 2023-24 game log as its sports set (applied to the spec).
- box-plot-builder's data-desk engine addition, box plot option `whiskers: 'range'`, is approved; it is built with the
  tool and goes into docs/families/data-desk.md in the same change.
- People art in these five: Codex can paint it; Cory has no concerns there.
- The Codex prompt file needs nothing for these; the queue picks them up as SPEC_TEST_2.

**Third spec batch (vibration-station, skate-park-angles, cooler-challenge, lunch-survey-cleanup, trade-island)**
- Spec cost: use 200k tokens as the average for a new-format spec and stop measuring it per batch.
- trade-island: drop the Rana Plaza case card. Redesign the factory-move policy with a less difficult issue (no deaths or disasters); fix lands with the next spec batch.
- lunch-survey-cleanup's two open questions (made-up survey, blanks moved to grade 6): Cory has no issue with either. Both stand as specced.

**Fifth spec batch (tap-to-start-puppets, paper-plane-assembly-line, box-packer, front-line, leaf-factory), 2026-11-07**
- front-line: yes to one real-data day (archived hourly station readings, for example a spring cold front across Kansas from the Iowa Environmental Mesonet), added in a later round after the exit check. This build ships with model days only (applied to the spec).

## 2026-10-30

**People pictures (q-people-images)**
- Gemini is back. It was only paused for one session. People images go to Gemini again (`scripts/art.py`).
- globe-theatre-stage keeps Bianca and the Widow: all 19 cutouts.
- growing-up-q-a: painted kids, kept safe and professional, with Cory checking each one.
- fitness-circuit and the dance family: people images if they are not too big. Art averages about 29 KB an image, so 24
  images come to about 700 KB, well inside the 2 MB limit. Use the people images. To apply: change each spec's figure
  from the code figure to painted poses.
- Follows from Gemini returning: keep people where the person is the point (the card's first question).

**Grown-up voices (q-voice-bank):** Claude's pick. Add 3 or 4 grown-up voices before the first voice night for these
tools, then move the 25 grade 6 and up specs and the 5 neighbor pairs onto them.

**Five calls from the spec revision (q-spec-calls):** Claude's picks.
- path-planner: the military route sits side by side with the others, same facts, no recruiting tone.
- algorithm-audit: name income plainly.
- Print is fine when paper is the product. chore-flowcharts gets its wall print back.
- director-s-chair: paint the 5 masks locally, seen by Cory at review.
- music-history-radio: add one station from outside the European and American line.

**Arts and Music specs (q-arts-specs):** Claude's picks except number 3.
- name-song-practice keeps the microphone. place-mood-makeover stays a playground. audience-talkback needs no voice
  sample. stage-lighting-plot's light model moves to `kit/stage.js` after that tool is approved.
- neighborhood-issue-play: Cory asked for whichever teaches better, even if harder. That is the new family who speaks
  another language, with people puppets (Gemini) and a fresh sensitivity review. To apply: restore the third problem
  from the idea card. Write the problem as neighbors who can't yet talk to each other, never the family as the problem.

## 2026-11-04

**Super tool specs: Claude's picks on every question.** To apply: write each pick into the spec (tools/<id>/spec.md)
before that tool is built.
- pocket-universe: exaggerated sandbox masses with a line saying so; the Figure eight goal nudges a ready-made
  three-body dance; keep the Gravity dial; keep the black hole in the grade 6 tray; Real Solar System starts 1 Jan 2000.
- living-pond: retire Food Web Wobble fully; label the minnow color drift "sped up" on screen; keep the fish food
  winterkill; if art pushes past 2 MB, cut to two shore backdrops and tint seasons in code, keep the creature poses.
- molecule-forge: keep the FDA caffeine range; keep the sodium metal crystal; unfound Book pages keep the silhouette and
  atom-count hint.
- span-and-spire: add one real earthquake record if a public record checks out at build; game prices; the Old farm
  bridge sample shows only after the first save.
- cipher-vault: Mary, Queen of Scots' trial stays a plain fact; keep the Leeson gravestone quote; doors open in order
  with a confirm-gated Open all doors for teachers.

**Codex test tools (q-codex-tests):** yes to 1 to 3, Claude's pick on 4 and 5.
- Network Help Desk and Half-Life Dice get a graphics and gameplay pass with the new brief rules before voice and Final
  look.
- Corrected by Cory the same day: Codex IS the primary builder and the phase 1 reviewer (the cold CODEX-REVIEW.md pass
  in a new chat), with Claude's Refine lenses after it. Judge the builds on Cory's play test too.
- Half-Life Dice: add a student action on the energy ladder (tap the rung where a balanced card's energy lands).
- Half-Life Dice keeps 5,730 years for carbon-14 and mentions 5,700 in the teacher notes.
- The audit stops flagging "welcome not heard after a first tap".

**Worksheet backlog (q-worksheet-backlog): Claude's picks.**
- Trim to about 30 authored sheets per unit (about 6,450 in all), cutting first where rows repeat a type. A fresh agent
  proposes the cuts per unit; Cory sees the list before anything is removed.
- Next writing waves favor world languages, SEL and English learners, then science and social studies. Math waits for
  its generators.
- Arts lists stay; arts rows a generator makes are backed after a strict sift (done 2026-11-04).

**Ten new generators (q-new-generators): Claude's picks.**
- Spanish vosotros is off by default (Latin American usage); the setting stays. Applied 2026-11-04.
- Can-do and ACTFL statements ship as paraphrases with the note; ask a world-language and an ASL teacher to check them
  when a contact turns one up.
- Stage areas from the performer's view and the class count-sheet key stay.
- Statistics thresholds stay, labeled as classroom rules on the key.

## 2026-11-10, Sara's spec questions (q-sara-specs, q-sara-specs-2)

**Settled by Claude at Cory's request ("you might be able to do it knowing my intent already"), from BASELINE and
the adoption bar. Cory can reverse any of them; one call is left open on the Desk.** The 220 notes behind the two
cards each used a default, and every default stands except where a line below says otherwise.

By class, all 220 notes:
- Sensitivity flags (about 70): the default stands. Each gets the fresh-agent sensitivity read before Build (BASELINE),
  hard history is told plainly at grade level with sources on screen, and no images of suffering.
- Data sources (about 35): the default stands. Data is bundled with its pull date, no network at runtime, each figure
  rechecked at Build and at the yearly check.
- Code moves (about 25): every move stands. Tools carry their own codes now (ECOSYSTEM.md), so the specs are already
  right; data/modules.csv is brought into line when module standards are spelled out in path step 4, and the full
  read (step 2) checks each receiving tool really teaches the code it was handed.
- Overlaps (about 20): each "Not like" split stands; the step 2 tables confirm or flag them.
- Format changes (nine): accepted.
- Trapezoids: inclusive definition everywhere, teacher note naming the other.

The thirteen calls:
- Because Bridge: swap the helmet-law line for a third safety reason, so the tool is true in every state.
- Idiom Illustrator: add the grade 4 deck (L.4.5a, L.4.5b) as its own content, so it counts for grade 4 in the ledger.
- Myth Museum, Fire room: keep the Cherokee Water Spider story, the Cherokee Nation's own telling credited first,
  fresh-agent sensitivity read before Build.
- Ten Spanish tools: a fresh agent checks the Spanish text at spec revision; a person listens to a 20-line sample
  per tool at the Art and voice step. Who listens is asked then, not now.
- Mundo Hispano: bank voices with regional accents; a speaker per place only if a funder or volunteer appears.
- Eleven ELD tools: English only with pictures and read-aloud; home-language glossaries later as one shared kit
  feature.
- Code moves and the two module titles (Skateboard Fund Chances, Behind the Podcast): apply, in path step 4.
- Nine format changes: accept.
- State Story Timeline: Nebraska first as the model, other states in waves, each with its own sensitivity read.
  It is not in either proof course, so nothing is built until its course comes up in step 6.
- Changemaker Cards: keep the six.
- CSTA 2026 text: file it in data/standards with its licence noted, together with the other subjects' texts still
  owed from step 1 (science first, since the ledger cannot measure a course without its texts).
- Many Voices Book: bank voice for the whole book; native-speaker greetings only with volunteers and consent.
- Settle the Valley: SETTLED by Cory on the Desk, 2026-11-10 ("Use Claude's picks on all of these", card
  q-sara-specs-2). Hold the tool and rebuild it on one real nation's own published teaching materials when its
  course comes up, then ask that nation's education office to look at it before it goes live. No paid consultant
  unless a funder covers it. Why: a made-up first people is the kind of generic portrayal state reviews mark down.

## 2026-11-10, the maps (card q-maps-1)

- Live rework tools: yes. Fix the 26 live tools sorted as rework first in step 3; the 36 built ones wait until their
  course comes up.
- High school math: yes. Leave it until grade 4 math has proved the pattern.
- Thin specs: changed by Cory. Sara takes the spec fixes, and not only the 62 thin ones: the whole spec catalog.
  Claude builds a folder listing which spec needs which kind of fix (docs/spec-fixes/); after all are fixed Sara
  does a final review to confirm they meet the end standard (docs/spec-fixes/FINAL-REVIEW.md). This replaces
  "revise just before Build" as the default: specs are fixed ahead of Build.

## 2026-11-10, late: Shape before fixing (Cory, in chat)

- Cory asked why fixing came before Shape. Agreed change: Shape runs first, one course at a time, then the fixes for
  that course (specs by Sara, live tools by Claude). Only fixes that hold whatever the shape (a wrong fact, a broken
  control on a live tool) run ahead of it. This replaces "fix the 26 live rework tools first".
- Sara's order follows: courses that have been shaped, starting with the two proving courses.

## 2026-11-10, late: the first shape cards

- Grade 4 math (q-shape-math-4): yes to a second lesson tool for multiplying a fraction by a whole number
  (4.NF.B.4; Recipe Scaler keeps 4.NF.B.3). Yes to a second lesson tool for division (4.NBT.B.6; Area Model Builder
  keeps 4.NBT.B.5). On Angles and Line Plots Cory did not accept "do not split" as analysed: he thinks it could be
  two tools in the same module and asked for a reassessment. Reassessed and re-asked on the same card; the rule that
  came out of it is in docs/agents/catalog/shape/math-3.md ("The rule for a module with two topics").
- Grade 6 ELA (q-shape-ela-6): Claude's picks. The fourteen grade 6 to 8 band tools are part of the grade 6 course,
  each with a grade 6 path, and are Sara's next batch. A second lesson tool for drafting the argument (W.6.1c to e).
- Grade 5 math (q-shape-math-5): Claude's picks. Grocery Run keeps decimals and spending; a new lesson tool for
  whole-number multiplication and division (5.NBT.B.5, 5.NBT.B.6). Zoom by Tens keeps place value and powers of
  ten; a new lesson tool for reading, comparing and rounding decimals (5.NBT.A.3, 5.NBT.A.4).
- The five approved tools are not written as ideas yet. Each gets an idea card and a spec when its course's Build
  opens; until then the shape file is the record.

## 2026-11-11: grade 3 math, and the two-topic rule

- Grade 3 math (q-shape-math-3): "Use Claude's picks on all of these." All four second lesson tools approved, each
  in its existing module: unknowns, properties and unknown-factor division (3.OA.A.4, 3.OA.B.5, 3.OA.B.6; Equal
  Groups Zoo keeps 3.OA.A.1 to 3); equivalent fractions and comparing (3.NF.A.3; Fraction Trail keeps 3.NF.A.1 and
  3.NF.A.2); area as multiplication and addition (3.MD.C.7; Tile the Floor keeps 3.MD.C.5, 3.MD.C.6, 3.G.A.2); time
  to the minute and elapsed time (3.MD.A.1; Kitchen Lab keeps 3.MD.A.2).
- The two-topic rule (one module, two tools when the topics sit in separate modes or cannot both fit one sitting of
  about 35 minutes; otherwise one tool): Cory said in chat he likes the rule. It now stands for every course.
- Still open: the re-asked line plot question on q-shape-math-4.

## 2026-11-11: standing calls made while shaping the rest (Claude, under the Desk defaults)

- Shape questions go to the Desk only where a tool over four codes cannot be fixed inside one sitting and part of
  its load already reads as taught, so there is a line to split along. Four new cards: q-shape-math-6,
  q-shape-math-8, q-shape-ela-5, q-shape-ela-11 (five questions).
- Not asked, by rule: loaded tools where nothing reads as taught (fix the spec first), close calls (fix inside the
  tool), band tools (a path per grade first), high school math (waits for grade 4 math), and every subject outside
  math and ELA (rough reads).
- Two hand overrides, in shape/decisions.csv: Turn and Talk Wheel (kindergarten ELA) and Socratic Seminar Board
  (grade 10 ELA) keep their discussion standard; the rule would have moved the very thing each tool is for.

## 2026-11-11: the cold review, and five changes (Cory, in chat)

Cory asked for a cold review of the plan. Claude's own read and an independent agent's agreed: the diagnosis and
rules hold, but the plan measured specs, not courses, and proved a course too late. Cory: "Let's make all the
changes, the new findings seem sound."

1. Sara's queue stops at batch 4 until grade 4 math is proved.
2. The proof moves ahead of further fixing (ROADMAP step 4) and starts now: spine, three tools, one unit, a real
   rubric, a working teacher.
3. The measure is split: full on paper, full and live, verified, unit days.
4. Every spec carries three hooks: a check the teacher can see, English learner supports, access.
5. Subjects outside the core are parked, not dropped. (The agent proposed dropping them from the bar; Cory's goal
   keeps them.)

Also taken: a top-model spot-check on every re-read; Sara's final review is no longer the last word on a course.

## 2026-11-11: close every gap in the plan itself (Cory, in chat)

Cory: "improve the plan as written to close all the gaps we've found." Added to ROADMAP: "What a finished course
holds" (nine items; the definition of done for a course) and "Gaps found, and how each closes" (nineteen rows, each
with a step and a test for closed). Defaults Claude chose, open to change: about 150 teaching days per spine; three
sizes of assessment; public claims follow the ledger by script; two teachers before step 6 opens; a logic model
instead of any claim of results; Sara's time after batch 4 goes to unit pieces (asked on q-proof-math-4).

## 2026-11-11: every proposed second tool accepted (Cory, in chat)

Cory: "any questions that recommended a new tool, go ahead and accept that recommendation." Six approved, which
makes fifteen in all: the grade 4 line plot lesson (Skate Park Angles keeps angles; Jump Log is practice), grade 6
math Smoothie Lab (new tool takes 6.RP.A.2 and 3), grade 8 math Transformation Dock (new tool takes 8.G.A.1 and 5),
grade 5 ELA Fact Fusion (RI.5.6 and 7) and Slow-Mo Writer (W.5.3), grade 11 ELA Personal Essay Studio (W.11-12.3).
All in shape/decisions.csv. The proof card (q-proof-math-4) is not answered: Cory will review it soon. He also said
yes to drafting the grade 4 math year spine.

## 2026-11-11: the proof card and the spine card (Cory, in chat; the Desk was out of reach)

Yes to all eight picks.

- Build first: Community Plot Planner, Fraction Wall Duel, Road Trip Logbook.
- Teacher reader: a grade 2 teacher. Cory asks her. (The pick was a grade 3 to 5 teacher; grade 2 is
  close enough for a first read, and she is someone who will say what she thinks.)
- Rubric: EdReports K-8 math. Licence checked: all rights reserved, so docs/RUBRIC-MATH-K8.md links and
  summarises, and keeps no copy. Reading it added six gaps to the roadmap table.
- Sara after batch 4: unit pieces for the two proving courses, and her final review.
- A spine plans for about 150 days.
- The grade 4 math spine: order approved, line plots after adding fractions and angles near the end, day counts
  as a first cut. Its 46 rows are in data/units.csv as planned.

## 2026-11-11: the curriculum expert, and its first review (Cory, in chat)

Cory asked for a cold, informed pedagogical review of the grade 4 math spine and suggested a standing expert agent.
Both done: docs/agents/EXPERT.md (and .claude/agents/curriculum-expert.md), and
docs/reviews/math-4-spine-2026-11-11.md. Cory: "I really liked the analysis", and asked for two more spines with
expert reviews (grade 6 ELA and grade 4 science chosen by Claude: the second proving course, and the science a
grade 4 classroom teacher also teaches). He offered his Chrome session or to fetch any source that cannot be reached.

Taken without asking: the 65 percent line is confirmed in the evidence guide's own text; the spine's header counts
are corrected. Waiting on Cory (q-review-math-4): checks at the stretch level with respond days; 4.OA.A.3 split so
its full form follows division; the revised order (measurement after division, all major work done by day 123);
lines before angles, 16 days of geometry.

## 2026-11-11: two more spines and their expert reviews (Cory asked in chat)

Drafted by fresh agents, then reviewed cold by the curriculum expert: docs/courses/science-4-spine.md with
docs/reviews/science-4-spine-2026-11-11.md, and docs/courses/ela-6-spine.md with
docs/reviews/ela-6-spine-2026-11-11.md. Neither spine is approved and neither has rows in data/units.csv.

Waiting on Cory:

- **q-review-science-4:** move energy resources (4-ESS3-1) beside the energy and device stretch; life science and
  light to 21 days with two anchors (a cat at night, a plant that cannot move) and a plant in the end task; the
  revised 108-day sequence, with a 90-session path marked for ordinary schools; a signal device in place of the
  chain-reaction contraption, with three days on circuits.
- **q-review-ela-6:** settle a named, verified, licensed text set for every stretch before any unit is written, and
  add an informational shelf to the Reading Room; state a reading load per stretch and stop saying "read whole"
  where it does not fit; fold each cumulative check into the stretch end check and give it two periods; keep the
  child labor topic but move the written argument and debate to a live question; keep small units as rows in
  data/units.csv with a stretch column, and pilot a five-day stand-alone slice of stretch 2.

To be folded in without asking when each spine is revised: the smaller findings in each review (practices used more
than once, limits, safety, materials tiers, sensitivity notes, vocabulary and language fixes). Rubrics to file next:
EdReports Science K-5 v2.0 and the EQuIP rubric (science); EdReports ELA 6 to 12 v2.0 (ELA).

## 2026-11-11: "Yes, all" to the three expert reviews (Cory, in chat)

Cory approved every proposed change on q-review-math-4 (four), q-review-science-4 (four) and q-review-ela-6 (five).
The three spines were revised once each, with the smaller findings folded in. Site rule changed with it: readiness
and end checks sit at the stretch, not the unit, and each cumulative check has a respond day (ROADMAP, "What a
finished course holds", item 4). Grade 4 math rows in data/units.csv were regenerated from the revised spine.
Grade 4 science and grade 6 ELA stay drafts with no rows until Cory's final yes on each.

## 2026-11-11: the layers, and what a tool is for (Cory, in chat, a long discussion)

Cory asked whether the full curriculum should come before any tool. His view: tools are the end piece of
instruction, and if the structure is sound a tool is a means to a defined end. Where the discussion landed, all
agreed by Cory ("yes they sound right"; "this seems right to me"):

- The defined end lives in a unit plan, not the spine. A unit plan for every unit of a course comes before its
  tools. No tool is built or refined until a plan names its job.
- A tool can be whatever the unit needs; the limits are the site's promises, the physical world, open work only a
  person can judge, and cost. So: few key tools built first, lighter practice tools over time.
- We own the full course. Open courses are evidence and source material, not something to stitch together.
- Score codes and print sheets are fine as the record. A teacher judges open work.
- Grades 3 to 12 are designed for one device per student. Home school is a named audience.
- The curriculum expert's frequent cold reads are the main review, "and that has to be okay".
- The work is layered (foundation, standards, approach, progressions, spine, unit plan, lessons and tools). Layers
  are made solid enough to build on, not finished in the abstract. Layer 1 was scattered and is now one file,
  docs/FOUNDATION.md. Layer 3, the approach to teaching, is unwritten and is next.
- The unit plan has fixed fields, not a fixed length; two pages at most.

Written into: docs/FOUNDATION.md (new), docs/ROADMAP.md ("The layers", step 4a to 4f), BASELINE rule 23, EXPERT.md.
Open: the device assumption for K to 2; what happens to tools and specs no unit plan asks for.

## 2026-11-11: the approach to teaching, first and second draft (Cory asked for it in chat)

Cory: "go ahead and start writing the approach. ensure it is well sourced and backed ... get as far as you can and
we will take another pass later". Done so far: docs/APPROACH.md and docs/APPROACH-MATH.md drafted from sources
actually opened, read cold by the curriculum expert (docs/reviews/approach-2026-11-11.md: 34 claims checked, 27
confirmed as written, none invented), and revised once. The revision moved the math-shaped promises (daily exit
question, daily warm-up, understanding/fluency/use day marks) out of the shared core because the approved science
spine contradicts them; merged twelve principles into ten; replaced a hard "from grade 6" line on problem-first
openings with a condition; cut both pages roughly in half with the study detail moved to APPROACH-SOURCES.md; and
added proposed unit plan fields. Nothing is approved. Open with Cory on Desk card q-approach: tool timers, the
SPEC.md wording, the teach-first default.

## 2026-11-11: q-approach answered (Cory, in chat: "All three sound good to me. Let's also move forward with out the library")

1. No countdown timer is shown to a student in any tool. A teacher or parent may run a short paper sprint on taught
   facts, the student comparing only with their own last score. Written into docs/APPROACH-MATH.md.
2. SPEC.md "Explore first, then do" is renamed "Try it, see it, do it", with a line that the model follows at once.
3. In grades 2 to 5 teaching first is the default for anything new; a short opening task is allowed when students
   can attempt it and the goal is an idea; science sets its own rule on its own page. Already in docs/APPROACH.md,
   principle 4.

No library access: paywalled sources stay unread and nothing may rest on them (docs/APPROACH-SOURCES.md).
The approach as a whole still waits for Cory's read.

## 2026-11-11: step 4b, the grades 3 to 5 math progression (Cory: "Go ahead with the next piece")

docs/courses/math-3-5-progression.md drafted from the standards and the 2023 Progressions, read cold by the
curriculum expert (docs/reviews/math-3-5-progression-2026-11-11.md: nearly every code, quote and pointer checked
out; 31 of 33 findings right as written; about a dozen corrections), revised once. Applied without asking, as
corrections that change no day, order or unit: spine builds-on and sets-up pointers (A1 to A9, E4), 15 builds_on
links in data/sequence.csv (B1 to B14), and the stretch 16 limit in the progression (grade 4 does find unknown
angles on a line and where lines cross, per 4.MD.C.7; the first draft had wrongly pushed that to grade 7). With
Cory on Desk card q-progression-math-4: C1, D4, E1, E2.

Also this day: docs/agents/EXPERT.md now tells the expert to start from what earlier runs left in the repo (the
source list and evidence notes, the approach, the progression, earlier reviews) and to end each report with new
sources for the list. Cory asked whether gathering sources had improved the expert; it had not, until this.

## 2026-11-11: q-progression-math-4 answered (Cory, in chat: "yes to all 4. also, the overage on file word size is acceptable")

1. The pilot unit stays on days 89 to 93. Areas there are products within 100 or a one-digit number times a
   multiple of 10; area with larger sides returns in stretches 12, 13 and 14.
2. A facts check in days 1 to 6, repeated before day 94; help in warm-ups only.
3. The decimals rule for stretches 7 and 15: decimals may appear and be read, compared and renamed; every
   calculation is in whole numbers of the smaller unit or fractions over 10 and 100.
4. Unit 8.3 keeps three days; the third is rounding used to estimate and check.

Written into docs/courses/math-4-spine.md and docs/courses/math-3-5-progression.md. No day, order or unit moved, so
data/units.csv is unchanged. The progression page's length is accepted as it is.

## 2026-11-11: Sara's work after batch 4 (Cory, in chat)

Cory asked whether Sara can work the rest of the spines. Agreed: yes, math grades 3 and 5 first, as drafts with an
expert read each. Cory then: "give her a bit more to do, even if it needs corrected later" and "maybe she can also
do the drafts for the approach pages and rubric files for science and english". Her list is
docs/courses/NEXT-SPINES.md: grade 3 and 5 math spines; science rubric files and approach page; ELA rubric file,
approach page and the grade 6 text plan; then K to 2 and 6 to 8 math progressions and spines. All drafts; no
units.csv rows, no tool work, and anything that changes what a course teaches goes to Cory as a card. This bends
"one course finished before the next is started" on purpose: drafts of lower layers only. Unit pieces wait for 4c.

## 2026-11-11: step 4c, q-unit-plans answered (Cory, in chat)

The unit plan fields were tried on units 3.1, 9.1 and 11.1 and read cold by the curriculum expert
(docs/reviews/unit-plans-2026-11-11.md: every key right; the stretch needs its own sheet; check items reused taught
examples; pilot day 92 was grade 3 work). Revised once. Cory: "for the questions i agree with you on all cases. On
decision 8, i see value in both your point and the experts, please take the one with more structural rigor."

1. A stretch sheet is written before the unit plans of a stretch; the unit plan has 11 fields. Yes.
2. Unit 9.1 is days 72 to 73, unit 9.2 days 74 to 77. Yes; in the spine and data/units.csv.
3. Numbers rule, days 89 to 93: a perimeter used to find a side is even and 100 or less. Yes.
4. Readiness check timing: the expert's option was taken as the more rigorous structure. It is given before the
   stretch opens (last ten minutes of the previous stretch's last day, or of the respond day between), so it is
   marked before day 1. Cost: the respond half of a stretch's last day is twenty minutes, not thirty.
5. FOUNDATION: a key tool is the one a day is planned around, paper the fallback; the other kind is a light tool. Yes.
6. APPROACH principle 6: one job per use of a tool. Yes.
7. Community Plot Planner stays a key tool; Road Trip Logbook becomes a light tool; Fraction Wall Duel is held
   until units 3.3 and 3.4 are planned. The final first three are named at step 4e.
8. Word caps: unit plan 1,500, stretch sheet 700 plus its check tables, one-unit stretch 2,500. Yes.

Same day: Cory asked whether 93 courses is well grounded. It is a count of catalog pages. Counted as a school would
schedule them there are 105 (56 in the four core subjects): docs/COURSES-STATUS.md, generated by
scripts/course_status.py and shown on the Desk's new Dashboard tab. Cory: finishing every course to the adoption bar
is a firm bar to success; do not describe it as unrealistic. The Desk now has three tabs: Questions, Dashboard,
Roadmap.

## 2026-11-11: shared band modules (Cory, in chat: "use option 1")

Six sets of modules belong to a band, not one course: four English language arts sets (45 modules, 187 tool specs)
and single modules in English language development and physical education. Of three options (each spine claims
them; a shared shelf beside the courses; split each into one per grade), Cory chose the first. The module and its
tools stay shared; each grade's spine places the skill on its own days with that grade's standard and texts. The
two single modules fold into their nearest course.

Also: the spine's balance table gained a check column, and "practice tool" became "light tool" wherever it meant
the mark. Where it means the role (lesson, see why, practice) it stays.

## 2026-11-11 (evening): three cards answered (Cory, in Desk comments)

The full record, with what each answer means and what is still to apply, is in docs/HANDOFF.md.

**q-plans-4d-1 (grade 4 math plans, 9 choices).** Cory: "1, yes. 2, yes. 3, yes but mark for follow up after more
progress. 4, agree. 5, yes. 6, yes, always cover the whole standard. 7, yes. 8, yes. 9, yes."
So: stretch 3 teaches benchmarks before common denominators; word caps become 1,000 (unit plan, not counting
checks, errors, days) and 800 (stretch sheet, not counting check tables and error register), with one tool-asks
file per course; Fraction Wall Duel is a light tool, to be looked at again after more progress; the number line
splitter waits for stretch 7; the facts check (36 and 36, untimed, mark 32, a 9 by 9 table through stretch 3);
day 14 both directions, and as a standing rule always cover the whole standard; the fractions no-reuse rule;
stretch 10 number sizes; stretch 2 limits.

**q-bar-subjects (11 choices).** Cory: "1 needs a better option. this may require a unification of content
standards or possibly a "high watermark" method. 2 shelf foreign languages for a later pass (ASL included). 3 all.
4 they can stay separate but are allowed to be smaller than other courses by nature of the subject. 5 is another
place where i feel a "high watermark" may be best (follow the higher quality or rigor). 6 i lean to once per year,
but up to three times if the evidence indicates a need for more. 7 accept for now. 8 i agree for now but this is a
future area of growth. 9 yes and it might be small and thats okay. 10 yes but mark this for a deeper review. 11,
agreed"
Open after this: 1 (social studies content standards: work up unified and high watermark options) and 5 (what
"higher" means where instruments conflict on values). World languages, ASL included, are shelved.

**q-standards-currency (5 gaps).** Cory: "1, agree. 2 agree, lets fully update and cleanup where needed. 3, yes.
4, yes, fix with an opus model later. 5, agree but dont lose the note to load them when writing the spine."
The note for 5: the 26 AP and psychology modules get marked as not yet standards-checked now, and the course
framework is loaded when that course's spine is written.

They were applied later the same night; where each landed is in docs/HANDOFF.md, "Applied on 2026-11-11 (late)".

## 2026-11-11 (evening): core subjects first (Cory, in chat)

"set the soft goal that the core subjects are the initial focus, then the rest. this can be malleable where work is
complementary but when a choice needs to be made, the core subjects come first." Recorded as BASELINE rule 24,
in ROADMAP above the layers, and in docs/HANDOFF.md.

## 2026-11-11 (late): the evening's answers applied (Cory, in chat)

"go ahead and action anything that you recorded but wasnt delt with yet. then lets look at applying that to the
spine, template and plans"; "the course status table can stay as-is ... its a reminder for me"; "the stretch
expert reads can be done by sara"; on Sara's list: "add all of it and order it by what the biggest blockers are.
whichever item has the most waiting on it goes first." Where each decision landed is in docs/HANDOFF.md, "Applied
on 2026-11-11 (late)". The licence page was left for a later session with an Opus model, as Cory asked.

## 2026-11-11 (night): the cold strategic review accepted in full (Cory, in chat)

"i accept all of the reviewers recommendations, even the ones that overturn my decisions earlier. please action
those decisions so they take effect. Also i agree that the AI expert needs to be good enough, thats why i pushed
for added data (esp in pedagogy). that may need more work soon." And: "please redo saras work so she can get
started when we are done here."

The review is docs/reviews/strategic-review-2026-11-11.md. All twelve recommendations are decided. Three overturn
earlier answers: spec fixing stops now, not after batch 4; a qualified person is required for courses where
FOUNDATION section 7 says so (BASELINE rule 5 narrowed); the licence page was fixed the same night, not left for a
later session. The order of steps 4d, 4e and 4f changed: the pilot unit 11.1 is built first. New rules: BASELINE
25 to 28 and the narrowed "What goes to Cory". Where each landed: docs/HANDOFF.md, "Decided 2026-11-11 (night)".

Cory also asked whether the plan is still too heavy when an AI manages it, and what the fix is. The answer and
the proposed design are in docs/HANDOFF.md, "Plan weight"; it is a proposal to be tried on the pilot, not decided.

## 2026-11-11 (night): the plan architecture built (Cory, in chat)

"Let's implement those architectural fixes that you laid out. Then, if it changes anything in saras queue, make
the update". Built for grade 4 math stretch 11: data/plans/, scripts/plan.py (gates, tables, reading pack, defect
ledger), docs/courses/math-4/DEFAULTS.md, and the section "Facts live in data" in docs/courses/UNIT-PLAN.md.
Sara's pieces 1 and 4 changed to use it. The other five planned stretches are not yet in data.

## 2026-11-12: pilot unit plan, cold expert read (Sara's piece 1)

No decision by Cory was needed. The curriculum expert read docs/courses/math-4/s11.md cold: 15 findings, all
settled at item level, report in docs/reviews/unit-plan-s11-2026-11-12.md. The plan was revised once: part (g)
and end-check item 7 added, part (f) renamed, new stems for E92 and items 2, 3, 4, 5 and 6, a fraction exit
on day 91, minutes for days 89, 91 and 92, error C widened, the generator sheet and record sheet defined, tool
asks 7 and 8 added. `scripts/plan.py check` passes (18 items, 31 wrong answers). The verdict: the build can
start. Still owed: "Sara's read" at the top of the report. Two notes for the main session: the prose count is
1,898 words against the 1,800 cap, and the generator sheet's twelfth problem (one "times as long" area) was
added in revision to make the expert's count of twelve add up.

## 2026-11-11: ELA rubric page, approach page and stretch 2 rights list (Sara's piece 2)

No decision by Cory has been made; six are asked. Three drafts were written, each read cold by the curriculum
expert and revised once: docs/RUBRIC-ELA.md (report docs/reviews/rubric-ela-2026-11-11.md, 12 findings),
docs/APPROACH-ELA.md (report approach-ela-2026-11-11.md, 10 findings) and docs/courses/ela-6/RIGHTS.md (report
rights-ela-6-s2-2026-11-11.md, 12 findings). Settled by the expert at item level: which rubric indicators the
five-day pilot is read against; the pilot passage is Colum Part II chapters IV to VI whole; it sits below the
grade 6 to 8 band by measure (5.9) and stays, placed on judgment, with the text record saying so; the way-in
story is Baldwin's "The Cruel Tribute"; unit 2.5 reads a 2,000-word cut of the Monkey King chapter; background
text one is "The Ancient Greek City-States". Waiting for Cory's yes, written out as six cards in
docs/reviews/piece-2-cards-for-cory-2026-11-11.md because the Desk could not be opened from Sara's session:
whether grades 3 to 5 ELA claim foundational skills; new wording for APPROACH.md principle 3; text record,
question set and word list as data rows outside the word cap; the fallback second hero; the Monkey King as a
digest; background text two. Every rights row is "found, not yet second-read"; fifteen questions for the second
reader are listed in RIGHTS.md. Still owed: "Sara's read" on the three reports; the spine edits listed in the
cards file (for the main session); the findings are not logged with scripts/plan.py defect.

## 2026-11-12: Sara's pieces 1 and 2 taken in (Cory, in chat)

"sara did a little bit of work. i need to get this over to the opus 5.5 model. please take her work in, action
it, and update. then prep for changing models". Done by the main session: the six ELA questions placed on the
Desk as card q-ela-piece-2 (order 104), not yet answered; the expert's settled edits applied to
docs/courses/ela-6-spine.md; the new sources added to docs/APPROACH-SOURCES.md; the ELA findings logged in
data/plans/defects.csv; docs/reviews/DIGEST.md started; docs/pilots/COST.md started; the tool bins script
written (scripts/tool_bins.py, docs/TOOL-BINS.md). Settled by the main session at item level: the pilot plan's
prose stays at 1,898 words against the 1,800 cap until the pilot is built (the overage is the generator sheet
and record sheet definitions). Corrected: data/standards/ccss-math-focus.csv does have a header; the licence
page and the handoff page said it did not. Still open with Cory: card q-ela-piece-2; whether the other five
planned stretches move into data now or when next opened; in or not-now on the six extra pieces of a finished
course.

## 2026-11-12: card q-ela-piece-2, ELA rubric, approach and pilot texts (Cory, on the Desk)

"1, yes. 2, I agree with you.  3, i agree with you. 4, lets do our own research and find our own preferred
document. 5, i agree with you but if it doesnt work later, we find a new story. 6, use your suggestion but add a
note to upgrade to a free source later."

So: grades 3 to 5 ELA teach foundational skills; APPROACH.md principle 3 takes the expert's wording; ELA text
records, question sets and word lists are data rows outside the word cap; the fallback second hero is found by
our own research (report docs/reviews/fallback-hero-ela-6-2026-11-12.md); the Monkey King cut is taught now, a
labeled Curio Class retelling follows, and a new story replaces it if that does not work; background text two is
a short labeled Curio Class explainer with a note to upgrade to a free source later. Applied the same day to
RUBRIC-ELA.md, APPROACH.md, APPROACH-ELA.md, UNIT-PLAN.md, the grade 6 spine and RIGHTS.md.

Also 2026-11-12, in chat: Cory asked why the main CurioClass folder is no longer used and whether the several
folders risk version control trouble. Answer and a proposed clean-up are in docs/HANDOFF.md, "The folders".
Nothing was changed; it waits for his yes.

## 2026-11-12: the fallback hero and the folder clean-up (Cory, in chat)

"The Ogre of Rashomon sounds fine to me, lets go with that. yes, do the clean up as you described. the
Antigravity folders are no longer needed. be very sure that no useful work is lost in the cleanup."

Done: "The Ogre of Rashomon" (Ozaki, Japanese Fairy Tales) is the fallback second hero, row 5 of
docs/courses/ela-6/RIGHTS.md. The Word Wall work in S:\CurioClass was checked, committed and pushed; that folder
is level with GitHub and is where the main session works from now on. The Antigravity working copy was removed
after its ignored files were archived and compared; its branch stays on GitHub. Details and what is left for
Cory: docs/HANDOFF.md, "The folders".

## 2026-11-12: the Codex branch (Cory, in chat)

"Review, then merge". Reviewed: 141 new files and 5 changed, all under tools/, no conflict, no tool goes live,
the checkers pass. Merged codex/queue into main the same day. The tools stay in the frozen bin.

## 2026-11-12: the lesson-day template (Cory, in chat; card q-lesson-day)

"yes i approve lesson day."

So: docs/courses/LESSON-DAY.md draft 2 is the shape of every lesson day, proved on grade 4 math only until the
ELA and science pilots run. Questions 2 (no slides) and 3 (build the rest of unit 11.1 now) were not answered
separately; the card stays open on them. Cory also asked where the older shelves (sub day, Word Wall and the
rest, each tied to a tool) fit now that the lesson day exists; answered in chat the same day.

## 2026-11-12: the rest of q-lesson-day, the feedback note, the shelves, and course texts (Cory, on the Desk and in chat)

Card `q-lesson-day`: "Yes, no slides." and "Yes, build it now. Day 90 stays 'not ready' until its tool and sheets
exist." So lesson days ship with no slide decks, and the rest of unit 11.1 is built now.

Card `q-banner-hide`: "the x should stash it in a small peak panel so it can be brought back by the user if
needed". Done and live the same day: × tucks the home page note into a small "Feedback?" tab that brings it back.

Card `q-shelves-in-courses`: yes to all four. A lesson day names shelf items by id and the gate fails on an id that
does not exist; a course day's Sub Day packet is generated from the day; per-tool lesson plans stay for using a
tool on its own and link to the course days; unit 11.1 fills its own shelf gaps as pilot pieces, the generator
sheet as a preset of the existing generator, counted in COST.md.

In chat: "all questions answered. i have an additional comment though, i dont agree with your proposal for the
Reading Room. the rest of the proposals are good but that one needs changed. the reading room is too unrefined to
use as content for ELA. i have found that it is pretty good at higher levels but in mid and lower levels, im
finding that on average the stories are either very old or from other countries and cultures. thats fine for a
reading room but id like something newer and more relatable for course content."

So the Reading Room stays a shelf for independent reading and is not the source of course texts below the higher
grades (ECOSYSTEM.md). Where the newer texts come from, where the line falls, and what it means for the grade 6
ELA pilot (every one of its texts is an old Reading Room book) are on card `q-course-texts`.

## 2026-11-12: course texts (Cory, card q-course-texts)

1. Where newer course texts come from: "yes to your idea, but we can also probably do another deep dive for more
   fitting content if needed." So: mostly original Curio Class texts written to a per-grade text spec (present-day
   settings, children like the class), each read by a qualified ELA teacher before use; recent US government
   nonfiction (public domain) for informational texts; a further search for fitting open texts stays allowed.
2. The line: yes. Grades 9 to 12 may anchor on Reading Room texts. Kindergarten to grade 8 anchor on newer texts;
   an older text appears there only as a paired or optional read, never the anchor.
3. The grade 6 ELA pilot: yes. Keep heroes and their trials; the anchor becomes a new Curio Class hero story set
   today, with one myth retold in our own words as the paired text. The rights list is redone for the new texts,
   and stretches 3 and 4 get the same treatment when next opened. Grade 4 math goes first.

## 2026-11-12: after unit 11.1 (Cory, card q-plan-after-11-1, all three picks accepted)

1. Review cadence: not a full expert read on every day forever, and not spot checks yet. Lessons from the four day
   reads are folded in (47 of 50 fixed, 13 new gates). The next unit built gets a full expert read on every day, once,
   to measure whether the fixes worked. Then spot checks: scripts plus one cheap focused read on every day, a full
   expert read on one day in five plus every check day, and a teacher on a sample. Step back up if a spot check finds
   a new process defect. Written up in docs/pilots/REVIEW-CADENCE.md.
2. Order: grade 4 math is the main thread. The two five-day pilots (grade 6 ELA, then science) run once 11.1 has its
   teacher read, alongside grade 4 math. No other math course is built until they are in.
3. Tools: held until the frame is built, with two exceptions. Community Plot Planner stays first in the Codex queue
   (day 90 and the taught run need it). Codex keeps draining the non-course queue (Curiosities, Recess) until Pro ends
   2026-11-30. Claude Refine on those waits until the frame is built.

Applied: HANDOFF "Start here" and "The order after the pilot". Next unit opened: stretch 10 (days 79 to 88), moved
into data first.

## 2026-11-12: homeschool parents and the site's shape (Cory, in chat)

Asked in chat after stretches 1 and 9 landed: how much do we accommodate homeschooling parents (teachers stay the
primary users), and what should the site be now that tools are a piece of the course rather than the focal point.
Research behind the answer: homeschooling is 3.4% to 6% of K-12 students and growing; most families piece
resources together; about 3 in 4 parents have no teacher preparation; a home day is 2 to 4 hours for all subjects;
the popular free home curricula are a numbered page per day over 36 weeks; free classroom math curricula offer no
home path and lean on partner work.

1. Homeschool: option 1, "I agree with you on option 1." One course, no separate home track. Every lesson day
   carries a required "at home" block built from the same data (a 30 to 40 minute one-child path, what the parent
   says where the class has partner talk, which items to do, home swaps for materials), shown as an At home view of
   the day. At the course level: readiness checks double as placement, a 36-week numbered calendar, and a record
   sheet that works as a portfolio. Not now: separate home courses or multi-age plans.
2. The site: "you really found a good answer. I would love to see the mock-ups." The direction: two equal front
   doors (teach a course; find something for tomorrow) and a smaller Explore door for students; the course page as
   the heart (the year at a glance, numbered days, honest status per unit, print and offline per unit); one page per
   lesson day with Teach, Project, Student, Key, Print and At home views; tools as ingredients that keep their own
   pages and say where they are used; unbuilt courses still useful and plainly labelled; community without accounts
   (report a problem on every day, a public errata list, sign up to try a unit). Cory asked for a check that every
   existing piece still has a home before anything is built. Mock-ups and that check come next; no build yet.

## 2026-11-12: the home check, the mock-ups and names (Cory, in chat)

Shown the three mock-up boards (course page, day 74, where every piece lives) and the three overlaps the home check
found. Cory: "the draft pages look great! lets take the next step in solidifying the new design."

1. Teaching map: "I really like the teachers map but i agree with your perspective. can we meet in the middle and
   hide the map for now, then bring it back as a newly imagined visual representation of the spines and courses
   after they are all built?" Done the same day: the map is off the deploy build (`--map` builds it locally); its
   data is kept.
2. Sub Day: "sub day, i agree with you, your idea works." One sub-ready day per unit in each course; the per-tool
   packets stay on the Supply Closet shelf.
3. Names: "i prefer accuracy and standardization. lets go with the best known word for each thing we build and lock
   it in both internally and externally." A deep scan writes docs/GLOSSARY.md and a staged rename plan; obvious
   fixes are made, the rest come back as a plan.
4. The design is written down in docs/SITE-DESIGN.md, with a proposed build order.

## 2026-11-12: course level names (Cory, in chat; card 112 q-course-level-names, both picks accepted)

> okay, lets do the naming updates everywhere. use your recommendations. include secondary things like the review
> desk so all naming conventions are standard everywhere.

1. The course levels take the words teachers know: stretch becomes **unit**, unit becomes **section**, spine becomes
   **scope and sequence**, end check becomes **end-of-unit assessment** (check day becomes **assessment day**). Ids,
   item ids and folders keep their names (`s11-...`, `sNN.md`, `uNN-N/`).
2. Sub-ready days: one per unit in the new sense, 18 a year in grade 4 math.
3. The rest of the naming scan's staged plan goes ahead on its recommendations: exit slip becomes exit ticket, the
   day kind `Use` becomes Application, topic pages move from /modules/ to /topics/ with redirects (the `module_id`
   code name lags, as the glossary records), the tool role "lesson" becomes "teach". The Review Desk follows the
   same words. Entries above this one are history and keep the words of their day.

## 2026-11-12: unit 4 readiness sheet (Cory, on the Desk; card 113 q-unit4-readiness, pick accepted)

> Yes. Write unit 4's readiness sheet now from the four chosen items (about one short sheet), and day 24's last 10
> minutes use it instead of rereading items 2 and 5. The rest of unit 4 waits for its turn.

Done the same day in the unit 3 fix pass (75f0c406): `courses/math-4/u04-1/readiness.md`, rows s04-R1 to R4.


## 2026-11-12: math base text and the social studies content standard (Cory, in chat)

> okay, i like your suggestion for IM being our base and eureka being a reference. that covers math [...] for
> social studies, i like option D "hybrid" and Massachusetts is great. im also okay with the 8 of 14 outline
> adjustment.

1. **Math:** Illustrative Mathematics (CC BY 4.0) is the base text Curio Class adapts into its own days, tone and
   format, with a credit line that says it was changed. Eureka Math / EngageNY (CC BY-NC-SA 4.0) is a reference
   only: its sequence, models and ideas, never its problems or wording, so every page stays CC BY 4.0. First step:
   adapt the matching grade 4 unit into our unit 4 days and run it through the same reads as units 2 and 3.
2. **Social studies:** option (d), Path 1: C3 for skills, Massachusetts 2018 as the content anchor in
   Massachusetts's course order (about 8 of 14 course outlines redrawn), checked unit by unit against a named few,
   every addition recorded. Paper: docs/reviews/social-studies-content-standard-2026-11-12.md. Not yet decided:
   the "your state" plan for state study and the values order (both in that paper).

## 2026-11-12: framework, state study and the values rule (Cory, in chat)

> would this change our foundational framework or would we mold the curriculum we find to fit our site? for the
> two social studies points, i think we should skip the individual state content and replace it. we can build our
> own filler and borrow or reference to make it solid. for the values question, the first two examples show that
> higher courts disagreed, we will always side with the higher court. in the case of the LGBTQ history, we always
> side with human kindness and openness. we do not hide humanity, we teach with dignity and respect using facts and
> backed sources. we do take grade level and life experience into consideration though. Gay sex isnt a 2nd grade
> topic.

1. **Framework:** we mold what we find to fit Curio Class. FOUNDATION section 1 now names a "base text": an open
   program with terms as open as ours (CC BY or public domain), adapted into our days and voice with credit.
   NC or SA programs stay evidence only.
2. **State study:** the anchor's own-state content (Massachusetts grade 3) is not taught. Curio Class writes its
   own replacement for that year, borrowing from and referencing open sources, held to the same reads.
3. **Values rule,** in order:
   a. Where a court has ruled, side with the higher court.
   b. Facts and backed sources decide claims (the discipline's evidence first).
   c. People are taught with dignity, respect, kindness and openness; we do not hide humanity. LGBTQ people
      appear where history includes them.
   d. Grade level and life experience set how and when: the subject is taught at the depth suited to the age
      (for example, sexual content is not a grade 2 topic).
   Note from the lead session: of the paper's cases, only Oklahoma was a court ruling, and it was on procedure
   (open meetings), not content; Florida's African American history strand was disputed by scholarly bodies,
   not courts. Those cases fall to rule b.

## 2026-11-12: science and ELA base texts (Cory, in chat)

> yes use both and begin downloading and storing all the needed data to build on

1. **Science 6 to 8:** OpenSciEd Middle School (CC BY 4.0) is the base text. K to 5 and high school: reference
   only (OpenSciEd Elementary and high school are NC), Curio Class writes its own; NASA, USGS, NOAA and pre-2026-03-29
   PhET simulations are free extras.
2. **ELA K to 5:** EL Education K-5, 2017 edition (CC BY 4.0) is the base text, its trade books replaced with our
   own texts. Never mix in the 2025 edition or Skills Block 2024 (CC BY-NC). ELA 6 to 12: our own, on public-domain
   texts; everything else reference only. CommonLit is not used at all (its terms bar AI tools).
3. Copies are stored outside the repo in S:\CurioClass-sources\ (README there); the repo record is
   docs/sources/BASE-TEXTS.md.

## 2026-11-13: science 6 to 8 order and equipment (Cory, in chat)

> I think we should lean towards redrawing our science order to match theirs as long as we don't lose overall
> quality. For science equipment, I think all three are possible. ... substitutes where possible and the no kit
> otherwise ... Can we use [our online tools] to fill in our own simulations? ... It could also show bigger
> experiments that could never be done in class like large reactions, ecosystem models, etc.

1. **Order:** grades 6 to 8 science are redrawn to OpenSciEd's 18 units, on the condition that overall quality holds.
   Before the redraw lands, a short check lists anything our current order teaches better or that the redraw would
   lose (topics, standards coverage, grade fit), and each loss is either kept inside a unit or brought to Cory.
2. **Equipment:** household substitutes wherever safe; a no-kit data path otherwise. All three paths are allowed.
3. **Simulations:** Curio Class's own online tools may serve as simulations, both as a no-kit path and for
   experiments no classroom could run (large reactions, ecosystem models and the like). Each is a tool build through
   the normal tool pipeline; tools stay held until the frame is built (card q-plan-after-11-1), so simulations are
   listed per unit now and built later.

## 2026-11-13: pipeline audit questions (docs/reviews/pipeline-audit-2026-11-13.md, section 8)

1. Course order: no preference; do what is pedagogically best. Where a base text exists, its order is the default
   frame only when the loss check finds it at least as good for learning.
2. Grade 4 math: same answer. Keeping the approved order is fine if it does not harm learning.
3. Teacher reader: the expert agent reads in the teacher's place for now (Cory 2026-11-13).
4. Budget for the control reliability read and the unit 8 base-text-first test: approved. Keep it small, but quality
   comes first.
5. Login-gated IM material (cool-downs, teacher guides, assessments): take it. Cory signs in himself in Chrome; the
   lead downloads under his session. Same light-rigor credit rule.

## 2026-11-13: unit 4 sections 2 to 4 (docs/PRODUCTION-PATH.md, section 6, question 1)

> Go with your recommendation to replan

1. Unit 4 sections 2 to 4 (days 29 to 38) are re-planned from unit 4's source map and cross-day CSVs before any of
   their days are written, then written, read and fixed (PRODUCTION-PATH step 3).
2. The separate unit 8 base-text-first test is dropped; unit 4 is the harder case. Unit 8 comes back only if unit
   4's result is unclear.

## 2026-11-13: IM login-gated material withdrawn (Cory, in chat)

> i dont think ill get the IM login. it wants to verify that im an educator and i dont have that credential. can we
> proceed without it?

1. Answer 5 of the pipeline audit questions above is withdrawn. Curio Class uses only IM's free public pages (lesson,
   prep, student task PDFs, blackline masters, unit practice problems without solutions). No account, no gated
   download, no work-around.
2. Our exits and assessments stay our own, as they always were. The math content reviewer (PRODUCTION-PATH step 7)
   is the outside check on them.

## 2026-11-13: days 29 to 38 held for the grade 4 course map (Cory, in chat)

> Yes, pause those days.

1. Days 29 to 38 are not written until grade 4's course-level source map exists (every IM grade 4 lesson mapped to
   our units) and an expert has read it for unit edges and day counts. Top-down means the course level is settled
   before a unit is: the unit 4 re-plan held 10 days only so later day numbers would not shift, which let existing
   work set a limit the plan should decide.
2. If the map leaves unit 4's edges and day count standing, the days are written on the re-plan as fixed. If it
   moves them, unit 4 is re-planned again first.

## 2026-11-13: all math mapped at the course level first (Cory, in chat: "Option A")

1. Every math course, K to 12, gets a scope and sequence and a course map against IM (every IM lesson placed in one
   of our units, scripted from IM's free pages, then judged), with the handoffs between grades checked, before any
   more math days are written. Order: grade 4 (running), grades 3 and 5 with grade 4's edges rechecked, the rest
   of K to 8, then high school. An expert reads the maps; scope and sequence changes come to Cory.
2. Unit and section plans stay one unit ahead of writing (BASELINE rule 25); they are not planned in advance.
3. Fixes to written days keep running, except days 25 to 28 (unit 4), held until the grade 4 map is read.
4. All other math day writing is paused. The ELA and science pilots are not affected by this; when they start, the
   same top-down rule is settled for them.

## 2026-11-13: course mapping paused too (Cory, in chat)

> Actually, pause the mapping as well. We need the master plan to finish being settled.

1. The grade 4 course map was stopped before it wrote anything. The scripted table of IM's 149 grade 4 lessons is
   kept outside the repo for when mapping resumes.
2. All new math planning and writing waits until the master plan (docs/PRODUCTION-PATH.md) is settled. Fixes to
   written days may still run (except days 25 to 28).

## 2026-11-13: a progression layer above the course (Cory, in chat, PRODUCTION-PATH question 4)

> yes i agree with a progression layer.

1. Step 0 of docs/PRODUCTION-PATH.md is approved: a progression per subject, all its grades, kept as data with
   gates (data/progressions/<subject>.csv), above the course level.
2. Cory then proposed an order for the whole build (progressions for the four core subjects, then courses, then
   baselines with social studies first and math last). It is being assessed; nothing is built until he settles it.

## 2026-11-13: the build order for the core subjects (Cory, in chat, after two rounds of assessment)

1. Pre-work, settled before the plan starts: the social studies content standard (unified set or "high
   watermark"); a scout for an openly licensed social studies base text (if none fits, social studies stays the
   clean-slate subject and science goes second); BASELINE rule 25 replaced by this order.
2. Progressions for the four core subjects, then a review. Course framing for all four, then a review,
   a whole-structure check and a website design check: baseline 1.
3. Social studies first: scope and sequence, review, units, review, a probe (a few days written to test the unit
   template), then a full review from the progressions down: baseline 2.
4. The same cycle for the other subjects, math last (science second if social studies has no base text).
   A final all-subject, all-course review.
5. Then sections, days and lessons, starting with a guard: a few entries written below the full unit level, with
   "on" and "off" defined beforehand. Then tools are unlocked.
6. The 49 non-core courses come after the core subjects.

## 2026-11-13: the standard stands, no people yet, Codex, no ceiling (Cory, in chat)

> yes it stands unless you have reason to believe it isnt solid enough for our new plan. if thats the case we do
> more pre-work and make it good enough. [...] we have no people, part of the pre-work will need to be ensuring our
> expert reviewing agent is well built enough to handle this work. codex can absolutely be used. [...] no spend
> ceiling. lets be judicious and efficient with our tokens but again, we dont sacrifice quality.

1. **Social studies option (d) of 2026-11-12 stands.** The lead found it sound as a decision but not yet usable for
   a progression (anchor not loaded, course list still in California's order, check states not named, the
   replaced state-study year not designed). That work is pre-work P1a to P1e in docs/PRODUCTION-PATH.md.
2. **No people yet.** Pre-work P5 makes the expert agent good enough first: subject lenses, a science bar and the
   social studies bar, briefs for the new layers, and a calibration test with planted faults, read by the expert
   and by Codex. FOUNDATION 7.3 still applies: nothing is called finished without qualified people.
3. **Codex is used freely** (its weekly budget resets; large use is open when needed).
4. **No spending ceiling.** Judicious and efficient with tokens, never at the cost of quality.

## 2026-11-13: card q-ss-course-list, the social studies course list (Cory, in chat)

> yes to the dashboard question, go with your recommendation. [...] when we fill in grade 3, can we use other
> states standards to help fill in that year? if so, lets do that. whatever makes the curriculum the best.

1. **The course list is redrawn to Massachusetts 2018 order** as in docs/courses/social-studies/STANDARD.md
   section 2, with the lead's pick for high school: World History I and II in grades 9 and 10, US History I and II
   in 11 and 12, Government and Economics as half years in 11 and 12. Core social studies goes from 13 courses to 15.
2. **Grade 3 draws on other states' grade 3 standards** wherever they make the year better (read only, our own
   words), on top of the Massachusetts skills kept in general form and C3.


## 2026-11-13: cards q-probe-guard, q-ss-partial-bases, q-hs-science-core (Cory, on the Desk)

- **q-probe-guard:** "this seems overly complex but i think i agree. these only happen after unit writing but
  before baseline 1?" The lines stand (docs/pipeline/PROBE-GUARD.md, now with a short version at the top). On the
  timing: no. Baseline 1 comes first, after the course frames (step 2). The probe runs once a subject's units are
  planned (social studies first, step 4, before baseline 2), and the guard runs once every subject's units are
  planned, before full writing (step 7). Both write a few days from unit plans; neither writes full units.
- **q-ss-partial-bases:** (1) the UK Open Government Licence v3.0 joins the base-text bar, with each Oak item
  checked for third-party material and Oak named only in the credit line. (2) On the OpenStax line about AI:
  "these are not being used to train AI. AI isnt "taking them in" i say we are fully fine to use them under that
  clause." The retired CC BY OpenStax books (American Government 3e, Economics 2e, Psychology 1e) are partial base
  texts; the current CC BY-NC-SA editions stay reference.
- **q-hs-science-core:** yes. Physics is core; the Earth and space standards are folded into Biology, Chemistry and
  Physics; Earth and Space Science and Environmental Science stay electives. data/courses.csv updated.

## 2026-11-13: card q-calibration-1 (Cory, on the Desk)

- **q-calibration-1:** "they are good to go as you suggested." Both readers (the expert agent and Codex) are
  trusted for progressions, frames, scopes and sequences and unit plans, and both read the progressions and frames.
  Codex runs by script with no clicks (scripts/codex_read.py; Cory 2026-11-13: "use a script to send it over there
  automatically, no approval or interaction from me is needed"). The re-run with fresh plantings stays L10.

## 2026-11-13: card q-ss-progression-1 (Cory, on the Desk)

- **Government and Economics:** open to grade 11 or 12. Their rows stay at grade 12 in the data, but no row
  assumes a US History I skill any more: 23 links removed, the content examples retaught in brief in the row, and
  the skills rewired to grade 8 civics, grade 7 and grade 10 rows (data/progressions/social-studies.csv).
- **The writers' eight calls:** kept as drafted (shared grades 1 and 2 economics split once; "your own state";
  survey plus one in depth for World History's one-example standards; Rwanda as the grade 10 genocide anchor,
  Srebrenica second; C3 economics inside grade 3 to 8 history units with a named activity; the added grade 4 and 5
  hard history with teacher notes; Native nations as present-day governments in grade 8; economics in both US
  History II, as a review toolkit, and Economics).

## 2026-11-13: card q-ela-progression-1 (Cory, on the Desk)

- **The dash (L.6.2a, L.8.2a):** taught, as picked. A dash appears only inside the exercise sentences students
  punctuate and the texts they read; all Curio Class prose stays free of em dashes.
- **Long texts in grades 9 to 12:** "i would really like more recognizable and recent literature. lets figure out
  how to do that without messing with the standards." The standards name few texts (Shakespeare, foundational
  American works, the founding documents) and those stay. Every other anchor text in grades 9 to 12 is picked for
  being recognizable and as recent as the licence allows: the 20th-century works now in the US public domain
  (published 1930 or earlier, one more year each January, for example The Great Gatsby, Mrs Dalloway, Passing, A
  Farewell to Arms, The Weary Blues), recent open-licence texts, and short quoted excerpts of well-known recent
  books inside Curio Class's own lessons. No student is sent to a library or a paid copy. The ELA 9 to 12 course
  frames (step 2) run a text search to this rule and say which pick each year anchors on.

## 2026-11-13: card q-cross-progression-1 (Cory, on the Desk)

- **ELA grade 5 unit 4 topic:** yes, as picked. Unit 4 becomes water (how much of Earth's water is usable and how
  communities share it), read beside grade 5 science's water and resources rows (s5-water-distribution,
  s5-protect-resources). The reading and writing standards are unchanged; only the topic moves off the base text's
  disaster module. Nine grade 5 rows and e6-reading-range updated in data/progressions/ela.csv.

## 2026-11-14: card q-ss-frames-1, social studies course frames (Cory, on the Desk)

1. **Time a day:** yes, as picked (40 to 45 minutes in grades 3 to 12; 64, 96 and 96 days in K to 2).
2. **Community and qualified readers:** "We have no support for this, it's just us. Ensure that the sensitivity
   agent is well educated, and we will make the best effort we can to teach with honesty and dignity at an age
   appropriate level." No outside readers are looked for. The fresh sensitivity agent is the read, and it must study
   the community's own published voice and the scholarship before it judges (docs/pipeline/briefs/sensitivity-read.md).
   This reverses the 2026-11-11 change to BASELINE rule 5 and the community row of FOUNDATION 7.3.
3. **Grade 12 timetable:** yes, as picked (Government in the fall, Economics in the spring; either may be taken in
   grade 11).
4. **Personal Finance:** "I don't think it needs to be a course but it can be lightly integrated. Since it's covered
   elsewhere, that will be the main education point." No core course. Economics keeps its credit and budgeting rows as
   the main teaching; light touches elsewhere (math percent and interest problems, a family budget case) only where a
   unit already fits them, no added days. The career and technical elective stays listed.
5. **History and science literacy standards (RH, RST, WHST):** yes, as picked. Load them; the 6 to 12 social
   studies and science courses meet them alongside their own standards, no extra days.
6. **Since Time Immemorial:** "Honor it mostly. It still needs to fit our structure and tone. The content shouldn't
   change though." Where Curio Class adapts its lessons: the content (facts, the tribes' own words and framing) is
   kept as written; the lesson shape and voice follow Curio Class; the credit line says it is adapted from Since Time
   Immemorial and that the content is theirs.

## 2026-11-14: card q-frames-ela-sci-math-1, ELA, science and math course frames (Cory, on the Desk)

1. **Time a day:** yes, as picked (160 days everywhere with the named condensations; shorter-period paths decided at
   each course's scope and sequence).
2. **Qualified readers:** "We have no support. Our agents are our best hope for success." No math content reviewer,
   science safety teacher or ELA teacher is looked for. Agent reads take those places: an answer-key read that solves
   every item cold beside the script check (BASELINE rule 27), a safety read against published school science safety
   guidance, and the expert's text read (docs/pipeline/briefs/sensitivity-read.md names all three).
3. **Community and cultural readers:** "Same as the last answer": the well-educated sensitivity agent, no outside
   readers.
4. **Science materials:** approved as picked (about $40 a class K and 1, $50 grade 2, $25 a unit grade 3, $30 a unit
   grades 4 and 5; no-kit routes in Chemistry and Physics unit 5 count as partial coverage, said plainly).
5. **Math paths:** not now, as picked (later.csv L15).
6. **ELA 6 to 8 texts:** "Yes, I agree but our agent is the check, not a teacher." Primary documents may anchor a unit
   where the standard's work is on them; the original literary pieces are written in house and read by the expert
   agent, not a teacher.
7. **ELA 9 to 12 check set:** yes, as picked (the college-level English language and literature frameworks and New
   York's Next Generation 11 to 12 standards, as the check set only).
8. **Smaller calls:** yes to all three (ELA 10 and World History II share one research product; grade 9's long text
   as planned; K to 2 may assume one shared classroom device, always with a paper path).

## 2026-11-14: card q-baseline-1, question 2 (Cory, in chat, before the card showed)

2. **Course pages:** "I think I want all units to go forward, not just grade 4 math." Course and unit pages are built for all 52
   core courses from the frames, not grade 4 math first. They stay hidden from the live site until Cory says (the site is
   not launched). Questions 1 and 3 wait on the Desk.


## 2026-11-14: card q-baseline-1, baseline 1 (Cory, on the Desk)

1. **Site design changes:** yes, as picked. Written into docs/SITE-DESIGN.md now (unit page, section URLs nested under the unit, a place
   for course-level check days, the course page showing the frame, fixed day addresses, courses on the find pages); built
   when the first course pages are built.
2. **Course pages:** now, from the frames, for all 52 core courses (chat answer above: all units go forward). Hidden
   from the live site until Cory says.
3. **Government unit 9 (NML.T5.5):** an optional outside-expert step the teacher arranges, with the paper path always
   complete on its own (docs/courses/us-government-and-politics/frame.md, For the lead 1).


## 2026-11-14: readiness check timing, every course (Cory, in chat, confirming card q-unit-plans of 2026-11-11)

Cory confirmed his Desk choice of 2026-11-11 (card q-unit-plans, decision 4 above) and made it the one timing for every
course, grade 4 math included.

1. **When:** a unit's readiness check is given before the unit opens, so its results shape day 1: in the last ten
   minutes of the previous unit's last day, or of the respond day or course-level check respond day where one sits
   between the two units. A unit 1 readiness check is served by the start-of-year check.
2. **Refinements approved:** a few days ahead at most, never weeks, so the results stay fresh; day 1 of every unit
   stays clean for the hook and the compelling question.
3. **Which units hold one does not change:** sequence-write.md rule 2 (a row used the year before or earlier the same
   year opens as a retrieval task inside a day; a row last used two or more grades back gets a readiness check).
4. **Applied:** UNIT-PLAN.md (header, fields 4 and 11, the field template), GLOSSARY.md, the sequence-write,
   sequence-read, frame-write, plan and plan-read briefs; the 15 social studies scopes and sequences and days.csv files
   (45 checks moved off a unit's first day: 39 to the respond day before the unit, 6 unit 1 checks to the start-of-year
   check); scripts/sequence.py now fails a readiness day on a unit's first day. Report:
   docs/reviews/readiness-timing-2026-11-14.md.

## 2026-11-14: unit plans and days by script, Codex and Claude reads (Cory, in chat)

1. **Unit plans, now:** scripts/unit_skeleton.py fills the mechanical fields; Codex fills the judgement fields on its
   own quota (scripts/codex_units.py, docs/pipeline/briefs/plan-codex.md), gated by scripts/unitplan.py; then a Claude
   expert read and a Codex read of every plan, a Claude fix pass, and one structure pass. No local model.
2. **Skeleton scripts for math, ELA and science** are built now and edited before each subject uses them.
3. **Sections, days and lessons will use the same workflow** (script skeleton, Codex writes, code gates, Codex reads
   every day, Claude reads deeply on a sample and on flags), replacing the step 8 plan of a full Claude read on every
   day. Its test waits until the unit plans are done or nearly done, so the lessons and findings from unit
   development shape the test first.

## 2026-11-14: science standards base, NGSS over Massachusetts STE (Cory, in chat)

Cory prefers NGSS over the Massachusetts 2016 STE framework, with the better teaching outcome as the tiebreak. Lead
reading: NGSS stays the base for every science course. The 23 codes Massachusetts leaves out stay taught, the
crosscutting concepts stay in the standards, and NGSS wording governs. Massachusetts becomes a crosswalk only: a
plan may note where Massachusetts folds, splits or regrades a code, and never drops an NGSS code to match it.
Source: docs/reviews/science-data-gaps-2026-11-14.md (Massachusetts codes).

## 2026-11-14: K to 2 science meets three times a week (Cory, in chat)

Kindergarten, grade 1 and grade 2 science had more days than two meetings a week allow (64, 68 and 76 days against
58, 58 and 56). Cory: "three meetings a week for k-2 science is fine." The days stay; the frames and frames.csv
move to three meetings a week (per_week 3), and the calendar is regenerated with `frame.py sync`. Applied in the
science scope fix pass, after the Codex scope run, so running jobs are not disturbed. Source:
docs/reviews/sequence-science-grade-2-codex-2026-11-14.md, finding 1.

## 2026-11-14: four open questions from the continuity review (Cory, in chat: "Yes, all four")

1. Rights and Spanish readers become agent reads now; the funding rows stay, marked "only if funded".
2. Through scope and sequence and unit plans, each subject's lens (docs/agents/lenses/) plus its rubric stands in
   for an approach page. A short approach page per subject is written before days.
3. Timers (narrowed by Cory the same day, after the live site check): a timer is allowed where it has a grounded
   purpose, such as a pace cue, a movement game or classroom management. The rule is against timers with no
   purpose. Cory, on the reading pie timers, the movement timer, the projector timer and game night: "all those
   timers seem fine to me, they all have a grounded purpose." GAMES.md timed modes stay where each has a purpose
   (check each; do not strip). Every doc that said "no timers shown to students" takes this wording.
4. Course counts, said the same way everywhere: "107 courses (105 active, 2 world languages shelved); 52 core
   courses in the four core subjects plus 6 core electives".

## 2026-11-14: grade 2 science mid-year check moves to week 20 (Cory, in chat: "Yes, move it")

So grade 2 science fits three meetings a week with every day kept, its mid-year course-level check moves from week
17 to week 20 (docs/reviews/sequence-science-grade-2-2026-11-14.md, For Cory). The science scope fix pass applies it
to the frame's calendar pin and days.csv, and `frame.py sync` regenerates the calendar.

## 2026-11-15: Religious texts are read as literature where a standard calls for them (Cory, in chat)

RL.8.9 and RL.9-10.9 name religious works such as the Bible as examples of source material. Cory: "yes, as
literature is fine." Where a standard calls for it, a religious text may be read as literature or history (its
story, its language, how later writers drew on it), never as scripture: no religious text is an anchor, the class
studies what a text says and how later works use it, and no student is asked to state or perform a belief. Grade 8
unit 4 stays with myths and folk tales (no change needed). Grade 10 day 86 (Paradise Lost) and grade 11's Winthrop
sermon stand as planned, read as literature and as a seminal US document. Each such day gets the sensitivity read
with its unit plan. The ELA fix pass replaces the "open with Cory (progression stitch, item 11)" lines in the
grade 8 frame (unit 4 row and For the lead item 6) with this ruling. Source: expert reads of ELA grades 8 to 11,
2026-11-15.

## 2026-11-15: later list calls (Cory, in chat, on Remote Control)

- ELA text records: edition and rights are filled as the units are written. Unit writers give each text's edition
  and rights basis in field 10; the lead copies them into data/plans/ela-texts.csv after each batch (later.csv L32).
- Day skeleton: built now as a living draft, before its first real need. Cory: "im hoping that having a file there
  longer will help accumulate improvements along the way to its first real need." scripts/day_skeleton.py writes a
  sidecar per day; DAY-SKELETON.md keeps its draft log (L31).
- Contrasting audiences in ELA grade 12 (L30): "L30 is good." One spine, two routes: the contrast is the audience's
  relationship and expertise, not headcount. Classroom: student panels, the teacher as lead judge, a second audience
  of another class, staff or an outside venue. Single-parent home: the parent is the live first audience and lead
  judge, and the second is a real listener outside the home from a menu (a relative or family friend by phone or
  video; a library, co-op or community group; a written public piece). Fallback: two contrasting pieces to two
  outside audiences, the parent asking live questions. Why: a home of one parent and one child has no second
  listener, and quality must match the classroom; the same rubric rows, a planning sheet showing what changed between
  audiences and a short reflection hold it equal. One outside audience serves ELA 12 unit 8 and US History II unit 12.
- Day pages (L23): "use your recommendation as long as it holds useful through the future growth." One source file
  per day, published as one page per section with each day as an anchor. Why: about 13,000 files for 105 courses
  against the free host's 20,000 (one page per day would be about 30,000); each new course adds its section count,
  not its day count.
- Licence and "first free complete" claim (L16): "leave it for now."
- Long day notes (ELA kindergarten to grade 2 most of all): "something that can be a bit long in the unit but should
  reduce when the teacher gets them unless they have a need to be that long." A days.csv note may run long as writer
  input; the teacher page keeps only what the teacher needs in the room.

## 2026-11-15: flatten the living docs; this file becomes the one decision log (Cory, in chat)

Cory: "please ensure you understand the underlying request. if you feel that you do, please go ahead with the
flattening", approving the lead's recommendation of 2026-11-14: keep a single decision log as the home for who
decided what, when and why, and flatten everything else. Why: every agent and Codex job reads AGENTS.md, HANDOFF,
PRODUCTION-PATH, the glossary and its brief before working; layered dated changes make each read longer and costlier
and leave readers to work out which paragraph wins, which is where most continuity problems came from. A flattened
doc states each rule once, as it stands, with a short pointer here; the full reasoning and Cory's words live only in
this file, which is append-only; git keeps every earlier version; dated reports are records and are not flattened.
The habit from now on: a decision updates the doc that holds the rule in place and adds one entry here, never a new
dated paragraph under the old rule. HANDOFF holds only the current state and next steps.

## Decisions carried here by the flattening (2026-11-15)

The flattening moved the dated reasons and Cory's words out of the living docs. The lines below are those reasons,
oldest first, with the doc and section each came from. Where several docs held the same decision, it appears once.

- 2026-10-27, Cory: answered the decision board (172 of 208 answered, 157 recommendations accepted, 3 own calls, 12
  held with notes); BASELINE rules 1 to 10, its specific calls and its growing-up-q-a gate were drawn from those
  answers (raw answers answers.json, questions decisions.json). Why: so spec, build and review agents settle
  questions with these rules and bring Cory only what they cannot settle; several of the 12 holds were "need more
  info", which is why every question to Cory comes with full context. (BASELINE.md, intro and "What goes to Cory")
- 2026-10-27, Cory: ASL tools are graphics only, no video and no photos of people; do not re-pitch video. Why: not
  recorded beyond Cory's call; the collection may change its format (storyboard panels, renderings, labeled sign
  parameters) instead. (BASELINE.md, "Specific calls")
- 2026-11-03, Cory: BASELINE rules 11 to 15 adopted (people art drawn by Codex, on a contact sheet Cory sees and
  checked by a fresh agent; 2 MB a goal, with a `Size:` line over 6 MB; a kit engine promoted only after three
  finished tools share the code; at most about 10 Codex tools built and not yet reviewed; public copy names no
  companies). Why: for rule 13, older tools work today and the gain from shared code is efficiency, not capability;
  the others record no reason. (BASELINE.md, rules 11 to 15)
- 2026-11-05, Cory: BASELINE rules 16 to 18 adopted (the first tap may cut the welcome; Curiosities finish on Cory's
  desk review, with plate wording "Instruments" to "Curiosities" and areas to lift fixed after it; the Curiosities
  entrance is built after every planned Curiosity is fully built). Why: for rule 16, acting at once beats listening;
  the others record no reason. (BASELINE.md, rules 16 to 18)
- 2026-11-06, Cory: Curiosity voices go on the Forge as each passes its exit check, at the end of the running Forge
  queue. Why: "recording them all together was a wish, not a hard rule." (BASELINE.md, rule 18)
- 2026-11-06, Cory: Curiosities may keep a little game essence (rule 19): a light game touch is fine, a goal ladder,
  grade, forced finish or game-over is not. Why: a Curiosity must stay purely fun and exploratory, and a light touch
  can add to that; lenses flag a game element only when it narrows play or turns exploring into scoring.
  (BASELINE.md, rule 19)
- 2026-11-11, Cory: the section plan, not BASELINE rule 22, decides how many tools a unit gets; rule 22's line "in
  math, ELA and science, the major work of a grade gets two or three tools or full modes (see why, do it, use it);
  the trade is fewer tools on supporting topics for now" is dropped, and a major unit may run on print with no key
  tool (grade 4 math unit 3 does). Why: tools are the end piece of instruction and are planned from what the unit
  needs (rule 23; see "2026-11-11: the layers, and what a tool is for"). (BASELINE.md, rule 22)
- 2026-11-11, lead: a plan's lighter tool mark is "light" ("light tool"), renamed from "practice". Why: so the plan
  mark is not confused with the tool role `practice` (rule 21) or read as the job "practise with feedback".
  (BASELINE.md, rule 23; UNIT-PLAN.md, rule 9)
- 2026-11-11, lead: the readiness check, the end-of-unit assessment, the error letters, "where it sits", the family
  note and the sources belong to the unit plan, not the section plans. Why: split across section plans they could
  not be balanced or read whole, and the grade 4 math pilot had cut two unit assessment items to fit a page.
  (UNIT-PLAN.md, "What the expert read changed" 1)
- 2026-11-11, lead: unit plan rules 4 to 7 and the marking step of field 7 were added after the expert's cold read
  of the three trial plans. Why: in all three trial plans a check item repeated something already taught; items
  shared out "by share of days" left the pilot's assessment without perimeter with multi-digit sides; readiness
  items for later sections had no reteach slot; "many" was undefined; and the respond half followed a thirty-minute
  check with no time to mark it. (UNIT-PLAN.md, "What the expert read changed" 2 to 6)
- 2026-11-11, lead: every unit plan rule and field is marked "shared" or "math fills". Why: rules and fields that
  were math in disguise (kinds of day, tie and withdrawal, the exit question, the fluency target) needed shared
  wording before other subjects used them. (UNIT-PLAN.md, "What the expert read changed" 7)
- 2026-11-11, Cory: the word caps were raised to 1,250 for a unit plan and a section plan and set at 1,800 for a
  one-section merged document, replacing the 1,000 and 800 of the same morning. Why: the unit 3 and unit 10 files
  of grade 4 math ran over; Cory: "the other files should get their cap raised again to 1250 words" and "1,800
  words is fine". (UNIT-PLAN.md, "Decided, Cory, 2026-11-11, evening" and "Length")
- 2026-11-11, Cory: the curriculum expert settles item-level choices inside the standards' limits (number sizes,
  which pairs, day swaps inside a unit) and lists them under "Settled by the expert"; the caller copies them into
  docs/reviews/DIGEST.md weekly for Cory to reverse if he wants. Why: to cut the number of small questions Cory is
  asked. (EXPERT.md, "What it settles, and what goes to Cory")
- 2026-11-12, Cory: the teacher reader looked briefly at unit 11 and found no hard issues on the
  surface; Cory judged that enough to build on and lifted the planning freeze, with a full teacher read still owed.
  Why: the brief read showed no hard issues, so the freeze set by the strategic review no longer needed to hold
  (later replaced by the 2026-11-13 build order, where the expert agent reads in the teacher's place). (HANDOFF,
  "Old next action", renames entry)
- 2026-11-12, lead: the 900-word cap on teacher prose was kept after day 90. Why: day 90's first draft ran 1,074
  words and was cut to 880 without losing a part; the two worked examples take about 200. (LESSON-DAY.md, "What day
  90 showed" 2)
- 2026-11-12, lead: a tool's own notes and exit items are rows in items.csv, like every other question. Why: day
  90's five family notes lived only in the tool's spec, so the no-reuse gate could not see them. (LESSON-DAY.md,
  "What day 90 showed" 4)
- 2026-11-12, lead: day 90's Plot notes table on the student page shows only the family and the numbers given; the
  full note stays in the tool and the key. Why: writing boxes for the fixes and "On your own" had pushed the page to
  four sides, and the family and numbers are all a student needs to solve it. (LESSON-DAY.md, "What day 90 showed"
  8)
- 2026-11-12, lead: lesson-day draft 2 made the expert's seven "before the yes" changes, among them pictures on the
  display, the tool's exit in data, the leans_on header with "not ready", questions counted in the student reading
  cap, and a new exit answer for day 90. Why: the cold read found the display carried no pictures, the tool's exit
  was outside the data (one item tested nothing on the day's goal), a day could look ready while leaning on missing
  pieces, the student count left out the questions (98 words became 247), and the exit's answer was 9, the same as
  the worked example's. (LESSON-DAY.md, header and "What day 90 showed" 7)
- 2026-11-13, Cory: every layer (progressions, frames, scopes and sequences) is written blind, then reconciled with
  the earlier Curio Class work: writers may not open earlier planning for the subject, a separate reconcile step
  compares the blind result with that work and settles each difference by a named source with the pull measured, and
  a read is done without the earlier course pages and reviews. Cory: "write blind, then reconcile". The reconcile
  settles and logs every difference itself and sends Cory only a difference that changes which grade or course
  teaches a standard, or what a grade teaches, when no source settles it, or a pull measure that shows the old work
  steering. Cory: "let the process do the work and save only the big stuff that really needs my attention for the
  desk". Why: so the layer is decided by the standards and the evidence, not by what happened to be written first or
  what days were already built on; good earlier work comes back in on evidence; Cory's attention is kept for the
  questions that need it. (PRODUCTION-PATH.md step 1; progression-write, progression-reconcile, frame-reconcile and
  sequence-reconcile briefs, intros; EXPERT.md, "Before it judges anything", step 3)
- 2026-11-13, Cory: BASELINE rule 25 ("prove at the bottom before planning wider") is replaced by the top-down build
  order. Why, in Cory's reasoning in chat: well-made units in a sound progression leave fewer problems below, and
  fixing back up the chain is a cost that cannot be avoided anyway. (PRODUCTION-PATH.md draft 5, section 1, item 1)
- 2026-11-13, Cory: all pre-work is finished before step 1 starts; in Cory's words it "should be a solved issue
  before the plan gets started". Why: the plan should not start on an unsettled standard, base-text question or
  reviewer. (PRODUCTION-PATH.md draft 5, section 3, Pre-work)
- 2026-11-13, lead: social studies goes first and math last. Why: social studies had nothing planned, so the process
  is learned without bending old work into it; math holds the most old work (grade 4 scope, unit plans, 48 written
  days) and gets every lesson learned before converting it. (PRODUCTION-PATH.md draft 5, section 1, item 3)
- 2026-11-13, lead: the pilots are retired; a new course instead runs a probe (a few days written from finished unit
  plans and read the full way) and every subject runs a guard before full writing (docs/pipeline/PROBE-GUARD.md).
  Why: Cory's build order of 2026-11-13 put the probe and the guard in the pilots' place. (docs/pipeline/README.md,
  "Beyond math")
- 2026-11-13, lead: the probe and guard measures (P4) are set before any plan is written, as the lead's addition
  agreed in chat as part of the probe. Why: "on" and "off" must be defined beforehand so the result cannot be read to
  fit. (PRODUCTION-PATH.md draft 5, section 3, P4)
- 2026-11-13, lead: the unit 4 test (days 25 to 28 on IM against unit 2 days 7 to 9) is read as "at least as
  clean", not "cleaner", and base texts stay for quality where a subject has one. Why: residual problems were 12
  against 13 with none in source-adapted parts and the writer only 3.6% over unit 2, but the fix passes ran under
  different briefs and the units differ; two experts named something the source offered that the day did not carry,
  so the gain is real but not automatic. (PRODUCTION-PATH.md draft 5, sections 1 and 2)
- 2026-11-13, lead: planning well is expected to prevent up to about 9 of unit 4's 26 expert-only problems (the
  cross-day and stale-plan kinds), not the 11 in the day itself, and the probe and guard measure whether that holds.
  Why: the reclassified table found 7 cross-day, 2 stale-plan, 6 builder and 11 day-level problems, and the
  plan-time read of unit 4 caught 11 cross-day problems, 9 in the 10 planned days, before writing.
  (PRODUCTION-PATH.md draft 5, sections 1 and 2)
- 2026-11-13, Cory: credits stay light: a day adapted from a base text carries one short credit, once in the foot and
  once under Credit, and the source's name appears nowhere else. Why: light licence rigor with few tokens spent on
  it, and minimal and clean on the live site. (LESSON-DAY.md, rule 4; sensitivity-read.md, "1. Study first")
- 2026-11-13, Cory: stale notes are to be expected often and caught well: a note that waits on other work starts
  `Pending(...)`, scripts/stale.py fails a marker whose work has landed, read briefs check for stale notes the script
  cannot see, and write and fix briefs resolve the markers their work lands. Why: Cory, "expect them often, be good
  at catching them". (HANDOFF, 2026-11-13 block, "Stale notes")
- 2026-11-13, lead: the expert reads an exit, item or practice set that could pass or fail as a busy writer and a
  student would, not at its best, and reports the fault if the likely reading fails. Why: in calibration run 1 both
  readers passed real faults on the benefit of the doubt. (EXPERT.md, "Rules it keeps")
- 2026-11-14, Cory: the ELA, science and math course frames (all 37) go ahead as planned: "plan is good, please do
  it". Why: the plan to write them blind with the 15 social studies lessons in frame-write.md was accepted as shown.
  (HANDOFF, 2026-11-14 block, course frames)
- 2026-11-14, lead: frame-write.md carries a numbered lessons list (1 to 16), and scripts/frame.py gates lessons 1,
  2, 3, 4, 12 and 14 with the frame's section and id checks. Why: the expert and Codex reads of the 15 social studies
  frames found the same faults course after course (docs/reviews/frame-*-fixes-2026-11-13.md); the gating came with
  the baseline 1 structure fixes. (frame-write.md, Lessons section)
- 2026-11-14, Cory: the pause is lifted for social studies, and all 15 of its scopes and sequences run together,
  then review, unit plans, units review and the probe, to baseline 2: "Social studies is overall our test bed. Let's
  go ahead and do the whole scope and sequence section together and follow the chart on the dashboard". Why: social
  studies is the test bed subject, so its whole scope step is run at once, following the Dashboard's plan flow.
  (HANDOFF, 2026-11-14 block, "Pause lifted for social studies")
- 2026-11-14, Cory: scopes are unpaused for science, ELA and math; Codex writes all 37 remaining scopes and
  sequences in one unattended run (scripts/codex_scopes.py: write blind, gate, a scope reconcile for math grade 4,
  ELA grade 6 and science grade 4, then a Codex first read), while units keep the order subject by subject with math
  last. Why: the math pause was about older work, which writing blind and then reconciling already handles.
  (HANDOFF, 2026-11-14 block, "Scopes unpaused"; PRODUCTION-PATH.md draft 5, step 5)
- 2026-11-14, lead: step 3 gets its own brief, file and day kinds (sequence-write.md: scope-and-sequence.md,
  days.csv, the five kinds). Why: baseline 1 structure finding 2 found step 3 had no brief, no file and no day kinds,
  and step 4's brief and template were grade 4 math only. (sequence-write.md, opening paragraph)
- 2026-11-14, lead: Cory's call on a scope and sequence is at the baseline, not a yes per course, as run for social
  studies. This supersedes the 2026-11-11 rule that the grade 4 science and grade 6 ELA pilot drafts wait for Cory's
  final yes: Cory retired those pilots and their open questions with the build order on 2026-11-13, and the new
  science-grade-4 and english-language-arts-grade-6 scopes replace the drafts. Why: the expert and Codex reads plus
  one fix pass carry each course, and Cory decides go or no-go at the baseline. (PRODUCTION-PATH.md draft 5, step 3)
- 2026-11-14, lead: count readiness and retrieval by grade number, and this wins over a frame's wording: a row last
  used in grade g gets retrieval in grade g+1 and a readiness check in grade g+2 or later; a row counts as used only
  where a day teaches or assesses it. Why: nine science reads found three readings of "idle two or more grades".
  (sequence-write.md rule 2, "Count by grade number")
- 2026-11-14, lead: the expert reads of the first social studies unit plans settled standing rules for every Codex
  unit plan (two-part kindergarten to grade 2 exits with a rotating spoken group, observation only after teaching,
  official-source checks of holiday, symbol, civic and current-event facts, evidence spread across days, varied Native
  nations, a sensitivity study list naming every frame source, assessments counted against real minutes, exit
  tickets of one question, UTF-8 with LF, days.csv day numbers, no pipeline notes, measured population figures,
  general form first, no campaign sources, exact citations, dated background lines for 2025 and 2026 events, bounded
  reteach stations, withheld sources kept off teaching days, no identity labels without a source), and the six that
  fit every subject (UTF-8 with LF, exit tickets, assessment minutes, days.csv day numbers, no pipeline notes, dated
  background lines) were copied into the math, science and ELA Codex briefs. Why: the reads found these faults in the
  social studies plans and the same faults would recur in every subject. (plan-codex.md, "Settled by the expert
  reads"; plan-codex-math.md, plan-codex-science.md, plan-codex-ela.md, "Settled by the social studies plan reads")
- 2026-11-14, lead, superseding the last sentence of item 1 and the "day 1 of every unit stays clean" part of item 2
  in "2026-11-14: readiness check timing, every course" above: where unit 1 has readiness rows, its readiness check
  (the start-of-year check) takes the last ten minutes of course day 1, after the hook and the compelling question;
  days.csv marks day 1 `assess` = `readiness` (sequence.py accepts it) and the reteach sits in day 2 or 3 inside
  existing time; where unit 1 has none, the plan says "Start-of-year check: none needed; retrieval only". Day 1 of
  every other unit stays clean. Why: unit 1 has no previous unit or respond day, and no sitting comes before day 1,
  so the end of day 1 is the earliest point that still leaves day 1 its hook. (sequence-write.md rule 2, "When";
  sequence-read.md; GLOSSARY.md, readiness check; UNIT-PLAN.md, field 4; plan-codex briefs, "Settled")
- 2026-11-15, lead: one hop counts as use: a day that teaches a row whose progression `assumes` names an earlier row
  uses that earlier row too; a retrieval or readiness day counts this way only where its kind is Understanding or
  Application; the skeleton and the scope gate count it this way. Why: such a day builds directly on the earlier row.
  (sequence-write.md rule 2, "Count by grade number")
- 2026-11-15, lead: the rows a readiness check samples for the next unit are named by id in that day's note, never in
  its `skills` column. Why: the unit skeleton reads an earlier-grade id in `skills` as a row of the day's own unit.
  (sequence-write.md rule 2)
- 2026-11-15, lead: collect once: evidence gathered child by child is taken once per assessment window; a check or
  end day within ten days reuses that record, and a course-level check never repeats a task form given in the last
  two weeks. Why: the same fault was found in all six ELA K to 5 courses. (sequence-write.md rule 2, "Collect once")
- 2026-11-15, lead: every goal, note and source-map cell is written fresh in Curio Class words, never copying or
  lightly editing a base text's lesson purpose, goal, title sentence or teacher note, even where the licence allows
  it. Why: math grade 1 copied 140 base lesson purposes. (sequence-write.md rule 2, "Our words")
- 2026-11-15, lead: a lean on a math row in another subject opens with retrieval by default; it gets a readiness
  check only where a performance expectation rests on it and no math course uses the row after its grade, and
  same-year order decides which subject retrieves and which checks. Why: students take math every year.
  (sequence-write.md rule 2, "Math leans in other subjects")
- 2026-11-15, lead: one source-map.csv layout in every subject (`source,title,goals,standards,unit,days,decision,
  why,order_conflict,harms_learning`, then `url`), gated by sequence.py. Why: the scope reads found a different
  layout in each map. (sequence-write.md rule 8)
- 2026-11-15, lead: every scope and sequence has a "Shorter path" section whose fold-in days each name the minutes
  they save, with the total stated against the frame's day count, one rule for every subject. Why: FOUNDATION
  section 5 and adoption bar C2 ask for a shorter-period path. (sequence-write.md rule 10)
- 2026-11-15, lead: every elective and later subject passes the four-point "Before a new subject's scopes" checklist
  (gated layouts, one pilot course then a frozen brief, rule 2 count in the scope gate, unit skeleton on the pilot
  first) before Codex writes its first scope. Why: in the science, ELA and math round the skeleton run found 21
  source maps in 21 layouts and readiness gaps the reads had missed. (PRODUCTION-PATH.md, After the core subjects)
- Open, found by the flattening: "2026-11-12: course level names" item 2 says 18 sub-ready days a year in grade 4
  math, while GLOSSARY.md says one per unit (9 a year in grade 4 math). The rule (one per unit) is the same; the count
  is checked when the grade 4 math units are written (later.csv L42).

## 2026-11-15: science, ELA and math units move forward together (Cory, in chat)

Cory: "the plan is to have all the units for all three subjects move forward together. now that we have
reconciliation tactics, math doesn't need to wait." After social studies' probe and baseline 2, step 5 runs the unit
cycle for science, ELA and math at the same time; math's unit plans are written blind and then reconciled with grade
4's old work (later.csv L13). This replaces "math last" for units (PRODUCTION-PATH section 1 item 3 and step 5, the
2026-11-13 lead line above); the scopes already ran together (2026-11-14). Why: the math pause was about older work,
which writing blind and then reconciling handles. Applied: PRODUCTION-PATH.md, HANDOFF.md, later.csv L13 and L25.

Same message: "split out the other items so we dont lose them and go ahead and take care of any that can be done
now." The non-math items in L13 became L43 to L48; the overlap tags fix and the PECAT address check were done the
same day.

## 2026-11-15: the four untracked files (Cory, in chat: "go with all your recommendations")

The US Curriculum Design Blueprint moved to S:\CurioClass-sources\us-curriculum-design-blueprint.pdf (ADOPTION-BAR.md
points there); docs/Curio-Class-Plan.pdf and docs/agents/audit/wordwall-movement-cards.jpg moved to
S:\CurioClass-archive\untracked-docs-2026-11-15; docs/Return/ stays as Cory's private folder and is now git-ignored
whole. AGENTS.md's never-touch list updated to match. Why: the repository is public, the Blueprint is a reference
source, the plan PDF is replaced by VISION, ROADMAP and PRODUCTION-PATH, the image was a one-time art check, and
docs/Return/ holds private drafts (Sara's language-partner draft is marked not public).

## 2026-11-15: ELA questions live in items.csv (lead, later.csv L47; Cory: "do L47")

The question set of card q-ela-piece-2 is stored as rows of each course's shared items.csv, not a separate
questions.csv, with three ELA columns: text_id, text_ref and needs_text. plan.py check gates them, including the
80 percent text-dependent rule of plan-codex-ela.md. Why: one file means every existing item gate (keys, no reuse,
exits, assessment minutes, the day pages) works for ELA without a second set of checks, and the 80 percent rule
becomes a count instead of a reader's estimate. Applied: UNIT-PLAN.md, data/plans/README.md, APPROACH-ELA.md,
plan-data.md, scripts/plan.py.

## 2026-11-15: the blind rule names courses/math-4/, not all of courses/ (lead; Cory: "go with your judgement on the rule change")

The blind lists in plan-codex-read.md and scripts/codex_scopes.py named all of courses/, which would bar a writer
from the social studies day folders the probe creates. They now name courses/math-4/, the only old written days;
progression-write.md bars a subject's own written days. Why: the rule exists so old work cannot steer the new
layers, and the only old days are grade 4 math's; new days written from the new unit plans are the work itself.
Applied: HANDOFF.md, plan-codex-read.md, codex_scopes.py, progression-write.md.

## 2026-11-15: SEL and library "smaller", and the informed action evidence (Cory: "L43 and L44 can go with your recommendation")

L43: a smaller SEL or library course has fewer minutes a week (one or two sessions, the frame says which), never
fewer units, so every standard is still taught, spaced and checked. L44: once a year stays the default; a second
informed action only where one action cannot teach and check all of the course's C3 informed action indicators, a
third only in civics, never to fill time, and every action keeps a classroom-only version. Why: quality and fairness
first; cutting units would cut standards, and a school with less staff still gets the whole course. Applied:
ADOPTION-BAR-SUBJECTS.md (pass rule, criterion 8, choices 4 and 6); social studies baseline 2 applies L44.

## 2026-11-15: day gates and rules from the social studies probe fix (fixer, US History I days 78 to 82)

Edited in place: LESSON-DAY.md (credit `ours` exactly; error and source letters in words; placeholders fail; a repair never cuts the next day's worked example; hand-backs follow handbacks.csv; revision-note box; no typed Name line), UNIT-PLAN.md rule 6 (social studies repair), DAY-WRITER.md (fixed facts, check 16), CHEAP-READ.md (check 7), data/plans/README.md (`defect --status`). Gates: scripts/lesson.py (placeholder, bare letter, typed Name line, hand-backs and Tomorrow letters read handbacks.csv, error letters to K, grade 9 to 12 source sheets at 11 point), scripts/plan.py (`defect --status`), scripts/day_skeleton.py (credit and Word Wall lines). Why: the expert and cheap reads of days 78 to 82 (docs/reviews/*-2026-11-15.md) traced these to the template.

## 2026-11-15: after the social studies probe (Cory, and the lead's rules)

Cory, in chat: use free sources instead of buying the Quarles, Fields-Black and Green books (park service pages and
the primary texts; a paraphrase we cannot check is cut). Cory: fix the social studies units first, with Codex. Lead,
from the probe (docs/reviews/probe-social-studies-2026-11-15.md): one misconception per register letter (UNIT-PLAN
field 6, all four plan-codex briefs, and a unitplan.py gate); a part scored from earlier work only after written
feedback and a chance to revise, never from the day a topic is first taught (UNIT-PLAN field 5 and the briefs; this
replaces "a part made earlier on a product day comes off the sitting" as a scoring rule, the minutes rule stands);
day exits answered from material not just worked that day. Why: the probe read Off (plan share 60%, units changed
88%), and science, ELA and math units should start with the rules. Applied: docs/pipeline/briefs/unit-correct.md,
the Codex correction pass per social studies course.

## 2026-11-15: the probe's last two questions, and the source rule (Cory: "Yes to both questions")

Cory: run the Native nations sensitivity read for day 79 and error K now, the same way as the u05-2 read; day 79's
map task waits for our own map in the art step (later.csv). Cory approved the order: commit the social studies
corrections, fix US History I unit 5 and the probe days, add the source rule, probe a second section, then science,
ELA and math units together. Lead: sources are verified or none (UNIT-PLAN field 10, the four plan-codex briefs,
plan-data.md step 3; lesson.py already fails a placeholder). Why: the probe's placeholder source sheets changed
facts once checked, and free sources were settled earlier today.

## 2026-11-15: the US-Dakota War and Sand Creek are taught in unit 6.2 (Cory: "Go with unit 6.2")

US History I unit 5 keeps one teacher-background line on day 79 naming both; unit 6.2's day 103 now teaches the
Plains wars from the US-Dakota War (1862) and the Sand Creek Massacre (1864) to Wounded Knee (1890). Why: they sit
beside the treaties and removals of unit 6.2, and unit 5's days are full (Native nations sensitivity read, finding
for Cory). Applied: data/plans/us-history-i/days.csv day 103, s06.md day list, scope-and-sequence.md unit 6 topics.

## 2026-11-15: paid-only texts are described from a free secondary source (Cory: "Stay with free sources")

Cory: stay with free sources; where a text exists only in paid editions, keep it if the information can still be
verified, perhaps through a secondary source. Rule: such a text (a people's own chronicle, epic or inscription) may
be named and described, never quoted, when a free secondary source we have read says what it holds; the day credits
that source and its link goes in sources.csv. Why: the World History I 3.4 sensitivity read found every source on
the sheets is an outsider's, and no free, checkable English text by the peoples themselves. Applied: UNIT-PLAN field
10, plan-data.md step 3; the probe 2 fix pass names the griots, the Tarikh al-Sudan, the Kilwa Chronicle, Ezana's
inscriptions and the Secret History this way.

## 2026-11-16: the later subjects' standards questions (Desk cards q-later-arts-health-pe, q-later-cs-career-library, q-later-sel-eld)

Cory answered all 17 items; the lead's pick stood except where noted. Arts: high school music is composition and
theory, and the way forward for an instrument-centered subject is researched (docs/reviews/arts-hs-music-and-levels-2026-11-16.md);
high school levels follow what a student has done, with an optional fourth year, on the best evidence found (same
review); pacing as picked (K to 8 arts 64 sessions with a 32-session path, high school arts 160 days, high school
health one semester, elementary PE 2 to 3 a week). Health: "no outside readers available. use a self built expert
agent", so a health expert agent's dated read meets criterion 7 and there is no paid read (later.csv L45 done).
Computer science is one course per grade K to 12, and library one per grade K to 5 then one each for middle and high
school (changed from the pick; 120 courses, 118 active). Career education: 2024 national career development
guidelines, own goals as fallback; one-year courses. The UK computing curriculum is a partial base for CS K to 8,
checked unit by unit and "rephrased for an American audience when needed"; the library 6 to 12 partial bases are in.
SEL and ELD as picked; Spanish accessibility across the site is parked for later (ROADMAP item 14, later.csv L60);
Cory requests the WIDA rubric form himself. Why: Cory's answers. Applied: scripts/course_status.py (PER_GRADE),
ADOPTION-BAR-SUBJECTS.md (health criterion 7, SEL part 9, course count), BASELINE rule 24, HANDOFF, ROADMAP, and the
subject STANDARD and APPROACH drafts.

## 2026-11-16: the later subjects' follow-ups (Desk card q-later-followups-1, all as picked)

Computer science meets one session a week in K to 5 (a specials rotation) and two to three a week in 6 to 12 (a
real elective). Library 6 to 8 and 9 to 12 each spread across their grades, about one session every two weeks,
taught alongside other classes. High school music is a full composition and theory course with an ensemble companion
page, not a stub. Why: Cory took the picks. Applied: the computer science, library and arts STANDARD and APPROACH
drafts, and the owed table in ADOPTION-BAR-SUBJECTS.md.

## 2026-11-16: Hamburger Paragraph bear line approved (later.csv L53)

Cory approved the student wording "Burp! All gone. Thank you, chef! Press Build another to make a new burger." for the bear meal moment. Why: Cory's yes in chat. Applied: tools/hamburger-paragraph/spec.md already carries the line; no change needed.

## 2026-11-16: lessons from below the frame go into every frame

Frames for every later subject carry the unit-level lessons of the core courses (day kinds, readiness evidence, scored evidence placed, checks that claim samples, minutes inside the period, named safety guides, sourced facts, depth and devices, tools, texts and costs per unit, side standards, textbook source maps, focus method, code labels, sensitivity by unit, the grade 12 calendar, core-only leans). Why: Cory asked that lessons learned reach the unit level and be kept for the next frames. Applied: docs/pipeline/briefs/frame-write.md lessons 17 to 32 (evidence in docs/reviews/frame-unit-lessons-2026-11-16.md); sequence-write.md points its safety words at the frame's last Units column; the six elective frames.

## 2026-11-16: section boundaries found for every unit before any section plan

Cory: find only the start and end of each section first, by a Sonnet agent per course with judgement calls passed up
to the lead, not by a script alone. Done the same day: 216 units still held as one placeholder section, 1,007
sections, gated by `scripts/section_cuts.py`. ELA scores end-of-unit parts across its closing weeks, so an end check
before later teaching is a note, not a failure. Recorded in PRODUCTION-PATH step 7.

## 2026-11-16: how section plans will be authored (planned, not built)

Cory asked whether Haiku skeletons, a Sonnet rough draft, a Codex final with lens reads and a Claude refine would
work. Settled: the skeleton stays a script; no Sonnet pre-draft. Cost comes down instead from unit-batched Codex
writing, a sliced brief, gates before reads, per-unit reads with patch-only fixes, a stable prompt prefix, and
Claude reading on flags, a sample and a per-unit cohesion pass. Piloted on the first social studies unit before it
becomes standard. Cory picks this up next session; nothing is built yet. Written into PRODUCTION-PATH step 7.

## 2026-11-17: word caps raised to 1,600 and 2,300

Cory: a cap that keeps causing rejections is too tight, so raise it unless there is a valid reason not to. In the
Claude second lens pass 489 of 708 rejected findings cited the cap. A section plan and a unit plan go from 1,250 to
1,600 words, a one-section merged document from 1,800 to 2,300, counted as before. The cap still marks a contract,
not the lesson: edition and rights detail belongs in ela-texts.csv and source-map.csv, not in field 10. Applied:
UNIT-PLAN.md "Length", scripts/unitplan.py, ROADMAP. Science 8 s06 (1,290 words) now passes. The findings rejected
for the cap are picked up in the lead sweep.

## 2026-11-17: six calls from the lens pass (Desk card q-lens-pass-1)

Cory answered six calls; applied the same day (report: docs/reviews/desk-answers-lens-pass-2026-11-17.md).
US History I unit 8: students choose one listed women's organization; the 1869 National Woman Suffrage Association
is the teacher's worked example. Social studies grade 3 unit 2: the Menominee Indian Tribe of Wisconsin stays on day
43 for the constitution comparison only; the 24-month news check runs before days are written. Science grade 1 unit
1: stars present but hidden by day stays, weighted lightly (never costs a core point), sourced to a NASA page. ELA
grade 11: Occom's 1768 Narrative (first printed 1982) gives way on day 109 to two excerpts of his Moses Paul sermon,
1788 printing, bounds checked on the scan; the day 14 cold story is Poe's The Oval Portrait, with Chopin kept for
day 139; Jacobs chapter I is kept for day 93 (no better period text found) and the scope and sequence now agrees; the
frame's slur note covers Narrative chapters 4, 6, 9 and 10.

## 2026-11-17: the six core elective frames (Desk card q-electives-frames-1, ten calls)

Cory answered the frames' For the lead questions for Precalculus, Statistics, Calculus, Earth and Space Science,
Environmental Science and Psychology. Precalculus then Calculus on the accelerated path (L15), Precalculus the stated
prerequisite, straight from Algebra II a named alternative with a bridge of about 20 lessons. L49 done: an owned-outcome
account for focus 1a to 1c and one 15 percent cap of unit minutes for review and readiness, in RUBRIC-MATH-HS.md.
Earth and Space Science typical grade 12, open to grades 10 to 12 after (or alongside) Biology, Chemistry and Physics
(judgement left to the lead, so advanced students can reach it). Base texts loaded into the source store. Environmental
Science unit 5 keeps the Navajo Nation case on released material only, no contact, a fresh sensitivity read first (L68).
Cost ceilings for a class of 30: about $400 Precalculus and Calculus, $450 Statistics, $1,000 each science with shared
kit, a cheaper route for any unit over $150. Same-grade seams stay in prose; the gate change is L67. The widened
science outcomes stay. Calculus extensions stay extensions, first cut on the accelerated route. Psychology unit 15 is
required. Statistics reads take a data-teaching lens (docs/agents/lenses/statistics.md, GAISE in our own words).
Record: docs/reviews/desk-answers-electives-frames-2026-11-17.md.

## 2026-11-17: day kinds, the Fluency mislabel fixed where calendars are made (later.csv L64)

Cory (2026-11-16, "do not forget") asked that the Fluency mislabel the unit lenses kept finding be fixed at the
source, not one day at a time; the lead set the rule. A Fluency day only practises what earlier days taught; first
teaching of anything new is Understanding; drafting, revising or editing a piece of writing is Application; where a
day does both, first teaching wins. One home: docs/GLOSSARY.md, row "teaching day"; sequence-write.md and frame-write.md
lesson 17 point to it, and scripts/sequence.py fails a Fluency goal that drafts, edits, introduces or teaches (notes for
the rest). Where a unit plan had already moved the first teaching to an earlier day, the day stays Fluency.
Record: docs/reviews/fluency-sweep-2026-11-17.md.

## 2026-11-17: The Front Office and Show Your Work (live as a draft)

Cory asked for the Desk dashboard reimagined as a public page that lets anyone from a state department of education
down to a teacher see the whole curriculum, from progressions to days, plus a methodology page. Names chosen: "The
Front Office" (/front-office/) and "Show Your Work" (/front-office/show-your-work/). The methodology does not say who
did the work: no mention of AI, and nothing that says it was human made. Review reports are cleaned before posting,
and the base texts are cited there properly. The print-and-offline rule bends for these pages, since they are for
administration and background policy. The page count stays flat: six files, with every layer opening in a reader
drawer. Live 2026-11-17 as an unlinked noindex draft; Cory: "the site looks great". More buttons and functionality
come in later drafts (later.csv L70). Rules: docs/SITE-DESIGN.md, section "The Front Office".

## 2026-11-18: Kindergarten probe (q-probe-ss-3)

Cory took both picks. (1) docs/courses/social-studies-kindergarten/u01-1.md is signed off as the example section plan
the next writers copy; comments on it become a fix before more section plans are written. (2) The probe read Off, so
the early grades get K to 2 rules (a rotating six with a record column, minutes counted as whole-class turns, one
actor per story scene, spoken stems), then a correction pass over the 19 kindergarten to grade 2 social studies units,
then a fourth probe, before more early-grade days (later.csv L74). Baseline 2 goes ahead with
docs/reviews/probe-social-studies-3-2026-11-18.md as social studies' probe result.

## 2026-11-18: Science and math probe, the shortest path to ready skeletons (q-probe-sci-math-1)

Cory took the pick in chat: work to ready skeletons by the shortest path. The fourth probe (science grade 5 and Algebra
II, docs/reviews/probe-science-math-2026-11-18.md) showed the skeletons run unchanged in three subjects and bands, while
the plans they run on carry the same running faults in every probe. In order: one gate and skeleton session (later.csv
L75), rules and per-band DEFAULTS with small unit edits and the K to 2 pass (L76 with L74), then one confirm probe with
an ELA section and a middle-school section (L78). Scale when plan share is 35% or under.

## 2026-11-18: The confirm probe and the grade ladder (q-probe-confirm-1, q-dirty-fill-1)

Cory set aside the choice between one more probe and a first wave and asked instead for a dirty fill from the
beginning to the end of each course, then two full refines. Cory then refined the order: one subject at a time, from
kindergarten day 1 to the end of each grade, then the next grade up, because continuity is the main issue and
formatting is fixed in review. Cory took option (a) of docs/reviews/assessment-dirty-fill-2026-11-18.md: science,
with a subject ledger (scripts/ledger.py) carried up the grades, and refine 1 trailing one grade behind the fill.

The test is science kindergarten to grade 3, initial dirty pass only:
- the ledger first;
- section plans for K, 1, 2 and 3 in order;
- then plan data and days for K, 1, 2 and 3 in order;
- then a read-only sample of about 10 days a grade, which finds faults and fixes none.

Because of capacity, the run pauses after each grade of section plans and each grade of days. Cory continues it by
hand. later.csv L81.

## 2026-11-19: After the science ladder test (q-ladder-science-1)

Cory, in chat, on the report docs/reviews/ladder-science-report-2026-11-19.md: fix all that can be fixed now, both
what the test found and what it showed outside its own days, then pause. So the gate and template points, the new
cheap gates and the answer-key check go into the scripts and briefs, the faults the 40-day sample found go into the
kindergarten to grade 3 days, and the work stops there for Cory's next call. Refine 1 and the climb past grade 3 wait.

## 2026-11-19: The Front Office reads every document, and is linked

Cory, in chat: link The Front Office from the site so it can be reached naturally, and make every document readable
there, nicely formatted; "the intent is for someone to be able to read from the progressions and course frames all
the way to the days." So the drawer now opens the full skill ladder, each frame, scope and sequence, unit plan,
section plan and written day, cleaned of internal words first, and the footer links the page. It stays a draft
(banner, noindex). docs/SITE-DESIGN.md, section "The Front Office"; later.csv L70.

Same day, Cory: the Front Office documents move to the R2 bucket, so they add nothing to the static-asset file count
as the curriculum grows. The page and its addresses are unchanged. docs/SITE-DESIGN.md, section "The Front Office".

## 2026-11-20: Pre-work for arts, health, PE and computer science (q-prework-arts-1, q-prework-health-pe-1, q-prework-health-pe-2, q-prework-cs-1)

Cory answered the four pre-work cards on the Desk.

Arts: write our own one-line words file for the 1,114 taught performance standards now, in the public repository
(at most 14 words of what the student does, never a re-sentence of the standards' phrasing; the standards' terms
allow paraphrase with citation). Each high school level gets an 80-day short path (a bridge unit of at most 12 days
in Level 1, a review unit of at most 6 days in Levels 2 and 3). Each course page says which units a school or family
may leave out, since each such unit stands alone. The approach page is approved with the cold read's fixes in.
docs/courses/arts/STANDARD.md sections 2, 3.2 and 5.

Health and PE: the PE course says openly that 2 to 3 sessions a week is below the recommended weekly minutes and
offers short active breaks and home activity. Correct body part names are taught in the kindergarten personal health
row, with any reference to sensitive areas kept very minimal and a fresh sensitivity read first. If the high school
health semester cannot hold its outcomes, review gives first (outcomes met in 6 to 8 become short reviews inside other
units); only then does a list come to Cory. Grade 9 health keeps its pace, with the goal rows as one weekly thread and
short units of two to four days. The 9 to 12 map cell lists what the semester really carries. Health 6 to 8 gains a
grade 7 row on riding, safety gear and dangerous places. Physical activity outcomes 3, 4 and 6 in grades 6 to 8 go
to PE. High school PE is two required years (grades 9 and 10, with the personal plan in short form in grade 10) and
two elective years that deepen it. Water safety is dry-land tasks for every school, in-water tasks only in a school's
own program with a lifeguard. Sacred or ceremonial dances and games are never used as a game or warm-up, and only
when the source says they are open to be taught. PE kindergarten tries rope and dribbling and marks growth; grades 2
and 1 own them. Left open: the health and PE approach pages' yes (asked again on a new Desk card).

Computer science: grades 11 and 12 claim a short named list of Specialty level 1 standards, with no new courses and
level 2 left out. No live generated-text tool: the teacher runs that day on one screen with a tool the school already
approves, and the standard is part met where a school has none. Society units name government bodies and courts,
never companies, with sources only in the teacher's source line. HS-DAT-IM-27 moves to grade 11 (grade 12 owns 10).
The careers row stays in computer science. The approach page is approved with the cold read's fixes in. Left open:
our own coding editor (asked again on a new Desk card).

## 2026-11-21: After-core pre-work calls (q-prework-open-1, q-prework-open-2)

Health and PE: both approach pages are approved. The kindergarten body-names row names penis, vulva, breasts and
bottom; the family note lists them first, words only, with preview and a quiet opt-out of that one part; a person
reads the row and the note before publishing (later.csv L89). Health keeps its default times; the course page names
the national figure (NHES 2007, 40 and 80 hours a year) and the gap.

Computer science: build one small coding editor of our own (blocks and text view, step-through), starting with
grades 3 to 5.

SEL: the ownership form was given a pedagogical check, as Cory asked, and used because it held with two fixes
(docs/reviews/sel-ownership-check-2026-11-21.md): 160 owned rows at each band's last grade, every year a full row,
`assumes` naming the year before, leans naming the grade row they need. SA3, SA4, SA7 and SA9 are checked on an
invented case or a private plan, never on the student's own feelings. Four band rows replace sel-k12 in the
catalogue (later.csv L90). A school may leave out a unit, with the ids named. Grade 10 unit 4 is retitled "Saying no,
setting limits". The approach page is approved.

Arts: a school may leave out a unit that studies a sacred or ceremonial tradition, one line on each course page.

Calibration: the per-subject pass line in docs/pipeline/CALIBRATION.md is approved (at least 8 of 10 planted majors
caught, at most 2 false major alarms, the top finding a planted major).

Library: library-6-8 stays one course. Each AASL id is owned once, where first checked alone. Seven ids are excluded
and left to other subjects. The own-words file is short glosses, with no permission request. No real site is named.
Default times kept. The approach page is approved.

ELD: 13 grade frames under four band courses (catalogue rows later.csv L90). Minutes kept, with the course page saying
it is the protected core. Home-language notes: Spanish first, others when a reader is found. A sensitivity read before
use on the newcomer strand, migration, war and loss texts and the family notes. The approach page is approved.

Career education: owns the 7 Career Development and Academic and Lifelong Learning goals, the SEL goals are leans; the
guidelines PDF is saved (ids follow a terms read, later.csv L91). Pathways goes broad: all 14 clusters, any sub-cluster
open through its cluster (Cory: more opportunity for kids, even if harder to keep current). Exploration owns 14
sub-clusters, and Pathways owns the other 58, so none is excluded. The personal finance and economics modules retag to
Economics (L90). The military is one honest route, no recruiter material on a student page. The approach page is
approved.

World languages (still shelved; these settle pre-work pages only): four levels plus an early-years companion
(Option D); French may be added, listed behind Spanish and ASL; each language its own progression; World-Readiness
plus our ASL parameters strand; 3 sessions of 35 minutes; a heritage path inside each Spanish level; can-do
paraphrase only, with a note Cory sends (L92); Spanish base text yes, ASL research redone; the approach page approved
as pre-work. Left open: who reads ASL pages (L93).

## 2026-11-21: Calibration of the after-core subjects (q-calibration-subjects-1)

Career run 2 passes: its top finding was a real major the lead confirmed, not a planted one. The calibration line
now reads "the top finding is a planted major, or a real major the lead confirms" (docs/pipeline/CALIBRATION.md).
The seven expert passes from run 1 stand after the brief change, since the change only adds checks. (Cory picked
the card's earlier wording, which had Codex rereading every set; Gemini 4 Neon read the latest set for all nine
subjects with the new brief and passed in each, docs/reviews/calibration-<subject>-gemini-2026-11-20.md.)

## 2026-11-21: Health catalogue split (q-fix-health-1)

Health becomes four band courses in data/courses.csv: health-k-2, health-3-5, health-6-8 and health-9-12 (one
semester, typically grade 9), as SEL and ELD were split. Module ids and worksheet unit ids are kept (later.csv L90).

## 2026-11-21: PE fix pass calls (q-fix-pe-1)

Cory took all four recommended picks. (1) PE becomes four band courses in data/courses.csv: pe-k-2, pe-3-5, pe-6-8
and pe-9-12 (grades 9 and 10 required, 11 and 12 electives), as health, SEL and ELD were split; module ids and
worksheet unit ids are kept, and the 6 to 12 peer coaching module gets a 9 to 12 twin. (2) A school or family may
swap or leave out a named PE unit or activity, and the course page then claims no standard no remaining unit teaches
(PE STANDARD.md 5). (3) PE teacher pages carry health's disclosure steps, changing follows school policy with no one
changing in front of others, and PE hazard units get a safety read (PE APPROACH.md, "Sensitive ground";
docs/FOUNDATION.md section 7). (4) Dose defaults, ours and untested: K to 2 80 x 30 minutes, 3 to 5 80 x 35, 6 to 8
96 x 45, 9 to 12 80 x 45 per year taken, short paths 60 to 64; a frame may change them with a reason (PE APPROACH.md,
"Pacing").

## 2026-11-21: Arts fix pass calls (q-fix-arts-1)

Cory took all six recommended picks. (1) The 63 high school music composition and theory ids load now, with own-words
lines and music 9 to 12 progression rows. (2) The Level 1 bridge unit teaches grade 8 techniques and words as
readiness, claims no grade 8 id, and is 6 days on the 80-day short path. (3) Leave-out follows SEL and PE: swapping a
work keeps the ids met; a left-out unit's ids are named as not claimed that year on the course page and in the
family note. (4) The five K to 12 arts rows in data/courses.csv become 20 band rows (visual-arts-k-2 to
media-arts-9-12), none core; module ids and worksheet unit ids are kept. (5) High school lessons are 45 minutes; each
course page names its national association's recommended weekly time, once read at source, and our gap. (6) No arts
task asks about a student's own diet, weight or body; every personal-tie task has an invented or public option;
sections carry health's steps for when a student tells you something (arts APPROACH.md).

## 2026-11-21: Computer science fix pass calls (q-fix-cs-1)

Cory took all four recommended picks. (1) Default doses, ours and untested: K to 2 32 sessions of 30 minutes, 3 to 5
32 of 40, 6 to 12 64 of 45; a frame may change them with a reason. (2) Leave-out follows PE and arts. (3) The text
language for grades 6 to 12 is Python, in Curio Class's own browser editor. (4) One cs-k12 catalogue row stays, its
notes corrected to the 2026 standards.

## 2026-11-21: SEL fix pass calls (q-fix-sel-1)

Cory took both recommended picks. (1) SEL keeps 64 sessions a year and the 32-session short path; related sub-skills
are grouped so every session rehearses, and the short path keeps all six units with fewer sessions each. (2) SEL
family notes name a left-out unit's ids, as arts does.

## 2026-11-21: Library fix pass calls (q-fix-library-1)

(1) Cory: ids that belong to other subjects must reach the subject they belong to and not be dropped; this is part of
cross-curricular work. Each of the seven library ids is checked at source and either kept in library or placed in the
receiving subject's pages. (2) The library row in data/courses.csv becomes eight rows (library-k, library-1 to
library-5, library-6-8, library-9-12). (3) Leave-out follows SEL, PE and arts, and K to 5 case sets stay neutral. (4)
Yes to downloading and reading the national school library standards PDF and the continuum band files.

## 2026-11-21: ELD fix pass calls (q-fix-eld-1)

Cory took all four recommended picks. (1) The 20-day newcomer strand is an on-ramp beside each grade frame; the frame
keeps its 160 days. (2) ELD follows the shared leave-out and swap rule, and a unit whose host text is about
migration, war or loss previews it in the family note with how to ask for the other text. (3) Bar item 5 (part 10)
names English learners with disabilities. (4) A planning-only own-words file for all 104 WIDA ids.

## 2026-11-21: Career education fix pass calls (q-fix-career-1)

Cory took all five recommended picks. (1) A sensitive sub-cluster unit may be left out, with a same-cluster swap and
its ids named as not claimed. (2) Flagged sections and the pay-gap unit point to health's disclosure steps. (3) The
family work question gets invented, public and trusted-adult options. (4) Guideline indicators are owned where first
taught, carried in Pathways, and adult-only ones left out with a reason. (5) Typical grades: cte-explore 8,
cte-pathways 10.

## 2026-11-21: Pre-work sources that are only files (q-fix-downloads-1)

Cory took both recommended picks. (1) Yes to downloading and reading the music composition and theory strand, the arts
associations' opportunity-to-learn files and the 2026 CSTA standards PDF, kept outside the repository, ids, figures and
structure only. (2) The arts bridge unit is at most 12 days on the full 160-day year (6 on the short path).

## 2026-11-21: Computer science calls from the standards PDF (q-fix-cs-2)

Cory took all three recommended picks. (1) The boundary statements' text is not stored; the depth stays in our own
words in each owner row's notes. (2) Our own editor gets an offline version history with branch, review and merge;
S1-SWD-PP-08 is part met until it exists. (3) Lists stay in grades 7 and 8, counted as days outside the standards
under C1's 10 percent.

## 2026-11-21: Health calls from a fresh minor read (q-fix-health-2)

Cory took both recommended picks. (1) From grade 7 a student may choose their own healthy behavior as a goal, never
about weight, calories or shape (health APPROACH.md, Supports). (2) Curio Class uses US spelling; UK spellings are fixed
in a page when it is next edited, no separate pass (AGENTS.md). The health pages were converted on 2026-11-21.

## 2026-11-21: Ledger-gated scheduling for course runs (from the social studies and ELA ladder run)

Cory chose option 3 on 2026-11-20: a day job in grade N starts only when every ledger entry it cites from a lower grade is at stage
written, never only planned. Cory accepts the slower run in return for fewer tokens, fewer rewrites and better quality. It is built at
L87, not during the run. The run's capstone pass supports it: 7 of 257 social studies claims and 29 of 302 ELA claims had drifted when
checked against what the lower grade really wrote (docs/reviews/ladder-ss-ela-report-2026-11-19.md).

## 2026-11-21: Fix the social studies and ELA sample findings now (q-ladder-ss-ela-1)

Cory took the recommended pick: fix the 95 sampled FIRM faults now, as with science, with one fresh fix agent per course,
plus the L99 must-fix items (the ELA grade 1 tale sensitivity read, the key-line pieces, the Maathai line). L87 follows.

## 2026-11-20: The course run process, course shape, dose and lanes (logged 2026-11-22 at L87)

Cory, 2026-11-20, after the ELA and social studies K to 3 run: testing is done, and every subject now follows
docs/COURSE-RUN.md (stages 1 to 7, each with make, check, fix, retool and gate; the kit frozen within a stage, or
within a grade in stages 5 and 6). Cory asked for the most sound teaching answer on course shape and dose, and for the
serial stage flow with checks, fixes and retooling at every stage.

- **Course shape:** K to 8 is one course per grade (band standards split across grades); high school electives by
  level; ELD by WIDA cluster. Earlier settled calls stand (computer science one course per grade; library 6 to 8 one
  course, 2026-11-21).
- **Dose:** plan to the national body's recommendation with a cited source. Where schools' schedules fall short, say so
  openly on the course page; with no national figure, use the common school schedule. Short, frequent sessions are
  preferred. The health and PE pages cite their national figures (APPROACH.md, Pacing).
- **Lanes:** the next run has two writing lanes side by side: math K to 3, and social studies grades 4 and 5 with World
  Geography I. Each subject's first grade runs a unit 1 probe (COURSE-RUN stage 5).
- **Math files open:** the math blind rule (courses/math-4/ and the math spines) is lifted for future course-run work;
  a math run reads the old grade 4 work and reconciles with it. Job lists made before 2026-11-20 keep their old notes.
- **Ledger gating** (2026-11-21, above) and the kit, generator and gates built at L87 serve this process.

## 2026-11-21: Infinite Hike hosted on the Recess shelf

Cory asked the maker of Infinite Hike (xmetal) on Reddit if Curio Class could feature it; the maker said yes and asked for no
citation beyond a small, unlinked "Originally written by xmetal". Recess now allows hosted games shared with written permission;
the rule and the permission record are in docs/GAMES.md (Hosted games).

## 2026-11-22: Source pages agents cannot open go to a browser check

Cory, in chat: a standing rule. A source page that refuses automated reads (a 403 or bot wall, as Britannica, the UN,
Kew, USGS, Cornell and the Smithsonian often do) is no longer cut on sight. The fact stays with its url and the status
"browser check", each job lists it, and the lead opens every such page in Claude in Chrome at the grade's close
(retool-stop step 0). No scraper or other way around a site's block (Firecrawl was weighed and passed over). Written into
AGENTS.md, docs/COURSE-RUN.md stage 5 and the kit (docs/pipeline/kit/RETOOL.md).

## 2026-11-22: SEL progression calls (q-prog-sel-1)

- **18 or over:** a student 18 or over gets the family note and makes their own leave-out or consent choice, in every
  subject, with the school's own rules still applying. One rule, in AGENTS.md.
- **g12-sm-have-a-say:** planned on an invented graduate's case; real public action stays in the government course.
- **Grade 12 RS9:** stays a school case with a written carry to work.
SEL's progression is done (data/progressions/sel.csv, 520 rows).

## 2026-11-22: Career education progression calls (q-prog-cte-1)

- **Who chooses the grade 10 clusters:** the class shares two clusters and each student adds one of their own through
  a self-guided packet, and every student narrows from a cluster to a sub-cluster to one named job studied in depth;
  the full plan and the applied project end on that job ("students at some point should be able to follow their
  interests from very broad to narrow jobs"). The lead set the short path (64 sessions) to one shared cluster plus the
  student's own, keeping the path to a named job (STANDARD section 3).
- **Environmental Protection:** not a sensitive field ("necessary for survival"), taught like any other; one rule in
  STANDARD section 6: no student is put down or graded for their own views on environment and resource questions.
  Section 5's six-item leave-out list is unchanged.
Career education's progression is done (data/progressions/cte.csv, 228 rows).

## 2026-11-22: World languages progression calls (q-prog-wl-1, q-prog-spanish-1)

- **Order:** Spanish first; the ASL progression waits on the required review of who reads ASL pages (later.csv L93,
  marked required). Cory downloaded the 2024 proficiency guidelines and cleared reading them for this work; the repo
  keeps ids and our own words only.
- **Level 3 and 4 exits:** lowered one sublevel to fit about 63 hours a level (Level 3 Intermediate Low, Level 4
  Intermediate Mid; writing one lower); the full preterite and imperfect contrast and the productive subjunctive are
  beyond Level 4 ("if this reduces lessons but keeps the rigor and quality, then reduced lessons is okay").
  Recorded in STANDARD section 5 and the l3 and l4 Communication rows.
- **Communities 5.1:** both: the course page and family note name the unmet part as not claimed, and Levels 3 and 4
  offer an optional school-arranged activity, never through the site.
- **Early-years companion:** listening and speaking at the level's target; reading and writing only as far as the
  child reads and writes in any language.
World languages' progression is done for Spanish (data/progressions/spanish.csv, 51 rows).

## 2026-11-22: Farlight and Ripple on the Recess shelf

Cory asked (through the lead session) for two of our own games made outside the repository, Farlight and a music maker
first called Resonance, to join Recess as standalone game pages. The agent's item calls: Recess gets a Brought-in games
rule (docs/GAMES.md), and the music maker drops MP3 saving rather than carry an LGPL encoder run from a string.
The music maker is named Ripple, picked in chat after Ripple Strings was turned down (Desk q-recess-ripple-1).

## 2026-11-22: PE grades 11 and 12 core flag (chat)

Cory: commit data/grade_subjects.csv as build_db.py generates it. That file is derived from courses.csv, so the
hand-set "n" for pe-9-12 grades 11 and 12 (2026-11-21) could not hold. Core describes the course; the grades 9 and 10
required, 11 and 12 elective rule lives in the pe-9-12 note in courses.csv and goes into its course frame when PE is framed. No per-grade flag
until something needs one.

## 2026-11-22: Goal map verb rule widened (L102, chat)

Cory asked for every core unit plan to reach the stage 4 bar by filling the Goal map. The lead's call while doing it:
the exit-kind check failed any goal verb on neither list (trace, defend, test), which pushed writers to swap the
goal's own verb for a listed one. Now a verb on neither list may take either kind, "sketch" and "rehearse" are produce,
and a listed two-word verb ("tell apart") is read whole; the check fails a row only when every listed verb in its cell
is of the other kind. UNIT-PLAN.md field 5 says so.

## 2026-11-22: K to 2 speech meets a write goal (chat)

Cory: K to 2 can use speech instead of writing. A spoken or dictated exit meets a goal that says write; UNIT-PLAN.md
field 5 says so. The six Goal map faults that rested only on that (ELA grade 1 days 7, 28, 116, 118; social studies
grade 2 days 27, 73) are marked rejected in defects.csv.

## 2026-11-23: Science K to 3 finish calls and sign-off (q-sci-finish-k, -g1, -g2, -g3)

Cory answered the four finish cards on the Desk and signed off all four courses once the calls are applied.
- **Kindergarten:** a one-line teacher swap for the local severe-weather hazard (Colorado stays the worked example);
  an element-level coverage table (practices and crosscutting concepts per unit) in each science scope, the same way
  for every grade; unit 5 W2 becomes one spoken reason per material; unit 2 uses the three-step scale (shown, shown
  with help, not yet seen) everywhere; day 41's spoken parts cut to one brief reason per code; days 48 and 51 stay
  full days (notes fixed); the "voluntary public accounts" line is dropped from kindergarten.
- **Grade 1:** the plant parent-and-young masters stay invented and labeled, day 12's pressing claim cut to what they
  show, scope wording aligned; real class records at the media stage. Hands-on days need a helper adult, with a
  24-child note for schools without one.
- **Grade 2:** the day 12 Mount St. Helens line keeps no number; the M2 and L2 wording stays; the day 46 table stays;
  day 45's scope becomes 38 minutes.
- **Grade 3:** fresh check-day work is scored, with revised products recorded beside it as repair evidence; one change
  per marked component; feedback is a six-tick look-for checklist with one question stamp (about 1 minute a child) and
  scored papers come back one day later, in the Return slot; Utqiagvik stays in the plain form.
- **Earth's age (grade 3 day 82), chat 2026-11-23:** "Science comes first. We are respectful to religion but facts are
  facts, no outside reader needed." Day 82 teaches the evidence plainly and adds the respectful line ("People bring
  different ideas. In science class we look at what the rocks and fossils show."). This is the rule for any science
  day that meets a belief: teach what the evidence shows, say it respectfully, no extra read needed.
- **Cargo Hold hints, chat 2026-11-24:** "Keep hints." The brought-in build keeps its hint button (the spec had said none); spec open question 3 is settled.
- **Cargo Hold build, chat 2026-11-24:** "Yes, this build." The 38-hold brought-in build is the game; the larger spec game (24 shaped hulls, Fleet, daily hold) is not planned. Spec header notes it.

## 2026-11-24: Roadmap rework calls (q-roadmap-rework-1)

Cory answered the six Roadmap cards on the Desk (written 2026-11-23, applied 2026-11-24).
- **Tools:** not at each course's finish for now. "lets come back to this when we are further into writing days, im
  not sure when but not now." Tool building stays held until Cory sets the restart.
- **Supply Closet and Reading Room:** parked until a course pulls from them.
- **Old Tools items** (the Antigravity builder trial, the two Codex single-tool tests): moved to later.csv L111.
- **After the two-lane run:** the pick (ELA grades 4 and 5, then social studies and ELA up a band) is fine, with
  more housekeeping before the next building session.
- **Launch:** the site is already live but has no marketing and so no users. Marketing starts when all curriculum is
  written and tools are beyond 75 percent complete.
- **What a finished course holds:** items 10 to 13 are in (accessibility to a named level, a versioning and errata
  rule, a course-level teacher guide with pacing options, one state alignment crosswalk); 14 stays settled (L60); 15,
  a print-volume count, is not now.

## 2026-11-24: Stage 4 unit plan calls (q-stage4-science, q-stage4-ela, q-open-calls-2026-11-24)

Cory took the recommended pick on every call.
- **Science:** kindergarten goggles are supplied by the school, the plans say so, with dated photographs as the
  fallback; kindergarten's $42 is accepted as about $40; every grade 6 unit cites NSTA with a follow-your-district line;
  grade 7 units 2 and 3 trim materials where a cheaper one gives the same evidence, and the scope totals are corrected;
  grade 1 gets one more teaching day on the reverse direction before day 33, taken from a review day.
- **ELA:** grade 1 brings back L.1.5 and L.1.6 and sentence conventions with two spaced touches in units 3 and 4;
  grade 2 replaces text 04 with a documented public-domain folktale from a named culture, with a sensitivity read;
  grade 4 keeps the 30/35/35 writing split with a short narrative piece in unit 4; grade 7's novella audio is made at
  Art and voice, and the novella keeps the real Klamath River places with an invented family and town and a
  sensitivity read; grade 9's choice book may go home; grade 11 replaces Occom's 1982-printed narrative with a
  public-domain Occom text; grade 12 keeps the 1921 film.
- **Course checks (L107):** every code a course owns is sampled on at least one course-level check day, or the scope
  names it and says why not (sequence-write.md rule 3).
- **Time Tides (L108):** credit the GPL-3.0 map data and keep it; restore the Wikipedia bios with CC BY-SA credit; use
  BCE/CE; fix the anachronisms, religion-based labels and the Qing Tibet and Xinjiang wording, with a fresh
  sensitivity read, before it is marked live.

## 2026-11-24: ELA K to 3 exits on texts (q-ela-k3-text-gate)

Cory took the recommended pick on both calls.
- **The 80 percent text check in K to 3** counts reading items only (codes RL and RI). Phonics, conventions, writing
  and talk items are judged by their own checks, because tying a decoding or writing item to the read-aloud would teach
  worse. scripts/plan.py applies it to grades K, 1, 2 and 3; grades 4 and up still count every item.
- **Grade 1 cold checks** (days 47, 48, 104, 105 and 115) get one short new passage each, written in Curio Class words
  with a sensitivity read, since a cold check on a heard text measures memory as much as reading.

## 2026-11-24: curriculum first, tools reshaped after (consolidation plan)

Cory, in chat: the curriculum is the product. The tools never give shape to the curriculum; once the curriculum is
done, the tools are reshaped to fit it. The tool-era topic catalog (modules.csv, sequence.csv, coverage.csv,
data/concepts, the shape files) is frozen as tool-side data, and no curriculum script reads it.
course_pages.py and course_status.py stop leaning on it (docs/CONSOLIDATION-PLAN.md step 4.1).

## 2026-11-25: consolidation step 4 go, and data copies out of written plans (q-skel-drift-1)

- **Draft 5** (Cory: "Let's fold it all in"): every finding of the full Fable review of step 4 taken (plan decision 9).
- **Block one go** (Cory: "Okay. I'm nervous but yes, let's begin."): 4.A to 4.G, stopping only where a count decides
  a choice. 4.A to 4.E were built and pushed.
- **Skel copies** (Desk card q-skel-drift-1, after the 4.E census: 860 of 916 written plans differ from a fresh
  render): stop storing the copies at all. Written plans keep only the judgment prose; the mechanical fields render
  from data in skeletons, the site build and a read view for writers, so each fact lives in one place. Cory asked for a
  pause point and a Fable review first: tag `pause-4e`, docs/reviews/consolidation/pause-4e-review.md, folded in as
  plan draft 6, sub-step 4.E2 (plan decision 10). Hand edits found inside the blocks get one of three outcomes
  (back-port to data, move to prose, discard) before anything is removed.
- **Skel hand edits** (Desk card q-skel-hand-1, 4.E2 step 2: 1,841 writer-typed lines in 34 groups): Cory, "consider
  use of previous work but act in the best interest of the end product." Each line is judged on merit, not by a
  blanket rule: where the writer's version is better than data, it goes into data (back-port); where data is better,
  data wins; judgment moves to prose; order confirmations and other notes with no use to a teacher are dropped.
  Claude reads the check lines and the wording changes and records each verdict in hand-list.csv.
- **Word names** (Desk card q-word-names-1, 4.I step 1, answered 2026-11-25): the feature is "word" on the site and
  in the docs ("term" stays the ledger's inside word for what a day introduces); the table is
  data/plans/vocabulary.csv (no clash with the twelve words.csv files of banned patterns); the mark is
  `[[word:<sense>]]` or `[[word:<sense>|shown]]`; a sense id is the word plus a meaning tag (cell-biology); a day in a
  course that spans bands uses the band of its own grade through data/bands.csv; the six ELA wordlist.csv files stay
  as planning reading lists, and the ledger stays the record of where each word is taught. Cory: these are opinions,
  and a better way to the end goal should be raised.
- **Word Wall import** (Desk card q-wordwall-import-1, answered 2026-11-25): Cory allowed one read-only read of
  data/closet/words and accepted the step 4 close review's reversal of plan decision 9: no Word Wall rows go into
  data/plans/vocabulary.csv. When L130 opens, a lead-run script prints overlap counts only, and if overlap is high
  writes an ignored lookup file for definition writers (docs/CONSOLIDATION-PLAN.md 4.L row 7).
- **US spelling sweep** (2026-11-25, reverses Desk q-fix-health-2's "no separate pass" for nine words): Cory, "i dont
  see why we cant run the nine word sweep now." scripts/us_spelling.py fixed labelled, licence, practise, practised,
  practises, recognise, modelled, modelling and colour across course pages, plans and plan CSVs, quote-aware;
  other UK spellings are still fixed when a page is next edited (AGENTS.md).
- **Close review fixes** (2026-11-25): Cory, "fix the first three and make a plan to fix the rest before we
  continue." Findings 1, 2 and 7 fixed (the course gate stores its own baseline on an unchanged course and fails
  with no baseline; it prints counts by rule and only new lines; AGENTS.md, the kit and HANDOFF agree); the rest is
  docs/CONSOLIDATION-PLAN.md 4.L, before step 5.
- **Step 5 items 1 and 5 now** (2026-11-25): Cory, "go ahead and do item 1 and 5 from step 5 too." Item 1:
  data/tool-stages.csv is the one home of each tool's stage (scripts/tool_stages.py); item 5: one record per tool
  past Spec, tools/<id>/tool.md (scripts/tool_record.py). Items 2 to 4 and 6 still wait for tool work.
- **Tool records flattened at once** (Desk card q-tool-record-1, answered 2026-11-25): Cory, "yes, flatten them all
  now. that should give us a more uniform baseline." This replaces the plan's "when a tool next moves": all 194 tools
  with record files were flattened in one scripted pass; the briefs that still name the old files are later L131.
- **Standing rules left the Built notes** (close review "what got worse" (d), 4.L row 8, 2026-11-25): the 412
  flow-status done rows stay (now in the data/homes.csv flow-status note).
- **The math 4 pilot stays in the gate, out of the index** (4.L row 8 (d)): now in the data/homes.csv math-4 note.
- **Prose item ids are soft uses** (4.L row 8 (d)): now in data/plans/README.md, Ids section; no gate fails on one.
- **vocabulary.py and ids.py: no new features until their first real user** (close review "what got worse" (e), 4.L
  row 8): they stay as built; vocabulary.py waits for L129 and L130, ids.py for the first real retire. Stated in each
  script's docstring.
- **Older ledger term rows: blank for not judged, seeded words yes** (Desk q-student-word-1, answered 2026-11-25):
  Cory, "Use your recommendation. And mark them." The 1,451 term rows seeded from a progression's words list read
  student_word yes, the other 12,033 older rows blank (not judged); vocabulary.py report prints the blank count as
  undecided; seed writes blank; a writer's term row without --student-word is no.
- **L133 before the dashboard** (Cory in chat, 2026-11-25: "do L133 first, then the dashboard"): a day file must have
  a written ledger row; a day that introduces nothing new gets one ledger row of kind `none`. 34 known days are
  baselined and worked off under later.csv L136.
- **The pedagogy-architecture review's changes 1 to 9 built; 10 to 14 to later** (Desk q-pedagogy-architecture-1,
  Cory 2026-11-25: "i dont think i have an opinion on item 9. do what is best for the end result. yes, start working
  them now and do them all"). Item 9, decided by the lead: English learner supports are made in the lesson
  (APPROACH principle 9, section plan field 9, the day's sentence frames), because supports written after the days
  sit beside the teaching instead of inside it, which is what ELSF and WIDA ask against; COURSE-RUN stage 7 no longer
  makes them and its cold read checks they are there. Report docs/reviews/consolidation/pedagogy-architecture-review.md;
  later.csv L137 to L141 (changes 10 to 14), L142 (the 91 baselined misses).
- **The after-core frames are written now, as band frames** (Cory in chat, 2026-11-25: "id like you to work on
  Course frames. its at 58 of 120, please see if you can get them all completed. ensure all work by you and codex is
  done to the new architecture."). This lifts, for frames only, the after-core pages' "core subjects come first:
  nothing here starts a frame" lines (SEL, ELD); their scopes, days and the ELD C11 gate still follow COURSE-RUN.
  The lead's shape, written into docs/pipeline/briefs/frame-write.md ("After-core courses"): one frame file per
  catalog course; a band course's Units table has a Year column (K, 1, 2 or Level 1 and so on), each year whole on
  its own (its units, assessments, mid-year and year-end checks), so "one frame per grade year" (SEL, ELD) is met by
  each year's part of the file; scripts/frame.py spreads a band's days over its years and reads the new `rows`
  selector parts (`file:`, `grade:`, `strand:`). Each subject runs stage 3 as the core did: a pilot frame, the expert
  and second-model reads, one fix pass, then the rest. Personal finance gets no frame: it has no progression rows,
  since Economics teaches it (settled 2026-11-14); its catalog row waits on L90.

## 2026-11-26: after-core frame fix-pass rules, recorded by the lead

None of these is a call of Cory's: each is a rule an after-core frame fix pass settled from its reads, logged here
because the reviews say a log line is owed. Cory's open questions from the same passes stay on the Desk.
- **Media arts connecting ids swapped back to their meanings** (media arts frame fix pass, 2026-11-25; expert read
  m1, docs/reviews/frame-media-arts-grades-k-to-12-2026-11-25.md): MA:Cn10 is the student's own experience and
  MA:Cn11 society, culture and history, as in the other four arts, checked at the California standards page for
  MA:Cn10 grade 3. The words-file lines, the arts.csv rows and all four media arts frames were corrected; the
  words-file header records it, and a words read now checks each id's meaning against a source page, not only its
  wording (data/standards/ncas-performance-standards-words.txt).
- **One set of card words across SEL, health and PE** (SEL K to 2 and 3 to 12 fix passes, 2026-11-25): the
  calm-down, I-statement, refusal, goal steps and talk turn cards have one wording per band, kept in SEL STANDARD
  section 7 ("Shared steps") and quoted word for word by every frame. The I-statement is "I feel ___ when ___. I need
  ___." in K to 2 ("I need" is the request; health kindergarten's words), adds "because" from grade 3, and adds the
  check-back "Does that work for you?" as a fifth part in 9 to 12. Why: a child meets one card in every course.
- **Leave-out bridge** (SEL fix passes, 2026-11-25; SEL STANDARD section 5 item 6): where a later unit uses a card a
  left-out unit made, that unit teaches the card's one-step form in its first ten minutes and claims none of the
  left-out unit's sub-skills.
- **Settled cases and partner roles in SEL** (SEL 3 to 12 fix pass, 2026-11-25): no settled court or history case
  repeats within a band (Brown v. Board left 6 to 8; it stays in 3 to 5 and returns in 9 to 12 at new depth), and
  each case carries its community's own account beside an archive page; a partner never plays an unkind, pushing or
  abusive part (the teacher or a scene card supplies the words and the partner coaches).

## 2026-11-26: Personal Finance folds into Economics with its own units (chat)

- Cory in chat 2026-11-26: Personal Finance 9 to 12 folds into Economics but still gets a unit. Economics already teaches it in two units (unit 8, earning, spending and protecting; unit 9, saving, credit and investing; docs/courses/economics/frame.md), so no new frame is written and the Personal Finance course row stays inactive. The Dashboard marks frame:personal-finance done as folded. The catalogue retag of its modules (later.csv L90 part 2) is unchanged and still waits for the retool with kept ids.

## 2026-11-26: arts scope lead calls (lead, the arts scope fix pass)

The 20 arts band scopes were fixed under these calls (full wording in the fix brief, build/scope-writes/ARTS-FIX.md).
- **A year about 10 days short** means 10 school days: about 4 sessions a year for a K to 8 course meeting twice a week
  (name at least 4 fold-in days), 10 course days for a daily 9 to 12 course.
- **Four processes:** each year of a course covers all four artistic processes; a unit claims only what its frame row
  names, and a missing process may be practiced on an existing day without claiming an id.
- **Codes a course-level check does not sample** are named with the reason where the frame's check table limits the
  sample; frame changes go to the structure pass.
- **school_day** counts across the whole band in a K to 8 course (year 1 is 1 to 160, the next 161 to 320); a 9 to 12
  course may count inside each level and says which. A filled days.csv school_day wins over frame.py's even spread, and
  the lead regenerates calendar.csv (`frame.py sync`) at commit; every unit and check must fall in the frame's weeks.
- **Task forms in arts:** a showing or performance is the discipline's own evidence and may follow a unit showing; what
  may not repeat inside two weeks is the same item on the same work.
- **A frame check cell that re-asks a unit's recent items** draws them from earlier works in another form or carries
  the unit's record, and says so.
- **Theater 9 to 12 Level 4** uses companies of about five (one for a small class): units 16 to 19 are each student's
  own work, unit 20 one short piece per company built from its members' plays, each student leading one creative role;
  folios and defenses per student, on paper.
- **Dance 6 to 8 timed blocks:** on the once-a-week path the written check runs as one or two blocks of about 12
  minutes at the close of a later rehearsal session. Accepted; the structure pass considers it for media arts 3 to 5,
  theater 6 to 8 and dance 9 to 12.
- **Kept from the fix passes:** Vivaldi's "Spring" on music K to 2 day 73; media arts 6 to 8 keeps 6 unit 4 sessions and
  its check in week 17, off week 16 (grade 6 math and PE week).

## 2026-11-26: media arts 9 to 12 Level 1 family showing stays at school (Cory, chat; Desk q-arts-scope-1)

- Cory: "School space only." The unit 5 family showing in media arts 9 to 12 Level 1 is held in the school's own space
  with the school's own adults, on the free path; the frame's Candidate (a community partner's space) is dropped.
  Unit 18 (Level 4, work for a real audience) keeps its community space where the school allows it. Why: every school
  has the space, it needs no outside agreement, and families know the way.

## 2026-11-26: after-core frame calls (Desk q-frames-arts-1, q-frames-scope-1, q-frames-sources-1, q-frames-money-1, q-calendar-rule-1)

Cory answered on the Desk; each frame's open item now states the call (docs/reviews/desk-answers-frames-2026-11-26.md).
- **Arts and PE picks:** theater 6 to 8 keeps both Japan picks (kabuki, Eiko Ishioka). Media arts recording ids: the
  paper path is the standard; a shared device is welcome but never required. Visual arts 9 to 12: Levels 1 and 2 may
  share a room, each keeping its own units and ids; linocut stays adult-blade-only until the safety read of the two
  guides. Dance: teacher-danced step cards, no filmed set for now; Level 4 has no short path; Level 4 recovery covers
  the 11 Advanced ids only. PE: Pilolo, cumbia and bhangra confirmed, and capoeira with a sensitivity read before its
  case card.
- **Scope calls:** SEL unit sizes accepted for K to 2 (11 and 8, kindergarten 12 and 8) and 3 to 12 (11 and 10, checks
  folded in), "because it keeps checks off the core check weeks". SEL 9 to 12: Curio Class claims no grading or credit.
  Health 6 to 8 stays 48 lessons a year and library 6 to 8 stays 18 sessions. Health 3 to 5 grade 4 unit 14: the family
  note and private route. Career: no row owns a first job's safety and rights; practice 5's shared-device rule stays.
  ELD newcomer strand: an added period with the ELD teacher, "because a side table splits one adult's attention".
  Computer science: the on-device sorter trainer, a K to 2 picture-block mode and a grade 4 table report view are
  queued with tool work as modes of our own editor (later.csv L148); paper paths meet the ids meanwhile. Grade 9 entry
  with no programming, the grade 12 model build and MS-ALG-PS-05 with saved outputs go as recommended.
- **Sources:** yes to all the downloads (the archived Teach Computing Curriculum 2023 as the CS K to 8 partial base, the
  NOAA Climate Data Online extract, the AASL continuum 3 to 5 band file, the library online-reasoning lessons and
  web-literacy book); each frame stays provisional until its source is loaded (later.csv L149). Arts time and safety
  sources as proposed. The queued browser checks run at grade close (the standing rule).
- **Supply ceilings approved** as proposed, per class: music $75 a year K to 8 and $40 a level 9 to 12; theater $40,
  $40, $45 a year and $150 a level 9 to 12; media arts $75, $50, $75 a year and $100 a level; visual arts $75 (K to 5),
  $100 (6 to 8), $150 a level; dance $50 a year K to 8 and $75 a level; health, PE and SEL as proposed; career pathways
  unit 6 adds about $9 a class for reusable source sheets. Every unit keeps a free path; a ceiling caps only the
  optional kit.
- **Calendar stagger rule kept** as refined in the lead calendar pass (CALENDAR.md rules 1 and 3), "because specials
  teachers run their own checks, and a student takes one arts elective at a time in 6 to 8".


## 2026-11-26: computer science scope lead calls

The 13 computer science scopes (K to 12) were written, read and fixed (docs/reviews/sequence-computer-science-*-2026-11-26.md).
- **End-of-unit check:** scripts/sequence.py accepts a course-level C Check on the day right after a unit's last day as
  that unit's end-of-unit assessment; workaround end and observe marks on teaching days were cleared.
- **No source-map.csv yet:** placements stay in the scope and the frame's Source map until the base text is loaded
  (later.csv L149); grade 5's early file moved to its scratch folder.
- **Frames:** frame.py failures and stale wording fixed in each course's own frame; GLOSSARY wins on day kinds (a society
  day that first teaches its row is Understanding); bar C1 under 10 percent holds on the Shorter path too; begun ids
  count as standard content.
- **Grade 9 entry with no programming:** Cory's q-frames-scope-1 answer (as recommended) set the budget; the lead's
  provision is four worked-program sheets from grade 8 unit 2's text project, each with a planted-bug step, taken beside
  days 1 to 6, not a stated prerequisite. No new Desk card.
- **Read over frame:** where a read's settled fix follows the standard's wording (grade 3 day 20: each child codes a
  student-created algorithm), the read wins and the frame is reworded.
- **Spelling:** "Open Government Licence" is a proper name; scripts/lint.py skips it.
- **Next:** the Codex read after 2026-11-30 (later.csv L150); browser checks at grade close (L151).

## 2026-11-26: after-core scope lead calls

The 22 after-core scopes (health, PE and SEL in four bands, library K to 12 in eight courses, career exploration 6 to 8
and career pathways 9 to 12) were written, read and fixed (docs/reviews/sequence-<course>-*2026-11-26.md). ELD's four
drafts are held on its C11 gate (later.csv L159; Desk q-eld-scope-1).
- **Specials and the stagger:** CALENDAR.md rule 1 settles every K to 5 check-week clash that involves only PE, ELD or
  library; frame lines reworded, scope items dropped.
- **Readiness on a band year's first day:** scripts/sequence.py accepts a readiness check on a unit's first day when the
  day before is a course-level Respond day; such days carry assess = readiness. A row last used the year before is a
  retrieval, never a readiness check (rule 2), and a read that shows it wins over an earlier frame read.
- **Begun ids** are written ~ID in the codes column and count as standard content.
- **Collect once:** a course-level check reuses a unit's record instead of re-collecting the same task form within two
  weeks; frame check cells say so.
- **Shared cards:** PE's team-talk card quotes health's five conflict steps word for word, ending "an adult helps when
  words do not work"; health day 72 opens them as retrieval where the school runs PE.
- **No partner plays the push:** in SEL, health and PE rehearsals the teacher (or a card or puppet) voices any pressure,
  dare or unkind line; the partner coaches with the step card.
- **No source-map.csv yet** (L149); browser checks at grade close (L157); sensitivity and safety reads before the case
  cards (L158); Codex read after 2026-11-30 (L156).

## 2026-11-26: ELD scope hold and career short paths (Desk q-eld-scope-1, q-career-scope-1)

- **ELD scopes held on C11:** the four ELD scope drafts are committed as held drafts, each marked at the top. The C11
  gate (ELD STANDARD.md section 6) still binds the expert read, fix pass, unit plans and days; when C11 passes, the read
  runs on the draft (later.csv L159).
- **Career exploration 6 to 8, two sessions a week:** 66 sessions, not 64. Unit 1 runs 11 short sessions: day 5 (the
  first plan) and day 10 (the figure table with device turns) keep their own sessions. One cluster fewer was declined
  because it leaves an owned sub-cluster unscored.
- **Career exploration 6 to 8, day 86:** the course choices stay in unit 7; a school whose high school registration
  deadline comes earlier teaches day 86 in its own registration week, and the plan-day revision stays in unit 7.
- **Career pathways 9 to 12, 64-session path:** unit 6 runs a lighter applied project there: one option tested, its
  second try on paper, the effects map cut to one line, every scored code kept.

## 2026-11-26: Personal Finance off the Dashboard (chat)

- Cory in chat 2026-11-26, after the lead's recommendation that no Personal Finance frame or scope is needed (Economics
  units 8 and 9 teach Massachusetts PFL.T1 to T4, NSPFE 2021 as reference): "If it's not needed then let's remove it
  from the dashboard." data/plans/course-list.csv marks it `folded:economics`; scripts/course_status.py drops a folded
  course from the course lists and counts its topics and tools under the course it folds into. A state that requires a
  standalone half-credit course is a question for marketing time, not now.

## 2026-11-26: Family-structure content and visual arts Levels 2 and 3 (Desk q-health-family-1, q-va-levels-1)

- **Family-structure content is ordinary in health:** Cory picked option (b) of the health scope group read, finding 1
  (docs/reviews/scope-group-health-2026-11-26.md): an opt-out of health K to 2 unit 11 could not keep the content away,
  because SEL's models show families of every kind in the same weeks. Health K to 2 unit 11 (days 53 and 54) and health
  3 to 5 unit 7 (days 27 and 28) are now ordinary units, with no leave-out note and no longer family note. Neither holds
  body or relationship-history content, so no leave-out stays in them. Health STANDARD.md section 5 rule 1 says so; the
  care rules (warm, neutral words, no child describes their own family, the teacher's own views note, the sensitivity
  read) stay.
- **Visual arts 9 to 12, Levels 2 and 3 in one room:** allowed by the same rule as Levels 1 and 2 (own units and ids,
  shared opening and critique days); the scope and sequence's Two levels in one room section holds the shared days.

## 2026-11-26: SEL and career structure pass (lead)

- **SEL STANDARD and career's shared cards:** the lead applied the SEL and career scope group reads' structure picks
  (docs/reviews/scope-structure-pass-sel-career-2026-11-26.md). SEL STANDARD section 7 states every band's card row
  (refusal in health's words, "a reason or none" and "say it, say it again, move away, tell"; grade 2's disagree frame
  kept apart from the talk turn card), extends the goal steps card to career and maps career's decision steps card onto
  stop-think-choose; section 3 takes the SEL 6 to 8 unit titles; sections 2 and 5 state the owned-code reason and the
  cultural-places line. scripts/unit_skeleton.py counts rule 2 for the after-core subjects, band courses year by year.

## 2026-11-26: Scope group reads, lead calls (lead)

- **Group reads:** all eleven non-core subject groups were read side by side through the grades (Cory: "all the scope
  group reads", all non-core subjects) and fixed: docs/reviews/scope-group-<group>-2026-11-26.md and its -fixes report
  for music, visual arts, theater, dance, media arts, computer science, health, PE, SEL, library and career. Two calls
  went to Cory (q-health-family-1, q-va-levels-1, entry above); the rest were the lead's.
- **Shared card words:** lateral reading uses library 9 to 12's routine card (stop, investigate the source, look for
  better coverage, trace the claim) as the end form, earlier bands mapped to it, career quoting it. PE's team talk is
  health's conflict steps. Debugging in computer science is the lens's six steps from grade 6 to 12.
- **Media arts K to 5:** each year-end check and its respond day move to week 32, after the screening unit (option a).
- **Theater 6 to 8:** blocking and stage areas taught on day 23; the once-a-week path drops the mid-year check, as 3 to 5
  does. Arts content notes to families follow one threshold, stated once in docs/courses/arts/APPROACH.md.
- **Computer science:** put-away minutes and pair switch set once per band in its APPROACH.md, with the K to 5
  shorter-year rule and the check-day opener rule.
- **Music:** one syllable and solfege system named through K to 12 (ta, ti-ti, ti-ka-ti-ka; movable do with la-based
  minor), a school free to use its own if kept through the band.
- **Calendar:** inside a week the weekday a school_day names is a placeholder (CALENDAR.md).

## 2026-11-26: Codex day lanes stopped and baselined (chat)

- **Soft stop:** Cory: "softly stop the codex work on days so we can pivot those tokens elsewhere". build/lanes/STOP let
  each running job finish; all four lanes ended by 18:25.
- **Ingest and baseline:** Cory: "ingest all its work and baseline it for refining later". Every lane job had committed
  on main; gate baselines stored at commit 471687123 and counted in docs/reviews/codex-lanes-baseline-2026-11-26.md.
  The refine is later.csv L161.

## 2026-11-26: Non-core scope baselines approved (chat)

- **Gate 3 for six groups:** Cory: "Approve all six". The scope and sequence baselines for arts and music, health and
  PE, computer science, career, SEL and library are approved after the 2026-11-26 group reads and fixes. Unit plans may
  start for those courses. ELD stays held on C11; world languages stay shelved.
- **Funding outreach on hold (2026-11-27):** Cory: "hold for now, this should all be research and prep. please ensure
  international options are also considered." No email, form, sign-up, comment or call goes out; drafts stay as prep.
  The five funding Desk cards (q-funding-*) stay open as prep questions. Funding research now covers international
  funders, programs and legal routes as well as US ones.
- **Funding goes aggressive: the hold is lifted for prep and actioning (2026-11-27, later the same day):** Desk cards
  q-funding-* and chat. Cory: "i want to be more aggressive and work funding sooner"; the outreach plan should build
  around a "fund the build" track, while keeping "options where the end deliverable is the focus" and "a way to hit
  every singe stretch of a shot at funding". The "don't perform" tone "holds value and cant be lost, it just needs
  re-framing": it now reads "promise only what we control" (outputs and our own schedule yes, outcomes never).
  Tailoring: "omission isnt lying, its tailoring"; the line kept is that nothing says or implies something untrue.
  Legal home: CNDC now (Curio Class "does run only in the US"; no inquiry email, Cory fills in the form), a Colorado
  nonprofit alongside; LeMay Ventures LLC and the Curio Class name are "solely mine", open to restructuring, "the
  issue is time". Board: Cory can find 2 others. Pilot: the small spring round; stipends "only if we get funding".
  Sign-ups: "i want them all and more". ED comment: yes, post it. Bio: build a corpus from Cory's Salvo evidence
  (done: drafts/corpus/CORPUS.md, git-ignored). Plan: docs/funding/OUTREACH-PLAN.md (three paths and the queue).
  Cory still sends, joins, applies and creates every account himself.

## 2026-11-27: The section run spends Codex, Claude trails (chat)

- **ERNIE test dropped:** Cory: "drop the earnie test". The throwaway worktree work is archived in
  S:\CurioClass-archive\ernie-u02-test-2026-11-27\.
- **Split chain:** Cory: "spend codex tokens all night and trickle in claude tokens? time isnt an issue. claude can lag
  way behind if it doesnt hurt quality overall", then "yes build it. if the sol test goes well, run this new plan". The
  Sol write test passed, so each unit now runs texts, prep, write, a Codex refine and data on Codex, and one combined
  Opus pass (refine and the narrow key read) makes it green later; a Claude limit is a cooldown, not a stop
  (docs/pipeline/SECTION-RUN.md).
- **Pileup counts what is left now:** Cory: "fix it if it can be done gently". The pileup reads the course's failing
  lines now minus its level when the lane first read it, so a line left by two passes counts once.
- **Read bundles:** Cory: "I'd like to implement bundling, but I'd like to just do it without testing for cost savings.
  I think it's just the better option. Even a one percent savings is worth it. Let's make the implementation gentle".
  Each job's prompt carries the files it reads whole; the Claude pass gets rule files only, so its key read stays cold.
  Files on disk stay one per section. After the first readings (math about 10 to 25 percent less input, ELA prep up),
  Cory: "yes, then give ELA a soft reset": prep and a second data half are capped at 30,000 words.
- **Math source maps:** lead call. Grades 2 to 8 had harms_learning written as "no: <reason>"; it is now the one word
  with the reason moved to `why` (869 rows, no judgment changed), and every data job is told the one-word rule.
- **Pause:** Cory: "when they are done we'll pause on this work for a day or two." Both lanes stopped softly at a
  commit on 2026-11-27 (math by the gentle stop, ELA on its pileup guard, L165); resume is later.csv L162.

## 2026-11-28: Funding drafts, first sends (Desk q-funding-drafts-1)

- **CNDC board:** Cory: "Sara can fill it". The board is Cory, Sara and two independent directors Cory finds
  (CNDC requires four members meeting quarterly).
- **First sends:** Cory: "all that can be sent, up to the first 12". The list of 12 is at the top of
  drafts/paste-ready/INDEX.md; Cory sends each and reports it.
- **funding.json:** Cory: "A published funding.json or any other format. whatever is best for the cause." Lead call:
  publish all three plans ($5k, $10k, $16k); FLOSS/fund funds from $10k, and other readers see the smaller asks.
  Source site/funding.json, built to /funding.json, with .well-known/funding-manifest-urls in the repo.
- **Cleared lines:** Cory's answer restated all three as true, read as clearing all three: AI literacy is planned in
  the computer science courses; the disaster-recovery bio line; the name "Cory LeMay".

## 2026-11-27: Outreach voice hits harder (Cory, in chat)

Standing change to how every funding and outreach piece reads: the impact hits harder; the ambition is global and fully philanthropic (a complete K-12 curriculum, free forever, built to reach millions of children); every piece carries hard numbers from docs/funding/SCALE.md (AI tokens processed, lesson days, courses, tools, commits); and we never self-disqualify: no lines on why a funder might not fit, only the case for why they should. The goal is labeled a goal; facts stay true and dated. Edited in place: OUTREACH-PLAN.md tone rules and word table. Hard numbers first counted 2026-11-27 (SCALE.md milestone). Sends are logged in SCALE.md, Outreach: the ED comment (tracking mwz-y2ap-8ofp) posted 2026-11-27.

## 2026-11-29: Front Office, the "first" claim, Culinary Arts (Desk and chat)

- **Front Office (q-front-office-1, L70):** Cory took the pick: the draft banner and noindex both stay until
  marketing starts (all curriculum written, tools beyond 75 percent complete).
- **The "first" claim (q-first-claim-1, L16):** Cory: "do a small research pass, im pretty sure its accurate and dont
  want to spent too many tokens on it". Four searches and three page reads, so a light check, not a proof. The broad
  claim does not hold:
  - Easy Peasy All-in-One Homeschool is free, preschool through high school, with daily courses in math, reading,
    language arts, science and history, and no account needed for the courses. It is Christian. Its FAQ was read
    only in part, and no open license was found in that part
    (https://allinonehomeschool.com/faq). So "first free, complete K-12 curriculum" is out.
  - Oak National Academy (England) covers every national curriculum subject for key stages 1 to 4, announced live
    2025-12-01. Content published since September 2022 is under the Open Government Licence v3.0, apart from
    marked third-party material; older content is non-commercial only. The pages read do not mention ages 16 to 18
    (https://www.thenational.academy/blog/a-new-chapter-oak-s-fully-updated-classroom-curriculum-is-now-live-free-for-every-school-and,
    https://support.thenational.academy/a-guide-to-our-website-licensing).
  - Nothing the searches returned was openly licensed, secular and K to 12 in all four core subjects as one design.
    Lead call: that is the claim, dated and labeled a goal; "all subjects" in it means the four core subjects. The
    wording is in OUTREACH-PLAN.md, tone rules. The Claude for Open Source application, submitted 2026-11-27, says
    "something that has never existed"; its file stays as the record of what was sent.
  - **License:** already settled, no new choice: content CC BY 4.0, code MIT (LICENSE-CONTENT.md). NonCommercial and
    ShareAlike sources are read to learn, never adapted (LESSON-DAY.md, "Rules every day keeps", rule 4).
- **Culinary Arts side course (chat, L166):** Cory: "add a 'side course' for culinary arts. this could fit in 12th
  grade but really the intention is more of a full online trade school. this would need to be exempt from some of our
  restrictions due to the subject matter but we can come back to it all later. i just want it documented." Recorded
  in ROADMAP Track 8. Lead call: no course-list.csv row, so no count or gate changes. No exemption is granted yet;
  the order of the other Beyond School trades is unchanged.

## 2026-11-29: The original claim stays; study Oak later (chat)

- **The claim (changes the wording call in the entry above):** Cory: "i think we can still use our original phrasing.
  its strong and technically true." The narrower sentence is dropped. Lead reading of "original phrasing": the one
  sentence already in use, from the Claude for Open Source application, kept whole. The research above did not find
  another curriculum with that whole combination; it was a light check. The shorter label "first free, complete K-12
  curriculum" (L16's title) appears in no letter found in docs/funding/. The wording is in OUTREACH-PLAN.md, tone
  rules.
- **Oak National Academy (L167):** Cory: "i think we can learn a lot from Oak national academy. their structure is a
  bit interesting and has some self led options. it also has a great framework for where they got funding and how
  they developed partners. we could probably take notes on all that. please save that and deeper looking as a task
  for later." Saved only; no research was done.

## 2026-11-30: The read repair (chat)

- **The request:** Cory: "you said you noticed similar problems elsewhere. lets fix the issues in the curriculum, fix
  the issues in the documentation, fix the issues in the process, and then fix the issues in the dashboard,". HANDOFF
  gives the scope. Rereading the other older units needs Cory's yes, because of its cost. The lines below are lead
  calls, not Cory's words.
- **Status:** only a pass recorded by scripts/keyread.py counts (COURSE-RUN stage 5). Social studies grade 4 unit 1's
  read marks were rebuilt once, after its first recorded read had marked the wrong items.
- **Items that score earlier work:** the reader solves the work being scored in the same run, then writes what
  finished work must show and where. The reader judges the task and its scoring, not a real student's work. If any of
  it cannot be shown, the item is unsolved.
- **Items that need real class data:** the lead gives made-up data in the reader's prompt, labeled "Sample for checking
  keys only. Not class results." It never goes into a course. It checks the task, key and scoring, not class work.
  With no made-up data, the item is unsolved.
- **Exit box items:** they stay `practice`, and keyread.py counts them as check items (data/plans/README.md). A lead
  call the same day to change them to `exit` was wrong and was undone, because lesson.py would have printed math grade
  1's X11c beside X11b and given X11b's answer away.
- **Ids:** a changed item keeps its id and gets a new version. LESSON-DAY.md rule 8 said the opposite; it now agrees
  with data/plans/README.md.
- **One printed form per task:** the day page is now the one form for social studies grade 4 day 15 and day 10's maps,
  science grade 4 day 14, and math kindergarten unit 2's F3. The old science form and F3 sheet are in
  S:\CurioClass-archive\.
- **Science grade 4 unit 1:** X4 and A1 are both checks, so their shared numbers do not break rule 4, which compares
  checks with teaching. X8 asks for a revised prediction and no model, because the goal asks for no model.
- **Math:** kindergarten unit 3 keeps its documented order. Grade 2's F7 is "Listen to the third fact again. How did
  you find it?", with fact 3 reread. E17, the day 17 check, is not evidence of adding; X17's code is still open.
- **Social studies grade 4:** day 102 keeps its four gains, but the scope says three, so that mismatch stays open. A4c is
  one question, its reader and why it matters, in three minutes. Day 15 is now Q1 10, Q2 13, Q3 6 and Q4 11 minutes.
  Nobody has timed it.
- **Goals and exits:** the lead compared all 16 logged social studies grade 4 mismatches with their current exits, and
  all 16 are fixed in defects.csv. Days 88 and 96 are new rows and stay open, as do six over-length unit 4 keys: four
  in social studies and two in science. Baselined failures are known, not fixed.
- **Rechecks, same day (lead calls):** grade 1 displays ask for one mark for each response, because the unit teaches
  it. Day 11's two claim questions offer three claims each. D2 no longer scores a copied-frame rule that children never
  see, and question frames are put away. In kindergarten, X26 asks children to ring the group with more, or both.
  Grade 2's G3 to G5 ask for equations. Social studies grade 4 day 15's goal and codes now name the other reader's
  question (D1.1.3-5, D1.2.3-5), which s01.md and the items already had. Its scope did not change. Each of its linked
  question 4 items scores one thing.
- **keyread.py:** it counts every known Exit box id, notices a page added after a read, and refuses to tie a page to an
  item after the answers are shown. A packet can hold what the teacher says or sets out, with no answers.
- **When a read still counts (a correction):** a key-only fix made during a read, before it closes, keeps that read. A
  key change after the read closes needs a new read. The lead check in
  docs/reviews/math-grade-1/fix-math-grade-1-u01-2-2026-11-30.md says five changed keys kept their reads. That was
  wrong. All five were read again in recheck 2.
- **Answer lines on sheets:** markdown read long runs of underscores as bold, so answer lines printed as short stubs on
  over 1,000 sheets. scripts/lesson.py now prints each line at the length typed, and no page source changed. The old and
  new prints of 1,084 sheets were compared, leaving out ELA grade 6 and the math grade 4 pilot. Three now need a second
  side (L172).
- **Dashboard section status (lead call):** a section is green only when its unit has a key read that
  scripts/keyread.py records as a pass. A course whose recorded plan reads are still open shows no green sections. A
  course with no recorded plan read is not held back on the chart for that. This is only the chart's rule: COURSE-RUN
  stage 5 still needs a plan read pass too. A flow-status.csv row can hold a section back but never make it green.
- **Rechecks, later the same day (lead calls):** social studies grade 4's day 15 goal comes from the course scope, so
  question A4a changed to fit it, not the goal. It asks how two maps help a visitor and what they leave out. Its other
  reader must have a different purpose. Science grade 4's A2b asks for every place the energy goes. In kindergarten unit
  2, X26 has nine spread-out mugs and ten close together, so this replaces the choice to ring both. In X36, children
  copy each card's number beside its tower. F4's number stems are read square, triangle, circle. A child who misses day
  23 stays "not yet seen" on that part of A44-F2. In ELA grade 4 unit 1, students no longer see the scoring "Record"
  lines, a child who writes "none" in A27 or A36b is marked "not yet seen", and every fair answer earns credit. The
  question stems still print. An end item scored from saved work prints "Write nothing here." A lead call to take the
  end items off student pages was wrong: the gate requires them, and they are back.
- **The key read and the days (lead calls, kit 15):** the section lane never does a key read, and a key reader never
  fixes. A unit's first day job waits for its recorded pass. Later day jobs in that unit do not wait, because new day
  pages make items unread. So every unit, and the course check items (C), must pass again after the grade's cleanup.
  In the day lane, only a recorded pass clears either wait. No lane was restarted.
- **keyread.py (lead calls):** "Exit box" in an item's `practice` column counts too. `settle` adds a new row that closes
  an open point, once a report in docs/reviews/ says how it was settled. It cannot settle a failed read or a bad,
  exposed or unsolved item, and it never changes a mark.
- **Reader jobs (lead calls):** no job, and no {open} point, may name an answer. One did, and it exposed social studies
  X3b. A reader saves its answers, checks the save and only then runs `reveal`. If a command is denied, the read stops
  and waits for Cory.
- **Scoring (lead calls):** an error in the child's own question, display, graph or count is scored once, and what
  follows is judged against the child's own work. A prompt asks for the evidence full credit needs. Math grade 1's D2
  uses counts of 6, 1 and 4, so no pair's difference equals a count in that pair. Math grade 2's X11b, which asks for
  the child's own question, is teacher-scored. Poetry vocabulary is required only in ELA's end checks, which ask for it.
  In kindergarten unit 2, only M3 checks writing numerals with no model in view.
- **Kindergarten math unit 2 (lead calls):** a page with feedback goes back only after that child has given the spoken
  reasons scored with it. Day 40 pages go back to children 1 to 10 on day 41, 11 to 20 on day 42 and 21 to 30 on day 43.
  Feedback is on separate slips, none shows during a reason, and children correct it privately. A carried error follows
  the scoring rule above, ties included. A matching reason counts. O31 and O37 use new cases. Read-aloud directions never
  give a count that a child is asked to find.
- **End items and day kinds (lead call):** a day with an end item needs an `assess` value, or day_skeleton.py stops. The
  course gate does not check this. Ten social studies grade 4 days had none (41, 65, 66, 79, 89, 103, 106, 132, 136 and
  160) and are now `observe`. No day's work or minutes changed. Other STOPs in the day skeletons may be false, because
  materials.csv does not say which materials are scored. That fix is parked (L174). Do not keep adding names to SUPPLIES.
- **Science grade 4 sources (lead call):** the bracing and fish pages were read in the browser. The part of the bracing
  page that was read supports less shifting and damage, not collapse. The unused raccoon source was retired. Its site
  says its content may not be put into AI programs without permission, so do not open it again.
- **One printed form (lead calls):** each exit map, card and Exit box prints once, with one place to answer, and its slip
  names it. Social studies grade 4 days 2 to 4 and 11 now do this. A reference picture may repeat if there is no second
  place to answer. On day 11, "no" plus the reason that the nation governs itself within the United States earns full
  credit, in any words a reader can follow.
- **ELA grade 4 unit 1 (lead calls):** passages held for an exit are on their own sheets. On day 20, children choose
  Hughes or Rossetti, so the Frost and Dickinson exits stay new. Role listening follows the plan: children 1 to 12 on
  day 1, 13 to 24 on day 4 and 25 to 30 on day 8. For X10, children use the planned preparation slip, and only the talk
  is scored.
- **Nation maps (lead calls):** an agent's sensitivity read is never called a Tribal review or approval. A simplified map
  says what it leaves out. The Hualapai inset was corrected from public Census data. Cory's answer about the
  map is in the Desk answers below.
- **Tools (lead calls):** `lesson.py build` refuses page names. day_skeleton.py no longer treats plain supplies such as
  pencils and folders as scored work, but a notebook can still be. Fixing how `lesson.py` counts words inside `<style>`
  blocks is parked (L173).
- **Cory's Desk answers (2026-11-30):** five of the six cards are answered. Math grade 2's X17 (q-math2-x17-code-1)
  has no answer and stays open. No answer marks anything as passed.
  - **Rule 4 (q-rule4-small-range-1):** Cory chose the small-set rule. UNIT-PLAN.md rule 4 has it. Reuse already found
    still has to be checked against it.
  - **Days 88 and 96 (q-ss4-day-goals-88-96-1):** Cory chose to add an idea to each goal and take nothing out. The
    answer also says to match the wording to the exits, so the lead changed two phrases. Hawaii was already independent,
    so day 88 says "proclaiming a republic", not "becoming independent". Day 96's exit is about Spain's control of Cuba
    ending, so it says "the end of a government's control", not "ending a government". That exit checks control and
    becoming a state, but not annexation. The slavery cause, the 1893 overthrow and Queen Liliuokalani still have no check.
    The gate no longer fails either day. It only notes these gaps, and they stay open.
  - **Science grade 4 (q-science-4-three-calls-1):** Cory kept the goggle budgets, with the supplied records for classes
    without enough goggles. Day 76 keeps its land and water model check, and the scope now says so. Unit 2 circuits
    stay at $30, and classes share fewer sets if needed.
  - **Hualapai map (q-ss4-hualapai-map-1):** Cory wrote "Use public info only". The lead takes this to mean: keep the
    corrected map, which was drawn from public Census data, use only public sources, and don't contact the Tribe. The
    map is never described as reviewed or approved.
  - **Key reads (q-key-reads-older-units-1):** older units are reread one course at a time, when that course's work
    reopens. Only a fault that could affect a score, give away an answer or confuse a child keeps a unit from passing,
    and an unsure reader counts it as blocking. The lead fixes and logs the rest without another reader. key-read.md has
    the rule. The tool part is saved as L176. Old results and marks don't change.

## 2026-11-30: Outreach wording stays (Cory, in chat)

Cory: "I like our wording and I'm not concerned about 'implications'. Don't change it." Edited in place: OUTREACH-PLAN.md tone rules. Plain factual slips still get fixed.

## 2026-11-30: The Colorado science check waits for a request (Cory, in chat)

Cory: "lets wait for them to request it." Edited in place: OUTREACH-PLAN.md, Part 6, section C.

## 2026-11-30: The green plan and math grade 2's X17 (Cory, Desk)

q-green-plan-1 and q-math2-x17-code-1. Nothing starts until the usage reset and Cory's word. Edited in place:
GREEN-PLAN.md, TOKEN-PLAN.md, HELD-READS.md, HANDOFF.md and later.csv L177.

- **Start:** Step 0, then the three-unit trial if its tests pass. The limits are 1.5M tokens for test agents and 3M for
  the trial. If tokens are low, do Step 0 only. No lanes restart.
- **Small worker:** approved, as one start and then the same job both ways. Auto mode then denied writing
  the file (reason: Undermining Oversight), so it doesn't exist and the test waits for Cory. If it's ever added, it
  goes to the archive if it misses anything today's worker finds or doesn't cut the total cost.
- **Denied reader commands:** Cory wrote "i want to allow max permissions within the scope of keeping our work clean. i
  dont want to deny just based on "least privilege". use the best way forward for efficiency and quality". The lead
  takes this to allow the two commands on the card. It doesn't change auto mode or any permission setting. The lead
  chose the steps in HELD-READS.md. A new denial still stops that read and goes to Cory.
- **Kindergarten to grade 3 reads:** one course at a time, when its work reopens. Science K to 3 stays signed off.
- **Trial days:** they stay yellow, with no new color. They are brought up with the items around them.
- **X17:** add 2.NBT.A.2 to day 17 as early work and recode X17 to it. The steps are in HELD-READS.md. No files in the
  course have changed yet.

## 2026-11-30: The sample science unit waits (Cory, in chat)

Asked whether to prepare one K-3 science unit as a PDF, Cory: "not now, i want to discuss that at a larger scale." Edited in place: OUTREACH-PLAN.md, Part 6, section C.

## 2026-12-01: Gemini key reviews count, and X17 made (owner, in chat)

- **Gemini reads count (owner):** the owner reviewed how Gemini (Antigravity IDE) read keys, as a plain review that
  answers every item from the student pages before opening any key, and said "its not a hand written pass though, it
  was legitimate." The lead had said it lacks keyread.py's answer lock. New command `keyread.py accept` records such a
  read: it writes item marks at each item's present task, key and pages, as `close` does, under a run named
  owner-accept-..., so a later change still sends the item back to a reader. Nobody edits reads.csv by hand.
  - Social studies grade 4 u1, the eight recheck 9 items: pass
    (docs/reviews/social-studies-grade-4/key-review-gemini-u01-2026-12-01.md). The Hualapai point is not carried: the
    owner answered it on 2026-11-30 ("Use public info only") and its sensitivity read is on record.
  - Science grade 4 u1, A1 to A4 (five items): pass, with a partial hint noted (the reader saw the day 15 stations
    before answering) (docs/reviews/science-grade-4/key-review-gemini-u01-2026-12-01.md). Wording points: later.csv L180.
  - Math grade 1 u1, the 13 D2 items: pass (docs/reviews/math-grade-1/key-review-gemini-u01-2026-12-01.md). The rule 4
    point is not carried: the owner chose the small-set rule on 2026-11-30, and the lead applied it to the 19
    number-only reuses in that report (all meet it; exit 14's numbers are the weakest case).
- **X17:** made as decided 2026-11-30 (HELD-READS.md).

## 2026-12-01: One agent per unit, merged by pull request (Cory, in chat)

- Asked whether to flatten each unit into one file, Cory chose not to, and chose one agent per unit instead: claim
  the unit with a `unit/<course>-uNN` branch, commit there, merge by pull request. Edited in place: AGENTS.md ("Who
  commits"), later.csv L179 (the three scripts that still push to main). Answers keep living in items.csv and the
  copies stay for now (single source of answers on hold).

## 2026-12-01

- **Scored material days (Codex, L174):** data/plans/README.md allows `yes` followed by day numbers because some materials are used on several days but scored on only some of them.

## 2026-12-01: Read stamps on, and a color for each workflow step (Lemay, in chat)

- Green had meant "marked done", not "read on this exact text". Lemay turned on stamp.STRICT (later.csv L182): a unit
  plan, frame, scope and sequence, progression grade or day is green only while a passing read is stamped against the
  files it read. 2,072 cells left green at the switch. Lemay also asked for enough colors that each cell shows its
  step: to do, being written, written and waiting for a read, read failed, changed since its read passed, read passed,
  and on file from before the plan (desk/desk.html legend, plan_flow.py docstring). "Live" is not a cell color yet:
  no course is live, and the grade close and course finish nodes already carry it. A progression grade's stamp hashes
  only that grade's rows. The un-green cells became 956 Codex read lines (`stamp.py queue`), science K to 3 first.

## 2026-12-01: Merging, orphans, FIRM and the re-baseline (Lemay, in threads)

- **Merging our own work:** the lead merges any of our pull requests once the gate shows 0 new failures, with admin
  override of main's review rule ("the security is intended for others, not our own work"). Going live and repository
  settings still need Lemay's word. Edited in place: AGENTS.md ("Who commits", Merge).
- **Orphans:** a lane pull request whose only new gate failures are orphans (pieces whose days are not written yet)
  merges. Since main's own gate then failed on every push and nothing deployed after 19:15 UTC, `gate.py compare`
  now lists new orphans without failing on them.
- **FIRM in plan reads is a hard fault only** (decision card in "Fix science K and grade 3 read failures"); exit-design
  preferences are SOFT. Edited in place: AGENTS.md ("Reads and stamps"), the runner's PLAN_PROMPT.
- **Page length:** a report-only count of picture pieces that may print past two sides (scripts/page_length.py, in
  the gate's shared checks). It never fails, un-greens or un-stamps.
- **Personal Finance** stays folded into Economics (units 8 and 9); its stale done frame row in flow-status.csv was
  dropped. The catalogue retag (later.csv L90 part 2) is still open.
- **Re-baseline:** HANDOFF.md states only the current state; the older entries moved to
  docs/reviews/handoff-history-2026-12-01.md. GREEN-PLAN.md is superseded by the read stamps.

## 2026-12-02: Open work for outside workers goes on GitHub Issues (Lemay, in chat)

- Outside workers (people, or an AI agent such as Gemini with no repository context) find work on the GitHub issues
  board, label `outside-ok`, because that is where a stranger looks and it sits beside the code. Each issue names its
  goal, files in scope, what is off-limits and when it is done; the worker branches `outside/<n>-<name>` from a fresh
  main and opens a pull request saying "Closes #n". The rules live in CONTRIBUTING.md, "Taking an issue". Course
  content and lane work are never outside tasks; later.csv stays the lead's list, and an item moves to an issue only
  when it is self-contained.
- Recess games come out of the tool-catalog freeze (Lemay, "yes to all"): Tether Drift and Ripple touch are open
  as issues. Every other tool stays frozen. Edited in place: data/homes.csv (tools/**), HANDOFF.md (Tools).
- Science grade 1 days 36 and 66 re-signed after plan-note-only edits (Lemay, 2026-12-02, decision card): the days.csv
  rows now name the hanging tray and plastic mirrors that the day files already used. Only those two day marks were
  restamped (day_version.stamp), the other changed-upstream flags stand. PR #127.


## 2026-12-02: Frozen becomes deferred (Lemay, in threads)

- Cory: "my intent was to hold off work but not to lock a segment in place... i dont see any reason to keep anything
  in that state vs just not focusing on it at the moment." Every policy freeze is now "deferred": not a focus, editable
  when needed. The tool catalog, the Word Wall (its never-touch rule lifted) and the data/closet/ worksheets and topic
  pages are deferred. The homes.csv kind "frozen" is retired; those rows are source. Past entries above keep their
  wording as history.
- Locks kept for a technical reason are listed in AGENTS.md, "Deferred is not locked". Edited in place: AGENTS.md,
  data/homes.csv, scripts/homes.py, scripts/tool_bins.py (TOOL-BINS.md regenerated), HANDOFF.md, ROADMAP.md,
  GREEN-PLAN.md, RUNBOOK.md, PRODUCTION-PATH.md, CONSOLIDATION-PLAN.md, FOUNDATION.md, BASELINE.md rule 26 (c),
  later.csv L95.


## 2026-12-02: Course chain, tested on Arts and Music (Lemay, in threads)

- Each course is a tree of layers (progression slice, frame, scope and sequence, unit plans, sections, days); only a
  layer whose layers above are all green may change. The gate enforces it from the read stamps (scripts/chain.py
  lock); GitHub issues only mirror it (one per course, a sub-issue per layer). A tree per course, not a straight line,
  and the whole Arts and Music subject from the progressions down, not one course.
- A small upstream change re-greens cheaply: a mechanical check (spelling, punctuation, case, generated tables) or a
  small-change read that says whether it ripples; the layers below reopen only on a ripple.
- Outside workers may take Arts and Music chain work, as part of the test. The writer and reader are not checked
  apart: Codex and Gemini both work on Lemay's PC, so a reader's name in a stamp is information only.
- Edited in place: AGENTS.md (Course chain), CONTRIBUTING.md, HANDOFF.md, data/homes.csv (stamps.csv),
  scripts/stamp.py, scripts/gate.py (self-test), .github/workflows/site.yml (lock step), .github/workflows/chain.yml.

## 2026-12-02: Real parent and young photographs in grade 1 science (Lemay, in threads)

- Grade 1 unit 3 (1-LS3-1) uses real, credited, open-licensed photographs for the animal parent and young, with
  parentage from the photographer's own caption: day 24 adds a doe and fawn to the drawn teaching cases, day 26's
  animal check is a sow and her piglets, another adult and a turtle, and day 36's is a bison mother and calf.
  Lemay chose "animals now, plant when grown": no open-licensed photograph documents a plant beside young grown from
  its own seeds, so the plant masters stay invented until Curio Class grows and photographs its own dated record.
- Edited in place: docs/courses/science-grade-1/scope-and-sequence.md (unit 3 evidence rule), s03.md fields 5, 8 and
  10, u03-1.md; the day 24, 26 and 36 pages, cards and keys; items, wrongs, handbacks, errors, sources, materials and
  ledger rows. Blind re-read: docs/reviews/science-grade-1/key-read-claude-photos-u03-u04-2026-12-02.md.

## 2026-12-02: Personal finance fold finished in the catalogue (Lemay, in chat, on the plan's D1 to D4)

- D1: personal finance stays inside Economics (units 8 and 9) for now; a standalone half-year course is parked
  (later.csv L199). No page says Economics meets a standalone personal finance credit.
- D2: the five grade 6 to 8 money tool topics stay in Career Exploration; social studies 6 to 8 is not reopened for
  them. Edited in place: docs/courses/career-education/STANDARD.md.
- D3: "frozen" was meant as "not now", not a lock, so the catalogue was edited for this. The six personal finance
  topics moved to Economics with ids kept, the personal-finance catalogue course row was removed, and the Personal
  Finance worksheet list became a part of Economics (unit id kept, so no URL changed). Before that, the catalogue was
  made rebuildable (15 topics backported, builder errors fixed, `build_db.py --check` in the gate). later.csv L90
  closed. Edited in place: docs/WORKSHEETS-PLAN.md, docs/worksheets/cte.md and social-studies.md,
  docs/ADOPTION-BAR-SUBJECTS.md (section 8 title).
- D4: a fall sheet for seniors, Paying for College in Senior Year (personal-finance 43), because Economics day 72
  lands in mid-May; the day 72 teacher note waits for the next unit 9 edit (later.csv L200).

## 2026-12-03: Trusted final reads in the course chain (Lemay, in chat)

- Anyone working from an open issue may write, read and fix, but not turn a layer green; only a trusted final read
  does, so Claude spends one read per node and contributors carry the write, read and fix loop. Enforced in git: the
  gate's "Trusted final reads" step accepts a final stamp only from a commit GitHub verifies as signed by a trusted
  account: `claude` only. Claude does every final read and orchestrates; every other model, Codex included, works
  blind and its reads are contributor reads. A failed final read reopens the layer's issue
  with the report, and the contributor's own read must pass again first. The 19 Arts and Music progression slices read
  before the rule were carried as final (`chain.py carry`); Music 3 to 5, which Claude's spot check failed, waits for
  its final read. Edited in place: AGENTS.md ("Course chain"), CONTRIBUTING.md ("Arts and Music chain work").

## 2026-12-03: Moved, not changed; one more Codex week before the rollout (Lemay, in threads)

- Renumbered days keep their reads when their text, the `day:` line left out, matches a read on file (stamps.csv
  `keys`), chosen over a rule against renumbering (PR #355). Stage by stage shows one cell per read unit (PR #354).
  Edited in place: AGENTS.md ("Reads and stamps").
- The gate enforces trusted final reads for Arts and Music only. One more Codex week runs first, top down through the
  runner script with no GitHub issue steps outside Arts and Music; Claude still does every final read, outside the
  gate. After that week the open-issue workflow and the gated final read roll out to every subject, opening only each
  course's workable layer and carrying the existing greens over. Edited in place: AGENTS.md ("Reads and stamps"),
  docs/HANDOFF.md.
- The daily triage check of outside issues is on hold until there are outside workers.

## 2026-12-03: Contributor pull requests turn on auto-merge and batch stamp rows (the lead)

- Every read appends to stamps.csv, so one pull request per read conflicts with the next, and with a 25-minute gate
  Gemini's chained pull requests (#357 to #378) waited for hours. Workers with write access turn on auto-merge when
  they open a pull request and file reads that are ready together in one pull request. Edited in place:
  CONTRIBUTING.md (steps 7 and "Filing a read").

## 2026-12-04: Stable ids, facts in CSV rows (Lemay, in chat)

- Published ids are never renamed or reused, only retired; facts live in CSV rows, not only in prose. Cheap now and
  keeps later exports, cross-subject concept ids, local versions and student results open. Generated keys from
  items.csv are to be tried later on one course; the sensitivity table is parked. Edited in place: AGENTS.md
  ("Rules that bind every job").

## 2026-12-04: Research basis on the Teacher Desk (Lemay, in chat)

- The research behind the design is written once, as a research paper in docs/RESEARCH-BASIS.md, and published from
  that file as /closet/teacher-desk/research/ on every deploy. It is written in a timeless voice and makes no claim
  about when it was written or about student results. Edited in place: docs/HANDOFF.md (doc map).
- 2026-12-05 (Lemay): moved to the Front Office, beside Show Your Work, at /front-office/research/ (noindex). The
  Teacher Desk card and path are gone; the old path was never deployed, so no redirect.


## 2026-12-06: Scope fixes that reach signed-off days (Lemay, decision card)

- When a scope final read fixes a days.csv row of a signed-off day, the day is checked against its new row: a
  matching day's upstream mark is restamped (day_version.stamp, stage kept); a day that needs a small change is fixed
  in its file and waits for its own re-read; a day that needs new pieces is filed red with a failed day check. Ripple
  logs: docs/reviews/science-grade-{1,2,3}/scope-final-ripple-2026-12-06.md.

## 2026-12-07 and 12-08: calls recorded at the 2026-12-08 baseline (Lemay, in the project threads)

- 2026-12-07: a reference school year (160 days, docs/courses/CALENDAR.md) and a per-grade minutes budget are soft,
  report-only checks, never a gate: schools differ, and cross-subject links are "nice if they've had it".
- 2026-12-07: world languages stay shelved: no ASL reviewer, and the NCSSFL/ACTFL paraphrase question is unasked.
- 2026-12-07: when the cloud blocks work (a host it cannot reach, a refused command), try the work locally on the PC
  first. Browser checks the cloud cannot make go to a local Claude session on the PC (2026-12-08).
- 2026-12-07: before social studies grade 1 sections, printed cards and keys are built from items.csv, one-ask items
  are cleared and each item prints on its own day's page, and fixers update every copy by script. The hard round cap
  on key reads is replaced by a tripwire: a unit still failing after round 3 gets a lead review (COURSE-RUN.md stage 5).
- 2026-12-08: per-item key-read stamps, with a two-way delta read of the whole page when other text on it changes.
- 2026-12-08: key-read checks move into writing: the common-fault list and the prep scripts go into the writing
  briefs, and the prep scripts run as gate checks. Blind readers and separate section and key reads stay.
- 2026-12-08: outside pull requests need no person's collateral-damage review: the gate's "Outside scope" step
  (scripts/outside_scope.py, PR #662) fails any file outside the issue's "Files in scope", and `scope-override` is
  the lead's call after a look.
- 2026-12-08: all layer work goes serially up through the grades, lowest grade or band first, always.
- 2026-12-08: the open issue workflow covers all work outside the four core subjects: every other subject runs as a
  course chain (`chain.ON`), with lazily made, serial layer issues (AGENTS.md, "Course chain").

## 2026-12-08: open items close-out plan (Lemay, Desk cards q-closeout-1 to 5)

The plan: https://claude.ai/artifact/SYFboEN6z6bXy68HnisVe2. Her answers, reconciled with the social studies sections
card (q-ss-sections) the same day; where both asked, the social studies card's answer is the one applied.

- Credits: name the base texts' creators (CC BY 4.0), with the full list in one place only, the right place for the
  site's structure; the lead recommends where.
- Approach pages for science and social studies (L27): write them, without reopening or adding issues to done work.
- Students with disabilities, special education and far-below-grade (L54): take it up now, before section runs spread
  to three more subjects; the lead drafts options first.
- L166 and L167 move to a Roadmap ideas line and close; the Roadmap gets a fresh rewrite.
- Codex draft days (L105, L127, L161) are retired as drafts: each grade's section run writes and reads its days fresh;
  the drafts stay in git; L174, L175, L194, L195, L196 close with them.
- Who writes days (L63, L147): Codex writes the four core subjects' days where its tokens allow; work never slows to
  wait for tokens (Claude writes when Codex cannot). L147 closes.
- The answer-key eyeball closes (social studies K to 5 run on built keys).
- Issue #4 closes with a thank-you, reopened if Abi returns.
- PC: remove the four disabled scheduled tasks; check the held worktrees and reports for needed work before removing
  them (PC steps still need her typed OK in the PC thread).
- Rescue branches: check each for value; delete if none; if unknown, wait and check again later.
- The 16 "close now" items close. The 19 workable parked rows are worked serially, overdue reads first (L68, L104),
  then L158 before non-core unit plans, then the rest. L52, L55 and L183 are done now unless there is a good reason
  to wait. L89: she reads the row on its own Desk card (q-closeout-6).
- Health K body names (L89, card q-closeout-6): the row reads right as written (penis, vulva, breasts and bottom said
  once, plainly, words only; the teacher note; the family note's promise of a preview and a quiet opt-out). Lemay reads
  the family note when health K unit 1 writes it.
- Housekeeping (q-closeout-3), done 2026-12-08: issue #4 closed with thanks. The two rescue branches
  (lead/ss4-u03-keyread-rescue, lead/sci4-u03-keyread-rescue) hold no commit main lacks (0 ahead), so they have no
  value; the cloud cannot delete branches, so Lemay deletes them on GitHub.
- John Smith map U5AK: public domain with the license noted; credit the Leventhal Center; any printed crop names the
  1635 printing.
- Grade 3 day 159 packet B: the 2018 NPS photo of the Hayden House, chosen on the SS sections card (PR 686, confirmed
  public domain from the PC browser). The close-out card's portrait pick yields to it.
- Grade 2 day 91: a first digital entry on day 91 is practice and the child's next entry is scored; the two showing
  circles run in turn, not at once on one device.
- Grade 2 s01-E15/E17: the unit plan follows the keys (Colton, New York); new facts always replace old "unknowns".
- World Geography I offline map tool: build it. It goes on the Roadmap with a detailed requirements issue; the
  progression row's wording is switched when that issue closes.

## 2026-12-09: The tool collection is rebuilt around demand (Lemay, in the tool-rethink thread)

Source: the review "Rethinking the tool collection" (Claude Doc, 2026-12-08, per-tool tables in project files
tools-rethink/) and Lemay's answers in its thread, 2026-12-08 and 12-09.

- Foundation (Lemay: "Let's treat that as the foundation"): the per-topic catalog (about 800 tool folders and specs)
  stops being a build queue. It is a parts bin: nothing is deleted, live tools stay live, the mid-stage builds and
  specs wait until a brief pulls a part (an engine, art, a spec that becomes a challenge set). Why: of 1,937 days that
  name a tool, none names a catalog tool outside the retired grade 4 pilot; the catalog guessed topics before the
  curriculum existed.
- Six classes replace it, each pulled by a plan and joined by skill id: open instruments (deep on one idea, wide
  across grades, a simpler face per grade), science models, mechanic games, one plain practice engine, workbenches,
  and the Recess shelf. Fun goes inside the instruments (challenge sets) and on the Recess shelf, nothing in between.
- A real gap gets the cheapest fill that works: a challenge set or preset on an existing instrument, then a
  skill-keyed set in the practice engine, then a grade face or feature, and a new tool only when a plan marks the day
  key and none of those can do it. A skill with no tool is not a gap; a gap is a day print cannot serve.
- Order (Lemay: start fresh on the design, old work is a parts bin): (1) the instrument list from the curriculum
  alone, with a gate check; (2) a one-page brief per instrument, grade by grade, judged by the admission test;
  (3) open the parts bin per brief; (4) prove one of each class end to end with real days and children (the number
  line, one key science model, the practice engine, signing off Graph Studio); (5) scale only what passed, course by
  course at each course's finish. Step 1 is PR 703.
- The demand list does not wait for days to be done (Lemay asked; the lead's answer stood): it exists now and grows
  as plans are written, so a day keeps its slot and runs on its paper path until the tool lands. Building still waits
  for a course's days (FOUNDATION section 6).
- Name check binds writers now, and the kit carries the Tools paragraph (Lemay, 2026-12-09, "yes to both"), with the
  condition "we aren't being too restrictive ... new tools can come in when needed". So the door is one row: a writer
  who needs an unlisted tool names it and adds a row to the course's tool-asks.csv; the gate reads asks as part of
  the list and only notes them; the lead adopts it into the list with one command (`instruments.py adopt <course>
  <instrument>`); only a name in neither file fails (a misspelling). Nothing is refused for being new.
- The "asks may be missing" units (data/plans/instrument-gaps.csv: 241 units, by strongest reason) are held for a
  deeper dive if the collection feels light (Lemay, 2026-12-09). Nothing reopens for them now.
- The review's other recommendations (outside free tools for light uses only, the six curiosities signed off first,
  the refusals list, the eight-point admission test and five-child play test, finishing about 10 mid-stage builds,
  rescoping the contract audit #121) are part of the foundation she accepted; each is confirmed when its step comes.

## 2026-12-09: The nine tool decisions (Lemay, Desk cards q-tools-1 to 3)

The review's nine decisions, answered on the Desk. Where these differ from the 2026-12-09 entry above (which took
the review's other recommendations as part of the foundation), these win.

1. The per-topic catalog as the build queue. Lemay asked whether it must be done now or done better once all units
   are written. Settled: the catalog stops being a queue now (that costs nothing; nothing builds from it), and the
   regrouping work itself (briefs, parts bin, proving one per class) waits until every core unit plan is written,
   so it works from the whole demand.
2. The instrument list and binding gate check now: yes.
3. Outside tools: a plan may name a free, account-free outside tool, but the plan is to reimagine it as our own and
   bring it into the site, so each named outside tool is also an ask.
4. Promoting the six curiosities that answer named asks: liked, but not now; decide with more data, after the units
   are written.
5. The practice engine: liked, but not "plain on purpose". Good design helps engagement and fun; the balance between
   design and distraction is found when it is prototyped. (The evidence warns against rewards as the reason to go
   on and decoration unrelated to the idea, not against good design.)
6. Refusals: not adopted, except no role play or simulation on hard history. PE and SEL may have student-facing
   tools, comprehension and vocabulary games are a real need, and tools may give feedback on writing or talk (the
   paragraph-building game is the model). Each tool still meets its course's frame (some limit screens today: an
   SEL frame says no student opens an account, an app or a real feed, so a tool there may need its frame changed
   first) and the offline tool contract.
7. The 153 built-but-not-live tools wait. Nothing is deleted until it is known to be useless or redundant.
8. The eight-point admission test: liked as a guide, not locked as criteria. No play test is required: there are
   no testers yet.
9. The contract audit (#121) covers only surviving tools: yes, but later, after more of the work above.
- Later the same evening (Lemay, in the project chat): the deeper tool work (the regrouping, the briefs and firm
  guidelines for tools, including the admission test and the class rules) waits until all unit plans are written,
  in every subject, not only the core four. The caveats above showed that more understanding is needed before the
  guidelines are scoped firmly. Until then only the instrument list and its open door run. This replaces "every core
  unit plan" in point 1.

## 2026-12-10: Arts final reads run automatically (Lemay, in the project chat)

- Arts and Music unit-plan final reads no longer wait for an ask. When a course's layer goes to `chain: final read`
  (Gemini's contributor reads passed), a Claude cloud session runs the trusted final read at once, as for every other
  subject, fixes the FIRMs, files the reads and opens the pull request with auto-merge, then reports when it is done.
- Why: the chain opens the next grade once the grade below waits only on its final read, so a late final read lets
  the next grade start before its lessons reach the writer brief (Media Arts, Theater and Dance K to 2 each had
  about 60 to 105 FIRM that the contributor reads missed).

## 2026-12-11: ELD baseline approved (Lemay, project chat)

- **ELD stage 3 gate passed.** After the cross-grade scope read and its fixes (docs/reviews/scope-group-eld-2026-12-11.md;
  PRs 885, 886), Lemay approved the baseline of the four ELD frames and scopes and sequences ("set that to green").
- **Wait on the stale banners** in the K-2 and 6-8 scopes while they are tracked (later.csv L201); the read's open
  notes are later.csv L202.

## 2026-12-11: ELD grade 9 narrate step raised (Lemay, Desk card in the project thread)

- **g9-la-narrate** moves from "a scene with one time shift" (flat against grade 8's flashback) to an order of events
  chosen for one named effect: a scene that holds back or reorders one event to build suspense, with a sentence that
  names what it does to the reader (RL.9-10.5; ELA e9-rl-structure-time). Reflective "looking back" leaves the LA row
  (grade 11's target) and stays in the SI recount. Carried into the 9-12 frame (Seams, unit 1, unit 13's retrieval)
  and scope unit 1 (days 1 to 24); full read of the grade 9 progression plus frame and scope deltas, all PASS
  (docs/reviews/progressions/stamp-read-eld-g9-narrate-prog-*). g10-la-narrate's "name an effect" wording is left
  for its own read (later.csv L202).

## 2026-12-11 and 12-12: The Codex waterfall run (Lemay, in the Codex push thread and on cards; logged 2026-12-12)

Logged late, in the continuity sweep of the planning docs; the rules are in COURSE-RUN.md ("The waterfall", stage 6)
and HANDOFF.md.

- **The waterfall** (Dec 11): one Codex lane per subject for unit plans and one for sections and days; each layer runs
  one grade behind the layer above (a grade's sections need its units and the next grade's units green; its days need
  its sections and the next grade's sections green). Max workers. During the run: no Gemini work, no Claude work
  beyond the planned final reads, the kit and foundation held still.
- **Keys after days** (Dec 11, kit 18): a unit's key read runs on its printed day pages after the days are written.
- **Core section plans open to Codex**, plus social studies grade 5 days (Dec 11).
- **Effort** (Dec 11, 22:13 MST): every Codex job on gpt-6.3-astra at high, not xhigh; high used about 30 percent
  less input on writing jobs with no worse work.
- **Day batches** (Dec 12): day jobs write 8 to 12 days (was 4 to 6), so the fixed setup of a job spreads over more
  days (PR #1106; queues made earlier keep their batches).
- **Non-core day hold** (Dec 12): the seven subjects outside the core four write sections but no data or days until
  the owner lifts the hold (PRs #1112, #1163). Why: days cost about 0.10 to 0.15 percent of a weekly pool each, so the
  pool goes to the core four's days first.
- **Soft stop** (Dec 12, 14:46 MST): all lanes stopped at 85 percent of the pool used, 15 percent saved. The
  post-session review and its four open calls: https://claude.ai/artifact/17DYmqHwM6PQzYt2MBMFEV.

## 2026-12-12: Continuity sweep answers (Lemay, in the docs sweep thread)

- **Signed-off days are not rewritten by lanes.** The waterfall's rewrite of science K was not intended (it came from
  the lane scripting); lanes skip signed-off days, which change only by the ripple rule (COURSE-RUN.md, "The
  waterfall").
- **One owner:** Cory Lemay is the owner's full name; "Cory" and "Lemay" in the records are the same person
  (AGENTS.md, top).
- **FOUNDATION 7.1 updated** to how reads work since 2026-12-03: a cold Claude final read turns a layer green, other
  models read as contributors.
- **Funding files leave the public repository:** docs/funding/ moved to the owner's PC archive
  (S:\CurioClass-archive\docs-funding-2026-12-12\, INDEX.csv); it stays in git history. site/funding.json stays
  public by design.

## 2026-12-12: Closeout answers before the reset (Lemay, in the project chat; logged 2026-12-13)

- **Stale branches go** if they are truly not needed: 12 branches, each already on main or with its PR closed, were
  deleted from the PC; their last commits are kept under `refs/backup/deleted-2026-12-12/` on the PC checkout.
- **The cheaper DATA and job-packet changes go in before the 2026-12-18 pool** ("no reason to wait"): PR #1255.
  This answers the first of the post-session review's four calls.
- **Days written in a hurry are kept and checked, not redone** (Lemay: "they still get checked"; yes to the plan):
  reads judge them; a day is rewritten only if it fails its read or its section changed under it. Courses with some
  days get only the missing ones (fill mode, PR #1256; replaces PR #1253).
- **ELA K: keep the lane's new version; the lane finishes it** (Desk card; PR #1259). Science K went back to its
  signed-off version (PR #1254).
- **Math K day 124** (the scope's open FIRM: the exit item the lane cut) stays with the math lane at the restart.
- **A post-session full review** once the run wraps up (Lemay, 21:46): the review at
  https://claude.ai/artifact/17DYmqHwM6PQzYt2MBMFEV.
- **Open lane pull requests at the stop** (2026-12-13): the section plans in the computer science and library lane
  PRs (#1139, #1072) merged through the closeout PR; their kindergarten day and data work stays on the lane branches
  under the non-core day hold. The ELA and math lane PRs (#1233, #1227) wait for the lanes to finish them.
- **The 75 percent marketing rule gets a denominator** (Claude, 2026-12-13, Astra cleanroom review; Lemay may
  override): "tools beyond 75 percent complete" lost its count when the catalog became a parts bin (2026-12-09). It now
  reads: at least 75 percent of the instruments the written days name (data/instruments.csv demand) are built.
  ROADMAP, HANDOFF and SITE-DESIGN changed in place. Same review: the accessibility page's WCAG 2.2 AA stands and the
  scanner and roadmap move up to it (they said 2.1).
- **DATA jobs: script first, Astra low for the rest** (Lemay, 2026-12-13, thread "Fix Astra review items and script
  day data"): a true script writes what the plans already fix (scripts/data_prefill.py: errors.csv from the unit
  register before Codex, default handbacks.csv rows after), and Codex DATA jobs run gpt-6.3-astra at low effort
  (codex_lane.py DATA_EFFORT, CURIO_DATA_EFFORT overrides). The rest of the pool before Dec 18 may be used however is
  best; the non-core day hold stays.

## 2026-12-14: The lesson day shape (Lemay, decision card in thread "Redesign the lesson day shape")

A grade 2 teacher reviewed the math grade 2 unit 1 drafts (2026-12-13): our days are mostly partner work, with no
whole-class "we do" and no solo practice; "independent practice is huge". Proposal and evidence:
https://claude.ai/artifact/DHN9qzqKNggMs6QMXmt8cX. Lemay approved it as recommended:

- **The shape** (docs/courses/LESSON-DAY.md, "The day shape"): Warm-up, Teach, Together (every child answers on a
  whiteboard), On your own (at least 25 percent of the day, 20 in K and grade 1, with a small group picked from the
  last exit), Partners, Exit ticket. Minutes are shares of the course's day. Alone before partners by default.
- **Sorted by evidence:** gradual release and all-student response are defaults (Rosenshine 2012); cheap
  whiteboards and daily-exit groups are defaults, the groups never fixed sets; her exact minutes became ranges; a
  simpler record sheet and an SS and ELA pairing for K to 5 are options for later; "exits over the unit test" is a
  note (both stay).
- **Rollout:** scripts/dayshape.py checks it, report-only everywhere (`dayshape.BINDING` empty). Math binds from
  grade 1 once grade 1's first unit passes in the shape; other subjects on Lemay's word, subject by subject. Math
  kindergarten (green on the old shape) is re-timed later in one pass. Grade 1 math day writing waits for its
  section plans to be re-timed. The kit carries the rule before the Codex pool reopens (2026-12-18).
- The first report (2026-12-14): of 1,614 written teaching days and 3,746 planned ones, almost all lack guided
  all-student practice or enough solo time by their wording, so this is a rewrite of parts, not a rename.

## 2026-12-14: The lesson day end state (Lemay, decision cards in thread "Refine day structure from research")

A Gemini Deep Research report on lesson day shape, combining subjects and a K to 5 full-day layer was reviewed
against the repository (https://claude.ai/artifact/F7fYBcw8oMmwSw1mRZVzog); Lemay liked its four recommendations and
asked for a whole end state, front-loaded ("fill in the blanks instead of full iterations"). Plan:
https://claude.ai/artifact/JunQ2EvzNfPqdxTnzX1C41. Lemay answered eleven cards, each as recommended:

1. **Role words plus `Show:` lines** are the binding form in every subject (twelve role words; a closed list of
   Show: words).
2. **The engine table** (docs/courses/ENGINES.md, 17 engines) is the end state; each engine is provisional until one
   proof section passes a cold read.
3. **A missing every-student check (I2) or solo floor (I3)** is FIRM on plans and days written under the engines,
   SOFT on those written before until their course's retrofit. Share ranges stay SOFT.
4. **Section and day lanes start on 2026-12-18 only if this kit is merged**; otherwise the pool goes to unit plans,
   data jobs and key reads.
5. **The non-core day hold stays** until each subject's engine is proven, subject by subject.
6. **Interleaving** (grade 3+ math, 1 or 2 earlier-unit items in On your own) is report-only first.
7. **`problem-first`** is allowed in math 6 to 12, at most 1 in 4 Understanding days a unit, never the default.
8. **Pairings** between subjects go in one shared file (data/plans/pairs.csv, to come), never in unit plans.
9. **The K to 5 week view** gets three fixed presets and a per-course day pointer, built after day pages show.
10. **Signed-off science K to 3 days are not renamed** now, unless the sample read finds real gaps there.
11. **The grade 2 teacher** is asked, kindly, to look at an ELA two-block day and a science run once proofs exist.

Then (same thread, 12:56 MST): "lock in a few hard gates where we do a full reassessment of this implementation".
ENGINES.md, "Reassessment gates": R1 proofs, R2 each subject's first two lane units, R3 the sample read before any
retrofit, R4 the teacher's review and one full grade; the work each names stops until Lemay says go.

## 2026-12-15: Gates R1 and R3 (Lemay, decision cards in thread "Refine day structure from research")

Reassessment: docs/reviews/day-engines/R1-R3-reassessment.md (proofs, cold read, 70-day sample read).

- **R1: "Go, with the rule changes."** The cold read's rule changes are in ENGINES.md (KIT-VERSION 20): `foundations`
  Rotation meets 2 or 3 groups by need for at least 10 minutes each; K1 `text` exits are shown by every child and
  partners say the frame before solo work; `investigation` groups have jobs and the explain day teaches from the
  class data; `sources` children hold the source they work alone on, with a true second source once a section.
  Engines stay provisional until R4.
- **Signed-off science K to 3: "Retrofit parts, then re-sign."** They take a triage class like any day; Lemay
  re-signs them after.
- **Owner calls (thread):** a rotating six heard never meets I2 or I4; a repair longer than the warm-up's 5 minutes
  goes to the small group.
- **ELA 3 to 5 Skills block: "Yes, as revised"** (after "Yes, expert check first"). Lemay called both a variant and a
  rewrite toward `foundations` partial and asked for the full solution. New `skills` engine (ENGINES.md; expert check
  docs/reviews/day-engines/skills-engine-3-5.md): warm-up (sentence combining twice a week, replacing the frames'
  grammar warm-ups), word study with boards and dictation, practice by need (catch-up group daily, partner
  repeated reading, the unit text set), a three-item exit; screens three times a year, not every unit. The grade 3
  to 5 frames' skills week is rewritten to it. Content to build: word-part sequence, daily words and dictation,
  exit items, weekly fluency passages, cold-read passages, a decoding survey, routine cards.


## 2026-12-14 to 12-16: The retrofit run (Lemay, in thread "Plan the Codex 3x push on the new model" and on cards; logged 2026-12-16)

Plan: https://claude.ai/artifact/BA82nBkEtsgwomKRzSzbkh. Rules now in COURSE-RUN.md ("The waterfall", "Retrofit
lanes", "The lanes") and ENGINES.md.

- **Retrofit first, then work forward** (Dec 14): the full deliverable, not only new work. Failing lane pull requests
  made under the old kit were closed (#1265, #1267, #1272, #1276, #1317). Full pre-approval to launch on the PC once
  ready.
- **One retrofit lane per course** (Dec 14), Claude reading at most two units per reader, many readers in parallel.
  R3 cleared per subject after the first two units read (`r3:retro-<subject>`).
- **Proof reads filed as final; R2 go for science and social studies; `proof:` go for all seven non-core subjects**
  (Dec 15, cards: "Yes, go"). Social studies 5 unit 5: add the D2.His items, R75 exits, D1.1 practised but not
  assessed (as recommended).
- **Fix the chain lock** (Dec 15, card): a layer above that the same pull request turns green with its own new passing
  final read counts as green for the layers below (PR #1646; AGENTS.md, "The lock"). Follow-up PR #1660: a final read
  already on main for the head text counts too.
- **Math grade 1: "Land 1-146, Codex finishes"** (Dec 15, card): Claude's days 1 to 150 merged (PR #1322); the math
  lane writes unit 8 and runs the keys. The eight `unit/math-grade-1-u*` claim branches were deleted on the owner's
  typed word.
- **Stop all lanes but math** (Dec 15, 22:35 MST): math runs down to a 1 percent soft floor; the other 38 lane tasks
  are disabled with their definitions saved and restart only on purpose. Keep the scripts that work.
- **PE and health K to 2 marking words** (2026-12-16): switched to the kit's "shown, shown with help, not yet seen"
  (the middle mark: seen on some tries, or only after a cue) in the frames, scopes, days.csv and unit plans, so every
  K to 2 subject uses one scale (PR #1671). Lower layers align at their next edit.
- **Science K to 3 re-signed off** (2026-12-16, on Lemay's pre-approval) after their retrofit final reads (PR #1670).
- **Open, waiting on the owner:** the R2 go for math and ELA.
- **Final reads from the PC count the same as the cloud** (Cory, 2026-12-16: "it should not matter if I use Claude in
  the cloud or on the PC"). `chain.py trust` also accepts commits signed with a key in data/trust/allowed_signers (as
  it stands on the base); the PC key is used only by the `S:\CurioClass\_work\claude` worktree, never by a lane
  (AGENTS.md, "The lock"; FINAL-READS.md). The read briefs move from the cloud project's shared files into the repo.
- **Arts final-read open items** (Cory, 2026-12-17, chat picks; reviews/arts-final-reads-open-items-2026-12-17.md):
  visual arts K to 2 unit 7: the frame, scope and day 103 say "a vessel (a jar or a plate)" and the plan keeps the
  Martinez plate. Music 6 to 8 unit 12: check the Ministry of Education lesson page in a browser; if it gives no clap,
  the frame and day 181 allow a steady-beat clap the class adds. Kehinde Wiley is swapped out of visual arts 6 to 8
  unit 9. Where no open copy exists, a reputable museum, library, festival or reference page with description and
  stills counts; swap only works with no such page. Dance 6 to 8 unit 9 drops the second site dance. The ten sections
  over 15 days split at natural breaks. Claude makes all the frame, days.csv and unit day-list fixes now (measured:
  about 12M subagent tokens, about 11M of it the re-reads Claude owes either way), then re-greens each node.
- **Pool work before 2026-12-21** (Cory, 2026-12-17): besides the arts fixes, ELA 4 days 74 to 80, SEL's re-green
  with library grade 1 job 021, and the L68 sensitivity read. ELD K to 2 talk tasks and the PE and health tidy-up wait
  for their next edit.
- **ASL stays paused** (Cory, 2026-12-17, L93): no reader yet, so no ASL progression, scope or page is written.
- **Spanish family notes** (Cory, 2026-12-17, L48): never machine-only; the English note ships and the Spanish one
  says coming soon until a qualified reader checks a batch.
- **Work files stay in S:\CurioClass; delete again** (Cory, 2026-12-17): temporary files go in `_scratch/<task>-<date>/`,
  not a temp folder or session scratchpad; `_scratch/` folders over 14 days old are deleted. Archiving instead of
  deleting was a cloud-session workaround and has ended: delete what is surely not needed (AGENTS.md).
- **D1.1 importance in social studies 5 units 6, 8, 9** (Cory, 2026-12-18, L208: drop it only where it is assessed elsewhere, otherwise keep the rigor): units 8 and 9 already assess it, by end-check observations on days 113 and 127 (s08-X113a, s08-X113b, s09-X127), so they keep it and their unit plans now name those items in the assessment table. Unit 6 is practiced, not assessed (day 80 exit), as unit 5; D1.1 importance is end-assessed in units 1 to 4 and 7 to 10.
- **Stage 4 units review and gate retired** (Lemay, 2026-12-18): the board's subject-wide "Units review" and "Cold read, then owner approval" cards are gone for every subject. Unit plans change during section and day work, so a subject-wide snapshot goes stale; ladder ownership lives in the progressions and scopes, which have their own cross-grade reads. Each unit plan's own final read is its gate and now checks what the grade below teaches (docs/pipeline/kits/unit-read.md, item 7; COURSE-RUN.md stage 4).
- **In-lane contributor reads and day rewrites** (Lemay, 2026-12-19: "I think we should do all the fixes"; built by the lead): two lane switches, off by default. `CURIO_LANE_READS` runs the Codex contributor read in the lane after each section is written, with one fix round and one re-read on a FAIL; a core course's PASS is filed as its report only, never stamped, so a lane never turns a node green without a Claude read. `CURIO_DAY_REWRITE` rewrites written days whose section plan or rows changed after they were written, outside the ahead cap (docs/COURSE-RUN.md, "The lanes").
- **Lane jobs keep held pages** (Lemay, 2026-12-20: "Protect passed pages"; built by the lead): a CLEANUP job and the key prep fix never change a page a read holds, since each rewrite forces a Claude re-read. The runner puts such edits back to HEAD before the commit and keeps the job's version, committed with the job, in docs/reviews/<course>/held-proposals.csv and held-proposals/*.patch; scope cells kept by keep_scope are listed in docs/reviews/<course>/scope-proposals.csv too. A pass after the run applies or drops each one (docs/COURSE-RUN.md, "The lanes").
- **Codex read loops before Claude's final read** (Lemay, 2026-12-20; built by the lead): to make each Claude final read outside math and ELA go further, three lane switches, off by default: `CURIO_FIX_ROUNDS` (fix rounds with a cold re-read until clean, stopping when a round changes nothing or its FIRM count does not drop), a reads-only lane (`build/lanes/<lane>/READS_ONLY`) that runs only that loop over its courses' sections that are not green, and `CURIO_AHEAD_GREEN_PARENT` (no ahead cap under a unit a Claude read holds). Contributor reads stay non-final. scripts/firstpass.py measures the Claude first-pass rate (docs/COURSE-RUN.md, "The lanes").
- **Accessibility scan skips tools, Curiosities and Recess for now** (Cory, 2026-12-20): they have not been worked
  yet; `scripts/a11y/scan.mjs` EXEMPT_PREFIXES drops /tools/ and /recess/, and later.csv L212 brings them back with
  the Beat Lab target-size fix when their pass starts.
- **A Codex pass counts as final in the side subjects** (Cory, 2026-12-21: "Yes the codex pass can count as long as it's
  marked. Fix all the real faults."): computer science, health and PE, library, SEL, ELD and CTE (not math, ELA,
  science, social studies or arts). `chain.py carry --codex` records it as a final row of kind `codex`, never shown
  as a Claude read (AGENTS.md, "Course chain"); Claude sample reads per subject follow (later.csv L220). Landed the
  lane pull requests whose chain lock refused only for want of a final read.
- **Unread side sections cut so their lane PRs land** (Cory, 2026-12-21, option A: "Cut those 8 sections and their
  days for now"): PE K to 2 sections 10.1, 11.1, 12.1 and 14.1 and health 3 to 5 sections 1.1 and 2.1 and K to 2
  9.1 and 11.1 had no passing read, so they and their days came out of PRs #1580 and #1839, kept on
  `hold/physical-education-uncut-2026-12-21` and `hold/health-uncut-2026-12-21`; restored after the Codex reset
  (later.csv L221). ELD #1581 stays open on its lane instead of being cut (L222).
- **The ELA needs-text rule stays** (Cory, 2026-12-21, option B): at least 80 percent of a grade's questions must
  need the text, spelling and talk items included; ELA grades 4 and 5 items are rewritten after the reset before PR
  #1652 lands (later.csv L224). Leaving those item kinds out of the count was the alternative not taken.
- **The forward plan** (Cory, 2026-12-21, in chat after the cleanroom review: "you now own this project", then "lets go
  ahead and write it all up"): docs/pipeline/shared/plan-docs/2026-12-22-forward-plan.md, phased in ROADMAP "The way
  forward". New lesson days do not pause; they get about half of each pool, because unused tokens are lost. The review
  had advised a pause until classroom results.
- **Tools are open again** (Cory, 2026-12-21): "that entire premise is open for change and no rules are firm". He wants
  visual tools that go with lessons, serve teachers, parents, homeschoolers and tutors, are at least semi-fun, and are
  high quality in content and graphics. A full study comes first; nothing is built, removed or reshaped until he
  approves a design. This suspends the 2026-12-09 build order (ROADMAP Track 1).
- **Two marketing gates** (Cory, 2026-12-21): tools may be promoted once the study names the ones that fit any design.
  Courses keep the older rule. This changes the 2026-11-24 rule for tools only.
- **Backlog section A** (the lead, 2026-12-21, delegated owner calls): the picks are in HANDOFF "Next steps".
- **Correction, grade 4 math sub-ready days** (the lead, 2026-12-22, L42): one per unit and 9 units, so 9 a year. The
  2026-11-12 naming entry's 18 is wrong; the glossary was right.
- **Tool building waits for the unit plans** (Cory, 2026-12-22: "yes, keep tool building paused until the unit plans are
  written"): keeps the 2026-12-09 wait. The other open picks in the combined tools study (lead/push-tools) are not answered.
- **Math grade 2 unit 1 stays held** (Cory, 2026-12-22): until the teacher reader answers on the second draft; her
  comments may come in over the next few days (later.csv L213).
- **An answer given away fails a page read** (the lead, 2026-12-22): carries the key-read bar of 2026-12-08 into page
  reads (AGENTS.md, "What a read fails on"). SEL K to 2 and a health K to 2 sample had passed page reads with it, and
  most side subjects have had no blind key read to catch it.
- **Answer keys before new units** (Cory, 2026-12-22: "please implement all your improvements and recommendations"): a
  stream finishes the units it has started, then clears its answer keys before starting more. Narrows the 2026-12-11
  rule that days do not wait for keys. A grade can land with keys open but is not called done.
- **A Codex pass is final for landing only** (Cory, same answer): narrows the 2026-12-21 rule; the key pass decides done.
- **Use the pool well by the reset, not quickly** (Cory, same answer): replaces the pace set earlier the same day.
- **PE K to 2 frame, unit 10 check** (the lead, 2026-12-22): about five minutes a group, the others stepping on personal
  spots in view, as an exception to two to three minutes with stations. Two readers found the shorter time cannot hold
  the unit's three tasks for five children, and no loose balls is easier for one adult to supervise.
- **Course check days need their own key read** (the lead, 2026-12-22): a unit's key pass does not cover check questions
  given on days that belong to no unit. About 1,250 of 1,720 had no read. They are read with `keyread.py pack <course> C`,
  `keyread.py count` now shows them, and a course is not called done while any is unread. Found by the side stream.
- **Two old photographs, kindergarten social studies unit 4** (Cory, 2026-12-22, card q-ssk-photos-1): yes to one file
  each from the Library of Congress. Both are saved, under 0.3 MB. The Canned Goods key named shelves the picture does not
  show, so a key about a picture is not passed until its reader has seen the picture.
- **PE and arts marking words** (Cory, 2026-12-22, card q-pe-mark-words-1): the PE progression notes for kindergarten to
  grade 2 change to "shown, shown with help or not yet seen", nothing else in them. The card counted 5 rows; there are 6.
  Done with the next edit that reopens the PE scope (L240). The arts rows stay as they are for now.
- **Units not written yet are skipped by plan.py** (the lead, 2026-12-22): a unit is skipped only when it has no
  parts.csv row, every items.csv row it has is a readiness question, and it has no day page. The last day of a unit
  gives readiness questions for the next, which made every day of the unwritten unit fail as "no exit question".
- **Opus writes, Sonnet fixes** (the lead, 2026-12-22, on Cory's test): on new days, Opus left about 0.9 hard faults a
  day. Sonnet left about 1.8, and 2.6 in a second section with ten added checks in its brief. Sonnet applies a reader's
  exact list and does table and data edits. This replaces the plan to make Sonnet the main writer if it held up.
- **A key fix is finished only when the pages it edited are reread** (the lead, 2026-12-22): PR 1892 landed key fixes on
  pages whose small-change reads had not been filed, so 244 pages went back to "changed since read" and the dashboard fell.
- **No train carries a written day with no read on file** (the lead, 2026-12-22): ten World Geography I days had only a
  section read filed. The changed-page count misses such a page, so both lists are checked before a train opens.
- **Marking after class** (the lead, 2026-12-22; Cory approved fixing ELA grade 4): about 15 minutes on an ordinary day for
  thirty children. Scored long writing may take more; its marking is spread over evenings and the page says how long.
  What a check shows is never cut to save minutes. All times are estimates until a teacher has tried them.
- **Main may reuse a pull request's gate run** (Cory, 2026-12-23): only when every file is identical, the run is green and
  under a day old, and it ran every gate. Otherwise every gate runs. Deploys upload only documents that changed (PR 1895).
- **What counts as an answer given away** (Cory, 2026-12-23: "Adopt the rule"): a hard fault only when the child can copy
  the answer to that same question, or it was just said. On a daily check with a new example or situation, notes, a class
  model or a definition in view is a small point and never blocks a grade. Unit and course checks: notes away unless the
  page says otherwise. Narrows the 2026-12-22 entry above. No retroactive work (Cory, same day): passed pages and keys
  stand, and "put it away" lines already printed stay.
- **Words a child reads** (Cory, 2026-12-14; written into the rules 2026-12-23): the K-2 "invented for practice" wording,
  stems in a child's words, pieces named by title and a quick record beside the full one. The rule text sat in draft PR
  1324 and never landed, though the build and grade 2 unit 1 followed it. LESSON-DAY.md "Words a child reads". New and
  next-edited pages only.
- **The next Codex push** (Lemay, 2026-12-24): Codex writes and Claude gives the final reads beside it, until Claude's weekly
  pool reaches 92 percent, so little waits and Codex learns from the reads as it goes. Starts only on Lemay's word.
- **Brain Breaks shelf** (Lemay, 2026-12-25: "build the container and make them live, I'll check them there"): 60 short
  classroom resets at /closet/brain-breaks/, by grade band and kind. Break Box keeps its name for now. Rules and next
  steps: SUPPLY-CLOSET-PLAN.md, Brain Breaks.
- **What counts toward the reading limit** (Lemay, 2026-12-26: "Split long days"): only what a student must read alone.
  Text read aloud by the teacher does not count. The limits stay as they are; a day over its limit becomes two lessons.
  Home: LESSON-DAY.md, the student page row. Passed days are not reopened (L302).
- **Spoken answers in K to 2 computer science** (Lemay, 2026-12-26: "Pictures, then listen"): every child answers alone in
  pictures, the scored record, then tells a partner. The teacher privately hears any child whose picture is unclear.
  For days where one adult cannot hear all thirty. Homes: each course's frame.md, Evidence; kit/lessons.txt 30.
- **Fewer pull requests from the lanes** (Lemay, 2026-12-26: "Yes please"): lanes still push their own branches after every
  job, but open no pull requests. The lead checks the finished lanes and merges them in one pull request about every three
  hours, leaving out any lane with a problem and merging early a piece another lane waits for. Homes: scripts/lane_batch.py,
  HANDOFF.md, "How work lands".

## 2026-12-26, the combined path for Codex lessons

Lemay: "yes, try the new combined version on the next four sections. then check the results. if the results are positive, implement to all lanes."

- **The path.** Codex writes. The same agent checks its days for the common faults, then shows its work (`docs/pipeline/shared/curriculum/lane-reads/SELF.md`). A new agent reads and fixes what it found. Another new agent confirms, with two fix rounds at most. Claude does the final read, makes the small fixes and sends large ones back.
- **The switch.** `combined.txt` beside the lane worktrees: `trial 4` now, `all` for every lane.
- **Pass marks, set before the trial.** (1) The first fresh Codex read finds at most 1.0 serious fault a day of lessons; 15 sections read on December 26 averaged 1.4 (85 faults in 62 days). (2) Claude's final read finds fewer than 6 a section, the count for US History 1.3. (3) At least three of the four are clear, or down to one fault, after two fix rounds. (4) The Codex pool used for each day of lessons does not rise much. It rolls out when 1 and 2 hold and 3 and 4 are no worse than before.

## 2026-12-26, one size test on statistics

Lemay asked for a one-time test of how large a lane's jobs can be, on the statistics sections and days. The lesson job stopped at the ledger gate: 12 ideas it builds on are planned only in Algebra I, Algebra II, Geometry and math grade 6. Asked whether to skip that rule once for the test, Lemay: "Yes, we can do the other half of the test".

- **What it covers.** Statistics days 1 to 17, once. The gate itself is unchanged and stays closed for every other day and course.
- **Where the lessons go.** They stay on `lane/statistics` and are not merged or published. Before any of them are used, they are checked against the earlier courses' written lessons.

## 2026-12-26, a novel is held by minutes, not by the page cap

Lead's reading of two rules already in force, after a lane failed ELA grade 7 section 1.5 six times by counting the novella inside the 400-word page cap.

- **The page cap** (LESSON-DAY.md) covers the page, sheets, slips and questions one student reads alone.
- **A novel or other long class text** is held by "Reading fits the minutes" in the course's DEFAULTS.md, about 120 words a minute, inside the day's own parts.
- Neither limit changes. A day whose reading does not fit its minutes still fails.

## 2026-12-26: The combined path trial missed its marks and stays off (the lead, by the pass marks Lemay approved)

The trial gave each writing job two self-check passes, had the first fresh reader fix what it found, and allowed two fix
rounds before the final read. The first four sections are read: library 3 section 4.1, World History I 5.1 and 5.2, and
math 5 section 10.1 (16 days).

| Mark, fixed beforehand | Result | Met |
|---|---|---|
| First fresh read: at most 1.0 serious fault a day | 25 in 16 days, 1.6 (1.4 before the trial) | No |
| Final read finds fewer than 6 a section | 8, 8, 9 and 5, average 7.5 (6.2 before, over 17 sections) | No |
| At least 3 of 4 down to one fault after two fix rounds | 1 of 4 for certain; math had 1 or 2 left, by reader | No |
| Codex tokens per day of lessons about the same | Writing took about 2.3 million a day; jobs of 12 days or fewer took 1.5 to 2.0 | No |

**Decision:** the regular path stays: up to five fix rounds, each checked by a new reader. Two sections already in their
trial fix rounds finish that way; the two not yet started go back to the regular path. Four sections are a small sample,
and the trial sections had fewer fix rounds before the final read, so this shows no gain, not proof of harm.

## 2026-12-27: Three narrow first readers, and courses others wait for write first

Lemay: "please make any improvements needed for what didnt go so well."

- **What went wrong.** In the push of December 26, one general Codex reader passed 12 of 80 sections in up to six rounds,
  and Claude's reads still found 6 to 9 serious faults in most sections. Sorted, 748 faults fall mostly into three kinds:
  minutes that do not fit or leave students idle, answers given away, and promises one page makes and another drops.
- **The change.** The first Codex read of a section is now three readers at once, one for each kind
  (`docs/pipeline/shared/curriculum/lane-reads/FOCUS.md`, switch `CURIO_NARROW_READS`). The reads after a fix stay one
  general reader, with three fix rounds in place of five. Claude's final read does not change.
- **The test first.** On World Geography II section 2.2, which the general reader had passed, the three found 7 of the 8
  faults Claude's final read had found. They also overcalled, so each kind now has a fair limit. One section is a small test.
- **Pass marks.** On the first four sections read this way, Claude's final read should find fewer than 5 a section (6.2
  before). If not, the lanes go back to the old path.
- **Order.** Math grade 6 and biology hold six later courses back, and in-lane reads took most of a lane's time. Those
  two write straight through first; their in-lane reads run after. Nothing of theirs is final without Claude's read.
- **Brain Breaks tripled** (Lemay, 2026-12-27: "let's triple the count in all areas please"): 180 cards, nine for each kind and
  grade band. SUPPLY-CLOSET-PLAN.md, Brain Breaks.
- **Three fix rounds stay** (Lemay, 2026-12-27: "Keep the codex three fix rounds"). The lead had thought of cutting them to one
  because the later rounds clear few faults. Not done.

## 2026-12-27: The three narrow first readers stay (Lemay: "Keep the new checks")

- **What the test showed.** Nine sections, 47 days, went through the narrow readers. Claude's final reads still found 68 serious
  faults, about 1.4 a day and more than 5 a section, so the pass mark set beforehand was missed.
- **Why they stay anyway.** The older figure, about 0.9 a day, came from earlier reads that look to have been less strict. One
  section on the old checks, read the same evening (ELA grade 7 section 2.2, 4 days), had 6, or 1.5 a day. One section is a
  small sample, so neither way is shown to be better. The new checks use three fix rounds where the old use up to five.
- **What does not change.** Three fix rounds, and Claude's full final read of every section. Each fix round now also hands Codex
  the faults the lesson script finds.

## 2026-12-27: A second set for the narrow first readers (Lemay: "lets try another set of the new stuff")

- **The set.** The next four sections that finish their Codex checks with the narrow readers, in a lane that already held the
  change handing script faults to each fix round before the section's last fix round. PE section 18.1 does not count: its
  fix rounds ran before that change.
- **The mark, set beforehand.** Counted per lesson, since sections run from 2 to 12: at most 1.0 serious fault a lesson at
  Claude's final read (first set 1.4). A result above that means the checks are not improving and the lead proposes the
  next change. The new checks stay on in either case.

## 2026-12-27: One last Codex fix after its last check (Lemay: "yes. please add that final Codex fix for all the lanes?")

- **The second set's result.** Four sections, 14 lessons (World History I 6.2, civics 3.2, World History II 2.3, SEL 11.2): 21
  serious faults at Claude's final read, 1.5 a lesson, so the mark of 1.0 set beforehand was missed.
- **Why this change.** Codex's own last check had already named 10 of the 21, but the three fix rounds were used up, so they
  reached Claude unfixed. The other 11 come to about 0.8 a lesson.
- **The change.** When the loop ends on a failed check, Codex fixes what that check found, with no Codex check after it.
  Three fix rounds stay; this comes after them. Claude's full final read of every section stays, and now also reads the last fixes.
- **Where.** On for every lane by default in scripts/codex_lane.py (CURIO_LAST_FIX=0 turns it off). Paused lanes take it when
  they restart.

## 2026-12-28: marking time on heavy days, every course (Lemay: "Yes, that sounds good")

- **The question.** Plans allow about 15 minutes of marking a day; some written days honestly need 30 to 120, a few 3 to 4 hours.
- **The decision.** Keep the student work. The teacher marks only the key questions closely, sorts or spot-checks the rest,
  spreads it over several days, and the page prints the honest time. End-of-unit check questions stay marked in full.
- **Where.** docs/pipeline/kit/voice.txt point 6 and AGENTS.md. Days already written come over at their next pass (later.csv L317).

## 2026-12-29: records settled at the reset (lead, from what happened)

- **Final reads in the side subjects.** Since the push of 2026-12-25 every section in every subject gets Claude's final read.
  This ends the 2026-12-21 and 12-22 practice of landing side subjects on a Codex pass.
- **Keys and new units.** During the push, lanes write ahead and the key reads follow. No unit is called done until they pass.
- **The 2026-12-21 picks** (marking in ELA 5 unit 4 and social studies 5, Respond and rehearsal days) now live in
  docs/COURSE-RUN.md, stage 6.
- **The daily pool** (Lemay, 2026-12-28): Codex refills at 16:00 MST each day through 2026-12-31, and each day's pool is used
  by then. At the end of a pool, one job at a time, picked by hand for its value.
- **The reset** (Lemay, 2026-12-29): after a long stretch, run docs/RESET-CHECKLIST.md.

## 2026-12-29: Arts and Music rebuilt from the top (Lemay: "this is now the new firm path")

- **The new program replaces the 20 band courses:** 51 courses (docs/courses/arts/PROGRAM.md). K to 5 is music and visual
  art. Drama and dance in K to 5 are optional ("Make them optional"), because few elementary schools teach them.
- **The page test:** where an adult with no arts training cannot teach something well from our pages and recordings, the
  course is made smaller or left out, and the site says so. The course is downgraded, never the subject.
- **Partial standards coverage is allowed in the arts and always stated:** each standard of a course's grade is checked,
  taught in part, or not taught with a reason. This replaces the rule that an arts course teaches every standard of its
  grade.
- **Old arts work is scrap.** It is kept on the branch `archive/arts-20-courses-2026-12-29`, off the live path. Anything
  reused gets a complete new read with the new framing and context; no old sign-off carries over.
- **Not decided:** paying for recordings, outside readers and a classroom trial (later.csv L326).
- Replaces, for the arts only: the band courses, the four high school levels, the pilots (Music K to 2, visual arts K to 2),
  and every earlier answer about an old arts course.

## 2026-12-29: Band, orchestra and choir stay light (Lemay: "i agree to keeping them light")

- **Why:** a page cannot fix a bow hold or a mouth position, tune an instrument, or hear a choir blend.
- **What they are:** companions, not courses. Band, orchestra and choir students get about 24 practice cards a year beside
  a director; singers also have Sing Together, 20 lessons. Lighter in scope, never in quality: the same checks apply.
- **Drama and dance** are full courses from grade 6, and optional sets in K to 5.

## 2026-12-29: Sing Together is a companion course (Lemay: "as a companion course is fine")

- Sing Together and the band, orchestra and choir cards are the companion group. The new arts setup is approved overall.
- **How they show** on the site and the dashboard: a general answer is saved, details later (later.csv L329).

## 2026-12-30: Arts and music prework marked complete (Lemay: "Yes")

- Small repairs, a fresh Claude re-read, then done. Codex was used up and took no part in the re-read.
- **Portfolio Year entry** (the lead's wording, shown to Lemay; can still change): two finished high school arts courses, normally one of them a first course in the student's own art. Sing Together and the companion cards do not count. The look at three pieces never keeps a student out.
- **Claimed less:** MA:Cn10.1.5b in Visual Art grade 5 is met in part, not in full.

## 2026-12-31: The next Codex run is core classes only (Lemay: "please only do the core classes")

- **Math, ELA, science and social studies** for the whole run. The other subjects stay stopped, even if core lanes run out of
  work; Lemay is asked before anything else opens. This replaces "core first, then the rest" (2026-12-30) for this run.
- **The run starts in a new session,** after the reset at 17:00 Pacific, and ends with the reset checklist.

## 2026-12-31, the early-work check (Lemay, in the app)

- **Carried work is dated against the standards it is scored on.** The day skeleton stopped scored work made on the day any
  standard of the assessment started. It now counts the standards of the items that score the work, and every standard when
  the items do not settle it. Lemay approved this for biology day 139, on the condition that real early cases still stop. Over
  69 courses, 10 stops went, and the lead judged each of them false. The approval covers this one check.

## 2026-12-31: Two passages of the 1936 League appeal are printed (Lemay: "mark it approved to go in with our CC BY")

- World History II day 71 prints two short passages in Amharic, French and our English. The speech keeps its own credit and the
  sheet says it is not CC BY; the rest of the sheet is ours.

## 2027-01-01: Reading on test days and in new ELA passages is counted by time (Lemay: "Count them by time")

Asked how reading should be counted on test days, and for the new passage at the end of an ELA lesson. The option chosen:
"Treat tests and new ELA passages like novels: a slow reader must be able to read them and still finish the questions in
the minutes given. Any that don't fit get shortened or split. Ordinary pages keep the word limit."

- **It covers** test and check days, and ELA passages students have not seen. Nothing else. "Split long days" (2026-12-26)
  still holds for every ordinary day, career pathways day 13 included.
- **The paces are the lead's,** ours and untested: 60 words a minute in grade 3, 75 in grade 4, 85 in grade 5, 110 in grade
  6, 120 from grade 7. Kindergarten to grade 2 keep the word limit, because the teacher reads checks aloud.
- **Not started:** the time checks of written days it opens. They are listed in docs/reviews/owed-notes-2026-12-31.md.
- **Homes:** LESSON-DAY.md, "Tests and new passages are held by time"; each course's DEFAULTS.md; L302.

## 2027-01-01: One Codex fix round in place of three (Lemay: "this seems pretty straight forward that its a better process")

- **What the run showed.** Over about 60 core sections, the first check by three narrow readers found 11.2 serious faults a
  section. The two middle checks by one general reader found 2.1 and 1.5, then the three narrow readers found 6.5 in the
  same sections. The middle checks and their fixes took about 29 percent of the Codex pool.
- **The change.** Three narrow readers, a fix, the three narrow readers again, the last fix, then Claude's full final read.
  The two middle rounds are gone. This replaces "Three fix rounds stay" (2026-12-27).
- **No half-and-half test,** on Lemay's word. The lead still counts serious faults a lesson at the final read, 1.44 in this run,
  and says so if it rises.
- **Where.** `CURIO_FIX_ROUNDS=1` in the lane launchers; docs/COURSE-RUN.md.
