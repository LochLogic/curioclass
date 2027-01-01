STATUS: FAIL
Line: days world-history-i 126,128

## Reader: clock (its own verdict: fail)

I read days 126 and 128 in full, including their student pages, referenced questions, source sheets, feedback materials and alternative paths. Both days total 50 minutes on paper and 45 without Partners. The detailed actions exceed those totals on the exit transition, and day 126 also overruns its warm-up. Day 128’s home version has a separate timing fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/world-history-i/u09-1/d126.md:32-36 | FIRM | timing | The final 150 seconds require checking both a market arrow and its written reason for every student. At three seconds for the arrow and five for the reason, that costs 30 × 8 = 240 seconds. The opening minute, missing-voice response, first scan and pass task already consume 60 + 30 + 150 + 150 = 390 seconds. Total 630 seconds against 540, an overrun of 90 seconds on both paths. | Split the first 150 seconds of the pass task into 60 seconds for the notice, review and initial arrows, then 90 seconds to scan 30 arrows while students write reasons. Use the final 150 seconds to read the 30 reasons while students test fairness. Group from both checks. |
| courses/world-history-i/u09-1/d126.md:58-62,83 and d128.md:60-64,85 | FIRM | timing | Both exits require closing papers and folders and covering the board before students begin. Four minutes alone plus one minute collecting already consume 240 + 60 = 300 seconds. Even a ten-second closure makes 310 seconds. The preceding Partners blocks use all 300 seconds. On the short path the preceding independent blocks likewise use all 780 or 840 seconds. Neither path supplies the transition. | On both pages allocate ten seconds for simultaneous closure and board covering, 240 seconds for the independent response and 50 seconds for collection by five rows at ten seconds each. Have students refold their slips as their row collects them. Keep the five-minute exit. |
| courses/world-history-i/u09-1/d128.md:76-81 | FIRM | timing | At home, the adult must check both corrections and the supporting details afterward. Ten minutes planning plus four writing already consume the entire 840-second independent block. Even a five-second check exceeds it. The printed home total is 39 minutes before that check. | Make the home independent block 15 minutes. Retain ten minutes to plan and four to write, then give the adult one minute to check the paragraph. The home total becomes 40 minutes. |
| courses/world-history-i/u09-1/d128.md:54-56 | SOFT | one-adult | The teacher spends the final 300 planning seconds checking actors. The next 240 seconds include another 30 × 3 = 90 seconds for trading verbs, plus private cues. Checking only as writers finish depends on enough paragraphs being ready 90 seconds before the end. The page gives no sequence that ensures this. | Have everyone draft the trading verbs during planning and put them first in the paragraph. Reserve the first writing minute for that sentence, the next 150 seconds for checking the written distinctions at five seconds each and the last 30 seconds for brief private cues. Students continue writing throughout. |
| courses/world-history-i/u09-1/d126.md:15-26 and d128.md:15-26 | SOFT | other | Both days require notebooks and a stack cutter. The corresponding Unit 9 supply rows omit them. The day 128 return also uses the day 127 papers, whose materials row lists only day 127. The materials exist or have a workable substitute, but the supply inventory is incomplete. | Add the notebook and adult-operated stack cutter to the supply rows below. Extend the day 127 papers row through day 128 and name that returned set in day 128’s materials. |
| courses/world-history-i/u09-1/d126.md:74-79 | SOFT | timing | The home independent block allows 13 minutes and asks the adult to question a link afterward. Following the classroom split of ten minutes charting and three defending leaves no time for the exchange. The home version does not explicitly require that split, so a shorter chart is possible. | Give the home block 14 minutes, with ten for charting, three for the defense and one for the adult’s question. The home total becomes 39 minutes. |

Counts: 3 FIRM, 3 SOFT, counting repeated patterns once.

- Day 126: 2 FIRM, 2 SOFT, including the shared exit and materials findings.
- Day 128: 2 FIRM, 2 SOFT, including the same two shared findings.

Data fixes for the lead:

- `data/plans/world-history-i/materials.csv:300`, `Unit 9 papers 127`: change `used_days` from `127` to `127 128`. Append “Return the marked mill work and exit slip privately on day 128.” to `note`.
- `data/plans/world-history-i/materials.csv:311`, `Unit 9 writing supplies`: add “notebook” to the per-student supply list.
- `data/plans/world-history-i/materials.csv:312`, `Unit 9 room supplies`: add “adult-operated stack cutter” to `note`.

For the layer above: The proposed 153-day calendar lacks a timed combined day 126 and 127, as recorded in the section report. No change to the ordinary 50-minute or 45-minute allocations is needed.

Checked / not checked:

- Walked both full and 45-minute schedules, home versions, reserve-copy arrangements, supervised makeup durations, preparation, collection and marking.
- Checked the small-group and whole-class repair branches, including the work available to students outside the teacher group.
- Day 126’s six speaking turns fit the stated 360 seconds. Its first five turns use 25 + 5 + 18 + 12 seconds each. The last uses 15 + 5 + 10 + 30 seconds, with students correcting during the board demonstration.
- Day 128’s guided work fits 60 + 6 × (25 + 5 + 25 + 5) + 30 + 30 = 480 seconds. Its remaining label checks have a separate planning minute.
- Checked the named paper pieces and the data and generation paths for exit slips, keys and records. No unsafe student handling of the cutter is directed.
- Mechanical checks, historical-source verification, question analysis and cross-page promise review were outside this reader’s narrowed assignment. No classroom trial or print build was performed. No finding relies on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved all 15 assigned item rows from the student materials, then compared the answers with the keys, look-fors, likely errors and teaching sequence. I also checked the spoken prompts, independent work, partner questions, extensions and home versions. Day 126 has one independent mismatch between a question and its required answer. Day 128 inherits the two section findings, counted above only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d126.md:76,109`, `items.csv:1141` | FIRM | key | `s09-P126-4` asks only whether the price must rise. “No” correctly answers that question. The key requires the additional explanation that supply can remain unchanged. The classroom teacher requests an explanation at line 40, but the student question and home instruction do not. The home student can answer everything asked and still miss the required look-for. This breaks lessons.txt rules 41 and 57. | Append “Explain what happens to the supply at that market and why.” Keep the existing answer and supply look-for. The same revised row will reach classroom and home readers. |
| `d128.md:80,113`, `sources-128.md:30` | SOFT | key | The home guide asks the adult to check the museum paragraph without naming `s09-P128`. The home generator at `scripts/lesson.py:2556–2567,2601–2602` includes answers for named rows only. Consequently the adult receives the checking instruction without the corresponding model and look-fors. The passage and checklist still allow the task to run. | Move the museum question from the source sheet to the student page using `[[s09-P128]]`, retaining the answer lines on the source sheet. Name `[[s09-P128]]` in the home independent-work instruction. Apply the section’s revised question there. |
| `sources-128.md:12–14`, `items.csv:1144` | SOFT | key | `s09-P128-2` reasonably expects one evidenced count, but the key says the attribution traces both notices to the same count. A does not explicitly connect the clerk’s observation to the list B cites. Students distinguishing one documented observation from uncertainty about how the list was compiled have a defensible reading. | Change A to “The clerk counted three panes of glass this morning and entered the result on the morning list.” Leave B and the independence question unchanged. |
| `d128.md:46`, `sources-128.md:22–28` | SOFT | content | Students are directed to check maker, date, audience, purpose and limits. The interview has a date, but the heritage excerpt has no publication date or stated audience. The item key appropriately avoids requiring them. The teacher direction could nevertheless encourage unsupported guesses. | Add “Mark details the excerpts do not supply as unknown. Distinguish a likely purpose from a stated one.” Preserve the existing source-comparison requirements. |

Counts: 1 FIRM, 3 SOFT

- Day 126: 1 FIRM, 0 SOFT.
- Day 128: 0 additional FIRM, 3 SOFT. Both section-level FIRMs affect this day.

Data fixes for the lead:

- `items.csv`, `s09-P126-4`, `stem`: `Made up. At another market boats replace all missing deliveries at the same cost. Must the price rise because the pass closed? Explain what happens to the supply at that market and why.`
- Carry forward the section report’s `s09-X128` and `s09-P128` revisions. No additional changes to `days.csv`, `parts.csv` or the source register are required by these day findings.

For the layer above: none.

Checked / not checked:

- Day 126 retrieval and practice were checked against `d038.md:73,113`, `d070.md:38`, `d071.md:38–42`, `d125.md:56` and `d126.md:32–58`. The port identification is a source-reading task. The independent merchant-wealth chain requires an additional causal explanation beyond the modeled fishing fleet and shipyard order.
- E126 was checked against `d126.md:36,40–44,54,62,74–79`. The separate teaching examples supply the required concepts. The pepper shipment introduces a fresh comparison, and the closed materials leave its answer unavailable for copying.
- Day 128 retrieval and practice were checked against `d011.md:39`, `d060.md:33,49,55`, `d126.md:40–44`, the preceding section’s mill and lens materials, and `d128.md:32–60`. The kiln and printing-shop cases require different applications.
- E128 was checked against `d128.md:42,46–56,64,76–81`, both sides of the student sheet and the folded stimulus. The monopoly, violence and survival evidence is taught. The stimulus disclosure is recorded once in the section report.
- Checked the relevant item, wrong-answer, ledger, materials and source rows. Historical verification and inaccessible source links are documented in the section report. No additional factual judgment rests on memory.
- Ran the read-only course shape command. Mechanical reports, timing, hand-offs and rendered-page testing were outside this reader’s assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read both days in full and traced their incoming and outgoing papers, error letters, questions, source sheets, alternate routes and exit commitments. The ordinary exit returns reach their intended receiving days. Day 126 gives conflicting directions for the chain organizer. Day 128 loses two promised historical connections and leaves repeated financing errors without a matching second attempt.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d126.md:16,54,70,119`, `sources-126.md:28` | FIRM | handoff | `u09-1.md:16,47` promises fresh blank organizers. The source sheet instructs students to build the chain on Working copies. The print line keeps Working copies as a board master, while the teacher and student pages direct writers to notebooks. The home supply list omits Working copies. Following the different pages produces different materials and writing locations. | Issue the individual blank organizer promised in the plan and opener. Have students complete the chain there and defend an arrow on the source sheet. Name that organizer in the print and home supply lines, specify how it is retained for feedback, and keep the board master for demonstration. |
| `d128.md:42,78`, `sources-128.md:16-20` | FIRM | lost | `u09-1.md:97` explicitly requires Bandanese knowledge and decisions alongside violence. Line 105 also promises the connection between coercion and authority to set a buying price. The lesson supplies trading choices and attempts to return, but neither the teacher explanation nor the assigned passages describe Bandanese cultivation expertise or who fixed the purchase price. | Add a short credited explanation to Plantations that Dutch officials fixed the buying price and forced some displaced Bandanese growers to return because nutmeg cultivation required their expertise. The [plantation history](https://pala.westfriesmuseum.nl/exploitatie/exploitation-article/?lang=en) supports both details. Read the revised passage in the existing class and home teaching slots. |
| `d128.md:34-40,54`, `d127.md:91` | FIRM | handoff | Day 127 sends B, C and J forward. Day 128 gives the kiln repair and an independent printer retry. If the retry still misses, the first two independent minutes address missing historical actors. That cannot repair a persistent belief that shared losses disappear or that equipment requires no resources. No later matching attempt is assigned before assessment. This breaks `lessons.txt:40` and the repeated-miss requirement in the brief. | Reserve the first two planning minutes for one matching second case when needed, replacing the opening draft for that student. Give distinct B, C and J prompts with a check for remaining loss, a funded material or an unrepresented beneficiary respectively. Keep the actor cue within the historical drafting check. Put the cases and keys in the item ledger and carry the same route on the 45-minute schedule. |
| `d126.md:14-15,32-34`, `materials.csv:264` | SOFT | handoff | The checked wool slip appears in the day header, opening and grouping directions, but the Unit 8 half-slip material stops at 125. The paper is already student-held, and day 126 has a fallback, so instruction can continue. | Include 126 in that material's `used_days` and describe the retained checked wool slip as optional retrieval evidence. Name the ledger material in the day header. |
| `d128.md:72-80,113`, `items.csv:1042` | SOFT | other | The home lesson identifies the museum prompt by sheet title but omits its item reference. The full prompt is available on Banda and Kei, but the generated parent view only supplies detailed answers and look-fors for named items (`lesson.py:2556-2569`). | Give the home adult a direct reference to the existing museum item's complete look-fors through a supported student-page reference or equivalent explicit checking directions. Avoid printing the entire prompt twice. |

Counts: 3 FIRM, 2 SOFT

- Day 126: 1 FIRM, 1 SOFT.
- Day 128: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- `materials.csv:264` — append `126` to `used_days` for `Unit 8 half slips`, and append `Checked wool slip retained for optional day 126 retrieval.` to `note`.
- `sources.csv:683` — expand `U9-24`'s `why` to include the fixed purchase price, Bandanese cultivation expertise and forced return, alongside forced plantation cultivation.
- Add individually keyed practice rows `s09-P128-7`, `s09-P128-8` and `s09-P128-9` for the B, C and J second cases respectively. Use stretch `9`, unit `9.1`, day `128`, `check=practice`, `code=MA.WHI.T4.9`, `part=whole`, `judged=teacher`, `skill=wh1-dutch-trade`. Assign only the matching case.
- No change to `handbacks.csv:312,329-331`. The existing return days and five-minute warm-up allocations can stand.

For the layer above: The provisional compressed calendar needs the unit-level route identified in the section report. No change to the goals, exit standards or assessment status is needed.

Checked / not checked:

- Day 126 receives the checked wool evidence from `d125.md:56-60,88`. The opening, market repair, financing contrast, permission question, chain defense and E126 are present. Day 127 receives the slip and chain cue at `d127.md:34-38`.
- Day 128 receives the slip and mill feedback at `d128.md:32`. Day 129 receives its exit and paragraph cues at `d129.md:33,39`. The second J attempt is specified at `d129.md:86` and `u09-2/opener.md:28,32`.
- Both days retain their exits at home and on the 45-minute route. Both identify Partners as the first cut. The section opener supplies the reserve-copy route.
- Day-shape reports found no faults on either day. The full lesson check stopped for lack of a writable temporary directory. The course-specific non-print check reported zero failures, and `frame.py check world-history-i` reported zero failures.
- This was the promises-between-pages read. Independent timing, blind solving, rendered print fit and the separate sensitivity read were outside this assignment. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:126": {"courses/world-history-i/u09-1/d126.md": "4b5eab3f3554cf8c"}, "day:world-history-i:128": {"courses/world-history-i/u09-1/d128.md": "c9a83586ad2a7ed5"}} -->
