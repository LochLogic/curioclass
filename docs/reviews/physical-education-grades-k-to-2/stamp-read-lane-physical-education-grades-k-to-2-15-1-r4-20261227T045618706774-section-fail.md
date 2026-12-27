STATUS: FAIL  
Line: section physical-education-grades-k-to-2 15.1

I read the complete section plan and all eleven non-day pieces against the unit plan, course rules, relevant data rows and lesson engines. The movement progression, independent assessment, support options and most repairs hold together. One timing fault remains in the full assessment rotation. The individual directions and repeated knowledge question have no time in the specified visit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u15-1.md:269-272 | FIRM | timing | The three-minute visit requires five individual performances of 15 seconds, five private answers of 15 seconds and 30 seconds to record and switch. That is `5 × (15 + 15) + 30 = 180` seconds before reading either prompt. The plan additionally requires an individual route direction and private question. The two stems contain 20 words together. Even at an illustrative 200 words per minute, five readings take another 30 seconds. The visit would take 210 seconds and six visits would take 21 minutes against the allocated 18. This breaks the one-adult rule in ENGINES.md:78. | Read the route direction once to the whole class during the existing preparation period alongside Sam's question. At the station, use a brief private recall cue for the prepared answer. Allocate each visit explicitly as five 15-second trips, five two-second recall cues, five 15-second answers and 20 seconds for recording and changeover. Retain separate supervised access for longer responses. Reconcile the unit timing as described below. |
| u15-1.md:156 | SOFT | content | The extra rocking block has children standing on individual spots but asks movers to pause when their hands take weight. The standing exercise gives them no hand support. Day 162 makes the distinction more clearly. | Have children pause over the supporting foot while the teacher demonstrates the corresponding pause on planted hands on a mat. |
| u15-1.md:26-28,38-40,42-44,46-48 | SOFT | other | The plan's descriptions of the transfer tasks are clear, but the day 165 spoken stem differs from the version in s15.md:61. Both ask for the same benefit after tag, and the section matches items.csv:574. | Use the existing items.csv stem as the single spoken version when the unit's goal map is next reconciled. Keep the benefit and imagined game unchanged. |
| u15-1.md:115,286-299 | SOFT | other | The general exit instructions say to read the field 3 prompt. Field 3 ends after conduct and contains no day 170 exit. The movement exit is present in items.csv:583 and on the day. | Add the day 170 exit to field 3, with its existing stem, independent movement correction or private recall, and the rigid-landing example. Keep the reason retry separate. |
| u15-1.md:221-223 | SOFT | handoff | The drawing exchange ends with two papers collected after two different trades. Neither blank provides an ownership mark. Returning both to their original authors is possible with a fixed exchange order, but that order is unspecified. | Before class, put the same private roster identifier on the reverse of each child's two blanks. Collect them face down and sort by that identifier. |

Counts: 1 FIRM, 4 SOFT.

**Data fixes for the lead:** If adopting the assessment timing fix, update `items.csv`, `s15-E4`, `steps` to specify the full prompt during warm-up, a two-second private recall cue after the trip and 15 seconds for the prepared answer. Preserve the shortened visit, access alternatives, answer and samples. Update `s15-E1`, `steps` to specify one common reading of the direction before rotation. Retain its performance criteria.

**For the layer above:** Reconcile `s15.md:40,83` with the full assessment timetable. Preserve one direction heard by each child, one independent performance, a private answer and the three-minute visit. Specify the shared advance reading and `5 × (15 + 2 + 15) + 20 = 180` seconds at the station. No change to the assessment goals or the 20-minute allocation is needed.

**For the layers below:** Carry the assessment timing correction into `d169.md:51-61` when that page is fixed. Day 169 was outside the assigned full-day read. The six assigned pages have the SOFT findings below.

**Checked / not checked:**

- Read `lessons.txt` first, the complete unit and section plans, all eleven pieces, DEFAULTS.md, applicable frame and scope lines, the lesson and engine rules, and the relevant assessment, materials, error, return, source and ledger rows.
- Both verbose day-shape reports returned zero findings for section 15.1. The three reported day findings belong to unit 7.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The underlying read-only day, piece and additional lesson checks returned no FAIL in this section. `frame.py check physical-education-grades-k-to-2` returned zero failures. Printed page fit remains unchecked.
- Verified the cited guidance on [mat work and supervision](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=88), [stretching warm muscles](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/flexibility-exercise-stretching), [gentle stretching without bouncing](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down), [muscle relaxation after activity](https://choc.org/rehabilitation/physical-therapy/physical-therapy-for-orthopedic-and-sports-related-conditions/stretching-exercises-kids-sports-injury-prevention/) and [water during warm-weather activity](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/how-to-keep-cool-during-warm-weather-workouts). The carpet and grass provisions come from the course frame.
- Checked the five end items against instruction and possible answer exposure.

| Item | Where taught | Where checked for an exposed answer |
|---|---|---|
| E1, controlled travel | u15-1.md:137-139,169-171,201-203 | Reserved late bend, assessment directions, strip and route drawings. The assessment removes the teaching aids. |
| E2, jump and landing | u15-1.md:136-139,152-155,202-203 | Route direction, new lane and landing spot. No jump icon or corrective prompt is supplied. |
| E3, held finish | u15-1.md:137-139,171,253-255 | Assessment directions, silent count and removed pictures. No displayed pose supplies the response. |
| E4, stretch benefit | u15-1.md:185,189,200,205,257 | Sam's stem, preparation instructions, effort faces, reach picture and assessment materials. The new situation supplies no benefit. |
| E5, sharing | u15-1.md:153-154,235-241,253-255 | Open practice, partner roles, turn signals and separate arrival exit. The conduct observation removes the scripted exchange. |

- The anticipated errors are explicitly labeled as memory-based in the plan. I relied on the current files and linked sources for factual judgments. The illustrative reading rate is a timing assumption. No classroom trial, local surface inspection, separate safety or sensitivity review, or rendered-art review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-k-to-2:15.1": {"courses/physical-education-grades-k-to-2/u15-1/card.md": "f4e7931c73deba5f", "courses/physical-education-grades-k-to-2/u15-1/faces.md": "7cff7b572783b66a", "courses/physical-education-grades-k-to-2/u15-1/family.md": "1ae3565189ba3eae", "courses/physical-education-grades-k-to-2/u15-1/lin.md": "755103a735eedc9c", "courses/physical-education-grades-k-to-2/u15-1/note.md": "ea226724f5e9adbe", "courses/physical-education-grades-k-to-2/u15-1/opener.md": "beb275adf8af3f83", "courses/physical-education-grades-k-to-2/u15-1/reach.md": "c6374c1fbe6bdbed", "courses/physical-education-grades-k-to-2/u15-1/record.md": "5b411af6e6f95602", "courses/physical-education-grades-k-to-2/u15-1/square.md": "1a9c745db4adeb9f", "courses/physical-education-grades-k-to-2/u15-1/strip.md": "c998570f8a1eb163", "courses/physical-education-grades-k-to-2/u15-1/support.md": "71bb8ca845ad0c25", "docs/courses/physical-education-grades-k-to-2/u15-1.md": "18b087ef5ef7cdd6"}} -->
