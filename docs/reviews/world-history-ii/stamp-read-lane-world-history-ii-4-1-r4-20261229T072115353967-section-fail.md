STATUS: FAIL
Line: section world-history-ii 4.1

## Reader: clock (its own verdict: fail)

I read the section plan, all ten accompanying pieces, both days, the unit plan and the relevant course rules and ledger rows. The full and shortened schedules add up, but the Day 43 retrieval requires more teacher time than the section provides. The same problem survives the five-minute cut. One materials omission also needs attention.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:70`, `d043.md:39`, `items.csv:343` | FIRM | timing | The plan gives three minutes to record both retrieval answers before modeling. P43a has two written responses, and the day specifies five seconds per response. Thirty students × two responses × five seconds = 300 seconds against 180 available, before movement and tallying. The preceding 90 seconds are occupied by 30 arrow checks × three seconds. The 11-minute Warm-up therefore needs at least 13 minutes. The 45-minute path retains the entire overrun. This breaks the requirement in `s04.md:50` to record the answers before modeling within the scheduled lesson. | Have students combine both parts into one short causal statement linking travel to spread and explaining the limit of a single outbreak. Retain both required ideas. Specify one integrated response per writer, with both features recorded together in five seconds. Allow 30 × 5 = 150 seconds and 30 seconds for movement and tallying. Update the section and Day 43 directions together. |
| `u04-1.md:47,108`, `d043.md:16,75`, `d044.md:16,67`, `materials.csv:166-170` | SOFT | other | Both days name a board for the reusable-paper route. The materials ledger has no board row covering either day. The raised endpoints and connectors offered on both days also lack a supply entry. The ordinary printed route can run with the existing sheets. | Add the room board and writing supplies and the accessible alternatives to the materials ledger. Name the accessible supplies in both day headers and state that they are prepared before class. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: Add these rows to `data/plans/world-history-ii/materials.csv`, in existing column order.

```csv
Board and writing supplies,43,43 44,classroom,room,Show the aligned lanes and route grid for notebook copying.,no
Raised endpoints and connectors,43,43 44,teacher file,student,Prepare accessible timeline and route copies before class for students who use them.,no
```

For the layer above: none.

For the layers below: Carry the retrieval correction into Day 43. Day 44 also needs a separate adjustment for teacher-provided dictation during the decision scans, detailed below.

Checked / not checked:

- Checked the 50-minute schedules, both 45-minute schedules, the 35- and 39-minute home routes, and the reusable-paper alternatives.
- Checked the 154-day route. Neither day is folded into another day. The course has no once-a-week route.
- Checked the repair branches, simultaneous partner work, preparation and marking estimates, returned materials and source-sheet availability.
- The mechanical checks, historical verification, question quality and independent hand-off review were outside this reader's assigned scope. No outside factual claims or memory-based evidence informed the verdict.
- Timing is a paper walkthrough for one adult and 30 students, without a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all ten supporting pieces, the unit plan, the relevant course rules and the item, evidence and source rows. The two exit tickets require genuine historical reasoning. Two practice keys, however, impose restrictions that the questions do not establish. Both can be corrected without reducing the historical reasoning required.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `key-43.md:16`, `items.csv:343` | FIRM | key | `s04-P43a` asks how trade routes, hosts and movement could spread disease. Its mandatory scoring steps require travel **between ports**. An answer explaining how infected travelers carried disease along overland trade routes and why an isolated outbreak cannot explain distant exposure meets both questions. Grade 9 explicitly teaches land and sea routes at `world-history-i/u06-3/d083.md:43,129-140`. The general permission to accept supported answers at `key-43.md:10` conflicts with the mandatory restriction in the data. | Require movement of infected hosts along connected trade routes and an explanation of why the initial outbreak alone cannot account for distant exposure. Keep shipping between ports as one example. Explicitly accept supported overland explanations. |
| `key-44.md:24-26`, `items.csv:347,388`, `sources-44.md:24-27` | FIRM | key | `s04-P44b` requires an **official** decision on both routes. The table asks for a decision and possible effect. `s04-P44c` asks for an actor, action and consequence, and the printed key accepts any plausible decision. A nationalist organization could decide to organize protests against imperial rule, prompting repression. That satisfies the printed task and the national-claims strip but fails the official-only requirement. The section plan at `u04-1.md:100` likewise requires a named actor. | Preserve the government-choice requirement by changing the table heading to “Government decision” and asking students to name the responsible official or governing body on both routes. Make both printed key entries and both CSV rows agree. |
| `key-44.md:16`, `sources-44.md:12`, `items.csv:346` | SOFT | key | The guide defines a trigger as the event setting off a crisis. The invented account contains both a fire and a subsequent request. The intended classification is recoverable from the two events named in the prompt, but the fire is a defensible trigger of the emergency itself. | Specify the outcome being explained. Ask students to star the event that brought the responding town's officials to an immediate decision about aid. |
| `u04-1.md:25`, `e43.md:15`, `items.csv:304` | SOFT | content | The successful E43 sample refers to “the remaining demand.” The student evidence says only that Serbia accepted most demands. Neither that wording nor the cited [Canadian account](https://www.canada.ca/en/news/archive/2014/08/canada-beginning-first-world-war.html) establishes an exact count of outstanding demands. The scoring criteria do not require a count. | Replace “negotiated the remaining demand” with “continued talks over the disputed terms.” |

Counts: 2 FIRM, 2 SOFT

**Data fixes for the lead:**

- `items.csv`, `s04-P43a`, `answer` and `steps` — require movement of infected hosts along connected trade routes and an explanation of the limit of the initial outbreak. Retain the existing shipping example in `samples`.
- `items.csv`, `s04-P44b`, `stem` — “Complete both routes. Name a government decision maker, an action and a possible consequence for each. How would removing one link change the risk?”
- `items.csv`, `s04-P44c`, `stem` — “Choose one arrow. Which government decision maker could act there? Name the action and its consequence.” Align `answer` and `steps` with that requirement.
- `items.csv`, `s04-P44a`, `stem` — specify the immediate decision about aid.
- `items.csv`, `s04-X43`, `samples` — use “continued talks over the disputed terms.”
- Retain the existing item IDs and increment the versions of changed rows.

**For the layer above:** none.

**For the layers below:** Day 43 gives away the action sought in Together and the shipping answer in the home exchange. Day 44 permits reuse of the previous day's independent explanation. See the days report.

**Checked / not checked:**

- Checked every section piece, both exit records, the locator's table structure, the route table, both teacher keys, all 16 section item rows and their wrong-answer rows.
- Checked the historical groupings, assassination, partial reply and escalation against [Canada and the Beginning of the First World War](https://www.canada.ca/en/news/archive/2014/08/canada-beginning-first-world-war.html) and [July Crisis 1914](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/1059461/pdf/1914-1918-Online-july_crisis_1914-2018-09-20-V1.1.pdf). The student materials avoid the Canadian page's erroneous description of Sarajevo.
- Checked the German balance-of-power claim against [Alliance System 1914](https://encyclopedia.1914-1918-online.net/article/alliance-system-1914/?format=pdf#page=2), fleet dates against [Stephan Huck, High Seas Fleet](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959098/pdf/1914-1918-Online-high_seas_fleet-2019-02-11.pdf#page=1), and military planning and revision against [Oliver Stein, Pre-war Military Planning (Germany)](https://encyclopedia.1914-1918-online.net/article/pre-war-military-planning-germany/?format=pdf#page=7).
- Checked Wilson's proposal against [Fourteen Points, point IV](https://www.archives.gov/milestone-documents/president-woodrow-wilsons-14-points) and the shipping account against [The Black Death](https://historiska.se/en/explore-history/history-hub/the-black-death/).
- Checked source 43E against the [publisher's record](https://dc.etsu.edu/etsu-oer/13/) and printed pages 141-142 of the local course copy, :codex-file-citation{path="S:/CurioClass-sources/etsu-world-history-1500/World History Since 1500.pdf" purpose="source"}. The section appropriately uses separate accounts for the July sequence.
- Source 43A's [exact museum page](https://www.iwm.org.uk/history/how-the-world-went-to-war-in-1914) was inaccessible through the web tool. Its wording remains unverified. The relevant chronology was independently checked against the [museum's dated factsheet](https://www.iwm.org.uk/sites/default/files/press-release/4_August_1914_Factsheet.pdf#page=3) and the July crisis study above.
- No historical finding rests solely on memory. The invented cases were checked against their supplied premises.
- Mechanical checks, timing and handoff audits were excluded by the assigned question-reader scope.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten accompanying pieces, the unit plan, the applicable course rules and the relevant ledger rows. The inquiry, two exit goals and instructional sequence align with the unit. Three FIRM discrepancies remain in the repair threshold, the source students are asked to examine and the promised print size.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-1.md:71 | FIRM | handoff | The Black Death retrieval sends the whole class to guided work only when more than ten miss. `s04.md:50`, `UNIT-PLAN.md:114` and `d043.md:47` require more than a third of the class. Five misses in a class of twelve produce different actions. | Replace “If more than ten miss” with “If more than a third of the class miss.” Use the same wording at line 39. |
| u04-1.md:73, sources-43.md:26 | FIRM | lost | The plan promises that students source and read the chapter 11 account. `days.csv:44`, `source-map.csv:28` and `ledger.csv:569` identify Rankin and Weise. The actual account identifies Imperial War Museums and Stephan Huck, and `d043.md:55` directs the teacher to source those two alone. Students cannot perform the promised source check on the chapter account. | Supply an identifiable, credited adaptation of the chapter 11 account in “Power after 1871.” Distinguish the additional museum and fleet evidence. Have day 43 source the textbook account before reading it, retaining the separate fleet dates and credit. |
| u04-1.md:110, sources-43.md:2, sources-44.md:2, e43.md:2, e44.md:2 | FIRM | other | The plan promises all daily student print at 12 point or larger. All four student evidence pieces use `piece: blank`. `scripts/lesson.py:3722-3727` assigns these grade 10 pieces 11-point body text. None overrides that rule. | Give these four pieces a local 12-point minimum body style and verify the printed source pages and ticket backs fit at that size. Preserve the evidence and questions. |
| u04-1.md:104 | SOFT | handoff | The section describes the earlier work as planned only. The referenced day files `u02-1/d017.md`, `u03-1/d027.md`, `u03-2/d028.md` and `world-history-i/u06-3/d083.md` exist, as do the grade 9 chain and network sheets. | Replace the stale status sentence with directions to reuse available work and supply the fresh sketch and context when students lack it. |
| u04-1.md:108, opener.md:12 | SOFT | lost | The causal sentence frame is present. The unit's additional evidence-limit frame, “This supports ... but cannot establish ...” (`s04.md:218`), has no identified use here. The unit does not assign it specifically to either of these days. | Offer the evidence-limit frame alongside the causal frame when comparing the locator with Wilson's proposal. |
| u04-1.md:114, opener.md:10-14 | SOFT | other | The plan limits projection to the practice map and proposal. The opener tells teachers to juxtapose them and withhold evidence, but omits the explicit one-projector direction. | Add the projection restriction to the opener, keeping the individual timelines and exit records off the screen. |

Counts: 3 FIRM, 3 SOFT.

Data fixes for the lead: none. The chapter 11 commitment already exists in the data.

For the layer above: `s04.md:39` says no preceding lesson or Tomorrow line exists. `u03-5/d042.md:102-108` now supplies both. Replace that sentence with the actual day 42 return and arms-competition retry. `scope-and-sequence.md:5` also calls for sensitivity flags on war days. Append the applicable war-content flag to the existing notes in `days.csv:44-45`, preserving their current retrieval, base-text and model notes.

For the layers below: Preserve the chapter 11 source check when revising day 43. Address the family-note delivery, practice feedback and outgoing repair discrepancies in the days report.

Checked / not checked:

- Checked both section day blocks against all 16 corresponding item rows, their wrong-answer rows, both teacher keys, evidence pieces, records, opener and bilingual family note.
- Checked the preceding and receiving handoffs, including the planned two-minute return of the opening answer on day 56 (`u04-5.md:259`, `handbacks.csv:86`).
- Both verbose day-shape reports returned no finding for section 4.1 or days 43-44. Eight findings concerned other section plans.
- The full lesson check encountered the sandbox's unavailable temporary directory. The frame check passed with zero failures. The scoped nonprinting lesson check reported zero failures on the ten pieces and two day files. The full nonprinting retry had not completed at report time.
- Print size was checked against the rendering code. Printed pagination was not verified. This was the assigned cross-page read. Historical source accuracy, independent question solving and detailed pacing belong to the other reads. No finding rests on historical recall or an outside-source assertion.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.1": {"courses/world-history-ii/u04-1/e43.md": "9b0a4d7017fd0a75", "courses/world-history-ii/u04-1/e44.md": "40748ee7fdcbc42e", "courses/world-history-ii/u04-1/family.md": "183213e590222c44", "courses/world-history-ii/u04-1/key-43.md": "886c69c94516f0a1", "courses/world-history-ii/u04-1/key-44.md": "568675a756661798", "courses/world-history-ii/u04-1/opener.md": "cc247f3c7bd5804c", "courses/world-history-ii/u04-1/quick-record.md": "10ab121660ac5b32", "courses/world-history-ii/u04-1/record.md": "8e7a962fa2fcb5fb", "courses/world-history-ii/u04-1/sources-43.md": "7bc1183434aa61bd", "courses/world-history-ii/u04-1/sources-44.md": "b79273b8bb40efc5", "docs/courses/world-history-ii/u04-1.md": "909d9e52ce823312"}} -->
