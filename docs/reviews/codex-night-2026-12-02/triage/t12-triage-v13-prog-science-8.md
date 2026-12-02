STATUS: DONE
Source: _scratch\codex-night\reports\v13-prog-science-8.md
Counts: align 17, owner 1, stale 0, disagree 0.

### 1. data/progressions/science.csv:121 s8-earth-sun-moon | align | safety

Why: Unit 4 replaces solar viewing with supplied records at docs/courses/science-grade-8/scope-and-sequence.md:53,269 and specifies an indoor lamp model at docs/courses/science-grade-8/s04.md:162. Both viewer exceptions conflict with that lesson.

Edit: `data/progressions/science.csv:121 (s8-earth-sun-moon, notes)` | `Teacher note: never look at the sun directly or through a lens; eclipse viewing only through certified viewers or a pinhole projector.` | `Teacher note: Use supplied eclipse and sky records. Model alignment indoors with a cool lamp and foam balls. Keep beams below faces. Never aim eyes or instruments at the Sun.`

Edit: `docs/courses/science-grade-8/frame.md:146` | `Never look at the sun, even in an eclipse, without certified viewers; the teacher keeps them.` | `Use supplied eclipse and sky records. Model alignment indoors with a cool lamp and foam balls. Keep beams below faces. Never aim eyes or instruments at the Sun.`

Ripple: docs/courses/science-grade-8/frame.md:146, data/progressions/parts/sci-68.csv:45 (band draft).

### 2. data/progressions/science.csv:113 s8-wave-amplitude-energy | align | safety

Why: docs/courses/science-grade-8/frame.md:143-144, docs/courses/science-grade-8/scope-and-sequence.md:29 and docs/courses/science-grade-8/s02.md:187 already exclude the laser. The general paragraph and the progression still allow a future safety read to authorize it.

Edit: `data/progressions/science.csv:113 (s8-wave-amplitude-energy, notes)` | `The base's laser-and-mirror vibration viewer (lesson 3) is replaced by supplied displacement observations or cleared images and data unless the qualified safety read sets a controlled apparatus (a class 2 laser fixed by the teacher, beam and its reflection kept below eye level and stopped on a matte surface).` | `Use supplied displacement observations, cleared images or graphs for lesson 3. No laser or mirror viewer is used.`

Edit: `docs/courses/science-grade-8/frame.md:50` | `the base's laser-and-mirror viewers replaced by supplied observations` | `speakers opened by the teacher in advance;`

Edit: `docs/courses/science-grade-8/frame.md:51` | `unless the safety read sets a controlled apparatus; speakers opened by the teacher in advance; magnets kept from` | `magnets kept from`

Edit: `docs/courses/science-grade-8/frame.md:55` | `; that read is the "safety read" the unit rows name for any laser apparatus.` | `. In unit 2, use supplied displacement observations, cleared images or graphs for lesson 3. No laser or mirror viewer is used.`

Ripple: docs/courses/science-grade-8/frame.md:50-51,55. Earlier wording also appears in docs/reviews/DIGEST.md:220, docs/reviews/frame-science-6-8-fixes-2026-11-14.md:101,216, docs/reviews/frame-science-grade-8-2026-11-14.md:138, docs/reviews/frame-science-grade-8-codex-rerun-2026-11-14.md:158, docs/reviews/consolidation/step4-E2/hand-list.csv:22-23, docs/reviews/consolidation/step4-E2/census.csv:4926,4942 and scripts/course_pages.py:135-136 (text substitution for the older exception).

### 3. data/progressions/science.csv:118 s8-electromagnetic-forces | align | safety

Why: docs/courses/science-grade-8/s03.md:171-172 requires a switched apparatus with one specified cell, a series resistor and brief teacher-controlled connections. Warmth is a stop condition, and the unit uses model records for current and fixed-current turn comparisons at docs/courses/science-grade-8/s03.md:178.

Edit: `data/progressions/science.csv:118 (s8-electromagnetic-forces, notes)` | `keep them away from pacemakers; coils from low-voltage batteries only, disconnected when warm.` | `keep them away from pacemakers. Use the unit 3 switched, current-limited apparatus with its specified cell and series resistor. The teacher checks the circuit, connects it briefly and disconnects it after every trial. Stop for warmth or damage. Use supplied records for other currents and turn counts.`

Edit: `docs/courses/science-grade-8/frame.md:52` | `coils that warm` | `coil trials with the switched, current-limited apparatus in unit 3 field 8`

Edit: `docs/courses/science-grade-8/frame.md:145` | `Coils and batteries warm: low-voltage only, short runs.` | `Follow unit 3 field 8 for coil trials. The teacher checks the series resistor, connects power briefly and disconnects after every trial. Stop for warmth or damage.`

Edit: `docs/courses/science-grade-8/frame.md:145` | `Stand-ins: wire, nails, AA batteries, compasses` | `Stand-ins: the coil, blunt core, switched cell holder and series resistor specified in unit 3 field 8, compasses`

Edit: `docs/courses/science-grade-8/scope-and-sequence.md:41` | `Low-voltage coils run briefly and are disconnected at warmth; magnets stay apart and away from medical implants, phones and cards.` | `Follow unit 3 field 8 for the switched, current-limited coil. The teacher checks the circuit, connects it briefly and disconnects after every trial. Stop for warmth or damage. Keep magnets apart and away from medical implants, phones and cards.`

Edit: `docs/courses/science-grade-8/scope-and-sequence.md:269` | `unit 3 uses low-voltage switched holders and large magnets` | `unit 3 uses the switched, current-limited apparatus and secured magnets specified in unit 3 field 8`

Edit: `docs/courses/science-grade-8/scope-and-sequence.md:279` | `reuse goggles and scales` | `reuse goggles and scales. See unit 3 field 8 for the specified cell and series resistor`

Ripple: docs/courses/science-grade-8/frame.md:52,145, docs/courses/science-grade-8/scope-and-sequence.md:41,269,279, data/progressions/parts/sci-68.csv:42 (band draft). data/plans/science-grade-8/days.csv:50-53,55-57,61-63,69-72 repeats the warmth wording but also specifies the resistor and disconnection after every trial.

### 4. data/progressions/science.csv:110 s8-collision-forces | align | safety

Why: docs/courses/science-grade-8/s01.md:280-281 requires impact-rated goggles through clean-up for the cart and foam tests. docs/courses/science-grade-8/frame.md:143 and docs/courses/science-grade-8/scope-and-sequence.md:17 also require eye protection regardless of breakage.

Edit: `data/progressions/science.csv:110 (s8-collision-forces, notes)` | `eggs or phones replaced by safe stand-ins; eye protection when anything may break.` | `eggs or phones replaced by safe stand-ins. Everyone in the test area wears impact-rated goggles for every drop or collision through clean-up. Use a cleared low-energy test lane with a soft catch and keep faces and hands outside it.`

Ripple: data/progressions/parts/sci-68.csv:34 (band draft).

### 5. data/progressions/science.csv:119-120 s8-fields, s8-potential-energy | owner | safety

Why: docs/courses/science-grade-8/s03.md:172-174 specifies tape, secured magnets and a teacher-positioned book, while data/plans/science-grade-8/days.csv:64-66 explicitly permits a latex-free balloon with allergy checks, goggles and fragment removal. A tape-only rule would withdraw a documented option.

Edit: `data/progressions/science.csv:119 (s8-fields, notes)` | `Students investigate magnets, charged tape and charged balloons (the charged objects are a Curio Class addition, since base 8.3 teaches magnetism only; latex-free balloons offered), and evaluate their own experimental design:` | `Students investigate magnets and charged objects. The electric tests are a Curio Class addition because base 8.3 teaches magnetism only. For physical electric tests, use charged tape and a large indicator on a stand, with goggles, away from mouths, outlets and sensitive equipment. If the teacher substitutes a latex-free balloon, the teacher checks allergies first and collects fragments. Use the unit 3 secured magnet station and its implant precautions. Students evaluate their own experimental design:`

Edit: `data/progressions/science.csv:120 (s8-potential-energy, notes)` | `lifting a book from the Earth, pulling magnets apart or bringing a charged balloon near hair.` | `raising a book above the floor, pulling magnets apart or changing the separation of two oppositely charged strips on supports.`

Edit: `data/progressions/science.csv:120 (s8-potential-energy, notes)` | `the electric case (a charged balloon near hair, with the static-charge addition) and the gravitational case (lifting a book or a cart up a ramp, about 1 day) are Curio Class additions in unit 8.3.` | `the electric case uses two oppositely charged strips on supports. In the gravitational case, the teacher positions a light book at two low heights above a catch mat, with hands and feet clear. These are Curio Class additions in unit 8.3, with about 1 day for the gravitational case. For physical electric tests, use charged tape and a large indicator on a stand, with goggles, away from mouths, outlets and sensitive equipment. If the teacher substitutes a latex-free balloon, the teacher checks allergies first and collects fragments. Use the unit 3 secured magnet station and its implant precautions.`

Edit: `data/progressions/science.csv:118 (s8-electromagnetic-forces, notes)` | `(rubbed balloons, charged tape strips, foil or pith balls)` | `(charged tape and a large indicator on a stand, with the controlled latex-free balloon option in unit 3 field 8)`

Edit: `docs/courses/science-grade-8/frame.md:145` | `rubbed balloons, charged tape strips, foil or pith balls` | `charged tape and a large indicator on a stand, with the controlled latex-free balloon option in unit 3 field 8`

Edit: `docs/courses/science-grade-8/frame.md:145` | `lifting a book, a cart up a ramp` | `the teacher positions a light book at two low heights above a catch mat, with hands and feet clear`

Edit: `docs/courses/science-grade-8/frame.md:145` | `Latex: a latex-free balloon is offered.` | `Use tape by default. For a latex-free balloon, use goggles, check allergies first and have the teacher collect fragments as in unit 3 field 8.`

Edit: `docs/courses/science-grade-8/scope-and-sequence.md:41` | `Static work offers latex-free balloons or tape, and uses no mains electricity.` | `Use tape by default. For a latex-free balloon, follow the allergy, goggle and fragment controls in unit 3 field 8. Keep static tests away from outlets.`

Edit: `docs/courses/science-grade-8/s03.md:173` | `Use tape; balloons need allergy checks; no mouth contact, mains electricity or sensitive devices.` | `Use tape by default. For a latex-free balloon, the teacher checks allergies first and collects fragments. Wear goggles. Keep materials away from mouths, outlets and sensitive equipment.`

Ripple: data/progressions/science.csv:118, docs/courses/science-grade-8/frame.md:145, docs/courses/science-grade-8/scope-and-sequence.md:41, docs/courses/science-grade-8/s03.md:173, data/plans/science-grade-8/days.csv:64-66, data/progressions/parts/sci-68.csv:43-44 (band draft). Earlier descriptions appear in docs/reviews/frame-science-grade-8-2026-11-14.md:43,50,52, docs/reviews/frame-science-6-8-fixes-2026-11-14.md:96,140, docs/reviews/claude-lens-sequence-science-grade-8-s03-2026-11-17.md:14, docs/reviews/claude-fix-science-grade-8-s03-2026-11-17.md:25 and docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4738.

Options: Use tape for every physical electric test, or use tape by default and retain the teacher's controlled latex-free balloon option.

Recommend: Keep tape as the default and retain the balloon option with the safeguards already specified on days 63 to 65.

### 6. docs/courses/science-grade-8/scope-and-sequence.md:65 s8-cell-parts-function, s8-inheritance | align | safety

Why: docs/courses/science-grade-8/s05.md:179-180 assigns the wet procedure to day 122 and paper interpretation to day 123. Day 123 already lists printed materials and no wet hazard at data/plans/science-grade-8/days.csv:124, but its note still instructs the teacher to dispense alcohol.

Edit: `docs/courses/science-grade-8/scope-and-sequence.md:65` | `Days 122 and 123 restore the extraction with teacher-dispensed rubbing alcohol, eye protection, ventilation and no flames or heat; supplied observations are the no-kit fallback, subject to the safety-agent procedure read; students do not cut living organisms on days 125 and 126.` | `Day 122 is the teacher-dispensed extraction with the controls in unit 5 field 8. Day 123 uses supplied paper observations only. On day 122, the teacher dispenses the rubbing alcohol. Use eye protection and ventilation, keep flames and heat away, and use supplied observations if the controls are unavailable. The procedure requires the safety-agent read. Students do not cut living organisms on days 125 and 126.`

Edit: `data/plans/science-grade-8/days.csv:124 (day 123, note)` | `Base 8.5 L12: 10 min; Base 8.5 L13: 40 min. Sensitivity: animals, plants and invented pedigrees only, no personal family traits or health; genetic conditions and disability named with respect. Reproduction at chromosome level within school health policy; no meiosis or protein-synthesis mechanisms. Teacher dispenses rubbing alcohol for extraction, with eye protection, no flames or heat and ventilation; supplied observations are the no-kit fallback. Safety-agent procedure read remains required. Visible precipitate is not pure DNA and does not reveal the organism's genes.` | `Base 8.5 L12: 10 min; Base 8.5 L13: 40 min. Sensitivity: animals, plants and invented pedigrees only, no personal family traits or health; genetic conditions and disability named with respect. Reproduction at chromosome level within school health policy; no meiosis or protein-synthesis mechanisms. Day 122 is the teacher-dispensed extraction with the controls in unit 5 field 8. Day 123 uses supplied paper observations only. Interpret what the precipitate shows and the limits of that evidence. Visible precipitate is not pure DNA and does not reveal the organism's genes.`

Edit: `data/plans/science-grade-8/source-map.csv:84 (source = OSE 8.5 L12, why)` | `Teacher-dispensed extraction restored; supplied observations are the no-kit fallback.` | `Day 122 uses the teacher-dispensed extraction with the controls in unit 5 field 8, or supplied observations if those controls are unavailable. Day 123 uses supplied paper observations only.`

Ripple: data/plans/science-grade-8/days.csv:124, data/plans/science-grade-8/source-map.csv:84, docs/courses/science-grade-8/s05.md:220 (regenerate the unit day list from days.csv). data/plans/science-grade-8/days.csv:123 and docs/courses/science-grade-8/s05.md:219 correctly give dispensing instructions for day 122. Historical two-day wording appears in docs/reviews/sequence-science-grade-8-2026-11-14.md:83,130, docs/reviews/sequence-science-grade-8-fixes-2026-11-15.md:16 and docs/reviews/claude-lens-sequence-science-grade-8-s05-2026-11-17.md:8.

### 7. data/progressions/science.csv:116 s8-kinetic-energy-graphs | align | content

Why: docs/courses/science-grade-8/s01.md:125 gives the fixed-mass example in joules, and docs/courses/science-grade-8/s01.md:14 explains why damage also depends on how the materials deform. Doubling speed quadruples kinetic energy at fixed mass, even when neither collision damages the object.

Edit: `data/progressions/science.csv:116 (s8-kinetic-energy-graphs, notes)` | `Students build and read graphs showing that kinetic energy rises with mass and rises faster with speed (doubling speed far more than doubles the damage), keeping the two relationships separate.` | `Students construct and interpret two graphs. At fixed speed, doubling mass doubles kinetic energy. At fixed mass, doubling speed quadruples kinetic energy. Damage also depends on the materials and how they deform.`

Ripple: data/progressions/parts/sci-68.csv:40 (band draft).

### 8. docs/courses/science-grade-8/frame.md:144 s8-wave-amplitude-energy | align | content

Why: A particle vibrates when it moves back and forth. docs/courses/science-grade-8/s02.md:24,68 tracks its displacement and the transmission of the disturbance through the medium.

Edit: `docs/courses/science-grade-8/frame.md:144` | `(a vibration is a back-and-forth force)` | `(a vibrating object moves back and forth about an equilibrium position, and interactions between neighboring parts of the medium transmit the disturbance)`

Ripple: none.

### 9. data/progressions/science.csv:117 s8-energy-transfer-argument | align | content

Why: Water can warm in a stationary cup. data/progressions/science.csv:79 owns the particle-scale argument in grade 6, and the grade 8 shuttle task distinguishes whole-object motion from warming at docs/courses/science-grade-8/s03.md:65,89.

Edit: `data/progressions/science.csv:117 (s8-energy-transfer-argument, notes)` | `Students argue from evidence that whenever an object's kinetic energy changes (a cart slowing, a speaker cone moving, water warming), energy has been transferred to or from it, using a before and after energy inventory.` | `Students argue from evidence that whenever an object's kinetic energy changes (a cart slowing on felt, a speaker cone speeding up, or a shuttle accelerating toward a magnet), energy has been transferred to or from it, using a before and after energy inventory. Warming of the felt or shuttle is evidence of an accompanying thermal-energy change.`

Ripple: data/progressions/parts/sci-68.csv:41 (band draft).

### 10. data/progressions/science.csv:133 s8-natural-selection | align | content

Why: An advantage acquired by one individual can improve its survival without passing to its offspring. The standard at data/standards/ngss-pe-dimensions.csv:710 and the assessed explanation at docs/courses/science-grade-8/s06.md:14,73 require inherited variation, reproductive success and a specified environment.

Edit: `data/progressions/science.csv:133 (s8-natural-selection, notes)` | `Individuals in a population vary; in a given environment some variations raise the chance of surviving and having offspring, so those traits become more common. Students explain this with probability statements and proportional reasoning.` | `Use the unit 5 inheritance model. From survival and offspring data in a specified environment, explain how an inherited difference can change an individual's probability of surviving and leaving offspring. If carriers leave more descendants on average, the inherited trait can become more frequent over generations. Students explain this with probability statements and proportional reasoning.`

Edit: `docs/courses/science-grade-8/frame.md:148` | `variation in traits gives some individuals a better chance to survive and reproduce in an environment, explained as natural selection` | `inherited differences can give some individuals a better chance of surviving and leaving offspring in a given environment, making those traits more frequent over generations`

Ripple: data/progressions/parts/sci-68.csv:57 (band draft), docs/courses/science-grade-8/frame.md:148 (also leaves inheritance implicit), docs/reviews/frame-english-language-development-grades-6-to-8-codex-2026-11-25.md.log:4741 (frame quotation).

### 11. data/progressions/science.csv:135 s8-reproduction-behaviors | align | content

Why: Nectar is a secretion. The unit scores the shape of a flower tube and the resulting pollen deposition at docs/courses/science-grade-8/s06.md:93, consistent with the plant-parts requirement at data/standards/ngss-pe-dimensions.csv:613,616.

Edit: `data/progressions/science.csv:135 (s8-reproduction-behaviors, notes)` | `bright flowers, nectar, hard shells` | `brightly colored petals that attract pollinators, flower tubes that position a visitor against pollen-bearing or receptive parts, and fruit hooks that help disperse seeds`

Edit: `data/progressions/science.csv:135 (s8-reproduction-behaviors, notes)` | `including animals that help plants reproduce.` | `including animals that help plants reproduce. A nectary is the structure that produces nectar, the pollinator's reward.`

Ripple: data/progressions/parts/sci-68.csv:59 (band draft).

### 12. data/progressions/science.csv:115 s8-forces-motion-mass | align | content

Why: The grade 3 donor at data/progressions/science.csv:35 and the moving-sled key at docs/courses/science-grade-8/s01.md:40 both show unchanged motion under balanced forces. The grade 8 assessment boundary at data/standards/ngss-pe-dimensions.csv:514 specifies a nonaccelerating frame.

Edit: `data/progressions/science.csv:115 (s8-forces-motion-mass, notes)` | `balanced and unbalanced forces change motion (force arrows)` | `balanced forces leave velocity unchanged and unbalanced forces change it, shown with force arrows`

Edit: `data/progressions/science.csv:115 (s8-forces-motion-mass, notes)` | `Boundary: one dimension; no trigonometry.` | `Boundary: use straight-line motion in a nonaccelerating reference frame, change one variable at a time, and leave out trigonometry.`

Ripple: data/progressions/parts/sci-68.csv:39 (band draft) repeats the abbreviated boundary. data/progressions/eld.csv:43 repeats the faulty force gloss twice, also quoted in docs/reviews/frame-english-language-development-grades-3-to-5-codex-2026-11-25.md.log:4207 and docs/reviews/frame-english-language-development-grades-9-to-12-codex-2026-11-25.md.log:1438.

### 13. docs/courses/science-grade-8/s04.md:40 s8-earth-sun-moon | align | prerequisite

Why: data/progressions/science.csv:72 gives grade 5 the observed seasonal pattern and daily rotation, and explicitly reserves the cause of seasons for grade 8. Grade 6 addresses uneven heating by latitude at data/progressions/science.csv:84, and docs/courses/science-grade-8/s04.md:22 already teaches tilt on days 82 to 87.

Edit: `docs/courses/science-grade-8/s04.md:40` | `Six minutes including collection. Invented for practice: at one northern midlatitude site, midday shadows are shorter and daylight lasts longer in June than December. Sketch an Earth-sun model that could account for this yearly pattern and add a moon reflecting sunlight toward Earth.` | `Six minutes including collection. Invented for practice: at one northern midlatitude site, a one-meter stick casts a 30-centimeter midday shadow in June and a 200-centimeter midday shadow in December. Daylight lasts 15 hours in June and 9 in December. Read the June and December records. In which month are daylight hours longer and the midday shadow shorter? Sketch how Earth's spin changes a shadow during one day.`

Edit: `docs/courses/science-grade-8/s04.md:40` | `Rotation explains daily sky motion. A consistently tilted axis during Earth's orbit produces changing solar elevation and daylight duration. Moonlight is reflected sunlight; accept an incomplete initial model as diagnostic evidence.` | `June has longer daylight and a shorter midday shadow. The sketch shows Earth's daily rotation changing the Sun's apparent position and the shadow's direction or length.`

Edit: `docs/courses/science-grade-8/s04.md:42` | `compare fixed-axis orbital drawings for daylight and seasonal sky patterns, including the reflecting moon.` | `read a seasonal-pattern graph to identify longer daylight and shorter midday shadows at the same site.`

Ripple: docs/courses/science-grade-8/s04.md:42 repeats the premature tilt requirement in the day 78 repair.

### 14. docs/courses/science-grade-8/s06.md:38 s8-anatomical-relationships | align | prerequisite

Why: A single shell of unspecified origin cannot establish its habitat or when it came to rest in the inland layer. The grade 3 donor at data/progressions/science.csv:43 explicitly requires in-place marine fossils and evidence from the enclosing sediment for that inference.

Edit: `docs/courses/science-grade-8/s06.md:38` | `A shell fossil occurs in an inland rock layer. What does it tell us about past life and conditions there?` | `Several marine shell fossils are preserved in place in undisturbed marine sediment now found inland. What do the fossils and sediment together support?`

Edit: `docs/courses/science-grade-8/s06.md:38` | `A shelled organism lived when the sediment formed; the setting then could support aquatic life.` | `Marine organisms lived here and sediment accumulated in water. A single loose shell would not establish the former setting.`

Edit: `docs/courses/science-grade-8/s06.md:43` | `infer former environments from shell records` | `infer former environments from in-place marine fossils and their surrounding sediment`

Ripple: docs/courses/science-grade-8/s06.md:43 uses shell records again in the day 133 repair.

### 15. data/progressions/science.csv:122 s8-gravity-mass | align | downstream agreement

Why: docs/courses/science-grade-8/s04.md:30 names the day 100 mass and attraction plot, and docs/courses/science-grade-8/s04.md:75 varies each mass in turn with separation fixed. An orbital-period versus distance plot cannot isolate the effect of changing either mass in that comparison.

Edit: `data/progressions/science.csv:122 (s8-gravity-mass, cross_subject)` | `math:7.RP.A.2 (tables of mass and force: does the pull grow in proportion to the mass); math:8.SP.A.1 (scatter plot of orbital period against distance); lit:RST.6-8.7; lit:RST.6-8.9; lit:WHST.6-8.8` | `math:7.RP.A.2 (force ratios at fixed separation and fixed partner mass); math:8.SP.A.1 (plot the varied mass against attractive force at fixed separation and fixed partner mass); lit:RST.6-8.7; lit:RST.6-8.9; lit:WHST.6-8.8`

Edit: `data/progressions/science.csv:122 (s8-gravity-mass, notes)` | `(simulations, tables of mass, distance and orbital period)` | `(separate mass-versus-force comparisons at fixed separation, varying each mass in turn, and an orbit model for application)`

Ripple: data/progressions/parts/sci-68.csv:46 (band draft), docs/reviews/claude-lens-sequence-science-grade-8-s04-2026-11-17.md:8 and docs/reviews/progression-science-2026-11-13.md:202 (earlier descriptions of the plot or data).

### 16. data/progressions/science.csv:123 s8-gravity-solar-system | align | standards coverage

Why: Disk formation is an attached core idea at data/standards/ngss-pe-dimensions.csv:740 and already earns four points on the day 102 model at docs/courses/science-grade-8/s04.md:76. docs/courses/science-grade-8/scope-and-sequence.md:149 assigns the connected orbit, disk and galaxy model to the same row.

Edit: `data/progressions/science.csv:123 (s8-gravity-solar-system, notes)` | `Students model orbits (physical or computer) and explain why planets keep circling instead of flying off or falling in. Boundary: no Kepler's laws.` | `Students build and use a model showing gravity drawing gas and dust into a rotating disk, with the Sun forming at the center and planets forming from material in the disk. Use the model to explain how gravity curves planetary orbits and governs stellar motion in the Milky Way, one galaxy among many. Leave out Kepler's laws and apparent retrograde motion.`

Ripple: data/progressions/parts/sci-68.csv:47 (band draft).

### 17. data/progressions/science.csv:129 s8-human-trait-technology | align | downstream agreement

Why: docs/courses/science-grade-8/s05.md:22-24,216-222 and data/plans/science-grade-8/days.csv:118-121,126 place the sexual-inheritance model before the technology inquiry and asexual copying after it. The earlier repair record at docs/reviews/progression-science-fixes-2026-11-13.md:12 records a same-grade link without resolving that overlap.

Edit: `data/progressions/science.csv:129 (s8-human-trait-technology, notes)` | `Same-grade ground: follows s8-genes-proteins-traits and s8-inheritance in unit 8.5; no earlier-grade skill is assumed, since the standard has no articulation line below grade 8.` | `Same-grade ground: the technology inquiry follows the gene-protein model (s8-genes-proteins-traits) and the sexual-inheritance and cross model introduced by day 117 (s8-inheritance). It overlaps further inheritance practice on days 118 to 120. Asexual inheritance comes on day 125 and is not an entry requirement. No earlier-grade skill is assumed, since the standard has no articulation line below grade 8.`

Ripple: docs/reviews/progression-science-2026-11-13.md:90-91 and docs/reviews/progression-science-fixes-2026-11-13.md:12 use the older “rows they follow” description.

### 18. docs/courses/science-grade-8/frame.md:144 s8-wave-amplitude-energy | align | downstream agreement

Why: There is no separate reteach lesson, but the teacher-notes cell omits the two keyed checks and the responses they trigger. docs/courses/science-grade-8/s02.md:33-40 and docs/courses/science-grade-8/scope-and-sequence.md:27 already reserve day 26 for readiness and ten minutes each on days 28 and 32 for response.

Edit: `docs/courses/science-grade-8/frame.md:144` | `Retrieval tasks on the wave model and grade 4's wave rows (used in grade 6 unit 5), no reteach lesson.` | `Day 26 checks the returning wave and light-ray models. Respond to the results in two ten-minute blocks, on days 28 and 32.`

Ripple: docs/reviews/consolidation/step4-E2/hand-list.csv:23 and docs/reviews/consolidation/step4-E2/census.csv:4942 (copies of the teacher-notes cell).

Owner list:

5. Should teachers use only tape for static electricity, or keep a latex-free balloon as an option? Keep tape as the default and allow the balloon with an allergy check, goggles and teacher collection of fragments.
