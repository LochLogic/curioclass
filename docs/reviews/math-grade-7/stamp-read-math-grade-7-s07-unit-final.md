STATUS: PASS
Line: unit math-grade-7 07 (trusted final read)

Read docs/courses/math-grade-7/s07.md (unit 7, Angles, triangles and prisms, days 121 to 138) cold against the frame row and its seams, checks, safety and Source map lines, the scope's unit 7 section and course-level and focus lines, days.csv rows 119 to 138, and the progression rows m7-angle-relationships, m7-triangle-conditions, m7-cross-sections and m7-area-volume-composite. Every worked number, key, exit, readiness item and error example was re-solved and is correct, including the A1 angle chain (BOD 78, x = 44, FOD 12), the S1 sections (the pyramid plane y + z = 4 through the two side-edge midpoints gives the stated trapezoid) and P1/P2 (42 square meters, 29 cubic meters; 36, 120, 40). Day spans, kinds, codes, the day list, readiness on day 120, the rebuild days 122, 126 and 132 and every day's minute total (50; day 137 sitting 40) match the data. As found, the read FAILED on three FIRMs: the plan said section 7.1 was the only recorded section and labeled items with it, while days.csv and its own header have 7.1 to 7.4. Its focus line called the unit "zero major units out of one", but the scope counts 8 of 8 units. It also left the scope's saved-product minutes in the denominator. Finally, its safety field left out the frame's rule for a student waiting for a replacement compass. All three are fixed in s07.md only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/s07.md:7, 36, 37, 70 | FIRM | contradicts data and itself | "Section 7.1 remains the recorded section"; readiness items 2 and 3 serve section 7.1 and P2's owner is section 7.1, but days.csv (and line 5) put days 126 to 130 in 7.2 and 131 to 134 in 7.3 | Line 7 now "Days.csv records these as sections 7.1 to 7.4."; items 2 and 3 serve 7.2 and 7.3; P2 owner section 7.3 |
| docs/courses/math-grade-7/s07.md:20 | FIRM | contradicts the scope | "This unit contributes zero major units out of one" against the scope's units count of 8 of 8 (unit 7 through its named major minutes); "115 of 800" keeps the saved C1 and P1 production, feedback and revision minutes that the scope says unit plans remove from both totals | "Major work occupies 115 of 749 instructional minutes, 15.4 percent, after excluding 51 assessment minutes within teaching days (C1 24 on day 130, revision 5 on day 132; P1 12, feedback 5, revision 5 on day 136) ... The unit counts among the scope's 8 of 8 units with named major-cluster minutes." |
| docs/courses/math-grade-7/s07.md:132 | FIRM | safety control missing | Field 8 omits the frame/days.csv (129, 130) and progression rule that a student waiting for a replacement compass takes the digital turn first, and paraphrases away "set its point on the work surface" and "count back into a closed tray" | Sentence now: demonstrate opening a compass and setting its point on the work surface, students cover the point before carrying, count compasses back into a closed tray; a student waiting for a replacement takes the digital turn first, then finishes with a sound compass |
| docs/courses/math-grade-7/s07.md:175 | SOFT | exit misses goal | Day 121's goal is sorting by angle relationship, but exit 121 asks about a protractor misreading and acute versus obtuse | Ask the student to sort a new intersecting-ray drawing into adjacent, vertical or straight-pair groups |
| docs/courses/math-grade-7/s07.md:68 | SOFT | exit gives away | S1 supplies marked edge-intersection points for every section, so students mostly join the dots | Mark the plane only for the slanted prism item; students find the intersections |
| docs/courses/math-grade-7/s07.md:61, 68 | SOFT | evidence choice | days.csv day 137 says to reuse the day 131 slice explanations, but the plan keeps day 131 unscored and uses a fresh S1. This is defensible because day 131 is first teaching, and S1 still sits "beside the day 131 record". | Owner call; no change needed |
| docs/courses/math-grade-7/s07.md:142 | SOFT | frame ask | The frame asks the unit plan to list the people and places in its problems. None is listed, though no problem names a person. | Add "People and places: none named; settings are a public-space platform, a package and a picture frame." |
| docs/courses/math-grade-7/s07.md:215 | SOFT | time | Exit 129 leaves each child one digital minute for an ASA construction | Give the exit two minutes of the turn or move it to paper only |
| docs/courses/math-grade-7/s07.md:169 | SOFT | structure | U3 to U11 are merged into the unit plan as for a one-section unit, but data now has four sections | Split into section plans when they are written |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none (optional: days.csv day 137 note could say the day 131 slice record is read as practice beside a fresh S1, matching the plan's choice).
For the layers below: section plans u07-*.md do not exist yet; when written, carry the 7.1 to 7.4 split, the compass-replacement rule and the excluded C1/P1 minutes.

Checked:
- Header, day span, sections, kinds, codes, goals and the 18-row day list against days.csv (scripted compare: all match).
- Readiness (day 120 last 10, three items, keys), retrievals 121, 126, 131, 132, the mixed openings, and the rebuilds on 122, 126 and 132.
- Every key and exit re-solved; error examples A to K.
- Minutes per day in U6 (all 50), day 137 sitting 40, day 136 P1 budget, the device rotation (5 devices x 6 turns x 4 minutes).
- Major minutes per days.csv (115) against the scope's numerator and its focus rules.
- Safety against the frame, days.csv safety column and the progression note; GeoGebra named via link as the no-account tool with a turn plan.
- unitplan.py check.

Not checked: section plans, days, items. External links (no network in this session).

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s07.md line 7, readiness rows 2 and 3, P2 owner: sections now match days.csv (7.1 to 7.4).
2. s07.md line 20: 115 of 749 minutes, 15.4 percent, with the 51 excluded assessment minutes named; unit counted among the scope's 8 of 8 units.
3. s07.md field 8: the full compass routine and the replacement-compass rule added.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:7": {"docs/courses/math-grade-7/s07.md": "e6348cb7f16218a6"}} -->
