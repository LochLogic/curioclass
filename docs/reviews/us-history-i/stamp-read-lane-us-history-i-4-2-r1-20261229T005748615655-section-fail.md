STATUS: FAIL
Line: section us-history-i 4.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the unit plan, the relevant course rules and the corresponding ledger rows. I tested the schedule for one adult and 30 students. The section needs a timing fix before final reading. Its three-minute survey check assumes that several separate written answers can be inspected in the time allowed for one. The same problem affects both days, including their shorter versions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-2.md:56,72,95`, `opener.md:10`, `sources-55.md:24`, `sources-56.md:16-24` | FIRM | timing | The plan allows 180 seconds to inspect 30 surveys and return them. Day 55 requires checking two written entries, payment and compulsory attendance. Even excluding actual attendance, 30 × 2 × 5 = 300 seconds. Day 56 explicitly requires scanning four settings. Those are separate written entries, each including a method or aim and a decision maker. Even allowing only five seconds per row gives 30 × 4 × 5 = 600 seconds. Neither calculation includes moving, returning papers or giving corrections. Dropping Partners changes neither interval. | Keep the written work. On day 55 reserve six minutes for the two written entries, allowing 12 seconds per desk including handling. Have students complete those entries first and write their cross-panel explanation during the circuit. On day 56 add a short, individually marked classification beside each of the four written rows. Complete the rows during guided instruction. Check two classifications per circuit in two four-minute circuits, allowing eight seconds per desk including handling. Use the independent readiness practice for the first circuit and a separate four-minute writing interval for the second. Preserve the five-minute E55 repair and four-minute menu interval. Revise day 56 to 9, 6, 6, 18, 5 and 6 minutes respectively, with the first five independent minutes explicitly self-directed after the readiness model. Update the opener and both day blocks together. |
| `u04-2.md:92`, `sources-55.md:14-20` | SOFT | one-adult | During the five-minute methods model, the remaining students locate participation evidence on an already familiar survey. The plan allows marking, but gives a quick reader no clear stopping requirement beyond locating evidence. The three relevant panels contain about 176 words. A reader revisiting them at 120 words per minute could finish the search in about 88 seconds, leaving 212 seconds for unspecified annotation. | Direct these students to mark one participant and one limit on what is known in each panel, then write a comparison explaining which claim about participation the evidence cannot support. Keep the original survey in hand. |
| `opener.md:16`, `materials.csv:148-149,203,211,215,218-219` | SOFT | other | The physical pieces exist, but the supply record is incomplete. The private scoring key is recorded per student, the cutter is absent, and neither completed return has a row equivalent to the day 54 return. The reform paper row also leaves its day 56 folder implicit. The printed route remains possible from the day directions. | Correct the material rows listed below. Retain one teacher key and identify the completed two-sided slips as the papers returned, with no additional copies. |

**Counts: 1 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `materials.csv`, `key 4.2` — change `kept_in` to `teacher file` and `per` to `room`. Retain the existing path and identify it as private.
- Add `unit 4 paper cutter,55,55 56,teacher file,room,Teacher use only for stack-cutting the half slips.`
- Add `day 55 return,55,55 56,private folder,student,Completed numbered s04-X55 with ticket-55 4.2 on the reverse. Return both sides privately.`
- Add `day 56 return,56,56 57,private folder,student,Completed numbered s04-X56 with ticket-56 4.2 on the reverse. Return with menu 4.2.`
- `materials.csv`, `reform paper` — append `Start a numbered reform paper folder on day 56 and retain the choice and complete menu.` to `note`.

**For the layer above:** none. The unit plan requires collecting survey evidence during reading. It does not impose the unworkable six-second inspection of several written entries.

**For the layers below:** Correct the survey circuits on both days once at section level. The days report identifies additional problems with the day 55 retrieval checks and partner introduction, day 56 retrieval scan, both guided marking intervals and the no-copy route.

**Checked / not checked:**

- Checked the 50-minute and 45-minute schedules, repair allocations, ability to work concurrently, physical source pieces, previous returns, private record and exit materials.
- Checked the course shape with `scripts/dayshape.py shape --course us-history-i`. The course has a 50-minute block and a 13-minute independent-work floor.
- The 155-day route does not combine either reviewed day with another. There is no once-a-week route for this course.
- Mechanical gates, historical source verification, question quality and general handoff review were outside this reader's narrowed assignment. No external sources or prior-review memory were used. Reading and handling estimates are untested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the section plan, all seven accompanying pieces, the unit plan, the relevant course and ledger entries, and the questions against their historical sources. Both exit tickets use fresh evidence. The section needs corrections to the prerequisite for the revival question, the inquiry requirements, the evidence supplied for Thoreau's reasoning, and the attribution of historical claims before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/us-history-i/u04-2.md:67-69,110` | FIRM | ladder | The plan treats a challenge to established church authority as day 5 retrieval. `u01-2/d005.md:45,57` and `u01-2/sources-5.md:30` taught circulation and disagreement over revivals. They never taught whose religious authority traveling preachers challenged. `ledger.csv:444` requires independent evidence for this review. The first explanation on day 55 comes after P55-3. | Retrieve the previously taught distinction between reaching listeners and winning agreement. Then give a short attributed account of itinerants urging listeners to leave their usual ministers before asking whose authority this could challenge. [Timothy Hall's history of the religious public sphere](https://revolution.h-net.msu.edu/essays/hall.html) supplies that evidence. Update the section opening, day and ledger together. |
| `courses/us-history-i/u04-2/menu.md:10` | FIRM | lost | Option a drops the second question in `s04.md:116`, asking why people responded differently. Naming supporters and opponents in both regions can satisfy this menu without explaining their different responses. The complete option is required by `s04.md:112,122` and `days.csv:57`. | Restore the complete option a question from `s04.md:116`, including why people responded differently. Keep both figures' motives and tactics, regional support and resistance, and the women's rights connection. |
| `docs/courses/us-history-i/u04-2.md:26,106` | FIRM | key | The written E56 prompt asks for a chosen reform question using the new lead. Its answer requires a link to a second reform. A question about which organizations subscribed to a school publication could use lead c and answer the printed prompt without meeting the key. `items.csv:524` already asks for the connection explicitly. | Replace the section's E56 prompt with the actual `s04-X56` stem from `items.csv:524`. Keep the setting, supporting detail, investigable question, second reform and chosen lead explicit. |
| `courses/us-history-i/u04-2/sources-56.md:26` | FIRM | content | `u04-2.md:94` requires a passage on conscience from which readers mark the author's reason. The sole Thoreau quotation reports nonpayment. The preceding editorial sentence supplies the entire keyed reason for P56-2. Students can mark that sentence without encountering Thoreau's reasoning. | Replace the explanatory answer with a short, glossed passage from [Thoreau's essay](https://www.gutenberg.org/cache/epub/71/pg71-images.html), using his discussion of tax refusal, state violence and slavery. Retain the nonpayment evidence. Ask students to mark the words explaining his objection and accept accurately supported reasons from the selected passage. |
| `courses/us-history-i/u04-2/sources-55.md:12,18` | FIRM | content | The named references do not support the full claims attributed to them. [Boston University's guide](https://blogs.bu.edu/guidedhistory/historians-craft/isaiah-dicker/) dates the first revival but discusses the shift in religious authority in its later historical context. [The Seneca Falls account](https://www.nps.gov/places/womensrights.htm) and [US History 13.5](https://openstax.org/books/us-history/pages/13-5-womens-rights) establish public advocacy and abolitionist organizing, without establishing the asserted causal link between wider education and public speaking. This breaks `lessons.txt` rule 13. | Attribute the first revival claim to Hall's account above. Ground the education link in a particular documented case, such as Lucy Stone developing her speaking skills at college and subsequently lecturing against slavery. Add [the National Park Service's Lucy Stone account](https://www.nps.gov/articles/000/places-of-lucy-stone.htm) to the source ledger and credit it on the panel. |
| `courses/us-history-i/u04-2/sources-56.md:14` | FIRM | content | The paragraph credits Gallaudet University and the National Park Service for the whole institutional summary. None of its corresponding rows `U4CLERK0`, `U4DEAF1` or `U4DEAF2` documents Dix's 1843 memorial. The claim has a suitable source in `U4DIX0`, but the printed attribution gives students the wrong provenance. | Split the attribution before the Dix sentence and name [Dix's 1843 memorial](https://www.teachushistory.org/second-great-awakening-age-reform/resources/memorial-legislature-massachusetts). Distinguish her appeal for improved treatment from the documented conditions of confinement. |
| `data/plans/us-history-i/materials.csv:203` | SOFT | key | The private scoring notes are recorded as one per student in a private folder. `key.md:7`, `opener.md:16` and both teacher pages explicitly keep them private, so I have not counted an actual answer disclosure. | Set `kept_in` to `teacher file` and `per` to `room`, matching the private key for section 4.1. |
| `data/plans/us-history-i/sources.csv:316,369` | SOFT | content | The original texts support the uses, but the assigned days omit the actual appearances of Garrison on day 56 and Douglass's Nantucket account on day 55. Neither passage is the reserved day 70 employment excerpt. | Add day 56 to `U4LIB0` and day 55 to `U4FD`. Identify the teaching selection as the Nantucket convention passage in chapter XI, preserving the separate reservation of the employment passage. |

Counts: 6 FIRM, 2 SOFT

Data fixes for the lead:

- `ledger.csv:444` should describe day 5 as retrieval of revival circulation and divided responses, with the challenge to established church authority introduced from evidence on day 55.
- Add `U4FIRST0` to `sources.csv`, secondary, Timothy D. Hall, [The American Revolution and the Religious Public Sphere](https://revolution.h-net.msu.edu/essays/hall.html), day 55, `teach`, paraphrase only.
- Add `U4STONE0` to `sources.csv`, secondary, National Park Service, [Places of Lucy Stone](https://www.nps.gov/articles/000/places-of-lucy-stone.htm), day 55, `teach`, paraphrase only.
- `U4LIB0.days` → `55 56 61 65`. `U4FD.days` → `55 62 63 65 68 70`. Preserve the restriction on the day 70 passage.
- `materials.csv:203`, `key 4.2` → `kept_in=teacher file`, `per=room`.
- Revise `s04-P56-2` to refer to the reasoning in the replacement passage. Keep its key tied to what that passage actually says.

For the layer above: none. The unit plan supplies the complete inquiry requirements and allows the prerequisite to be taught in the section.

For the layers below: the day-level findings below concern the schooling answers, the readiness and participation keys, the modeled abolitionist matches and the independent setting and writer organizer. The day 5 prerequisite and Thoreau passage are counted above only.

Checked / not checked:

- Checked the section plan and all seven pieces in full against the unit plan, relevant course rules and targeted ledger rows. Checked all five inquiry options against `s04.md:116-120`.
- Verified the historical wording against [Douglass's Narrative](https://www.gutenberg.org/cache/epub/23/pg23-images.html), the [Declaration of Sentiments](https://home.nps.gov/common/uploads/teachers/lessonplans/Declaration%20of%20Sentiments.pdf#page=1), [Clerc's Hartford address](https://www.laurentclerc.org/general-8-5) and [Thoreau's essay](https://www.gutenberg.org/cache/epub/71/pg71-images.html).
- Checked the institutional distinctions against [Gallaudet's account of Clerc](https://gallaudet.edu/museum/exhibits/history-through-deaf-eyes/formation-of-a-community/a-language-shared-by-hand-and-heart-laurent-clerc-brings-sign-language-from-paris/), [National Park Service educational history](https://www.nps.gov/articles/disabilityhistoryedreform.htm) and [its account of Howe](https://www.nps.gov/people/samuel-gridley-howe.htm).
- No drawings or figure references occur in these pieces. No safety exception found. The anticipated student errors are explicitly from memory in the plan. No historical finding above rests on memory.
- Mechanical checks, timing, general engine compliance and handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing handoffs. The survey sequence and research milestones are largely intact. The section is not ready for final read. Its repair instructions leave unresolved errors without a second attempt, several promised source and research requirements disappear in the pieces, and the materials ledger contradicts the private handling of the scoring key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-2.md:31,35–44,56,95; opener.md:16 | FIRM | handoff | The plan assigns additional errors to parallel written rows without supplying those rows or reserving a second attempt. On day 56, Q and O share one contrast with AA and F. On day 57, G, J, U and V share another. `handbacks.csv:148–149` budgets five minutes apiece, and `d057.md:54` explicitly asks each writer to revise **one** link. A student missing both parts of X56 can leave one unrepaired. Neither handoff names a second attempt following a failed repair. This breaks lessons 21 and 44 and the brief's separate-repair requirement. | Replace the generic shared contrast with separately labeled responses for each applicable letter. Specify which survey marks trigger AA, F, J and U independently of ticket performance. Give each unresolved letter a named second attempt with fresh evidence, its own minutes and a receiving instruction. Carry those allocations through the opener, receiving days and handback rows. |
| u04-2.md:14,24–27,92–97; s04.md:51–54 | FIRM | lost | The unit explicitly requires readiness gaps to be rechecked in exits. The section correctly schedules the methods model, practice and Garrison retry, but X56 checks institutional identification and a research question. Neither exit rechecks the repaired abolitionist method. The rights repair goes forward without an exit recheck being specified. | Preserve X55 and X56. Add a separate brief, individually answered methods recheck at the end of day 56, with a fresh example and an item row. Route the equivalent rights recheck to day 57 and name the follow-up for either remaining miss. Allocate the rechecks explicitly without displacing the existing exits. |
| u04-2.md:71,114; sources-55.md:14–18; sources-56.md:12,26 | FIRM | lost | The section promises a glossed original of about 100 words read aloud. The unit specifies glossed originals of 100 to 200 words at `s04.md:244`. The longest quotation on day 55 is 31 words and on day 56 is 16. Day 55 also promises a Black abolitionist appeal beside an organizing account. Douglass's recollection describes being encouraged to speak, without presenting the promised appeal. | Supply a coherent, glossed original of approximately 100 words on each day, read aloud before independent use. On day 55 include the abolitionist argument alongside organizing evidence. On day 56 preserve Clerc before the institutional account. Update the source records and reading directions, maintaining the independent-reading allowance and the reserved assessment passages. |
| u04-2.md:24,26; ticket-55.md:10; ticket-56.md:10–22 | FIRM | content | The notices and leads are correctly labeled invented, but `s04.md:215` requires teacher-made records to carry the label with their cited basis. Neither ticket identifies a basis for its constructed records. | Add a concise, accurate “Invented for practice, based on …” credit to each constructed historical record, identifying its actual supporting source. Carry the credits into the relevant source rows and retain the spoken warning. |
| menu.md:10; u04-2.md:26,95; s04.md:112–116 | FIRM | lost | The unit's option a asks why people responded differently to Douglass and Truth. The menu asks how the two built opposition and lists supporters and opponents. A student can follow that printed checklist by identifying the groups without explaining their differing responses. The same omission appears in `u04-5.md:56`. | Restore “and why did people respond differently?” to option a. Require an explanation of the contrasting regional responses in the checklist. Synchronize the retained menu and section 4.5 option without removing either person's motives, tactics or the women's rights connection. |
| u04-2.md:26,106; items.csv:524; key.md:17–21 | FIRM | key | The section's quoted X56 question asks for a chosen question using the lead. The actual item explicitly requires linking the chosen reform to another reform, and the key requires that connection. A teacher using the plan's complete quoted prompt could omit a scored requirement. | Replace the quoted X56 prompt in the plan with the complete `s04-X56` stem from `items.csv:524`. Retain the existing requirement for an identifiable second reform and evidence from the lead. |
| materials.csv:203; key.md:7; opener.md:16 | FIRM | handoff | The private scoring key is marked `audience: teacher`, and the opener requires it to remain private. The materials row specifies `per=student` and `kept_in=private folder`, the same allocation used for student papers. Following that inventory would prepare a scoring key for every student. | Change `key 4.2` to `per=room`, `kept_in=teacher file`. Retain a single private teacher copy for days 55 and 56. |
| u04-2.md:31,56 | FIRM | handoff | “Above ten” and “more than ten” contradict `UNIT-PLAN.md:114`, `s04.md:47` and `opener.md:16`. In a class of 24, nine misses trigger whole-class repair under the governing rule but small-group repair under this plan. | Replace both fixed thresholds with “more than a third of the class,” applied separately to each point. |
| sources-55.md:14; sources-56.md:10; sources.csv:316,369 | SOFT | other | The source ledger omits day 55 from the Douglass *Narrative* row and day 56 from the Garrison row. Both works are identifiable, and the excerpts can be traced, but the day assignments do not follow the actual sheets. | Add day 55 to `U4FD` with the Nantucket selection identified separately from the reserved passage. Add day 56 to `U4LIB0`. |
| u04-2.md:48 | SOFT | other | “Remove the first example” does not identify the example or the physical record from which it is removed. Neither day identifies a first completed example on the retained timeline. | Identify the exact model mark to withdraw and the point of withdrawal, or state that the timeline is retained without a completed example. |
| u04-2.md:72–73; s04.md:160 | SOFT | handoff | The unit's practice description puts the three-strand organizer survey in small groups. The section instead assigns independent coverage and a paired comparison of two adjacent reform links. The required survey breadth survives. | Name a brief comparison of the three organizer panels within the existing Partners interval, retaining the independent first reading and the optional nature of the comparison. |

Counts: **8 FIRM, 3 SOFT**

**Data fixes for the lead**

- `materials.csv:203`, `key 4.2`. Set `kept_in=teacher file` and `per=room`. Keep `used_days=55 56`.
- `sources.csv:369`, `U4FD`. Set `days=55 62 63 65 68 70`. Identify the Nantucket convention selection in the note and preserve the separate reservation of `70A`.
- `sources.csv:316`, `U4LIB0`. Set `days=55 56 61 65`.
- `handbacks.csv:148–149`. Replace the generic combined-contrast notes with the separate error responses, their exact first and second attempt allocations, and the receiving parts established in the fix. Keep the private opening returns. Do not enter additional minutes against an already occupied interval.
- Add item and wrong-answer rows for the new readiness rechecks and the missing letter-specific responses. Record the actual source bases for the constructed notices and leads.

**For the layer above**

`days.csv:56–57` overstates what the exits demonstrate. `data/plans/README.md:64–76` makes each `shows` assignment a claim that the named item asks for that goal component. X55 does not ask about all three survey strands, and X56 does not ask about the Transcendentalists. The unit explicitly gives that breadth to the organizers and common assessment at `s04.md:126,134–135`.

Preserve the goals and redistribute the existing `shows` phrases as follows, splitting the first day 55 phrase at the start of the survey.

- Day 55, religious and educational roots of reform, `s04-X55 s04-E10`.
- Day 55, abolition, `s04-E11`.
- Day 55, women's rights and Seneca Falls, `s04-E12`.
- Day 55, public schooling and publishing, `s04-E13`.
- Day 56, disability education and asylum reform, `s04-X56 s04-E14`.
- Day 56, Transcendentalists, `s04-E15`.
- Day 56, reform choice and research question, `s04-X56 s04-E18`.

Section 4.5's option a at `u04-5.md:56` also needs the response explanation required by `s04.md:116`. Its omission is counted once with the menu finding.

**For the layers below**

Day 55 loses the specified E/P retry procedure. Day 56 loses the missing-voice question and the full sentence frame. Both days need a usable individual paper alternative and explicit home materials. The receiving pages must implement the distinct repair and retry routes above. See the days report.

**Checked / not checked**

- Read the entire section plan, opener, menu, private key, both surveys, both ticket evidence sheets, unit plan, required rules and relevant course records.
- Traced the readiness questions, migration return, five reform options, survey checks, exit returns, research folder, day 61 source selection and both submission calendars.
- Both verbose `dayshape.py` reports identified faults only in Unit 5. No section 4.2 fault appeared.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check us-history-i` returned zero failures. The course checker with printing disabled returned zero failures on all seven pieces and both days.
- Verified the source identities against [Frederick Douglass's 1845 Narrative](https://www.gutenberg.org/files/23/23-h/23-h.htm) and [William Lloyd Garrison's 1831 “To the Public”](https://hd.housedivided.dickinson.edu/index.php/node/9620). No independent certification of the remaining historical sources or sensitivity study was attempted. No finding rests on memory.
- Print rendering, full timing feasibility and independent question solving were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:4.2": {"courses/us-history-i/u04-2/key.md": "5319c8f09e448fd2", "courses/us-history-i/u04-2/menu.md": "fad71b2c8d10d438", "courses/us-history-i/u04-2/opener.md": "763d94df18c91012", "courses/us-history-i/u04-2/sources-55.md": "53f73e4c91818131", "courses/us-history-i/u04-2/sources-56.md": "e30d96cd4413e7e2", "courses/us-history-i/u04-2/ticket-55.md": "301594466f41c947", "courses/us-history-i/u04-2/ticket-56.md": "433fdf6deea582d8", "docs/courses/us-history-i/u04-2.md": "edb956d0e006660d"}} -->
