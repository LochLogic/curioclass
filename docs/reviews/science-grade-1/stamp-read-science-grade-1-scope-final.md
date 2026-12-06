STATUS: PASS
Line: ss science-grade-1 (trusted final read)

Read cold and in full: docs/courses/science-grade-1/scope-and-sequence.md and data/plans/science-grade-1/days.csv (68 rows), against the frame (docs/courses/science-grade-1/frame.md), the course's frames.csv and course-list.csv rows, the nine grade 1 rows of data/progressions/science.csv, the science rubric and lens, DEFAULTS.md, ngss-pes.txt and the AGENTS.md read rules. The scope holds the frame's eight units in order with the right names and day counts (8, 12, 6, 7, 10, 8, 6, 5 = 62), the split unit 8 (day 9 counted once), both course checks and respond days, 68 days in 29 weeks at three slots in ten weeks and two in nineteen, and every owned row taught before it is assessed and checked again at course level. The read found four FIRM faults: three days.csv safety or setup cells that contradicted the frame and progression controls, and one materials contradiction between the scope and days.csv on the day 36 check. All four are fixed in the scope's home. What remains is SOFT, so the verdict is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 4 (safety) | FIRM | safety vs frame/progression | Daytime moon look: "teacher selects a moon view away from it". The frame and s1-sky-patterns require a spot where a building screens the sun. A view merely away from the sun is a weaker control than the one the frame sets. | "...and an adult chooses a moon-viewing spot where a building screens the sun" (applied) |
| days.csv day 33 (safety, supplies) | FIRM | safety vs progression | "eye protection within one arm's length" contradicts s1-sound-vibrates (everyone in the room wears impact-rated glasses or goggles from setup through clean-up for band or ruler work). Day 33 has a ruler flick, and eye protection was not listed in its supplies. | Safety: "eye protection: everyone in the room wears impact-rated glasses or goggles from setup through cleanup"; supplies add "eye protection" (applied) |
| days.csv day 36 (supplies) | FIRM | contradiction with frame, progression, scope and own note | "paper plate with paper confetti on a speaker" puts the target in contact with the speaker. The frame check table, s1-sound-vibrates, scope L156 and the row's own note all set the paper target on a separate support beside the speaker, with no contact. | "...on a separate support beside the speaker" (applied) |
| scope-and-sequence.md:13 and :156 | FIRM | scope vs scope, days.csv and frame | L13: day 36 selects comparisons "from an ear-cone motion sequence". But L156 says the ear cone is a listening aid, not a sound source. L156 records "what the strip does", while days.csv day 36 and the frame use a paper target (confetti plate). | L13: "from a speaker-and-paper-target motion sequence"; L156: "record what the paper target does" (applied) |
| days.csv days 28, 29, 31 (safety) | SOFT | safety omission | The frame and progression require intact nonlatex bands. The rows say only "held away from faces", with a damage check. This is an omission, not a contradiction: the year safety page and the day files carry room rules (DEFAULTS). | Add "intact nonlatex" when these rows are next edited |
| days.csv days 51, 52, 54, 55, 67 (safety); scope :94 | SOFT | safety omission | The frame's cup-telephone controls are absent: both partners say ready, cup lightly on the outer ear, nobody tugs while a cup is at an ear, cups lowered before moving. | Carry them in the day files or safety page, or add them to the rows when next edited |
| days.csv days 30, 32 (safety) | SOFT | safety omission | The speaker cord taped out of walkways is not named. It was added on days 33 and 36 because those rows were already being edited. | Add when next edited |
| days.csv unit 5 flashlight rows | SOFT | safety precision | AA or AAA lights only (no button cells) is not named. "teacher secures" the compartment is named. | Add when next edited |
| days.csv day 11 (safety) | SOFT | safety precision | The frame's "thornless" is not named for the class plant. | Add when next edited |
| scope-and-sequence.md:19-30 | SOFT | evidence precision | The kindergarten evidence days are partial against science-kindergarten days.csv. For example, sk-weather-watch is also used on K days 29 to 31, 63 and 64; sk-push-pull on 9 and 29 to 31; sk-forecast-severe on 19 and 29 to 31. Every row is still last used in K, so each treatment (retrieve) is unchanged. | Refresh the day lists when the table is next touched |
| scope-and-sequence.md:64 | SOFT | sourcing | "no open-licensed photograph documents that relationship" is an unchecked universal claim. Invented plant masters stand in until Curio Class's own dated record exists. The frame's target (dated photographs documenting the parent-young relationship) is kept as the replacement. | Soften to "none was found"; keep the media-stage swap |
| scope-and-sequence.md:52, days.csv day 12 | SOFT | frame detail | The frame's pressed leaves include two or three other trees of the same kind. The scope presses the big tree and its seedlings, and day 25 shows the same kind through pictures. | Unit plan may add same-kind leaves |
| scope-and-sequence.md:104-112, days.csv day 63 | SOFT | frame detail | The near-equator branch (local strips alike, then a labeled second place) is not described for the spring days. It appears only at day 67. | One clause in the unit 8 paragraph when next edited |
| scope-and-sequence.md:74 | SOFT | wording | "Candidate kept in full", but a box drum replaces the frame's string instrument or phone speaker as the second source. | Say "kept, with a box drum as the second source" |

Counts: 4 FIRM, 10 SOFT.

For the layer above: none.

For the layers below:
- Days 4 and 36: the day files already carry the corrected controls (d004: a moon look with the sun behind a building; d036: confetti on the plate away from the speaker, cord taped down). Only their days.csv rows changed, so each needs a look and a re-stamp (day_version.py) to clear the gate's "changed upstream" lines.
- Day 21: check_min totals 35 minutes (it adds "Read feedback and revise 5"). The scope's and frame's day 21 budget is 30 (2 + 18 + 10). Days 26, 35 and 36 total 35 and day 60 totals 34, against the scope's 30-minute observation budget. These fit the 35-minute ceiling but not a 30-minute meeting.
- Day 22: confirm that children handle paper tracings or printed blades, not the real pressed leaves (s1-like-parents: the adult holds real leaves).
- Day 24: scope L64 says it adds one real, credited animal photograph. The supplies cell says only "pictures".
- Day 6: the goal says another school's dated records, while `opens` says invented records. Confirm this is labeled as the no-kit fallback.
- The cup-at-ear controls, nonlatex bands and AA/AAA-only rule belong on the year safety page (courses/science-grade-1/safety.md, not yet present) and in the day Safety sections.

Checked:
- Units 8, 62 unit days plus 4 check and 2 respond days = 68 (frames.csv 8, 68, 30 to 35 minutes, 3 a week, 29 weeks). Unit spans and school days match the frame, including day 9 on school day 19 and days 62 to 65 on school days 133 to 139.
- Weeks: school days in 5-day weeks give 3 meetings in weeks 3, 4, 6, 9, 12, 15, 18, 21, 24 and 29 and 2 in the other 19 (30 + 38 = 68). Checks fall on days 35 and 36 (school days 73 and 75, week 15), respond 37 (week 16), checks 66 and 67 (141 and 143, week 29), respond 68 (145).
- Days are numbered 1 to 68 with no gaps, and school_day rises. Stretch and unit values match the units. Kinds are valid. Every check day follows the days that teach its parts.
- All nine owned rows are placed and checked. Nothing another grade owns is claimed. All ten assumed K rows are retrieved at unit openers (union of `assumes` = 10). All ten PE codes exist in ngss-pes.txt, none with "~".
- Cross-subject school days (1, 10, 16, 22, 28, 40, 45, 50, 56, 62) match the frame. Stagger: social studies weeks 14 and 31, math 19 and 30, ELA 16 and 32 (their days.csv).
- Budgets: 3 + 18 + 6 + 3 = 30; day 20 3 + 24 + 3; day 21 2 + 18 + 10; day 66 3 + 4 + 12 + 8 + 3; 25-minute paths sum to 25. Shorter path 68 - 9 = 59; 2,040 - 270 = 1,770; 1,700 - 225 = 1,475. The nine fold days are the nine Fluency days.
- Money: 2 + 10 + 1 + 8 + 8 + 8 + 1 + 2 = 40, the frame's $40. Candidates: 3 cells kept, 5 dropped.
- 1-ESS1-2 is relative daylight only, with no hour counting. 1-PS4-3 covers all four material kinds with the frame's three groups. Neither the scope nor days.csv names a product or company. sequence.py check: 0 failures. frame.py check: science-grade-1 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv day 4 safety: the moon view uses a spot where a building screens the sun.
2. days.csv day 33 safety and supplies: everyone in the room wears impact-rated eye protection from setup through cleanup; eye protection added to supplies.
3. days.csv day 36 supplies: the confetti plate sits on a separate support beside the speaker.
4. scope-and-sequence.md L13 and L156: the day 36 sound target is a speaker-and-paper target, not an ear cone and not "the strip".

SOFT fixes applied: speaker "cord taped out of walkways" on days 33 and 36 (rows already being edited). Other SOFTs accepted. sequence.py check: 0 failures. Gate: 2 new failing lines, both index-reports "day N changed upstream ... re-read the day against it" for days 4 and 36. Any edit to a signed-off day's row raises this flag, so these FIRM fixes could not avoid it. The day files already match the corrected rows; a look and a re-stamp clears both. Result after fixes: PASS, gate pending those two day re-stamps.

Final message to the lead: STATUS: PASS. 4 FIRM (all fixed), 10 SOFT. Files changed: docs/courses/science-grade-1/scope-and-sequence.md (L13, L156) and data/plans/science-grade-1/days.csv (days 4, 33, 36; csv module, other rows untouched). sequence.py: 0 failures. Gate: 2 new failing lines, not 0. Both are "changed upstream, re-read the day" flags for days 4 and 36, which any FIRM fix to a signed-off row raises. Their day files already carry the corrected controls, so a look and a day_version re-stamp should clear them.

Ripple (2026-12-06, owner's call): days flagged as changed upstream by these fixes were checked against their new rows; see docs/reviews/science-grade-1/scope-final-ripple-2026-12-06.md.

<!-- read-hashes {"ss:science-grade-1": {"docs/courses/science-grade-1/scope-and-sequence.md": "2fa7236aeec8d26e", "data/plans/science-grade-1/days.csv": "aa565c5a20c5fb9f"}} -->
