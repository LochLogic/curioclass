STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 87-91

I read all five day files in order, resolved their practice and exit items against the ledgers and supporting pieces, and checked the incoming day 86 and outgoing day 92 handoffs. All five days have the correct engine order, visible retrieval, an actionable whole-class check and sufficient scheduled independent work. The remaining FIRM is the makeup route, which does not consistently protect an unfinished exit from the class's simultaneous feedback.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d088.md:31–33`, `d089.md:31–33`, `d090.md:32–34`, `d091.md:31–33` | FIRM | handoff | Section plan line 70 and `lessons.txt:90` require completion of a missing slip before feedback. The quiet-desk writer starts after the first distribution minute and needs five minutes, finishing at 6:00. On 89 the shared check starts at 5:00, after two minutes correcting and two testing. Day 90 likewise starts checking at 5:00, including the voting distinction being made up. Day 91 reads the repair branches aloud from the outset, including the selection distinction and a use for written rules asked on E90. Day 88 confirms the political comparison at 5:50. A quiet desk in the same room does not prevent hearing these answers. The 45-minute route has the identical opening. | Keep the five-minute makeup slot. When someone owes a slip, issue the previous blank case and slip privately, withhold their returned work and current repair sheet, and give the class written correction directions and individual checks under covers. Hold spoken answers and the shared verification until the writer has closed the slip. Use the first review minute for the spoken check, followed by four minutes of the planned retry. Retain the small-group check and thirteen solo minutes. Name the spare blank materials on each receiving day. |
| `d087.md:53–57` | SOFT | one-adult | The teacher's two independent-work scans occupy exactly four and five minutes, respectively. The second begins while some students are still finishing the dated-link response. The printed student directions do not explicitly tell early writers to leave that response visible for inspection. | Add a short student direction to leave the dated-link sheet visible, move completed responses to the desk edge and start the notebook comparison immediately. Scan completed responses first. |
| `d088.md:14,65,94`, `materials.csv:233` | SOFT | handoff | The day correctly calls for the returned Work 87 map, but its materials row omits day 88. Dropping Partners also removes the day's only explicit return to the Spain-to-Black-Sea range. Day 87 taught the range, so this is a weak return rather than a missing first lesson. | Add 88 to the Work 87 usage row. On the short route, use the first minute of the existing five-minute map annotation task to locate the two ends of the settlement range on Work 87 before turning to the port map. |
| `d089.md:59–63` | SOFT | timing | The six-minute eligibility task includes making twelve group-by-activity entries and writing a judgment. The five-minute teacher scan starts after only one minute of that task. At ten seconds per student, checking all thirty uses all 300 seconds. A completed judgment is unlikely to be available for every early check. | Tell students to enter one exclusion and their activity judgment first. Check those two features while students finish the remaining classifications. Retain the partner verification of the complete sort. |
| `d090.md:44,99` | SOFT | content | The model accurately defines perspective as a person's point of view. Words and supports gives the earlier routine “two sides of one event” without distinguishing the routine from the definition. A source can express a perspective even when no second account survives. | Say “Review our earlier routine of comparing two accounts. A perspective is a person's point of view. A single surviving account has one too.” |
| `d091.md:33,114–123` | SOFT | other | Secure writers compare a general's election with an officer draw, substantially the same task as the Election repair row. The new clue is available, but the teacher does not clearly assign secure writers the whole five-minute sequence. | Assign secure writers both the election comparison and the random-token case, followed by a written explanation of how the two selection methods distribute access. Have them check against the selection note. |

Counts: 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 87 | 0 | 1 |
| 88 | 1 | 1 |
| 89 | 0 | 1 |
| 90 | 0 | 1 |
| 91 | 0 | 1 |

The shared makeup fault is counted once, where it first occurs on day 88. It requires correction on all four receiving days.

**Data fixes for the lead**

- `materials.csv:233`, material `Work 87`, change `used_days` from `87 89 98` to `87 88 89 98`.
- For `Case 87`, `Case 88`, `Case 89` and `Case 90`, extend `used_days` to `87 88`, `88 89`, `89 90` and `90 91` respectively. Add “Retain an unused backed slip for anyone owing the exit, before feedback” to each note.
- Keep the existing five-minute `handbacks.csv` allocations. The makeup correction changes the sequence of feedback within those minutes.

**For the layer above**

The section report gives the source correction and the day 87, 88 and 90 goal-to-item trace changes. No additional change to the goals or unit assessment is required by the day findings.

**Checked / not checked**

- `dayshape.py shape` confirmed the `sources` engine for all five days and a thirteen-minute independent floor. Both verbose reports returned zero off-engine days or plans. `frame.py check` returned zero failures.
- The filtered `lesson.py check` stopped with `FileNotFoundError` because no writable temporary directory was available. Direct read-only `check_day`, `check_piece` and additional lesson gates returned zero FAILs across all 18 files. Three informational notes concerned the kit number 21 on days 87, 88 and 91. Physical pagination and slip printing remain unverified.
- Every day totals 8 + 9 + 5 + 18 + 5 + 5 = 50 minutes. Removing Partners leaves 45. The five-minute coaching group leaves thirteen minutes alone. Fifteen concurrent pairs use two minutes for reciprocal turns and three for verification and recording. The home routes each total forty minutes.
- Ordinary marking is 30 × 20 seconds = 10 minutes. Day 90 is 30 × 40 seconds = 20 minutes, with the additional time explained. Preparation is scheduled as six minutes copying and three cutting and stacking. Actual copier speed and classroom pacing were not tested.
- Using `lesson.words()` with the printed prompts, student pages, work sheets and exit cases gives approximately 316, 300, 325, 312 and 335 words respectively before excluding aloud-only text. These are within the 400-word course limit. Earlier material reused for a particular map or passage was checked separately.
- The opener and days 88–89 provide warnings, written alternatives, pauses and responses to slurs. The work requires no enactment of slavery or exclusion and no personal disclosures. The geographical and labor claims were checked against [Corinth](https://www.worldhistory.org/Corinth/), [the Eurotas route](https://culture.gr/DocLib/en_route.pdf), [Gythio](https://www.visitgreece.gr/en/mainland/Peloponnese/Gythio), [Sparta](https://www.worldhistory.org/Sparta/), [Hodkinson and Hall](https://edithhall.co.uk/wp-content/uploads/2023/03/ancient-slavery-and-abolition.pdf) and [Western Civilization, chapter 3](https://content.ctcd.edu/courses/hist2311/m21/ebook/hist2311_ch03.pdf).
- Day 86 returns its own exit and preserves the historical opening. Day 92 receives both day 91 papers and provides duty and decision-maker repairs. Later day 98 and 99 obligations were checked against their plans, without assuming unwritten days have delivered them.

**Individual exit checks**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| `s08-X87` | `d087.md:39–55`, `work-87.md:11–23` teach symbols, chronological reach and the limits of political inference. | Checked the hook, marsh model, route map, dated accounts, student frames and both `case-87.md` panels. The later map adds eastern marks. Neither map establishes common government. No complete answer supplied. The reverse layout needs the section-level fix. |
| `s08-X88` | `d088.md:43–59`, `work-88.md:15–31` teach land pressure, commerce, movement and exchange with existing inhabitants. | Checked both maps, the sea-route and valley examples, the Emporion account, partner prompt and `case-88.md:11`. The dispatch supplies evidence. Students must connect the two motives to an exchange. No matching dispatch or completed inference appears earlier. |
| `s08-X89` | `d089.md:43–61`, `work-89.md:15–25` teach self-government, territory, recognized membership, exclusions and activities. | Checked the speech, participation note, membership history, invented voter profiles, team case and `case-89.md:11–15`. The dispute cards and repairer require application. The practice materials are closed. The scoring rule accepts two eligible activities. |
| `s08-X90` | `d090.md:44–60`, `work-90.md:11–23` teach both reformers, the council and assembly, lots, and the purpose of a record. | Checked the reform notes, fountain and stair examples, institutional procedures, student frame and `case-90.md:11–25`. The strip supplies names and order, as the plan requires. Students supply the six substantive entries independently. No completed strip appears in instruction. |
| `s08-X91` | `d090.md:46`, `d091.md:43–57`, `work-91.md:13–23` teach accountability, direct decisions, elected delegates and influence without a vote. | Checked the contest code, district notice, minutes, Athenian note, seating proposal and `case-91.md:11`. The permit breach is new. The case identifies the systems but leaves the legal objection and final decision makers for students to explain. |

The ordinary exits have teaching support and no direct same-question giveaway. The makeup finding concerns the following day's exposure to feedback. Historical checks above use the linked sources. Classroom timing judgments are estimates, and no FIRM rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:87": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d087.md": "210e29bebde63b8c"}, "day:world-geography-and-ancient-civilizations-ii:88": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d088.md": "47a703c338a177bb"}, "day:world-geography-and-ancient-civilizations-ii:89": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d089.md": "367364327979474f"}, "day:world-geography-and-ancient-civilizations-ii:90": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d090.md": "bcc9c0dc7169e1be"}, "day:world-geography-and-ancient-civilizations-ii:91": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/d091.md": "2cda6f77fd580460"}} -->
