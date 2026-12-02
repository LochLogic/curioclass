STATUS: DONE
Source: _scratch\codex-night\reports\v18-prog-math-K.md
Counts: align 8, owner 2, stale 0, disagree 0.

### 1. data/progressions/math.csv:18 mk-measurable-attributes | align | safety

Why: Unit 3 already requires light sealed objects, plain room-temperature water, a tray and immediate drying. Day 56 assigns the pour to the adult, and the child directs it and explains the comparison (docs/courses/math-kindergarten/s03.md:53,118 and data/plans/math-kindergarten/days.csv:57).

Edit: data/progressions/math.csv:18 [skill_id=mk-measurable-attributes, notes] | `and the endpoint error.` | `and the endpoint error. Teacher: use light sealed objects for hefting. For capacity, the child directs an adult to pour a small amount of room-temperature water between unbreakable cups over a tray. Stop and dry spills immediately. Use water only. A child can direct and explain the comparison while staying dry.`

Edit: docs/courses/math-kindergarten/frame.md:58 | `3's pouring (water, sand, or beans and rice)` | `3's child-directed adult pour (room-temperature water only, unbreakable cups, tray and towel, child stays dry)`

Edit: docs/courses/math-kindergarten/frame.md:118 | `Water and sand for pouring: a towel plan, and an alternative with beans or rice for children who cannot get wet` | `Use light sealed objects for hefting. For capacity, the child stays dry, directs an adult to pour a little room-temperature water between unbreakable cups over a tray, and explains which holds more. Stop and dry spills immediately.`

Edit: docs/courses/math-kindergarten/s03.md:126 | `The frame's beans or rice alternative is not used; children who cannot get wet use dry paper scoops or the adult demonstration (field 8).` | `A child can stay dry, direct the adult's water pour and explain the comparison. Dry paper scoops are for handling rehearsal (field 8).`

Edit: data/plans/math-kindergarten/days.csv:57 [day=56, note] | `offer dry paper scoops or teacher demonstration for children who cannot get wet. No tasting, sand dust or real food required.` | `the child can stay dry, direct the adult’s water pour and explain which vessel holds more. Use dry paper scoops only to rehearse handling. No tasting, sand or food.`

Edit: data/plans/math-kindergarten/days.csv:57 [day=56, supplies] | `dry paper scoops (no-kit alternative)` | `dry paper scoops (handling rehearsal only)`

Ripple: data/progressions/parts/math-k2.csv:18 (hefting or pouring); docs/courses/math-kindergarten/frame.md:58,118; docs/courses/math-kindergarten/s03.md:126,151; data/plans/math-kindergarten/days.csv:57; courses/math-kindergarten/u03-3/d056.md:6. Historical mentions: docs/reviews/claude-lens-sources-math-kindergarten-s03-2026-11-17.md:5 and docs/reviews/claude-fix-math-kindergarten-s03-2026-11-17.md:13.

### 2. data/progressions/math.csv:21 mk-build-compose-shapes | align | safety

Why: The day 52 safety cell requires paper strips and folded joins, while its goal, supplies and evidence labels still direct the teacher to use straws and clay. The written section already specifies adult-cut paper and no small connectors for this build (docs/courses/math-kindergarten/u03-2.md:40).

Edit: data/progressions/math.csv:21 [skill_id=mk-build-compose-shapes, notes] | `sticks and clay balls` | `large blunt paper strips and large folded paper joins prepared by the teacher`

Edit: data/progressions/math.csv:21 [skill_id=mk-build-compose-shapes, notes] | `(Compose and Count with Flat Shapes).` | `(Compose and Count with Flat Shapes). Teacher: inspect the pieces, remove loose or damaged joins, and supervise tabletop building.`

Edit: data/plans/math-kindergarten/days.csv:53 [day=52, goal] | `Build flat shapes with straws and clay and compare straw lengths directly.` | `Build flat shapes with paper strips and folded joins and compare strip lengths directly.`

Edit: data/plans/math-kindergarten/days.csv:53 [day=52, supplies] | `blunt straws (household stand-in: paper strips); modeling clay (household stand-in: soft paper joins)` | `large blunt paper strips and large folded paper joins prepared by the teacher`

Edit: data/plans/math-kindergarten/days.csv:53 [day=52, shows] | `Build flat shapes with straws and clay = s03-X52 s03-F3-build; compare straw lengths directly = s03-F6-length` | `Build flat shapes with paper strips and folded joins = s03-X52 s03-F3-build; compare strip lengths directly = s03-F6-length`

Edit: docs/courses/math-kindergarten/frame.md:118 | `building shapes from straws and clay and drawing them` | `building shapes from large blunt paper strips and large folded paper joins and drawing them`

Edit: docs/courses/math-kindergarten/s03.md:118 | `Day 52 uses blunt strips and soft paper joins if clay is unsuitable. Check allergies and exclude small swallowable joins; keep materials out of mouths and wash hands afterward.` | `On day 52 use large blunt paper strips and large folded paper joins prepared by the teacher. Inspect the pieces, discard loose or damaged joins, supervise tabletop building, keep materials out of mouths and wash hands afterward.`

Edit: docs/courses/math-kindergarten/s03.md:76 | `| 52 | build | produce | Builds a triangle from straws of new lengths | Build shapes from straws and clay, line up straws to compare |` | `| 52 | build | produce | Builds a triangle from paper strips of new lengths | Build shapes from paper strips and folded joins, line up strips to compare |`

Edit: docs/courses/math-kindergarten/s03.md:147 | `| 52 | 52 | Application | Build flat shapes with straws and clay and compare straw lengths directly.` | `| 52 | 52 | Application | Build flat shapes with paper strips and folded joins and compare strip lengths directly.`

Edit: docs/courses/math-kindergarten/s03.md:207 | `| 52 | Build flat shapes with straws and clay and compare straw lengths directly. | Application` | `| 52 | Build flat shapes with paper strips and folded joins and compare strip lengths directly. | Application`

Edit: data/plans/math-kindergarten/materials.csv:200 [material=blunt straws and modeling clay, material] | `blunt straws and modeling clay` | `large blunt paper strips and large folded paper joins`

Edit: data/plans/math-kindergarten/materials.csv:200 [material=blunt straws and modeling clay, note] | `No-kit wide paper strips and soft folded-paper joins.` | `Use teacher-cut wide paper strips and large folded paper joins.`

Ripple: data/progressions/parts/math-k2.csv:21; docs/courses/math-kindergarten/frame.md:118; docs/courses/math-kindergarten/s03.md:76,118,147,207; data/plans/math-kindergarten/days.csv:53; data/plans/math-kindergarten/materials.csv:200; courses/math-kindergarten/u03-2/d051.md:6; courses/math-kindergarten/u03-2/d052.md:6; courses/math-kindergarten/u03-4/d059.md:6; data/plans/math-kindergarten/source-map.csv:119 (base title and source goal). The example also appears as source wording in data/standards/ccss-math-standards.txt:37, docs/courses/math-kindergarten/s03.md:50, docs/agents/catalog/batches/math-x-1.md:103 and docs/agents/audit/clashes-k8.md:55.

### 3. data/progressions/math.csv:13 mk-decompose-to-10; mk-fluency-within-5; mk-teen-ten-ones | align | safety

Why: The activities are named in all three progression notes. The safeguards are already in the course: supervised handling and drawn substitutes in docs/courses/math-kindergarten/s05.md:110 and s06.md:113, non-swallowable pieces in s08.md:122, and low tabletop builds in s07.md:120 and data/plans/math-kindergarten/days.csv:138.

Edit: data/progressions/math.csv:13 [skill_id=mk-decompose-to-10, notes] | `IM Kindergarten unit 5 sections A and C.` | `IM Kindergarten unit 5 sections A and C. Teacher: use large intact pieces that cannot be swallowed. Supervise at a table, keep pieces out of mouths, and switch to large paper squares or drawings if suitable pieces are unavailable.`

Edit: data/progressions/math.csv:15 [skill_id=mk-fluency-within-5, notes] | `(Fluency within 5).` | `(Fluency within 5). Teacher: use large intact pieces that cannot be swallowed. Supervise at a table, keep pieces out of mouths, and switch to large paper squares or drawings if suitable pieces are unavailable.`

Edit: data/progressions/math.csv:16 [skill_id=mk-teen-ten-ones, notes] | `(10 Ones and Some More).` | `(10 Ones and Some More). Teacher: use large intact pieces that cannot be swallowed. Supervise at a table, keep pieces out of mouths, and switch to large paper squares or drawings if suitable pieces are unavailable. Keep towers low on the table.`

Ripple: data/progressions/parts/math-k2.csv:13,15,16 (the same loose-piece activities).

### 4. data/progressions/math.csv:21 mk-build-compose-shapes | align | content

Why: Two equilateral triangles sharing a side make a rhombus with 60- and 120-degree angles. Unit 3 already asks children to reconstruct a nonsquare rectangle with matching right triangles, while unit 7 uses halves of a square (docs/courses/math-kindergarten/s03.md:51 and s07.md:118).

Edit: data/progressions/math.csv:21 [skill_id=mk-build-compose-shapes, notes] | `two triangles with full sides touching make a rectangle` | `cut a paper rectangle along a diagonal, then fit the two resulting right triangles back together along that diagonal to recover the rectangle`

Ripple: data/progressions/parts/math-k2.csv:21. The question about two particular triangles in data/standards/ccss-math-standards.txt:38 and docs/courses/math-kindergarten/s03.md:51 is already correct.

### 5. data/progressions/math.csv:13 mk-decompose-to-10 | align | content

Why: Unit 5 F1 counts a reversal as the same split. Its key gives one pair for 0 and 1 and two pairs for every total from 2 through 10, including empty parts for 2 and 3 (docs/courses/math-kindergarten/s05.md:21,49,53).

Edit: data/progressions/math.csv:13 [skill_id=mk-decompose-to-10, notes] | `Decompose each number up to 10 into pairs in more than one way (7 is 5 and 2, 4 and 3, 6 and 1) with objects` | `Show 0 as 0 and 0, and 1 as 0 and 1. For each total 2 to 10, show at least two different pairs. Reversing the same parts counts as one split. Model the pairs (7 is 5 and 2, 4 and 3, 6 and 1) with objects`

Edit: data/progressions/math.csv:13 [skill_id=mk-decompose-to-10, notes] | `Zero cases may be shown once and then left out of practice.` | `Keep empty parts available, including 0 and 2 and 0 and 3.`

Edit: docs/courses/math-kindergarten/frame.md:120 | `Each number to 10 broken into pairs in more than one way, with objects` | `One split for 0 (0 and 0) and 1 (0 and 1), and at least two different pairs for each total from 2 to 10, including empty parts where needed. A reversal counts as the same split. Show the splits with objects`

Edit: docs/courses/math-kindergarten/s05.md:53 | `two different pairs are recorded for each positive total` | `two different pairs are recorded for each total from 2 to 10`

Ripple: data/progressions/parts/math-k2.csv:13; docs/courses/math-kindergarten/frame.md:120; docs/courses/math-kindergarten/s05.md:53.

### 6. data/progressions/math.csv:3 mk-count-on-from | owner | standard coverage

Why: K.CC.A.2 covers any start in the known sequence (data/standards/ccss-math-standards.txt:15), but the scored unit 6 task is seven through twelve (docs/courses/math-kindergarten/s06.md:52). Unit 8 already includes a nondecade start at sixty-seven, explicitly echoed in courses/math-kindergarten/u08-3/key-teacher.md:608-612; asking children to continue after hearing only the start changes the required practice.

Edit: data/progressions/math.csv:3 [skill_id=mk-count-on-from, notes] | `Numbers within the sequence the child knows, mostly within 20, later to 100 in jumps from decades.` | `Begin within 20. As the known sequence grows, give spoken starts throughout it, including nondecades above 20. For example, start at 47 and count through 52. Children need no written numeral or addition problem.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:106 | `Keep starting at a decade and counting to 100 as a five-minute choice on day 146, inside its counting work.` | `In day 146's five-minute counting routine, give 47 as the spoken start and ask children to count through 52 without echoing the intervening words. Use one repetition for this unscored practice. Keep starting at a decade and counting to 100 as a separate optional five-minute choice.`

Edit: docs/courses/math-kindergarten/s08.md:222 | `Rotate starting numbers within twenty; practice ones and tens to one hundred.` | `Rotate starting numbers within twenty, then include nondecades above twenty once the higher sequence is known. On day 146, give 47 and ask children to count through 52. Practice ones and tens to one hundred.`

Edit: data/plans/math-kindergarten/days.csv:147 [day=146, note] | `Count on from a decade as an optional 5-minute extension.` | `In day 146's five-minute counting routine, give 47 as the spoken start and ask children to count through 52 without echoing the intervening words. Use one repetition for this unscored practice. Count on from a decade as an optional 5-minute extension.`

Edit: docs/courses/math-kindergarten/s08.md:151 | `Count on from a decade as an optional 5-minute extension.` | `In day 146's five-minute counting routine, give 47 as the spoken start and ask children to count through 52 without echoing the intervening words. Use one repetition for this unscored practice. Count on from a decade as an optional 5-minute extension.`

Edit: courses/math-kindergarten/u08-3/d146.md:24 | `Echoed partial stretches are practice; no independent full recital.` | `Echoed partial stretches are practice; no independent full recital. Use one repetition in this five-minute block for an unscored start. Say “Start at forty-seven and count through fifty-two.” Wait for forty-seven, forty-eight, forty-nine, fifty, fifty-one, fifty-two.`

Ripple: data/progressions/parts/math-k2.csv:3; docs/courses/math-kindergarten/s08.md:151,222; data/plans/math-kindergarten/days.csv:147. The general echo instruction recurs at courses/math-kindergarten/u08-3/d147.md:24, courses/math-kindergarten/u08-3/d148.md:24, courses/math-kindergarten/u08-3/d149.md:24, courses/math-kindergarten/u08-3/d150.md:24 and courses/math-kindergarten/u08-3/d151.md:24. The separate optional decade extension also appears in docs/courses/math-kindergarten/frame.md:123, docs/courses/math-kindergarten/u08-3.md:86 and docs/reviews/consolidation/step4-E2/census.csv:3900 (historical).

Options: Keep the existing within-twenty independent sample and higher echoed stretches, or give all children a short higher nondecade start with no supplied continuation in the existing oral routine.

Recommend: Use the short unscored start after the higher sequence has been taught, keeping the unit 6 score and the separate ones-and-tens and fluency rosters.

### 7. data/progressions/math.csv:19 mk-shapes-positions; mk-analyze-shapes | owner | standard coverage

Why: Unit 3 collects flat names and positions, and unit 7 carries that evidence forward and collects solid names, sizes, turns and environmental positions (docs/courses/math-kindergarten/s03.md:48-49, s07.md:51-52,175-176 and scope-and-sequence.md:94). Moving the unmarked standards changes which skill owns the completed work.

Edit: data/progressions/math.csv:19 [skill_id=mk-shapes-positions, standard] | `K.G.A.1; K.G.A.2` | `~K.G.A.1; ~K.G.A.2`

Edit: data/progressions/math.csv:19 [skill_id=mk-shapes-positions, notes] | `(in front of and behind added).` | `(in front of and behind added). Starts both codes with flat shapes and six position words in unit 3. mk-analyze-shapes finishes both with solids in unit 7.`

Edit: data/progressions/math.csv:20 [skill_id=mk-analyze-shapes, standard] | `K.G.A.3; K.G.B.4` | `K.G.A.3; K.G.B.4; K.G.A.1; K.G.A.2`

Edit: data/progressions/math.csv:20 [skill_id=mk-analyze-shapes, notes] | `(Describe, Compare, and Create Solid Shapes).` | `(Describe, Compare, and Create Solid Shapes). Name cubes, cones, cylinders and spheres in the environment and across sizes and orientations, and describe where they are.`

Edit: docs/courses/math-kindergarten/frame.md:118 | `K.G.A.1; K.G.A.2; K.G.B.5; K.G.B.6; K.MD.A.1; K.MD.A.2` | `K.G.B.5; K.G.B.6; K.MD.A.1; K.MD.A.2. Start K.G.A.1 and K.G.A.2 with flat shapes and positions; unit 7 completes both.`

Edit: docs/courses/math-kindergarten/frame.md:122 | `mk-analyze-shapes | K.G.A.3; K.G.B.4 |` | `mk-analyze-shapes | K.G.A.3; K.G.B.4; K.G.A.1; K.G.A.2 (complete the two naming codes begun in unit 3) |`

Ripple: data/progressions/parts/math-k2.csv:19,20; docs/courses/math-kindergarten/frame.md:118,122. Historical ownership references: docs/reviews/progression-computer-science-2026-11-19.md:34; docs/reviews/frame-math-kindergarten-2026-11-14.md:87; docs/reviews/frame-dance-grades-k-to-2-codex-2026-11-25.md.log:6543; docs/reviews/frame-music-grades-k-to-2-codex-2026-11-25.md.log:6122. Day-level code lists identify what a day samples and still apply.

Options: Keep the naming skill as owner and document the solid-shape evidence it receives later, or mark unit 3 as starting both standards and assign completion to the solid-shape skill in unit 7.

Recommend: Assign completion to unit 7, where the missing solid-shape evidence is actually gathered.

### 8. data/progressions/math.csv:12 mk-add-sub-expressions; mk-teen-ten-ones | align | standard coverage

Why: K.OA.A.1 permits objects, actions and drawings, and K.NBT.A.1 permits a drawing or equation (data/standards/ccss-math-standards.txt:24,29). Unit 4 already scores actions, models and equation matches by component, while unit 6 says “A labeled drawing suffices” and keeps a separate written or dictated equation task (docs/courses/math-kindergarten/s04.md:49-54 and s06.md:51).

Edit: data/progressions/math.csv:16 [skill_id=mk-teen-ten-ones, notes] | `recording with an equation` | `recording each composition or decomposition with a drawing or an equation`

Edit: data/progressions/math.csv:12 [skill_id=mk-add-sub-expressions, notes] | `write and read addition and subtraction expressions and simple equations` | `read addition and subtraction expressions and simple equations`

Edit: data/progressions/math.csv:12 [skill_id=mk-add-sub-expressions, notes] | `(Addition and Subtraction Expressions).` | `(Addition and Subtraction Expressions). Children may read, dictate or write an equation for their model. A child can also demonstrate the operation with objects, actions or a drawing.`

Edit: docs/courses/math-kindergarten/frame.md:121 | `drawings, recorded as an equation (18 = 10 + 8)` | `drawings, recording each composition or decomposition with a drawing or an equation (18 = 10 + 8)`

Edit: docs/courses/math-kindergarten/frame.md:119 | `K.OA.A.1 meaning and symbols are gathered together in the days 79 to 83 observation record` | `The days 79 to 83 record shows K.OA.A.1 meaning through actions, objects or drawings. Score the expression and equation matches separately for notation`

Edit: docs/courses/math-kindergarten/s04.md:52 | `F1 requires both actions, both expressions, equations with the total or remaining quantity on either side, and quantities explained in context, each heard in its own ask.` | `For F1, record both modeled actions and the quantities explained in context as evidence of operation meaning. Record both expression matches and the equation matches with the total or remaining quantity on either side as notation evidence. Use the separate asks already scheduled.`

Ripple: data/progressions/parts/math-k2.csv:12,16; docs/courses/math-kindergarten/frame.md:49,119,121; docs/courses/math-kindergarten/s04.md:52. Historical frame excerpt: docs/reviews/frame-media-arts-grades-k-to-2-codex-2026-11-25.md.log:5006.

### 9. docs/courses/math-kindergarten/scope-and-sequence.md:15 mk-one-to-one; mk-how-many; mk-sort-count; mk-count-sequence; mk-fluency-within-5 | align | downstream load

Why: Unit 1 already books 105 teacher minutes; unit 2 already collects through day 39, returns the last cohort on day 40 and scores the day 42 sort on day 44 after revision. Unit 8 already funds 30 counting minutes and a separate 35-minute fluency station per day (docs/courses/math-kindergarten/s01.md:43,51, s02.md:53,64,75 and s08.md:51,55,154).

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:13 | `These are planning budgets, not observed timings.` | `These are ordinary-day planning budgets. On evidence days use the unit's timed lesson parts and roster.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:15 | `**Observation windows:** for a planning class of thirty, reserve twenty center minutes on each named window day, with each child assigned a domain and a turn. Keep products from independent work for writing, drawing and construction; teacher time checks what the product cannot show. A closing assessment day reserves up to forty minutes for remaining children and interpretation. Response runs only in the named slots below; unit 4 uses its forty-minute closing block for ten minutes finishing evidence, ten interpreting and twenty responding, with no additional unit response on day 86. Except for unit 4, whose response is on its closing day, the next two named teaching days each use ten center minutes for response. This replaces center choices, adds no period and is counted once. Mid-unit 2 observes after instruction on days 34 to 36 and responds on days 37 and 38. Unit 2's full window has eighty center minutes before its closing day and forty minutes on it; other windows have 60 to 100 minutes before closing. Unit plans must allocate these minutes by domain and child, not ask every child to do every performance on the closing day.` | `**Observation windows:** Use each unit's roster for a planning class of thirty. The unit entries below give the days, turns and teacher minutes. Keep independent writing, drawing and construction products, give feedback and allow revision before scoring. Carry the same record into the closing day or course-level check. Unit 4 uses its closing day for finishing, interpretation and response; day 86 responds to the course-level check. Other units use their named return and response slots. Count each reserved minute once.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:40 | `Days 15 to 17 gather one-to-one counting once, ten assigned children per day for two minutes each. Day 18 closes that record for K.CC.B.4a;` | `Hear 8 children on each of days 15 to 17, 28 minutes daily, and 6 children on day 18, 21 minutes. Each conference takes 3.5 minutes, 105 minutes for thirty children. Day 18 closes eligible K.CC.B.4a records; score work first made on day 18 on day 19 after feedback and revision;`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:48 | `The **mid-unit assessment closes on day 36**, using observations on days 34 to 36` | `The **mid-unit assessment closes by cohort**, using observations on days 34 to 39`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:48 | `Ten children daily receive two-minute counting turns, twenty center minutes for thirty children. Respond on days 37 and 38, ten center minutes each.` | `Hear 5 children daily on days 34 to 39, 20 minutes daily. Close only eligible records on day 36. Respond on days 37 and 38 and return later cohorts on days 39 and 40, ten minutes each.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:48 | `Carry forward days 34 to 36 for count-out` | `Carry forward days 34 to 39 for count-out`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:48 | `Retain the day 41 sorting product; do not conference again on it.` | `Days 40 to 42 each reserve 20 minutes for ten final comparison turns; day 43 holds 20 minutes for absences and flagged gaps. Day 41 sorting is practice. Score the independent day 42 sort on day 44 after day 43 revision.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:102 | `ten assigned children daily at about 1.5 minutes each, fifteen center minutes.` | `10 assigned children daily at three minutes each, 30 minutes daily.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:102 | `ten assigned children daily at two minutes each, twenty center minutes.` | `10 assigned children daily in a 35-minute station: four separate 45-second asks and 15 seconds of transition per child use 32.5 minutes, leaving 2.5 minutes for setup and tidying.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:118 | `On observation-window days keep the full twenty-five-minute center block and shorten independent task repetition by five minutes instead.` | `On observation-window days protect the unit's full roster and station minutes. Take the five-minute reduction from unassessed task repetition or center choice outside those minutes.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:23 | `| Unit 1 | 960 | 810 |` | `| Unit 1 (17 teaching days, less 3 × 28 conference minutes) | 936 | 786 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:24 | `| Unit 2 | 1320 | 1300 |` | `| Unit 2 (exclude days 36 and 44, then 5 × 20 mid-unit and 4 × 20 final or makeup minutes. Separate paper time is 2 minutes on day 35, 13 on day 40, 6 on day 41 and 5 to launch the day 42 sort) | 1234 | 1225 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:30 | `| Unit 8 | 875 | 833 |` | `| Unit 8 (exclude day 151, then 3 × 30 counting minutes and 2 × 35 fluency-station minutes. Retain 42 nonmajor minutes) | 800 | 758 |`

Ripple: docs/courses/math-kindergarten/scope-and-sequence.md:13,15,19,23-24,30,32,34,40,48,102,118,120,128,135,143 (the shorter-year list folds day 39, which now has a cohort); docs/courses/math-kindergarten/s02.md:23; docs/courses/math-kindergarten/u02-5.md:159 (records the obsolete two-minute note); docs/courses/math-kindergarten/s08.md:29; docs/courses/math-kindergarten/s07.md:28 (annual percentage); data/plans/math-kindergarten/ledger.csv:166-168 (ten children daily). Historical figures or old windows: docs/reviews/claude-lens-sequence-math-kindergarten-s01-2026-11-17.md:3; docs/reviews/codex-write-math-kindergarten-s01-2026-11-16.md:11; docs/reviews/codex-write-math-kindergarten-s02-2026-11-16.md:10; docs/reviews/codex-write-math-kindergarten-s08-2026-11-16.md:11; docs/reviews/claude-lens-sequence-math-kindergarten-s08-2026-11-17.md:3; docs/reviews/sequence-math-kindergarten-fixes-2026-11-15.md:12,26,60; docs/reviews/units-read-math-kindergarten-2026-11-24.md:50,85; docs/reviews/units-structure-pass-math-2026-11-24.md:229; docs/reviews/consolidation/step4-E2/census.csv:3025,3053,3079,3107-3108,3135-3137,3253,3255-3256,3322.

### 10. docs/courses/math-kindergarten/scope-and-sequence.md:15 mk-shapes-positions; mk-measurable-attributes; mk-story-problems; mk-decompose-to-10; mk-count-to-20; mk-analyze-shapes | align | downstream load

Why: The general twenty-minute allowance misses unit 3’s two overlapping language rosters, unit 4’s 30 minutes of interviews, unit 5’s uneven cohorts, unit 6’s 90 minutes and unit 7’s early position and naming turns (docs/courses/math-kindergarten/s03.md:59, s04.md:56, s05.md:59, s06.md:58 and s07.md:58). These reservations are already in the units; the single shared paragraph edit in finding 9 and the table edits below use them without changing the school day.

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:58 | `**Days 58 to 63 form the end-of-unit window**, with day 63 closing it.` | `**Individual language evidence starts on day 47.** Hear 18 position words daily on days 47 to 56, 15 minutes daily. Also hear 20 shape names daily on days 50 to 56, 16 additional minutes daily, and the last 10 names on day 57, 8 minutes. On each of days 58 to 62 hear six children for 4.5 minutes each, 27 minutes daily. Close on day 63.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:68 | `**Days 79 to 83 gather the unit assessment**, closing on day 83:` | `**Day 79 reserves 20 minutes for the independent papers.** On each of days 80 to 82 hear ten children for three minutes each, 30 minutes in a 35-minute block. Day 83 closes the record for`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:78 | `**Days 100 to 103 form the end-of-unit window**, closing on day 103.` | `**Retain the papers from days 99 to 101.** Hear 5, 10 and 15 children on days 101, 102 and 103, respectively. At 2.25 minutes per child, reserve 11.25, 22.5 and 33.75 minutes. Day 103 closes eligible evidence.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:86 | `**Days 115 to 119 form the end-of-unit window**, closing on day 119. Use retained numeral and teen products plus one assigned oral counting performance per domain:` | `**On days 115 to 118 hear 8, 8, 8 and 6 children, respectively.** Each child receives four separate 45-second asks, three minutes total. Reserve 24, 24, 24 and 18 teacher minutes; close on day 119. Use retained numeral and teen products plus the four oral asks to cover`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:94 | `**Days 130 to 134 form the end-of-unit window**, closing on day 134.` | `**Collect positions on days 120 to 126:** 20 cells on each of days 120 and 121 (16 minutes daily), then 28 cells on each of days 122 to 126 (22 minutes daily). On days 127 to 129 hear cube and sphere from ten children daily, 17 minutes daily. On days 130 to 133 hear cylinder, cone and the feature description from 6, 8, 8 and 8 children, for 15, 20, 20 and 20 minutes. Day 134 closes the retained record.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:19 | `**Major-work share, one method:** minutes on major-cluster content divided by instructional minutes. Exclude Check and Respond days and rows closing mid-unit or observation assessments (days 36 and 151); also subtract the reserved observation minutes on other window days, so evidence time is not counted as instruction. Each remaining minute is counted once. The planning allocation retains thirty number minutes on each of the first five days and on sorting days 41 and 42; unit 3 retains five oral-counting minutes per teaching day; unit 7 retains forty number minutes on its first six teaching days and ten on later shape days; other teaching time is major work except the ten-minute geometry or measurement response slots on days 64, 65, 135 and 136. Those forty minutes stay in instructional time and are excluded from major work. Observation in sorting time does not consume its reserved number minutes. Embedded response on a teaching day stays instructional; whole course-level respond days are excluded.` | `**Major-work share, planned minutes:** Exclude whole Check and Respond days, and days 36 and 151. On other days subtract reserved observation time, including the day 43 makeup reservation and the full unit 8 fluency station. Deduct separately scheduled evidence papers and their reserved administration time once; concurrent paper inside a conference block adds no minutes. Keep embedded teaching and response in the denominator. Keep thirty number minutes on each of the first five days and on days 41 and 42. Unit 3 counts its oral counting time and the two unit 2 response slots. Unit 7 reports a range because its forty early number minutes and its position roster overlap. In units 4 and 8, keep geometry or measurement response outside major work. The table estimates these reservations for the 160-day plan. The observation reservations alone leave 7329.25 minutes including review. Separately timed evidence, directions and transitions account for another 155 minutes. On days 41 and 42 this leaves 34 and 35 minutes, including 30 protected number minutes each. Day 61 uses 3.5 of its five warm-up minutes for counting.`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:25 | `| Unit 3 | 980 | 110 |` | `| Unit 3 (subtract 10 × 15 for positions, 7 × 16 + 8 for names, 5 × 27 for measurement, and 10 + 12 + 4 + 6 for separate papers on days 58 to 61) | 643 | 108.5 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:26 | `| Unit 4 | 1060 | 1040 |` | `| Unit 4 (day 79 paper takes 20 minutes and days 80 to 82 each use 30 minutes of turns plus 5 for transitions) | 1015 | 995 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:27 | `| Unit 5 | 900 | 900 |` | `| Unit 5 (subtract 11.25 + 22.5 for turns before closing and 10 + 20 + 10 for papers on days 99 to 101) | 886.25 | 886.25 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:28 | `| Unit 6 | 820 | 820 |` | `| Unit 6 (subtract 24 + 24 + 24 + 18 for turns and 5 for the separate day 114 equation check) | 805 | 805 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:29 | `| Unit 7 | 760 | 320 |` | `| Unit 7 (subtract 2 × 16 + 5 × 22 for positions, 3 × 17 for the first names, 15 + 3 × 20 for final turns, and 9 + 4 + 4 for separate papers) | 555 | 160 to 312 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:32 | `| Total | 7975 | 6433 |` | `| Total | 7174.25 | 6023.75 to 6175.75 |`

Edit: docs/courses/math-kindergarten/scope-and-sequence.md:34 | `The reservation is **6433 / 7975 = 80.7 percent**, above the 75 percent planning line. Unit plans verify it from actual lesson-part minutes with the same exclusions.` | `The reservation gives **6023.75 to 6175.75 major minutes out of 7174.25**, or **84.0 to 86.1 percent** rounded. Both ends clear the 75 percent planning line. The range reflects the overlap in unit 7; it describes planned time. For unit 7, a conservative credit is 6 × 40 less the 120 early position minutes, plus eight later five-minute counting warm-ups. The upper bound is 2 × 40 + 4 × 38 + 8 × 10: the 22-minute position roster on days 122 to 125 leaves at most 38 minutes apiece.`

Ripple: docs/courses/math-kindergarten/scope-and-sequence.md:15,19,25-29,32,34,58,68,78,86,94,118,120,129,135,143 (day 49 is on the position roster and also listed as a fold-in); docs/courses/math-kindergarten/s03.md:23,158; docs/courses/math-kindergarten/s04.md:29; docs/courses/math-kindergarten/s05.md:29,144; docs/courses/math-kindergarten/s06.md:29; docs/courses/math-kindergarten/s07.md:28,148-152; data/plans/math-kindergarten/days.csv:64,104,131-135. Historical copies: docs/reviews/codex-write-math-kindergarten-s03-2026-11-16.md:10; docs/reviews/claude-lens-sequence-math-kindergarten-s03-2026-11-17.md:8; docs/reviews/codex-write-math-kindergarten-s04-2026-11-16.md:10; docs/reviews/claude-lens-sequence-math-kindergarten-s05-2026-11-17.md:7; docs/reviews/codex-write-math-kindergarten-s06-2026-11-16.md:11; docs/reviews/claude-lens-sequence-math-kindergarten-s06-2026-11-17.md:1; docs/reviews/codex-write-math-kindergarten-s07-2026-11-16.md:7; docs/reviews/claude-lens-sequence-math-kindergarten-s07-2026-11-17.md:4; docs/reviews/consolidation/step4-E2/census.csv:3754; docs/reviews/units-read-math-kindergarten-2026-11-24.md:50,85; docs/reviews/units-structure-pass-math-2026-11-24.md:229; docs/reviews/sequence-math-kindergarten-fixes-2026-11-15.md:26,60.

Owner list:

- Finding 6. Should every child practice continuing from a number such as 47 after hearing just the start? Recommend yes, in the existing oral counting time.
- Finding 7. Which unit should get final credit for naming and locating shapes? Recommend unit 7, with unit 3 credited for the flat-shape work.
