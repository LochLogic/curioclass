STATUS: FAIL
Line: unit physical-education-grades-k-to-2 15

I read Circuit sequences as written and with its generated facts, against the frame, scope and sequence, ten day records, progression handoffs and seven named indicators. The day list matched exactly. The read found six hard faults. Four were corrected in the unit plan. Two remain in the rendered plan: it places six standards after their actual owner grades and says the day records name no supplies.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:64 | FIRM | Lane safety | The day 168 exit sent a child to the other end of a lane while the class was using one-way travel. | Move the start spot along the same lane and keep the direction of travel and room for the jump. |
| s15.md:89 as read, field 8 generated facts | FIRM | Required equipment | The rendered field says “none named” for tools and supplies. All ten day notes name cones, tape lines and mats. The frame and scope require a suitable soft surface for hands-down work. | Have the shared renderer list the equipment in the notes and identify the soft-surface requirement even when the tool list is empty. |
| s15.md:14, field 2 generated facts | FIRM | Standards ownership | The rendered field labels all six review codes “begun here” and assigns ownership to a later unit. The frame and stored plan place each owner earlier. | Render the six codes as used in a new setting. S1.2.1 and S1.2.3 belong to grade 1. S1.2.2, S1.2.5, S2.2.6 and S3.2.3 belong to kindergarten. |
| s15.md:83 | FIRM | Short-period timing | The scope keeps the check in a 20-minute period. Six 3-minute visits plus 2 minutes each for warm-up and cool-down already take 22 minutes, before setup, closure or put-away. | Use six 2-minute visits on a short route. Reserve 2 minutes each for setup, instant activity with warm-up, and cool-down, plus 1 each for closure and put-away. |
| s15.md:35 | FIRM | Pulse-check | The day 164 retrieval asked children to feel beats for ten seconds. The frame's carried model calls for counting beats over ten seconds after rest and after running. | Ask for the two private counts and retain the breathing alternative and effort face. |
| s15.md:8 | FIRM | Baseline record | The first watch called for free notes. The scope specifies met, partly or not yet, and day 169 compares two cues with this first watch. | On day 161 record a separate unscored mark on that scale for the soft landing and the two-count hold. |
| s15.md:47 | SOFT | Knowledge prompt | Day 169 asks about stretching after a playground game, close to the day 165 exit about stretching after tag. Both accept a valid reason. | Give the final prompt a more distinct setting, such as a child pausing after a warm-up walk before a hike, and ask for one reason to stretch then. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: The lead should correct the shared plan-facts rendering for fields 2 and 8. Compare each review code with its owner grade before assigning a timing label. Read the equipment named in the day notes when there are no supply columns, and show the required soft surface for unit 15. The existing progression, frame, scope and day rows already provide these facts.

For the layers below: none.

Checked:

- All ten printed day rows matched the ledger word for word. Section 15.1 owns days 161 to 170. Retrieval falls on 161, 162 and 164, the check on 169 and response on 170. The mid-year return is on 201 and 202 with response on 203.
- Checked both grade 2 progression rows, their four prerequisites and four grade 3 handoffs, the named SHAPE codes, the subject standard, lens, approach and unit-plan fields. There is no course DEFAULTS.md.
- Traced the watched first sequence, changing speed and direction, the partner's circuit card and withdrawal on day 168. Checked the eight daily exits, assessment look-fors and sample responses, the single practice conduct mark and the cue-specific response.
- Checked spacing and mat turns, hard floors, wet and hot weather, the low-equipment route, injury adaptations, private pulse counts, family notes in both languages and the named safety source. The unit uses dry-land activities.
- Checked timing for 30 children. The full check uses six 3-minute visits. The 20-minute version uses six 2-minute visits, each with five 20-second turns and 20 seconds to rotate. Both budgets include equipment time and closure.
- The course unit-plan check reported PASS for s15.md before and after the edits. It reported no lines for unit 15 section files. A fresh rendering still showed both shared faults.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, day 168, keeps the new exit route one-way.
2. Field 7 gives the check and response a complete 20-minute schedule.
3. Field 4, day 164, restores the two private ten-second counts.
4. Field 2, day 161, records both baseline cues on the scale used at the check.

unitplan.py check: 0 failures on s15.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:15": {"docs/courses/physical-education-grades-k-to-2/s15.md": "6f7644f5414b90f5"}} -->
