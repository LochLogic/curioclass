STATUS: PASS
Line: unit health-grades-3-to-5 13

The contributor read covered the rendered plan, frame, scope and sequence, the unit's day rows, both body-safety seams, and the health planning requirements. The plan can run in two 30-minute sessions. One response handoff needed a fix. The re-read confirmed that the private retry and the receiving day's exit can both be collected.

| File and location | FIRM or SOFT | Kind | Problem as found | Fix |
|---|---|---|---|---|
| s13.md, field 7 | FIRM | Day 57 evidence | The retry was assigned to the next lesson's exit, with the scheduled exit stated only for children who skipped unit 13. This left the day 57 evidence undefined for the rest of the class. | Keep the receiving lesson's own exit and give unit 13 participants a separate private slip within the exit block. Allocate three minutes to that retry once. Use the same handoff if the day holds unit 11 extension practice. |

Counts: 1 FIRM found and fixed, 0 SOFT.

## For the layer above

- Scope and sequence and days.csv. Day 56's note assigns the private retry to the next lesson. Day 57's row names its own retrieval and lesson goal but omits the incoming time. Add a receiving note stating that participants get their feedback privately at entry and spend three minutes of the exit block on a separate retry, with day 57's own exit retained. If unit 14 is left out, carry the same provision to the unit 11 extension.
- Generated unit-plan facts. The starter called field 4 a unit with no retrieval, even though the day 55 `retrieves` cell names `g3-v-body-safety`. Use the nonempty `retrieves` cell for the starter's readiness label. The rendered standards notes say the practiced indicators are owned later. The frame places help in unit 10 and limits in unit 12, so the generic note should say that these indicators are owned elsewhere. The written plan follows the ledger and frame.

## For the layers below

Print the two assessment cases in short segments and hold back the coat drive continuation until after item 5. Keep the keyed samples and step cards out of view. Carry the private retry and the receiving lesson's own evidence into the day 57 materials.

## Checked

- Days 55 and 56, section 13.1, weeks 25 and 26, and the two 30-minute sessions match the frame and ledger. The day list matches all six printed cells in both day rows. Day 55 includes the five-minute retrieval bridge. Day 59 does not sample the optional unit. Day 84 returns to its body-safety idea.
- Both practiced indicators have a task for each action, with feedback only. The ten short responses fit the 17-minute independent window. The two check cases differ from the retrieval, model and teaching-day exit. The five facts and valuing each have separate evidence. Every sample miss maps to its own error. Adult read-aloud, dictation, pointing and home-language answers preserve the evidence.
- The unit teaches only through fictional, seated work. The day 53 advance note has English and Spanish copy, the private leave-out route and the at-home choice. The plan specifies no reenactment, a private disclosure route, responsibility with the person who harmed the child, and trusted adults as the route to help.
- Decision facts checked on 2026-12-10 against the [CDC Violence Prevention module, 2021](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf), [CDC definitions, 2024](https://www.cdc.gov/child-abuse-neglect/about/) and [National Office for Child Safety guidance, undated](https://www.childsafety.gov.au/having-conversations/having-conversations-children-and-young-people/responding-tricky-questions). Field 10 links the permitted federal fact sheet in place of an inaccessible landing page. No decision fact is pending browser check. The error register's “from memory” entries are anticipated responses for fictional cases.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. `python -X utf8 scripts/unitplan.py check health-grades-3-to-5` printed PASS on s13.md. Its course-wide exit was 1 on the unit 14 starter's pending fields. The runner handles the full gate.

Not checked: section plans, days, items, local reporting policies or classroom use. The separate sensitivity and health expert reads remain due.

The read found one FIRM. Fixed the day 57 handoff in field 7 and rechecked its fit against the two day rows. `unitplan.py check` reported zero failures on s13.md. Result after the fix is PASS.

<!-- read-hashes {"unit:health-grades-3-to-5:13": {"docs/courses/health-grades-3-to-5/s13.md": "74324c7033be3d37"}} -->
