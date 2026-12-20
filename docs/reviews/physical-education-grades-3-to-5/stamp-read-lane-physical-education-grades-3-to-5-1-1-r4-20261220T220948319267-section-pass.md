STATUS: PASS  
Line: section physical-education-grades-3-to-5 1.1

I read the complete section plan against the unit plan, applicable course rules, all eleven day rows and 83 section ledger entries. The plan preserves the three assessed outcomes, separates practice from assessment, provides individual evidence and schedules feasible observation rotations. No FIRM finding stands. The plan is ready for Claude's final read. The section directory does not exist in this checkout, so the verdict covers the plan alone.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-1.md:123 | SOFT | ladder | Naming a dodge does not explicitly retrieve the direction word that `s01.md:35` asks children to supply. The subsequent lesson teaches direction, but the opening could miss that prior knowledge. | After the dodge, ask “Which way did you go?” Supply the direction word on a miss and ask for the direction of the next turn. |
| u01-1.md:136 | SOFT | content | The day 3 demonstration and practice cover the intended gradual finish, but the planned question in `s01.md:16` disappears. | Before modeling the finish, ask “What helps me ease out of a run?” Accept slower walking followed by a gentle stretch once warm. |
| u01-1.md:88,145 | SOFT | handoff | E3 asks which phase follows the last skipping round. Its G repair emphasizes preparation before brisk travel without explicitly contrasting the correct ending phase. | During Order, have children enact the beginning and ending of one short routine and name the cool-down after brisk travel. Keep the existing five minutes. |
| u01-1.md:214–215 | SOFT | timing | The all-oral option just fits. Thirty responses × 30 seconds + 60 seconds for directions = 960 seconds, exactly 16 minutes. An additional ten seconds for six children consumes another minute. The paper fallback is available, but the teacher needs a clear allocation before starting. | Assign response modes before class. For example, reserve six 40-second turns and twenty-two 30-second turns, with two independent paper responses. That uses 900 seconds for oral responses and 60 seconds for directions. Preserve all eight choices for every child. |
| u01-1.md:232,243 | SOFT | handoff | Day 11 collects each child's remaining cue, but the section names only the general return of the routine on day 12. It leaves the use of those individual notes implicit. | Add a handoff directing the teacher to carry unresolved movement and entry cues into the first safe-space observation in unit 2, keeping the throwing retrieval intact. |

**Counts:** 0 FIRM, 5 SOFT.

**Data fixes for the lead:** none.

**For the layer above:** none.

**For the layers below:** none observed. No day files were available.

**Checked / not checked:**

- Read `u01-1.md`, `s01.md`, `DEFAULTS.md`, the relevant frame and scope provisions, engine and lesson rules, section-plan requirements, and applicable repository read rules.
- Checked every column of days 1–11 and all 83 matching ledger entries. The unit's generated day-list fields match the corresponding CSV values word for word. No `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv` or section pieces exist in this checkout.
- Both requested `dayshape.py` reports produced no finding for section 1.1. The 24 reported plan findings concern other sections. `frame.py check physical-education-grades-3-to-5` returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. A retry with print rendering disabled had not completed. No section-specific FAIL appeared.
- All eleven days total 35 minutes. Days 1–8 provide 10, 20, 12, 21, 17, 19, 16 and 11 combined independent or partner minutes respectively, meeting the movement engine's five-minute floor. Day 11 supplies nine independent minutes. The teaching days include visible retrieval, a listed `Show:` response with a teacher action and an individual exit.
- Checked the baseline and observation arithmetic. Day 2 uses 6 × (5 × 20 + 20) = 720 seconds. Days 4 and 5 each use 6 × 35 + 30 = 240 seconds for their exits. Day 8 uses 60 + 6 × (5 × 10 + 10) = 420 seconds. Day 9 uses 6 × (5 × 40 + 40) = 1,440 seconds. Day 10 uses 3 × (5 × 25 + 55) = 540 seconds for movement checks. Concurrent work is named.
- Verified the three indicators against [National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/). Checked movement and stretching guidance against [Warm Up, Cool Down](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down), tag controls against [New Brunswick safety guidelines](https://www2.gnb.ca/content/dam/gnb/Departments/ed/pdf/K12/curric/Health-PhysicalEducation/SafetyGuidelinesElementaryMiddleCurricular.pdf#page=149), and signals and chest cues against [Manitoba grade 1 outcomes](https://www.edu.gov.mb.ca/k12/cur/physhlth/grade_1.html).
- Checked the dry-land reminder against [Preventing Drowning](https://www.cdc.gov/drowning/prevention/index.html), weather precautions against [Heat Illnesses](https://wwwnc.cdc.gov/travel/page/travel-to-hot-climates), and the muscle explanation against [the cited tendon reference](https://my.clevelandclinic.org/health/diseases/10915-de-quervains-tendinosis). The section's disclosure wording agrees with the repository's health guidance.
- The error contrasts and additional letters J–N are explicitly from memory. The proposed timings and layouts remain untested. No classroom trial, rendered picture review, independent item-key solve or day-page comparison was possible.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-3-to-5:1.1": {"docs/courses/physical-education-grades-3-to-5/u01-1.md": "57e27d134eb772db"}} -->
