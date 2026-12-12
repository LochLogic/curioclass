STATUS: PASS
Line: unit physical-education-grades-9-to-12 14

I read the entire Unit 14 plan with its rendered facts against the PE requirements, grade 11 frame and scope, day rows, progression and nine named indicators. As found it failed. The file was a starter with 36 unfinished lines, no goal map and no Spanish family note. The day list was intact. The findings below group the missing work by consequence and use the original file's line numbers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:88-98 | FIRM | Safety | No operating limits for resistance, surfaces, health accommodations or partner observation. | Specify prechecks, remove damaged bands, use standing alternatives, require clearance around each mover, give felt-effort and rest options and keep records private. |
| s14.md:10-22 | FIRM | Skill progression | The starter never connects the hardest-station baseline to independent performance. | Model and watch on 175, vary sessions, remove prompts after the 182 trial and recheck the same cue on 185 or 186. |
| s14.md:35 | FIRM | Retrieval | The four prerequisites have no task or repair. | Retrieve stretch timing, skill drills, the mixed schedule and rest in the 176 opening and retry misses with a picture or schedule. |
| s14.md:44-51,59-66 | FIRM | Ownership | The printed item rows claim local ownership of eight indicators carried from grades 9 and 10. | State the owner units in field 2 and replace ownership claims in both tables with the specific action sampled here. |
| s14.md:39-70 | FIRM | Assessment | Neither group can take the check. No items, keys, look-fors, exits or time allocation are supplied. | Add two parallel cases, the four movement observations, four plan entries, one practice conduct mark, models of success and error, the clock and ten mapped exits. |
| s14.md:76-84 | FIRM | Response | No cue marks lead to a repair on 187. | Map A through I to one repair each and allocate 187 once using private groups. |
| s14.md:92 | SOFT | Family access | The family message has no content in either language. | Fill the required English and Spanish lines with the same movement break, rest and privacy guidance. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: none. The frame and progression settle ownership. As a tooling note, plan_facts.py still inserts generic ownership labels and a five-minute budget. Derive indicator ownership from the progression and label the five minutes per observed group.
For the layers below: none

Checked:
- All 13 day-list rows match days.csv exactly. Section 14.1 covers 175 to 187, including the short-path changes, the 179 comparison and the two-day swap.
- Checked the two grade 11 rows, four prerequisites, two grade 12 handoffs, all nine SHAPE paraphrases and the returns on 188, 198 to 199, 202, 238 to 239, 242 and 256.
- Six groups of five. Each day three groups get 3 x 4 moving minutes plus 3 x 1 stretch minutes = 15 observed minutes. The other half moves for 9 and writes for 6. Total 4 + 6 + 12 + 15 + 5 + 3 = 45. Writers have 8 + 12 + 9 = 29 moderate minutes. The two fictional counts scale to 156 and 138.
- Checked safety and sensitivity against the named course documents and an Ontario secondary fitness safety excerpt. Full external guides remain for the safety and sensitivity reads.
- Initial unitplan.py check reported unfinished writer lines, missing Spanish and a missing goal map for s14.md. Final output was PASS docs/courses/physical-education-grades-9-to-12/s14.md. No u14 section lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Fields 8 to 10 and U9 to U11 give safe alternatives, privacy rules, bilingual family guidance and source limits.
2. Fields 2 and 3 and U5 to U8 connect the watched baseline, supported practice, withdrawal and later use.
3. Field 4 supplies the four retrieval prompts and repair.
4. Fields 2 and 5 distinguish carrying a code from owning it.
5. Field 5 and U3 give the check, timing, samples, goal map and exits.
6. Fields 6 and 7 and U4 link marks to the respond day.

unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:14": {"docs/courses/physical-education-grades-9-to-12/s14.md": "d3dba6787d736514"}} -->
