STATUS: FAIL  
Line: section science-grade-7 2.1

I read `u02-1.md` and all 14 non-day pieces in full against the unit plan, course requirements, relevant ledger rows and original source records. The investigation has a coherent progression from observation through design criteria to reaction evidence. Three hard faults remain. Two instructions require evidence the supplied records do not contain, and the day 28 plan loses the required revision of system boundaries.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:64`, `needs.md:10-15` | FIRM | content | Day 25 requires comparing the time of use with the time of the peak. The sheet supplies peak temperatures and minute-12 temperatures, but neither peak time. Students cannot make the specified comparison. | Replace the instruction with “Compare each predicted temperature at minute 12 with the 35 °C requirement. Then uncover the peaks and explain why the higher peak does not decide the choice.” |
| `u02-1.md:66`, `sequence.md:15-23` | FIRM | content | The instruction refers to the meal’s “higher reading.” The meal was observed to be warm. The thermometer series measures the heater in a separate investigation. Assigning that reading to the meal defeats the distinction taught on day 24. | Write “Relate the observed warming of the meal to faster average particle motion. Its temperature was not measured. Keep the heater readings separate.” |
| `u02-1.md:110-113` | FIRM | lost | `s02.md:28` requires revising arrows **and boundaries** on day 28. The plan adds arrows to the existing poster without requiring any boundary revision. The new boundaries on E28 are a separate transfer task. | During Together, add an inner boundary around the reacting materials inside the original heater-and-meal boundary. During On your own, require both boundaries and identification of which paths cross each. Keep both on the revised poster for day 34. |
| `u02-1.md:20-23` | SOFT | content | The purported printed versions of E24, E26 and E27 differ from `items.csv:118,120-121`. E25 also omits the temperature relationships supplied by the actual Glove card. The intended judgments survive, but these are unreliable copies. | Use the exact item stems, answers and wrong-answer wording from the corresponding rows. Include the Glove card’s two temperature relationships when describing its stimulus. |
| `u02-1.md:23` | SOFT | key | “A stayed at 21 °C” implies knowledge of the intervening temperatures. Only the start and minute 10 were observed. A temporary rise and subsequent fall would produce the same endpoints. The existing qualification about offsetting transfers helps. | Use “Both cups read 21 °C initially and at minute 10. No net warming was detected between those readings. The intervening temperatures and individual transfers are unknown.” |
| `u02-1.md:28-33` | SOFT | handoff | Field 4 omits error F, although `wrongs.csv:181-182` assigns F to the day 26 and 27 practice items. | Add F with the wrong example of changing sleeve and amount together, the controlled comparison beside it, and an immediate correction during independent work. Retain the registered day 32 shared repair. |
| `u02-1.md:123` | SOFT | key | The written-task look-for permits a claim about reaction, transfer “or both.” `s02-W27` requires reasoning about both. | Require a claim addressing possible energy release and possible new material, with the corresponding evidence and limits for each. |
| `u02-1.md:110` | SOFT | content | “Hydrogen ... was absent from the inputs” can be read as denying the presence of hydrogen atoms in water. The Gas evidence sheet makes the distinction correctly. | Write “Hydrogen gas was absent from the starting materials. Its atoms were already present and have regrouped.” |
| `u02-1.md:143` | SOFT | other | The outstanding-work list still names the five days, records and exits that now exist. It also omits the memory attribution for error D. | Remove the completed deliverables and identify A and D as memory-derived error sources, consistent with `errors.csv:13,16`. |

**Counts:** 3 FIRM, 6 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s02-X27`, `answer` and the meeting example in `samples`: replace the assertion that A stayed at 21 °C with the endpoint wording above. Preserve the existing rejection of the label as proof.
- No other CSV changes needed for the section findings.

**For the layer above:**

- `s02.md:93` describes the day 25 exit as drawing arrows “in and out.” Change the exit-shape description to drawing one internal energy path and one outward path across a specified boundary, matching `days.csv` day 25 and `s02-X25`.
- `s02.md:96` describes revision of a diagram for a new reacting pair. The actual field 5 exit at line 79 deliberately withholds evidence establishing a reaction and asks students to draw the model. Change the goal-map exit description to “Draws boundaries and energy arrows for an unfamiliar sealed process and explains what matched readings establish about transfer and reaction.”
- `s02.md:136` says the frame requires a live ration-heater demonstration. `frame.md:63,148,197` already requires supplied observations. Remove the obsolete attribution while retaining the prohibition on live use.

**For the layers below:** Day 28 also loses the boundary revision. Day 25 correctly avoids assigning the heater readings to the meal and can retain its existing comparison of proposed designs.

**Checked / not checked:**

- Read all section pieces, including the family note, record sheet, both SVG stimuli, five-day progression, supports and expected errors. Checked relevant CSV rows and both adjacent handoffs.
- Verified the original lesson 1 transcript, pages 2-3, lesson 2 observation reference, page 1, and teacher edition, page 22, in the [OpenSciEd Unit 7.2](https://openscied.org/instructional-materials/7-2-chemical-reactions-energy/) archive. The eight rounded temperatures, visible grain changes, separate meal and hydrogen identification agree with those records. Local source archive: :codex-file-citation{path="S:/CurioClass-sources/openscied-ms/unit-7.2-chemical-reactions-energy/full-unit/OpenSciEd Unit 7.2.zip" purpose="source"}
- Checked the science against [MS-PS1-6](https://www.nextgenscience.org/pe/ms-ps1-6-matter-and-its-interactions), [MS-ETS1-4](https://www.nextgenscience.org/pe/ms-ets1-4-engineering-design), [ACS heat and temperature guidance](https://www.acs.org/middleschoolchemistry/lessonplans/chapter2/lesson1.html) and the [FAA heater hazard alert](https://www.faa.gov/sites/faa.gov/files/other_visit/aviation_industry/airline_operators/airline_safety/safo06008.pdf). Error origins A and D remain marked from memory in the course register. No substantive finding rests solely on memory.
- Both verbose day-shape reports had zero findings for section 2.1. All 14 pieces passed the text-only lesson checks.
- The original lesson check stopped because the sandbox had no writable temporary directory. The text-only rerun exited 1 repository-wide with no scoped FAIL. `frame.py check science-grade-7` returned zero failures. Printed page and slip fit remain unverified.
- No live equipment, chemical trials, personal disclosures or compulsory public responses are required here. No classroom trial or visual-quality review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-7:2.1": {"courses/science-grade-7/u02-1/cocoa.md": "6b9f4f48e3217925", "courses/science-grade-7/u02-1/cup.md": "44743a6c208e95a1", "courses/science-grade-7/u02-1/family.md": "c5bc4a3fd3583ade", "courses/science-grade-7/u02-1/gas.md": "99e18713804e8c33", "courses/science-grade-7/u02-1/glove.md": "4d9c4645a352c337", "courses/science-grade-7/u02-1/grains.md": "e1b6f6941c81f518", "courses/science-grade-7/u02-1/mat.md": "1b3c8564a184c3c2", "courses/science-grade-7/u02-1/motion.md": "cbcf367cddcbab4f", "courses/science-grade-7/u02-1/needs.md": "c3226e96393c87d0", "courses/science-grade-7/u02-1/opener.md": "5b11d273b99ac649", "courses/science-grade-7/u02-1/record.md": "60747f650205bbbb", "courses/science-grade-7/u02-1/sequence.md": "d17bcc9538844b60", "courses/science-grade-7/u02-1/sort.md": "2d3fec48ecf8be42", "courses/science-grade-7/u02-1/system.md": "78c3e1d7fc8dc26d", "docs/courses/science-grade-7/u02-1.md": "22fdb6b08650050a"}} -->
