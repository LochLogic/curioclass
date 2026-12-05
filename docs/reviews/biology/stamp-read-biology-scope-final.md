STATUS: PASS
Line: ss biology (trusted final read)

I read docs/courses/biology/scope-and-sequence.md and data/plans/biology/days.csv in full, cold. I read them against docs/courses/biology/frame.md, the biology rows of frames.csv and course-list.csv, the 24 owned `bio-` rows of data/progressions/science.csv, the readiness rows they name (s6/s7/s8), RUBRIC-SCIENCE, the science lens, DEFAULTS and ngss-pes.txt. Both files agree with the frame on units, order, names, day spans, check and respond days, totals, weeks, readiness and support days, candidate days and fold-ins. Every owned row is placed, taught before it is assessed, and carried to an end-of-unit assessment. The read found 3 FIRM. Two were safety controls that the frame and progression rows name but that were missing from the days.csv safety cells and the scope prose. One was a coverage-table range that named days whose rows do not carry the code. All three are fixed in the scope's home, and the read now passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 32; scope-and-sequence.md:73 | FIRM | safety, disagrees with frame and progression | The frame (unit 3 hazards) and bio-respiration-energy's teacher note name these yeast controls: the teacher portions the powders, no sniffing, wash hands and surfaces, and a contact-free recording role for allergies. Day 32's safety cell and the unit 3 prose omit all four. | Day 32 safety now adds "powders: teacher portions yeast and sugar", "food: no tasting or sniffing, wash hands and surfaces" and "allergies: contact-free recording role when needed". Scope line 73 now names the same controls. |
| days.csv days 4 to 8; scope-and-sequence.md:53 | FIRM | safety, disagrees with frame and progression | The frame (unit 1 hazards: "follows the product's protective-equipment directions") and bio-homeostasis-feedback ("product-specific protective gear") name this control for the nail-polish solvent. The days 4 to 8 safety cells and the unit 1 prose omit it. | The solvent clause on days 4 to 8 now reads "...away from ignition, wears the protective equipment the product's directions name and closes the bottle". Scope line 53 adds the same words. |
| scope-and-sequence.md:161, :180 | FIRM | scope and days.csv disagree | The coverage table gives HS-LS2-3 teaching days "37 to 40", but day 38 does not carry HS-LS2-3. It gives HS-ESS3-4 days "128 to 133", but day 131 does not carry HS-ESS3-4. | HS-LS2-3 is now "32 to 33, 37, 39 to 40". HS-ESS3-4 is now "128 to 130, 132 to 133, 135 to 137". |
| days.csv days 102, 126 | SOFT | kind | Both are Fluency days, yet each is the first day in the course for its code (HS-LS4-3, HS-ETS1-3). sequence.py notes both. | Unit plans may relabel them Understanding. |
| scope-and-sequence.md:47, :57 and elsewhere | SOFT | spelling | UK spellings: "centre" (the gate's one baseline lint line), "stabilising", "specialised", "prioritised". | Fix the next time those lines are edited. |
| days.csv days 159, 160, 46 | SOFT | precision | The respond days list codes and skills that their checks did not sample, for example HS-LS3-1 and HS-LS4-2 on day 159. | Optional: narrow the codes to what was sampled. |
| scope-and-sequence.md:155 | SOFT | trace | HS-LS1-2 lists day 1 as a teaching day, but day 1 carries only MS-LS1-3 because it is the readiness day. Day 1's note explains this. | None needed. |

Counts: 3 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none found; I did not open unit plans.

Checked:
- Units and days: 13+12+18+11+18+16+18+11+17+15 = 149 unit days. Check days 44, 45, 76, 77, 156 to 158 and respond days 46, 78, 159, 160 make 11. Total 160, matching frames.csv: 10 units, 160 days, 50 minutes, 5 a week, 32 weeks. Days run 1 to 160 with no gaps. Every day's stretch and unit matches its scope span.
- Weeks: week = ceil(day/5). The unit weeks match the frame (unit 1 weeks 1 to 3 through unit 10 weeks 29 to 31). Checks fall in weeks 9, 16 and 32, with the respond day in week 10. Day 109 is week 22, day 139 is week 28.
- Readiness falls on days 1, 25, 46, 112, 123 and 140, with support inside days 2, 26, 34, 47, 113, 117, 124 and 141, as the frame's seams paragraph and the rows' handoff lines require. The MS codes on readiness days are the right ones for the rows checked: MS-LS1-3, MS-PS1-5/2/1, MS-LS2-3, MS-ESS2-3, MS-LS2-5 with MS-ESS3-3, and MS-ESS3-4.
- All 24 `bio-` rows appear in days.csv and on an end-of-unit day. Every HS and MS code used is in ngss-pes.txt. The 30 owned expectations each have teaching days before their assessment day. No `~` partial codes are used. Each `assumes` order holds.
- The candidate days per unit match the frame: unit 1 days 4, 7, 10 through unit 10 days 142, 149 to 151, plus day 130 for the HS-ESS3-4 feedback loop.
- Same-year leans match the Algebra I and ELA 9 days.csv:
  - Algebra I: unit 1 runs days 1 to 17, unit 2 to 46, unit 3 days 47 to 59, unit 5 days 84 to 107.
  - ELA 9: unit 4 runs days 67 to 84, unit 6 days 100 to 116, unit 7 days 117 to 130.
  - Check weeks: ELA 13, 20, 32; Algebra I 12 to 13, 22, 32; World History I 10, 18 to 19, 32.
- Session timings add to 50: days 41, 42, 73, 74, 93, 111, 122, 139 and 154, every course check (10+15+15+10), and day 158 (30+20). Days 6 to 8 observe 4, 3 and 3 groups at 3 minutes each. Day 109 is 6 groups x 5 minutes = 30. Day 120 is 18+22+10.
- Costs: consumables 33 to 58 dollars plus printing 10 x 60 x 0.03 = 18, giving 51 to 76. Course checks add 240 x 0.03 = 7.20, giving 58.20 to 83.20. Reusable equipment is 185 to 375, plus 100 to 250 and 30 to 80 options, giving 373.20 to 788.20. One child: 208 sides x 0.03 = 6.24 dollars.
- Shorter path: 149 - 10 + 11 = 150 meetings. 8,000 - 500 = 7,500 minutes. Every fold-in day's note names its partner day.
- Facts:
  - Labrador cross (B/b with E/e masking) gives 9:3:4.
  - Elwha dams came out 2011 to 2014.
  - Oxygen-sensitive detrital grains are older than about 2.4 billion years; red beds are younger.
  - The snapping shrimp pairs across the Isthmus of Panama.
  - The Isle Royale record runs more than sixty years.
  - The cod moratorium on 2J3KL began in 1992 (the frame's wording; the scope does not repeat those dates).
  - Strawberry extraction uses chilled rubbing alcohol, with flammability controls.
- Safety cells for units 1, 2, 3 and 6 now carry every control the frame and progression rows name. That includes treated seed, mold disposal, teacher-only drying and heat, and goggles.
- sequence.py check biology: 0 failures (2 notes, days 102 and 126). frame.py check: biology 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. days.csv day 32 safety and scope-and-sequence.md line 73: added the teacher-portioned powders, no sniffing, washing hands and surfaces, and a contact-free recording role for allergies.
2. days.csv days 4 to 8 safety and scope-and-sequence.md line 53: added the product-directed protective equipment for the teacher's nail-polish solvent.
3. scope-and-sequence.md coverage table: HS-LS2-3 teaching days changed to "32 to 33, 37, 39 to 40" and HS-ESS3-4 to "128 to 130, 132 to 133, 135 to 137".

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (the one baseline line is the "centre" UK-spelling lint, unchanged). Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 3 FIRM (all fixed), 4 SOFT. FIRMs fixed:
- Unit 3 yeast controls (powders, sniffing, surfaces, allergies) on day 32.
- Unit 1 product-directed protective equipment for the solvent on days 4 to 8.
- Two coverage-table ranges that named uncoded days.

Files changed: docs/courses/biology/scope-and-sequence.md and data/plans/biology/days.csv (only the safety cells of days 4 to 8 and 32 changed; CSV round-trip verified). sequence.py check passes with 0 failures. Gate: 0 new failing lines.

Lead fix before filing: line 47 "centre-spread" changed to US spelling "center-spread".
<!-- read-hashes {"ss:biology": {"docs/courses/biology/scope-and-sequence.md": "64f2aef040733f88", "data/plans/biology/days.csv": "32f1c1c2eca6f678"}} -->
