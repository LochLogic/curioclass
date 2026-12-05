STATUS: PASS
Line: frame science-grade-8 (trusted final read)

Read docs/courses/science-grade-8/frame.md in full against its frames.csv and course-list.csv rows, all 26 grade 8 rows of data/progressions/science.csv (lines 110 to 135) with the grade 3 to 7 rows they assume and their high school hand-ons, the science lens, the science rubric and AGENTS.md "Reads and stamps". No hard fault found: unit and day counts, minutes, row placement, the assumes chain, standards coverage and safety all hold, so the frame passes with eight SOFT notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/science-grade-8/frame.md:96, :107 | SOFT | hand-off | The hand-off table omits ess-sky-observation (hands_on of s8-earth-sun-moon and s8-gravity-solar-system) and ess-mars-water (hands_on of s8-solar-system-scale); the heading names only Physics, Chemistry and Biology. `frame.py check` notes the same. | In :96 write "Handed on to high school (Physics, Chemistry, Biology; Earth and Space Science, elective)"; in :107 add "; ess-sky-observation; ess-mars-water" to the last cell. |
| docs/courses/science-grade-8/frame.md:145 | SOFT | safety wording | The unit 3 stand-ins list "balloons and wool", while the same cell, :52 and rows 118 to 120 make charged tape the default and allow only a latex-free balloon, after an allergy check, as the teacher's option. | Replace "balloons and wool, tape strips" with "tape strips and wool (a latex-free balloon only as the teacher's option, unit 3 field 8)". |
| docs/courses/science-grade-8/frame.md:15-17 | SOFT | completeness | "Expectations started earlier and completed here name the earlier part" leaves out MS-PS4-2, which s6-light-paths starts in grade 6 unit 1 and s8-earth-sun-moon completes in unit 4. | Add "MS-PS4-2 (grade 6 unit 1, light rays; sound added in unit 2 here; completed in unit 4)". |
| docs/courses/science-grade-8/frame.md:33-39 | SOFT | internal match | The year summary places practices and crosscutting concepts that the unit cells do not list: mathematics in unit 6, structure and function in unit 6, energy and matter in unit 3, stability and change in units 1 and 6. "Selected emphases" (:39) covers this, so it is not a contradiction. | Add the missing items to the C3 cells of units 1, 3 and 6, or say at :39 that the summary is fuller than the table. |
| docs/courses/science-grade-8/frame.md:148 | SOFT | wording | "The unit assessment uses the same frequency graph and explanation" can be read as reusing a taught case, which would clash with :26 (the end assessment uses an unseen phenomenon). | "The unit assessment uses the same kind of frequency graph and explanation on a population the class has not seen." |
| docs/courses/science-grade-8/frame.md:146 | SOFT | precision | The examples in parentheses follow "color-dependent bending". Scattering is not bending, and the red moon comes from both. | "(rainbows for color-dependent bending; sunrise colors for scattering; the red moon in a lunar eclipse for both)". |
| docs/courses/science-grade-8/frame.md:147 | SOFT | precision | "genes on chromosomes make proteins" is looser than row 125 ("carry the instructions for proteins"). | "genes on chromosomes carry the instructions for proteins". |
| docs/courses/science-grade-8/frame.md:174 | SOFT | cross-subject | 7.SP.C.6 is listed only as "probability for crosses". Row 133 also uses it in unit 6 to get probability from observed survival frequencies. | "7.SP.C.8b and 7.SP.C.6 (probability for crosses, unit 5; probability from observed frequencies, unit 6)". |

Counts: 0 FIRM, 8 SOFT.

For the layer above: none.

Judgments on the contributor's flags (each checked against the frame and rows):
- Safety for collisions (:143): holds. A light stand-in falls from a low height into a soft catch, and carts and foam blocks run in a cleared low-energy lane with faces and hands outside it. Impact-rated goggles stay on through cleanup, and no eggs are used. This matches row 110 and :50.
- Static charge (:145): holds. Charged tape and an indicator on a stand are the default, with goggles, kept away from mouths, outlets and equipment. A latex-free balloon needs an allergy check and fragment collection. The only issue is stand-in wording (SOFT above).
- Wave energy (:144): accurate. The comparison uses the same frequency, medium, position, area and duration, and larger amplitude means more energy. This meets MS-PS4-1.
- Treatment and inheritance (:147): accurate. Selection changes trait frequency in offspring. Somatic gene therapy is not inherited. MS-LS4-5 is met.
- Measuring natural selection (:148): sound. Trait count divided by population size, graphed over generations and explained with survival and offspring evidence, meets MS-LS4-6 and MS-LS4-4 (one SOFT on assessment wording).
- Where earlier teaching starts (:16): every attribution matches its row: MS-LS1-2 in 6.6 and 7.4, MS-LS1-5 in 7.3, MS-LS1-8 in 6.1, 6.6, 7.1 and 8.1, MS-ETS1-2 in 6.5, 7.2 and 7.6, and MS-ETS1-3 in 7.2. MS-PS4-2 is missing from the list (SOFT).
- Source attribution and anchors (:39, :143): the anchors match the rows (phone drop, truck music, speaker, sky, cattle, penguin fossil). The base sources (S:\) are not in this environment, so the lesson-level base claims could not be verified. Nothing in the frame or rows contradicts them.
- Source day count for 6.4 (:208): it can't be checked against the base here. It is internally consistent: the grade 6 days here sum to 17+34+38+24+20+23 = 156, and 156 + 4 = 160 matches science-grade-6 in frames.csv. This line describes a grade 6 unit, not one of this course's.

Checked:
- frames.csv (6 units, 160 days, 50 min, 5 a week, 32 weeks) against the frame. Unit days 26+20+28+28+27+27 = 156, plus 4 check days (75, 76, 159, 160) = 160, and 32 x 5 = 160.
- Minute budgets: each unit's base plus allocation equals its days x 50 (1,300; 1,000; 1,400; 1,400; 1,350; 1,350). Base days 29+24+30+31+28+31 = 173, and 173 x 45 = 7,785. The 13 condensations in :9, :188 and the source map agree.
- Day ranges in Cross-subject and the readiness days (1, 26, 46, 76, 104, 131) sit at unit boundaries. The mid-unit assessment days (17, 66, 97, 121, 143) each fall inside their unit.
- All 26 grade 8 rows are placed exactly once (5, 2, 4, 4, 5, 6). Owned codes count 26 (25 rows plus MS-PS4-2 on s8-earth-sun-moon). ~MS-PS3-5 is marked applied and is owned by s6-particle-temperature. No other grade's row is claimed.
- The assumes chain: no grade 8 row assumes another grade 8 row. Cross-unit model needs (energy and graphs from unit 1 into unit 2; the wave model from unit 2 into unit 4; the field model from unit 3 into unit 4) run forward.
- Seams last-use grades and readiness counts match the rows' handoff notes. There are four readiness rows in unit 1 and five in unit 6, with the day 131 prompts.
- The hand-off table against the rows' hands_on (two ess omissions, SOFT).
- Each owned performance expectation's stated content covers its NGSS statement (MS-PS2-1 to 2-5, PS3-1, 3-2, PS4-1, 4-2, ESS1-1 to 1-3, LS1-2, 1-4, 1-5, 1-8, LS3-1, 3-2, LS4-1 to 4-6, ETS1-2, 1-3).
- Literacy codes per unit match the rows' cross_subject. The safety notes match the rows' teacher notes.
- `python -X utf8 scripts/frame.py check`: science-grade-8 has 0 failures. Its notes are 6 units, 160 days (156 in units, 4 for checks), and that Seams does not name ess-mars-water or ess-sky-observation.

Not checked: scope and sequence, days.csv, unit plans, days. Also the OpenSciEd base files (S:\CurioClass-sources, not present here), so lesson numbers and base day counts in the source map were checked for internal consistency only.
<!-- read-hashes {"frame:science-grade-8": {"docs/courses/science-grade-8/frame.md": "321460f65b4dd318"}} -->
