STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 14.2

## Reader: clock (its own verdict: pass)

I read the section plan, all eight supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. For one adult and 30 children, the ordinary, shortened, bridge and weekly schedules fit their stated totals. The main timing risk is checking a sequence of actions using the time allowed for a single held response. I found no demonstrable overrun or two-minute gap in supervision that warrants a FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-2.md:50,61,101 | SOFT | timing | The three-minute check uses 20 + (30 × 3) + 10 + (10 × 3) + 30 = 180 seconds. On 140 and 142 the teacher must see a pause followed by a tool. A held final pose can conceal the missing first step. The timing works if each child begins the sequence as the teacher reaches them, but the directions do not establish that signal. | Tell children to rehearse silently until the teacher points to their row, then show the pause and begin the chosen tool as the teacher looks at them. Finish the tool together in the final 30 seconds. Carry this direction into both day pages. |
| u14-2.md:48,112,114 | SOFT | one-adult | The weekly follow-up requires individual guided and private minutes after 146. Ten outstanding costs require 10 × 2 = 20 minutes, rising to 30 minutes if all ten miss again. The plan provides supervised work time and reading for others, but gives no way to divide a large queue across periods. | Specify that the teacher takes up to five children per supervised reading period, allowing 10 to 15 minutes per group of five, and continues on subsequent periods until every entry is checked. Keep this separate from the observation retry and the earlier Min follow-up. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none required for the section verdict. If adopting the weekly scheduling clarification, add the five-child scheduling limit to `handbacks.csv`, row 145, in `note`.

For the layer above: none.

For the layers below: Clarify the two-step scan on 140 and 142, the private scan on 141, preparation of the weekly tickets, the second bump picture and the inventory of returned papers, as detailed below.

Checked / not checked:

- Checked all section timings against the 20-minute session, including the 18-minute alternatives, the protected ten-minute bridge, both weekly routes and the calendar omitting 141.
- Checked simultaneous pairs, individual observation, miss groups, private returns, marking and the availability of the physical pieces.
- Checked the safety provisions for seated movement, invented situations, adult-voiced pressure, private alternatives and supervision.
- Read the course shape with `dayshape.py shape`. Mechanical reports, question quality and substantive hand-off judgments belong to the other readers.
- Timing estimates are desk calculations using the supplied rates. No classroom trial or external source was used. No finding rests on recalled research.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all eight pieces, the unit plan and the relevant course rules, source records and assessment rows. The three exit scenes are distinct from their teaching examples, and their keys allow workable alternatives. Two faults remain in how the section elicits independent answers. The bridge repeats a demonstrated case, and the second child in an observed spill rehearsal can reproduce the first child's complete answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-2.md:70–72, d140.md:23 | FIRM | content | The bridge explicitly models Tia stopping and breathing when her block row falls, has everyone repeat it, then assigns Tia's fallen row again as independent work. The modeled response earns credit unchanged. This breaks `lessons.txt:43`, which requires a new independent case. | Keep Tia for instruction. Replace her independent turn with a fresh spoken case, such as a child whose drawing blows off a crowded table. Ask for a fitting calm plan without showing one. Keep the rematch and marble exit. Make the same substitution in day 140's Print directions. |
| u14-2.md:48,104,108, d142.md:54–58,87 | FIRM | key | The plan records individual steps as shown, shown with help or not yet seen. Both children answer the same spill situation in successive turns. The second hears a complete plan, action and rejected choice's cost before performing. A silent listener can still reproduce that answer. This breaks `lessons.txt:47` for individually judged partner turns. | Give the two performers different spill constraints, voiced separately by the adult. For example, one spill threatens someone's open book and the other spreads toward a doorway. Have each child address that particular consequence. Retain the lunch-line development for independent drawing. Carry the distinction through the shorter and four-meetings-short routes. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead: Add the replacement bridge case and the two spill variants to the section's `ledger.csv` case records when implementing the changes. Keep the existing exit rows and assessment requirements.

For the layer above: none.

For the layers below: Apply both section fixes to the corresponding day directions. The separate question wording findings are in the days report.

Checked / not checked:

- Checked the assessment ownership, section questions, weekly and bridge alternatives, previous teaching, relevant CSV rows, and all section drawing code.
- Checked the three exit pictures for the required scene information and for answer labels. All three pass that check.
- The story and picture records are Curio Class originals in `sources.csv` and `source-map.csv`. No outside factual source was needed. The anticipated errors D, E and I are explicitly marked from memory in the records.
- Mechanical checks, timing and handoff review were excluded by this reader's assignment. No rendered pages were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the complete section plan, all eight pieces, the unit plan, the applicable course rules and ledger rows, and the adjoining pages needed to trace promises. The section carries both standards, the three exit goals, the alternative calendars and the distinct repairs for D, E and I. The regular and weekly routes specify where the papers and outstanding errors go. The receiving pages lose part of the weekly handoff, reported below against the days. The section itself has no FIRM finding.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u14-2.md:118` | SOFT | content | The planned day 140 question ends at “What would happen to play time?” The actual question in `items.csv:798` names Kit scattering the pieces. The surrounding plan supplies the situation, so the intended question survives. | Use “What would happen to play time if Kit scattered the pieces?” in field 7. |
| `view140.md:7`, `view141.md:7`, `view142.md:7` | SOFT | other | All three teacher notes direct the teacher to copy a blank bubble outline where shown. None of these three pictures contains that outline. The day print directions provide usable open drawing space, so the exits can still run. | Replace the bubble sentence with “Leave open drawing space beside the picture on the back of the numbered half slip.” Keep the platform view's space available for the figure route. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: In `materials.csv:651-653` and `sources.csv:523-525`, replace the bubble instruction with the corrected picture-space instruction above. Preserve the existing calendar qualifications.

For the layer above: none

For the layers below: The weekly cost retry is missing from the receiving schedule. The day pages also lose specified error contrasts and student copies of the practice frames. See the days report.

Checked / not checked:

- Checked the section's promises against `s14.md`, the relevant frame and scope lines, `DEFAULTS.md`, the engine and lesson rules, and the applicable CSV rows.
- Checked the eight pieces, their instructions, titles, use days and corresponding day dependencies. Traced the owned assessment items into days 145 and 146 and the later repair choices into day 147.
- Both verbose day-shape reports identified only day 27, outside this section. The filtered lesson check reported zero failures on all eight pieces.
- The original lesson check could not obtain a temporary directory. The nonprinting rerun exited 1 repository-wide with no failure in the requested folder. `frame.py check` reported zero failures. Printed fit was not checked.
- This was the promises and mechanical-check read. Independent timing and blind question solving belong to the other readers. The materials are original. No outside source was required. The error examples designated from memory in the plan were checked for consistency with their ledger rows, without independently validating their frequency.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:14.2": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/calm.md": "b33b683481724b26", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/ends.md": "f3ba4dc582c784e0", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/fold.md": "08341031af2caf7b", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/moments.md": "36edbb595642b853", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/opener.md": "37da67194c0edfee", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/view140.md": "7c488c1d91c8a5ae", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/view141.md": "f88e4c02809c7cc3", "courses/social-and-emotional-learning-grades-k-to-2/u14-2/view142.md": "4d2ae3c496699fc3", "docs/courses/social-and-emotional-learning-grades-k-to-2/u14-2.md": "6f263822cdaae175"}} -->
