STATUS: FAIL
Line: days world-history-ii 50-53

## Reader: clock (its own verdict: fail)

I read days 50, 51, 52 and 53 in order, including their student pages, expanded questions, supporting evidence, home instructions and shorter routes. I traced the work of the teacher, retry writers, secure writers and the remaining students through each part. Day 53 leaves a provable gap during the guided scan. The section report counts the shared feedback conflict and the two day 51 faults at their origin.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u04-4/d053.md:51–55,89` | FIRM | timing | Students already have 120 seconds to trace a change of direction or attention. During the following 30 × 5 = 150-second scan, the only further task is to add a word or line as evidence. A student who has located the feature during the tracing period can add that word or line in 30 seconds or less. That leaves at least 150 − 30 = 120 seconds without assigned work, excluding teacher movement. Together remains nine minutes on both paths. | During the scan have students add the evidence, trace a second shift in the other work and write how the two shifts direct attention differently. Reserve a different detail for the independent response. Keep the scan and correction before independent release. |
| `courses/world-history-ii/u04-4/d050.md:17,28,46,58`, `d051.md:17,28,78`, `d052.md:16,27,43,53`, `d053.md:16,27,43`, `data/plans/world-history-ii/materials.csv:171` | SOFT | other | All four daily headers name a board, but the board and writing implement row ends on day 49. The daily preparation also calls for cutting printed tickets, and the optional day 51 projection route uses a projector. Neither has a corresponding supply entry for these days. The existing paper and reusable routes make this an inventory correction rather than a proven loss of classroom minutes. | Extend the board row through day 53, name the matching writing implement and eraser in the headers, and list the adult cutting tool for printed sets. List the optional projector on day 51 with its existing paper alternative. |
| `courses/world-history-ii/u04-4/d053.md:67–69`, `e53.md:23–27` | SOFT | timing | The four-minute answer interval is tight on the requested read-aloud route. The plan counts 163 evidence words and 24 question words. At an illustrative 120 words per minute, a neutral reading takes about 94 seconds. A 30-word linked response at 15 words per minute takes 120 seconds. That leaves about 26 seconds for the wording clarification, finding dates and checking the response. It can fit. | Give the joined-word clarification during the initial reading and explicitly invite brief linked notes before students begin. Keep the full four minutes and both 30-second paper transitions. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 50 | 0 | 1 |
| 51 | 0 | 0 |
| 52 | 0 | 0 |
| 53 | 1 | 1 |

The shared materials finding is counted once on day 50. The section-level findings affecting these days are not counted again.

Data fixes for the lead: In `data/plans/world-history-ii/materials.csv`, change the `Board and writing implement` row made on day 48 to `used_days=48 49 50 51 52 53` and include the eraser in its note. Add the following two rows.

```csv
Adult scissors,50,50 51 52 53,teacher file,room,For cutting printed half slips before class. Retrieve prepared sets on the reusable route.,no
Projector,51,51,classroom,room,Optional. Show the dated grids in order while students retain both paper grids.,no
```

For the layer above: The section report identifies the shared feedback allocation and the day 51 corrections.

Checked / not checked:

- Checked every full and short part. The printed totals are 50 and 45 minutes respectively on all four days. Home totals are 36, 37, 36 and 36 minutes.
- Checked D/T/L, E/F/P, O/V/W/P and U/G/X repair branches, including the private written alternative, the ten-student correction case and secure writers' work.
- Checked simultaneous turns in 15 pairs, individual alternatives, revision placement, opening folders, exit distribution and collection. The daily marking calculations are 15, 20, 10 and 10 minutes for 30 tickets.
- Verified the named teaching sheets, evidence backs, keys, record sheet and incoming folder pieces against their source files and relevant materials rows. No unsafe student handling was identified.
- The timing calculations use the brief's thresholds and explicitly identified estimates. No classroom trial or printed-layout test was performed. Mechanical checks and the other readers' assignments were excluded as directed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 50 through 53 in order, solved all 21 registered questions and examined the additional return, guided, partner, extension and home prompts. I compared the answers with the student evidence, preceding instruction, separate teacher keys and generated-key criteria. The principal problem is that several `steps` cells make one example compulsory or require an additional response the student was never asked to give. Those cells appear as look-fors in the generated teacher and home views under `scripts/lesson.py:2562–2570,2697–2704`. The separate teacher sheets' general permission to accept other supported answers does not resolve those conflicting instructions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d050.md:40,120`, `items.csv:362` | FIRM | key | `s04-P50w` asks what might remain unchanged after restoring a ruler. Its required criterion specifies existing tax rules. Local boundaries, courts or other laws could also remain unchanged. A student giving one of these answers satisfies the question and misses the printed requirement. This breaks lessons 41 and 57. | Require one plausible feature that could remain unchanged despite the restoration. Keep taxation as a sample. |
| `d050.md:64,126–128`, `items.csv:364` | FIRM | key | `s04-P50b` asks for an observation and a recovery inference. “Broken masonry is visible. Shops might need repairs before customers can enter” supplies both. The key additionally requires the inability to date reopening. That limitation is useful but unasked, particularly on the solo path. | Require one visible obstacle and a plausible, distinguished inference. Put the limitation on dating reopening under `Extra, never required`, or explicitly ask for that limitation on every path. |
| `d050.md:66,132`, `items.csv:402` | FIRM | key | `s04-P50q` asks what work must happen before trade resumes. Its compulsory criterion is clearing or repairing access. Repairing damaged shop buildings so goods can be stored and sold is another supported response to the broad question. | Ask “What work could restore access for customers and deliveries?” Keep the access criterion, or accept any supported necessary repair linked to trade. |
| `d051.md:54,128`, `sources-51.md:46`, `items.csv:403` | SOFT | key | `s04-P51q` says “this route” on a sheet whose last sentence describes the railway. The classroom teacher has just named the orchard road, but the solo front gives no such introduction. The key assumes the road. | Replace the stem with “Who could use the orchard road, and to reach what?” |
| `d051.md:66,132`, `items.csv:366` | FIRM | key | `s04-P51a` requests one difference between proposed and exercised authority. The required answer specifies France and Syria. A student correctly ordering the strips and comparing Jerusalem's proposed international administration with subsequent British administration satisfies the map task. The key would deny that comparison. The sheet itself uses Jerusalem for the return at `sources-51.md:50`. | Require the four ordered actions and any supported comparison between corresponding dated cells. Accept Jerusalem, Damascus or Baghdad when the interpretation respects each legend. Keep Syria as a sample. |
| `d051.md:66,89,134`, `items.csv:367` | FIRM | key | `s04-P51b` requires a later test in its key. The classroom directions supply that task, but the student stem and home instructions only ask for comparison over time. A student can explain both route tradeoffs correctly without proposing a later observation. | Replace the stem with “Compare both routes’ effects on access and grazing over time. How could you test one forecast?” Keep the later test compulsory and accept a relevant observation for either forecast. |
| `d052.md:57,63,127`, `sources-52.md:28–32`, `key-52.md:14`, `items.csv:369` | FIRM | key | `s04-P52a` requires students to complete three columns for each negotiator. The key supplies aims and selected obstacles but omits the proposed means as a distinct requirement. It also makes particular obstacles compulsory. A correct chart proposing compensation, naval limits and a League, with plausible implementation difficulties, need not mention the particular rivalry or contested costs in the sample. This breaks lessons 6 and 41. | Require an evidenced aim, plausible proposed means and possible obstacle for each of the three negotiators, plus the legislature's ability to withhold consent. Print a complete three-column meeting example in the key and data. |
| `d052.md:63,131`, `sources-52.md:18–24`, `items.csv:370` | FIRM | key | `s04-P52b` asks about dispute procedures generally. The required answer specifies arbitration. A student can correctly explain that an investigation cannot protect independence unless governments cooperate with it and act on its findings. The [Covenant, article 12](https://history.state.gov/historicaldocuments/frus1919Parisv13/ch10subch1) and the supplied summary expressly allow that route. | Require a judgment connecting Wilson's protection aim, either documented procedure, and the need for government cooperation. Accept investigation or arbitration. |
| `d052.md:65–67,139`, `items.csv:404` | FIRM | key | `s04-P52q` asks whose action could make the procedure work. “The participating governments” answers it. The required criterion also demands an action. In addition, `sources-52.md:22` already supplies submission of a dispute, which the current criterion can accept without further reasoning. | Ask “Who must act after a decision, and what could they do?” Require member governments and a plausible implementation action such as withdrawing forces in accordance with a ruling. |
| `d053.md:55,61,121`, `sources-53.md:26–28`, `key-53.md:16`, `items.csv:373` | FIRM | key | `s04-P53b` asks how the artist directs attention. The painting alternative accepts a precise account of lines or color. The printed description already gives such an account, so copying the description can satisfy that alternative without explaining attention. The Woolf criterion conversely prescribes a particular movement from petals to earth despite other supported readings. This breaks lessons 4 and 41. | Require a fresh, specific word, movement, color or line and an explanation of how it shifts or directs attention in either work. State that repeating the description alone is insufficient. Give a complete example for each medium. |
| `d053.md:69`, `items.csv:314`, `u04-4.md:49–51` | SOFT | key | `s04-X53` requires a separate statement about the limits of publication dates. A student can establish that the 1913 experiment preceded Versailles and that the 1921 collection continued the experiments, while explaining the excerpt and influenza evidence. That reasoning already demonstrates the chronological distinction without a separate methodological sentence. | Accept the publication distinction when expressed through a correct comparison of the dates. Keep a separate explicit caution as an example of stronger explanation. |

Counts: 9 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 50 | 3 | 0 |
| 51 | 2 | 1 |
| 52 | 3 | 0 |
| 53 | 1 | 1 |

Data fixes for the lead:

Apply the following changes to `data/plans/world-history-ii/items.csv`. Preserve the item IDs, codes and historical demands. Update the corresponding `answer` and meeting `samples` where the revised criteria differ, and increment changed item and day versions under `LESSON-DAY.md` rule 8.

| Item | Exact change |
|---|---|
| `s04-P50w` | `steps` = `Needed for has it: One plausible rule, institution or other feature that could remain unchanged when a ruler returns.` |
| `s04-P50b` | `steps` = `Needed for has it: A visible obstacle and a plausible recovery inference distinguished from the observation. \| Extra, never required: The photograph cannot establish a reopening date.` |
| `s04-P50q` | `stem` = `What work could restore access for customers and deliveries?` Retain the current access criterion. |
| `s04-P51q` | `stem` = `Who could use the orchard road, and to reach what?` |
| `s04-P51a` | `steps` = `Needed for has it: Correct order of the 1916 proposal, 1917 declaration, 1923 republic and 1928 alphabet reform, plus one accurate comparison of proposed and later authority using corresponding map cells.` |
| `s04-P51b` | `stem` = `Compare both routes’ effects on access and grazing over time. How could you test one forecast?` Set `steps` to `Needed for has it: A supported comparison of both routes for cultural access and grazing, plus one relevant later observation that could test a forecast.` |
| `s04-P52a` | `steps` = `Needed for has it: For France, Britain and Wilson, an evidenced aim, a plausible means and a possible obstacle. The legislature could withhold consent to the water agreement.` Use a complete sample with French recovery through compensation limited by ability to pay, British naval security through fleet restrictions limited by enforcement, and Wilson's collective security through a League limited by governments’ willingness to cooperate. Include the water decision. |
| `s04-P52b` | `steps` = `Needed for has it: A judgment connecting Wilson’s protection aim to arbitration or investigation and explaining why governments must cooperate for the procedure to protect states.` |
| `s04-P52q` | `stem` = `Who must act after a decision, and what could they do?` Set `steps` to `Needed for has it: Member governments and a plausible action carrying out the decision.` |
| `s04-P53b` | `steps` = `Needed for has it: A specific fresh detail in either work and an explanation of how it directs or shifts attention. Description alone is insufficient.` |
| `s04-X53` | In `steps`, replace the separate publication-date sentence with `Distinguish the earlier artistic experiment from the later collection, explicitly or through the dated comparison.` |

Keep revised student wording within the course reading allowance by trimming duplicated directions where necessary. No change to `days.csv`, `parts.csv`, `wrongs.csv` or the standards is needed.

For the layer above: none. The unit's intended questions and historical demands can be preserved.

Checked / not checked:

- Checked all 17 registered practice questions and four exits, including each lettered E50 response, both E51 judgments, E52's negotiation and consent reasoning, and E53's two chronologies and literary evidence.
- Checked the additional return, discussion, annotation, partner, extension and home questions against what students have at the point of answering. Checked earlier retrieval instruction on days 6, 9, 28 and 34 and the returned evidence from days 48 and 49.
- For the day 50 repair, checked the [published survivor account](https://genocideeducation.org/resources/survivor_accounts/), [independent historical account](https://encyclopedia.ushmm.org/content/en/article/the-armenian-genocide-1915-16-in-depth) and [Armenian Museum community history](https://www.armenianmuseum.org/history).
- Checked the images, source credits, dated legends, captions, reverse sides, printed cues, teacher models and answer visibility. The source-specific checks and retrieval limits are recorded in the section report.
- The teacher's loom example and the farm exhibit require the same economic reasoning on different cases. The railway and canal likewise require different judgments. I found no additional FIRM giveaway in those transfers.
- No mechanical gate run, timing judgment or handoff verdict under the assigned question-only scope. No unsafe prompt found. No historical finding rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 50 through 53 in full and in order, checked their incoming and outgoing papers against the adjacent day pages, and matched the practice items, exits, repairs and alternative routes to the section plan and CSV records. The classroom returns through day 53 have their named slots. The home collection procedure, day 51 feedback, day 53 comparison and receiving instructions on day 54 still lose explicit promises.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d050.md:84-92`, `d051.md:82-90`, `d052.md:83-91`, `d053.md:77-85` | FIRM | handoff | `s04.md:60`, `days.csv:51-54` and `u04-4.md:84` promise written feedback on the unscored practice before day 56 and collection of practice with the ticket. All four home exits tell the student to return the slip alone for feedback. The independent blocks say to revise without arranging written practice feedback. The next home lesson expects the marked packet, including the practice back that carries the numbered cues. | On all four days direct the student to return both the named practice sheet and the ticket privately. Have the helper mark a practice cue before revision, or have the teacher return the written cue with the practice and provide revision time before its next use. Keep both sources and the marked ticket together through retry. Apply the same collection instruction to the solo route. |
| `d051.md:64-66,132-140` | FIRM | lost | `u04-4.md:126,176` specifically promises checking who exercised authority, the dated change on the map and its significance in the independent note. The day directs students to explain a map entry, then shifts to the railway task while the teacher circles generic evidence cues. It never directs the teacher to check the dated change and its significance. The printed choices can both be used without checking whether the student distinguished proposed from exercised authority. | In the existing five-minute feedback pass, inspect P51a while students work on P51b. Replace the generic cue choices with “Identify the date and governing authority” and “Explain why the change mattered.” Require revision of the map comparison in the existing revision minute. Incorporate the five-stage sequence specified in the section report. |
| `d053.md:63-65` | FIRM | lost | `u04-4.md:171` requires comparison of the two works on color **and** movement. The day permits movement **or** color. Either partner can follow the day exactly without comparing the second feature. The independent item at `items.csv:373` also permits either feature, so it does not restore the missing comparison. | Give the first speaker color and the second movement, each comparing both works. Require both observations in the written alternative. Keep the individual revision and final inquiry revision. |
| `d053.md:101`, `u04-5/d054.md:35,57`, `handbacks.csv:77` | FIRM | handoff | The receiving page loses part of the E53 repair. Day 53 and the ledger specify cue 2 when marked, otherwise cue 1, followed by an evidence check and revision. Day 54 instead directs the group to retry its main gap. A student with N first and M second can repeat N without receiving the promised M repair. The M model stops at 1913 and 1919, omitting the 1921 collection and publication distinction required by `u04-4.md:17,74`. The secure route also omits the locator test expressly required by row 77. | On day 54 use opening cue 1, trace India and China for N, and order 1913, 1919 and 1921 for M, distinguishing publication from origin. Have secure students test a claim with the locator and chronology. In the first five independent minutes direct one minute to cue 2 if marked, otherwise 1, three to writing and one to evidence checking and revision. Preserve this on the short route. |
| `d053.md:111`, `u04-4.md:154` | SOFT | content | The student goal is paraphrased. It retains the pandemic and modernist form but no longer explicitly names global reach and writing as the plan does. Both remain in the actual activities. | Use the plan's student goal verbatim, “I can describe a global pandemic and experiments in art and writing.” |

**Counts:** 4 FIRM, 1 SOFT. The repeated home collection fault is counted once.

| Day | FIRM affecting day | SOFT affecting day |
|---|---:|---:|
| 50 | 1 | 0 |
| 51 | 2 | 0 |
| 52 | 1 | 0 |
| 53 | 3 | 1 |

Day 53 includes its outgoing handoff to day 54. The two section-level findings are counted only in the section report.

**Data fixes for the lead:** None additional. Keep `handbacks.csv:73-77` intact. Row 77 already specifies the missing day 54 procedure. Apply the P51a change listed in the section report.

**For the layer above:** None. The receiving day 54 correction belongs to section 4.5's day page. The directions on day 53 and the handback record already agree.

**Checked / not checked:**

- Matched all 17 practice item IDs and four exit IDs to their day and home references. All 17 private practice answers match their CSV answers after normalizing apostrophes.
- Traced day 49's complete folder and D/T/L repairs into day 50, E/F/P into day 51, O/V/W/P into day 52, U/G/X into day 53 and N/M into day 54. The 1925 field report appears on day 52's return page as promised.
- Checked the five-minute classroom returns and retry locations, folder contents, reserved evidence, record sheets, alternative-room supplies, short-day omissions and retained day 56 material. The E53 evidence travels inside the packet recorded at `materials.csv:174`.
- Both day-shape reports were clean for these days. The course-range lesson check reported zero failures. Its notes about 21 and 64 are informational. The full check could not complete its temporary print step in the sandbox. The frame check passed.
- No independent timing, blind question solve, external fact check or rendered-page review was performed. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:50": {"courses/world-history-ii/u04-4/d050.md": "f93a873c08cadbb8"}, "day:world-history-ii:51": {"courses/world-history-ii/u04-4/d051.md": "6fc82151e656b050"}, "day:world-history-ii:52": {"courses/world-history-ii/u04-4/d052.md": "19a1ee8d4637341a"}, "day:world-history-ii:53": {"courses/world-history-ii/u04-4/d053.md": "4bd00e004388355d"}} -->
