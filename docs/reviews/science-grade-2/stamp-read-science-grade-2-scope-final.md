STATUS: PASS
Line: ss science-grade-2 (trusted final read)

I read docs/courses/science-grade-2/scope-and-sequence.md and data/plans/science-grade-2/days.csv in full, cold. I judged them against frame.md, the course's rows in frames.csv and course-list.csv, the twelve grade 2 rows of data/progressions/science.csv, DEFAULTS.md, the science lens and rubric, and the PE list. To confirm two findings I also opened the grade 1 days.csv, the grade 2 math, ELA and social studies days.csv, and courses/science-grade-2/safety.md. The structure holds against the frame: unit count, order, names, day spans, check and respond days, school days, weeks, minutes, the pin, owned rows and PE codes all agree. Five FIRMs were in the scope's prose, and I fixed them there. One FIRM is still open. The day 42 row in days.csv puts heating in the classroom (an adult warm-water bath or hot plate, with observers behind a boundary). The frame and the s2-heat-cool-change row say an adult heats and freezes outside the classroom before class and only cool, sealed samples or pictures come in. Fixing that row is a one-row edit, but any edit to a days.csv row adds a "day N changed upstream" line, so the gate stops showing 0 new failing lines. I tried it and reverted it. The read stays FAIL until the lead applies that edit and accepts the line it adds (day 42 needs a re-read anyway).

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 42 (goal is fine; supplies, safety) | FIRM | unsafe / contradicts frame and progression | The safety cell says "adult-only warm-water bath or hot plate kept out of reach ... observers stay behind boundary". The supplies list an adult warm-water bath and adult eye protection. The frame (Safety bullet and unit 4 notes) and the s2-heat-cool-change row instead say an adult heats and freezes outside the classroom before class and only cool, sealed samples or pictures come in. Fixed after the owner's restamp call (2026-12-06) with the text at right | supplies → `sealed water and ice cups; cool double-sealed chocolate bag; tray; dated melting, hardening and freezing photographs (no-kit)`. safety → `heating and freezing: an adult heats and freezes samples outside the classroom before class, and only cool sealed samples or pictures come into class, with no flame, hot plate or hot water near students; food allergies: checked with sealed display or photo alternative; food samples: double-sealed, kept cold, discarded unopened that day and nothing eaten; spills: wiped at once`. Keep the goal as it is: changing it breaks the shows mapping. Edit with the csv module, LF line endings, minimal quoting |
| scope-and-sequence.md:31, :38, :97 | FIRM | unsafe / contradicts frame and progression | The scope listed "an adult warm-water bath" as classroom equipment, used "adult bath" in unit 4, and said "eye protection at the bath, observers behind a boundary", which means heating with children in the room | Fixed. Removed the bath from line 31 and the unit 4 row on line 38. Line 97 now reads "An adult heats and freezes samples outside the classroom before class; only cool, sealed samples or pictures come into class, with no flame." I also added the frame's model-piece control to that line (large intact pieces, counted out and back, impact eye protection during trials) |
| scope-and-sequence.md:83 | FIRM | contradicts frame / unsupported claim | "After the hook, day 10 evidence guides a brief severe-weather content reteach." Day 10 is the unit 1 response and holds no severe-weather evidence. The frame says the repair is guided by the day 11 retrieval | Fixed: "After the hook, the day 11 retrieval guides a brief severe-weather content repair." |
| scope-and-sequence.md:172 | FIRM | wrong quantity | "Nine remaining listed folds ... each fold saves one 35-minute meeting, 350 minutes in total (400 at 40-minute meetings)". 9 × 35 = 315 and 9 × 40 = 360 | Fixed: "315 minutes in total (360 at 40-minute meetings)" |
| scope-and-sequence.md:52 to 59 | FIRM | wrong fact | The grade 1 teach and assess days do not match grade 1's days.csv. For example, s1-signal-device is assessed on 54 and 67, not "53 to 54". s1-see-with-light "assessed 42/46" is wrong because day 42 is a teaching day. s1-parts-mimic is taught from day 10. Later uses on 37, 47, 61, 65 and 68 and the course checks were left out | Fixed: each row now gives grade 1's actual taught and assessed days. The treatment decisions do not change (all last used in grade 1, so retrieval) |
| scope-and-sequence.md:61 | FIRM | wrong fact | "days 56 to 60 teach s1-parent-offspring". Grade 1 teaches it on 56 to 59 and 61 and assesses it on 60 | Fixed: "days 56 to 61 teach and assess s1-parent-offspring" |
| days.csv days 40, 41, 45, 46 | SOFT | safety, under-stated | The frame's unit 4 model-piece rule (impact eye protection, count pieces out and back) is not named, and days 41, 45 and 46 read "none". DEFAULTS has the course safety page carry year rules, so this is not a contradiction in the scope. But safety.md's eye-protection list leaves out 40, 41, 45 and 46 | For the layers below (safety.md and the day pages). I prepared a days.csv cell text but did not apply it, because of the gate |
| days.csv day 2 supplies | SOFT | safety, wording | "pebbles". The frame and progression say large smooth counted pieces | `large smooth counted stones` when the row is next edited |
| days.csv days 21, 49 to 55, 60 to 65, 66, 70 | SOFT | safety, under-stated | Day cells leave out frame controls: a guarded fan; splash goggles for plant work; the gloved-adult mold procedure; impact eye protection in unit 6; two adults outdoors. All of these are carried by courses/science-grade-2/safety.md as DEFAULTS intends, except unit 6 days 64 and 65 | none here; see below |
| days.csv days 11, 66 `skills` | SOFT | id use | The kindergarten rows sk-forecast-severe and sk-needs-places sit in `skills` on retrieval days, and `retrieves` is empty throughout. This matches other science courses; the notes say "Retrieval" | Could move them to `retrieves` later |
| days.csv days 23, 24 | SOFT | kind | Assessment days with kind Application (assess observe). Valid kinds; the scope names them assessed days | none |

Counts: 6 FIRM, 5 SOFT.

For the layer above: none.

For the layers below:
- Day 42 page and safety.md: once the days.csv row is fixed, confirm no warm-water tub or heating is in the room while children are present. The frame wants only cool, sealed samples or pictures.
- safety.md: add days 39 to 41, 45 and 46 (unit 4 model pieces) and days 64 and 65 (unit 6 models) to the eye-protection list.
- Days 63 and 64 items: "every child models the jay's seed job". A jay carries and caches acorns; it does not hook seeds. The day 63 note's "attachment" wording must not lead the jay item to model hooking.
- Day 27 has no `opens` or `opens_min` (the hook), unlike other unit openers. Check the day page.

Checked:
- 76 days numbered 1 to 76 with no gaps. Units 10+16+12+9+9+6+8 = 70, plus 57, 58, 59, 74, 75, 76 = 76, matching frame and frames.csv. Stretch and unit values match the scope table. All kinds are valid and every tools cell is empty.
- School days increase with no repeats. Weeks = ceil(sd/5): no week has more than 3 meetings; weeks 21 and 22 are empty. Every unit's first and last school day and week match the scope table. Day 76 is on school day 140, week 28. The pin 58:98 matches.
- Minutes: every check_min sums to 35, except day 45 at 38 and day 46 at 40, both inside 35 to 40. Shorter-path budgets each sum to 25.
- Check placement: 76 − 50 = 26 meetings for 24 slots (weeks 21 to 28) and 76 − 59 = 17. ELA's day 76 to math's day 90 is 14 school days. Mid-year checks avoid social studies week 14, ELA weeks 15 to 16 and math weeks 18 to 19; year-end avoids weeks 29, 31 and 32.
- Plant setup on school day 81 and final observation on 91: 10 school days, two weekends. 18 seedlings = 6 groups × 3 conditions. Surveys on school days 124 and 129.
- Materials: $3+4+4+0+2+4+0 = $17 reusable and $1+6+10+5+8+2+1 = $33 consumable, $50 in all. Unit totals 4, 10, 14, 5, 10, 6, 1 match the frame.
- All 12 grade 2 progression rows are taught before they are assessed. All 12 PE codes are in ngss-pes.txt, with no `~` codes. No other grade's row is claimed as owned. The `assumes` retrievals are placed on the days the scope names (6, 11, 16, 27, 39, 48, 60, 66).
- Leans: math units 1 and 3 (days 1 to 19, 39 to 57), ELA units 3 and 4 (78 to 118, 119 to 157), ELA's fossil unit opening on day 33, and social studies unit 2 opening on school day 26 all match those courses' days.csv. Every science day and school-day pair named in the leans table matches.
- Facts: etiolated seedlings are tall and pale; bees visit flowers for nectar or pollen as food; burrs hitch on fur; cooked egg, toast and thawed soft fruit are lasting changes while water and wax return.
- `sequence.py check science-grade-2`: 0 failures before and after. `frame.py check`: science-grade-2 has 0 failures (7 units, 76 days).

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md lines 31, 38 and 97: in-class heating removed; adult heating and freezing happens outside the classroom before class, and only cool, sealed samples or pictures come in (plus the model-piece control).
2. scope-and-sequence.md line 83: "day 10 evidence" changed to "the day 11 retrieval".
3. scope-and-sequence.md line 172: 350 (400) changed to 315 (360) minutes.
4. scope-and-sequence.md lines 52 to 59: grade 1 taught and assessed days corrected.
5. scope-and-sequence.md line 61: "days 56 to 60 teach" changed to "days 56 to 61 teach and assess".
6. days.csv day 42: NOT fixed. Changing any days.csv row adds a "day N changed upstream" gate line (tried, gate exit 1, reverted). The exact cell text is in the table.
7. days.csv day 42: supplies and safety now match the frame (cell text as in the table, applied after the owner's restamp call, Lemay 2026-12-06). Ripple: day 42 was the only changed-upstream day; its page set a warm tub in the room before class, so it was FIXED (heating moved outside the classroom, double-sealed chocolate kept cold and discarded unopened) and restamped, and it waits for its own day re-read (docs/reviews/science-grade-2/scope-final-ripple-2026-12-06.md).

SOFT fixes applied: the model-piece control added on line 97. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (exit 0). Result after fixes: PASS. The day 42 row is fixed; day 42's page was fixed to match and waits for its own day re-read. Gate after: 0 failing findings, exit 0.

Ripple (2026-12-06, owner's call): days flagged as changed upstream by these fixes were checked against their new rows; see docs/reviews/science-grade-2/scope-final-ripple-2026-12-06.md.

<!-- read-hashes {"ss:science-grade-2": {"docs/courses/science-grade-2/scope-and-sequence.md": "a348dcf7d1cd74e8", "data/plans/science-grade-2/days.csv": "a4913d969a4ea73a"}} -->
