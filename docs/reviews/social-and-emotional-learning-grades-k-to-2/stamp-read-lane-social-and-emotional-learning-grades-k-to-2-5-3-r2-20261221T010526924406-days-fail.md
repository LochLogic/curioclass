STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 50

Read day 50 in full against section 5.3, its 26 supporting pieces, the unit plan, course rules, linked materials and relevant CSV rows. The Respond lesson has a workable overall structure, appropriate safety precautions and fresh practice cases. Two faults remain. The retry instructions cannot accommodate different missed steps within the same group as written, and the handback ledger sends completed unit work into a later unit. Day 50 is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-3/d050.md:13,46-52` | FIRM | lost | The teacher must choose one retry per child per round but read only one prompt per assigned group. The four groups combine distinct needs. For example, three children in the building and line group may need D, E and N respectively. Their required prompts are X50f, X50g and X50h. One prompt cannot give all three their assigned retry. The same problem occurs with A, J and B in the first round. | Keep the four rehearsal groups. Within each, sort the covered picnic pictures by assigned prompt. Read each needed prompt once to its matching children, with the others continuing their own figure replay. Have children hold their responses for the scan. Specify how to pair builders whose partners need another retry. |
| `handbacks.csv:53`, `u05-3/d050.md:48,56,85-87` | FIRM | handoff | The ledger sends all eleven X50 retries to day 54 for five minutes. The section closes all responses on day 50, the teacher gives immediate feedback and discards the records, and children keep their self-check. Day 54's entire five-minute opening already belongs to E53. The two demands would require 5 + 5 = 10 minutes in five. | Remove the erroneous day 50 to 54 handback. Treat X50f as an orally prompted physical retry using the cut plates, with immediate feedback. Remove the unnecessary half-ticket instruction and retain the shared tray. Keep the day 51 handoff unchanged. |
| `u05-3/d050.md:44-52` | SOFT | engine | Builders receive two solo replay minutes and one 90-second individual picnic round. Their other 90 seconds are paired construction. That gives them 210 seconds alone, or 17.5% of 20 minutes, against the kindergarten Respond floor of 20%. The shortfall is within the five-percentage-point tolerance in `ENGINES.md:81`. | Give builders 30 seconds to rehearse the alternating sequence independently with figures, then 60 seconds to make and inspect the four-plate stack together. This brings their individual work to four minutes. |
| `u05-3/d050.md:42,52,73` | SOFT | content | The quiet-request retry practices volume but does not explicitly revisit the clue that determines it. Day 49's E6b records the clue independently of E6a. A child who used an appropriate voice but missed the clue has no explicit practice identifying it. | During the audience rehearsal, have children with an E6b miss point out the listener or other quiet-activity clue before practicing the request. |
| `u05-3/d050.md:48-52,71-73` | SOFT | content | X50k asks “What changes?” The directions correctly require just the assigned prompt, so a child receiving X50k alone may never hear which game to compare with the napkin game. | Introduce either napkin prompt with “Compare this game with Ampe.” Keep the separate X50j and X50k questions and their existing answers. |

**Counts:** 2 FIRM, 3 SOFT.  
**Day 50:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `handbacks.csv:53` Remove the `from_day=50`, `to_day=54` row listing `s05-X50a` through `s05-X50k`. The feedback occurs during day 50.
- `items.csv:210` For `s05-X50f`, change the empty `path` to `spoken`. Keep the stem, answer, ownership check and physical four-plate construction. Update the item version with the change. This prevents the paper-ticket check from demanding a later handback for an immediately reviewed construction.

**For the layer above:** `u05-3.md:16,52,190-191` and `s05.md:120-124` establish immediate retries and unit-end disposal. Preserve those requirements. The conflicting handback row needs correction as specified above. No change to the unit goal, standards or assessment demands.

**Checked / not checked:**

- Read the complete section and unit plans, day 50, all non-day pieces in section 5.3, the linked teacher key, family note, record and practice materials, and the relevant course and engine rules.
- Checked all eleven retry references against their item rows, teacher-key answers, wrong answers and skill mappings. The keyed responses agree. No incorrect picture content or student-facing answer giveaway found.
- Checked retrieval, the private `Show: cards` match and teacher redirection, group selection from days 48 and 49, the individual-work floor, the private self-check and the day 51 transition.
- Checked the classroom arithmetic. Opening takes 20 + 100 + 60 = 180 seconds. Repair takes 2 × (60 + 2 × 90) = 480 seconds, with 15 pairs working simultaneously and six children heard across three exchanges. Retry takes 2 × 60 + 2 × 90 = 300 seconds. Closing takes 120 + 120 = 240 seconds, allowing eight seconds per self-check row if spread evenly across the 15 rows. Total is 1,200 seconds, or 20 minutes. Home takes 4 + 8 + 5 = 17 minutes.
- Checked fictional roles, private responses, disclosure guidance, seated figures, breathing alternatives, adult-only difficult roles, bilingual family activity and the supervised recess cue.
- Verified Ampe's coordinated jumping, clapping and landing against the [Ghanaian school visit account](https://www.tis.edu.gh/2017/05/19/service-in-action-myp-grade-7-8-engagement-with-calvary-presby-school/) and the matching-foot scoring distinction against the [Ghana early learning literature review, page 18](https://www.associatesforchange.org/IDRC-PROG/EARLY-LEARNING/Literature%20Review%20on%20IDRC2%20Early%20Learning%20Project.pdf#page=18). The unit's anticipated errors are marked “from memory” in the register.
- Both requested `dayshape.py report` runs passed with zero days or plans off their engines. `frame.py check` returned zero failures.
- `lesson.py check` stopped at the sandbox's lack of a writable temporary directory. Its read-only day and piece checks returned no failures in the section. Printed page and ticket fit remain unverified.
- No classroom trial or rendered-art quality review performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:50": {"courses/social-and-emotional-learning-grades-k-to-2/u05-3/d050.md": "b27a300512131e7d"}} -->
