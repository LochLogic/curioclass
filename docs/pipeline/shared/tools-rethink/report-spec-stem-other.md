# Unbuilt STEM and other specs: are these the right things to build?

Scope: the 272 tools in /tmp/toolaudit/list-spec-stem-other.txt (math 111, science 74, computer science 39,
world languages 18, health and PE 16, CTE 12, SEL 2). The brief names arts; the list holds no arts tool.
Written 2026-12-08/09. Read only; nothing in the repo was changed.

## What I read, and what I did not

- Concept paragraph (data/tools-concepts.csv): all 272. Every row of the per-tool table rests on it.
- Spec sections read (One idea, Standards map, Can it be beaten; fuller for some): 41 specs. Math: snack-scale,
  ten-frame-spillover, bead-slider, balance-the-beam, jump-line (whole file), place-value-vault, fraction-trail,
  multiplication-dungeon, area-model-builder, money-and-meters, fraction-kitchen, sea-search-grid, how-many-fit,
  deep-sea-dive, tax-and-tip, hot-air-and-sandbags, ski-slope-designer, rain-gauge (screens too), and the One idea of
  equation-golf, which-model-wins, proof-tower, slope-field-garden, sample-machine, function-family-reunion.
  Science: terrarium-pal, tug-of-war-arena, erosion-table, mystery-powders, cell-city, predator-prey-island,
  crash-test-lab, and the One idea of carrying-capacity, equilibrium-seesaw, circuit-builder. Others by grep only
  (debate-en-español, interview-simulator, the race specs for clocks). Rows marked basis S in the table.
- All other rows are judged from the concept paragraph alone (basis C). Fun scores for those are guesses from one
  paragraph and should be read as such.
- No code was read: nothing here is built. For built tools named as "best existing match" I read the concept line
  and, for box-plot-builder only, a grep of tool.md. I did not open any src.html.
- docs/agents/SPEC.md and IDEA-PASS.md, the eight science TOOL-ASKS.md files, the math-4, geometry and algebra-ii
  TOOL-ASKS.md, the days.csv `tools` and `tool` columns, and about 25 rows of data/progressions/math.csv.

Two corrections to the shared context:

1. Seven of the 272 have no spec.md at all: asl-bingo-night, asl-family-tree, asl-hello-booth, asl-story-theater,
   deaf-culture-explorer, face-the-grammar, sign-parameters-lab. They hold idea.md only, and every one depends on
   video by Deaf signers that the pipeline cannot make. They are listed at stage "spec" but are not specs.
2. "Zero days.csv values match a catalog id" is true of the `tools` column only. data/plans/math-4/days.csv has a
   second column, `tool`, and it names six catalog ids on 17 days: recipe-scaler (6 days), egg-carton-factory (4),
   growth-spurt (3), rule-machine (2), community-plot-planner (1), road-trip-logbook (1). Five of those six are in
   this list. docs/courses/math-4/TOOL-ASKS.md is the only place where the curriculum has sat down with these specs
   and judged them, so it is the best evidence in the repo. It is quoted throughout.

## A. Kind and mechanic distribution

### Kind (rubric), by subject

| Subject | n | INSTRUMENT | MODEL | MECHANIC-GAME | SKINNED-QUIZ | EXPLORER | STUDIO | TEACHER-SHOW |
|---|---|---|---|---|---|---|---|---|
| Math | 111 | 44 | 18 | 15 | 22 | 7 | 3 | 2 |
| Science | 74 | 4 | 37 | 5 | 13 | 11 | 3 | 1 |
| Computer science | 39 | 5 | 8 | 6 | 14 | 4 | 0 | 2 |
| World languages | 18 | 1 | 1 | 6 | 3 | 4 | 2 | 1 |
| Health and PE | 16 | 1 | 0 | 3 | 5 | 4 | 1 | 2 |
| CTE | 12 | 1 | 4 | 2 | 4 | 1 | 0 | 0 |
| SEL | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| All | 272 | 56 | 68 | 38 | 62 | 31 | 9 | 8 |

Read the INSTRUMENT column with care. 44 math specs are built around a real representation (a number line, an area
rectangle, a balance, a ten-frame), which is good news. But only a handful are instruments in the rubric's sense of
"open". In the 18 K-8 math specs I read, the representation is locked inside a fixed script: jump-line is "Twelve
within-100 problems, eight within-1000 problems, six gallery rounds, twelve mental-lane items, three four-number
paths" (spec, Who and how); balance-the-beam is "Twelve true-or-false beams ... twelve missing-block beams ... the
trick round"; area-model-builder's "Cuts snap only at place-value breaks" on 12 set rectangles. A grep of all 111
math specs for any way to put in your own numbers finds it in about 10: class-poll ("teacher types a question and
three choices"), crayon-boxes ("teacher types custom orders"), camp-cook-share-out, community-plot-planner,
fraction-trail ("Ranger list"), equation-golf ("Your equation"), slope-field-garden ("Your own"), sample-machine
("Draw your own"), summer-stand, zoom-by-tens. The other 100 can be used only on the numbers the spec writer chose.

### Mechanic, theme stripped: 15 mechanics under 272 themes

| Mechanic | n | What the student does | Mostly lands as |
|---|---|---|---|
| MODEL | 50 | set inputs, run a system, read what happened | MODEL 43 |
| CONSTRUCT | 44 | build or place on a representation; a checker judges | INSTRUMENT 40 |
| PICK | 28 | tap or type the answer to a closed item, round after round | SKINNED-QUIZ 21 |
| BROWSE | 26 | tap or zoom a scene or collection to reveal facts | EXPLORER 22 |
| SORT | 22 | drag cards into bins, an order or a timeline | SKINNED-QUIZ 17 |
| DATA | 17 | read, filter or graph a data set and answer prompts | mixed |
| BRANCH | 15 | pick one of a few options per scene, see what follows | SKINNED-QUIZ 10 |
| DESIGN | 14 | build a design inside limits, test it | mixed |
| BENCH | 11 | scripted virtual fair test: pick a test, measure, log, conclude | MODEL 10 |
| TURNS | 9 | manage a resource over turns | MECHANIC-GAME 5 |
| TRANSFORM | 8 | apply legal moves to an expression or figure to reach a target | MECHANIC-GAME 6 |
| DEDUCE | 8 | gather clues, rule out, name the answer | mixed |
| STUDIO | 7 | make a product | STUDIO 6 |
| PRODUCE | 7 | produce language or a log against a guide | mixed |
| SHOW | 6 | teacher-led call and response | TEACHER-SHOW 6 |

Five mechanics (MODEL, CONSTRUCT, PICK, BROWSE, SORT) carry 170 of 272 (63%). The catalog's 21 "formats" are mostly
costumes for these: simulator is MODEL 29 of 37; sort and timeline are SORT 14 of 15; story is BRANCH 9 of 10;
arcade and escape are PICK 7 of 7; explorer is BROWSE 20 of 25; tycoon is TURNS 7 of 9. SPEC.md's variety rule ("No
format above 25% of any subject ... at least 8 formats") was met by varying the wrapper, not the act.

Other tallies over all 272 (most from the concept line only): thinking forced yes 138, partly 115, no 19;
feedback WORLD 188, MARK 84; fun 3: 17, fun 2: 133, fun 1: 113, fun 0: 9; OWN 104, TEMPLATE 168; reuse: one topic
124, one unit 117, a strand 20, year-long practice 4, named days 7.

### The cookie-cutter that matters is the spec, not the theme

Every K-8 spec I read has the same skeleton, whatever its format label:

- a named animal or "made up, labeled illustration" host (Nutmeg the squirrel, Ollie the otter, Tumble the mouse,
  Penny the raccoon, Hopper, Chef Amara, Captain Lena, Captain Bea, Ms. Kai, Mr. Haddad);
- one "One idea" sentence of 150 to 250 words that ends "so a Nth grader learns to" followed by the whole module's
  standards (jump-line: five standards, 2.NBT.5 to 2.NBT.9, in one sitting of "15-25" minutes);
- N rounds of type A, N of type B, one "trick round (the aha)", and an end album that prints;
- a three-row "Can it be beaten?" table;
- Done-when lines such as "Tumble never falls", "Ladybugs are never hurt", "nothing is stolen".

That is one template run 265 times. It comes straight from the process. IDEA-PASS.md: "firm up every catalog tool
that is still only a catalog line (474 tools)"; its card starts "Module: <module_id>" and demands "Every module code
is taught well". SPEC.md: "Sara wrote every remaining spec ... done 2026-11-10". The unit of work was the catalog
module (data/modules.csv), and the rule was that the tool teaches every code in the module to a student alone. So
each spec is a miniature course unit with its own teaching sequence, not an answer to a learning moment in a plan.
The curriculum, written afterward, uses 5 to 25 minutes of a tool on a named day for a named job.

math-4's TOOL-ASKS.md shows what happens when the two meet. The same ask recurs on almost every tool:

- Recipe Scaler: "it runs as one 35 to 45 minute sitting in a fixed order, and its picture is a cup, not the number
  line unit 4 carries"; ask 1, "Each part opens by itself ... The precondition for every tool day".
- Growth Spurt: "The spec plans one sitting of 30 to 40 minutes, and unit 10 uses the tool on three days";
  "Orders does not fit".
- Rule Machine: "18 tapes do not fit in a lesson, and the plan uses six of them".
- Fraction Wall Duel: "it has a wall and no number line; the wall stops at 1 (day 17 compares 5/4 with 9/8)".
- Road Trip Logbook: "Does not fit days 72 to 76: every trip sum is grade 3 size (386 + 457)".
- And the plan then asks for three things the catalog never had: "Number line splitter (does not exist)", "Light
  practice set ... (does not exist)", "Column-practice template (does not exist)": "One shared template with
  settings: add, subtract or both; the number of digits."

Of the seven catalog tools math-4 weighed (six placed on days, plus fraction-wall-duel), one got "Fits"
(community-plot-planner, with 9 asks), five fit in part, and one "does not fit" the days it was meant for. That is
the honest hit rate of the per-module spec against one real course.

## B. Demand against supply

### Math instruments

Demand = days in data/plans/*/days.csv whose `tools` cell names it (both spellings summed; my own count).
"Open" means a teacher could use it on any of those days with the day's own numbers.

| Instrument | Days, courses | Best existing match | Open? | Gap |
|---|---|---|---|---|
| Number line | 258: g2 19, g3 48, g4 69, g5 57, g6 15, g7 38, g8 3, statistics 9 | Specs: jump-line (g2), fraction-trail (g3), deep-sea-dive (g6), square-root-hunt (g8). Built: roller-coaster-rounding (selfcheck, rounding only). docs/families/number-line.md describes an engine, but kit/ holds no number-line.js | No. Each is one topic with fixed items. fraction-trail's "Ranger list" is the nearest | The biggest gap in the collection. math-4 already asks for a "Number line splitter (does not exist)", 0 to 2, "spec it once for units 3 to 7" |
| Tape diagram | 226: g1 10, g2 27, g3 32, g4 44, g5 38, g6 45, g7 30 | None. growth-spurt has comparison strips | No | Total. Second most asked for, zero supply, in specs or built |
| Area model | 208: g3 34, g4 54, g5 56, g6 42, g7 22 | Spec area-model-builder (g4 whole numbers, cuts snap, 16 set items); shrink-ray (g5 fraction by fraction); built algebra-tile-studio (selfcheck, g9) | No | One open rectangle that takes whole numbers, fractions, decimals and x would serve all 208 days |
| Graphing tool (with graphing calculator 39, coordinate graph 9, graph of function 10) | 195: algebra I 42, algebra II 48, precalculus 60, calculus 45 | kit/graphing.js is built. Built on it: launch-pad, two-trains, rollercoaster-polynomials, story-graphs, all themed. Specs: function-family-reunion (ten parents), speedometer and slope-field-garden (each has an expression parser) | No. No tool lets you type any function and see it | Smallest gap for the largest return: the engine exists; the open grapher does not |
| Coordinate plane (with "coordinate-plane drawing" 37) | 115: g5 8, g6 20, g7 14, g8 32, algebra I 37, calculus 4 | Specs: sea-search-grid, two-rule-race, deep-sea-dive, ski-slope-designer, transformation-dock, coordinate-proof-lab. Built: rigid-motion-twins (build) | No | An open plot-and-join plane (first quadrant and four) is a mode of the grapher |
| Base-ten blocks or drawing | 79: g1 50, g3 5, g4 24 | Specs: crayon-boxes (boxes of ten), place-value-vault (blocks only as a readout of dials). bead-slider is a bead string, not blocks. "no engine file yet" | No | Open blocks with bundle and unbundle, to thousands |
| Place-value chart | 73: g3 10, g4 24, g5 33, g6 4, g7 2 | Specs: place-value-vault (three dials), zoom-by-tens, stadium-count | No | Open chart, millions to thousandths, with the times-ten shift |
| Ratio table | 67: g6 24, g7 43 | Built: smoothie-lab (live, g6, themed). Specs: unit-ladder (conversion rows), tax-and-tip | No | Open table with a scale-by row tool |
| Double number line | 45: g6 24, g7 21 | None in any concept line | No | Total |
| Dot plot 44, box plot 18, histogram 14 (bar graph 17, scatter plot 13 beside them) | 76 (106 with bar and scatter) | Built: box-plot-builder (selfcheck, g6; tool.md line 225 records a "Custom data" path) and data-table-builder (selfcheck, CS g4: class collects its own data). kit/data-desk.js is built. Specs: data-desk-distributions, data-detective, lunch-line-data, graph-glow-up, seed-sprout-data, class-poll | Nearly. The only instrument where a built tool already takes your own data | Lift the custom-data path into a plain data desk; add scatter with a line. Five specs become presets |
| Array (with array drawing 13) | 56: g2 8, g3 27, g4 13, g5 4, g6 4 | Built: marching-band (live, g2), egg-carton-factory (selfcheck, g4). Spec: equal-groups-zoo | No | Open array: set rows and columns, split, flip |
| Function table | 38: g5 2, g6 6, g7 21, calculus 9 | Specs: rule-machine, function-machine-factory, summer-stand. Built: undo-machine (live, g11) | No | Open table linked to the plane |
| Ten-frame (with double ten-frame 19) | 56: g1 54, g2 2 | Spec: ten-frame-spillover (teen numbers only; the child taps a jar and "the equation writes itself") | No | Open single and double frame with two-colour counters |
| Equation balance | 21: g6 5, g7 14, g8 2 | Specs: balance-puzzle (g6), equation-golf (g9, "Your equation" box), balance-the-beam, snack-scale. No balance engine | equation-golf: yes | Smallest spec gap: one balance engine K to 9, equation-golf as its open mode |
| Fraction strip | 10: g5 8, g6 2 | Specs: fraction-wall-duel (wall stops at 1), how-many-fit | No | Open strips past 1; folds into the tape diagram tool |
| Statistical simulation (applet 25, statistics applet 10, Algebra II 10; normal curve 16 beside it) | 45 (61) | Spec: sample-machine (strong; "Draw your own" hopper), carnival-odds, jellybean-jar. Built: poll-workshop (live), medical-test-paradox, fair-dice-investigation | sample-machine: mostly | Algebra II asks that the chance model stay "visible beside every run" and for shaded normal areas; nothing shades a normal curve |
| Spreadsheet | 24: algebra I 5, precalculus 6, calculus 3, statistics 10 | None | No | Do not build one. Days mean a real spreadsheet; say so in the plans |
| Net | 12: g6 7, g7 5 | Spec: net-folder ("draw nets from coordinates ... fold them") | Mostly | Drop the board-game wrapper; otherwise this spec is the instrument |
| Tree diagram | 9: g7 5, statistics 4 | carnival-odds uses trees for two-step games | No | A mode of the chance simulator |
| Riemann rectangles | 9: calculus | Spec: rain-gauge (n from 1 to 96; left, right, midpoint, trapezoid; five fixed storms) | Mostly | Let Slices take any function |
| Slope field | 3: calculus | Spec: slope-field-garden ("a `Your own` box dy/dx = ...") | Yes | None. The one spec in 111 that is already the instrument the days name |
| Scientific calculator 348, basic calculator 69, "calculator" 65, statistics calculator 10 | 492 | None, and none should be themed | n/a | The most named item in all of days.csv is a plain calculator. A clean offline one is cheap and would be used on more days than any tool here |

Sum: of 21 instruments, one spec is already the open instrument (slope field), four are close (net, Riemann,
equation balance through equation-golf, statistical simulation through sample-machine), one built tool is close
(the data displays), and for the five most asked for (number line, tape diagram, area model, graphing tool,
coordinate plane: 1,002 day-mentions) there is nothing open, built or specced. Two have no supply of any kind
(tape diagram, double number line: 271 days).

### Science asks (the eight TOOL-ASKS.md files, plus tool names in days.csv)

| Course | Ask (mark; days) | Best existing match | Answered? |
|---|---|---|---|
| Science 3 | Pendulum and balanced-push simulation (light; days 4, 8, 9, 12, 16) | Spec tug-of-war-arena (balanced pulls, a swing on a strip chart); built push-the-pumpkin (selfcheck, K) | Partly, and in conflict: see section 4 below |
| Science 3 | Force-arrow drawing (23 days) | "a paper model ... not a request for another digital tool" | No tool wanted |
| Science 3 | Non-contact interactions (light; days 19 to 33) | Spec magnet-maze (distance, poles, materials, a balloon); built electromagnet-lab (selfcheck, g8) for day 24 | Partly |
| Science 3 | days.csv: system model 15, life-cycle model 12, past-environment model 8 | Specs life-cycle-wheel (a card sort), fossil-clues | Partly at best; not checked whether these days mean paper models |
| Science 4 | Circuit paths (light; days 21, 23) | Specs contraption-workshop, circuit-builder (g11, far too much) | Partly. Nothing shows one cell, one loop, "never reward a direct battery short" |
| Science 4 | Resource-path simulation (light; day 33) | Spec town-planner-disaster-ready touches energy sources | Nothing |
| Science 5 | Water shares (light; days 94, 96) | Spec sphere-connections uses the proportions only as a card-game currency | Nothing |
| Science 5 | Mountain and air display (light; day 87) | None | Nothing |
| Science 5 | Filter test (light; days 105, 110) | None | Nothing |
| Science 6 | Light paths through materials (light; days 10, 11) | Spec wave-tank (g8: mirrors, glass, foam, tile) | Partly |
| Science 6 | Particle collisions across a wall (light; days 37 to 40, 46) | Spec hot-meets-cold (g11: "jiggling particles trade energy until both sides match"); particle-party | Partly, close |
| Science 6 | Rising air parcel (light; days 60, 68) | None (front-line is station data) | Nothing |
| Science 6 | Ocean circulation (light; day 86) | Spec ocean-conveyor | Yes, subject to the ask's limits |
| Science 6 | Plate motion on a map (light; days 106, 107) | Specs plate-puzzle, rock-recycler, world-layers-map; built living-earth (outside the catalog) | Partly |
| Science 6 | Tsunami wave tank (light; day 122) | wave-tank has no seafloor | Nothing |
| Science 6 | Virtual microscope (light; days 141, 142, 147, 151, 153) | Spec cell-city (micrographs, no scale or field of view); built microscope-bench (outside the catalog; not read) | Partly |
| Science 7 | days.csv: an ecosystem population model (8 days) | Spec predator-prey-island; built living-pond (fix) | Yes |
| Science 7 | days.csv: matter through an ecosystem 3; a sealed jar ecosystem 2; molecules through the body 2 | Spec energy-pyramid (atom view) for the first | Partly; nothing for the jar or the body |
| Science 7 | days.csv: carbon in and out of the air against temperature 3 | Built warming-evidence-desk (selfcheck); spec climate-dashboard | Partly |
| Science 7 | days.csv: reaction temperature by amount 2; atoms regrouping 1 | Spec reaction-kitchen | Partly |
| Science 8 | Collisions with varied mass and speed (key; days 13, 14) | Specs crash-test-lab, half-pipe-energy; built collision-lab (live, g11) | Partly. The ask wants "kilograms, meters per second and joules on every relevant display" and separate kinetic-energy graphs; crash-test-lab is fans, bricks and force meters |
| Science 8 | Selection over generations (key; days 148 to 150, 154) | Built bug-hunt (selfcheck, g8) | Partly. The ask has students "write and execute an ordered update" with counts and denominators; an arcade hunt does not |
| Science 8 | Crosses over generations (light; days 118, 119) | Built punnett-predictor (selfcheck, g9); spec gene-pool | Yes, nearly |
| Science 8 | days.csv: field lines around magnets and coils 7; Earth, moon and sun from any point of view 7; a wave with adjustable amplitude and frequency 4 | Built electromagnet-lab, field-lines (live, charges and masses), moon-phase-model (live), sky-dome; spec wave-tank | Partly; partly; yes (wave-tank) |
| Biology | Body feedback (key; days 4 to 8) | Built body-thermostat (selfcheck) | Partly: its loops "kick in automatically"; the ask has the student set disturbance and response |
| Biology | DNA-to-protein code (light; days 15 to 19) | Spec protein-factory | Partly |
| Biology | Sealed-jar gas (key; 12 days, 26 to 38) | Built energy-accountant (selfcheck); spec leaf-factory | Nothing that is a sealed jar with atom tracking |
| Biology | Energy pyramid and carbon reservoir (key; days 48 to 54) | Spec energy-pyramid (g7) | Partly, close |
| Biology | Population model (key; days 60 to 73) | Spec carrying-capacity | Yes, nearly |
| Biology | Cross and meiosis (key; days 80 to 88) | Built punnett-predictor | Partly: no chromosome segments or recombination |
| Biology | Natural selection (key; days 99 to 105) | Built bug-hunt | Partly |
| Biology | River and dam trade-off (key; days 127 to 135) | None (up-the-watershed traces pollution) | Nothing |
| Biology | Fishery and species protection (key; 13 days, 142 to 155) | Spec lake-commons; built reserve-designer (selfcheck) | Partly: the ask wants formula editing and saved files |
| Chemistry | Periodic trends and reaction prediction (key; days 4, 6) | Built elements-inspector (live) | Partly: a browser, with no predict-then-reveal |
| Chemistry | Particle attraction (key; day 23 and on) | Spec bond-battle (a card game); built molecule-forge (fix) | Nothing as asked |
| Chemistry | Carbon stock and flow (key; days 134, 135) | Spec feedback-loop-builder | Partly |
| Chemistry | days.csv: collision and equilibrium 5; decay and half-life 3; energy accounting 3; energy balance 3; mole and balance 2 | Spec equilibrium-seesaw; built half-life-dice (artvoice); spec hand-warmer-lab; built mole-bakery and equation-balancer (build) | Yes; yes; partly; partly; partly |
| Physics | Motion and collision (light; day 8, optional) | Built collision-lab, motion-graph-match (live); spec curling-stones | Partly |
| Physics | Coil and magnet (light; days 68 to 71) | Built electromagnet-lab; spec circuit-builder (crank a generator) | Partly |
| Physics | Orbit step model (light; days 41, 42) | Spec orbit-lab; built pocket-universe (fix) | Partly: the ask wants "the same table the printed step table shows" |
| Physics | Photon and wave (light; days 96, 99) | Spec spectrum-explorer is a browser | Nothing |
| Physics | Star life (light; days 114, 117) | Built star-life-story (build) | Partly |
| Physics | Plate and sea floor (light; days 132, 138) | Spec plate-puzzle; built living-earth | Partly |
| Physics | Crater counting (wanted only; day 151) | None | Nothing |

Count over the 36 asks from TOOL-ASKS.md that want a screen tool (force-arrow drawing and the formation timeline
are paper): answered or nearly 3 (ocean circulation, crosses over generations, population model), partly 22,
nothing 11. The science specs do better than the math specs because a per-phenomenon model is what science days
want. But the fit is by luck of topic, not design, and the plans' constraints are much tighter than the specs
(qualitative only, predict before reveal, model output labeled as not measured, printable run records, no
automated judging of explanations, a one-projector route, assessment cases kept out).

Kindergarten, grade 1, grade 2 and grade 5 science fill no `tools` cell at all (0 of 64, 68, 76 and 120 days). The
14 specs for K-2 science and the 6 for grade 5 have no day asking for them.

### Subjects with no demand signal

Computer science, CTE, health and PE, SEL and world languages have no `tools` column and no TOOL-ASKS.md. For those
87 specs there is no evidence that any day wants them, so none can be KEEP under FOUNDATION section 6. The best of
them are SHELF.

### 4. Specs against the progressions and plans: conflicts found

| Spec | What it does | What the progression or plan says | Verdict |
|---|---|---|---|
| bead-slider (g1) | 1.NBT.4 on "a long string of 100 beads"; only two-digit plus one-digit and plus a multiple of ten | m1-add-within-100: model_in "base-ten-blocks; ten-frame"; cases include "two-digit plus two-digit ... (23 + 34, 46 + 37)". Grade 1 days ask base-ten drawing 50 times and a bead string never | Wrong representation, and part of the row left out |
| jump-line (g2) | 2.NBT.5 to 2.NBT.9 all on an open number line, sums to 1000 | m2-number-line: "Limit: within 100 for sums and differences". m2-fluency-within-100 and m2-subtract-within-1000: model_in "base-ten-blocks"; "relate each step to a written method" | The line is right within 100. To 1000 the course model is blocks and a written method, which the spec never shows |
| ten-frame-spillover (K) | "A full ten!"; "Fourteen is four and a ten!" | mk-teen-ten-ones: "The ten is still ten ones, not yet a unit called a ten (that is grade 1)" | Small, but it is grade 1 language in a K tool. Also "the equation writes itself", where the row has the child record it |
| road-trip-logbook (g4) | 4.NBT.4 with sums like 386 + 457 | m4-add-sub-algorithm: "whole numbers up to 1,000,000"; model "base-ten-blocks; place-value-chart". math-4: "every trip sum is grade 3 size" | Number range a grade low |
| fraction-wall-duel (g4) | Wall from 0 to 1 | math-4: "the wall stops at 1 (day 17 compares 5/4 with 9/8)"; "a wall and no number line" | Range and representation |
| recipe-scaler (g4) | A cup that fills | math-4: "its picture is a cup, not the number line unit 4 carries" | Representation |
| growth-spurt (g4) | Orders use 3 x 14, 4 x 18, 96 / 6; tray jobs have remainders | math-4: "outside the rule before day 94"; remainders "belong to units 13 and 14" | Teaches ahead of the course |
| tax-and-tip (g7) | 7.RP.1, 7.RP.2 and 7.RP.3 in one 25 to 35 minute shift, graph first | m7-proportional-tables: model "ratio-table; double-number-line", table first (IM 7.2); percent is a different unit (IM 7.4) | Two units in one sitting, and it skips the model the course starts from |
| hot-air-and-sandbags (g7) | Signed multiplication as "remove 3 groups of 2 sandbags" | m7-rational-multiply-divide: model "number-line"; "speed and direction contexts on a number line" | A different model from the one the course teaches. Usable only as an optional second view |
| tug-of-war-arena (g3 science) | Pullers "each with a force number and an arrow"; "the arrows add up on a force bar" | Science 3 ask: "Compare force strengths qualitatively; show no numerical force units"; "A still box must not falsely establish equal hand pushes when surface resistance can also balance them"; "Do not require calculating combined forces" | Direct conflict on three points |
| crash-test-lab (g8 science) | Fans and bricks; "twice the push gives twice the change"; egg bumper | Science 8 ask: kg, m/s and J stated; "No injury-protection claims"; "Do not imply that equal forces cause ... equal damage" | Different quantities; the egg task leans toward the claim the ask forbids |

Specs that respect their rows, for balance: fraction-trail (denominators 2, 3, 4, 6, 8; line past 1; same-whole
round), snack-scale (to 10, matching then counting, the spread-out misconception), balance-the-beam (its four
example equations are the row's own), money-and-meters (10 by 10 grid and number line, as m4-tenths-hundredths
names), area-model-builder, how-many-fit, sea-search-grid (first quadrant), and the "race" specs, which all drop
the clock (multiplication-dungeon Done when 5: "No door has a countdown"; unit-ladder: "the ghost counts rungs,
never time"). The specs are careful about standards wording. What they miss is anything the progression file
decided later: which model comes first, the number rule by day, and what belongs to the next unit.

## C. Keep, rework, drop

| | All 272 | Math 111 | Science 74 | CS 39 | Languages 18 | Health/PE 16 | CTE 12 | SEL 2 |
|---|---|---|---|---|---|---|---|---|
| KEEP as a spec (still needs the plan's asks applied) | 33 (12%) | 24 | 9 | 0 | 0 | 0 | 0 | 0 |
| REWORK (into a shared instrument, or to a named ask) | 86 (32%) | 59 | 25 | 2 | 0 | 0 | 0 | 0 |
| SHELF (sound idea, no day wants it; do not build now) | 76 (28%) | 9 | 24 | 18 | 11 | 5 | 8 | 1 |
| DROP | 77 (28%) | 19 | 16 | 19 | 7 | 11 | 4 | 1 |

For math and science together (185): keep 18%, rework 45%, shelf 18%, drop 19%. "Rework" is not a light word here.
The 59 math reworks collapse into about 14 shared instruments (section D); as separate tools they should not be
built. So the plain answer is that about one spec in eight is the right thing to build as written.

Why things were dropped: a real object does the job better (paperclip-ruler, plant-experiment-shelf, star-lanterns,
shadow-puppet-studio, marble-ramp-trials, parachute-teamwork, fridge-goal-chart); the loop is a worksheet with a
costume (road-trip-logbook, intersection-angles, grocery-run, expression-escape, phone-plan-showdown, the
timelines and card sorts in computer science); a built tool already covers it (graph-story-lab, intersection-quest,
optimization-workshop, climate-dashboard, prototype-lab, stress-toolkit); or the mechanic teaches something false
(raindrop-s-journey: "its choices are physics").

### The 15 best, and what they would serve

| # | Spec | Why | Serves |
|---|---|---|---|
| 1 | jump-line (with fraction-trail and square-root-hunt as modes) | The child draws the jumps; the line records them. Strip the 41-item script and this is the open number line | m2-number-line, m3-fractions-number-line, m3-compare-fractions, m7-rational-add-subtract; 258 days; math-4 days 12 to 14 |
| 2 | area-model-builder | Already rewritten to the 2026-11-10 standard (who does the verb, unaided items). Needs any factors, then fractions and decimals | m4-multiply-multidigit, m3-area-distributive; 208 days, grades 3 to 7 |
| 3 | money-and-meters | Four linked views of one amount; change one and the rest follow. The linked-representation idea the days keep asking for | m4-tenths-hundredths, 4.NF.6, 4.NF.7; reusable for grade 5 decimals |
| 4 | community-plot-planner | The only spec a plan has marked "Fits" and key | math-4 day 90 (show why 20 min, check unaided 5 min), exit question E90 |
| 5 | sample-machine | Predict, pull, watch the pile form; "Draw your own" hopper | Statistics: simulation applet 25 days and statistics applet 10; Algebra II days 139, 146 to 154 |
| 6 | slope-field-garden | Already open ("Your own" dy/dx); feedback is the vine itself | Calculus slope-field days (3) |
| 7 | rain-gauge | Riemann sum poured slice by slice beside the true amount, and the accumulation graph under it | Calculus riemann-rectangles days (9) |
| 8 | equation-golf | Legal moves as strokes; has a "Your equation" box; the balance engine's open mode | Equation balance 21 days (g6 to g8); Algebra I solving |
| 9 | how-many-fit | Measurement division done by hand on bars, checked by multiplying back | m6-divide-fractions |
| 10 | remainder-loop | One idea, one day, and it matches a day Curio Class wrote itself | m7-decimal-expansion (grade 7 unit 5) |
| 11 | net-folder | Draw a net, fold it, fill it | Net days: g6 7, g7 5 |
| 12 | carrying-capacity, merged with predator-prey-island | Real counts beside the model; food regrowth sets the ceiling | Biology population model, key, days 60 to 73; Science 7 ecosystem population model, 8 days |
| 13 | energy-pyramid | Energy leaves, matter loops, on one screen | Biology days 48 to 54; Science 7 matter through an ecosystem |
| 14 | circuit-builder | Open construction; the crank that drags when you add a bulb is feedback you can feel | Physics days 68 to 71; with a one-loop mode, Science 4 days 21 and 23 |
| 15 | wave-tank | Open wave instrument | Science 8, 4 days; with materials, Science 6 days 10 and 11 |

Next in line: equilibrium-seesaw (chemistry, 5 days), which-model-wins, half-pipe-energy, proof-tower,
world-layers-map, feedback-loop-builder, box-packer, sign-shop, class-poll, multiplication-dungeon (as the one
fluency engine), story-replay. Outside the curriculum's demand but worth the shelf for sheer idea: magnet-maze,
contraption-workshop, lake-commons, coin-cell-greenhouse, dice-in-the-chatbot, detective-del-pasado, por-dónde,
sign-parameters-lab, island-maker, nerve-signal-relay, copy-of-a-copy.

## D. Blunt read

Yes, one themed tool per catalog topic is the wrong model for math, and it is half wrong for science.

Math. The curriculum does not think in topics with mascots. It thinks in a small set of representations that come
back for years: a number line on 258 days across seven grades, a tape diagram on 226, an area model on 208. Its
whole method (progressions with model_in and model_out per skill) is that the child meets the same picture again
and again as the numbers grow. The catalog does the reverse: a new picture for each topic. A grade 4 child would
meet fractions as a hiking trail, a card duel on a wall, a cup of cornbread scoops and a ribbon counter, each with
its own host, rules and 30-minute script, and none of them the number line the unit "carries". That is not variety.
It is noise laid over the one thing the course is trying to keep constant. And a tool tied to one module's fixed
items is used once a year in one grade. Building 111 of those is the most expensive way to reach the fewest days.
The two most asked-for representations after the calculator and the number line have no tool at all.

The specs also took on a job that is no longer theirs. SPEC.md's teaching test made every tool a self-contained
lesson for "a student alone". The curriculum now does the teaching, and wants a tool for 5 to 25 minutes to show
why, practice with feedback or check unaided. A spec that insists on its own 35-minute sequence fights the day it
is placed in. math-4 found that on most of the tools it weighed.

Science. Here per-phenomenon models are right, and the plans ask for exactly that. But the catalog still guessed
the phenomena from NGSS topics before the units existed, so 11 of 36 asks have nothing, most of the rest fit only
in part, and about 40 science specs answer questions no day asks. The plans' asks are also far stricter than any
spec: qualitative where the grade needs it, predict before reveal, model output never dressed as data, printable
records, a paper twin.

What should replace it:

1. A small bench of open math instruments, about 14, built once and used for years. Number line (whole, fraction,
   decimal, signed, zoom); tape diagram and fraction strips; area model and grid (arrays, area, partial products,
   fraction by fraction, tiles); base-ten blocks with place-value chart; ten-frames and counters; balance; ratio
   table with double number line; function table linked to a coordinate plane and grapher; data desk; chance and
   sampling simulator with tree and normal curve; shape tools (pattern blocks, hierarchy, transformations, dynamic
   construction); 3D (cubes, nets, slicer); clock; and a plain calculator. Each opens blank, takes any numbers, and
   has a teacher projector view.
2. Days call an instrument with a preset, not a tool. A preset is a few lines keyed by skill id: range, what is
   shown, what is hidden, the item set, whether marking is on. The 59 reworked math specs become presets and item
   sets on these engines. Their research, misconception lists, trick rounds and worked numbers are the part worth
   saving; their mascots and scripts are not. This also gives the parked Tier 3 overlay what it needs for free.
3. A few light, shared practice templates (the "column-practice template" and "light practice set" that math-4
   asked for; one no-clock fact engine). Honest about being practice, set by the teacher, no costume.
4. Games as modes on the instruments, where the mechanic is the idea: sea-search-grid on the plane, equation-golf
   on the balance, fraction duel on the strips, make-ten on the frames, which-model-wins on the grapher. This is
   where the fun should live, and it stops the fun from being a wrapper round a worksheet.
5. Science and upper math models written from the ask, not the catalog: one model per ask in TOOL-ASKS.md, key
   tools first (biology has eight, chemistry three, science 8 two), with existing specs harvested where they fit.
   Several asks share an engine: one population model (science 7, biology, environmental science), one particle
   model (science 5, 6, chemistry), one force-and-motion model (science 3, 8, physics), one sky model (science 1, 5,
   8), one map-layer instrument (science 4, 6, physics).
6. Everything else goes to the shelf or out. No computer science, CTE, health, SEL or language tool has a day
   asking for it. Keep the dozen with a real mechanic as free-standing enrichment, and stop treating the rest as
   a build queue.

Order I would build in: the open grapher (the engine exists), the data desk (a built tool already takes custom
data), the number line (most days, and math-4 has already asked), then tape diagram and area model (434 days, no
supply), then the key science asks.

## Per-tool table (all 272)

Columns: think = does the loop force the target thinking; fb = WORLD or MARK; fun 0 to 3; dist = OWN or TEMPLATE;
basis S = spec sections read, C = concept paragraph only, I = idea.md exists but no spec.md. Mechanic names are
those of section A. "loop" is not repeated per row: the mechanic column is the loop with the theme removed.

| id | subject | grade | format | kind | mechanic | think | fb | fun | dist | reuse | basis | verdict | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pattern-block-windows | math | k | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | REWORK | open pattern-block/shape composer K-2 |
| shape-spy | math | k | explorer | EXPLORER | BROWSE | partly | MARK | 1 | TEMPLATE | topic | C | DROP | the real room does this better |
| sheep-count | math | k | showdown | TEACHER-SHOW | SHOW | partly | WORLD | 1 | OWN | unit | C | REWORK | counting mode of ten-frame/counters instrument |
| snack-scale | math | k | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | S | REWORK | compare mode of one balance instrument |
| ten-frame-spillover | math | k | sandbox | INSTRUMENT | CONSTRUCT | partly | WORLD | 1 | OWN | unit | S | REWORK | open ten-frame and double ten-frame (56 days g1-2); tool writes the equation |
| toy-box-sort | math | k | sort | MECHANIC-GAME | SORT | yes | WORLD | 1 | TEMPLATE | topic | C | DROP | real objects |
| who-wins | math | k | showdown | TEACHER-SHOW | PICK | partly | WORLD | 1 | TEMPLATE | topic | C | DROP | real objects; same seesaw as snack-scale |
| balance-the-beam | math | 1 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | S | REWORK | true/false and missing-block mode of balance instrument |
| bead-slider | math | 1 | simulator | INSTRUMENT | CONSTRUCT | partly | WORLD | 1 | TEMPLATE | unit | S | REWORK | base-ten blocks instrument; bead string is not the course model |
| class-poll | math | 1 | data | INSTRUMENT | DATA | yes | WORLD | 2 | OWN | strand | C | KEEP | open: teacher types the question, real class votes |
| clock-shop | math | 1 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | strand | C | KEEP | open geared clock, grades 1-3 |
| crayon-boxes | math | 1 | tycoon | MECHANIC-GAME | TURNS | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | bundle/unbundle mode of base-ten blocks instrument |
| make-ten-machine | math | 1 | puzzle | MECHANIC-GAME | TRANSFORM | yes | WORLD | 2 | OWN | unit | C | KEEP | strategy choice is the thinking; m1 fact strategies |
| number-path-rescue | math | 1 | race | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | S | DROP | type the missing number; hundred-hop is live |
| paperclip-ruler | math | 1 | lab | MODEL | BENCH | partly | WORLD | 1 | OWN | topic | C | DROP | measuring must be done with real objects |
| picky-robot-shapes | math | 1 | builder | MECHANIC-GAME | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | REWORK | mode of shape composer |
| pizza-party | math | 1 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | equal-share partitioner g1-3 |
| story-replay | math | 1 | story | MECHANIC-GAME | PICK | yes | WORLD | 2 | OWN | strand | C | KEEP | the story replays what your equation says; all story types K-2 |
| fact-rally | math | 2 | arcade | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | year | C | REWORK | one no-clock fluency engine shared with multiplication-dungeon |
| garden-grid | math | 2 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 1 | TEMPLATE | unit | C | REWORK | grid/array instrument (garden cluster) |
| jump-line | math | 2 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | strand | S | REWORK | becomes THE open number line; drop the fixed 12+8+6+12 item script |
| lost-and-found | math | 2 | mystery | SKINNED-QUIZ | DEDUCE | partly | MARK | 1 | TEMPLATE | topic | C | REWORK | problem set on a tape-diagram instrument |
| lunch-line-data | math | 2 | data | INSTRUMENT | DATA | yes | WORLD | 1 | TEMPLATE | unit | C | REWORK | data-display maker (picture, bar, line plot) |
| place-value-vault | math | 2 | escape | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | unit | S | REWORK | base-ten blocks plus place-value chart instrument |
| equal-groups-zoo | math | 3 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | REWORK | array/equal-groups instrument (linked picture, array, skip count, equation) |
| fence-builder | math | 3 | builder | INSTRUMENT | DESIGN | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | grid area/perimeter instrument |
| fraction-trail | math | 3 | map | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | strand | S | REWORK | fraction mode of number line; equals math-4 "number line splitter" ask |
| graph-glow-up | math | 3 | builder | INSTRUMENT | DATA | yes | WORLD | 1 | TEMPLATE | unit | C | REWORK | scale choice in data-display maker |
| kitchen-lab | math | 3 | lab | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP | mass and volume need real measuring; three topics bundled |
| multiplication-dungeon | math | 3 | arcade | SKINNED-QUIZ | PICK | partly | MARK | 2 | TEMPLATE | year | S | KEEP | honest practice tool: spaced return, strategy hint, no countdown |
| pattern-painter | math | 3 | mystery | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | REWORK | open multiplication-table colourer; drop the bundled two-step part |
| shape-family-tree | math | 3 | sort | MECHANIC-GAME | SORT | yes | MARK | 1 | TEMPLATE | unit | C | REWORK | one shape-hierarchy instrument g3-5 (15 days) |
| tile-the-floor | math | 3 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | grid area instrument |
| area-model-builder | math | 4 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | strand | S | KEEP | open it to any factors: THE area model (208 days g3-7) |
| community-plot-planner | math | 4 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | day | C | KEEP | math-4 day 90 key tool, verdict "Fits", 9 asks |
| fraction-wall-duel | math | 4 | cards | MECHANIC-GAME | PICK | partly | MARK | 2 | OWN | day | C | REWORK | math-4 asks: number line, past 1, deck picker |
| growth-spurt | math | 4 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | days | C | REWORK | math-4 days 81, 83, 86; 7 asks (parts open alone, numbers rule) |
| money-and-meters | math | 4 | simulator | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | strand | S | KEEP | four linked decimal views; generalise to g5 |
| quilt-block-studio | math | 4 | studio | STUDIO | STUDIO | partly | WORLD | 2 | OWN | unit | C | SHELF |  |
| recipe-scaler | math | 4 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 1 | TEMPLATE | days | C | REWORK | math-4 key on days 26, 35; 8 asks (parts open alone, number line) |
| road-trip-logbook | math | 4 | simulator | SKINNED-QUIZ | PICK | partly | MARK | 0 | TEMPLATE | day | C | DROP | math-4: "does not fit days 72 to 76"; replace by column-practice template |
| rule-machine | math | 4 | puzzle | MECHANIC-GAME | MODEL | yes | WORLD | 2 | TEMPLATE | days | C | REWORK | math-4 days 7-8; 5 asks; base of function-table instrument |
| stadium-count | math | 4 | explorer | EXPLORER | BROWSE | partly | MARK | 2 | TEMPLATE | unit | C | REWORK | one powers-of-ten zoom with zoom-by-tens |
| unit-ladder | math | 4 | race | INSTRUMENT | CONSTRUCT | yes | MARK | 1 | OWN | unit | S | REWORK | conversion table = ratio-table instrument |
| box-packer | math | 5 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | KEEP | open unit-cube volume builder g5-7 |
| camp-cook-share-out | math | 5 | simulator | INSTRUMENT | CONSTRUCT | yes | WORLD | 1 | TEMPLATE | unit | C | REWORK | sharing mode of tape/fraction-strip instrument |
| expression-escape | math | 5 | escape | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| fraction-kitchen | math | 5 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | S | REWORK | common-unit mode of fraction strip/number line |
| grocery-run | math | 5 | builder | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP | word-problem set with a budget |
| sea-search-grid | math | 5 | map | MECHANIC-GAME | PICK | yes | WORLD | 2 | OWN | unit | S | KEEP | search game as a mode of the coordinate-plane instrument |
| seed-sprout-data | math | 5 | lab | INSTRUMENT | DATA | partly | MARK | 1 | TEMPLATE | topic | C | REWORK | line plot in data-display maker |
| shape-sieve | math | 5 | roleplay | MECHANIC-GAME | SORT | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | shape-hierarchy instrument (with shape-family-tree) |
| shrink-ray | math | 5 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | REWORK | fraction x fraction mode of area model |
| two-rule-race | math | 5 | simulator | INSTRUMENT | CONSTRUCT | partly | WORLD | 1 | TEMPLATE | topic | C | REWORK | coordinate plane plus function table |
| zoom-by-tens | math | 5 | explorer | EXPLORER | BROWSE | partly | WORLD | 2 | TEMPLATE | unit | C | REWORK | powers-of-ten zoom (with stadium-count) |
| balance-puzzle | math | 6 | puzzle | INSTRUMENT | TRANSFORM | yes | WORLD | 2 | TEMPLATE | strand | C | REWORK | hanger mode of balance instrument (equation balance 21 days g6-8) |
| deep-sea-dive | math | 6 | map | INSTRUMENT | CONSTRUCT | yes | MARK | 1 | TEMPLATE | unit | S | REWORK | vertical number line and four-quadrant plane |
| expression-garden | math | 6 | builder | INSTRUMENT | CONSTRUCT | partly | WORLD | 1 | TEMPLATE | unit | C | REWORK | algebra tiles / area model |
| how-many-fit | math | 6 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | S | KEEP | measurement division on bars; matches m6-divide-fractions |
| net-folder | math | 6 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | KEEP | open net builder and folder (net 12 days g6-7) |
| question-lab | math | 6 | sort | SKINNED-QUIZ | SORT | partly | MARK | 1 | OWN | topic | C | DROP |  |
| sign-shop | math | 6 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | KEEP | cut-and-slide polygon decomposer |
| summer-stand | math | 6 | tycoon | MODEL | TURNS | yes | WORLD | 1 | TEMPLATE | unit | C | REWORK | linked table, graph, equation instrument |
| aquarium-builder | math | 7 | builder | SKINNED-QUIZ | DESIGN | partly | MARK | 1 | TEMPLATE | topic | C | DROP | fold into cube builder |
| big-wheel-small-wheel | math | 7 | lab | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | KEEP | light see-why: unroll and wedge rearrangement |
| blueprint-studio | math | 7 | studio | STUDIO | STUDIO | partly | WORLD | 2 | OWN | unit | C | SHELF | triangle part belongs in dynamic geometry |
| carnival-odds | math | 7 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | chance simulator instrument g7-12 |
| clay-cutting-bench | math | 7 | lab | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | topic | C | REWORK | one 3D slicer for g7, g10, g12 |
| expression-match | math | 7 | cards | MECHANIC-GAME | TRANSFORM | yes | MARK | 2 | TEMPLATE | unit | C | SHELF |  |
| hot-air-and-sandbags | math | 7 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | S | REWORK | course model is the number line (38 days g7); balloon as optional mode |
| intersection-angles | math | 7 | puzzle | SKINNED-QUIZ | PICK | partly | MARK | 0 | TEMPLATE | topic | C | DROP |  |
| jellybean-jar | math | 7 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | sampling simulator shared with sample-machine |
| phone-plan-showdown | math | 7 | roleplay | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| remainder-loop | math | 7 | lab | MODEL | MODEL | yes | WORLD | 2 | OWN | day | C | KEEP | exact match to m7-decimal-expansion (a Curio Class day) |
| tax-and-tip | math | 7 | tycoon | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | S | REWORK | ratio table and double number line instrument; spec bundles two units |
| data-detective | math | 8 | data | INSTRUMENT | DATA | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | scatter and line fit in data desk, own data |
| function-machine-factory | math | 8 | puzzle | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | REWORK | function table/machine instrument |
| ski-slope-designer | math | 8 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | S | REWORK | slope-triangle mode of coordinate plane |
| snow-globe-maker | math | 8 | tycoon | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP | keep only the pour test as a see-why |
| square-root-hunt | math | 8 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | zoom mode of number line |
| square-slicer | math | 8 | puzzle | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | KEEP | light see-why dissection |
| transformation-dock | math | 8 | studio | MECHANIC-GAME | TRANSFORM | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | merge with rigid-motion-twins into transformation instrument |
| correlation-guessing-game | math | 9 | arcade | SKINNED-QUIZ | PICK | partly | MARK | 2 | OWN | topic | C | SHELF |  |
| equation-golf | math | 9 | puzzle | MECHANIC-GAME | TRANSFORM | yes | WORLD | 2 | TEMPLATE | strand | S | KEEP | has a "Your equation" box; move economy is the thinking |
| exponent-rule-builder | math | 9 | puzzle | SKINNED-QUIZ | PICK | partly | MARK | 1 | OWN | topic | C | DROP |  |
| graph-story-lab | math | 9 | explorer | EXPLORER | BROWSE | partly | MARK | 1 | TEMPLATE | topic | C | DROP | duplicates story-graphs (selfcheck) |
| intersection-quest | math | 9 | race | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP | two-trains is live |
| model-my-world | math | 9 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | REWORK | data-fit mode of graphing tool |
| polynomials-as-numbers | math | 9 | builder | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | KEEP | light see-why, own idea |
| unit-sense | math | 9 | mystery | SKINNED-QUIZ | DEDUCE | partly | MARK | 1 | OWN | topic | C | SHELF |  |
| which-model-wins | math | 9 | data | MODEL | DATA | yes | WORLD | 3 | TEMPLATE | unit | S | KEEP | held-back rows decide the winner |
| circle-theorem-explorer | math | 10 | explorer | INSTRUMENT | BROWSE | partly | WORLD | 1 | TEMPLATE | unit | C | REWORK | dynamic construction view (Geometry ask) |
| coordinate-proof-lab | math | 10 | sandbox | INSTRUMENT | CONSTRUCT | yes | MARK | 1 | TEMPLATE | unit | C | REWORK | coordinate plane with slope and distance readouts |
| proof-tower | math | 10 | puzzle | MECHANIC-GAME | TRANSFORM | yes | WORLD | 2 | OWN | strand | S | KEEP | its compass sandbox should become the Geometry ask |
| ramp-and-roof | math | 10 | builder | SKINNED-QUIZ | DESIGN | partly | MARK | 1 | TEMPLATE | topic | C | SHELF |  |
| slice-and-stack | math | 10 | explorer | EXPLORER | MODEL | partly | WORLD | 2 | TEMPLATE | unit | C | REWORK | 3D slicer |
| conic-focus-finder | math | 12 | explorer | EXPLORER | BROWSE | partly | WORLD | 1 | TEMPLATE | topic | C | REWORK | 3D slicer |
| data-desk-distributions | math | 12 | data | INSTRUMENT | DATA | partly | MARK | 1 | TEMPLATE | strand | C | REWORK | open data desk with own data (dot plot, histogram, box plot 76 days) |
| flight-planner | math | 12 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | SHELF |  |
| function-family-reunion | math | 12 | explorer | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | strand | S | REWORK | transformation mode of THE graphing tool (176 days) |
| game-show-strategist | math | 12 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | topic | C | REWORK | presets in chance simulator |
| hole-hunter | math | 12 | puzzle | SKINNED-QUIZ | PICK | partly | MARK | 1 | OWN | topic | C | DROP |  |
| identity-proof-race | math | 12 | race | MECHANIC-GAME | TRANSFORM | yes | MARK | 2 | TEMPLATE | topic | S | SHELF |  |
| optimization-workshop | math | 12 | builder | MODEL | MODEL | partly | WORLD | 1 | TEMPLATE | topic | C | DROP | duplicates packaging-challenge (selfcheck) |
| polar-rose-studio | math | 12 | studio | STUDIO | STUDIO | partly | WORLD | 2 | OWN | topic | C | SHELF |  |
| rain-gauge | math | 12 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | S | KEEP | let Slices take any function: the riemann instrument (9 days) |
| sample-machine | math | 12 | simulator | MODEL | MODEL | yes | WORLD | 3 | TEMPLATE | strand | S | KEEP | statistics simulation (45 days) and Algebra II s07 ask |
| slope-field-garden | math | 12 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 3 | OWN | unit | S | KEEP | already has "Your own"; slope field days |
| solid-spinner | math | 12 | explorer | EXPLORER | MODEL | partly | WORLD | 2 | TEMPLATE | topic | C | REWORK | 3D slicer / solids of revolution |
| speedometer | math | 12 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | KEEP | derivative drawn live |
| zoom-to-the-limit | math | 12 | explorer | INSTRUMENT | BROWSE | yes | WORLD | 2 | OWN | unit | C | REWORK | zoom and secant feature of graphing tool |
| beaver-builders | science | k | simulator | MODEL | MODEL | partly | WORLD | 2 | OWN | topic | C | SHELF |  |
| shade-builder | science | k | builder | MODEL | DESIGN | yes | WORLD | 2 | OWN | topic | C | SHELF | real sun is the lesson |
| terrarium-pal | science | k | creature | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | topic | S | SHELF |  |
| weather-wardrobe | science | k | data | TEACHER-SHOW | SHOW | partly | WORLD | 1 | OWN | year | C | SHELF |  |
| nature-inventor | science | 1 | builder | SKINNED-QUIZ | DESIGN | partly | MARK | 1 | OWN | topic | C | SHELF |  |
| shadow-puppet-studio | science | 1 | studio | STUDIO | BENCH | partly | WORLD | 2 | OWN | topic | C | DROP | a flashlight is cheaper and better |
| sky-diary | science | 1 | explorer | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | strand | C | REWORK | one sky model: Earth, moon, sun from any point of view (g1, g5, g8) |
| who-s-my-baby | science | 1 | cards | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| fast-or-slow | science | 2 | timeline | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| island-maker | science | 2 | studio | STUDIO | STUDIO | yes | WORLD | 3 | OWN | topic | C | SHELF |  |
| plant-experiment-shelf | science | 2 | lab | MODEL | BENCH | partly | WORLD | 1 | TEMPLATE | topic | C | DROP | grow real beans |
| climate-postcards | science | 3 | data | EXPLORER | DATA | partly | MARK | 1 | TEMPLATE | topic | C | SHELF |  |
| fossil-clues | science | 3 | lab | MODEL | DEDUCE | partly | WORLD | 2 | TEMPLATE | unit | C | REWORK | g3 "past-environment model" (8 days) |
| life-cycle-wheel | science | 3 | sort | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | unit | C | REWORK | g3 "life-cycle model" (12 days): build and compare, not card sort |
| magnet-maze | science | 3 | puzzle | MECHANIC-GAME | MODEL | yes | WORLD | 3 | OWN | unit | C | REWORK | g3 non-contact interactions ask; keep maze as Recess |
| puppy-traits | science | 3 | explorer | SKINNED-QUIZ | SORT | partly | MARK | 1 | OWN | topic | C | DROP |  |
| tug-of-war-arena | science | 3 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | S | REWORK | g3 pendulum and balanced-push ask; spec's force numbers break the ask |
| wolf-pack-survival | science | 3 | simulator | MODEL | MODEL | partly | WORLD | 1 | OWN | topic | C | SHELF |  |
| bowling-lab | science | 4 | lab | MODEL | BENCH | yes | WORLD | 2 | TEMPLATE | topic | C | SHELF | ramp-and-collide cluster |
| canyon-reader | science | 4 | mystery | EXPLORER | DEDUCE | partly | WORLD | 2 | TEMPLATE | topic | C | SHELF |  |
| contraption-workshop | science | 4 | builder | MECHANIC-GAME | DESIGN | yes | WORLD | 3 | OWN | unit | C | REWORK | partly answers g4 circuit paths; needs a plain loop view |
| erosion-table | science | 4 | simulator | MODEL | BENCH | yes | WORLD | 2 | OWN | unit | S | REWORK | light no-kit backup for the stream table; g5 mountain ask is different |
| secret-code-signals | science | 4 | puzzle | MODEL | MODEL | yes | WORLD | 2 | OWN | topic | C | SHELF |  |
| town-planner-disaster-ready | science | 4 | tycoon | MODEL | TURNS | partly | WORLD | 2 | TEMPLATE | topic | C | SHELF | town-sim cluster |
| world-layers-map | science | 4 | map | INSTRUMENT | BROWSE | yes | WORLD | 2 | OWN | strand | C | KEEP | map-layer instrument (g4, g6 plate motion, physics sea floor) |
| community-solutions | science | 5 | roleplay | SKINNED-QUIZ | BRANCH | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| mystery-powders | science | 5 | mystery | MODEL | BENCH | yes | WORLD | 2 | OWN | topic | S | SHELF | real powders are the lesson; no-kit backup only |
| particle-zoom | science | 5 | explorer | EXPLORER | BROWSE | partly | WORLD | 2 | TEMPLATE | unit | C | REWORK | one particle model g5-chem |
| shadow-clock | science | 5 | lab | MODEL | BENCH | yes | WORLD | 1 | TEMPLATE | topic | C | REWORK | sky model |
| sphere-connections | science | 5 | cards | MECHANIC-GAME | TURNS | partly | MARK | 2 | OWN | topic | C | SHELF | does not answer g5 "water shares" |
| star-lanterns | science | 5 | lab | MODEL | BENCH | yes | WORLD | 1 | OWN | topic | C | DROP | flashlights |
| cell-city | science | 6 | explorer | EXPLORER | BROWSE | partly | MARK | 2 | TEMPLATE | unit | S | REWORK | g6 virtual microscope ask (scale and field of view missing) |
| earth-s-calendar | science | 6 | timeline | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | SHELF |  |
| front-line | science | 6 | data | EXPLORER | DATA | yes | WORLD | 2 | OWN | topic | C | SHELF |  |
| ocean-conveyor | science | 6 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | REWORK | g6 day 86 ocean circulation; ESS layered-ocean |
| plate-puzzle | science | 6 | puzzle | MODEL | SORT | yes | WORLD | 2 | OWN | unit | C | REWORK | g6 "plate motion on a map" days 106-107 |
| raindrop-s-journey | science | 6 | story | SKINNED-QUIZ | BRANCH | no | WORLD | 1 | OWN | topic | C | DROP | "its choices are physics": a molecule does not choose |
| rock-recycler | science | 6 | simulator | MODEL | BRANCH | partly | WORLD | 1 | OWN | topic | C | REWORK | rock-history part of the g6 plate ask |
| energy-pyramid | science | 7 | builder | MODEL | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | C | KEEP | g7 matter through an ecosystem; biology energy pyramid and carbon reservoir |
| invasive-species-alert | science | 7 | story | MODEL | BRANCH | partly | MARK | 2 | TEMPLATE | topic | C | SHELF |  |
| leaf-factory | science | 7 | tycoon | MODEL | TURNS | partly | WORLD | 2 | OWN | unit | C | REWORK | biology sealed-jar gas tool (atom tracking) |
| made-from | science | 7 | explorer | EXPLORER | BROWSE | no | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| nerve-signal-relay | science | 7 | race | MODEL | MODEL | yes | WORLD | 3 | OWN | topic | C | SHELF |  |
| particle-party | science | 7 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | particle model |
| predator-prey-island | science | 7 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | S | KEEP | g7 "an ecosystem population model" (8 days); biology population model |
| reaction-kitchen | science | 7 | lab | MODEL | BENCH | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | g7 reaction temperature by amount; atoms regrouping |
| resource-map | science | 7 | map | EXPLORER | BROWSE | partly | WORLD | 1 | TEMPLATE | topic | C | REWORK | layer in the map-layer instrument |
| copy-of-a-copy | science | 8 | lab | MODEL | MODEL | yes | WORLD | 3 | OWN | topic | C | SHELF |  |
| crash-test-lab | science | 8 | lab | MODEL | BENCH | yes | WORLD | 2 | TEMPLATE | unit | S | REWORK | g8 collisions key ask wants mass/speed/energy graphs in kg, m/s, J |
| flower-lure | science | 8 | builder | MECHANIC-GAME | DESIGN | yes | WORLD | 2 | OWN | topic | C | SHELF |  |
| fossil-and-bone-bench | science | 8 | lab | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | SHELF |  |
| gene-pool | science | 8 | simulator | MODEL | MODEL | partly | WORLD | 2 | TEMPLATE | unit | C | REWORK | g8 crosses over generations; five ideas bundled |
| half-pipe-energy | science | 8 | simulator | MODEL | MODEL | yes | WORLD | 3 | OWN | unit | C | KEEP | kinetic energy against mass and speed (part 2 of the g8 ask) |
| hazard-forecaster | science | 8 | data | MODEL | DATA | yes | WORLD | 2 | OWN | topic | C | SHELF |  |
| town-footprint | science | 8 | simulator | MODEL | MODEL | partly | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| wave-tank | science | 8 | sandbox | INSTRUMENT | MODEL | yes | WORLD | 2 | OWN | strand | C | KEEP | g8 "a wave with adjustable amplitude and frequency" (4 days) |
| carrying-capacity | science | 9 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | S | KEEP | biology population model, key, days 60-73 |
| climate-dashboard | science | 9 | data | EXPLORER | DATA | partly | WORLD | 1 | TEMPLATE | topic | C | DROP | warming-evidence-desk is at selfcheck |
| feedback-loop-builder | science | 9 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | strand | C | KEEP | causal-loop / stock-and-flow instrument (system model, carbon stock and flow) |
| lake-commons | science | 9 | tycoon | MECHANIC-GAME | TURNS | yes | WORLD | 3 | TEMPLATE | unit | C | REWORK | biology fishery and species protection, days 142-155 |
| membrane-gatekeeper | science | 9 | arcade | SKINNED-QUIZ | PICK | no | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| mitosis-mixer | science | 9 | sort | SKINNED-QUIZ | SORT | partly | MARK | 0 | TEMPLATE | topic | C | DROP |  |
| orbit-lab | science | 9 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | physics orbit step model wants the step table |
| protein-factory | science | 9 | puzzle | SKINNED-QUIZ | TRANSFORM | partly | MARK | 1 | OWN | unit | C | REWORK | biology DNA-to-protein code, days 15-19 |
| tree-of-life | science | 9 | explorer | EXPLORER | BROWSE | partly | WORLD | 2 | OWN | topic | C | SHELF |  |
| bond-battle | science | 10 | cards | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP | chemistry asks for particle attraction, not a card game |
| equilibrium-seesaw | science | 10 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | S | KEEP | chemistry "collision and equilibrium tool" (5 days) |
| hand-warmer-lab | science | 10 | lab | MODEL | DESIGN | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | chemistry energy accounting / energy balance (6 days) |
| circuit-builder | science | 11 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 3 | OWN | strand | S | KEEP | add a one-loop mode for g4 circuit paths; physics coil and magnet |
| curling-stones | science | 11 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | one force-and-motion model for g3, g8, physics |
| hot-meets-cold | science | 11 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | close to g6 "particle collisions across a wall" |
| sound-studio | science | 11 | studio | STUDIO | STUDIO | yes | WORLD | 3 | OWN | unit | C | SHELF |  |
| spectrum-explorer | science | 11 | explorer | EXPLORER | BROWSE | no | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| population-dashboard | science | 12 | data | EXPLORER | DATA | partly | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| secret-keeper | computer-science | k | sort | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| attic-gadget-box | computer-science | k-2 | timeline | SKINNED-QUIZ | SORT | no | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| morning-meeting-board | computer-science | k-2 | showdown | TEACHER-SHOW | SHOW | partly | WORLD | 1 | OWN | topic | C | DROP |  |
| question-jar | computer-science | k-2 | sort | TEACHER-SHOW | SORT | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| tablet-buddy | computer-science | k-2 | story | SKINNED-QUIZ | BRANCH | no | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| tap-to-start-puppets | computer-science | k-2 | sandbox | INSTRUMENT | MODEL | yes | WORLD | 2 | OWN | unit | C | SHELF |  |
| who-uses-this-device | computer-science | k-2 | explorer | EXPLORER | BROWSE | no | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| adventure-outline-cards | computer-science | 3-5 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | unit | C | REWORK | one flowchart tracer with chore-flowcharts |
| fair-survey-kit | computer-science | 3-5 | data | MODEL | DATA | yes | WORLD | 1 | TEMPLATE | unit | C | SHELF |  |
| family-tech-vote | computer-science | 3-5 | roleplay | SKINNED-QUIZ | BROWSE | partly | MARK | 1 | TEMPLATE | topic | C | DROP | stakeholder-card cluster |
| inside-the-keypress | computer-science | 3-5 | explorer | EXPLORER | BROWSE | partly | WORLD | 1 | TEMPLATE | topic | C | SHELF |  |
| inventors-hall | computer-science | 3-5 | timeline | SKINNED-QUIZ | SORT | no | MARK | 1 | TEMPLATE | topic | C | DROP | timeline cluster |
| job-shadow-day | computer-science | 3-5 | story | SKINNED-QUIZ | BRANCH | no | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| marble-ramp-trials | computer-science | 3-5 | lab | MODEL | BENCH | yes | WORLD | 1 | OWN | topic | C | DROP | roll a real marble |
| team-code-relay | computer-science | 3-5 | builder | MECHANIC-GAME | CONSTRUCT | partly | WORLD | 2 | OWN | unit | C | SHELF |  |
| three-route-rules | computer-science | 3-5 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | topic | C | SHELF |  |
| leaf-sorter-ai | computer-science | 5 | lab | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | SHELF |  |
| accessibility-test-team | computer-science | 6-8 | builder | MODEL | MODEL | yes | WORLD | 2 | OWN | unit | C | SHELF |  |
| ai-code-inspector | computer-science | 6-8 | puzzle | MECHANIC-GAME | DEDUCE | yes | WORLD | 2 | TEMPLATE | topic | C | SHELF | merge with pull-request-review |
| ai-fit-check | computer-science | 6-8 | sort | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| algorithm-audit | computer-science | 6-8 | roleplay | SKINNED-QUIZ | BRANCH | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| chore-flowcharts | computer-science | 6-8 | builder | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | TEMPLATE | strand | C | REWORK | flowchart tracer instrument |
| county-connection-grant | computer-science | 6-8 | map | SKINNED-QUIZ | DESIGN | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| eras-of-computing | computer-science | 6-8 | timeline | SKINNED-QUIZ | SORT | no | MARK | 0 | TEMPLATE | topic | C | DROP |  |
| industry-device-tour | computer-science | 6-8 | explorer | EXPLORER | BROWSE | no | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| metadata-x-ray | computer-science | 6-8 | simulator | MODEL | MODEL | partly | WORLD | 2 | OWN | topic | C | SHELF |  |
| packet-race | computer-science | 6-8 | race | MECHANIC-GAME | MODEL | yes | WORLD | 2 | TEMPLATE | unit | C | SHELF |  |
| ai-evaluator | computer-science | 9-12 | lab | SKINNED-QUIZ | DATA | partly | MARK | 1 | TEMPLATE | topic | C | SHELF |  |
| api-playground | computer-science | 9-12 | sandbox | INSTRUMENT | CONSTRUCT | yes | WORLD | 2 | OWN | unit | C | SHELF |  |
| catalog-column-rules | computer-science | 9-12 | data | INSTRUMENT | DATA | yes | WORLD | 1 | TEMPLATE | topic | C | SHELF |  |
| cloud-through-time | computer-science | 9-12 | timeline | SKINNED-QUIZ | SORT | no | MARK | 0 | TEMPLATE | topic | C | DROP |  |
| coin-cell-greenhouse | computer-science | 9-12 | simulator | MECHANIC-GAME | CONSTRUCT | yes | WORLD | 3 | OWN | unit | C | SHELF |  |
| computing-team-stories | computer-science | 9-12 | explorer | EXPLORER | BROWSE | no | WORLD | 0 | TEMPLATE | topic | C | DROP |  |
| dice-in-the-chatbot | computer-science | 9-12 | lab | MODEL | MODEL | yes | WORLD | 3 | OWN | topic | C | SHELF |  |
| emerging-tech-pitch | computer-science | 9-12 | studio | SKINNED-QUIZ | STUDIO | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| network-architect | computer-science | 9-12 | builder | MECHANIC-GAME | DESIGN | yes | WORLD | 2 | TEMPLATE | unit | C | SHELF |  |
| pull-request-review | computer-science | 9-12 | mystery | MECHANIC-GAME | DEDUCE | yes | WORLD | 2 | TEMPLATE | topic | C | SHELF |  |
| sorting-showdown | computer-science | 9-12 | simulator | MODEL | MODEL | partly | WORLD | 2 | TEMPLATE | topic | C | SHELF |  |
| sprint-board | computer-science | 9-12 | builder | SKINNED-QUIZ | TURNS | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| e-bike-buyer | cte | 6-8 | story | MODEL | BRANCH | partly | WORLD | 2 | TEMPLATE | topic | C | SHELF |  |
| economy-checkup | cte | 6-8 | data | EXPLORER | DATA | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| snow-season-prices | cte | 6-8 | tycoon | MECHANIC-GAME | TURNS | yes | WORLD | 2 | TEMPLATE | unit | C | SHELF | merge with startup-booth |
| startup-shares | cte | 6-8 | simulator | MODEL | MODEL | yes | WORLD | 2 | OWN | topic | C | SHELF |  |
| compound-interest-head-start | cte | 9-12 | simulator | MODEL | MODEL | yes | WORLD | 2 | TEMPLATE | topic | C | SHELF | could serve Algebra I exponential days |
| covered-insurance-claims | cte | 9-12 | escape | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| hospital-shift | cte | 9-12 | story | SKINNED-QUIZ | BRANCH | no | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| interview-simulator | cte | 9-12 | roleplay | SKINNED-QUIZ | PRODUCE | partly | MARK | 1 | OWN | topic | S | SHELF | chips and a self-check list; cannot hear an answer |
| path-planner | cte | 9-12 | builder | INSTRUMENT | DESIGN | partly | WORLD | 1 | TEMPLATE | topic | C | SHELF |  |
| prototype-lab | cte | 9-12 | lab | SKINNED-QUIZ | DESIGN | partly | WORLD | 1 | TEMPLATE | topic | C | DROP | design-challenge-studio is at selfcheck |
| startup-booth | cte | 9-12 | tycoon | MECHANIC-GAME | TURNS | yes | WORLD | 2 | TEMPLATE | unit | C | SHELF |  |
| the-credit-card-diaries | cte | 9-12 | story | MODEL | BRANCH | partly | WORLD | 2 | TEMPLATE | unit | C | SHELF |  |
| fridge-goal-chart | health-pe | k-2 | builder | SKINNED-QUIZ | PRODUCE | no | MARK | 0 | TEMPLATE | topic | C | DROP | a paper chart on the fridge is the better tool |
| parachute-teamwork | health-pe | k-2 | showdown | TEACHER-SHOW | SHOW | no | WORLD | 0 | OWN | topic | C | DROP | a screen parachute in place of a real one |
| body-systems-tour | health-pe | 3-5 | explorer | EXPLORER | BROWSE | no | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| fitness-circuit | health-pe | 3-5 | race | TEACHER-SHOW | SHOW | partly | WORLD | 2 | OWN | year | C | SHELF | a projector timer a PE teacher would really use |
| growing-up-q-a | health-pe | 3-5 | explorer | EXPLORER | BROWSE | no | WORLD | 0 | OWN | topic | C | DROP | district-policy risk, no interaction |
| playbook | health-pe | 3-5 | builder | MECHANIC-GAME | DESIGN | yes | WORLD | 2 | OWN | unit | C | SHELF |  |
| recess-upstander | health-pe | 3-5 | roleplay | SKINNED-QUIZ | BRANCH | partly | WORLD | 1 | TEMPLATE | topic | C | DROP | branching social-story cluster |
| goal-tracker | health-pe | 6-8 | creature | STUDIO | PRODUCE | partly | WORLD | 1 | TEMPLATE | unit | C | DROP | a log on a shared school device |
| pressure-point | health-pe | 6-8 | story | SKINNED-QUIZ | BRANCH | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| relationship-spectrum | health-pe | 6-8 | roleplay | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| screen-week | health-pe | 6-8 | data | EXPLORER | DATA | partly | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| stress-toolkit | health-pe | 6-8 | sandbox | EXPLORER | BROWSE | partly | WORLD | 1 | TEMPLATE | unit | C | DROP | calm-corner is built |
| partner-skill-coach | health-pe | 6-12 | puzzle | MECHANIC-GAME | PICK | yes | MARK | 2 | OWN | strand | C | SHELF | needs filmed clips |
| fitness-program-designer | health-pe | 9-12 | builder | INSTRUMENT | DESIGN | yes | MARK | 1 | OWN | unit | C | SHELF |  |
| health-claim-checker | health-pe | 9-12 | mystery | MECHANIC-GAME | DEDUCE | yes | WORLD | 2 | TEMPLATE | unit | C | SHELF |  |
| weekend-substance-choices | health-pe | 9-12 | story | SKINNED-QUIZ | BRANCH | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| friend-moves-practice | sel | k-2 | roleplay | SKINNED-QUIZ | BRANCH | partly | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| first-impressions-check | sel | 9-12 | mystery | MECHANIC-GAME | BRANCH | yes | WORLD | 2 | OWN | topic | C | SHELF | your own snap guess is the data |
| asl-bingo-night | world-languages | k-12 | cards | MECHANIC-GAME | PICK | yes | MARK | 2 | TEMPLATE | unit | I | SHELF | no spec.md; blocked on video |
| asl-family-tree | world-languages | k-12 | builder | SKINNED-QUIZ | SORT | partly | MARK | 1 | TEMPLATE | unit | I | DROP | no spec.md; blocked on video |
| asl-hello-booth | world-languages | k-12 | showdown | TEACHER-SHOW | SHOW | partly | WORLD | 1 | TEMPLATE | unit | I | DROP | no spec.md; cannot check a child's signing |
| calendario-vivo | world-languages | k-12 | sandbox | EXPLORER | BROWSE | no | WORLD | 1 | TEMPLATE | topic | C | DROP |  |
| el-restaurante | world-languages | k-12 | roleplay | MECHANIC-GAME | PRODUCE | yes | WORLD | 2 | OWN | unit | C | SHELF |  |
| hola-hallway | world-languages | k-12 | showdown | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | SHELF |  |
| mi-casa | world-languages | k-12 | explorer | EXPLORER | BROWSE | partly | WORLD | 1 | TEMPLATE | unit | C | DROP |  |
| mi-día | world-languages | k-12 | timeline | INSTRUMENT | CONSTRUCT | partly | WORLD | 1 | OWN | unit | C | DROP |  |
| sign-parameters-lab | world-languages | k-12 | lab | MODEL | MODEL | yes | WORLD | 3 | OWN | unit | I | SHELF | no spec.md; blocked on video for every dial setting |
| deaf-culture-explorer | world-languages | 6-12 | explorer | EXPLORER | BROWSE | partly | WORLD | 2 | TEMPLATE | unit | I | SHELF | no spec.md; blocked on video by Deaf signers |
| detective-del-pasado | world-languages | 6-12 | mystery | MECHANIC-GAME | DEDUCE | yes | WORLD | 3 | OWN | unit | C | SHELF | the tense is the clue |
| face-the-grammar | world-languages | 6-12 | puzzle | MECHANIC-GAME | PICK | yes | MARK | 2 | OWN | unit | I | SHELF | no spec.md; blocked on video |
| mundo-hispano | world-languages | 6-12 | map | EXPLORER | BROWSE | partly | MARK | 1 | TEMPLATE | unit | C | DROP |  |
| por-dónde | world-languages | 6-12 | map | MECHANIC-GAME | PRODUCE | yes | WORLD | 3 | OWN | unit | C | SHELF | tourists walk exactly what you say |
| verb-conjugation-race | world-languages | 6-12 | race | SKINNED-QUIZ | PICK | partly | MARK | 1 | TEMPLATE | topic | C | DROP |  |
| asl-story-theater | world-languages | 9-12 | studio | STUDIO | STUDIO | yes | WORLD | 2 | OWN | unit | I | SHELF | no spec.md; blocked on video |
| consejero | world-languages | 9-12 | roleplay | MECHANIC-GAME | PRODUCE | yes | MARK | 2 | OWN | unit | C | SHELF |  |
| debate-en-español | world-languages | 9-12 | roleplay | STUDIO | PRODUCE | partly | MARK | 1 | OWN | unit | S | SHELF | self-checked paragraph against a model |
