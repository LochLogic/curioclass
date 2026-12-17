# Mid-stage tools audit (153 tools: selfcheck 116, fix 20, artvoice 10, build 7)

Written 2026-12-08/09. Read-only audit of /home/user/curioclass. Scratch scripts and data: /tmp/toolaudit/mid_p1.py,
mid_same.py, mid_x.py, mid_digest.txt, mid_class.txt, mid_deep.txt.

## How this was done, and what it does not prove

- **Pass 1, all 153.** For each tool a script pulled the spec's "One idea" paragraph, the builder's own "Feel check"
  and "Flattest moment left" from tool.md, the mode ids, kit engines and counts of code features in src.html (canvas,
  rAF, score, round, drag, slider, textarea). I read all 153 digests. Basis column: **C** = I also read the function
  inventory and the bodies of the judging/simulation functions in src.html (34 tools; a targeted read, not every line);
  **R** = record only (spec + tool.md + feature counts), code not read (119 tools).
- **Pass 2, 32 tools** across every subject, chosen for the most promising and most suspicious kinds. Full rubric below.
- **Nothing was run.** No tool was opened in a browser. "Fun" is my estimate from the code and from the builder's own
  self-report, which is the most generous witness available: treat every fun score on an R row as an upper bound.
  No child, teacher or independent reviewer has played any of these (see stages, below).

## What the stages mean and how these were made

docs/BUILD-PLAN.md gives the order: Idea, Spec, **Build**, **Self-check** (the builder checks its own build), Refine
(three cold Claude lenses), **Fix**, Exit check, **Art and voice**, Finish check, Sign-off, Live. So:

- **selfcheck (116)**: built by Codex and reviewed only by Codex. Six steps short of live. No independent read.
- **build (7)**: built, not even self-checked. One of them, star-life-story, has an empty src.html and its record
  says "FAIL: no playable session exists".
- **fix (20)** and **artvoice (10)**: went through the Claude lens review and a fix round; artvoice also passed the
  exit check. These 30 are the only ones anyone other than the builder has judged.

Yes, they were batch-built by agents in waves. Specs were written by band agents from catalog lines
(docs/agents/BATCH-ARTS.md: four agents wrote 37 arts specs in one day; BATCH-W1 to W4, CS, G8, G11, SEL, BR likewise).
Builds were one fresh Codex chat per tool from docs/agents/CODEX-BUILD.md, starting from kit/starter/src.html (77
lines). data/tool-stages.csv dates the 153 records: 7 on 10-28, 2 on 10-29, 38 on 11-04, **105 on 11-09**, 1 on 11-24.
All of this predates FOUNDATION.md section 6 (11-11) and the curriculum. CODEX-BUILD.md was paused on 11-25.

## Sameness, measured

152 of 153 have a real src.html (41 to 472 kb, median 74 kb, median 49 named functions).

| Measure | Result |
|---|---|
| Uses the kit shell (kit:curio, Curio.init, window.__tool, #hint, Read / Motion / Sound buttons, allLines) | 152 / 152 |
| Has a setMode function and 2 to 4 mode tabs | 143 / 152; modes: 2 tabs 52, 3 tabs 62, 4 tabs 22 |
| Lines (25+ chars) of a tool that also occur in any other mid tool | median 4.5%, max 8.8% |
| Lines shared by 50 or more tools | 12 (all shell: script tag, viewport, mode group, the three header buttons, art credit) |
| Function-name overlap between two tools (Jaccard, 11,476 pairs) | median 0.037, 90th percentile 0.060, max 0.17; zero pairs above 0.3 |
| Same-family pairs | art-museum 0.10, ml-lab 0.09, dance 0.05, graphing 0.04, network 0.04, security 0.03, data-desk 0.02 |
| Mutates a score variable | 2 / 152 |
| lives 6, countdown timer 2, streak 4, stars awarded 2, a LEVELS array 3, a round counter 11 | |
| Any correct/wrong branch at all | 65 / 152 (42%) |
| Canvas 43, rAF loop 101, pointer drag 67, range slider 45, textarea for student writing 39 | |

**Tools following an identical intro, rounds, score, done loop: 0 of 152.** The closest thing to a round/score loop
(a round counter or score mutation) appears in 13, and those 13 share no code. The code is not cookie-cutter. There is
no shared quiz engine and nobody copied a sibling.

The sameness that does exist is one level up, in the brief that produced them:

1. **Same chrome.** Every tool is header + 2 to 4 mode tabs + stage + hint panel. Fine; that is the kit.
2. **Same session shape.** Nearly every spec is "one surprising idea, one authored scenario, a guided path through 2 to
   4 modes, ending in a personal record card". 39 put a writing box at the end. Stated session length tops out at 30 to
   50 minutes for 64 of the 80 specs that state one. These are single-use lessons in a box, not instruments.
3. **Same weakness, in the builders' own words.** 136 records have a "Flattest moment left". 49 of them (36%) name
   repetition or fixed content running out ("once all three fixed datasets are known, returning has limited replay
   value", "the fixed pool of 20 becomes familiar", "repeats the same mark/call rhythm"), and 22 name a reading or
   writing stretch. The standard reply is "adding X would exceed the spec".
4. **Same blind spot.** Not one was written against a day. None has predict-then-reveal as a rule, a printable record,
   reserved assessment cases, or "model output" labels, which is what every science TOOL-ASKS file asks for.

## 1. Kinds across the 153, by subject

| Subject | n | INSTRUMENT | MODEL | MECHANIC-GAME | SKINNED-QUIZ | STUDIO | EXPLORER | TEACHER-SHOW |
|---|---|---|---|---|---|---|---|---|
| arts | 58 | 5 | 7 | 10 | 1 | 18 | 7 | 10 |
| science | 27 | 5 | 21 | 1 | 0 | 0 | 0 | 0 |
| computer-science | 20 | 2 | 9 | 6 | 1 | 0 | 0 | 2 |
| math | 19 | 5 | 6 | 5 | 3 | 0 | 0 | 0 |
| ela | 9 | 2 | 0 | 2 | 2 | 1 | 2 | 0 |
| health-pe | 8 | 0 | 2 | 0 | 4 | 0 | 0 | 2 |
| library | 4 | 0 | 2 | 2 | 0 | 0 | 0 | 0 |
| social-studies | 4 | 1 | 3 | 0 | 0 | 0 | 0 | 0 |
| cte | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 |
| eld | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ALL | 153 | 21 | 52 | 26 | 11 | 19 | 10 | 14 |

MODEL 52 (34%), MECHANIC-GAME 26, INSTRUMENT 21, STUDIO 19, TEACHER-SHOW 14, SKINNED-QUIZ 11 (7%), EXPLORER 10.
Caveat: the rubric has no word for the commonest real shape here, a guided single-case investigation built on a small
model. Most of the 52 MODEL rows are that: a model you can only drive down one authored road. Truly open models are few
(pocket-universe, living-pond, span-and-spire, molecule-forge, medical-test-paradox, punnett-predictor, body-thermostat,
gas-law-lab, grid-operator, zipline-energy). Truly open instruments are fewer (algebra-tile-studio's mat,
box-plot-builder's Explore, data-table-builder, image-transformer, cipher-vault, equation-balancer's workbench).

Fun (my estimate; stingy on C rows, generous-by-necessity on R rows): 3 for 6 tools, 2 for 81, 1 for 65, 0 for 1 (unbuilt).

## 2. Is it cookie-cutter?

**No, not in the sense the owner fears, and that is the surprise of this audit.** There is no skinned-quiz factory here.
11 of 153 are closed-question tools, score variables barely exist, and the code overlap between any two tools is about
4%. Each tool has its own mechanic, and many have real engines: pairwise gravity (pocket-universe `accelerations`), a
stiffness-matrix truss solver with eigenmodes (span-and-spire `staticSolve`, `eigen`), a working rotor machine
(cipher-vault `step`, `enigma`), a line interpreter (code-kitchen `startRuntime`), a regression on the student's own
rows (gas-law-lab `fit`), sampled populations (punnett-predictor `breed`, medical-test-paradox `run`).

**But it is uniform in a way that matters more for the curriculum:** 153 bespoke, one-topic, 20 to 50 minute
experiences, each wanting art, voice, three lens reviews and a sign-off, and almost none shaped like what the days
ask for. Math days ask for a number line 258 times and a tape diagram 226 times; this set contains one number-line
tool, and it is a rounding coaster with a column-addition worksheet bolted on. The collection optimised for "a
different clever idea every time", which is the opposite failure from cookie-cutter and just as poor a fit: nothing
reusable, everything expensive.

Subject fit is the bluntest number: **93 of 153 (61%) are in subjects with no course and no tools column at all**
(arts 58, computer science 20, health-pe 8, library 4, cte 3). Only one mid tool is adopted by any plan (egg-carton-factory); one more is named and rejected (roller-coaster-rounding).

## 3. The 10 most worth finishing

Ranked by real demand first, quality second. "Finishing" means reworking to the ask, not just completing art and voice.

| # | Tool | Demand it meets | What finishing means |
|---|---|---|---|
| 1 | egg-carton-factory | math-4 TOOL-ASKS, key tool, days 2 to 5 (factors, primes, multiples; "array" 43 days) | Work the numbered asks in docs/courses/math-4/TOOL-ASKS.md; Rush cards "partly fit" |
| 2 | punnett-predictor | biology "Cross and meiosis" (days 80 to 88, key); science-grade-8 "Crosses over generations" (days 118, 119) | Predict before sampling, printable cross records, state the inheritance rule |
| 3 | bug-hunt | science-grade-8 "Selection over generations" (days 148 to 154, key); biology "Natural selection" (days 99 to 105) | Add the Run mode the ask describes: counts and denominators, separate runs, one cause at a time, untimed entry; keep the hunt as the hook |
| 4 | body-thermostat | biology "Body feedback" (days 4 to 8, key, spec only) | Add disturbance-size and response-strength controls, an amplifying loop for contrast |
| 5 | living-pond | biology "Energy pyramid and carbon reservoir" (days 48 to 54) and "Population model" (days 60 to 73); science 5 ecosystems | Predict-first, printable runs; it already tracks matter flows |
| 6 | box-plot-builder (with data-table-builder) | math instrument words: dot plot 44, box plot 18, histogram 14, bar graph 17 | Strip to the open Explore instrument on kit/data-desk.js; class enters its own data |
| 7 | algebra-tile-studio | area model 208, algebra tiles; equation balance 21 is a neighbor | Generalise the free mat; one instrument from arrays to completing the square |
| 8 | story-graphs (with launch-pad's flight) | graphing tool 137, coordinate plane 78, function table 38 | Keep the graph-read-back on kit/graphing.js; this is the seed of the graphing tool, not the tool |
| 9 | medical-test-paradox | simulation applet 25, tree diagram 9; algebra-ii s07 asks a simulation "that keeps the chance model visible beside every run" | Small: add the model-beside-run view and normal areas elsewhere |
| 10 | equation-balancer (then gas-law-lab) | chemistry course (no ask filed yet; chemistry's three asks are for tools that "do not exist") | Self-check has not even been run; cheap to finish, used all year |

Honourable mentions with a plausible home: roller-coaster-rounding (only as a donor of its NumberLine class to the
258-day number line), electromagnet-lab (physics "Coil and magnet" wants two different configurations; partly fits),
push-the-pumpkin and vibration-station (K and grade 1 science, where courses exist; skill ids not checked),
skate-park-angles (math-4 angles; not checked against the math-4 plan). I did not join to data/progressions skill ids;
the matches above rest on the TOOL-ASKS files and the instrument counts in CONTEXT.md.

Note what is absent from the top ten: all 58 arts tools. Several are the best-made things here (flipbook-studio,
city-skyline-studio, band-practice, storyboard-studio). They claim no course.

## 4. Families and engines worth harvesting

| Engine or asset | Where | Worth it? |
|---|---|---|
| kit/data-desk.js (58 kb): table, stats, dot plot, box, histogram, bins | box-plot-builder, data-table-builder, lunch-survey-cleanup, simulation-studio, energy-accountant | **Yes, first.** Direct line to the math stats instruments |
| kit/graphing.js (29 kb): plane, points, curves, playback | story-graphs, launch-pad, body-thermostat, half-life-dice, punnett-predictor, packaging-challenge, zipline-energy, work-rate-crew, rigid-motion-twins, water-shapes-earth | **Yes.** Base for graphing tool, coordinate plane, function table |
| NumberLine class (inline SVG) | roller-coaster-rounding | **Yes, lift it out.** No kit/number-line.js exists although docs/families/number-line.md does |
| Algebra tile mat and frame | algebra-tile-studio | Yes: area model |
| Gravity integrator with rewind | pocket-universe | Yes for physics "Orbit step model" (simplify to two bodies and a table) |
| Truss solver, buckling, modal shake | span-and-spire | Keep on the shelf; no demand yet |
| Pond matter/energy flow model | living-pond | Yes: biology units 4 and 5 |
| Molecule geometry library and matcher | molecule-forge | Yes if chemistry "Particle attraction" is built |
| kit/music-studio.js (14 kb) | cartoon-soundtrack-mixer, folk-song-arranger, cover-version-review, recorder-concert-rehearsal, music-history-radio | Small and sound; harvest only when a music course exists |
| kit/dance.js (82 kb) figure rig | 9 dance tools | Large investment, zero curriculum demand. Park |
| kit/stage.js (74 kb), kit/perspective.js (19 kb) | director-s-chair; city-skyline-studio | Park; perspective is the better of the two |
| kit/robot.js (28 kb) rule runner | traffic-light-coder | Park until a CS course exists |
| kit/security.js, network.js, ml-lab.js, fact-check.js (174 kb together) | 8 CS and library tools | Park. fact-check could serve ELA media literacy later |
| Painted art | 85 tools carry "Illustrations generated with OpenAI gpt-image, edited for Curio Class" | Reusable scene art; not checked for quality here |

There is no "sky" or "forces" engine in this slice (the list has one astronomy tool, unbuilt, and push-the-pumpkin).

## 5. What share to retire, and what would be lost

- **Retire outright: 10 of 153 (7%)**: star-life-story (never built; physics asks for a star life tool, so return it to
  spec against that ask), dancers-on-tour (its own record: "the specified visibility goal cannot be completed"),
  rules-referee, field-trip-slideshow, scarf-juggling-ladder, me-vs-the-counter, spot-the-ai, internet-journey,
  research-quest, workplace-scenarios. These are click-through stories, logs for an off-screen activity, or recall
  dressed as a booth. Loss: close to nothing.
- **Stop spending on, keep on disk: 113 (74%) SHELF.** This is the real decision. Each is six pipeline steps from live.
  Finishing them is a large cost for tools no day asks for. I would freeze them at their current stage, publish none
  as course tools, and let a later arts/CS/health course pull from the shelf by demand. A handful are good enough to
  finish as free-standing enrichment if the owner wants a showcase: flipbook-studio, pocket-universe, span-and-spire,
  molecule-forge, city-skyline-studio, band-practice, cipher-vault, code-kitchen, traffic-light-coder, illusion-lab.
- **Rework for real demand: 26 (17%)**, of which the ten above first. **Harvest: 3. Keep as is: 1.**

What would be lost if the 113 were deleted instead of shelved: about 8 MB of working, individually designed code, a
year of arts and CS enrichment that would be costly to recreate, and several engines. What is lost by shelving them:
only the sunk cost of pretending they are close to shipping. They are not: 116 have never been read by anyone but the
agent that wrote them.

## Other findings worth a line

- blend-bakery's phoneme playback is synthesized tones (`PHONEME_FREQ`, `Curio.tone`) until voice is recorded. A
  phonics tool cannot be judged, or used, in that state.
- first-aid-responder, worry-size-sorter, safety-sweep-house and family-dance-night carry health or cultural claims
  that need a qualified human read before any use (BATCH-ARTS-LOG already flags the dances).
- character-voice-booth and name-song-practice use the microphone; check against the contract's "no data collected".
- The three older-format tools (cipher-vault, living-pond, molecule-forge) have no "One idea" section in spec.md.
- Whole-tree text search of docs/courses, data/plans and courses for the 153 ids and titles found two real mentions:
  egg-carton-factory (key tool, fits) and roller-coaster-rounding, which the math-4 plan rejects
  (docs/courses/math-4/TOOL-ASKS.md line 319: "s09: does not fit; it covers 3.NBT.A.2 only in part"; s09.md line 76
  also calls it "spec only" although a 74 kb build exists). "Bus Stop" and "Near and Far" hits are ordinary phrases;
  act-it-out's one hit is the phrase, not the tool.

## Pass 2: full rubric on 32 tools (code read: function inventory and judging/simulation function bodies)

| Tool | Subj | Kind | Thinking forced? | Feedback | Fun | Distinct | Reuse | Verdict |
|---|---|---|---|---|---|---|---|---|
| egg-carton-factory | math 4 | MECHANIC-GAME | yes: you cannot seal a carton without finding a factor pair; `judge()` checks every pair found, primes vs composites with proof | WORLD (eggs re-pack) then MARK on Rush cards | 2 | OWN | a unit (factors, primes, multiples; arrays) | KEEP: the only mid tool a plan names (docs/courses/math-4/TOOL-ASKS.md: "Pack Station fits. Fill Line fits. The Rush cards partly fit") |
| algebra-tile-studio | math 9 | INSTRUMENT | yes: `check()` accepts only a closed rectangle whose edge product equals the card | WORLD (rectangle closes or leaves a gap) | 2 | OWN | strand: area model from grade 3 arrays to completing the square | REWORK into the general area-model/algebra-tile instrument (free mat already exists; drop the fixed cards as the only path) |
| box-plot-builder | math 6 | INSTRUMENT | yes in Explore (drag a dot, mean chases, median holds); Build is typed fields with per-field credit | WORLD in Explore, MARK in Build/report | 2 | OWN (data-desk engine) | strand: dot plot, box plot, histogram, grades 6 to Algebra I | REWORK: keep Explore and the kit/data-desk.js engine as the open stats instrument; let the class load its own data |
| story-graphs | math 8 | MECHANIC-GAME | yes: `checkSketch()` compares your sketch to the story and reads it back as words; two tries then shown | WORLD (your graph narrated) plus MARK dots | 2 | OWN (graphing engine) | a unit (qualitative graphs, slope/intercept) | REWORK toward the "graphing tool": the read-back is the asset; the 6-round ladder is disposable |
| launch-pad | math 9 | SKINNED-QUIZ | partly: `check()` walks fixed steps (write, height, method, coeff, discriminant, roots) and rejects each wrong field; flight only confirms | MARK per field, WORLD only at the end | 1 | OWN | one topic | REWORK or SHELF: a worksheet with a nice ending; the flight/graph link is the part worth keeping |
| roller-coaster-rounding | math 3 | INSTRUMENT then SKINNED-QUIZ | partly: track mode is rounding you can see (car rolls to nearest station); Line mode is `submit()` typed estimate plus column entry | WORLD on the track, MARK on columns | 1 | OWN (number-line family, no shared engine file) | strand if generalized: number line is the second most-named math instrument (258 days) | REWORK: harvest the SVG NumberLine class into a plain number-line instrument; retire the column-entry mode |
| medical-test-paradox | math 10 | MODEL | yes: predict first (locked), then `run()` samples N people with real rng and the four groups appear | WORLD | 2 | OWN | a unit (conditional probability; two-way tables, tree diagram) | REWORK lightly; best probability model in the set |
| image-transformer | math 12 | INSTRUMENT | yes: typed matrix moves the picture; wrong inverse plays its real product | WORLD | 2 | OWN | one unit, no course yet | SHELF |
| pocket-universe | science 6 | MODEL | yes: `accelerations()` is real pairwise gravity; orbits are found, not scripted | WORLD | 3 | OWN (super tool) | free play plus one unit | HARVEST/SHELF: physics TOOL-ASKS wants a two-body step table, not this; keep as Recess-grade enrichment and reuse the integrator |
| living-pond | science 5 | MODEL | yes: matter and energy flows per week (`advance()`), tracked atom walk | WORLD | 3 | OWN (super tool) | strand: grade 5 food webs to biology energy pyramid and population model | REWORK: nearest thing to biology's "Energy pyramid and carbon reservoir" and "Population model" asks; needs predict-first and printable runs |
| molecule-forge | science 7 | INSTRUMENT | yes: build by valence; `fitMatch()` aligns to a real geometry library | WORLD | 3 | OWN (super tool) | strand: MS molecules to chemistry structures | REWORK/HARVEST for chemistry "Particle attraction" structures |
| span-and-spire | science 8 | MODEL | yes: stiffness-matrix truss solve (`staticSolve`, `eigen`), buckling, resonance | WORLD | 3 | OWN (super tool) | engineering design days across 6 to 12 | HARVEST the solver; SHELF the tool (153 kb, no plan asks for it) |
| gas-law-lab | science 10 | MODEL | yes: student records rows, `fit()` runs a regression on their own points | WORLD | 2 | OWN | one unit | REWORK for chemistry gases; add the print path the asks require |
| punnett-predictor | science 9 | MODEL | yes: `breed(n)` samples gametes; ratio wanders then settles; chi-square on Mendel's counts | WORLD | 2 | OWN | biology unit 6, science 8 unit 5 | REWORK: direct match to "Cross and meiosis" (biology days 80 to 88) and "Crosses over generations" (science 8 days 118 to 119) |
| bug-hunt | science 8 | MECHANIC-GAME | yes: you are the selection pressure; breeding uses your survivors | WORLD | 3 | OWN | biology unit 7, science 8 unit 6 | REWORK: closest to "Selection over generations"; that ask wants numerator and denominator visible, separate runs, printable records, non-timed entry |
| body-thermostat | science 9 | MODEL | yes: `computeTrial()` integrates one rule; switching off sweating separates the traces | WORLD | 2 | OWN | biology unit 1 days 4 to 8 | REWORK: matches "Body feedback" (key tool, spec only) |
| equation-balancer | science 10 | INSTRUMENT | yes: coefficients only; subscript tap makes a different substance | WORLD (tallies, mass) plus level ticks | 2 | OWN | one unit, reused all year | REWORK/KEEP for chemistry; stage is only build (no self-check) |
| traffic-light-coder | CS 3 | MECHANIC-GAME | yes: rule order matters; `tickWorld()` simulates walkers and cars; report names the guilty rule | WORLD | 2 | OWN (robot engine) | one unit, no CS course | HARVEST kit/robot.js; SHELF |
| code-kitchen | CS 6-8 | MECHANIC-GAME | yes: an interpreter runs the student's lines; menu change counts edits | WORLD | 2 | OWN | one unit | SHELF |
| cipher-vault | CS 6-8 | INSTRUMENT | yes: real rotor stepping (`step`, `enigma`) | WORLD | 2 | OWN | enrichment | SHELF |
| phishing-spotter | CS 6-8 | SKINNED-QUIZ | partly: keep/report is a binary call; tapping the tell adds a reason; pool of 20 goes stale (builder's own note) | MARK (+2, clock) | 2 | OWN (security engine) | one topic | SHELF |
| flipbook-studio | arts 6-8 | STUDIO | yes: timing is the product | WORLD | 3 | OWN | any grade, open ended | SHELF (best studio in the set); also usable by science for motion |
| city-skyline-studio | arts 9-12 | STUDIO | yes: true camera; `scores()` grades six Find targets by closeness | WORLD, MARK in Find | 2 | OWN (perspective engine) | one unit | SHELF; harvest kit/perspective.js |
| band-practice | arts 6-8 | MECHANIC-GAME | yes: `judge()` pairs each tap to an expected note in ms | WORLD (trace) | 2 | OWN | music classes; no course | SHELF; needs a real latency check on school laptops (not checked) |
| theory-gym | arts 9-12 | SKINNED-QUIZ | partly: lens is a real instrument, but the 25 reps "can still be solved by cycling the exact fit counter" (tool.md) | MARK | 1 | OWN | one topic | SHELF, low priority |
| blend-bakery | ELA 1 | MECHANIC-GAME | yes in design (oven blends what you lined up), but `playPhonemeClip()` plays tones from PHONEME_FREQ, not speech sounds, until voice is recorded | WORLD | 2 | OWN | strand in K to 2 phonics | SHELF until real phoneme audio exists; a phonics tool with beeps teaches nothing |
| class-phone-call | ELA K-2 | SKINNED-QUIZ | partly: six question words, pick one per gap | MARK softened by Sam's reply | 1 | OWN | one topic | SHELF, low |
| fallacy-field-guide | ELA 10 | SKINNED-QUIZ | partly: mark words, name fallacy or release the fair lookalike; lookalikes are the good idea; rhythm repeats | MARK (Confirmed plate) | 1 | OWN | one unit | SHELF |
| first-aid-responder | health 9-12 | SKINNED-QUIZ | partly: ordering cards against a clock; CPR rate gauge is a real instrument | MARK (seconds, mistakes +5 s) | 1 | OWN | one topic | SHELF; needs medical review before any use |
| rules-referee | health 6-8 | SKINNED-QUIZ | no for the target (rules knowledge is recall); frame scrub is decoration around A to D | MARK | 1 | OWN | one topic | RETIRE |
| trade-island | soc st 12 | MODEL | yes: `checkCost()` makes you compute opportunity cost before the deal pays | WORLD (baskets) plus MARK on cost card | 2 | OWN | one unit | SHELF |
| keyword-fishing | library 3-5 | MECHANIC-GAME | yes: every word is a filter you watch work | WORLD | 2 | OWN | one topic | SHELF |

Loops for these 32 are in the main table. Every one is OWN: no tool in the deep sample has a near-identical sibling.

## Pass 1: all 153

Basis: C = code partly read, R = record only. Fun on R rows is an upper bound from the builder's self-report.

| Tool | Stage | Subject | Grade | Kind | Fun | Verdict | Basis | Loop |
|---|---|---|---|---|---|---|---|---|
| act-it-out | selfcheck | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Teacher taps Next through a folktale's beats while two halves of the room act; Swap, Freeze |
| algebra-tile-studio | selfcheck | math | 9 | INSTRUMENT | 2 | REWORK | C | Drag algebra tiles into a frame until the rectangle closes; edges read as factors |
| art-style-match | selfcheck | arts | 3-5 | MECHANIC-GAME | 2 | SHELF | R | Play visual "tell" cards until one style remains, then apply tells to own picture |
| art-through-time | selfcheck | arts | 6-8 | EXPLORER | 1 | SHELF | R | Pull threads between artworks and what caused them on a timeline |
| audience-talkback | selfcheck | arts | 3-5 | MODEL | 1 | SHELF | R | Flip costume/light/voice/music switches between two stagings, log which swap changed the feel |
| band-practice | selfcheck | arts | 6-8 | MECHANIC-GAME | 2 | SHELF | C | Tap one band part in time; a trace shows each hit in ms early or late; band drops out 4 bars |
| biased-bot | artvoice | computer-science | 4 | MODEL | 2 | SHELF | R | Run the lunch line, add training cards, watch which handwriting the model still misreads |
| biome-atlas | selfcheck | science | 12 | MODEL | 1 | SHELF | R | Read a station's climate, run a 5-question key, predict the biome, disturb it and watch succession |
| blend-bakery | selfcheck | ela | 1 | MECHANIC-GAME | 2 | SHELF | C | Line up sound jars; the oven blends whatever is on the tray into a word |
| body-thermostat | selfcheck | science | 9 | MODEL | 2 | REWORK | C | Set activity/air/humidity, switch a response off, run a trial, compare core-temperature traces |
| box-plot-builder | selfcheck | math | 6 | INSTRUMENT | 2 | REWORK | C | Drag one data dot and watch mean and median part; then build a box plot from ordered cards |
| brand-builder | selfcheck | arts | 9-12 | STUDIO | 2 | SHELF | R | Design a mark, then see it fail or survive at 16 px, one ink, dark shirt, newsprint |
| bug-hunt | selfcheck | science | 8 | MECHANIC-GAME | 3 | REWORK | C | Peck visible moths against the clock; survivors breed; bark darkens over 14 generations |
| bus-stop | fix | math | k | MECHANIC-GAME | 1 | REWORK | R | Fill a seat chart with counters as riders get on/off, then pick the matching number sentence |
| captain-s-choices | selfcheck | health-pe | 9-12 | MODEL | 1 | SHELF | R | Pick a captain's response at each scripted season event; dials and roster change |
| capture-the-flag | artvoice | computer-science | 9-12 | MECHANIC-GAME | 2 | SHELF | R | Solve 12 small security puzzles (decode, audit, read logs), then patch each hole |
| cartoon-soundtrack-mixer | selfcheck | arts | 3-5 | STUDIO | 2 | SHELF | R | Place cues on a timeline under a silent cartoon; swap moods live |
| cereal-ad-questions | selfcheck | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Class votes, strips music/pictures/words from an ad one at a time, re-votes; bars compare |
| character-voice-booth | selfcheck | arts | 3-5 | INSTRUMENT | 2 | SHELF | R | Say a line into the mic as different characters; compare voiceprints |
| choreography-board | selfcheck | arts | 6-8 | STUDIO | 2 | SHELF | R | Build 8-count phrases, apply one revision device, watch versions side by side |
| choreography-for-a-cause | selfcheck | arts | 9-12 | STUDIO | 1 | SHELF | R | Turn fact cards into motifs by rule, arrange, read model viewers' guesses, revise |
| cipher-vault | fix | computer-science | 6-8 | INSTRUMENT | 2 | SHELF | C | Set keys, rotors and plugs on working cipher machines and run tape through them |
| city-skyline-studio | fix | arts | 9-12 | STUDIO | 2 | SHELF | C | Move eye height/angle of a true 2-point camera, ink over guides; match six camera targets |
| class-phone-call | build | ela | k-2 | SKINNED-QUIZ | 1 | SHELF | C | Hear a sentence with a word lost to static, pick the question word that recovers it |
| cocoa-chain | selfcheck | social-studies | 5 | MODEL | 1 | SHELF | R | Step along six supply-chain stops, apply the 2023 rains, build a six-sentence explanation |
| code-kitchen | selfcheck | computer-science | 6-8 | MECHANIC-GAME | 2 | SHELF | C | Write recipe code line by line to cook orders; menu changes count how many edits you need |
| cooler-challenge | selfcheck | science | 6 | MODEL | 2 | SHELF | R | Layer a lunchbox wall, add ice packs, run the morning, read heat arrows and the curve |
| courtroom-statistics | selfcheck | math | 12 | MODEL | 1 | SHELF | R | Set alpha, read the evidence, stamp a verdict, then move the claim across an interval |
| cover-version-review | selfcheck | arts | 6-8 | INSTRUMENT | 1 | SHELF | R | Measure two performances line by line, pin each review claim to a line |
| credit-card-builder | selfcheck | library | 3-5 | MECHANIC-GAME | 1 | SHELF | R | Tap facts on a book/page to build a credit; a reader tries to follow it back |
| dance-hall-decades | selfcheck | arts | 6-8 | EXPLORER | 1 | SHELF | R | Visit eight dance halls, learn a step in the room, flip the card for who was kept out |
| dance-pattern-puzzle | selfcheck | arts | 3-5 | MECHANIC-GAME | 1 | SHELF | R | Find what repeats (side, level, facing) and build the missing dance cards |
| dance-styles-explorer | selfcheck | arts | 9-12 | EXPLORER | 1 | SHELF | R | Watch a style as a long-exposure trace and rhythm line; stamp critique notes to counts |
| dancers-on-tour | selfcheck | arts | 6-8 | MODEL | 1 | RETIRE | R | Adjust spacing, facing, tempo on a floor plan until six dancers fit three venues |
| data-defenders | artvoice | computer-science | 5 | MECHANIC-GAME | 2 | SHELF | R | Fix the weak spot in each of three rooms (confidentiality, integrity, availability) |
| data-policy-council | selfcheck | computer-science | 9-12 | MODEL | 2 | SHELF | R | Set six policy clauses, watch a student's data trail and five council votes move |
| data-table-builder | selfcheck | computer-science | 4 | INSTRUMENT | 1 | REWORK | R | Class defines columns and types, adds a row per student, flips bar graph / dot plot / list |
| design-challenge-studio | selfcheck | science | 12 | INSTRUMENT | 1 | SHELF | R | Break a problem into a tree, weigh criteria, compare designs in a weighted table |
| design-fixer | selfcheck | arts | 6-8 | MECHANIC-GAME | 2 | SHELF | R | Move, resize, recolor poster parts until the eye lands where it should; wipe before/after |
| design-for-a-friend | selfcheck | computer-science | 5 | MODEL | 2 | SHELF | R | Choose interview questions, pick features, watch the friend's test drive ignore the bad ones |
| design-the-study | selfcheck | math | 12 | MODEL | 2 | SHELF | R | Revise a methods section; each flaw left in shows as its own bias bar in the result |
| director-s-chair | selfcheck | arts | 9-12 | MODEL | 1 | SHELF | R | Stage one Antigone scene in five theater traditions and view from the seats |
| egg-carton-factory | selfcheck | math | 4 | MECHANIC-GAME | 2 | KEEP | C | Drag a carton edge to re-pack N eggs into rectangles; seal every factor pair; sort primes |
| electromagnet-lab | selfcheck | science | 8 | MODEL | 2 | REWORK | R | Change turns/current/core/distance, repeat trials, plot clips lifted; compass shows field |
| energy-accountant | selfcheck | science | 9 | INSTRUMENT | 1 | SHELF | R | Post reactions to a ledger that must balance in C,H,O,N atoms and kJ |
| equation-balancer | build | science | 10 | INSTRUMENT | 2 | REWORK | C | Step coefficients up and down until atom tallies and mass match on both sides |
| estimation-station | selfcheck | math | 2 | MECHANIC-GAME | 2 | SHELF | R | Guess a length, choose the right tool, line up zero and read it; train advances |
| fair-dice-investigation | selfcheck | math | 12 | MODEL | 2 | SHELF | R | Spend a roll budget, build expected counts, run chi-square before accusing |
| fake-or-fact-lab | artvoice | library | 6-8 | MODEL | 2 | SHELF | R | Call a page from inside, then open tabs to read laterally; table compares both calls |
| fallacy-field-guide | selfcheck | ela | 10 | SKINNED-QUIZ | 1 | SHELF | C | Mark the words, name the fallacy or release its fair lookalike; fill the guide |
| family-dance-night | selfcheck | arts | k-2 | EXPLORER | 1 | SHELF | R | Tap a family's table, watch and copy its dance, pick dance words, flip the card |
| feeling-scarf-dance | selfcheck | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Class picks start, middle, end shapes for a feeling; then dances to the scarf alone |
| field-trip-slideshow | selfcheck | arts | k-2 | TEACHER-SHOW | 1 | RETIRE | R | Class does each crew job (pick clear photo, set music level, match sentence), then presents |
| fire-lookout-triangles | selfcheck | math | 12 | SKINNED-QUIZ | 1 | SHELF | R | Aim two tower sights at smoke, then type law-of-sines/cosines answers to locate it |
| first-aid-responder | fix | health-pe | 9-12 | SKINNED-QUIZ | 1 | SHELF | C | Drag emergency steps into order against a ghost time; hold a CPR tap rate on a gauge |
| flipbook-studio | artvoice | arts | 6-8 | STUDIO | 3 | SHELF | C | Draw pages over an onion skin, drag each page's hold length, flip |
| folk-song-arranger | selfcheck | arts | 6-8 | STUDIO | 2 | SHELF | R | Arrange Skip to My Lou in sections/roles for a job; range and balance checks respond |
| gallery-critique | selfcheck | arts | 9-12 | MECHANIC-GAME | 1 | SHELF | R | Pin each debate claim to a spot on the painting or challenge it |
| game-day-fuel | selfcheck | health-pe | 9-12 | MODEL | 1 | SHELF | R | Fill a week of meals against a training schedule, then play game day on a fuel gauge |
| gas-law-lab | selfcheck | science | 10 | MODEL | 2 | REWORK | C | Heat/cool gas under a piston, record V at T, fit a line, find where lines cross zero |
| globe-theatre-stage | build | ela | 12 | EXPLORER | 1 | SHELF | R | Switch three productions of a scene and see which lines license each choice |
| grid-operator | selfcheck | science | 12 | MODEL | 2 | SHELF | R | Choose a power fleet, run three test weeks hour by hour, compare cost, CO2, outages |
| half-life-dice | artvoice | science | 10 | MODEL | 2 | REWORK | R | Roll 1,000 dice repeatedly, plot survivors, read the halving; date samples |
| hallway-art-museum | selfcheck | arts | k-2 | TEACHER-SHOW | 1 | SHELF | R | Class picks works, gives each a mount, slides to height, checks from kid eye level |
| illusion-lab | selfcheck | social-studies | 12 | INSTRUMENT | 2 | SHELF | R | Set lines, grays and recall by your own eye, then see your data against the research |
| image-transformer | selfcheck | math | 12 | INSTRUMENT | 2 | SHELF | C | Type a 2x2 matrix and watch a picture move; compare AB vs BA; type the inverse |
| input-or-output | selfcheck | computer-science | 2 | MODEL | 2 | SHELF | R | Cover one part of a gadget with a sticky note, predict, run its job |
| interest-rate-dial | selfcheck | cte | 6-8 | MODEL | 1 | SHELF | R | Turn one rate dial, predict, see four neighbors' saving and borrowing react |
| internet-journey | artvoice | computer-science | 3 | MODEL | 1 | RETIRE | R | Follow a message's packets hop by hop, making one sharing choice per stop |
| is-the-historian-right | selfcheck | eld | 9-12 | INSTRUMENT | 1 | SHELF | R | Place each clue on a scale (supports/weakens/complicates), then stamp and write a verdict |
| keyword-fishing | selfcheck | library | 3-5 | MECHANIC-GAME | 2 | SHELF | C | Add or swap search words on a line; fish without the word swim off; cast |
| launch-pad | selfcheck | math | 9 | SKINNED-QUIZ | 1 | REWORK | C | Fill in a scaffolded quadratic solve step by step, then Launch to see the flight confirm it |
| letter-lanterns | fix | ela | k | MECHANIC-GAME | 2 | SHELF | R | Find a letter by sound, say it, trace it; its lantern lights and shop signs become readable |
| levels-and-pathways | fix | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Dancer leaves a floor ribbon; class reads, guesses or draws pathway and level |
| line-leader-picker | fix | computer-science | k-2 | MODEL | 2 | SHELF | R | Class edits a two-step rule card, runs 20 days, reads who led how often |
| living-pond | fix | science | 5 | MODEL | 3 | REWORK | C | Add or remove pond species and nutrients, run weeks/years, watch populations, oxygen, matter |
| lunch-survey-cleanup | selfcheck | computer-science | 6-8 | MODEL | 2 | SHELF | R | Drop, reformat or keep dirty rows; the cafeteria's answer and who is counted change |
| me-vs-the-counter | selfcheck | computer-science | k | TEACHER-SHOW | 1 | RETIRE | R | Class counts a ball's bounces aloud by taps; compares with the sensor's count |
| medical-test-paradox | selfcheck | math | 10 | MODEL | 2 | REWORK | C | Set prevalence and error rates, predict, test a town, read the four groups |
| mini-documentary-crew | selfcheck | arts | 9-12 | MODEL | 1 | SHELF | R | Schedule shoots under constraints, cut what you shot, read a test-audience attention line |
| misleading-charts | selfcheck | computer-science | 6-8 | MECHANIC-GAME | 2 | SHELF | R | Measure a chart's picture ratio against its number ratio, name the trick, redraw it |
| model-mechanic | selfcheck | computer-science | 6-8 | MODEL | 2 | SHELF | R | Open a confusion-matrix cell, find the broken training data, fix it, rerun |
| mole-bakery | build | science | 10 | MODEL | 1 | SHELF | R | Convert grams to moles through the ratio and back for each bakery order; oven shows the miss |
| molecule-forge | fix | science | 7 | INSTRUMENT | 3 | REWORK | C | Place atoms and bonds in 3D; real molecules are recognized, shaped and named; grow crystals |
| monologue-rehearsal | selfcheck | arts | 9-12 | INSTRUMENT | 1 | SHELF | R | Mark beats and wants, perform aloud; partner taps where you changed; overlay compares |
| moon-base-drama | fix | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Teacher plays commander; class answers in role; true moon facts decide what works; rewind |
| morning-show-crew | selfcheck | arts | 6-8 | MODEL | 1 | SHELF | R | Build one message in four media, spend 12 crew hours, see who heard it Friday |
| museum-courtyard-performance | selfcheck | arts | 9-12 | MODEL | 1 | SHELF | R | Plan six weeks of a site dance on a budget; compare ground and balcony views |
| music-history-radio | fix | arts | 9-12 | EXPLORER | 2 | SHELF | R | Turn a dial through eleven eras of one melody; compare and guess a mystery station |
| name-song-practice | selfcheck | arts | k-2 | TEACHER-SHOW | 1 | SHELF | R | Class claps a name into a sol-mi song, sings take 1, picks one fix, sings take 2 |
| near-and-far | selfcheck | arts | 3-5 | MECHANIC-GAME | 2 | SHELF | R | Resize and move objects until the side view shows the distances you meant |
| neighborhood-issue-play | selfcheck | arts | 3-5 | STUDIO | 1 | SHELF | R | Turn neighbors into characters with a want and an obstacle; stage check; write Scene 2 |
| network-help-desk | artvoice | computer-science | 4 | MECHANIC-GAME | 2 | SHELF | R | Ask a caller questions that reveal the network map, classify the fault, send a fix |
| packaging-challenge | selfcheck | math | 10 | MODEL | 2 | REWORK | R | Drag a can's radius at fixed volume; each try plots material used; find the minimum |
| parade-and-bedtime-music | selfcheck | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Class sorts tunes to parade or bedtime, then turns speed/loudness dials on one march |
| paycheck-decoder | selfcheck | cte | 9-12 | EXPLORER | 1 | SHELF | R | Tap each pay-stub line to see its math; change the timecard and see what moves |
| personal-essay-studio | selfcheck | ela | 11 | STUDIO | 1 | SHELF | R | Zoom a vague sentence into one moment with five questions; meter shows close-up balance |
| ph-mystery-liquids | selfcheck | science | 10 | MODEL | 2 | SHELF | R | Test unlabeled bottles with indicator, conductivity, dilution, baking soda; identify |
| phishing-spotter | selfcheck | computer-science | 6-8 | SKINNED-QUIZ | 2 | SHELF | C | Keep or report each message, then tap the tell that gives it away (timed arcade, pool of 20) |
| place-mood-makeover | selfcheck | arts | 3-5 | STUDIO | 2 | SHELF | R | Change light, weather, color, details of a place; a compass shows each clue's mood pull |
| pocket-universe | fix | science | 6 | MODEL | 3 | HARVEST | C | Throw masses into space with a drag; N-body gravity decides; rewind and throw again |
| poem-to-movement | selfcheck | arts | 3-5 | STUDIO | 2 | SHELF | R | Tag action words as moves with qualities, draw a floor path; a viewer guesses the source |
| punnett-predictor | selfcheck | science | 9 | MODEL | 2 | REWORK | C | Set a cross, open the square to meiosis, breed 1 to 1,000 offspring, test with chi-square |
| puppet-show-feelings | fix | arts | k-2 | TEACHER-SHOW | 2 | SHELF | R | Change one of head tilt, speed, bounce and the class reads the puppet's feeling |
| push-the-pumpkin | selfcheck | science | k | MODEL | 2 | REWORK | R | Set push size and side; a flag marks where it stopped; design a ramp to reach the barn |
| recital-practice-plan | selfcheck | arts | 9-12 | MODEL | 1 | SHELF | R | Spread four weeks of practice minutes over passages; hear each week's take; rate it |
| recital-stage-directions | selfcheck | arts | 3-5 | INSTRUMENT | 1 | SHELF | R | Flip the stage between dancer's and audience view; place, light and call areas |
| recorder-concert-rehearsal | selfcheck | arts | 3-5 | MECHANIC-GAME | 2 | SHELF | R | Listen to a take, name player, bar and fix; the next take changes only if the note was right |
| research-quest | fix | library | 6-8 | MODEL | 1 | RETIRE | R | Pick sources and note styles through a scripted week; council questions trace back to choices |
| reserve-designer | selfcheck | science | 9 | MODEL | 2 | SHELF | R | Buy land cells on a budget so six species' needs are met; stress-test the design |
| rigid-motion-twins | build | math | 10 | MECHANIC-GAME | 2 | REWORK | R | Slide, turn and flip a cast onto its footprint in few moves; moves print as coordinate rules |
| roller-coaster-rounding | selfcheck | math | 3 | INSTRUMENT | 1 | REWORK | C | Release a car on a number-line track and it rolls to the nearest ten; then column sums |
| rules-referee | selfcheck | health-pe | 6-8 | SKINNED-QUIZ | 1 | RETIRE | C | Scrub a replay, place the official's tool, pick call A to D; right calls open a lock |
| safety-sweep-house | fix | health-pe | 3-5 | SKINNED-QUIZ | 1 | SHELF | R | Find a hazard, peek at each option's outcome, choose a fix; room lights up |
| scarf-juggling-ladder | selfcheck | health-pe | 3-5 | TEACHER-SHOW | 1 | RETIRE | R | Watch a rung demo, practice off screen for a minute, log best run, read the chart |
| scene-staging-comparison | selfcheck | arts | 6-8 | EXPLORER | 1 | SHELF | R | Tap reactions through two productions of a scene, compare strips, open staging layers |
| school-wall-mural | selfcheck | arts | 6-8 | INSTRUMENT | 1 | SHELF | R | Weight neighbors' wishes into a rubric; four sketches re-rank; test the winner on the street |
| shadow-measure | selfcheck | math | 10 | MODEL | 2 | REWORK | R | Drag tapes to measure stick, shadows or mirror distances; justify similarity; reveal height |
| simulation-studio | artvoice | computer-science | 9-12 | MODEL | 1 | SHELF | R | Clean a shifted column in the Old Faithful log, build a simulated geyser, compare charts |
| skate-park-angles | selfcheck | math | 4 | INSTRUMENT | 2 | REWORK | R | Drag a board round a turn dial to sweep an angle; lay a protractor on ramps; line plot in eighths |
| sketchbook-process-journal | selfcheck | arts | 9-12 | STUDIO | 1 | SHELF | R | Add pages tagged by what changed the idea; an idea map draws the threads |
| sound-and-picture-book | selfcheck | arts | k-2 | STUDIO | 2 | SHELF | R | Build three pages from pieces and sounds; swap two sounds and replay |
| span-and-spire | fix | science | 8 | MODEL | 3 | HARVEST | C | Draw a truss, drive a truck over it, watch members stretch/squeeze/buckle; shake a tower |
| speech-coach | selfcheck | ela | 12 | INSTRUMENT | 1 | SHELF | R | Build a run sheet, rehearse aloud tapping sections; sheet returns with real pace per section |
| spot-the-ai | selfcheck | computer-science | 1 | TEACHER-SHOW | 1 | RETIRE | C | Class guesses which of a look-alike pair uses AI, then opens each machine |
| stage-lighting-plot | selfcheck | arts | 9-12 | STUDIO | 2 | SHELF | R | Hang and aim instruments, write cues, run the scene; a light graph tracks the turn |
| star-life-story | build | science | 9 | MODEL | 0 | RETIRE | R | NOT BUILT (src.html empty; tool.md says "FAIL: no playable session exists"); spec: scrub a star's life by mass |
| stop-motion-clay-shoot | selfcheck | arts | 3-5 | STUDIO | 2 | SHELF | R | Shoot clay frames; a Jump Finder overlays frames and points at what moved by mistake |
| story-graphs | selfcheck | math | 8 | MECHANIC-GAME | 2 | REWORK | C | Match, tag or sketch a graph for a story; the tool reads your graph back as words |
| storyboard-studio | selfcheck | arts | 9-12 | STUDIO | 2 | SHELF | R | Place cameras on a floor plan; shot size and screen direction follow; animatic shows line jumps |
| target-toss | artvoice | health-pe | k-2 | TEACHER-SHOW | 1 | SHELF | R | Class throws at a real target two ways; board stacks hits in ten-frames |
| the-buyout | selfcheck | social-studies | 12 | MODEL | 2 | SHELF | R | Set a price against three rivals, then after buying them; replay as the regulator |
| theory-gym | selfcheck | arts | 9-12 | SKINNED-QUIZ | 1 | SHELF | C | Slide a key lens over a passage to relabel chords, then answer 25 key/cadence/pivot reps |
| thesis-workshop | build | ela | 10 | INSTRUMENT | 2 | SHELF | R | Assemble a thesis from parts; the passages it obliges you to explain light up |
| three-viewpoints-scene | selfcheck | arts | 6-8 | STUDIO | 1 | SHELF | R | Place lines on a six-beat board, accept or pass offers, tighten pacing, perform one role |
| toy-ad-reality-check | selfcheck | arts | 3-5 | MECHANIC-GAME | 2 | SHELF | R | Pin each ad trick to its claim, then measure the real toy with ruler and stopwatch |
| trade-island | selfcheck | social-studies | 12 | MODEL | 2 | SHELF | C | Set how many workers fish or weave, strike a trade, compare baskets; pull policy levers |
| traffic-light-coder | fix | computer-science | 3 | MECHANIC-GAME | 2 | HARVEST | C | Order if-then rule cards for a crossing, run the day, read which rule caused each unsafe moment |
| traveling-art-show | selfcheck | arts | 3-5 | MECHANIC-GAME | 2 | SHELF | R | Place six works away from their material's enemies; fast-forward a month |
| up-the-watershed | fix | science | 12 | MODEL | 2 | SHELF | R | Spend eight sample kits bracketing suspects up a creek, then buy fixes on a budget |
| usage-panel | selfcheck | ela | 11 | EXPLORER | 1 | SHELF | R | Hear five panelists, rule per setting, drag a year slider through real usage rulings |
| vibration-station | selfcheck | science | 1 | MODEL | 2 | REWORK | R | Stop a sound with a hand, make rice jump, build and break a cup phone, send a drum code |
| viral-video-breakdown | selfcheck | arts | 6-8 | MECHANIC-GAME | 1 | SHELF | R | Label shots, line up five reposts frame by frame, prove who cut the credit |
| virtual-gallery | fix | arts | 9-12 | STUDIO | 2 | SHELF | R | Select and hang a show, light it, walk a visitor through, fix the juror's checklist |
| warming-evidence-desk | selfcheck | science | 8 | INSTRUMENT | 1 | REWORK | R | Line a record (CO2, sun, volcanoes) under temperature for a span and read the fitted slope |
| water-shapes-earth | selfcheck | science | 9 | MODEL | 1 | SHELF | R | Plan fair tests at three benches (freeze, dissolve, stream table) and graph trials |
| weekend-drawing-share | selfcheck | arts | k-2 | STUDIO | 2 | SHELF | R | Draw an answer to one prompt per step; Tell it replays the picture in order |
| which-way-is-down | selfcheck | science | 5 | MODEL | 2 | REWORK | R | Drop an apple at four schools, put each down arrow on the globe, zoom out, predict new places |
| work-rate-crew | selfcheck | math | 11 | SKINNED-QUIZ | 1 | SHELF | R | Write and solve a rational equation for two crews, then watch the wall fill at that time |
| workplace-scenarios | selfcheck | cte | 6-8 | MODEL | 1 | RETIRE | R | Pick A/B/C at each moment of a scripted counselor day; ripple map shows consequences |
| world-music-map | selfcheck | arts | 6-8 | EXPLORER | 2 | SHELF | R | Open a stop; see its notes on a pitch ruler and its cycle on a time circle; compare two |
| worry-size-sorter | fix | health-pe | 3-5 | SKINNED-QUIZ | 1 | SHELF | C | Drag worry cards into small/medium/big baskets; try a coping tool; big ones go to an adult |
| zipline-energy | selfcheck | science | 11 | MODEL | 2 | REWORK | R | Set cable drop, brake and rider; run three riders; ledger follows every joule |
