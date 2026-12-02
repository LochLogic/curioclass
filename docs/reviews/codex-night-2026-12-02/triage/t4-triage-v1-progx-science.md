STATUS: DONE
Source: _scratch\codex-night\reports\v1-progx-science.md
Counts: align 20, owner 1, stale 0, disagree 0.

### 1. data/progressions/science.csv:207 ess-streams-floods | align | Safety

Why: Day 59 already requires the no-kit route whenever the class cannot measure discharge from the bank (data/plans/earth-and-space-science/days.csv:60), irrespective of temperature. Apply this to discharge only, preserving the cold-water rule for other stream work and the distinction between gauge analysis and an observed field measurement (docs/courses/earth-and-space-science/frame.md:13, 136).

Edit: `data/progressions/science.csv:207` (ess-streams-floods, notes) | `Field safety: stream work only where the school already permits it, from the bank or in water below knee height in low flow, never after rain, with gloves, cuts covered and handwashing; the schoolyard infiltration and runoff test is the default.` | `Measure discharge from a school-approved bank under adult supervision. Use the gauge record or schoolyard tray if bank measurement is impractical. Cancel fieldwork after rain or at the first thunder. Keep cuts covered, wear gloves and wash hands. The schoolyard infiltration and runoff test is the default.`

Edit: `docs/courses/earth-and-space-science/frame.md:13` | `from the bank where possible, never after rain` | `from the bank where possible and always from the bank for discharge measurements, never after rain`

Edit: `docs/courses/earth-and-space-science/frame.md:136` | `stream work: shallow, slow water below the knee, from the bank where possible, with an adult, never after rain` | `discharge: measure only from an approved bank with an adult, never after rain. Use the gauge record or schoolyard tray if measurement from the bank is impractical`

Edit: `data/plans/earth-and-space-science/days.csv:60` (day 59, goal) | `from the bank where possible.` | `from an approved bank with an adult.`

Edit: `data/plans/earth-and-space-science/days.csv:60` (day 59, safety) | `stream work: shallow, slow water below the knee, from the bank where possible, with an adult, never after rain` | `stream discharge: measure only from an approved bank with an adult, never after rain. Use the no-kit route if the bank is unsuitable`

Ripple: `data/plans/earth-and-space-science/days.csv:60`, `docs/courses/earth-and-space-science/frame.md:13`, `docs/courses/earth-and-space-science/frame.md:136`. `docs/reviews/sequence-earth-and-space-science-2026-11-24.md:84`, `docs/reviews/sequence-earth-and-space-science-fixes-2026-11-24.md:20`, `docs/reviews/sequence-earth-and-space-science-fixes-2026-11-24.md:46` (review records).

### 2. data/progressions/science.csv:121 s8-earth-sun-moon | align | Safety

Why: The grade 8 scope explicitly replaces solar viewing with supplied sky records (docs/courses/science-grade-8/scope-and-sequence.md:53). The exception for viewers survives in both the progression and the unit row of the frame.

Edit: `data/progressions/science.csv:121` (s8-earth-sun-moon, notes) | `Teacher note: never look at the sun directly or through a lens; eclipse viewing only through certified viewers or a pinhole projector.` | `Use supplied sky records and an indoor lamp-and-globe model. Do not aim eyes, lenses or instruments at the Sun.`

Edit: `docs/courses/science-grade-8/frame.md:146` | `Never look at the sun, even in an eclipse, without certified viewers; the teacher keeps them.` | `Use supplied sky records and an indoor lamp-and-globe model. Do not aim eyes, lenses or instruments at the Sun.`

Ripple: `docs/courses/science-grade-8/frame.md:146`. `data/progressions/parts/sci-68.csv:45` (band drafts).

### 3. data/progressions/science.csv:78, data/progressions/science.csv:113 s6-light-paths, s8-wave-amplitude-energy | align | Safety

Why: Grade 6 uses flashlights (docs/courses/science-grade-6/frame.md:143 and s01.md:135). Grade 8 uses displacement records and keeps the hearing controls (docs/courses/science-grade-8/frame.md:144 and s02.md:187), but its frame introduction still offers a laser exception.

Edit: `data/progressions/science.csv:78` (s6-light-paths, notes) | `Teacher note: no laser pointers into eyes; flashlights or low-power class 2 lasers only, beam kept below eye level.` | `Use flashlights only, with beams below eye level and away from faces.`

Edit: `data/progressions/science.csv:113` (s8-wave-amplitude-energy, notes) | `The base's laser-and-mirror vibration viewer (lesson 3) is replaced by supplied displacement observations or cleared images and data unless the qualified safety read sets a controlled apparatus (a class 2 laser fixed by the teacher, beam and its reflection kept below eye level and stopped on a matte surface).` | `Use supplied displacement observations, cleared images or data for the vibration viewer.`

Edit: `docs/courses/science-grade-8/frame.md:50` | `the base's laser-and-mirror viewers replaced by supplied observations` | `the base's laser-and-mirror viewers replaced by supplied displacement observations, cleared images or data`

Edit: `docs/courses/science-grade-8/frame.md:51` | `unless the safety read sets a controlled apparatus` | `with no laser route`

Edit: `docs/courses/science-grade-8/frame.md:55` | `course is called finished; that read is the "safety read" the unit rows name for any laser apparatus.` | `course is called finished.`

Ripple: `docs/courses/science-grade-8/frame.md:50`, `docs/courses/science-grade-8/frame.md:51`, `docs/courses/science-grade-8/frame.md:55`. `data/progressions/parts/sci-68.csv:2` (band drafts). `scripts/course_pages.py:135`, `scripts/course_pages.py:136` (page-builder wording). `docs/reviews/consolidation/step4-E2/census.csv:4926`, `docs/reviews/consolidation/step4-E2/census.csv:4942`, `docs/reviews/consolidation/step4-E2/hand-list.csv:22`, `docs/reviews/consolidation/step4-E2/hand-list.csv:23`, `docs/reviews/DIGEST.md:220`, `docs/reviews/frame-science-6-8-fixes-2026-11-14.md:101`, `docs/reviews/frame-science-6-8-fixes-2026-11-14.md:216`, `docs/reviews/frame-science-grade-6-2026-11-14.md:107` (review records).

### 4. data/progressions/science.csv:93 s7-reaction-energy, s7-design-optimize | align | Safety

Why: Grade 7 unit 2 explicitly replaces the live ration heater because of hydrogen and burn hazards (docs/courses/science-grade-7/s02.md:136). The supervised cup builds and retests remain required, and s7-design-optimize already refers to the corrected rule at data/progressions/science.csv:94.

Edit: `data/progressions/science.csv:93` (s7-reaction-energy, notes) | `never tasted; the field-ration heater is a teacher demonstration in a ventilated room, since it gives off hydrogen and gets very hot.` | `never tasted. Use supplied observations of the ration heater. Students build, measure, modify and retest the separately specified supervised cup devices.`

Edit: `docs/courses/science-grade-7/frame.md:148` | `never tasted; the ration heater is a teacher demonstration in a ventilated room (it gives off hydrogen and gets very hot).` | `never tasted. Use supplied observations of the ration heater. Students build, measure, modify and retest the separately specified supervised cup devices.`

Edit: `docs/courses/science-grade-7/frame.md:62` | `the peroxide reaction, electrolysis, the` | `the peroxide reaction, electrolysis and`

Edit: `docs/courses/science-grade-7/frame.md:63` | `ration heater, burning food), each under its own protocol; every` | `burning food), each under its own protocol. Use supplied ration-heater observations. Every`

Edit: `docs/courses/science-grade-7/frame.md:197` | `the frame names no brand and keeps it a teacher` | `use supplied observations to introduce the design problem. Any`

Edit: `docs/courses/science-grade-7/frame.md:198` | `demonstration. Pick: keep it (the base's anchor, safe as a demonstration); a photo or video of one, if used,` | `photo or video used for those observations`

Edit: `docs/courses/science-grade-7/scope-and-sequence.md:29` | `The commercial heater is teacher-only in a ventilated room, with supplied observations the default.` | `Use supplied observations of the commercial heater.`

Edit: `data/plans/science-grade-7/days.csv:25` (day 24, note) | `commercial heater is teacher-only in a ventilated room, hot and hydrogen-producing. Use supplied observation records by default.` | `use supplied observations of the commercial heater. No live demonstration.`

Ripple: `data/plans/science-grade-7/days.csv:25`, `docs/courses/science-grade-7/frame.md:62`, `docs/courses/science-grade-7/frame.md:63`, `docs/courses/science-grade-7/frame.md:148`, `docs/courses/science-grade-7/frame.md:197`, `docs/courses/science-grade-7/frame.md:198`, `docs/courses/science-grade-7/scope-and-sequence.md:29`. `docs/courses/science-grade-7/s02.md:172` (day table generated from days.csv). `data/progressions/parts/sci-68.csv:17` (band drafts). `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:6501`, `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7627`, `docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3132`, `docs/reviews/sample-read-loop-2026-11-16.md:38` (review records).

### 5. data/progressions/science.csv:187 phys-electromagnetism | align | Safety

Why: The Physics investigation uses a teacher-set resistor at the only powered station and requires disconnection between readings and a stop for warming or damage (docs/courses/physics/s05.md:129). Both the progression and the frame can be read as permitting a wire directly across the cell.

Edit: `data/progressions/science.csv:187` (phys-electromagnetism, notes) | `Teacher note: low-voltage batteries only; coils and wires can get hot when shorted, so short circuits are brief and supervised; never use mains power.` | `Use the teacher’s inspected, current-limited 1.5 V alkaline circuit. Disconnect between brief readings and stop for warming or damage. Never short the cell or use mains electricity.`

Edit: `docs/courses/physics/frame.md:125` | `a wire across a battery gets hot (short taps only)` | `use the teacher’s inspected, current-limited circuit, disconnect between readings and stop for warming or damage. Never short the cell`

Ripple: `docs/courses/physics/frame.md:125`. `data/progressions/parts/sci-hs.csv:53` (band drafts). `docs/reviews/frame-physics-2026-11-14.md:111` (review records).

### 6. data/progressions/science.csv:79, data/progressions/science.csv:80, data/progressions/science.csv:169 s6-particle-temperature, s6-insulator-design, chem-thermal-equilibrium | align | Safety

Why: Grade 6 unit 2 requires teacher-dispensed water at or below 40 °C (docs/courses/science-grade-6/s02.md:190). Chemistry unit 5 specifies checked tap water, insulated cups and no kettle or hot plate, including when warming the spoon (docs/courses/chemistry/s05.md:132, 133).

Edit: `data/progressions/science.csv:79` (s6-particle-temperature, notes) | `Teacher note: hot water no hotter than a tap or kettle-cooled 60 C, kept by the teacher; spills wiped at once.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified.`

Edit: `data/progressions/science.csv:80` (s6-insulator-design, notes) | `Teacher note: as for s6-particle-temperature; no glass containers for student-built designs.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified. Use no glass containers for student-built designs.`

Edit: `data/progressions/science.csv:169` (chem-thermal-equilibrium, notes) | `Teacher note: water no hotter than a hot plate on low or a kettle poured by an adult; insulated cups; spills wiped at once.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified.`

Edit: `docs/courses/science-grade-6/scope-and-sequence.md:71` | `Warm water is no hotter than 60 C, kept by the teacher; wipe spills at once and use no glass in student designs.` | `The teacher checks and dispenses tap water at or below 40 °C. Use stable insulated cups, wipe spills immediately and use records if the limit cannot be verified. Use no glass in student designs.`

Edit: `docs/courses/chemistry/frame.md:11` | `heat comes from hot tap water, a kettle the teacher handles, or a hot plate where the school has one.` | `heat comes from hot tap water, a kettle the teacher handles, or a hot plate where the school has one, subject to the unit’s limits. In unit 5 use only teacher-checked tap water at or below 40 °C.`

Edit: `data/plans/chemistry/days.csv:65` (day 64, safety) | `warm water: hot tap water only, teacher checks temperature and handles any kettle or hot plate if used` | `warm water: teacher checks and dispenses tap water at or below 40 °C. Use records if the limit cannot be verified`

Edit: `data/plans/chemistry/days.csv:66` (day 65, safety) | `warm water: hot tap water only, teacher checks temperature and handles any kettle or hot plate if used` | `warm water: teacher checks and dispenses tap water at or below 40 °C. Use records if the limit cannot be verified`

Edit: `data/plans/chemistry/days.csv:67` (day 66, safety) | `warm metal and water: hot tap water only and teacher checks temperature, teacher-only kettle or hot plate if used` | `warm water: teacher checks and dispenses tap water at or below 40 °C, including water for the spoon. Use records if the limit cannot be verified`

Ripple: `data/plans/chemistry/days.csv:65`, `data/plans/chemistry/days.csv:66`, `data/plans/chemistry/days.csv:67`, `docs/courses/chemistry/frame.md:11`, `docs/courses/science-grade-6/scope-and-sequence.md:71`. `data/progressions/parts/sci-68.csv:3`, `data/progressions/parts/sci-68.csv:4`, `data/progressions/parts/sci-hs.csv:35` (band drafts). `docs/reviews/claude-fix-science-grade-6-s02-2026-11-17.md:9`, `docs/reviews/claude-fix-science-grade-6-s02-2026-11-17.md:15`, `docs/reviews/claude-fix-science-grade-6-s03-2026-11-17.md:17`, `docs/reviews/claude-lens-sequence-science-grade-6-s02-2026-11-17.md:2`, `docs/reviews/claude-lens-sequence-science-grade-6-s03-2026-11-17.md:6`, `docs/reviews/claude-lens-sources-science-grade-6-s02-2026-11-17.md:2`, `docs/reviews/claude-lens-sources-science-grade-6-s03-2026-11-17.md:6`, `docs/reviews/consolidation/step4-E2/census.csv:4700`, `docs/reviews/lead-list-lens-pass-2026-11-17.md:1210`, `docs/reviews/lead-list-lens-pass-2026-11-17.md:1217`, `docs/reviews/lead-list-lens-pass-2026-11-17.md:1224`, `docs/reviews/units-read-science-grade-6-2026-11-24.md:120`, `docs/reviews/units-read-science-grade-6-2026-11-24.md:121`, `docs/reviews/units-read-science-grade-6-2026-11-24.md:142`, `docs/reviews/units-structure-pass-science-2026-11-24.md:96`, `docs/reviews/units-structure-pass-science-2026-11-24.md:178` (review records).

### 7. data/progressions/science.csv:64, data/progressions/science.csv:98 s5-particles, s7-photosynthesis | align | Safety

Why: Grade 5 says “Never taste” and already uses a separate food-only sweetness account alongside visual evidence, with recovery demonstrated using salt (docs/courses/science-grade-5/s01.md:123, 230, 231 and scope-and-sequence.md:49). Preserving those sources resolves the safety finding without replacing the reading task, and grade 7 already requires no tasting and uses plant data (docs/courses/science-grade-7/frame.md:62 and s04.md:121).

Edit: `data/progressions/science.csv:64` (s5-particles, notes) | `sugar dissolved in water vanishes from sight but the water tastes sweet` | `sugar disappears from view when stirred into water, and a supplied, separate food-only account reports sweetness`

Edit: `data/progressions/science.csv:64` (s5-particles, notes) | `Teacher note: never taste in the lab; the teacher does any tasting demonstration with food-safe materials, or it is described.` | `No one tastes lab materials.`

Edit: `data/progressions/science.csv:98` (s7-photosynthesis, notes) | `Teacher note: tasting of syrup or sap only under the school's food policy and with allergy checks.` | `Use plant mass and gas records for the maple case. No one tastes the samples.`

Edit: `docs/courses/science-grade-5/frame.md:47` | `no tasting in the lab (the teacher does any taste demonstration with food-safe` | `no one tastes lab materials. Use the supplied food-only account of`

Edit: `docs/courses/science-grade-5/frame.md:48` | `materials, or it is described);` | `reported sweetness;`

Edit: `docs/courses/science-grade-5/frame.md:144` | `sugar dissolved in water vanishes from sight but the water tastes sweet (the teacher's food-safe demonstration, or described)` | `sugar disappears from view when stirred into water, and a separate food-only account reports sweetness`

Edit: `docs/courses/science-grade-5/frame.md:144` | `no tasting by students` | `no one tastes lab materials`

Edit: `docs/courses/science-grade-7/frame.md:150` | `Tasting syrup or sap only under the school's food policy with allergy checks.` | `Use plant mass and gas records for the maple case. No one tastes the samples.`

Edit: `docs/courses/science-grade-7/scope-and-sequence.md:55` | `the default has no syrup tasting.` | `no one tastes syrup or sap.`

Ripple: `docs/courses/science-grade-5/frame.md:47`, `docs/courses/science-grade-5/frame.md:48`, `docs/courses/science-grade-5/frame.md:144`, `docs/courses/science-grade-7/frame.md:150`, `docs/courses/science-grade-7/scope-and-sequence.md:55`. `data/progressions/parts/sci-35.csv:31`, `data/progressions/parts/sci-68.csv:22` (band drafts). `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7629`, `docs/reviews/frame-dance-grades-3-to-5-codex-2026-11-25.md.log:5576`, `docs/reviews/frame-library-and-research-skills-grade-5-codex-2026-11-25.md.log:5940`, `docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3134` (review records).

### 8. data/progressions/science.csv:95 s7-food-molecules | align | Safety

Why: The glucose strips only test glucose movement. The unit requires supplied starch-retention records, matched controls and no iodine, and the frame agrees (docs/courses/science-grade-7/s03.md:165 and frame.md:149).

Edit: `data/progressions/science.csv:95` (s7-food-molecules, notes) | `The starch and sugar indicator tests are an application and extension` | `The starch-retention records and glucose-strip comparison are an application and extension`

Edit: `data/progressions/science.csv:95` (s7-food-molecules, notes) | `Teacher note: indicator solutions (iodine, glucose strips) with eye protection; no tasting; the case` | `Use supplied records for starch retention and validated glucose strips with matched controls for the glucose comparison. Wear eye protection. No iodine or tasting. The case`

Ripple: `data/progressions/parts/sci-68.csv:19` (band drafts). `docs/reviews/consolidation/step4-E2/census.csv:4836`, `docs/reviews/consolidation/step4-E2/hand-list.csv:404`, `docs/reviews/progression-science-codex-2026-11-13.md:154` (review records).

### 9. data/progressions/science.csv:203 ess-geologic-time-numbers, chem-nuclear-processes | owner | Prerequisite

Why: The elective admits students taking Chemistry concurrently (docs/courses/earth-and-space-science/frame.md:3, 237), yet its day 26 treats half-life as retrieval (data/plans/earth-and-space-science/days.csv:27). Chemistry models it on day 107 (data/plans/chemistry/days.csv:108), so the proposed bridge introduces content for one entry route.

Edit: `data/progressions/science.csv:203` (ess-geologic-time-numbers, notes) | `Across bands it assumes chem-nuclear-processes (grade 10, last used in Physics) and phys-early-earth-history (grade 11): both retrieval.` | `Students who have completed Chemistry and Physics retrieve chem-nuclear-processes and phys-early-earth-history. If Chemistry unit 8 is still ahead, start the day 26 decay task with a worked parent-fraction table for 0, 1 and 2 half-lives (1, 1/2 and 1/4 remaining). Have the student explain the constant fraction and then solve the existing dated example with the supplied relation.`

Edit: `data/plans/earth-and-space-science/days.csv:27` (day 26, note) | `Retrieval: half-life as a qualitative model (chem-nuclear-processes); logarithms and rational inputs (alg2-logarithms; alg2-exponential-growth-rational-inputs).` | `Retrieve the qualitative half-life model (chem-nuclear-processes) if already taught. If Chemistry unit 8 is still ahead, start the day 26 decay task with a worked parent-fraction table for 0, 1 and 2 half-lives (1, 1/2 and 1/4 remaining). Have the student explain the constant fraction and then solve the existing dated example with the supplied relation. Retrieve logarithms and rational inputs (alg2-logarithms and alg2-exponential-growth-rational-inputs) or use the printed mathematics support.`

Edit: `docs/courses/earth-and-space-science/frame.md:40` | `last used in Physics, grade 11, units 8, 9 and 10 (last unit day 153): retrieval` | `After Physics, retrieve its use in units 8, 9 and 10 (last unit day 153). If Chemistry unit 8 is still ahead, teach the parent-fraction table inside day 26.`

Edit: `docs/courses/earth-and-space-science/frame.md:237` | `A student taking Physics alongside` | `A student taking Chemistry alongside may need the day 26 half-life table before calculating an age. A student taking Physics alongside`

Edit: `docs/courses/earth-and-space-science/scope-and-sequence.md:36` | `a student taking Algebra II or Physics alongside gets the printed catch-up pack the frame names inside the same retrieval task, with no added day.` | `a student taking Algebra II or Physics alongside gets the printed catch-up pack inside the same retrieval task. A student still awaiting Chemistry unit 8 works the parent-fraction table at the start of day 26, within the existing meeting.`

Ripple: `data/plans/earth-and-space-science/days.csv:27`, `docs/courses/earth-and-space-science/frame.md:40`, `docs/courses/earth-and-space-science/frame.md:237`, `docs/courses/earth-and-space-science/scope-and-sequence.md:36`.

Options: Teach the short half-life introduction inside elective day 26, or move the quantitative dating work for concurrent students until after Chemistry unit 8.

Recommend: Teach the short introduction on day 26 so students can use it in the day 27 bracketing task on schedule.

### 10. data/progressions/science.csv:218 ess-stars-exoplanets | align | Wrong model

Why: CUR-ESS.26 already requires planet size, period and distance (data/standards/curio-science-electives.txt:30). A 1% full-transit dip gives a radius ratio of about 0.1 for either host star, so the existing task needs the host radius to determine planet radius and the host mass to determine orbital distance.

Edit: `data/progressions/science.csv:218` (ess-stars-exoplanets, notes) | `; detect a planet around another star from a light curve and work out its size (from the transit depth), period and distance from the star (Kepler's third law).` | `. Detect a planet around another star from a light curve. For a simple full transit, use normalized depth to find the radius ratio, Rp/Rstar ≈ √depth. Supply the stellar radius for planet radius and the stellar mass for orbital distance. Get period from repeated dips.`

Edit: `data/progressions/science.csv:218` (ess-stars-exoplanets, notes) | `the star's mass is supplied, and distance from a cubed equals star mass times period squared, in Sun masses, years and astronomical units.` | `for orbital distance use a³ ≈ Mstar × P², with stellar mass in solar masses, period in years and distance in astronomical units.`

Edit: `docs/courses/earth-and-space-science/frame.md:141` | `A planet around another star detected from a light curve, its size worked out from the transit depth, its period from the spacing of dips and its distance from the star with Kepler's third law, the star's mass supplied (CUR-ESS.26).` | `Detect a planet around another star from its light curve. For a simple full transit, use normalized depth to find the radius ratio, Rp/Rstar ≈ √depth. Supply the stellar radius for planet radius and the stellar mass for orbital distance. Get period from repeated dips. Use Kepler’s third law for distance (CUR-ESS.26).`

Edit: `docs/courses/earth-and-space-science/frame.md:157` | `a light curve worked for a planet's size, period and distance` | `a light curve with the host star’s radius and mass, used to calculate planet radius, period and orbital distance`

Edit: `docs/courses/earth-and-space-science/scope-and-sequence.md:126` | `an unseen light curve and unseen stars` | `an unseen light curve with the host star’s radius and mass, and unseen stars`

Edit: `data/plans/earth-and-space-science/days.csv:148` (day 147, goal) | `Read a transit light curve: the dip's depth gives the planet's size and the dips' spacing its period.` | `Read a simple full-transit curve. Take the square root of the fractional dip depth and multiply by the supplied stellar radius for planet radius. Get period from repeated dips.`

Edit: `data/plans/earth-and-space-science/days.csv:150` (day 149, goal) | `Work out the size, period and distance of TRAPPIST-1's seven planets` | `Use the supplied stellar radius and mass to work out the size, period and distance of TRAPPIST-1's seven planets`

Edit: `data/plans/earth-and-space-science/days.csv:151` (day 150, goal) | `Practice working a new star's light curve for size, period and distance.` | `Use a new light curve and its supplied stellar radius and mass to find planet radius, period and orbital distance.`

Edit: `data/plans/earth-and-space-science/days.csv:155` (day 154, goal) | `work an unseen light curve for a planet's size, period and distance` | `use an unseen light curve with the host star’s radius and mass to find planet radius, period and orbital distance`

Edit: `docs/courses/earth-and-space-science/scope-and-sequence.md:124` | `and only then do light curves and Kepler's third law in exponent form find planets (days 147 to 149).` | `and days 147 to 149 use repeated dips for period, the supplied stellar radius with fractional dip depth for planet radius, and the supplied stellar mass with Kepler’s third law for orbital distance.`

Ripple: `data/plans/earth-and-space-science/days.csv:148`, `data/plans/earth-and-space-science/days.csv:150`, `data/plans/earth-and-space-science/days.csv:151`, `data/plans/earth-and-space-science/days.csv:155`, `docs/courses/earth-and-space-science/frame.md:141`, `docs/courses/earth-and-space-science/frame.md:157`, `docs/courses/earth-and-space-science/scope-and-sequence.md:124`, `docs/courses/earth-and-space-science/scope-and-sequence.md:126`.

### 11. data/progressions/science.csv:116 s8-kinetic-energy-graphs | align | Wrong model

Why: The grade 8 key scores a fourfold increase in kinetic energy at fixed mass, and the collision task uses deformation and material evidence to explain damage (docs/courses/science-grade-8/s01.md:14, 125).

Edit: `data/progressions/science.csv:116` (s8-kinetic-energy-graphs, notes) | `Students build and read graphs showing that kinetic energy rises with mass and rises faster with speed (doubling speed far more than doubles the damage), keeping the two relationships separate.` | `Students build and read separate graphs for the two relationships. At fixed mass, doubling speed quadruples kinetic energy. At fixed speed, doubling mass doubles kinetic energy. Predict physical damage only from evidence about the materials and collision.`

Ripple: `data/progressions/parts/sci-68.csv:40` (band drafts).

### 12. data/progressions/science.csv:93 s7-reaction-energy | align | Wrong model

Why: Grade 7 unit 2 separates the salt dissolution devices from the property records used to identify a chemical reaction (docs/courses/science-grade-7/s02.md:27). The direction of temperature change requires an initial reading and matched conditions.

Edit: `data/progressions/science.csv:93` (s7-reaction-energy, notes) | `Some reactions release energy to their surroundings and some take it in; the temperature of the system tells which.` | `In matched trials, a rise or fall from the initial temperature provides evidence of thermal transfer. The salt devices model transfer during dissolution. Use the supplied reaction-property evidence to establish that a chemical reaction occurred before classifying its thermal effect.`

Edit: `docs/courses/science-grade-7/frame.md:148` | `Some reactions release energy to their surroundings and some take it in, read from the system's temperature and explained with the particle model; design` | `In matched trials, a rise or fall from the initial temperature provides evidence of thermal transfer. The salt devices model transfer during dissolution. Use the supplied reaction-property evidence to establish that a chemical reaction occurred before classifying its thermal effect. Explain thermal transfer with the particle model. Design`

Edit: `data/progressions/science.csv:93` (s7-reaction-energy, cross_subject) | `(temperature against time for each reaction)` | `(temperature against time for each trial)`

Ripple: `docs/courses/science-grade-7/frame.md:148`. `data/progressions/parts/sci-68.csv:17` (band drafts). `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:6501`, `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7627`, `docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4729`, `docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3132` (review records).

### 13. data/progressions/science.csv:92 s7-reactions-atoms | align | Wrong model

Why: The row itself teaches molecules and extended solids. The grade 7 unit explicitly adds repeating crystals on day 19 and checks atom conservation on day 20 (docs/courses/science-grade-7/s01.md:27).

Edit: `data/progressions/science.csv:92` (s7-reactions-atoms, notes) | `regroup into new molecules with new properties, and the number` | `rearrange to form new substances with different properties. Their atoms may form discrete molecules or extended structures. The number`

Edit: `docs/courses/science-grade-7/frame.md:147` | `in a reaction atoms regroup into new molecules and their number stays the same` | `in a reaction atoms rearrange to form new substances with different properties, which may consist of discrete molecules or extended structures. The number of atoms of each kind stays the same`

Ripple: `docs/courses/science-grade-7/frame.md:147`. `data/progressions/parts/sci-68.csv:16` (band drafts). `data/standards/ngss-pe-dimensions.csv:468`, `data/standards/ngss-pe-dimensions.csv:476`, `data/standards/ngss-pe-dimensions.csv:493` (standards paraphrases). `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7626`, `docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4728`, `docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3131` (review records).

### 14. data/progressions/science.csv:98 s7-photosynthesis | align | Wrong model

Why: Grade 5 identifies both air and water as matter inputs (docs/courses/science-grade-5/s02.md:57). Grade 7 measures dry mass under different carbon dioxide and lighting conditions, while Biology distinguishes fresh and dry masses (docs/courses/science-grade-7/s04.md:121 and docs/courses/biology/s03.md:16).

Edit: `data/progressions/science.csv:98` (s7-photosynthesis, notes) | `give off oxygen; most of a tree's mass comes from the air.` | `give off oxygen. Carbon in the tree’s newly made sugars and wood comes from atmospheric carbon dioxide. Roots supply water, which also contributes to a living tree’s fresh mass. State whether the record measures fresh or dry mass.`

Edit: `docs/courses/science-grade-7/frame.md:150` | `give off oxygen, so most of a tree's mass comes from the air (MS-LS1-6), from plant mass and gas data` | `give off oxygen (MS-LS1-6). Carbon in the tree’s newly made sugars and wood comes from atmospheric carbon dioxide. Roots supply water, which also contributes to a living tree’s fresh mass. State whether the record measures fresh or dry mass. Use plant mass and gas data`

Ripple: `docs/courses/science-grade-7/frame.md:150`. `data/progressions/parts/sci-68.csv:22` (band drafts). `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7629`, `docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4731`, `docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:3134` (review records).

### 15. data/progressions/science.csv:78 s6-light-paths | align | Wrong model

Why: The grade 6 key explicitly accepts a straight-through perpendicular ray and diagnoses the claim that every crossing changes direction (docs/courses/science-grade-6/s01.md:79, 114). Both statements in the progression and the unit summary in the frame need the same qualification.

Edit: `data/progressions/science.csv:78` (s6-light-paths, notes) | `, and its path bends where it crosses from one transparent material into another (air to water, air to glass).` | `. At a boundary between transparent materials with different refractive indices, an obliquely incident transmitted ray changes direction. A perpendicular ray continues straight.`

Edit: `data/progressions/science.csv:78` (s6-light-paths, notes) | `and bending where it crosses between transparent materials.` | `and the different paths of oblique and perpendicular transmitted rays at a boundary between transparent materials with different refractive indices.`

Edit: `docs/courses/science-grade-6/frame.md:143` | `its path bends where it crosses from one transparent material into another` | `a transmitted ray bends at oblique incidence between transparent materials with different refractive indices and continues straight at perpendicular incidence`

Ripple: `docs/courses/science-grade-6/frame.md:143`. `data/progressions/parts/sci-68.csv:2` (band drafts). `data/standards/ngss-pe-dimensions.csv:582` (standards paraphrases). `docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:5046`, `docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4720` (review records).

### 16. docs/courses/science-grade-8/frame.md:144 s8-wave-amplitude-energy | align | Wrong model

Why: Grade 1 teaches back-and-forth motion (docs/courses/science-grade-1/s04.md:63), and grade 8 measures displacement from equilibrium (docs/courses/science-grade-8/s02.md:37). The force that restores a displaced object describes a cause of its motion.

Edit: `docs/courses/science-grade-8/frame.md:144` | `a vibration is a back-and-forth force` | `a vibration is repeated motion about a resting position, and a restoring force draws the displaced material back toward it`

Ripple: none.

### 17. data/progressions/science.csv:194 phys-stars-make-elements | align | Wrong model

Why: The Physics scoring key awards credit for massive-star explosions, neutron-star collisions and slow neutron capture in aging stars, with different contributions by element (docs/courses/physics/s08.md:86). The existing assessment boundary excludes detailed pathways.

Edit: `data/progressions/science.csv:194` (phys-stars-make-elements, notes) | `over their lives, make elements, and how what a star makes depends on its mass and stage: hydrogen to helium, then heavier elements in massive stars, the heaviest in their explosions.` | `over their lives, make elements and how the products depend on a star’s mass and stage. Hydrogen-burning stars fuse hydrogen into helium. Fusion in stars builds many nuclei through the iron group. Heavier nuclei can form by neutron capture in aging stars and in neutron-rich explosive events, including massive-star explosions and neutron-star mergers. Contributions vary by element.`

Ripple: `data/progressions/parts/sci-hs.csv:60` (band drafts). `data/standards/ngss-pe-dimensions.csv:1181`, `data/standards/ngss-pe-dimensions.csv:1193` (standards paraphrases). `docs/reviews/consolidation/step4-E2/census.csv:3931`, `docs/reviews/consolidation/step4-E2/census.csv:3932`, `docs/reviews/consolidation/step4-E2/hand-list.csv:537`, `docs/reviews/consolidation/step4-E2/hand-list.csv:538`, `docs/reviews/sequence-physics-2026-11-14.md:56` (review records).

### 18. data/progressions/science.csv:160, data/progressions/science.csv:165, data/progressions/science.csv:179 chem-atomic-structure-periodic-patterns, chem-conservation-mole, chem-nuclear-processes | align | Handoff

Why: Biology days 26, 34 and 50 explicitly use the atom model, food subunits and conserved atoms (data/plans/biology/days.csv:27, 35, 51). Chemistry already dates the handoffs to Biology and retrieves them within its own year (docs/courses/chemistry/scope-and-sequence.md:17, 18).

Edit: `data/progressions/science.csv:160` (chem-atomic-structure-periodic-patterns, notes) | `Across bands it assumes s7-food-molecules (grade 7: substances made of atoms and molecules; skips because grades 8 and 9: atoms return in chemistry, grade 10).` | `Across bands this row assumes s7-food-molecules. Grade 7 owns the molecular model. Biology days 26 and 34 use atom and subunit representations, and day 50 uses conserved atoms. Chemistry retrieves this work from Biology. Chemistry unit 1 adds internal atomic structure.`

Edit: `data/progressions/science.csv:165` (chem-conservation-mole, notes) | `Across bands it assumes s7-reactions-atoms (grade 7: atoms are conserved in reactions; skips because grades 8 and 9: chemistry is grade 10).` | `Across bands this row assumes s7-reactions-atoms. Grade 7 owns the molecular model. Biology days 26 and 34 use atom and subunit representations, and day 50 uses conserved atoms. Chemistry retrieves this work from Biology. Chemistry unit 4 quantifies conservation in moles, retrieving the current-year work.`

Edit: `data/progressions/science.csv:179` (chem-nuclear-processes, notes) | `Across bands it assumes s7-food-molecules (grade 7: atoms as the building blocks of substances; skips because grades 8 and 9: atoms return in chemistry, grade 10).` | `Across bands this row assumes s7-food-molecules. Grade 7 owns the molecular model. Biology days 26 and 34 use atom and subunit representations, and day 50 uses conserved atoms. Chemistry retrieves this work from Biology. Chemistry unit 8 retrieves the current-year atomic model and models changes of nuclei.`

Ripple: none.

### 19. data/progressions/science.csv:189 phys-wave-particle-light | align | Handoff

Why: Grade 8 completes the wave model of light in unit 4 (data/progressions/science.csv:121). Chemistry uses it for infrared absorption (data/progressions/science.csv:172), and the Physics frame names Chemistry as its last carrier (docs/courses/physics/frame.md:113).

Edit: `data/progressions/science.csv:189` (phys-wave-particle-light, notes) | `Across bands it assumes s6-light-paths (grade 6: light reflected, absorbed and transmitted by matter; skips because grades 7, 9 and 10 have no light standard; grade 8 adds sound).` | `Across bands this row assumes s6-light-paths. Grade 6 builds ray paths. Grade 8 unit 2 models sound and unit 4 extends waves to light. Chemistry unit 9 reuses frequency-dependent absorption. Retrieve current-year ray work from Physics unit 6, then compare wave and photon accounts using new evidence.`

Edit: `data/progressions/science.csv:188` (phys-wave-math, notes) | `Grows the grade 8 sound and grade 6 light units into one wave relation.` | `Extends grade 8 sound and light waves, building on grade 6 rays, into one quantitative wave relation.`

Edit: `data/progressions/science.csv:190` (phys-em-radiation-effects, notes) | `Across bands it assumes s6-light-paths (grade 6: light absorbed by matter; skips because grades 7, 9 and 10 have no light standard).` | `Across bands this row assumes s6-light-paths. Grade 8 extends ray paths to light waves, and Chemistry applies absorption to infrared light. Retrieve the current-year ray work from Physics unit 6.`

Ripple: `data/progressions/science.csv:188`, `data/progressions/science.csv:190`. `data/progressions/parts/sci-hs-edges.md:69`, `data/progressions/parts/sci-hs-edges.md:70`, `data/progressions/parts/sci-hs-edges.md:71`, `data/progressions/parts/sci-hs.csv:54` (band drafts).

### 20. data/progressions/science.csv:191 phys-digital-information | align | Handoff

Why: The prerequisite is already s6-digital-signals. The Physics scope dates the earlier instruction to grade 6 days 127 to 135 and the Physics return to days 76 and 78 (docs/courses/physics/scope-and-sequence.md:26).

Edit: `data/progressions/science.csv:191` (phys-digital-information, notes) | `Grows the grade 8 idea that digital signals are more reliable than analog.` | `Extends the grade 6 comparison of digital and analog signal reliability to evaluating questions about transmission and storage.`

Ripple: `data/progressions/parts/sci-hs-edges.md:72`, `data/progressions/parts/sci-hs.csv:57` (band drafts).

### 21. data/progressions/science.csv:157 bio-environment-change-species | align | Handoff

Why: Grade 8 unit 4 is Earth in space (docs/courses/science-grade-8/frame.md:146 and s04.md:1). The plate model returns separately in Biology after grade 7, with a day 112 readiness check and day 113 response (data/progressions/science.csv:157 and docs/courses/biology/s08.md:154).

Edit: `data/progressions/science.csv:157` (bio-environment-change-species, notes) | `plate-model rests in grade 8 (from grades 6 and 7): the base text has no grade 8 Earth unit.` | `Grade 8 unit 4 studies Earth in space. It does not revisit plate tectonics, so check the plate model before the Biology case.`

Ripple: none.

Owner list:

- Finding 9. Should students who have not reached radioactive decay in Chemistry learn how half-life works at the start of Earth and Space Science day 26, or do the dating work later? Teach it on day 26 so they can use it the next day.
