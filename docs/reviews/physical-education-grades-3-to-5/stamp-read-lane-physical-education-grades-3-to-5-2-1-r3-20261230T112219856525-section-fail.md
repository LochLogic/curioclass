STATUS: FAIL  
Line: section physical-education-grades-3-to-5 2.1

I read the complete section plan, all ten pieces, the unit plan, the relevant course rules and ledger rows, and the eleven receiving day pages. The throwing, catching, rolling and observation sequence is coherent, and the seven assessment items have identifiable teaching precedents. Two problems prevent a pass. The response plan loses the child's own check entry, and the two-lane assessment path lacks the equipment allocation its timing requires.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:245, skill.md:14-42 | FIRM | lost | `days.csv:23` requires “Each child marks the check on their private skill sheet.” The plan explicitly says nothing is copied, clipping is filing and the teacher records the retry. The supplied sheet reserves marks for the teacher. Comparing, pointing and clipping leave no check entry made by the child. This also affects d022.md:74,123. | Keep the teacher's complete marks and the comparison columns. Add a separate child-owned check entry on the sheet, with a space to mark the chosen check cue and its recorded status. Have children make that entry during the two-minute private comparison at the start, then use it for the sort and final cue choice. Keep filing separate and unscored. |
| u02-1.md:213,217,223,227, materials.csv:23,33 | FIRM | timing | The 25-minute path requires two simultaneous, independent lanes, but the check supply row gives one set of 15 socks, five balls and five bags. On day 20 each lane consumes three sets of five throws before its first fetch. Two lanes need 30 throwing objects at once. Splitting 15 socks into two pools forces additional fetches. Even one extra 15-second fetch per visit adds 45 seconds to 5 × 60 + 3 × 290 = 1,170 seconds, exceeding the 1,200-second check window by 15 seconds. Day 21 also needs a roll and bag set and separate targets at each lane. | Specify two independently stocked check lanes on the 25-minute path. Give each its own 15 socks, five soft balls, five bags, window, gate, hoop, marks and record set. Put the quantities on both check pages and in the materials rows. Retain the one-adult alternative in s02.md:72. |
| u02-1.md:213, d020.md:46, d021.md:44 | SOFT | safety | Waiting children face the side wall, away from the observation lane. The plan asks for a second raised palm there without identifying who or what supplies the visual signal while the sole teacher feeds and records. | Position the teacher at a visible corner of the waiting area and lane, with the throw itself outside the waiting group's sightline. Rehearse a visible stop signal from that position before assessment. Provide the child's established accessible signal if that arrangement is insufficient. |
| u02-1.md:99,114,127,140,213 | SOFT | other | The plan changes the waiting movement at each visit. The day pages generally give just one repeating shadow movement or brisk stepping. Waiting children have work, but the promised progression is absent from the pages a teacher will use. | Put the six-movement sequence in opener.md and have the relevant days direct the teacher to change the waiting movement at each visit. Retain the no-arm-pattern version during checks. |
| u02-1.md:276, sources.csv:17 | SOFT | content | Source 12E links to PDF page 13, where the introduction begins. The relevant throwing clearance and equipment passages occur much later. The plan also still describes the cue verification as outstanding although the ledger names relevant checked sources. | Give 12E the applicable PDF page references for spacing and facility checks. In field 11 distinguish the supported movement cues from the unverified adaptation equivalences and local procedures still awaiting specialist safety review. |
| record.md:1-10, d012.md:21 | SOFT | other | The record piece combines a per-child tally with `rows: 30`. The record generator appends a classroom table to the authored body. Printing 30 complete copies duplicates that classroom table. | Give the individual tally its own printable master and print it 30 times. Keep one generated classroom record. Update the print instruction and private-file row accordingly. |

Counts: 2 FIRM, 4 SOFT.

**Data fixes for the lead**

- In `materials.csv:23`, append to the `lane kit` note that the two-lane check requires 15 socks, five soft balls and five bags **per lane**.
- In `materials.csv:33`, specify one complete set of check targets and marks per simultaneous lane.
- In `materials.csv:24`, specify that the private file contains the teacher tally and a child-owned check entry. Preserve the teacher's separate cue marks.
- In `sources.csv:17`, retain source ID `12E` and amend the citation and `why` fields to identify the relevant throwing-spacing example on PDF page 101 and facility precautions on PDF pages 308 to 310.
- Keep `days.csv:23` unchanged. Its existing goal governs the correction.

**For the layer above**

None requiring a change to the unit's goals or assessment criteria. The shorter check arrangement in s02.md:72 is workable with the two qualified adults, separate lanes and matching supplies it presupposes.

**For the layers below**

- Carry the emergency response and adapted movement criteria onto the day pages.
- Correct the short-period timing and practice omissions identified in the days report.
- Preserve the day 22 handoff in the receiving section. `handbacks.csv:23` allocates 20 seconds to inspect the folded cue and 40 seconds to recall the movement. The existing `u03-1.md:109` does not yet include that minute, and d023.md is unwritten.

**Checked / not checked**

- Read all eleven section fields, ten pieces, s02.md, the required rules and relevant frame and scope passages. Checked the section's rows in days, items, wrongs, errors, parts, materials, handbacks, ledger, hard-to-see, source-map and sources.
- Checked the indicator allocation against [SHAPE America National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/). The owned, reviewed and begun indicators are appropriately distinguished.
- Checked the low release, opposite step, overhand finish and tracking against [Maryland's Critical Elements, page 3](https://msde.maryland.gov/media/17505#page=3) and the underhand movement against [Western Australia's Underarm Throw, page 3](https://k10outline.scsa.wa.edu.au/__data/assets/pdf_file/0009/348705/Fundamental-Movement-Skills-Performance-Assessment-Support-Material-Underarm-Throw.PDF#page=3).
- Checked facility precautions against [SPHEReS Instructional Considerations](https://myspheres.ca/en/supplemental-reading/instructional-considerations/) and [Nova Scotia Physical Education Safety Guidelines](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=308). The latter's one-meter perimeter provision concerns activity rooms. It does not establish a universal throwing distance.
- Checked the one-handed catching option against [NWABA Object Control Catching Adaptations, page 11](https://nwaba.org/wp-content/uploads/2023/05/SAL_Object_Control_Catching_2020_04_14_Final.pdf#page=11). [Doncaster Motor Skill Development](https://www.doncaster.gov.uk/Documents/DocumentView/Stream/Media/Default/ChildrenYoungPeopleFamilies/Documents/SEND%20Toolkit/section-4a-developing-gross-motor-skills-part-2.pdf#page=19) was inaccessible through the web tool and needs a browser check. [NHS children's occupational therapy guidance](https://www.bedslutonchildrenshealth.nhs.uk/services/bedfordshire-and-luton-childrens-occupational-therapy-service/developmental-coordination-disorder-dcd-or-dyspraxia/helpful-activities-for-balance-coordination-and-stability/) supplies examples of seated ball work.
- The specific rolling, walker and low-vision scoring substitutions remain **from memory** as identified in section field 11. The external material checked does not establish those exact scoring equivalences. The timing rates are the authors' estimates, untested with students.
- Both requested `dayshape.py report` runs produced no finding for section 2.1. Sixteen other section-plan days were off their engine. `frame.py check physical-education-grades-3-to-5` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox has no usable temporary directory. The scoped `lesson_course.py` check with printing disabled returned zero failures for the eleven days and ten pieces. Printed fit was not verified.
- Inspected SVG content for agreement with the movement cues. No art-quality judgment or classroom trial was undertaken. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-3-to-5:2.1": {"courses/physical-education-grades-3-to-5/u02-1/blank.md": "5cbe5e9ae6ebed1c", "courses/physical-education-grades-3-to-5/u02-1/checklist.md": "df16a70fe8335b48", "courses/physical-education-grades-3-to-5/u02-1/family.md": "8397a9cab027d05f", "courses/physical-education-grades-3-to-5/u02-1/opener.md": "fc16094e02b027b8", "courses/physical-education-grades-3-to-5/u02-1/parts.md": "cf7bb48679d65560", "courses/physical-education-grades-3-to-5/u02-1/record.md": "2e8332514869d4a4", "courses/physical-education-grades-3-to-5/u02-1/retry.md": "b3767e6bd537a445", "courses/physical-education-grades-3-to-5/u02-1/skill.md": "4f2d64602f354f30", "courses/physical-education-grades-3-to-5/u02-1/tasks.md": "ccede483f7b3e8a1", "courses/physical-education-grades-3-to-5/u02-1/watch.md": "b71538a0807e1d9e", "docs/courses/physical-education-grades-3-to-5/u02-1.md": "d0b5fa418663c750"}} -->
