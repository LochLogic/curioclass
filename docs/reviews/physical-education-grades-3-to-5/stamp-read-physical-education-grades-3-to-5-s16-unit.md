STATUS: PASS
Line: unit physical-education-grades-3-to-5 16

I read the Unit 16 plan in full with its rendered facts, grade 4 frame and scope, day rows, linked progression rows, two unit indicators and PE planning guidance. As found, the day list matched the ledger, but the file was a writer's skeleton. A teacher could see what day 159 should measure without having an item to give or a way to score it. The read found nine hard faults. All nine were fixed in the unit plan. The table cites the file's original line numbers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:51 | FIRM | End-of-unit assessment | Both item cells are blank. There is no comparable five-kick measure, keyed description for either game, individual conduct evidence or timed route through thirty children. | Give each child five attempts under their baseline conditions, two independent game-guide entries and a turn welcoming a player. Supply look-fors, contrasting samples, accommodations and the six-group schedule. |
| s16.md:10 | FIRM | Skill sequence and handoffs | The plan leaves the first teacher-watched trial, baseline, changing conditions, card withdrawal and handoffs to the writer. A teacher could begin with a circle game before seeing a child try the movement. | Demonstrate and watch a solo trial before circle play, teach the lane walk before the race, vary the drop, and withdraw both cards on day 158. Identify the earlier skills, the short-path practice and the grade 8 handoff. |
| s16.md:74 | FIRM | Safe space and access | The day notes give direction and materials, but the empty supply field gives no way to fit thirty children into the small-room fallback, stop clear of walls, or handle an injury during the kick check. | Separate kicks from lanes, rotate the group using the clear space, slow indoor travel, and give a permitted moving or seated role. Observe an actual kick before recording contact. |
| s16.md:30 | FIRM | Readiness and retrieval | The last ten minutes of day 153 are reserved, but the picture item, key, decision from the result and both retrieval prompts are blank. | Elicit one known game/place pair. Use the slips for up to five minutes of recap on day 154 and further moving practice where needed. Give a kick prompt on 154 and a safe-travel prompt on 155, each with a retry. |
| s16.md:56 | FIRM | Evidence before the check | There is no teaching-day goal map or exit evidence for days 154 to 158. | Give each day a production task, expected response and miss, and a distinct practice setting. Include both game/place pairings on day 158. |
| s16.md:62 | FIRM | Marking and response | The lettered register and response allocation are blank. Day 160 calls for groups from the teacher's marks, but the plan gives no way to form or teach them. | Link kick contact, incomplete rules, place, count and invitation to five distinct repairs. Separate marking time from the 35-minute respond day and include the extension, one-child path and private sheet. |
| s16.md:82 | FIRM | Cultural evidence | The unit names two candidates in its day list but gives the reader no community source for either version or way to distinguish a local game rule from a classroom adaptation. | Cite the Ghanaian ministry's Pilolo rules and Chinese educational accounts of solo and group shuttlecock play. Identify the adaptations and keep both teaching keys conditional on the sensitivity read. |
| s16.md:78 | FIRM | Family note | Field 9 is blank despite the scope's explicit home-play invitation and the PE requirement to provide it in English and Spanish. | Supply the two-language invitation for a short home activity and the family's option to request a swap. |
| s16.md:5 | FIRM | Calendar | The header labels 148 to 160 as school days without identifying the year-local count. The scope defines school_day across the band and the seven day rows run from 308 to 320. | Label both counts explicitly, use the scope's unit title, and retain the seven course days and their kinds. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:

- All seven day-list rows match days.csv word for word. Section 16.1 spans days 154 to 160. The frame, scope and progression place the readiness check on day 153, the unit assessment on 159 and response on 160. Both grade 4 course checks precede this unit.
- The scope calls for “five kicks; both games described, how each is played and where each comes from.” The day 159 goal adds “the group counts every member's kicks and invites a player in.” The four item rows preserve all of that evidence. SHAPE.S3.5.7 is owned here and SHAPE.S3.5.3 is sampled in review.
- Five baseline attempts and five check attempts use the same scale and adaptation. Six groups of five at four minutes each use 24 minutes of day 159. Opening, setup and cleanup, and closing use the other 11 minutes.
- The Ghanaian ministry manual supports the hider, signal, search and finish. The Chinese university account and school PE resource support the kicking setting and cue. The plan identifies the local adaptations. The separate sensitivity read is still pending.
- The initial unitplan.py check reported TODO(writer) on rendered s16.md lines 25, 26, 27, 28 and 31, with 19 more reported at line 32. It reported the missing Spanish note at line 115, printed “FAIL docs/courses/physical-education-grades-3-to-5/s16.md (7)” and separately reported FAIL exit-kind for the missing goal map. The last run printed “PASS docs/courses/physical-education-grades-3-to-5/s16.md”. Neither run named a u16 section file.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now gives the day 159 items, scoring and timing.
2. Fields 2 and 3 now give the watched first trials, withdrawal and handoffs.
3. Field 8 now gives space, equipment, weather and access decisions.
4. Field 4 now gives the readiness prompt, reteach and two retrievals.
5. Field 5 now maps all five teaching goals to exits.
6. Fields 6 and 7 now connect each error to the day 160 response.
7. Field 10 now documents both candidate versions, rights and adaptations.
8. Field 9 now gives the home invitation and swap option in both languages.
9. The header now distinguishes the grade 4 and band calendars.

unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:16": {"docs/courses/physical-education-grades-3-to-5/s16.md": "a3744485395d7007"}} -->
