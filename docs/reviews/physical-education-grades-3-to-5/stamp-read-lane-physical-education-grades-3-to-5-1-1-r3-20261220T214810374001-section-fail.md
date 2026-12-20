STATUS: FAIL
Line: section physical-education-grades-3-to-5 1.1

I read the complete section plan, its eleven day blocks, the unit plan, the applicable course rules and the available CSV records. The sequence builds coherently from the grade 2 retrievals to independent movement and conduct checks. Two FIRM findings prevent a pass. The day 4 exit requires one teacher to operate five separate entrances, and day 6 loses the required feedback on choosing open space. No section piece files were present in this checkout.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-1.md:61,149 | FIRM | one-adult | E4 requires the teacher to lower a hand from across the entrance of each separate loop's dock. Five children travel on five separate loops simultaneously. One teacher cannot occupy all five entrances. The four minutes allow 30 seconds for directions and 6 × 35 = 210 seconds for waves. Running the specified pass individually would take 30 × 35 + 30 = 1,080 seconds, or 18 minutes. | Give all five docks a common opening signal from one visible position outside travel. Mark each entrance with flat lines. Have the five movers pass their closed entrances once, then open all five together with one visible and audible signal. Retain the six 35-second waves and individual observations. |
| u01-1.md:167 | FIRM | lost | The regular day 6 rounds give partner feedback on scanning alone. The day 6 goal in days.csv requires feedback on both scanning and choosing open space. Unit plan s01.md:66 also explicitly requires feedback on the space choice. A child can look up and still choose an occupied route. E6 subsequently tests that choice without the scheduled feedback practice. | Keep eight two-minute rounds. Give the mover two possible routes within a separated playing area. In rounds 1 to 4 partners report whether the mover scanned. In rounds 5 to 8 they report whether the chosen route left room to travel and slow. Rotate roles and retain the shared halt throughout. |
| u01-1.md:136,236-239 | SOFT | content | The day 3 demonstration covers the intended content, but the planned question about easing out of a run in s01.md:16 disappears from both the day block and the talk list. | Add “What helps me ease out of a run?” to day 3's Together part. Have children show the slowing walk before the gentle stretch. |
| u01-1.md:70,180 | SOFT | timing | The maximum dictation arrangement uses all 120 seconds. Two 45-second dictations plus 30 seconds for collection leave no separate time to introduce the new situation or read the two prompts. The adjacent cool-down offers a workable place for those directions. | Read the new situation and both prompts during the final 20 seconds of the cool-down, with cards still face down. Begin the independent 90 seconds together and retain the 30-second collection. |
| u01-1.md:223,232 | SOFT | handoff | The opening slip promises feedback and one assigned cue. The exit requires children to copy their teacher's marks. The plan does not explicitly say the slip carries the complete set of marks needed for that transfer. | Print the separate movement, naming, conduct and picture-part marks on each private slip alongside the assigned cue. Have children transfer those marks and identify their next practice cue. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead: none. The existing day 6 goal should stand.

For the layer above: none.

For the layers below: none established. No day files were read.

Checked / not checked:

- Read `u01-1.md` and `s01.md` in full, all columns of days.csv for days 1 to 11, the section's ledger entries, the applicable frame and scope lines, DEFAULTS.md, and the prescribed engine, lesson, planning and review rules.
- Both verbose dayshape reports completed without a finding for section 1.1. The 24 flagged teaching days belong to other sections.
- `lesson.py check` stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. The fallback `frame.py check physical-education-grades-3-to-5` returned zero failures.
- All eleven planned days total 35 minutes. The eight teaching days meet the movement engine's five-minute combined individual and partner floor. The respond day provides nine independent minutes. The teaching-day `Show:` checks include teacher actions.
- The day 2 baseline fits 6 × (5 × 20 + 20) = 720 seconds. Day 9 visits fit 6 × (5 × 40 + 40) = 1,440 seconds. Day 10 visits fit 3 × (5 × 25 + 55) = 540 seconds. The maximum oral picture schedule uses 30 × 30 seconds plus 60 seconds of directions across the two eight-minute intervals.
- Checked the standard claims against the local indicator file and [National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/). Checked movement order and stretching against [Warm Up, Cool Down](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down), and the muscle explanation against [the cited tendon and muscle explanation](https://my.clevelandclinic.org/health/diseases/10915-de-quervains-tendinosis).
- Checked tag boundaries, contact and reset arrangements against [New Brunswick physical education safety guidelines, pages 149 to 150](https://www2.gnb.ca/content/dam/gnb/Departments/ed/pdf/K12/curric/Health-PhysicalEducation/SafetyGuidelinesElementaryMiddleCurricular.pdf#page=149), and the chest cue and signals against [Manitoba physical education outcomes](https://www.edu.gov.mb.ca/k12/cur/physhlth/grade_1.html). Checked the water and heat guidance against [Preventing Drowning](https://www.cdc.gov/drowning/prevention/index.html) and [Heat Illnesses](https://wwwnc.cdc.gov/travel/page/travel-to-hot-climates).
- The error examples are labeled from memory in the plans. Their frequency has not been independently established. The timings and room layouts remain untested with children.
- `courses/physical-education-grades-3-to-5/u01-1/` was absent. Only days.csv and ledger.csv existed in the course data directory. Consequently, separate pieces, rendered pictures, item keys, wrong-answer rows, materials, part records and actual day-to-plan agreement could not be checked. The section explicitly lists its outstanding materials in field 11.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-3-to-5:1.1": {"docs/courses/physical-education-grades-3-to-5/u01-1.md": "245f4b049f2f194b"}} -->
