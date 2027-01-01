STATUS: FAIL
Line: section world-history-i 9.1

## Reader: clock (its own verdict: pass)

I read the complete section plan, all seven non-day pieces, the unit plan and the relevant course rules and data. The section can run with one adult and 30 students if the teacher samples each speaking turn and reserves separate time for scanning. The detailed schedules on days 126 and 128 introduce overruns that need correction before the days advance.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u09-1.md:81,109` | SOFT | timing | Day 127 gives the teacher exactly 30 × 10 = 300 seconds to check risk links during 300 seconds of writing. Including drafts makes this possible, but there is no margin for a late first draft or separate recording. | Have everyone highlight the draft risk link before the writing interval begins. Include moving and marking the private cue within each ten-second visit. |
| `docs/courses/world-history-i/u09-1.md:51` | SOFT | one-adult | Supervised makeup work requires 18 minutes for day 126 and 19 for day 128. The plan gives the duration but leaves the supervised period unspecified. Neither ordinary lesson has that much unused time. | Name an existing supervised makeup period before feedback, keeping the missed sources and folded exit available there. State that these minutes are outside the receiving lesson's repair allocation. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none at the section level.

For the layer above: `docs/courses/world-history-i/scope-and-sequence.md:187-190` proposes folding day 127 into 126 on the approximately 153-day route. The scope explicitly says this route is unverified. `s09.md:54-56` still assigns separate exits and requires the independent risk mark for grouping on 128. Add a timed combined version to the unit plan that identifies the retained source work, independent risk evidence, exits and feedback arrangements. Day 126 already uses all 50 minutes, and removing Partners frees only five. Keep day 127 separate until the combined route is demonstrated.

For the layers below: Both assigned days overrun their opening scans and their Together checks. Day 128 also needs a clearer schedule for checking paragraph verbs. The materials records need the additions specified in the days report.

Checked / not checked:

- Checked all section pieces, including the three source sheets, organizers, record, opener and family note.
- Checked the 50-minute allocations, one-adult observation schedule, repair branches, material quantities, preparation, marking and individual work.
- Checked the 45-minute and home routes against the plan. The course specifies no once-a-week route.
- Ran the course shape command. Mechanical gates, question quality and content verification belong to the other readers under the narrowed assignment.
- No outside sources or prior-review memory used. Timing judgments use the supplied briefing and current repository files.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all seven non-day pieces, the unit plan, the applicable course rules and the relevant data rows. I independently solved the questions for days 126 and 128 and checked the historical sources. The section needs three corrections before its final read. The most consequential is E128, where a historically sound explanation can fail because the question omits requirements in its key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u09-1.md:30`, `items.csv:1031` | FIRM | key | E128 asks why profits cannot establish peaceful trade or universal prosperity. Its key requires monopoly and all three forms of force. A student could correctly explain that forced cultivation produced profits while expelled families lost their homes and rebuilt elsewhere. That answers both questions but misses killing and monopoly, so it cannot receive “has it.” This breaks lessons.txt 41 and 57. The additional requirements originate in `s09.md:56`. | Keep both invented records. Replace the question with “What control did the Dutch seek in Banda? Name three ways Dutch forces harmed Bandanese people. Use both records to explain why rising profits cannot establish peaceful trade or prosperity for everyone, and what rebuilding shows.” Retain the historical requirements and accept equivalent explanations. |
| `courses/world-history-i/u09-1/sources-128.md:10`, `u09-1.md:96`, `items.csv:1144` | FIRM | key | The plan asks students to identify which notice copies the other. The sheet explicitly says that B copies A. The entire required answer in the key is B. Students can obtain that mark without tracing evidence or explaining dependence. This breaks lessons.txt 29, 38 and 55. | Replace the notices with “A. The workshop clerk counted three panes of glass. B. According to the clerk’s morning list, the workshop has three panes of glass.” Ask “Which notice depends on another record? Underline the words that show this. How many independent counts do we have?” Require B, the attribution and one count. |
| `courses/world-history-i/u09-1/sources-128.md:12–16`, `sources.csv:682–683` | FIRM | content | The credited sources do not establish the exact timing of all three actions as printed. [Westfries Museum, 1621](https://pala.westfriesmuseum.nl/1621-2/1621-article/?lang=en) documents killing and deportation during the campaign but dates its explicit account of the enslavement of deported survivors to 1622. [Exploitation](https://pala.westfriesmuseum.nl/exploitatie/exploitation-article/?lang=en) establishes forced plantation labor. The 1621 claim has independent scholarly support, but that evidence is absent from the source register. This breaks lessons.txt 13. | Add [Peter V. Lape, *Political dynamics and religious change in the late pre-colonial Banda Islands*, p. 139](https://faculty.washington.edu/plape/pubs/World%20Archaeology%2032%281%29%202000.pdf#page=2), which explicitly places killing, enslavement and banishment during the 1621 campaign. Credit it alongside the museum histories. Keep the three actions and the date. |
| `courses/world-history-i/u09-1/sources-126.md:10–12` | SOFT | content | The heading “Nutmeg connections” above a two-way arrow between Amsterdam and the Baltic can suggest that nutmeg traveled both ways. The registered evidence supports overlapping commercial networks. [Maddison, chapter 2](https://www.stat.berkeley.edu/users/aldous/157/Papers/world_economy.pdf) distinguishes Baltic shipping from Asian spice commerce. | Label the final connection “Baltic trade in other goods” and retain the two-way arrow. Keep the nutmeg direction distinct. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s09-X128`, replace `stem` with the revised E128 wording above. Retain the existing substantive requirements in `steps`, `answer`, `samples` and the J wrong answer.
- `items.csv`, `s09-P128-2`, replace `stem` with the revised notice question. Set `answer` to “B relies on the clerk’s morning list. Both notices rest on one count.” Set `steps` to “Needed for has it: B, attribution to the clerk’s list and one independent count.” Update the meeting sample accordingly.
- `wrongs.csv`, `s09-P128-2`, retain the reversed-attribution error and change `note` to “B, attribution to the clerk’s list and one independent count.”
- `sources.csv`, add `U9-lape`, kind `reference`, title `Political dynamics and religious change in the late pre-colonial Banda Islands, Eastern Indonesia`, author `Peter V. Lape`, date `2000`, citation `World Archaeology 32(1), p. 139`, URL as linked above, rights `paraphrase only. Original summary, no copied prose.`, difficulty `teacher summary`, why `Killing, enslavement and banishment during the 1621 campaign`, days `128 136`, use `teach`, status `checked: 2026-12-31`.

For the layer above: Revise the question in `docs/courses/world-history-i/s09.md:56` to the E128 wording above. Its current answer requires historical particulars the question leaves unstated. Preserve the requirements of `days.csv:129` and the unit's planned historical content. Add the Lape reference to unit field 10 for the dated claim also used at `s09.md:74,98`.

For the layers below: Day 126 repeats the second-market question for students outside the repair group. Day 128 supplies the retry links and permits a copied independent paragraph. See the days report. Carry the revised notices, historical credit and E128 wording into both classroom and home materials.

Checked / not checked:

- Checked the section's question wording, source sheets, reverse sides, organizers, teacher record, family note, keys and related ledger rows. Read the route drawing directly in its UTF-8 source. There are no additional question figures in the reviewed item rows.
- Verified the interview, fieldwork and community-memory evidence against [Inside Indonesia](https://www.insideindonesia.org/editions/edition-155-jan-mar-2024/interview-muhammad-fadli-a-history-of-the-banda-islands), [The Banda Journal](https://thebandajournal.org/about-us) and [Westfries Museum, Echo](https://pala.westfriesmuseum.nl/echo/echo-article/?lang=en). The sources support the distinction between the photographer's work and community testimony.
- Verified trade and finance against [Museum of American Finance](https://www.moaf.org/exhibits/actien-handel), [Cambridge Companion introduction](https://assets.cambridge.org/97811071/72265/excerpt/9781107172265_excerpt.pdf), [Princeton University Press introduction](https://assets.press.princeton.edu/chapters/i8818.pdf) and Maddison. Checked the supporting art and microscopy material against [Städel Museum](https://amsterdam.staedelmuseum.de/en), [Bluffton University](https://www.bluffton.edu/courses/humanities/art/brq/prot/) and [Oxford History of Science Museum](https://www.hsm.ox.ac.uk/a-history-of-the-microscope-in-ten-objects).
- Verified the separate Atlantic account against the [Rijksmuseum](https://www.rijksmuseum.nl/en/collection/node/The-Dutch-West-India-Company-WIC--6ce37825be4846f6bb3e683aea272840). No historical finding rests on memory. The plan identifies anticipated student errors as memory-based.
- Mechanical checks, timing, handoffs and the complete day 127 lesson were outside this reader's assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, the applicable course rules and ledger rows, and the adjoining pages needed to trace the handoffs. The section preserves the three exit cases and the main sequence of instruction. Two promised teacher resources are missing. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `opener.md:10-14`, `u09-1.md:38-43` | FIRM | lost | `LESSON-DAY.md:32-33` assigns the plain-language error register to the opener. The opener gives a general repair procedure but none of the four planned wrong/right contrasts. A teacher using the opener and day pages loses the section's explicit distinctions between belief and commercial advantage, divided and disappearing loss, interest and material support, and recorded gains and universal benefit. | Add a four-row A/B/C/J table to the opener with each planned contrast, its first teaching day, the evidence to inspect and its receiving repair. Preserve the existing five-minute warm-up and five-minute teaching allocations. |
| `record.md:1-26` | FIRM | lost | `LESSON-DAY.md:244-246` requires a one-page class record alongside an individual anecdotal record. This piece supplies only the individual record. Its header also lacks `stretch`, so the generated record logic at `scripts/lesson.py:3760-3789` selects no unit 9 exit columns. | Supply a private, one-page class register with 30 student rows, one column per unit 9 exit and the three judgment categories. Retain the individual record for detailed evidence. Name both alternatives in the opener and the first day's preparation directions. |
| `u09-1.md:16` | SOFT | handoff | Section 8.4 corrections are described as planned only. The written `d125.md:56-60,88` now supplies both a checked exit and a checked retry. The optional-folder instruction remains useful, but the description of the preceding work is stale. | Describe the checked wool and market attempts and retain a retrieval-only fallback when prior folders are unavailable. |

Counts: 2 FIRM, 1 SOFT

**Data fixes for the lead:** Add the quick class record to the supplies listed in `materials.csv:299`, with the teacher retaining it privately. Keep the current individual record.

**For the layer above:**

- `scope-and-sequence.md:187-190` assigns the approximately 153-day calendar's day 127 work to day 126 and says unit plans check the shorter routes. `s09.md:192-194` provides only the separate-day sequence. Supply a timed combined route preserving the financing, exchange, art, microscopy, risk evidence and both exit goals. Specify the alternative return of E126 and the evidence used for day 128 grouping. Reconcile the conditional route with `handbacks.csv:329-330` before requiring the section to implement it.
- `s09.md:33` says no preceding last-day lesson or Tomorrow line exists. Replace that statement with the actual handoff from `d125.md:88` and `handbacks.csv:312`.
- `source-map.csv:20` promises an ETSU-based conquest treatment incorporating descendants' and Indonesian historians' accounts. `s09.md:169,184` treats the base as reference material and records those community and scholarly sources as unreached. `source-map.csv:88` also describes day 128 as original inquiry. Reconcile the source-map entry with the actual original summaries and identify the outstanding community-source work explicitly. Do not record that work as completed.

**For the layers below:** Days 126 and 128 have missing or inconsistent handoffs, instructional supports and alternative-room directions, detailed in the days report.

**Checked / not checked:**

- Checked all section pieces, all three planned day sequences, the exit wording against `items.csv:1029-1031`, the error register, paper returns, supplies and subsequent uses.
- Verified the saved Banda accounts reach day 134 through `d134.md:15,18,68` and day 137 through `d137.md:25,42`.
- Both dayshape reports had no finding for this section. The frame check returned zero failures. The read-only filtered lesson check returned zero failures for all three days and seven pieces. The repository-wide filtered invocation had not finished. Browser print checks were disabled to prevent file creation.
- This was a promises-and-handoffs read. Independent timing, blind question solving, rendered appearance and external historical verification were outside this reader's assignment. No findings rest on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:9.1": {"courses/world-history-i/u09-1/family.md": "66e81aa0a9de4a7f", "courses/world-history-i/u09-1/opener.md": "481da515545354f0", "courses/world-history-i/u09-1/organizers.md": "6ab1a37938d07e5f", "courses/world-history-i/u09-1/record.md": "e5bffd9a8d1cb941", "courses/world-history-i/u09-1/sources-126.md": "c12636c44b549953", "courses/world-history-i/u09-1/sources-127.md": "75a1a70e1f4b7f42", "courses/world-history-i/u09-1/sources-128.md": "ace7c208acecbceb", "docs/courses/world-history-i/u09-1.md": "02244d7ec08b8e95"}} -->
