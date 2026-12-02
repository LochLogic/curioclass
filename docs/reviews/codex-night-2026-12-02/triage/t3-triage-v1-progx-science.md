STATUS: DONE
Source: _scratch\codex-night\reports\v1-progx-science.md
Counts: align 18, owner 3, stale 0, disagree 0.

### 1. data/progressions/science.csv:79, data/progressions/science.csv:80, data/progressions/science.csv:169 s6-particle-temperature, s6-insulator-design, chem-thermal-equilibrium | align | Safety

Why: Grade 6 unit 2 caps teacher-dispensed water at 40 °C on the four practical days, and Chemistry unit 5 checks tap water against the same ceiling and excludes kettles and hot plates (docs/courses/science-grade-6/s02.md:190, docs/courses/chemistry/s05.md:132,133). The grade 6 design row inherits the old limit by reference.

Edit: data/progressions/science.csv:79 (s6-particle-temperature, notes) | `hot water no hotter than a tap or kettle-cooled 60 C, kept by the teacher; spills wiped at once.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified.`

Edit: data/progressions/science.csv:80 (s6-insulator-design, notes) | `as for s6-particle-temperature; no glass containers for student-built designs.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified. Use no glass containers for student-built designs.`

Edit: data/progressions/science.csv:169 (chem-thermal-equilibrium, notes) | `water no hotter than a hot plate on low or a kettle poured by an adult; insulated cups; spills wiped at once.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified.`

Edit: docs/courses/science-grade-6/scope-and-sequence.md:71 | `Warm water is no hotter than 60 C, kept by the teacher; wipe spills at once and use no glass in student designs.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified. Use no glass in student designs.`

Edit: docs/courses/chemistry/frame.md:11 | `heat comes from hot tap water, a kettle the teacher handles, or a hot plate where the school has one.` | `heat comes from the source specified in the unit plan. In unit 5 the teacher checks and dispenses tap water at or below 40 °C. Other units may specify a teacher-operated kettle or a school hot plate.`

Edit: data/plans/chemistry/days.csv:65 (day 64, safety) | `hot tap water only, teacher checks temperature and handles any kettle or hot plate if used` | `teacher checks and dispenses tap water at or below 40 °C, no kettle or hot plate`

Edit: data/plans/chemistry/days.csv:66 (day 65, safety) | `hot tap water only, teacher checks temperature and handles any kettle or hot plate if used` | `teacher checks and dispenses tap water at or below 40 °C, no kettle or hot plate`

Edit: data/plans/chemistry/days.csv:67 (day 66, safety) | `hot tap water only and teacher checks temperature, teacher-only kettle or hot plate if used` | `teacher checks and dispenses tap water at or below 40 °C and warms the metal in it, no kettle or hot plate`

Ripple: docs/courses/science-grade-6/scope-and-sequence.md:71 • docs/courses/chemistry/frame.md:11 • data/plans/chemistry/days.csv:65,66,67 • data/progressions/parts/sci-68.csv:3,4 (band draft) • data/progressions/parts/sci-hs.csv:35 (band draft) • docs/reviews/claude-lens-sequence-science-grade-6-s02-2026-11-17.md:2 (review record) • docs/reviews/claude-lens-sequence-science-grade-6-s03-2026-11-17.md:6 (review record) • docs/reviews/claude-lens-sources-science-grade-6-s03-2026-11-17.md:6 (review record) • docs/reviews/consolidation/step4-E2/census.csv:4700 (review record).

### 2. data/progressions/science.csv:78, data/progressions/science.csv:113 s6-light-paths, s8-wave-amplitude-energy | align | Safety

Why: Grade 6 specifies flashlights in its frame and excludes lasers in its unit plan. Grade 8 explicitly rules out the viewer in both units that used it (docs/courses/science-grade-6/frame.md:143, docs/courses/science-grade-6/s01.md:135, docs/courses/science-grade-8/frame.md:143,144, docs/courses/science-grade-8/s02.md:187).

Edit: data/progressions/science.csv:78 (s6-light-paths, notes) | `no laser pointers into eyes; flashlights or low-power class 2 lasers only, beam kept below eye level.` | `Use flashlights only, with beams below eye level and away from faces.`

Edit: data/progressions/science.csv:113 (s8-wave-amplitude-energy, notes) | `The base's laser-and-mirror vibration viewer (lesson 3) is replaced by supplied displacement observations or cleared images and data unless the qualified safety read sets a controlled apparatus (a class 2 laser fixed by the teacher, beam and its reflection kept below eye level and stopped on a matte surface).` | `Use supplied displacement observations, cleared images or data for the vibration viewer.`

Edit: docs/courses/science-grade-8/frame.md:51 | `unless the safety read sets a controlled apparatus; speakers opened` | `only; speakers opened`

Edit: docs/courses/science-grade-8/frame.md:55 | `course is called finished; that read is the "safety read" the unit rows name for any laser apparatus.` | `course is called finished.`

Ripple: docs/courses/science-grade-8/frame.md:50,51,55 • data/progressions/parts/sci-68.csv:2 (band draft) • scripts/course_pages.py:135,136 (renderer substitution for the older exception) • docs/reviews/frame-science-grade-8-codex-rerun-2026-11-14.md:158 (historical review) • docs/reviews/frame-science-grade-6-2026-11-14.md:107 (historical review) • docs/reviews/DIGEST.md:220 (review record) • docs/reviews/consolidation/step4-E2/census.csv:4926,4942 (review record) • docs/reviews/consolidation/step4-E2/hand-list.csv:22,23 (review record) • docs/reviews/frame-science-6-8-fixes-2026-11-14.md:101,216 (review record).

### 3. data/progressions/science.csv:187 phys-electromagnetism | align | Safety

Why: Physics unit 5 reserves the powered circuit for the teacher station and specifies a teacher-set resistor, disconnection between readings and a stop for warming (docs/courses/physics/s05.md:129). A brief connection through that resistor is different from shorting the cell.

Edit: data/progressions/science.csv:187 (phys-electromagnetism, notes) | `low-voltage batteries only; coils and wires can get hot when shorted, so short circuits are brief and supervised; never use mains power.` | `Use the teacher’s inspected, current-limited 1.5 V alkaline circuit. Disconnect between brief readings and stop for warming or damage. Never short the cell or use mains electricity.`

Edit: docs/courses/physics/frame.md:125 | `battery voltage only; alkaline 1.5-volt cells only, never short a lithium, rechargeable or phone battery; a wire across a battery gets hot (short taps only); nothing plugged into the wall.` | `Use the teacher’s inspected, current-limited 1.5 V alkaline circuit. Disconnect between brief readings and stop for warming or damage. Never short the cell or use mains electricity.`

Ripple: docs/courses/physics/frame.md:125 • data/progressions/parts/sci-hs.csv:53 (band draft) • docs/reviews/frame-physics-2026-11-14.md:111 (review record).

### 4. data/progressions/science.csv:93 s7-reaction-energy, s7-design-optimize | align | Safety

Why: Grade 7 unit 2 explicitly replaces the live heater on day 24 because of hydrogen and burn hazards. The separate cup-device trials provide the assessed construction and retest, and the design row already points to the reaction-energy rule (docs/courses/science-grade-7/s02.md:136, docs/courses/science-grade-7/scope-and-sequence.md:27, data/progressions/science.csv:94).

Edit: data/progressions/science.csv:93 (s7-reaction-energy, notes) | `never tasted; the field-ration heater is a teacher demonstration in a ventilated room, since it gives off hydrogen and gets very hot.` | `never tasted. Use supplied observations of the ration heater. Students build, measure, modify and retest the separately specified supervised cup devices.`

Edit: docs/courses/science-grade-7/frame.md:62 | `the peroxide reaction, electrolysis, the` | `the peroxide reaction, electrolysis and`

Edit: docs/courses/science-grade-7/frame.md:63 | `ration heater, burning food), each under its own protocol; every` | `burning food), each under its own protocol; every`

Edit: docs/courses/science-grade-7/frame.md:148 | `never tasted; the ration heater is a teacher demonstration in a ventilated room (it gives off hydrogen and gets very hot).` | `never tasted. Use supplied observations of the ration heater.`

Edit: docs/courses/science-grade-7/frame.md:197 | `the frame names no brand and keeps it a teacher` | `the class uses supplied observations.`

Edit: docs/courses/science-grade-7/frame.md:198 | `demonstration. Pick: keep it (the base's anchor, safe as a demonstration); a photo or video of one, if used,` | `A photo or video of the heater, if used,`

Edit: docs/courses/science-grade-7/scope-and-sequence.md:29 | `The commercial heater is teacher-only in a ventilated room, with supplied observations the default.` | `Use supplied observations of the commercial heater.`

Edit: data/plans/science-grade-7/days.csv:25 (day 24, note) | `commercial heater is teacher-only in a ventilated room, hot and hydrogen-producing. Use supplied observation records by default.` | `use supplied observation records of the commercial heater because of hydrogen and burn hazards.`

Ripple: docs/courses/science-grade-7/frame.md:62,63,148,197,198 • docs/courses/science-grade-7/scope-and-sequence.md:29 • data/plans/science-grade-7/days.csv:25 • docs/courses/science-grade-7/s02.md:172 (generated day table, from day 24) • data/progressions/parts/sci-68.csv:17 (band draft) • docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:6501,7627 (review record) • docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3132 (review record) • docs/reviews/sample-read-loop-2026-11-16.md:38 (review record).

### 5. data/progressions/science.csv:64, data/progressions/science.csv:98 s5-particles, s7-photosynthesis | owner | Safety

Why: The no-tasting rule is already explicit in grade 5 unit 1 and grade 7 unit 4 (docs/courses/science-grade-5/s01.md:123, docs/courses/science-grade-7/s04.md:187). The report also proposes replacing grade 5’s two-source sugar task with recovery evidence, which would change what children cite on day 5 (docs/courses/science-grade-5/s01.md:229,230,231, docs/courses/science-grade-5/u01-2.md:55).

Edit: data/progressions/science.csv:64 (s5-particles, notes) | `sugar dissolved in water vanishes from sight but the water tastes sweet` | `sugar disappears from view when stirred into water, and the supplied food-safe account reports sweetness after the grains disappear`

Edit: data/progressions/science.csv:64 (s5-particles, notes) | `never taste in the lab; the teacher does any tasting demonstration with food-safe materials, or it is described.` | `No one tastes lab materials. Use the supplied food-safe account for the sugar comparison.`

Edit: data/progressions/science.csv:98 (s7-photosynthesis, notes) | `tasting of syrup or sap only under the school's food policy and with allergy checks.` | `Use plant mass and gas records for the maple case. No one tastes the samples.`

Edit: docs/courses/science-grade-5/frame.md:47 | `no tasting in the lab (the teacher does any taste demonstration with food-safe` | `no one tastes lab materials. For dissolved sugar, use the supplied`

Edit: docs/courses/science-grade-5/frame.md:48 | `materials, or it is described); seal only` | `food-safe account of sweetness; seal only`

Edit: docs/courses/science-grade-5/frame.md:144 | `sugar dissolved in water vanishes from sight but the water tastes sweet (the teacher's food-safe demonstration, or described)` | `sugar disappears from view when stirred into water, and the supplied food-safe account reports sweetness after the grains disappear`

Edit: docs/courses/science-grade-5/frame.md:144 | `no tasting by students.` | `no one tastes lab materials.`

Edit: docs/courses/science-grade-7/frame.md:150 | `Tasting syrup or sap only under the school's food policy with allergy checks.` | `Use plant mass and gas records for the maple case. No one tastes the samples.`

Edit: docs/courses/science-grade-7/scope-and-sequence.md:55 | `the default has no syrup tasting.` | `no one tastes sap or syrup.`

Ripple: docs/courses/science-grade-5/frame.md:47,48,144 • docs/courses/science-grade-7/frame.md:150 • docs/courses/science-grade-7/scope-and-sequence.md:55 • data/progressions/parts/sci-35.csv:31 (band draft) • data/progressions/parts/sci-68.csv:22 (band draft) • docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7629 (review record) • docs/reviews/frame-dance-grades-3-to-5-codex-2026-11-25.md.log:5576 (review record) • docs/reviews/frame-library-and-research-skills-grade-5-codex-2026-11-25.md.log:5940 (review record) • docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3134 (review record).

Options: Keep the existing food-safe account and appearance record, or revise the grade 5 source pair and its key to use a measured or supplied sugar-recovery record. Both options prohibit all lab tasting in both grades.

Recommend: Keep the existing pair so children still cite two records on day 5 and compare recovered salt on day 6.

### 6. data/progressions/science.csv:95 s7-food-molecules | align | Safety

Why: The unit assigns starch retention to supplied records and glucose movement to validated strips with matched controls. The course frame expressly excludes iodine (docs/courses/science-grade-7/s03.md:165, docs/courses/science-grade-7/frame.md:149).

Edit: data/progressions/science.csv:95 (s7-food-molecules, notes) | `The starch and sugar indicator tests are an application and extension of MS-PS1-2, not its proficiency evidence, which comes from the permitted properties compared in s7-reactions-atoms.` | `Use supplied records for starch retention and validated glucose strips with matched controls for the glucose comparison. These comparisons extend MS-PS1-2. Its proficiency evidence comes from the permitted properties compared in s7-reactions-atoms.`

Edit: data/progressions/science.csv:95 (s7-food-molecules, notes) | `indicator solutions (iodine, glucose strips) with eye protection; no tasting; the case is about a real health condition, discussed without asking students about their own.` | `Wear eye protection. No iodine or tasting. Use supplied glucose records if strips or matched controls cannot be validated. The case is about a real health condition, discussed without asking students about their own.`

Ripple: data/progressions/parts/sci-68.csv:19 (band draft) • docs/reviews/progression-science-codex-2026-11-13.md:154 (historical indicator-test wording) • docs/reviews/consolidation/step4-E2/census.csv:4836 (review record) • docs/reviews/consolidation/step4-E2/hand-list.csv:404 (review record).

### 7. data/progressions/science.csv:121 s8-earth-sun-moon | align | Safety

Why: The grade 8 scope explicitly replaces solar viewing with supplied sky records (docs/courses/science-grade-8/scope-and-sequence.md:53). The modeled eclipse and the records already provide the needed evidence.

Edit: data/progressions/science.csv:121 (s8-earth-sun-moon, notes) | `never look at the sun directly or through a lens; eclipse viewing only through certified viewers or a pinhole projector.` | `Use supplied sky records and an indoor lamp-and-globe model. Do not aim eyes, lenses or instruments at the Sun.`

Edit: docs/courses/science-grade-8/frame.md:146 | `Never look at the sun, even in an eclipse, without certified viewers; the teacher keeps them.` | `Use supplied sky records and an indoor lamp-and-globe model. Do not aim eyes, lenses or instruments at the Sun.`

Ripple: docs/courses/science-grade-8/frame.md:146 • data/progressions/parts/sci-68.csv:45 (band draft).

### 8. data/progressions/science.csv:207 ess-streams-floods | owner | Safety

Why: Day 59 already requires the gauge and photo route when the stream cannot be measured from the bank, but its safety cell and the frame authorize shallow-water work under conditions (data/plans/earth-and-space-science/days.csv:60, docs/courses/earth-and-space-science/frame.md:13,136). The report also offers a schoolyard tray as a replacement on day 59, while the current scope assigns that investigation to the paving comparison on day 61 (docs/courses/earth-and-space-science/scope-and-sequence.md:72).

Edit: data/progressions/science.csv:207 (ess-streams-floods, notes) | `stream work only where the school already permits it, from the bank or in water below knee height in low flow, never after rain, with gloves, cuts covered and handwashing; the schoolyard infiltration and runoff test is the default.` | `Measure discharge from an approved bank under adult supervision, at a site with slow flow and water below knee height. Use the published gauge record and local stream photographs if bank measurement is impractical. Cancel fieldwork after rain or at the first thunder. Keep cuts covered, wear gloves and wash hands. The schoolyard infiltration and runoff test is the default for the runoff comparison.`

Edit: docs/courses/earth-and-space-science/frame.md:13 | `stream work only in shallow, slow water below the knee, from the bank where possible, never after rain, with gloves, cuts covered and hands washed after` | `measure stream discharge from the bank only, under adult supervision at an approved site with slow flow and water below knee height, never after rain, with gloves, cuts covered and hands washed after`

Edit: docs/courses/earth-and-space-science/frame.md:136 | `stream work: shallow, slow water below the knee, from the bank where possible, with an adult, never after rain; stream water: gloves on, cuts covered, hands washed after; thunder: outdoor work stops at the first thunder; cold water: measure from the bank only, no wading, when the water or air is below about 10 °C` | `stream discharge: measure from an approved bank only, under adult supervision at a site with slow flow and water below knee height, never after rain. Use the gauge and photo records if bank measurement is impractical. Wear gloves, cover cuts, wash hands and stop outdoor work at the first thunder`

Edit: data/plans/earth-and-space-science/days.csv:60 (day 59, goal) | `Measure the discharge of a nearby stream with a tape measure, a float and a stopwatch, from the bank where possible.` | `Measure the discharge of a nearby stream from an approved bank using a tape measure, a float and a stopwatch, or compute discharge from the supplied gauge and photo records.`

Edit: data/plans/earth-and-space-science/days.csv:60 (day 59, safety) | `stream work: shallow, slow water below the knee, from the bank where possible, with an adult, never after rain; stream water: gloves on, cuts covered, hands washed after; thunder: outdoor work stops at the first thunder; cold water: measure from the bank only, no wading, when the water or air is below about 10 °C` | `stream discharge: measure from an approved bank only, under adult supervision at a site with slow flow and water below knee height, never after rain. Use the gauge and photo records if bank measurement is impractical. Wear gloves, cover cuts, wash hands and stop outdoor work at the first thunder`

Ripple: docs/courses/earth-and-space-science/frame.md:13,136 • data/plans/earth-and-space-science/days.csv:60 (goal and safety) • docs/courses/environmental-science/frame.md:13,121, docs/courses/environmental-science/scope-and-sequence.md:173, data/plans/environmental-science/days.csv:43 (similar knee-depth language in a separate sampling activity) • docs/reviews/sequence-earth-and-space-science-2026-11-24.md:84 (review record) • docs/reviews/sequence-earth-and-space-science-fixes-2026-11-24.md:20 (review record).

Options: Keep the bank-or-gauge task and the separate day 61 tray. A second option is to retain the frame’s conditional, school-authorized wading rule and revise the day 59 note. A third is to retain bank-only fieldwork but authorize a tray fallback and specify the practical evidence it can supply.

Recommend: Keep the bank-only discharge task and the existing gauge and photo fallback, record the field measurement still owed, and keep the tray on day 61.

### 9. data/progressions/science.csv:203 ess-geologic-time-numbers, chem-nuclear-processes | owner | Prerequisite

Why: Concurrent Chemistry enrollment is permitted, but elective day 26 treats half-life as retrieval and Chemistry models the data on day 107 (docs/courses/earth-and-space-science/frame.md:3,237, data/plans/earth-and-space-science/days.csv:27, data/plans/chemistry/days.csv:108). Teaching the decay model for the first time inside the elective changes what that day teaches.

Edit: data/progressions/science.csv:203 (ess-geologic-time-numbers, notes) | `both retrieval.` | `both are retrieval for students who have completed the core work. If Chemistry unit 8 is still ahead, start the day 26 decay task with a worked parent-fraction table for 0, 1 and 2 half-lives (1, 1/2 and 1/4 remaining). Have the student explain the constant fraction and then solve the existing dated example with the supplied relation.`

Edit: data/plans/earth-and-space-science/days.csv:27 (day 26, note) | `Retrieval: half-life as a qualitative model (chem-nuclear-processes); logarithms and rational inputs (alg2-logarithms; alg2-exponential-growth-rational-inputs).` | `Retrieve chem-nuclear-processes if already taught. If Chemistry unit 8 is still ahead, start the day 26 decay task with a worked parent-fraction table for 0, 1 and 2 half-lives (1, 1/2 and 1/4 remaining). Have the student explain the constant fraction and then solve the existing dated example with the supplied relation. Retrieve logarithms and rational inputs (alg2-logarithms; alg2-exponential-growth-rational-inputs), with the printed math support when needed.`

Edit: docs/courses/earth-and-space-science/scope-and-sequence.md:18 | `Retrieval, days 26 and 29` | `Retrieval, days 26 and 29, for completed core work. If Chemistry unit 8 is still ahead, teach the parent-fraction example on day 26.`

Edit: docs/courses/earth-and-space-science/scope-and-sequence.md:36 | `a student taking Algebra II or Physics alongside gets the printed catch-up pack the frame names inside the same retrieval task, with no added day.` | `a student taking Algebra II or Physics alongside gets the printed catch-up pack inside the same retrieval task. If Chemistry unit 8 is still ahead, use a worked half-life table at the start of elective day 26, within the existing day.`

Edit: docs/courses/earth-and-space-science/frame.md:40 | `last used in Physics, grade 11, units 8, 9 and 10 (last unit day 153): retrieval` | `After Physics, retrieve the model last used in grade 11, units 8, 9 and 10 (last unit day 153). For concurrent Chemistry before unit 8, teach the worked parent-fraction example on elective day 26.`

Edit: docs/courses/earth-and-space-science/frame.md:237 | `the scope writer gives each such row a printed catch-up pack and parallel support inside its retrieval task, with no added day.` | `give each such row a printed catch-up pack and parallel support inside its retrieval task. A student who has yet to reach Chemistry unit 8 also gets a worked half-life table within elective day 26.`

Edit: docs/courses/earth-and-space-science/frame.md:29 | `The count starts from grade 12, the course's only grade (For the lead 1).` | `The default count starts from the typical grade 12 entry (For the lead 1). For students taking Chemistry alongside, unit 2 gives the worked half-life example on day 26 if Chemistry unit 8 is still ahead.`

Edit: docs/courses/earth-and-space-science/scope-and-sequence.md:52 | `Day 25 follows Hutton's argument from rates alone; only then do logarithms solve the decay relation (day 26), bracket ages (day 27) and put a measured gap on the Siccar Point contact (day 29).` | `Day 25 follows Hutton's argument from rates alone. Day 26 retrieves half-life or teaches the worked parent-fraction table if Chemistry unit 8 is still ahead, then uses logarithms to solve the decay relation. Students bracket ages on day 27 and put a measured gap on the Siccar Point contact on day 29.`

Ripple: docs/courses/earth-and-space-science/frame.md:29,40,237 • docs/courses/earth-and-space-science/scope-and-sequence.md:18,36,52 • data/plans/earth-and-space-science/days.csv:27.

Options: Teach the short decay model on elective day 26 for students taking Chemistry alongside, or arrange for those students to learn it in Chemistry before elective day 26.

Recommend: Use the worked table within day 26 so concurrent students can enter on schedule and Chemistry keeps its unit order.

### 10. data/progressions/science.csv:218 ess-stars-exoplanets | align | Wrong model

Why: For a simple full transit, a 1% dip gives Rp/Rstar ≈ 0.1, so stars of two different radii give different planet radii. Supplying the host radius makes the already required size calculation solvable (data/standards/curio-science-electives.txt:30, data/plans/earth-and-space-science/days.csv:148,155).

Edit: data/progressions/science.csv:218 (ess-stars-exoplanets, notes) | `detect a planet around another star from a light curve and work out its size (from the transit depth), period and distance from the star (Kepler's third law).` | `detect a planet around another star from a light curve. For a simple full transit, use normalized depth to find the radius ratio, Rp/Rstar ≈ √depth. Supply the stellar radius for planet radius and the stellar mass for orbital distance. Get period from repeated dips.`

Edit: data/progressions/science.csv:218 (ess-stars-exoplanets, notes) | `the star's mass is supplied, and distance from a cubed equals star mass times period squared, in Sun masses, years and astronomical units.` | `supply the stellar radius and mass for practice and assessment. Orbital distance is the semimajor axis a, with a³ ≈ Mstar × P² for negligible planet mass, using astronomical units, solar masses and years.`

Edit: docs/courses/earth-and-space-science/frame.md:141 | `its size worked out from the transit depth, its period from the spacing of dips and its distance from the star with Kepler's third law, the star's mass supplied` | `its radius worked out from normalized transit depth and the supplied stellar radius, its period from repeated dips and its orbital distance from Kepler's third law with the stellar mass supplied`

Edit: docs/courses/earth-and-space-science/frame.md:157 | `a light curve worked for a planet's size, period and distance` | `a normalized light curve with stellar radius and mass supplied, used to find a planet's radius, period and orbital distance`

Edit: docs/courses/earth-and-space-science/scope-and-sequence.md:126 | `an unseen light curve and unseen stars (CUR-ESS.25, CUR-ESS.26)` | `an unseen normalized light curve with the host star’s radius and mass supplied for the planet calculation, and unseen stars for classification (CUR-ESS.25, CUR-ESS.26)`

Edit: data/plans/earth-and-space-science/days.csv:148 (day 147, goal) | `Read a transit light curve: the dip's depth gives the planet's size and the dips' spacing its period.` | `Read a normalized light curve for a simple full transit. Find the radius ratio from the square root of the depth, the planet radius using the supplied stellar radius, and the period from repeated dips.`

Edit: data/plans/earth-and-space-science/days.csv:150 (day 149, goal) | `Work out the size, period and distance of TRAPPIST-1's seven planets` | `Use normalized transit curves and TRAPPIST-1’s supplied radius and mass to find the radius, period and orbital distance of its seven planets`

Edit: data/plans/earth-and-space-science/days.csv:151 (day 150, goal) | `Practice working a new star's light curve for size, period and distance.` | `Use a new normalized light curve and the supplied stellar radius and mass to find planet radius, period and orbital distance.`

Edit: data/plans/earth-and-space-science/days.csv:155 (day 154, goal) | `work an unseen light curve for a planet's size, period and distance` | `use an unseen normalized light curve and the supplied host radius and mass to find planet radius, period and orbital distance`

Edit: data/plans/earth-and-space-science/days.csv:155 (day 154, note) | `CUR-ESS.26 depth, spacing and distance (20 minutes).` | `CUR-ESS.26 radius ratio from depth, planet radius using the supplied host radius, period from repeated dips and orbital distance using the supplied host mass (20 minutes).`

Ripple: docs/courses/earth-and-space-science/frame.md:141,157 • docs/courses/earth-and-space-science/scope-and-sequence.md:126 • data/plans/earth-and-space-science/days.csv:148,150,151,155.

### 11. data/progressions/science.csv:116 s8-kinetic-energy-graphs | align | Wrong model

Why: The grade 8 key scores a fourfold change in kinetic energy at fixed mass, and the closing explanation requires material-response evidence for damage (docs/courses/science-grade-8/s01.md:14,125).

Edit: data/progressions/science.csv:116 (s8-kinetic-energy-graphs, notes) | `Students build and read graphs showing that kinetic energy rises with mass and rises faster with speed (doubling speed far more than doubles the damage), keeping the two relationships separate.` | `Students build and read the two graphs separately. At fixed mass, doubling speed quadruples kinetic energy. At fixed speed, doubling mass doubles kinetic energy. Predict physical damage only from evidence about the materials and collision.`

Ripple: data/progressions/parts/sci-68.csv:40 (band draft).

### 12. docs/courses/science-grade-8/frame.md:144 s8-wave-amplitude-energy | align | Wrong model

Why: Grade 1 identifies motion back and forth as the observed vibration, and grade 8 uses displacement records (data/progressions/science.csv:13, docs/courses/science-grade-8/s02.md:187). The frame confuses the motion with the force that returns the displaced material toward rest.

Edit: docs/courses/science-grade-8/frame.md:144 | `a vibration is a back-and-forth force` | `a vibration is repeated motion about a resting position, and a restoring force draws the displaced material back toward it`

Ripple: none.

### 13. data/progressions/science.csv:78 s6-light-paths | align | Wrong model

Why: The unit key gives a perpendicular transmitted ray that continues straight and scores universal bending as an error (docs/courses/science-grade-6/s01.md:79,114). Both the initial rule and its assessment summary need the same distinction.

Edit: data/progressions/science.csv:78 (s6-light-paths, notes) | `depending on the material, and its path bends where it crosses from one transparent material into another (air to water, air to glass).` | `depending on the material. At a boundary between transparent materials with different refractive indices, an obliquely incident transmitted ray changes direction. A perpendicular ray continues straight.`

Edit: data/progressions/science.csv:78 (s6-light-paths, notes) | `and bending where it crosses between transparent materials.` | `and the difference between oblique and perpendicular transmission at a flat air-water or air-glass boundary.`

Edit: docs/courses/science-grade-6/frame.md:143 | `its path bends where it crosses from one transparent material into another` | `a transmitted ray turns on oblique entry into water or glass from air and continues straight on perpendicular entry`

Ripple: docs/courses/science-grade-6/frame.md:143 • data/progressions/parts/sci-68.csv:2 (band draft) • docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:5046 (review record) • docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4720 (review record).

### 14. data/progressions/science.csv:93 s7-reaction-energy | align | Wrong model

Why: Grade 7 already uses matched salt trials for thermal transfer and supplied property records for new-substance formation (docs/courses/science-grade-7/s02.md:27, docs/courses/science-grade-7/scope-and-sequence.md:29). One temperature reading establishes neither the direction of the change nor whether a reaction occurred.

Edit: data/progressions/science.csv:93 (s7-reaction-energy, notes) | `Some reactions release energy to their surroundings and some take it in; the temperature of the system tells which.` | `In matched trials, a rise or fall from the initial temperature provides evidence of thermal transfer. The salt devices model transfer during dissolution. Use the supplied reaction-property evidence to establish that a chemical reaction occurred before classifying its thermal effect.`

Edit: docs/courses/science-grade-7/frame.md:148 | `Some reactions release energy to their surroundings and some take it in, read from the system's temperature and explained with the particle model; design, test and modify a homemade heater` | `Use matched initial and final temperature readings for thermal transfer during salt dissolution. Use supplied property evidence to identify a reaction before classifying its thermal effect. Explain the transfer with the particle model. Design, test and modify a homemade heater`

Ripple: docs/courses/science-grade-7/frame.md:148 • data/progressions/parts/sci-68.csv:17 (band draft) • docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:6501,7627 (review record) • docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4729 (review record) • docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3132 (review record).

### 15. data/progressions/science.csv:98 s7-photosynthesis | align | Wrong model

Why: Grade 5 names air and water as material inputs, grade 7 uses dry-mass and gas evidence, and Biology compares fresh and dry mass (data/progressions/science.csv:70, docs/courses/science-grade-7/s04.md:121, docs/courses/biology/s03.md:16). The carbon source does not determine what fraction of fresh tree mass is water.

Edit: data/progressions/science.csv:98 (s7-photosynthesis, notes) | `give off oxygen; most of a tree's mass comes from the air.` | `give off oxygen. Carbon in the tree’s newly made sugars and wood comes from atmospheric carbon dioxide. Roots supply water, which also contributes to a living tree’s fresh mass. State whether the record measures fresh or dry mass.`

Edit: docs/courses/science-grade-7/frame.md:150 | `give off oxygen, so most of a tree's mass comes from the air (MS-LS1-6), from plant mass and gas data` | `give off oxygen. Use plant mass and gas data to trace carbon in new sugars and wood to atmospheric carbon dioxide. Roots supply water, which also contributes to fresh mass. Identify whether the plant record measures fresh or dry mass (MS-LS1-6)`

Ripple: docs/courses/science-grade-7/frame.md:150 • data/progressions/parts/sci-68.csv:22 (band draft) • docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7629 (review record) • docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4731 (review record) • docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3134 (review record).

### 16. data/progressions/science.csv:92 s7-reactions-atoms | align | Wrong model

Why: Grade 7 already requires models of both discrete molecules and a repeating crystal (docs/courses/science-grade-7/s01.md:219). Describing all reaction products as molecules excludes a class of structures students already model.

Edit: data/progressions/science.csv:92 (s7-reactions-atoms, notes) | `regroup into new molecules with new properties, and the number of each kind of atom stays the same` | `rearrange to form new substances with different properties. Their atoms may form discrete molecules or extended structures. The number of each kind of atom stays the same`

Edit: docs/courses/science-grade-7/frame.md:147 | `in a reaction atoms regroup into new molecules and their number stays the same, so mass is conserved in a closed bag` | `in a reaction atoms rearrange into new substances that may have discrete molecules or extended structures. The number of each kind of atom stays the same, so mass is conserved in a closed bag`

Ripple: docs/courses/science-grade-7/frame.md:147 • data/progressions/parts/sci-68.csv:16 (band draft) • data/standards/ngss-pe-dimensions.csv:468,476,493 (quoted standard dimension) • docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7626 (review record) • docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4728 (review record) • docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3131 (review record).

### 17. data/progressions/science.csv:194 phys-stars-make-elements | align | Wrong model

Why: The Physics unit 8 key awards credit for massive-star explosions, neutron-star collisions and slow neutron capture in aging stars, with contributions varying by element (docs/courses/physics/s08.md:86). The row currently assigns the heaviest products only to massive stars’ explosions.

Edit: data/progressions/science.csv:194 (phys-stars-make-elements, notes) | `depends on its mass and stage: hydrogen to helium, then heavier elements in massive stars, the heaviest in their explosions.` | `depends on its mass and stage. Hydrogen fusion produces helium. Fusion in massive stars builds many nuclei through the iron group. Heavier nuclei can form by neutron capture in aging stars and in neutron-rich explosive events, including some massive-star explosions and neutron-star mergers. Contributions vary by element.`

Ripple: data/progressions/parts/sci-hs.csv:60 (band draft).

### 18. data/progressions/science.csv:160, data/progressions/science.csv:165, data/progressions/science.csv:179 chem-atomic-structure-periodic-patterns, chem-conservation-mole, chem-nuclear-processes | align | Handoff

Why: Biology uses atom and subunit representations on days 26 and 34 and conserves atoms in the day 50 budget (data/plans/biology/days.csv:27,35,51). Chemistry’s scope dates those uses explicitly and distinguishes first retrieval from reuse within Chemistry (docs/courses/chemistry/scope-and-sequence.md:17,18).

Edit: data/progressions/science.csv:160 (chem-atomic-structure-periodic-patterns, notes) | `Across bands it assumes s7-food-molecules (grade 7: substances made of atoms and molecules; skips because grades 8 and 9: atoms return in chemistry, grade 10).` | `Across bands it assumes s7-food-molecules. Grade 7 owns the molecular model. Biology days 26 and 34 use atom and subunit representations. Chemistry retrieves this work from Biology on day 1 and adds internal atomic structure in unit 1.`

Edit: data/progressions/science.csv:165 (chem-conservation-mole, notes) | `Across bands it assumes s7-reactions-atoms (grade 7: atoms are conserved in reactions; skips because grades 8 and 9: chemistry is grade 10).` | `Across bands it assumes s7-reactions-atoms. Biology day 26 uses atom rearrangement and day 50 uses a conserved atom budget. Chemistry retrieves this work from Biology in unit 1. Unit 4 retrieves current-year conservation and quantifies it in moles.`

Edit: data/progressions/science.csv:179 (chem-nuclear-processes, notes) | `Across bands it assumes s7-food-molecules (grade 7: atoms as the building blocks of substances; skips because grades 8 and 9: atoms return in chemistry, grade 10).` | `Across bands it assumes s7-food-molecules. Biology days 26 and 34 use atom and subunit representations. Chemistry retrieves this work from Biology in unit 1. Unit 8 retrieves the current-year atom model and adds changes of nuclei.`

Ripple: data/progressions/science.csv:161,162,164 (the same generic grades 8 and 9 skip wording occurs for other prerequisites, including property comparisons and synthetic materials).

### 19. data/progressions/science.csv:189 phys-wave-particle-light | align | Handoff

Why: Grade 8 unit 4 completes the light-wave model, Chemistry reuses it for infrared absorption, and Physics identifies Chemistry as the last carrier (docs/courses/science-grade-8/frame.md:146, data/progressions/science.csv:172, docs/courses/physics/frame.md:113). Physics already owns the wave-and-photon comparison.

Edit: data/progressions/science.csv:189 (phys-wave-particle-light, notes) | `Across bands it assumes s6-light-paths (grade 6: light reflected, absorbed and transmitted by matter; skips because grades 7, 9 and 10 have no light standard; grade 8 adds sound).` | `Across bands it assumes s6-light-paths. Grade 6 builds ray paths. Grade 8 unit 2 models sound and unit 4 extends waves to light. Chemistry unit 9 reuses frequency-dependent absorption. Retrieve current-year ray work from Physics unit 6, then compare wave and photon accounts using new evidence.`

Ripple: data/progressions/science.csv:188 (adjacent Physics row also summarizes the grade 8 sound and grade 6 light units without the grade 8 light step) • data/progressions/parts/sci-hs.csv:54 (band draft of that summary) • data/progressions/parts/sci-hs-edges.md:69,70 (band-draft summaries for both Physics rows).

### 20. data/progressions/science.csv:191 phys-digital-information | align | Handoff

Why: The grade 6 progression owns MS-PS4-3 and explains the digital copying comparison. Physics dates that work to grade 6 days 127 to 135 and already schedules readiness on day 76 and support on day 78 (data/progressions/science.csv:90, docs/courses/physics/scope-and-sequence.md:26).

Edit: data/progressions/science.csv:191 (phys-digital-information, notes) | `Grows the grade 8 idea that digital signals are more reliable than analog.` | `Extends the grade 6 comparison of digital and analog signal reliability to evaluating questions about transmission and storage.`

Ripple: data/progressions/parts/sci-hs.csv:57 (band draft).

### 21. data/progressions/science.csv:157 bio-environment-change-species | align | Handoff

Why: Grade 8 unit 4 is Earth in space. The plate model rests during that grade, and Biology already schedules readiness on day 112 and a response on day 113 (docs/courses/science-grade-8/frame.md:146, docs/courses/biology/s08.md:36,154).

Edit: data/progressions/science.csv:157 (bio-environment-change-species, notes) | `plate-model rests in grade 8 (from grades 6 and 7): the base text has no grade 8 Earth unit.` | `Grade 8 unit 4 studies Earth in space. It does not revisit plate tectonics, so check the plate model before the Biology case.`

Ripple: none.

Owner list:

- Finding 5. Keep grade 5’s written account of sweetness, or replace it with a sugar-recovery record? Keep the written account and prohibit all lab tasting.
- Finding 8. If discharge cannot be measured from the bank, should students use local stream records, enter the water under a school-approved rule, or use a tray? Use the records and keep the tray on day 61.
- Finding 9. Where should students taking both courses learn half-life in time for elective day 26? Give them the worked example in the elective.
