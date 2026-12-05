STATUS: PASS
Line: ss science-kindergarten (trusted final read)

I read docs/courses/science-kindergarten/scope-and-sequence.md and all 64 rows of data/plans/science-kindergarten/days.csv against the layers above them: frame.md, the course's rows in frames.csv and course-list.csv, and the 11 grade:K rows of data/progressions/science.csv. I also read DEFAULTS.md, the science rubric and lens, and the NGSS PE list. The structure matches the frame: six units in order, 58 unit days and 6 course-level days (64 in all), every per-unit span, check and respond day, assessment day and minute split, the school_day rule and the three-a-week cap. All 11 owned rows are taught before they are assessed. The read found five FIRM faults: one stale claim about frames.csv and four safety controls from the frame or progression that were missing in days.csv or the scope. All five are fixed in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:9 and the "For the lead" paragraph | FIRM | contradicts layer above | Says `frames.csv` still needs the structure-pass edit, but frames.csv already has per_week 3 and frame.md "For the lead" 1 records that the pass was applied | Line 9 now reads "The frame and `frames.csv` (per_week 3) already carry this frequency."; For the lead now reads "...settled and carried in the shared `frames.csv` row." |
| days.csv days 12, 44 to 46, 48 to 51, 53, 54; scope-and-sequence.md:89 | FIRM | safety | The frame says "Sunlit metal is adult-only" and the sk-sun-warms row says "no child touches metal in the sun". Day 44 has children touch the sunny slide or bench, and day 12 the bench, yet the hot-surface control never excludes sunlit metal | Added "sunlit metal is adult-only" to the hot-surfaces clause in those rows and in the unit 5 safety sentence of the scope |
| days.csv day 44 | FIRM | safety | Supplies and safety name sand, soil and water trays, but the row lists no goggles. The frame (unit 5) and progression say everyone wears splash goggles for sand, soil or water trays and clean-up | Added the Z87.1 goggles to supplies and the standard eye-protection clause to safety |
| days.csv days 55, 59; scope-and-sequence.md:99 | FIRM | safety | The litter pick-up omits the frame and progression controls: dry, adult-cleared items only; anything sharp, wet or sticky and any pet waste stays put and the teacher is told; a second adult bags the waste | Replaced the litter clause with the frame's controls (wet, sticky and pet waste rule added) |
| days.csv days 11, 12 | FIRM | safety | Outdoor weather looks carry the outdoor check but not the lightning shelter-and-return rule that the frame and sk-weather-watch place on every outdoor weather look | Appended: if anyone sees lightning or hears thunder, go inside at once, stay away from windows, wait at least 30 minutes after the last lightning or thunder |
| days.csv day 64 | SOFT | supplies | Supplies list sand, soil and water trays without goggles. by_hand has no tray work, so the trays look like leftovers rather than a hands-on step | For the day layer: drop the trays or add goggles (the day is signed off, so it is not edited here) |
| days.csv day 1 | SOFT | safety detail | The progression's hand-lens control ("never toward the sun", indoors only) is not on the row; the course safety page carries it | none |
| scope-and-sequence.md:136 | SOFT | precision | Says the course uses "three crosscutting concepts", but the frame also names structure and function (unit 5, named only) | none |
| scope-and-sequence.md:140 | SOFT | coverage wording | The mid-year K-PS2-1 station leaves out stopping and collisions, which were observed in unit 1 (more than ten days earlier). The PE's core strength/direction comparison is still sampled | none |

Counts: 5 FIRM, 4 SOFT.

For the layer above: none.
For the layers below:
- Day 64: supplies name sand, soil and water trays without goggles; drop the trays or add goggles in the day's own pass.
- Standards table: day 52 is listed under K-PS3-2 and day 41 under K-ESS3-1, but those rows' codes carry only K-PS3-1 and K-LS1-1. These are trace cells only.

Checked:
- school_day = ceiling(d x 145 / 64) for all 64 rows. No week has more than 3 meetings. Week = (school_day - 1) // 5 + 1. Unit spans: 3-21 (weeks 1-5), 23-44 (5-9), 46-64 (10-13), 73-98 (15-20), 100-123 (20-25), 125-139 (25-28). Checks: 66/68 (week 14), respond 71 (week 15); 141/143/145 (week 29).
- Unit days 9+10+9+12+11+7 = 58, plus 6 course-level days = 64. Matches frames.csv (6 units, 64 days, 30 minutes, 3 a week, 29 weeks).
- Every assessment day fills its 30 minutes: 6x3+2+10, 6x4+6, 12+18 (day 41), 6+24 (day 52), 4+6+20 (day 53), 4x7+2 and 2x7+6+10 (units 1 and 6), mid-year 3x8+6, year-end 6x4+6. The 20-minute routes also fit: 20+50+10 = 80 = 4x20; 3x5+5; 6x2.5+5.
- Carried records fall within 10 course days: 27/28 into 29; 52, 53/54 and 60/61 into 62.
- Fold arithmetic: 64x30 = 1,920; 1,920 - 300 = 1,620 over 54 meetings; 1,280 - 200 = 1,080. No folded day carries an assess value or sits in an observation window.
- Materials: 4+2+5+10+9+12 = 42.
- Unit 6 follow-up is 7 school days after the solution starts (127 to 134).
- Every cross-subject school-day claim in the scope matches the frame: math 19-44 and 45-63; ELA 1-34 and 35-76; forecast day 34, place model day 82, evidence drawing day 87.
- All 11 owned rows are placed, and each is taught before it is assessed. Every `assumes` cell is empty, as the scope says.
- All 11 PE codes exist in ngss-pes.txt. No `~` partial codes. No other grade's rows are claimed.
- The Z87.1 eye-protection standard and the 30-minute lightning wait are correct.
- frame.py check prints only the frame note for science-kindergarten (0 failures).

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md: the stale frames.csv claim, corrected at line 9 and in "For the lead".
2. days.csv days 12, 44-46, 48-51, 53, 54 and scope line 89: sunlit metal is adult-only.
3. days.csv day 44: goggles added to supplies and safety.
4. days.csv days 55, 59 and scope line 99: litter controls now match the frame (dry, adult-cleared; sharp, wet, sticky and pet waste stay put; a second adult bags).
5. days.csv days 11, 12: lightning shelter-and-return rule added.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. A first gate run flagged day 64 as changed since its sign-off, so that edit was reverted and recorded as a SOFT for the day layer. Result after fixes: PASS.

<!-- read-hashes {"ss:science-kindergarten": {"docs/courses/science-kindergarten/scope-and-sequence.md": "106042ca2f68f901", "data/plans/science-kindergarten/days.csv": "341471ada922abdf"}} -->
