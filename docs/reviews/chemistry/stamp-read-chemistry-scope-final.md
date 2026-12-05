STATUS: PASS
Line: ss chemistry (trusted final read)

Read cold, in full: docs/courses/chemistry/scope-and-sequence.md and all 160 rows of data/plans/chemistry/days.csv, judged against docs/courses/chemistry/frame.md, the chemistry rows of data/plans/frames.csv and data/plans/course-list.csv, and the 20 `chem-` rows of data/progressions/science.csv, with the AGENTS.md read rules and data/standards/ngss-pes.txt as context. The structure holds: 11 units in frame order and length, 149 unit days plus 11 check and respond days, every owned row placed and assessed after it is taught, and the readiness days and arithmetic all correct. The read found six FIRM faults, five of them safety or practical controls the frame and progression set that days.csv dropped or weakened, plus one respond row naming a code its check did not sample. All six are fixed in the scope's home and re-checked, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 64, 65, 66; scope line 74 | FIRM | unsafe; contradicts frame and chem-thermal-equilibrium | Unit 5 warm water is "hot tap water only" with "teacher handles any kettle or hot plate if used". The frame and the progression row set warm tap water at or below 40 °C and "neither a kettle nor a hot plate". This also contradicted the scope's own "No hot plate, kettle ... is needed" (line 84). | Safety now reads "tap water only, teacher measures it at or below 40 degrees Celsius; no kettle or hot plate". Day 66 also gets "including the water warming the spoon ... hold the spoon by its handle". Scope line 74 now states the unit 5 limit. |
| days.csv day 57 | FIRM | safety control missing (frame unit 5, chem-bond-energy-reactions) | The frame and the row have the teacher activate intact packs over a tray, with contents kept enclosed and off skin. The day only said "keep packs closed". | Supplies add a plastic tray. Safety now reads "teacher activates intact packs over a tray, contents stay enclosed and off skin, teacher removes damaged or leaking packs". |
| days.csv days 92, 93, 95, 96 | FIRM | eye-safety control missing (frame unit 7, chem-energy-device-design) | The days had no control on reflected light, no glass-free stable trays, and did not say the teacher handles hot devices. They said only "no looking at the Sun". | Safety now has "teacher handles hot devices with dry oven gloves; glass-free materials on stable trays; reflected light: aim reflectors away from everyone's eyes during setup, testing and adjustment". Supplies add a plastic tray from existing inventory. |
| days.csv days 34, 37 | FIRM | safety control contradicts frame and chem-water-earth-materials | The freezing bottle had "a little air left and secondary tray". The frame and the row require ample headspace, a teacher-checked undamaged bottle, and the bottle upright on a catch tray. | Safety, supplies and the day 34 note now say ample headspace, teacher-checked, undamaged, upright on a catch tray. |
| scope line 128; days.csv days 36, 37, 38 | FIRM | contradicts frame unit 3 (owned practical replaced by supplied data) | The frame says students plan and carry out a rock salt and quartz comparison in equal water, with matched contact time and exposed area. The scope used "supplied dissolving evidence" instead. | Day 36 now sets up the student-planned comparison and day 37 reads it after matched contact time. Day 38 interprets the class record. Day 36 vinegar is teacher-dispensed at no more than 5% acidity into open cups. The scope sentence is rewritten to match, and the unit 3 cost row and course totals are updated (see Checked). |
| days.csv day 56 | FIRM | rows of the layer contradict each other | The respond row listed HS-PS1-3 and chem-bulk-properties-forces, and its goal said "investigation" corrections. Day 54 and the scope's check table say check 1 does not claim HS-PS1-3, and the scope says respond-row codes name the preceding assessment. | Codes are now HS-PS1-1; HS-PS1-2; HS-PS1-7, and skills to match. The goal says "model, explanation and calculation corrections". |
| scope lines 120, 152, 186; days.csv days 7, 20, 22, 62, 82, 84, 123 | SOFT | spelling | UK spellings: vapour, fertiliser, stabilising, memorised, crystallising. | Fix when those lines are next edited. |
| days.csv days 42, 49 | SOFT | precision | The frame's "teacher preportions so the bag stays slack, else use supplied masses" is only implied by "small quantities ... expansion space". | Optional wording at unit planning. |
| scope "Shorter path" table | SOFT | wording | Days 85, 97 and 128 are called "unassessed consolidation days", but they carry the products their end days score. The work is retained in the neighbor day, so nothing is lost. | Optional: say "unassessed days". |
| scope lines 80, 86 | SOFT | style | The links point to retailer and supplier sites. The display text names no company, and this is a planning page. | Accept. |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none that makes the scope impossible. frame.py prints a note, not a failure: the chemistry frame's Seams section does not name 21 env-/ess- rows that list chem rows in `hands_on`. That is for the frame's owner to consider.
For the layers below: unit plans s03, s05 and s07 and their days must carry the restored controls: the rock salt and quartz comparison (days 36 to 37), warm water at or below 40 °C with no kettle or hot plate (days 64 to 66), teacher-activated packs over a tray (day 57), and the reflected-light and tray controls (days 92 to 96).

Checked:
- Units: lengths 16+15+10+12+18+13+12+10+18+13+12 = 149. Check and respond days 3+3+5 = 11. Total 160 days of 50 minutes, 5 a week over 32 weeks. Days run 1 to 160 with no gaps. Stretch and unit values match the scope. Kinds and assess values are valid. school_day is blank because course day and school day are the same.
- Weeks are ceil(day/5). Every unit span matches the frame: day 54 and 55 in week 11, day 56 in week 12, day 97 in week 20, day 100 in week 20, days 101 and 102 in week 21, day 129 in week 26, days 156 to 160 in week 32.
- Readiness falls on days 16, 31, 41, 56, 87, 112, 130 and 143, as the frame places it, with repair on days 18, 33, 45, 58, 89, 114/115, 136 and 145. Each end-of-unit assessment comes after its teaching days. Course-check minute budgets each sum to 50.
- All 20 chem- rows (21 expectations) are taught and assessed. All 21 codes exist in ngss-pes.txt. No row owned by another course is claimed. Partial samples stay in notes only.
- Same-year calendar rows match: Geometry unit 4 runs days 68 to 81 and unit 5 days 82 to 102. ELA unit 4 runs days 61 to 85 and unit 7 days 128 to 155. World History II units 2, 6 and 9 run days 16 to 26, 73 to 88 and 122 to 133.
- Cost arithmetic: the unit 2 inventory comes to $793 and $62.50. Each unit row was re-added. Reusable equipment totals $1,138 and $130. Gloves: 15 days × 31 people × 2 = 930, and the staged boxes cover each unit's running use. After the fix, unit 3 is $90 / $12.30, the eleven units total $1,462 / $183.30, and the course totals are $1,484.50 / $184.05.
- Facts: pH (one unit means tenfold), beta and gamma decay, bond-energy direction, the endothermic baking soda reaction and the exothermic iron warmer.

Not checked: unit plans, section plans, days, items. Retail price anchors were not re-fetched.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv 64, 65, 66 and scope line 74: warm water at or below 40 °C, no kettle or hot plate, spoon held by its handle.
2. days.csv 57: teacher activates packs over a tray, contents enclosed and off skin, damaged or leaking packs removed. Tray added to supplies.
3. days.csv 92, 93, 95, 96: reflected-light control, glass-free stable trays, teacher handles hot devices with dry oven gloves. Tray added to supplies.
4. days.csv 34, 37: ample headspace, teacher-checked undamaged bottle, upright on a catch tray.
5. days.csv 36, 37, 38 and scope lines 74, 94, 104, 128: the student rock salt and quartz dissolving comparison is restored, vinegar at no more than 5% acidity, costs and totals updated.
6. days.csv 56: codes, skills and goal now match check 1.
SOFT fixes applied: day 36 vinegar acidity limit (a line already being edited). Other SOFTs accepted. sequence.py check: chemistry 0 failures, notes only. frame.py check: chemistry 0 failures. Gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 6 FIRM (all fixed), 4 SOFT. Five FIRM were safety or practical controls from the frame and progression missing in days.csv: the unit 5 water limit of 40 °C with no kettle or hot plate, teacher-activated packs, unit 7 reflected light and trays, freezing headspace, and the student rock salt and quartz comparison. The sixth was the day 56 codes. Files changed: docs/courses/chemistry/scope-and-sequence.md, data/plans/chemistry/days.csv. sequence.py: 0 failures. Gate: 0 new failing lines.

<!-- read-hashes {"ss:chemistry": {"docs/courses/chemistry/scope-and-sequence.md": "9dbdee5448fd853d", "data/plans/chemistry/days.csv": "9f7add48c865fbf0"}} -->
