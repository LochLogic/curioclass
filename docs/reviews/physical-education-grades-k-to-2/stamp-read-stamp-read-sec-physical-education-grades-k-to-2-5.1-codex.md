STATUS: FAIL
RIPPLE: yes (day 47 single-lane practice, day 48 equipment exchange, and strike-error coding on days 48 and 49)

# Section 5.1: Physical Education, grades K to 2

## FIRM faults

1. **The general strike-error rule can override the actual exit key.** `docs/courses/physical-education-grades-k-to-2/u05-1.md:21,55,65,69`

   Line 55 assigns H to a miss with a full finish on strikes. Day 48 judges shoulder position, with contact recorded separately. Day 49 assigns H only for zero contacts with full swings and a correct tally. A child who makes two contacts, misses once with a full finish and correctly reports two meets the day 49 key but triggers the general H instruction. A child who misses three times and reports three needs J.

   **Exact fix.** Replace the general H instruction with “Use H for a full swing without contact on E46, E47 and E56. On E48 judge shoulder position and note contact separately. On E49 use J for an incorrect tally. Use H only for zero contacts with full swings and a correct zero tally. Credit that tally.”

   This follows `items.csv:164–168,176` and `wrongs.csv:275–283,292–293`.

2. **The single-lane version removes part of day 47's required practice.** `u05-1.md:63,141,163–166`

   The single-lane schedule gives each child one coached send and one independent exit send. The unit requires alternating upward and forward strikes with feedback (`s05.md:82`). The exit is a separate forward send from a changed start. One coached send cannot provide both practice directions. The whole-class gesture rehearsal does not supply the missing paddle contact.

   **Exact fix.** Give day 47 its own single-lane instruction. Retain the 15 minutes across practice and closure, allowing 30 visits of 30 seconds. Stage separate floats for a coached upward send, a coached forward send and the independent stripe send. Include feedback, parking and collection within each visit. Relocate before class if those three safe sends cannot fit.

3. **Half the day 48 equipment observations use a different exchange from the one specified.** `u05-1.md:51–53,176,179`

   Item 8 reserves an independent handover between two paddle tasks. First partners strike from tees, second partners enter and strike drops, then first partners return to strike drops. The reverse exchange is drop to drop. Fifteen children therefore receive a same-task exchange despite the stated distinction between teaching and assessment.

   **Exact fix.** Change the final send to a tee strike. Use tee, drop, tee in the three existing send windows. Park paddles and reset the tee before releasing the returning partner. Keep both observed switches and the existing entry criterion. Both children already receive guided drop practice on line 175.

## SOFT notes

1. **Day 56 timing deserves a classroom trial.** `u05-1.md:278`

   The two-minute visit balances exactly. Four 15-second windows, five nine-second drops and 15 seconds for recording, collection and change consume all 120 seconds. The rope pause, restart and equipment changes leave little recovery time. Prestage each child's equipment and specify how to recover an interrupted observation without rushing.

2. **Make the home disclosure direction complete on the section pieces.** `opener.md:32`, `record.md:149`, `u05-1.md:340`

   The school wording is present and the record names both resources by purpose. Add “Get help with a disclosure. Do not handle it alone” beside the home resources, consistent with `docs/courses/health/APPROACH.md:80–83`. The day pages already convey this.

3. **Clarify the status of the completed materials.** `u05-1.md:346`

   The pictures, goal card, roster and family sheet listed as still to make are present. Replace that list with the outstanding print, safety and access checks.

## For the layer above

- `items.csv:168` assigns J to an incorrect tally, while `errors.csv:76` defines J specifically as counting a miss as contact. A child reporting one after two hits has undercounted. That response does not establish the registered misconception. Clarify the register and repair for undercounting without changing the tally goal.
- `scope-and-sequence.md:331–332` permits 20- to 25-minute periods while preserving every day and closure. Reducing the check-day warm-up to two minutes still leaves 27 minutes. Supply a shorter-period assessment allocation that protects clearance, observation and collection. The 64-session path itself balances.
- `s05.md:154` correctly leaves the dedicated safety read outstanding. Keep that requirement.

## For the lower layers

- `d047.md:64` carries the single-lane limitation. Update it alongside the section correction.
- `d048.md:52` reproduces the drop-to-drop reverse exchange. Carry the corrected sequence into that page.
- `d048.md:60` and `d049.md:54` appropriately separate stance, contact and counting evidence. Preserve those distinctions when correcting the section key.
- The day 60 opening needs the six private reminders promised at `u05-1.md:103` and `handbacks.csv:145–150`. No day 60 lesson file was present. The next section plan at `u06-1.md:95` does not explicitly reserve that minute.

## What I checked

- Read all seven requested section files in order, the unit plan, relevant frame and scope provisions, and the section's planning, assessment, materials, errors, wrong-answer, handback and source records.
- Compared all 29 exit and assessment calls on `record.md` with `items.csv`. All match. All 37 listed exit and assessment wrong-answer rows have registered letters. The three practice-only `x` entries use the exception documented in `scripts/plan.py:881–897`.
- Checked the eight unit observations, baseline comparisons, independent self-drop, three-of-five tee criterion, choice interval, equipment conduct and response allocation. Found no additional reused check case or disclosed answer.
- Confirmed six Understanding, five Fluency, two Check and one Respond day. Every day totals 30 minutes. The full path is 420 minutes, the 64-session path is 330 minutes, and dropping only day 54 gives 390 minutes.
- Checked the 1,239 countable section words against the 1,600-word cap. Checked the six SVG illustrations for valid markup, the roster tables, bilingual family note, privacy, disability supports, equipment alternatives, single-child teaching and projector instructions.

**Gates.** Frame, unit-plan, skills and health-PE ledger checks passed. The filtered plan check stopped because Python lacked `markdown`, with an unrelated day 45 goal-trace discrepancy already detected. The full course gate writes output and was excluded under the read-only instruction.

### Outside sources

- [National Physical Education Standards, 2024](https://shapeamerica.org/standards/pe/new-pe-standards/) supports the cited indicator distinctions. The three-of-five threshold and kindergarten placement are local curriculum decisions.
- [Nova Scotia Physical Education Safety Guidelines, Paddleball, printed page 175](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=187) and [Skipping, printed page 197](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=209) support equipment inspection, clear footing, uninterrupted swings, rope fit and turning space.
- [Consumer Product Safety Commission balloon warning](https://www.cpsc.gov/s3fs-public/pdfs/blk_media_5087.pdf) supports keeping uninflated balloons away from children and removing fragments immediately. Cloth covers and classwide latex substitutions come from the local frame.
- [Alberta school activity safety guidance](https://myspheres.ca/en/) supports adapting precautions to local conditions. [CDC heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html) supports pacing and water access.
- [Childhelp](https://childhelphotline.org/) and the [US crisis resource](https://988lifeline.org?oai_link_source=model_response_hotline) support the purposes named on the record.

**Limits.** I did not conduct a classroom trial, measure actual activity intensity, render print pages, price equipment independently or perform the separate specialist safety and sensitivity reads. The anticipated errors identified as from memory remain instructional hypotheses. Timing feasibility beyond the arithmetic is professional judgment, not measured evidence. No files were changed.

<!-- read-hashes {"section:physical-education-grades-k-to-2:5.1": {"courses/physical-education-grades-k-to-2/u05-1/family.md": "9af7237fab485eb7", "courses/physical-education-grades-k-to-2/u05-1/goal.md": "ee35b210a6ec8754", "courses/physical-education-grades-k-to-2/u05-1/opener.md": "435d299d736cf31c", "courses/physical-education-grades-k-to-2/u05-1/paddle.md": "e00dcd1cd59cc1b0", "courses/physical-education-grades-k-to-2/u05-1/record.md": "62df768b4d77b751", "courses/physical-education-grades-k-to-2/u05-1/stations.md": "6d64ae5fe131b211", "docs/courses/physical-education-grades-k-to-2/u05-1.md": "65adb50a2e7058c3"}} -->
