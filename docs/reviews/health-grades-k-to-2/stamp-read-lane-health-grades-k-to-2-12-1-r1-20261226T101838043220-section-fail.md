STATUS: FAIL  
Line: section health-grades-k-to-2 12.1

I read the complete section plan, all 13 pieces, the unit plan, the relevant course rules and ledger rows, and the five receiving day pages. The health content is sound and the ordinary sequence is coherent. Three FIRM findings remain concerning independent work, scoring and the first assessment choice. The assessment choice requires an upstream correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-1.md:62,89,105,126,143,160 | FIRM | engine | The whole-class repair branch breaks I3. DEFAULTS.md:6 requires five minutes of independent work. When more than ten children struggle, everyone receives a one-minute model inside the five-minute block. Even counting the entire final minute of checking as independent work gives only 5 − 1 = 4 minutes. The stated private try and revision actually receive three. This affects all four teaching days. | Put the whole-class model before independent work, using a minute of the optional partner practice when needed. Protect five minutes of individual work. Retain the flexible teacher group for individual coaching while the others work. Carry the change through all four days and the shortened paths. |
| u12-1.md:58 and record.md:12 | FIRM | key | “Reserve help for actual prompting on retry” contradicts s12.md:85, frame.md:74 and scope-and-sequence.md:27. Those also require shown with help for a step demonstrated on some tries. A child with inconsistent independent evidence currently has no correct marking instruction. | Define H as demonstrated on some tries or on a successful prompted retry. Keep access independent, unobserved evidence blank and the independent attempts recorded separately. Apply the definition to the record and daily marking directions. |
| u12-1.md:38-40, checkscript61.md:17-23, items.csv:611 | FIRM | key | Amira supplies a banana choice immediately before the child is asked what snack to offer. E1a independently awards the entire choice mark for banana. The child can repeat that answer without making a choice. The color reason fails E1b, but that does not protect E1a. This meets AGENTS.md:110-112's same-question rule. The wording originates in s12.md:51. | Secure the child's pick before reading Amira's color suggestion. Then ask how the chosen food could help her dance. Preserve both marks, both foods and the challenge of supplying a health reason. Obtain the corresponding unit correction below. |
| u12-1.md:108-110 | SOFT | timing | The double fold-in gives day 57 exactly 180 seconds for two mouse rounds and 300 seconds for modeling and two hurt rounds. At 45 seconds per child, that is 2 × 90 + 120 + 2 × 90 = 480 seconds. There is no separate allowance for placing figures, switching scenes or hiding them. The final solo minute also becomes a face check. | Preplace the figures. Allow 30 seconds for changing scenes and 30 for clearing by making the four rounds 75 seconds each. Put the face check outside the protected solo block, with its own minute in the revised schedule. |
| pick.md:8, u12-1.md:82,159 | SOFT | handoff | The card instructions put the step names on its back, then tell pairs to turn it over for unaided rehearsal. The written sequence could remain visible to readers. Day 60 specifies labeling the model pictures, which helps but leaves the master ambiguous. | Specify that only the teacher's demonstration set has labeled backs. Give children blank backs and cover the teacher's set during Bo's turn. |
| checkscript61.md:2,8,13 | SOFT | other | This adult-only script is classified as `piece: blank`. The builder treats that filename and kind as a student sheet, despite the explicit desk-only instruction. See scripts/lesson.py:3377-3380,3654-3660. The teacher directions prevent a definite classroom giveaway. | Use `piece: sheet` without a preset so the builder produces a teacher page. Keep the adult-only delivery directions and existing filename. |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- In `items.csv`, `s12-E1a`, change `practice` to `Shape: Advise a dancer before hearing a color preference.` Keep both food choices and the separate pick mark. Update the item version with the approved change.
- In `materials.csv`, `Four decision pictures`, clarify the `note` as `pick.md. Label only the teacher set. Student backs stay blank. Cover the last step at first. Hide the complete card for Bo and solo work.`
- The marking correction changes the instructions and record legend. No change to the existing three scale names is needed.

For the layer above:

- **s12.md:51.** Move Amira's color statement between the independently secured choice and the reason question. The unit's separate scoring requirement at line 85 makes the current advance suggestion a complete answer to the first scored component. Preserve the unit goal and both components.
- **DEFAULTS.md:5 and LESSON-DAY.md:19,432-436.** Reconcile the documented prose limits with the active kit 21 exception in scripts/lesson.py:602-608. The checker permits 720 teaching words and 800 assessment words here. I treated the active kit exception as operative and did not fail these pages for that discrepancy.

For the layers below:

- Carry the reduced-calendar alternatives into the actual teaching pages, including materials, reassigned feedback and self-checks.
- Restore the individual-miss teacher moves specified in the Together parts.
- Apply the shared independent-work, marking and assessment corrections above without counting them again.

Checked / not checked:

- Read the named kit lessons first, the complete section and unit plans, all pieces, the relevant frame and scope lines, course defaults, engine and lesson rules, and the relevant planning, error, materials, handback, source and item records.
- Both `dayshape.py report` commands returned zero deviations. `frame.py check health-grades-k-to-2` returned zero failures.
- The normal filtered lesson check stopped because the sandbox had no usable temporary directory. The no-browser rerun reported zero failures for all 13 pieces and five days. Printed fit was not checked.
- Verified the indicators and outcome references against [NHES 2024](https://shapeamerica.org/standards/health/new-he-standards/), [HECAT Personal Health and Wellness](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf) and [HECAT Food and Nutrition](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf).
- Verified the prevention facts against [CDC school guidance](https://www.cdc.gov/children-and-school-preparedness/php/interventions/everyday-actions-for-schools.html), [family guidance](https://www.cdc.gov/children-and-school-preparedness/infection-prevention/docs/K12-Infection-Prevention-Parent-Fact-Sheet_508.pdf), [staying home](https://www.cdc.gov/children-and-school-preparedness/infection-prevention/when-sick.html), [vaccination](https://www.cdc.gov/vaccines-children/reasons/index.html), [coughing and sneezing](https://www.cdc.gov/hygiene/about/coughing-and-sneezing.html), [handwashing](https://www.cdc.gov/clean-hands/about/index.html) and [AAP vaccination guidance](https://www.healthychildren.org/English/safety-prevention/immunizations/Pages/Recommended-Immunization-Schedules.aspx).
- Verified the remaining health facts against [CDC sleep guidance](https://www.cdc.gov/sleep/about/index.html), [well-child visits](https://medlineplus.gov/ency/article/001928.htm), [CDC dental visits](https://www.cdc.gov/nchs/hus/topics/dental-visits.htm) and [dental exams](https://medlineplus.gov/lab-tests/dental-exam/).
- Both family invitation paragraphs match the unit wording. Inspected the SVG content for factual contradictions. No rendered-art judgment made.
- Expected misconceptions remain anticipated from memory, as labeled by the writers. Timing is a desk calculation, untested in a classroom. No health-content verdict rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:12.1": {"courses/health-grades-k-to-2/u12-1/boxes.md": "4816080007106cab", "courses/health-grades-k-to-2/u12-1/checkscript61.md": "9eb549ed8a279d28", "courses/health-grades-k-to-2/u12-1/family.md": "3fb21e594857c9de", "courses/health-grades-k-to-2/u12-1/foods.md": "01d049ad17235cf9", "courses/health-grades-k-to-2/u12-1/game.md": "d8090431532fd554", "courses/health-grades-k-to-2/u12-1/kite.md": "6bf49f92c87d6273", "courses/health-grades-k-to-2/u12-1/opener.md": "994bb3122835d74b", "courses/health-grades-k-to-2/u12-1/pick.md": "ca0435b7c2061855", "courses/health-grades-k-to-2/u12-1/record.md": "d2dcf1f385bed477", "courses/health-grades-k-to-2/u12-1/roles.md": "419c7b6db30ac3d0", "courses/health-grades-k-to-2/u12-1/route.md": "d53ed63c600fb874", "courses/health-grades-k-to-2/u12-1/slips.md": "0a65bcb8be7f41de", "courses/health-grades-k-to-2/u12-1/time.md": "2a80b6a1bc6eef3e", "docs/courses/health-grades-k-to-2/u12-1.md": "29625f307c592850"}} -->
