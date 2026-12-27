STATUS: FAIL
Line: section computer-science-grade-2 5.1

I read the complete section plan, all 23 non-day pieces, the unit plan, the relevant course records and the five day pages for consistency. The historical evidence, assessment keys and independent response arrangements generally hold up. One FIRM remains in the day 32 retry instructions. The section needs a correction before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:189, 104; opener.md:27 | FIRM | content | The four minutes for R2 explicitly include collection. R3 immediately requires the badges printed on the reverse of that same sheet. This contradicts the paper order in the opener and `materials.csv:105`. A child assigned both retries loses the remaining task when the sheet is collected. | Replace “including collection” with “including folding Retry under to reveal Badges.” Keep the sheet with each child through R3. Collect it during the existing four-minute clean-up, as `d032.md:60–70` already does. |
| u05-1.md:171–175 | SOFT | timing | The section gives the shorter settling time but leaves the remaining day 31 parts at their full lengths. Following those local instructions gives 2 + 10 + 17 = 29 minutes. The unit plan at `s05.md:51` and the receiving day at `d031.md:76` already supply the workable shorter path. | State the complete 25-minute path here. Use 2 minutes to settle, 10 for paper, 1 for job directions, 7 for independent drawing, 4 for partner talk and four concurrent private turns, and 1 to collect. |
| u05-1.md:143–146; lanes.md:7; views.md:18–22 | SOFT | content | The exhibit strip directs the adult to mixed evidence labels in Views. Views contains the teaching narratives and tracing instructions, without a separate mixed list. The day gives the intended order, so the teacher can recover it, but reading the whole teaching text again would supply more help than intended. | Add a short adult-only exhibit list in Views in the order braille, Wari, Tupicocha, abacus, Inka. Give the evidence labels alone. Keep the worked strip and tracing instructions covered. |
| u05-1.md:144–146 | SOFT | ladder | The day 29 goal includes saying whom each of the three tools helped. Each child supplies three use icons, explains one partner case and compares two exit cases. The partner case can duplicate an exit case, leaving one user unmentioned. The pictured use work still provides evidence across all three tools. | During Together, have every child indicate the user as well as the use for each tool. During Partners, ask the driver to name the person helped when explaining the use. |
| u05-1.md:213–218 | SOFT | other | The section describes units 3 and 4 as planned only. The current course ledger records the repeat block, step-card, tally and data-table as written, and the corresponding day files exist. The supplied retrieval supports make the lessons usable despite the stale description. | Remove the claims that units 3 and 4 are planned only. Retain the picture supports and demonstrations for retrieval. |

Counts: 1 FIRM, 4 SOFT.

Data fixes for the lead: none. The retry-sheet materials row already specifies the correct arrangement.

For the layer above: none.

For the layers below: none. The day 32 page already keeps the retry sheet through the badge work. The day 31 page already provides the complete shorter sitting.

## Checked / not checked

- Read `lessons.txt` first, the specified engine and planning rules, DEFAULTS, the relevant frame and scope lines, unit 5, section 5.1, all its pieces and the applicable CSV rows.
- Both requested `dayshape.py report` runs identified only days 8 and 9 in section 2.1. No section 5.1 finding.
- The normal filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. With Chrome printing disabled, all five target days reported zero failures. Direct read-only `check_piece` and `new_piece_gates` checks returned zero failures for all 23 pieces. The repository-wide rerun had not finished at reporting time. Print pagination remains unchecked.
- `python -X utf8 scripts/frame.py check computer-science-grade-2` returned zero failures.
- Checked the engine order, retrieval, visible responses and teacher moves, independent work, repairs and handoffs. Days 28–30 total 3 + 5 + 3 + 8 + 3 + 8 = 30 minutes. Their short paths total 3 + 3 + 3 + 8 + 8 = 25. Day 31 totals 3 + 10 + 17 = 30. Day 32 totals 3 + 5 + 3 + 12 + 3 + 4 = 30, with 3 + 5 + 12 + 1 + 4 = 25 on the short path.
- Checked one-adult capacity. Fifteen simultaneous pairs take 90 seconds for two 45-second turns. Day 31's 30 × 12-second scans take six of seven drawing minutes. Seven private turns take seven minutes, four on the short path. Day 32's five private turns take five minutes. These are planning calculations, not classroom observations.
- Inspected every supplied SVG for factual content, labels, relationships and possible answer disclosure. Checked the English and Spanish family note, private record, teacher key, access arrangements and paper safety. No independent reading is required. I did not judge artistic finish.

### Exit and assessment evidence

| Question | Teaching evidence in u05-1.md | Answer exposure checked |
|---|---|---|
| E28a | 125–128, trace an action to its observable result | Gate shows the change and entries. Needs remain hidden until the independent interpretation. |
| E28b | 126–128, match a machine to the problem it solves | Pool choices appear after the first response. That response is required for credit. |
| E28c | 127–128, distinguish a machine from its user | Neither pool sheet supplies a user. |
| E29a | 142–145, trace, fit and check historical bands | Messages and Periods are hidden. The exhibit supplies dates and blank lanes. See the evidence-label SOFT above. |
| E29b | 142–145, calculation, records and reading by touch | Visitors supplies the people and tools. The comparison requires their uses. |
| E30 interest | 158–160, connect an interest to work | Pick offers independent choices. |
| E30 worker | 158–161, test linked job chains | The new workers are shuffled. No completed chains remain. |
| E30 drawing and telling | 158–161, identify what computing changes in the work | Pick supplies roles without worked computing actions. |
| E1a | 126–128, infer a machine's purpose | Parcel building supplies three reusable needs without completed links. |
| E1b | 127–128, identify the particular result a machine provides | The scale and the address distractor are separate. The first match does not eliminate either choice. |
| E2a | 142–145, represent an interval using evidence | Dates supplies the historical evidence. Two workers supplies the unmarked strip. |
| E2b | 128, 142–144 and 160, interpret coded information and marks | The punched position is the evidence to read. The machine's age label stays covered until the response is secured. |
| E2c | 125–128, 142 and 158–160, explain a tool's result for its user | The changing total is visible without a sentence giving its interpretation. |
| E3a | 158–162, choose an interest | Both job sheets allow an independent choice. |
| E3b | 158–162, connect a worker with an interest | Both layouts separate and reorder the pictures. |
| E3c | 158–162, supply a specific computing action | Neither layout shows a completed computing action. The child must supply it. |
| R1a and R1b | 126–128 and 187, distinguish a device's purpose from its setting | Retry gives independent menus for both machines. |
| R2a | 142–145 and 187, mark both ends of a span | The holder card supplies two reported years and an empty lane. |
| R2b | 160 and 187, interpret a meaningful mark and a single response | The clerk's marked column supplies evidence for the child to read. |
| R2c | 127–128 and 187, distinguish gathering information from help in counting | The holder picture supplies the arrangement of sheets. The benefit must be inferred. |
| R3a, R3b and R3c | 158–162 and 187, choose, reconnect and describe a worker's action | Badges separates the interest, replacement worker and blank action. The first choice is preserved before assistance. The collection conflict is recorded above. |
| E32 | 126–128 and 187, connect a tool, user and action | The closing frame is blank. Repair examples are covered before independent work. |

### Outside sources checked

- Crossing indications and accessible cues agree with the [Federal Highway Administration's signal rules](https://highways.dot.gov/media/111811#page=76) and [U.S. Access Board pedestrian guidelines](https://www.access-board.gov/prowag/preamble.html).
- The abacus example, continued use and differing forms are supported by the [Computer History Museum](https://www.computerhistory.org/revolution/analog-digital/1/1) and [Spurlock Museum](https://www.spurlock.illinois.edu/pdf/educators/borrow-objects/aas-china/abacus-and-coins-information-sheet.pdf#page=1).
- The separate Andean evidence is supported by the [Museo de Arte de Lima exhibition account](https://mali.pe/es/2020/10/29/el-mali-inicia-su-reapertura-saludable-y-presenta-las-exposiciones-khipus-nuestra-historia-en-nudos-y-flavia-gandolfo-de-un-punto-a-otra/), its [Wari object description](https://mali.pe/es/2021/11/12/peru-un-viaje-en-el-tiempo-cuenta-con-15-piezas-que-fueron-enviadas-por-el-mali-conocelas/), the [Maxwell Museum's account of Inka record keepers](https://maxwellmuseum.unm.edu/maxwell-at-home/objects/object-monday-inka-khipu) and [Peru's 2019 Resolution 236, page 12](https://www.leyes.congreso.gob.pe/Documentos/2016_2021/Boletin_de_Normas_Legales/NL20191220.pdf#page=12).
- Braille's development and preparation of reading material are supported by the Library of Congress [historical overview](https://www.loc.gov/exhibits/louis-braille/overview.html) and [transcriber resources](https://www.loc.gov/nls/services-and-resources/informational-publications/braille-resources-for-transcribers-and-teachers-of-braille/).
- The Census Bureau's [2020 transcript, page 13](https://www2.census.gov/about/training-workshops/2020/2020-09-15-pio-transcript.pdf#page=13), [Hollerith account](https://www.census.gov/about/history/bureau-history/census-innovations/technology/hollerith-machine.html) and [tabulation history](https://www.census.gov/about/history/bureau-history/census-innovations/technology/tabulation-and-processing.html) support the punch-card interval, clerical preparation, machine counting and the two reported uses of the earlier sheet holder.
- The two browser checks already identified by the unit plan remain with the lead. No factual finding rests on memory. The separate sensitivity read and blind key read were outside this contributor read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-grade-2:5.1": {"courses/computer-science-grade-2/u05-1/badges.md": "8cbb8ccfb04e6967", "courses/computer-science-grade-2/u05-1/building.md": "41379153765454dc", "courses/computer-science-grade-2/u05-1/chains.md": "d92663e1e3c9f0f8", "courses/computer-science-grade-2/u05-1/crossing.md": "134a0235265a6b4b", "courses/computer-science-grade-2/u05-1/cue.md": "2f6dce5bcda60a37", "courses/computer-science-grade-2/u05-1/dates.md": "57c7222cfcafcf3c", "courses/computer-science-grade-2/u05-1/family.md": "b952381e5260a5c5", "courses/computer-science-grade-2/u05-1/gate.md": "243d4637945e7983", "courses/computer-science-grade-2/u05-1/jobs1.md": "4a880f4f0371b78c", "courses/computer-science-grade-2/u05-1/jobs2.md": "b9eb267a72b73d0d", "courses/computer-science-grade-2/u05-1/key.md": "365860b800661495", "courses/computer-science-grade-2/u05-1/lanes.md": "196f99a9c2c29cf2", "courses/computer-science-grade-2/u05-1/messages.md": "5bc5e13fbd72b345", "courses/computer-science-grade-2/u05-1/needs.md": "db18ccdfc1db4ac0", "courses/computer-science-grade-2/u05-1/opener.md": "4dedcef4eaac7c92", "courses/computer-science-grade-2/u05-1/periods.md": "ee283c34af67912d", "courses/computer-science-grade-2/u05-1/pick.md": "f87fe39fdb2c8747", "courses/computer-science-grade-2/u05-1/record.md": "767d9676bb1d0196", "courses/computer-science-grade-2/u05-1/repair.md": "3cc0c03fcb2ab9d9", "courses/computer-science-grade-2/u05-1/retry.md": "c5d4f41629993eac", "courses/computer-science-grade-2/u05-1/stop.md": "9fe824e95216aaf2", "courses/computer-science-grade-2/u05-1/views.md": "e2721d72d46dd06a", "courses/computer-science-grade-2/u05-1/visitors.md": "b227e136dad4f188", "courses/computer-science-grade-2/u05-1/workers.md": "d87a74c8bf6a87d6", "docs/courses/computer-science-grade-2/u05-1.md": "49e962f50ba2abc8"}} -->
