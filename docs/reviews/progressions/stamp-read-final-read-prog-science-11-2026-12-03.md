STATUS: PASS
Line: prog science 11
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 20 grade 11 (Physics) rows in full, with the grade 6 to 10 rows they assume and the Earth and Space rows they hand on to; data/standards/ngss-pes.txt (HS-PS2, HS-PS3, HS-PS4 and the HS-ESS1, HS-ESS2 lines placed in Physics); `progression.py check science` (0 failures); the latest Codex read v96 and the fixes merged since.

Verdict: Physics owns HS-PS2-1 to -5, HS-PS3-2, -5, HS-PS4-1 to -5, HS-ESS1-1 to -6 and HS-ESS2-1, -3 once each, as Appendix K places them, in a sound order (forces and momentum, gravity and orbits, energy and fields, electromagnetism, waves and information, stars and the universe, Earth's interior and history). Content is correct and inside the boundaries. The powered-circuit teacher note is specific (one 1.5 V cell, current-limiting resistor, unpowered induction coil on the meter). Every assumes resolves and every hands_on is picked up by Earth and Space.

Earlier findings: v96's seven FIRM rows. Four touch row cells and are SOFT below: the magnet in phys-electromagnetism has no precaution though the grade 8 row has one; "read from star spectra" for the helium share; and three prerequisite-history sentences that skip Chemistry's use of light and of motion and position energy, and credit s8-fields with field energy that s8-potential-energy owns. The other three (the unit 7 alternate case, day 154's derived age, the abundance sources on day 122) are course items, listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | phys-electromagnetism | SOFT | safety specification | no magnet precaution for the coil activity | add: "Use a covered ceramic or alnico bar magnet, no strong rare-earth magnets; keep magnets away from pacemakers and other medical devices and from phones and cards." | physics unit 5 already says this |
| data/progressions/science.csv | phys-big-bang-evidence | SOFT | content precision | the 3:1 share is by mass and comes from emission lines of lightly processed gas, not from star spectra | "(about three quarters hydrogen and one quarter helium by mass, measured in gas clouds little changed by stars)" | physics s08.md:179 |
| data/progressions/science.csv | phys-wave-technologies, phys-wave-particle-light, phys-em-radiation-effects | SOFT | handoff history | light-wave and reflection, absorption, transmission dated to grade 8 only; Chemistry days 38 to 40 used transmission through water | add "last used in Chemistry unit 3 (sunlight through water)" | none |
| data/progressions/science.csv | phys-energy-motion-position, phys-field-energy-interactions | SOFT | handoff history | "grades 9 and 10 do not use" motion and position energy, but Chemistry days 68 and 100 do; field energy credited to s8-fields rather than s8-potential-energy | "last used in Chemistry units 5 and 8"; name s8-potential-energy for energy stored in arrangements | none |

For the lower layers:
- docs/courses/physics/s07.md:80, :67 to :74, scope-and-sequence.md:112 | the promised non-health detector case still needs the tanning and microwave health sources; make the alternate a true non-health case.
- docs/courses/physics/s10.md:62, frame.md:130 | day 154 asks students to derive an age the frame and scope bound to given ages; give the age, or have the scope change the boundary (an owner call for the Earth and Space handoff).
- docs/courses/physics/s08.md:179 | day 122 should say "by mass" and name the gas-cloud and solar sources.

Counts: FIRM 0. SOFT 4. Lower-layer items 3.

<!-- read-hashes {"prog:science:11": {"data/progressions/science.csv#11": "1c996a98ceb9a1a6"}} -->
