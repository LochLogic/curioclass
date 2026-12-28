STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 10

## Reader: clock (its own verdict: fail)

I read Day 10 against the section plan, its pieces, the unit plan, the applicable course rules and the relevant data rows. The ordinary 50-minute assessment fits when everyone finishes. Two timing faults remain. The shortened lesson leaves no time to collect the assessment, and the full lesson leaves students without sufficient work when the map comparison is deferred.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-3/d010.md:39-47,62` | FIRM | timing | The 45-minute path drops Share, including its collection minute. Set-up takes 300 seconds. The six tasks take 300 + 360 + 480 + 420 + 420 + 420 = 2,400 seconds. That consumes all 2,700 seconds. Even allowing just 10 seconds to close and tuck papers simultaneously and one second per student to surrender a set at the door gives 2,740 seconds, before movement. This breaks `lessons.txt` points 8 and 33. The section plan repeats the problem at `u01-3.md:138`. | Obtain the short-path adjustment listed below. Keep the one-minute private return and one-minute distribution. Demonstrate covering and answer locations in two minutes. Preserve all 40 independent minutes and reserve the final minute for closing and collecting sets along seated rows. |
| `u01-3/d010.md:45-47` | FIRM | timing | When anyone owes work, the four-minute comparison disappears and everyone packs up. After collecting both sheets, students have only a pencil, ruler and blank paper to put away. Even allowing 60 seconds for packing leaves 300 − 60 − 60 = 180 seconds without a task. This exceeds the brief's two-minute threshold. The private makeup happens later. | After the one-minute collection, keep the key hidden. Give everyone three minutes to write privately on blank paper about how they managed the assessment and one strategy they would use next time, without recording answers or discussing items. Use the last minute to pack up. |
| `u01-3/d010.md:14,25,31` | SOFT | other | The private return is workable because slips can be placed in folders beforehand. However, the materials line omits the retained Day 9 slip and folder. `materials.csv:26-27` lists neither the slip nor its reverse-side evidence for use on Day 10, although `handbacks.csv:15` requires the return. | Add “Each student's folder containing the marked Day 9 half slip, with Room inventory on the reverse” to materials. Specify that the private cue is already marked before class. Update the material rows below. |
| `u01-3/d010.md:25` | SOFT | timing | Preparation is tight. Sixty double-sided student sheets require 120 printed faces in five minutes, or 24 faces per minute before changing paper size and checking the masters. The remaining 300 seconds allow ten seconds per student for folding and filing before covering displays. A sufficiently fast copier and ordered folders make this possible. | Have both masters ready and test the enlargement before the production run. State that the ten-minute estimate assumes a copier capable of completing both runs within five minutes and folders already in roster order. |

**Counts:** 2 FIRM, 2 SOFT. Day 10 accounts for all four findings.

**Data fixes for the lead:**

- `materials.csv:26`, `evidence-9.md`, change `used_days` from `9` to `9 10 11`. Change `note` to “Print on the reverse of the Day 9 half slip. Return in the student's folder on Day 10 and retain for Day 11 repair.”
- `materials.csv:27`, `half slip`, insert `10 11` after `9` in `used_days`. Append “Retain the marked Day 9 slip for Day 10 feedback and Day 11 repair.” to `note`.
- Add `assessment key,10,10 11,teacher folder,room,Generated Day 10 answer key. Keep private.,no` to `materials.csv`. The key has a generation path but no corresponding material row.

**For the layer above:**

- `docs/courses/world-geography-and-ancient-civilizations-ii/u01-3.md:136-138` and `s01.md:54,235` need an explicit 45-minute exception allowing four minutes of Set-up, forty minutes of independent assessment and one minute of collection. The ordinary allocation remains unchanged. The existing five-minute directions plus forty-minute assessment cannot accommodate collection within 45 minutes. If the five-minute directions must remain intact, retain the full-length sitting under `scope-and-sequence.md:152`.

**Checked / not checked:**

- Checked the full classroom path, shortened path, home path, paper alternatives, deferred comparison, private makeup, preparation and marking for one adult and 30 students.
- Checked the six independent allocations totaling 40 minutes, the physical packet, response sheet, map key, record sheet and retained exit slip. The assessment packet and response page total 396 words using `lesson.py`'s counting function.
- Checked both Day 9 error branches. The private cue precedes assessment, with five minutes of repair on Day 11 while other students independently test a second correction. Assessment marking totals 30 × 6 = 180 minutes in three sittings.
- No once-a-week route applies. No safety fault found.
- Ran the read-only course shape lookup. Mechanical reports, question correctness and the wider handoff review were assigned to the other readers. No outside sources or memory-derived factual claims were needed. Timing estimates are reader judgments, untested in a classroom.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

Read Day 10 in full, its six assessment questions, the home version, the evidence packet and map drawings, the keys, the section and unit plans, and the earlier teaching supporting each answer. Two FIRM findings remain. Item 2 requires a sentence that the directions do not require students to write. The comparison accompanying items 5 and 6 supplies the result students are supposed to observe. The historical evidence otherwise supports the proposed inferences.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/world-geography-and-ancient-civilizations-ii/items.csv:13`, `u01-3/d010.md:37,88` | FIRM | key | **s01-E2.** The fifth separately scored component is “New map sentence.” Unit plan `s01.md:65,75` explicitly requires a geographical sentence. The printed question asks for a map fact, and the teacher expressly permits short phrases and labeled arrows. A student who writes “Kathmandu inland, Karachi coastal” has followed those directions and supplied the correct new geographical information but has missed the key's sentence requirement. This breaks `lessons.txt:53`. | In the stem, replace “Extend ‘Two places occupy different settings’ with a map fact” with “Add one sentence to ‘Two places occupy different settings’ using a new fact from B.” At `d010.md:37`, allow phrases and labeled arrows except for the added sentence in item 2. Retain the existing scoring component. |
| `u01-3/packet.md:15`, `u01-3/d010.md:43` | FIRM | content | **Comparison for s01-E5 and s01-E6.** The teacher directs students to compare the marks. Unit plan `s01.md:60` and section plan `u01-3.md:38` require comparison of visible marks. Z says “Compare modern impression • reversed design.” The only comparison supplied is already the result. A student can repeat “reversed design” without comparing anything. This breaks `lessons.txt:36,39`. The audience inference itself remains open. | Place the ancient seal and modern impression from [the object record](https://www.metmuseum.org/art/collection/search/324062) side by side, labeled by age. Ask “Compare the animal and signs on the two surfaces. What changes?” For the accessible version, describe the animal's direction and the position of the signs separately on each surface, using the verified image. Remove “reversed design” from the student material. Keep the clay extract separate. |
| `u01-3/packet.md:15` | SOFT | content | **s01-E5 and s01-E6.** Y reports a layer and grinding marks without explicitly identifying the object whose faces bear them. The single layer and the reference to X's layer in item 5 make the intended connection recoverable. A reader could nevertheless mistake Y for a separate excavated object. | Begin Y with “Excavation report for X, Harappa, Kot Diji.” Retain the extracts and pottery date. This identifies the evidence without supplying the manufacture inference. |
| `data/plans/world-geography-and-ancient-civilizations-ii/items.csv:14` | SOFT | key | **s01-E3.** “Include a choice” leaves the type of choice unclear. The separately scored component is human choice affecting settlement or work. A student could reasonably interpret the direction as choosing one of the two profiles. | Replace “Include a choice” with “Explain one decision people could make that would change the outcome.” Accept any supported decision. |

**Counts:** 2 FIRM, 2 SOFT.  
**Day 10:** 2 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s01-E2`, `stem` — “Classify Nepal, Kathmandu, Pakistan, Islamabad and Karachi using B. Add one sentence to ‘Two places occupy different settings’ using a new fact from B. Include Kathmandu's coordinates and Karachi's direction and distance from there.”
- `items.csv`, `s01-E3`, `stem` — “Explain each profile's settlement, population capacity and work through location, landform, climate and resources. Explain one decision people could make that would change the outcome.”
- Retain the existing answers and component scores.

**For the layer above:** none.

**Checked / not checked:**

- Solved all six questions, including their individual components and repeated home directions. Checked the returned Day 9 slip, titles, instructions, legends, captions, comparison text, adjacent questions and materials retained during the assessment. This Check day has no separate warm-up, partner question or exit ticket.
- Traced the teaching for items 1 and 2 to `d001.md:39–47,105` and `d002.md:35–55`, items 3 and 4 to `d003.md:35–51` and `d004.md:31–49`, item 5 to `d005.md:35–53`, `d008.md:39–47` and `d009.md:31–43`, and item 6 to `d006.md:37–47` and `d007.md:36–62`.
- Read the SVG geometry and legends. The physical ticks give approximately 333 km south. The political points give Kathmandu approximately 28° N, 85° E and Karachi approximately 1,854 km west and slightly south. Both measurements fit the keys. Checked source rows 1A–1E, 2A–2B against the [physical](https://www.naturalearthdata.com/downloads/10m-physical-vectors/) and [political](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/) dataset descriptions, [Kathmandu coordinates](https://ungegn.un.org/dashboard/cities/details?crM49=524&id=101) and [Pakistan capital record](https://data.un.org/legacy/en/iso/pk.html). No physical print measurement.
- Checked the invented profiles and Edge figures against the unit cases. The worldwide urbanization claim is supported by source 3C and the [world urban population series](https://data.worldbank.org/indicator/SP.URB.TOTL.IN.ZS?locations=1W).
- Checked sources 5B–5E and 10A–10B against the [Mohenjo-daro heritage description](https://whc.unesco.org/en/list/138/), [brick measurement study](https://www.harappa.com/sites/default/files/pdf/Kenoyer%202010%20Measuring%20the%20Harappan%20World.pdf), [Indus exchange study](https://www.harappa.com/sites/default/files/pdf/Kenoyer1991%20Indus%20Valley%20Tradition.pdf), [excavation report](https://www.harappa.com/sites/default/files/pdf/Kenoyer-Meadow-2010-HARP.pdf), [unfinished elephant seal record](https://www.harappa.com/node/2339) and [comparison seal record](https://www.metmuseum.org/art/collection/search/324062). The excavation report supports the pottery dating, grinding on both faces and separate container-impression extract. The broad chronology is the study window specified in `data/progressions/social-studies.csv:155`. The comparison photograph itself was not independently rendered.
- No finding rests on memory. Mechanical checks, timing and handoffs were left to the other readers as assigned. No file was changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read Day 10 against the unit plan, section plan, section pieces, course rules and relevant ledger rows. I traced the incoming Day 9 slip and the outgoing assessment, feedback and repair routes through Days 11 and 12. All six assessment items are present in the student and home versions. The assessment nevertheless loses promised map evidence, and the receiving repair instructions omit specific contrasts the plans require. The paper records also need reconciliation before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d010.md:40-41`, `packet.md:15` | FIRM | lost | `s01.md:66` requires two mapped profiles. `u01-3.md:34` explicitly promises separate terrain insets beside the plain and oasis descriptions. Day 10 closes both maps before item 3. The reverse contains a text table and response grid, with neither terrain inset. Students cannot use the promised mapped profiles. | Add two separate, unannotated terrain insets beside the existing descriptions on the packet reverse. Show the plain and river setting on one and the mountain pass, oasis and route setting on the other. Retain both response rows and the eight-minute item. Check the revised packet against the reading and printing limits. |
| `d010.md:72`, `d011.md:38-46` | FIRM | handoff | `s01.md:148,153` and `u01-3.md:58,62` specify distinct repairs for confusing a landform with a country and treating both environments as equally wet. These are actual Day 10 errors in `wrongs.csv:23,31`. The receiving map move rechecks a key, margin, channel or scale without sorting region, country and landform. The regional move connects conditions to jobs and homes and adds a choice, which addresses C but never asks students to compare the two water supplies for I. The opener at `opener.md:26-27` also omits these contrasts. Students assigned either of these misses outside the two teacher meetings lack the promised written repair. | Add two selectable written moves to Day 11's existing seven-minute pair intervals. For physical B, sort a region, country and landform from the returned maps and correct the classification. For I, compare the plain's seasonal rainfall and irrigation with the oasis's dry mountain setting and irrigated plots, then correct the claim of equal water availability. Assign the relevant move as the student's single priority. Keep the four-minute individual correction and fresh transfer. |
| `d010.md:14,25,31,72`, `materials.csv:26-27` | FIRM | handoff | `d009.md:15,81` makes the Room inventory slip the paper returned privately on Day 10 and repaired on Day 11. `handbacks.csv:15-16` confirms both uses. The evidence row ends at Day 9, the half-slip row lists neither Day 10 nor Day 11, and neither receiving day's materials line names the retained slip. A teacher preparing from those lists can omit the very paper students must mark and later revise in `d011.md:56` and `items.csv:76`. | Identify the retained Day 9 Room inventory half slip (`s01-X9`, with `evidence-9.md`) in both receiving materials lines. Extend the corresponding material uses through Days 10 and 11, distinguishing reuse from a fresh copy. Preserve the one-minute return and five-minute repair already allocated. |
| `d010.md:51` | SOFT | other | The no-copier version names prepared maps, evidence sets and numbered notebook space. The six actual prompts are on the response sheet at lines 84-104. The alternative does not expressly retain a readable master of those prompts or explain how each student annotates A when the masters are reusable, as contemplated by `u01-3.md:78`. | Specify an individual reusable prompt master with the evidence set and a personal outline or tracing overlay for A. Use numbered notebook space for the remaining responses and collect the annotated outline with them. |
| `d010.md:41,43,94,104`, `materials.csv:29` | SOFT | other | The materials note describes the response sheet as having room for grid responses. Both grids are actually on the packet, as `u01-3.md:137` requires. The numbered student directions are correct. | Change the response-sheet note to identify the written responses for items 1, 2, 4 and 5 and the final limit for 6. Identify the two grids in the packet note. |
| `d010.md:25,70` | SOFT | handoff | `u01-3.md:140` requires extra marking time for makeups and a flag to the lead before scheduling if the interval cannot accommodate the three marking sittings. The page reserves the ordinary three hours but drops that contingency. | Add a sentence under Before class directing the teacher to reserve extra makeup marking time and flag an insufficient interval to the lead before scheduling the assessment. |

Counts: 3 FIRM, 3 SOFT.  
Day 10: 3 FIRM, 3 SOFT.

**Data fixes for the lead**

- `materials.csv:26`, `evidence-9.md` — change `used_days` from `9` to `9 10 11`. Change the note to `Print with the Day 9 half slip. Return privately on Day 10 and retain for the Day 11 repair.`
- `materials.csv:27`, `half slip` — insert `10 11` after `9` in `used_days`. Change the note to `Fresh copies on exit days. Days 10 and 11 reuse the Day 9 Room inventory slip. Return privately.`
- `materials.csv:28`, `packet.md` — change the note to `Folded assessment evidence, annotated map A and response grids for items 3 and 6. Collect and return privately.`
- `materials.csv:29`, `response sheet` — change the note to `Numbered prompts 1 through 6. Written responses for 1, 2, 4 and 5 and the final limit for 6.`
- Keep `handbacks.csv:15-17` unchanged. The allocated days and minutes are consistent with the intended returns.

**For the layer above**

- The held section packet needs the two terrain insets required by `u01-3.md:34` and `s01.md:66`. The missing evidence is counted once above. Keep the assessment requirement intact.
- Restore the individual source rights lines on `packet.md:15`. `frame.md:50-52`, `s01.md:178` and `LESSON-DAY.md:441-444` require them. The map credit identifies public-domain status, but X, Y and Z provide attribution without their corresponding rights statements. Use `sources.csv:20,25-26` to distinguish the original descriptions, paraphrases and three attributed observation extracts. This is a dependency of the held piece, not a separate Day 10 finding.

**Checked / not checked**

- Read the lessons file first, then the complete unit and section plans, section pieces, Day 10, relevant neighboring pages, course rules and selected CSV records.
- Traced the six assessment prompts, their component records, reserved evidence, return instructions, classroom and home versions, short path, alternative room and error-letter repair routes.
- Confirmed that Day 10 is a Check day. `ENGINES.md:107` exempts it from the ordinary retrieval, showing and separate exit requirements.
- Both verbose `dayshape.py` reports returned zero findings. The course shape command completed.
- `lesson.py check` stopped because the sandbox provided no usable temporary directory. The section's read-only, non-print day and piece checks returned zero failures. `frame.py check` returned zero failures.
- Verified the generated student and home question order in memory. Printed page fit was not verified.
- Independent timing and question-quality judgments belong to the other readers. No outside factual claims were needed for this handoff read. No findings rest on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:10": {"courses/world-geography-and-ancient-civilizations-ii/u01-3/d010.md": "012827c7976615d1"}} -->
