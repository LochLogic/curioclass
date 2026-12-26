STATUS: PASS  
Line: section health-grades-k-to-2 12.1

I read the complete section plan, all 13 non-day pieces, the unit plan, the applicable course rules and the supporting data. The section carries the required learning, provides independent assessment evidence and preserves the decision-card withdrawal on the shorter calendars. The assessment script protects the independent snack choice more effectively than the conflicting wording in the unit plan. That discrepancy needs attention above this layer. I found no blocking fault originating in the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-1.md:48,114 | SOFT | content | The reservation for item 5 says there is no audience-benefit question in practice. The shortened calendar explicitly asks how staying home helps the other players. The recording and distant audience still make the assessment a fresh situation. | Narrow the reservation to “Reserve the recording, singers and the question about protecting people who can still hear the performer.” Keep the shorter-calendar question required by s12.md:41. |
| u12-1.md:167,184 | SOFT | timing | Both two-part exits allocate every second without explicitly placing the second spoken cue. Teo uses 30 + 60 + 180 + 30 + 30 + 30 = 360 seconds. Uma uses 15 + 45 + 45 + 15 = 120 seconds. Both can run with a brief cue inside the second response interval. | State that the second response interval starts with the spoken question. For Teo use 5 seconds to ask and 175 to respond. For Uma use 5 seconds to ask and 40 to respond. Carry this clarification into both day pages. |
| record.md:12-47 | SOFT | other | The detailed record requires five copies for 30 students. The one-page class overview specified in LESSON-DAY.md:244-246 is absent. The existing record does permit complete individual recording. | Supply a one-page quick record with 30 coded rows, the four daily exits, separate pick and benefit columns where applicable, the check, retry and next group. Retain the detailed record for component evidence. |
| u12-1.md:213 | SOFT | other | The outstanding-work list still calls for the original panels, cards, slips, record and note that are already present in this section. | Replace that list with the remaining work, including the dated health expert read and any outstanding accessibility or print verification. |

Counts: 0 FIRM, 4 SOFT.

Data fixes for the lead: none.

For the layer above:

- **s12.md:51, item 1.** Move Amira's color suggestion after the independent pick. The current unit script supplies a valid answer to the pick before asking for it. Use the order in `items.csv:611-612` and `key-checkscript61.md:17-25`. Show both foods, ask “What snack would you offer?”, secure the pick, read the color suggestion, then ask “How could it help Amira dance?” Restoring the unit's current order below would introduce an answer giveaway.
- **s12.md:55, item 5.** Add the recorded song and use “How could staying home help the other singers?” This reconciles the unit's complete assessment with `items.csv:616`, `ledger.csv:783` and the reserved scene in the section. Preserve the reduced-exposure criterion.
- **s12.md:93.** Reconcile the generic teaching-day allocation with the detailed engine schedule. The unit specifies 5 + 7 + 10 + 5 + 3 minutes. Days 58 and 60 have six opening instructional minutes in `days.csv:59,61`, and the section preserves five independent minutes alongside eight partner minutes. State the two ordinary schedules explicitly, 5 + 5 + 2 + 8 + 5 + 5 and 5 + 4 + 2 + 8 + 5 + 6, with the existing folded-calendar exceptions.

For the layers below: Day 60 needs the first-teaching scoring correction described in the days report. Both days should carry the second-cue timing clarification above.

Checked / not checked:

- Read `lessons.txt` first, then the complete named section and pieces, unit plan, defaults, relevant frame and scope lines, engine and lesson rules, and applicable CSV rows. Checked the returning face strip and earlier teaching references.
- Both verbose `dayshape.py` reports returned zero off-engine findings. `frame.py check health-grades-k-to-2` returned zero failures.
- `lesson.py check` stopped because the sandbox supplied no writable temporary directory for printing. The no-print retry had not completed at reporting time. Direct read-only section-piece and new-gate checks returned no failures.
- Checked the full and folded calendars. Days 57 and 59 total 30 minutes with 5 + 5 + 2 + 8 + 5 + 5. Days 58 and 60 total 30 with 5 + 4 + 2 + 8 + 5 + 6. The two folded teaching schedules retain 20 classroom minutes plus eight minutes of rehearsal in the weekly routine. The five-minute care substitution on day 57 takes 120 + 90 + 30 + 60 = 300 seconds.
- Traced the daily evidence to `u12-1.md:105-110` for the puppet and benefit, `128-133` for the drummer's action and protection, `146-150` for Lee's preventive visit, and `162-167` for Teo's choice and benefit. The reserved stories and pictures do not supply their answers.
- Verified the indicator references against [NHES 2024](https://shapeamerica.org/standards/health/new-he-standards/) and the outcome and knowledge references against [HECAT Personal Health and Wellness](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf) and [HECAT Food and Nutrition](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf).
- Checked the germ and prevention claims against CDC guidance on [school infection prevention](https://www.cdc.gov/children-and-school-preparedness/php/interventions/everyday-actions-for-schools.html), [family infection prevention](https://www.cdc.gov/children-and-school-preparedness/infection-prevention/docs/K12-Infection-Prevention-Parent-Fact-Sheet_508.pdf), [vaccination](https://www.cdc.gov/vaccines-children/reasons/index.html), [coughing and sneezing](https://www.cdc.gov/hygiene/about/coughing-and-sneezing.html) and [handwashing](https://www.cdc.gov/clean-hands/about/index.html).
- Checked [sleep and attention](https://www.cdc.gov/sleep/about/index.html), [well-child visits](https://medlineplus.gov/ency/article/001928.htm), [routine dental visits](https://www.cdc.gov/nchs/hus/topics/dental-visits.htm) and [dental examinations](https://medlineplus.gov/lab-tests/dental-exam/). The care-seeking examples also match `data/progressions/health.csv:43`.
- Checked picture content against the descriptions, bilingual note, privacy, adult involvement, paper supplies and removal of assessment cues. No rendered-art quality judgment or classroom trial. The anticipated errors remain identified as from memory. Timing estimates remain untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:12.1": {"courses/health-grades-k-to-2/u12-1/boxes.md": "4816080007106cab", "courses/health-grades-k-to-2/u12-1/family.md": "3fb21e594857c9de", "courses/health-grades-k-to-2/u12-1/foods.md": "01d049ad17235cf9", "courses/health-grades-k-to-2/u12-1/game.md": "d8090431532fd554", "courses/health-grades-k-to-2/u12-1/key-checkscript61.md": "0ee8bcc68b9f3ee6", "courses/health-grades-k-to-2/u12-1/kite.md": "6bf49f92c87d6273", "courses/health-grades-k-to-2/u12-1/opener.md": "0b92ac77ed3e7290", "courses/health-grades-k-to-2/u12-1/pick.md": "f9b14f14a6b0ba75", "courses/health-grades-k-to-2/u12-1/record.md": "b997a6f0c39d4607", "courses/health-grades-k-to-2/u12-1/roles.md": "419c7b6db30ac3d0", "courses/health-grades-k-to-2/u12-1/route.md": "d53ed63c600fb874", "courses/health-grades-k-to-2/u12-1/slips.md": "0a65bcb8be7f41de", "courses/health-grades-k-to-2/u12-1/time.md": "2a80b6a1bc6eef3e", "docs/courses/health-grades-k-to-2/u12-1.md": "6d7ff103889ab741"}} -->
