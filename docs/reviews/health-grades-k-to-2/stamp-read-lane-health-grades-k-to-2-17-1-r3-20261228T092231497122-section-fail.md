STATUS: FAIL
Line: section health-grades-k-to-2 17.1

I read the complete section plan, all 16 non-day pieces, the unit plan, the relevant course rules and ledger rows, and both receiving day pages. The section preserves the privacy choice, the independent assessment, the separate action and reason evidence, and the alternative for children whose families leave out the unit. One timing fault prevents a pass. The three rehearsal rounds on day 82 cannot meet the current kit's minimum turn length under the published allocation. Two smaller inconsistencies concern the growth rehearsal and the status of earlier lessons.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u17-1.md:66,102` | FIRM | timing | `docs/pipeline/kit/voice.txt:9` requires at least 45 seconds per child per turn. The plan gives 40. With 15 simultaneous pairs, three rounds require 3 × 2 × 45 = 270 seconds. The opening model, introduction and two transitions require 60 + 30 + 15 + 15 = 120 seconds. Total 390 seconds against 360 available. The shorter schedule retains the same six-minute Response. `opener.md:30`, `retry.md:8` and `d082.md:63` repeat the short turns. | Reduce the leading-gap model to 30 seconds. Retain the 30-second introduction, three rounds of two 45-second turns and both 15-second transitions. Total 30 + 30 + 270 + 30 = 360 seconds. Change all four files together. Preserve both explanation rehearsals, the adult's renewed request and the growth correction. |
| `retry.md:29`, `u17-1.md:50,102` | SOFT | content | The retry script starts the markers at different times and then moves one again. The day starts them together and moves one earlier. A child following the script can move the markers back into agreement without demonstrating the intended correction. | Start both markers at the middle tick. Move one to the earlier tick, leave the other still and correct the claim. Use that sequence in the script, section plan and error D guidance. |
| `u17-1.md:117` | SOFT | ladder | The statement that links to 11.1, 13.1, 14.1 and 15.1 are planned only is stale. The relevant lessons and routines are written, including `d054.md:45`, `d062.md:38`, `d071.md:42-50` and `d077.md:67`. The section supplies its own explanations, so the stale label creates no teaching gap. | Identify these as written earlier lessons. Keep the instruction to supply each idea here, particularly when optional earlier lessons were omitted. Refresh matching ledger notes through the ledger script after confirming their targets. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `errors.csv:165`, stretch `17`, letter `D`, `if_many` should read “Switch explicitly to growth. Start both markers at the middle tick. Move one marker to the earlier tick. Explain that one friend can lose a baby tooth first even when both are the same age.”
- Refresh the stale `planned only` qualifications in the section's `ledger.csv` review notes where the cited target is now written. In particular, check rows 1069, 1086-1094 and 1098 against their named earlier entries. Preserve the actual review relationships.
- No change to `days.csv`, assessment items, item IDs or scoring requirements is needed for the timing fix.

For the layer above:

- `s17.md:17` allocates all 30 minutes as 2 + 3 + 5 + 6 + 7 + 5 + 2. It gives no separate independent practice period. The current `people-skill` engine requires five minutes alone. Reconcile the unit allocation with `days.csv:82` by specifying five minutes of retrieval, six of teaching and modeling, eight of paired rehearsal including the three optional minutes, five of independent practice and six for the exit, collection and private rating. Keep advance setup in preparation. The section has preserved the instructional work and supplied the missing independent period.
- `s17.md:69` describes a first-gap tally across the assessment at ten seconds per child. The current day row and section instead use 30 × 10 seconds for the first two responses, 30 × 20 additional seconds for the remaining four and 30 × 5 seconds for concealed feedback cues. State those additional 12½ teacher minutes and the separate clarification window in field 7. The scheduled lesson still contains 30 student minutes.
- Add error E to `s17.md` field 6 at the next unit read, as `u17-1.md:53` requests and `docs/pipeline/briefs/section-write.md:96-101` permits. Use `errors.csv:166`. Preserve independent action credit and distinguish an unrelated explanation from an unclear mark.
- Clarify the picture restriction in `s17.md:77`. Field 8 explicitly requires the unit 14 boundary card and face cards, while the same field restricts all pictures to empty settings or objects. The existing boundary card includes hand symbols and an adult figure (`u14-1/boundary.md:13`). Specify whether previously taught communication symbols are allowed alongside the prohibition on body illustrations. The assessment settings themselves comply.

For the layers below:

- Carry the corrected day 82 turn lengths and shorter model into `d082.md:63`. This is the section timing finding above, counted once.
- See the days report for the day-specific observations.

Checked / not checked:

- Read the kit lessons first, the applicable engine and lesson rules, the section-plan rules, both specified repository read rules, course defaults, applicable frame and scope lines, and the complete unit and section plans.
- Read all pieces, including the SVG source, the English and Spanish notices, the private record, rehearsal scripts, blank response sheet and growth strip. Checked the reused boundary, help, face and leave-out materials.
- Both `dayshape.py report` commands returned zero off-engine days or plans.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `frame.py check health-grades-k-to-2` returned zero failures. The scoped `lesson_course.py health-grades-k-to-2 81 82` run with Chrome disabled returned zero failures across both days and their pieces. Printed dimensions remain unverified.
- Verified the standards and developmental content against [National Health Education Standards](https://shapeamerica.org/standards/health/new-he-standards/), [HECAT Sexual Health module](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_sh.pdf), [MedlinePlus Child Development](https://medlineplus.gov/childdevelopment.html), [Eruption Charts](https://www.mouthhealthy.org/all-topics-a-z/eruption-charts) and [NASA Characteristics of Life](https://science.nasa.gov/astrobiology/learning-resources/alp/characteristics-of-life/). The two NHES indicators are practice only, as the plan states.
- Checked privacy and disclosure guidance against [American Academy of Pediatrics body-boundary guidance](https://www.healthychildren.org/English/ages-stages/preschool/Pages/Sexual-Behaviors-Young-Children.aspx), [Childhelp Responding to a Disclosure](https://childhelp.org/wp-content/uploads/2026/11/Responding-to-a-Disclosure.pdf), [Childhelp National Child Abuse Hotline](https://childhelphotline.org/) and [988 Lifeline](https://988lifeline.org/). The distinction between guidance and reporting is supported. Local procedures and supervision availability remain school-specific.
- The plan identifies error predictions, including E, as from memory. I treated them as instructional predictions. No external factual conclusion in this report rests on memory. Classroom pacing was checked arithmetically, without a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:17.1": {"courses/health-grades-k-to-2/u17-1/books.md": "5f2c370c55b91a95", "courses/health-grades-k-to-2/u17-1/doors.md": "a6e07c65f11dbd4b", "courses/health-grades-k-to-2/u17-1/drawer.md": "b7e6a7c17439d141", "courses/health-grades-k-to-2/u17-1/family.md": "7a3f1f6877dc104a", "courses/health-grades-k-to-2/u17-1/growth.md": "359e93e4fe737b65", "courses/health-grades-k-to-2/u17-1/home.md": "a91cd147ae03ab39", "courses/health-grades-k-to-2/u17-1/kite.md": "a7f81ee8d5220eee", "courses/health-grades-k-to-2/u17-1/lines.md": "1e3c4fc8b777174e", "courses/health-grades-k-to-2/u17-1/opener.md": "6961192db82db7ed", "courses/health-grades-k-to-2/u17-1/play.md": "fe39c33c7cb95ba6", "courses/health-grades-k-to-2/u17-1/pool.md": "cc5cd8d5e7f74c5e", "courses/health-grades-k-to-2/u17-1/record.md": "b39f5c635e41ff18", "courses/health-grades-k-to-2/u17-1/retry.md": "9a208cc583286a39", "courses/health-grades-k-to-2/u17-1/route.md": "a9852accf09e402c", "courses/health-grades-k-to-2/u17-1/spaces.md": "2f77d22e32d2fdf3", "courses/health-grades-k-to-2/u17-1/table.md": "bfd88e89adecfa93", "docs/courses/health-grades-k-to-2/u17-1.md": "5f9090d7f03752fd"}} -->
