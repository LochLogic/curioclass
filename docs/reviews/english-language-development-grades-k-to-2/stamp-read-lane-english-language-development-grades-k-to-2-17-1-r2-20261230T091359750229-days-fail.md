STATUS: FAIL
Line: days english-language-development-grades-k-to-2 379-400

I read all 22 day files in order, including their headers, classroom directions, home versions, supports, student pages and handoffs. The regular headings and minutes match the section blocks and `days.csv`, and the scored material generally asks for a fresh application. The days have additional faults involving attribution, an absent instructional reference, a conflicting writing-space direction and the independence of the home assessment. The section-level failures also need resolution before these days are ready.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d381.md:16,97` | FIRM | content | The header says `credit: ours` while the teacher credit explicitly identifies an adapted routine. `LESSON-DAY.md:298-310` requires the adaptation credit in the header and teacher credit. The generated footers omit it when the header says `ours`, as confirmed by `lesson.py:2529-2534,2660-2661`. | Put the existing adaptation credit, edition, license link and description of changes into the `credit` header and retain the matching teacher credit. |
| `d384.md:35-51`, `chain.md:12-14` | FIRM | lost | The Together check asks every child to point to an arrow tip and uses the direction of that arrow for correction. Partners must tap it again. The listed chain has four boxes with labels and no arrow. The print line says to sketch a chain but never specifies the missing directional feature. The response required by I2 cannot be performed on the provided chain as printed. | Put an unmarked directional arrow between the appropriate boxes on the reusable chain and require the same arrow on the board sketch. Keep the bag and deck consequences unfilled for students. |
| `d395.md:15,58`, `x395.md:14` | FIRM | content | The exit says to start with the lower writing space covered. Record 395 places a and b beside each other at the same vertical position. There is no lower writing space. This contradicts the required sequencing in `items.csv:1211`, which secures a before b. | Say “Cover the right-hand box, b. Use the left-hand box, a. Cover a before uncovering b.” Alternatively stack the boxes vertically and retain the original direction. |
| `d399.md:31,35,59` | FIRM | content | The classroom directions permit completion of an unfinished label and silent review of a completed one. The home directions tell the child to finish yesterday's label without preserving the no-change condition for completed labels. `u17-1.md:466-467` and `handbacks.csv:461` require that distinction on the assessment restart. | In the home Finish step, say “Finish only an unfinished label. If it was finished yesterday, look it over silently without changing it.” Retain the clean icons and the single private visit. |
| `d379.md:43-47` | SOFT | timing | Six observations at 45 seconds occupy 270 of 300 partner seconds. Only 30 seconds remain for the press, dent, hardness, softness and stiffness explanation as well as launching the exchange. The section places this vocabulary preview in Together. | Move the vocabulary demonstration into Together as planned. Leave the five-minute partner round for the already modeled actions and six observations. |
| `d380.md:77-79` | SOFT | ladder | The home path supplies the two time clues and asks for a chain, but never explicitly connects the clues to the words *quickly* and *slowly* before the cliff exit. The classroom version teaches both at line 39. | Add “A sudden change happens quickly. A little each season means the change happens slowly.” Use the hill and step examples, leaving the cliff unanswered. |
| `d383.md:53`, `d379.md:55` | SOFT | content | The independent plastic-deck drawing closely repeats the day 379 plastic-path task. The added use word makes the demand somewhat different, and the cape exit remains fresh. | Set a new job for the plastic deck and require the child's drawing to show why the dip helps or hinders that job. |
| `d385.md:35-37` | SOFT | ladder | The question asks children to compare plastic and fabric. The teacher then reads the card claim without explicitly restoring card to view. The evidence for the particular model choice is temporarily missing from the display. | After hearing the plastic-versus-fabric comparison, uncover card and compare all three dips before modeling the card recommendation. |
| `d387.md:14,57,93`, `d388.md:31` | SOFT | handoff | The six exact orders are recorded on the teacher's roster, but the next day promises to return them to their speakers. No separate take-back slips are specified. Private oral readback would work. | Specify six numbered dictation slips prepared in the existing kits, or state that the teacher privately reads back each order from the retained roster. |
| `d391.md:35` | SOFT | other | The opening unit question is printed directly in the teacher script while the related feature comparison has an item row. It is unclear whether the first is a rhetorical introduction or an additional response. | Identify it explicitly as the unit question the teacher voices. If children answer it separately, give the response its own practice row. |
| `d393.md:55-57` | SOFT | key | The label-edit question requires an actual change. A child who already named L, its job and its evidence clearly in speech has no explicit instruction about making a further audience-specific change. The ledger accepts layout and symbol changes. | Before writing, invite children to make one change for a visitor, including arranging the information or adding a useful symbol. Keep the particular edit their decision. |
| `d398.md:34-38,62-66` | SOFT | other | The wrap account is explicitly read twice, but the hearing instructions do not specify an identical repeat of the rain-test claim. `frame.md:276-280` describes the heard part as read twice. | Specify two unchanged readings of the rain record and proposal before independent marking in both rooms, within the two-minute item window. |
| `d399.md:75` | SOFT | timing | The page honestly budgets 30 minutes of reading and five of sorting, but assigns all 35 minutes to one evening without explaining the exception to the ordinary marking budget or identifying an earlier marking opportunity. | Mark the secured heard responses after 398 where possible, with no feedback. Finish the labels and sort after 399. State the actual split and the same total, preserving unfinished and makeup work. |
| `d400.md:31,45` | SOFT | handoff | The day names the two papers and private cues, but does not distinguish the first two conference cohorts in its return direction. The shared assessment record contains all three cohorts. | Name the appropriate 397, 398 or 399 visit cue for each child, alongside the two paper records and the applicable 396 and 397 exit cues. |

**Counts:** 4 FIRM, 10 SOFT. Shared section faults are counted once in the section report.

| Day | FIRM | SOFT |
|---|---:|---:|
| 379 | 0 | 1 |
| 380 | 0 | 1 |
| 381 | 1 | 0 |
| 382 | 0 | 0 |
| 383 | 0 | 1 |
| 384 | 1 | 0 |
| 385 | 0 | 1 |
| 386 | 0 | 0 |
| 387 | 0 | 1 |
| 388 | 0 | 0 |
| 389 | 0 | 0 |
| 390 | 0 | 0 |
| 391 | 0 | 1 |
| 392 | 0 | 0 |
| 393 | 0 | 1 |
| 394 | 0 | 0 |
| 395 | 1 | 0 |
| 396 | 0 | 0 |
| 397 | 0 | 0 |
| 398 | 0 | 1 |
| 399 | 1 | 1 |
| 400 | 0 | 1 |
| **Total** | **4** | **10** |

**Data fixes for the lead:**

- `days.csv:389`, day 388, the `skills` cell currently says `g2-sc-explain`, although the day's code, practice rows, exit and retrieval are SI Argue. Reconcile the skill mapping with the carried `g1-si-argue` review and the current science argument progression. Preserve the stated SI Argue goal and code.
- `items.csv:1263-1265`, the three practice rows for checking a claim, defending a choice and replying to a speaker all carry Explain Expressive. Align `s17-P400-3` with Argue Interpretive, part `weigh`, `g2-sc-argue`; `s17-P400-4` with Argue Expressive, part `defend`, `g2-sc-argue`; and `s17-P400-5` with SI Argue, part `reply`, `g1-si-argue`. Keep the questions and responses.
- The additional daily FIRMs require page or piece changes. The day 395 item already specifies the correct order.

**For the layer above:** The section scheduling findings and the two unit-level timing decisions in the section report also apply here. The day 397 hoop key in `items.csv` is correct. Preserve it when correcting the section.

### Exit and assessment evidence

I checked the following items against the instructional lines, prompts, retained materials and relevant source records. The file references in the last column identify where I looked for a copyable answer. The supplied observations themselves are legitimate evidence for these interpretation and explanation tasks.

| Item | Teaching evidence | Answer exposure and key check |
|---|---|---|
| X379 | `d379:33-43` models a choice tied to a bridge job. | `d379:59`, `question.md`, `x379.md`, host 7A. Lamp arrangement and purpose supplied. The child must formulate the question. |
| X380 | `d380:39-53` contrasts sudden and seasonal change. | `d380:61`, `land.md`, `x380.md`, host 4E. The seasonal clue is present. The pace and causal link remain to be supplied. |
| X381 | `d381:35-45` separates observation, link and consequence. | `d381:57`, `chunks.md`, `x381.md`, host 7A. The foil observation is given. The stage consequence must be connected to it. |
| X382 | `d379:39-47`, `d382:35-45` teach the property words. | `d382:53-57`, `bank.md`, `x382.md`, host 9B. Bank removed. The curved strip supports the keyed word. |
| X383 | `d382:31`, `d383:35-45` teach property-to-use explanations. | `d383:57`, `x383.md`, host 7E. The cape is a new purpose. The keyed connection is supported. |
| X384 | `d379:47`, `d384:35-51` teach the press result and consequence. | `d384:59`, `press.md`, `x384.md`, host 8B. The picture supplies no dent. The child explains the flat base. The practice arrow fault is separate. |
| X385 | `d385:31-49` distinguishes an explanation from evidence for a choice. | `d385:61`, `models.md`, `x385.md`, host 9A. The cracked curve is the upper-right picture. The other observations do not establish failure as a wrapper. |
| X386 | `d386:31-45` models a choice and a supporting press result. | `d386:57`, `chart.md`, `x386.md`, host 9B. The equal roughness and different dents support the right square. No completed chart is supplied. |
| X387 | `d386:35-45`, `d387:35-45` teach choice with data. | `d387:57`, `x387.md`, host 8B. B stays dry. The child supplies the recommendation and its support. |
| X388 | `d388:35-45` teaches a stance and a test reason. | `d388:57`, `models.md`, `x388.md`, host 9C. The straight nomination is given. The child must answer it for a drooping fringe. |
| X389 | `d385:39`, `d389:35-53` distinguish climb from wetness and teach evidence-based replies. | `d389:57`, `towel.md`, `x389.md`, host 8B. The hat evidence is deliberately irrelevant. Either relevant climb result can support rejection. |
| X390 | `d390:31-53` teaches defending a choice for a particular job. | `d390:57`, `x390.md`, host 9B. P curves and Q stays straight. The new purpose determines the answer. |
| X391 | `d391:35-55` compares initial, changed and final properties. | `d391:59`, `change.md`, `x391.md`, host 10H. The water endpoints are unmarked. Joining first and last is supported. |
| X392 | `d391:35-47`, `d392:31-53` teach judging return of a particular feature. | `d392:57`, `paper.md`, `x392.md`, host 11A. The leaf remains limp after warming. The keyed verdict follows. |
| X393a | `d386:35-45`, `d393:35-47` teach communicating a supported choice. | `d393:55`, `x393.md`, host 7A. L shows upward travel. The initial recommendation is privately committed. |
| X393b | `d393:35-51` teaches a visitor-facing label. | `d393:55-57`, `label.md`, `x393.md`. The personal label space is blank. The key permits linked marks and avoids charging the same factual error twice. |
| X393c | `d393:35-47` demonstrates what disappears when pointing is unavailable. | `d393:57`, the child's initial commitment and new label. The actual edit depends on the child's work. See the SOFT finding. |
| X394 | `d394:35-49` separates the two forms and introduces the self-check icons. | `d394:57`, `self.md`, `x394.md`, host 8B. The shelf judgment depends on the child's own claim. The independent towel practice fault is separate. |
| X395a | `d381:35-45`, `d395:36-46` teach explanation and the distinction between climb and hat performance. | `d395:58`, `x395.md`, host 7A. Either tab observation can support an appropriate effect. |
| X395b | `d385:35-49`, `d395:36-46` teach evidence-backed choices. | `d395:58`, `x395.md`, host 7A. M is supported by the tab comparison. The physical covering direction needs correction. |
| X396 | `d379:47`, `d384:55`, `d396:35-45` teach a property and its useful consequence. | `d396:57`, `bank.md`, `x396.md`, host 8C. The child must connect yielding to the cushion's purpose. |
| X397 | `d385:35-49`, `d397:35-47` teach recommendations supported by observed data. | `d397:63`, `x397.md`, host 8B. The left lining holds the block. The incorrect hoop look-for belongs to separate practice. |
| I3a | `d383:35-45`, `d396:35-45` teach explaining how an observed pattern helps a purpose. | `d397:49`, `visit397.md`, `guide.md:19`. Ridged 2 and 3 versus smooth 8 and 7. Shorter travel supports keeping the box near its place. |
| I4a and I4replya | `d388:35-45`, `d389:35-45`, `d390:35-45` teach supported choices and replies. | `d397:51`, `visit397.md`, `guide.md:20`. Strap carries 6 and 5, string 1 and 2. The string proposal needs a reasoned rejection. Separate observations use the same reply. |
| I1 | `d382:31`, `d383:35-45`, `d384:35-45` teach flexibility and a property-to-use link. | `d398:34`, `heard.md`, `guide.md:16`. The heard result is the evidence. Connecting intact bending to wrapping is the required interpretation. |
| I2 | `d385:35-43`, `d389:35-57` teach testing a claim against relevant observations. | `d398:36`, `heard.md`, `guide.md:17`. K permits 0 and 1 drops, N permits 4 and 5. The speaker's choice is unsupported. Private answers precede sharing. |
| I3b | `d383:35-45`, `d396:35-45`. | `d398:44`, `visit398.md`, `guide.md:21`. Dotted 1 and 2 versus striped 6 and 7. The keyed benefit follows. |
| I4b and I4replyb | `d388:35-45`, `d389:35-45`, `d390:35-45`. | `d398:46`, `visit398.md`, `guide.md:22`. Cord holds 5 and 6, tape 2 and 3. The tape proposal needs rejection with evidence. |
| I5 | `d393:35-51`, `d395:36-46` teach a recommendation label with supporting evidence. | `d398:38-42`, `fan.md`, `guide.md:18`. S loses 1 and 0 pictures, T loses 4 and 3. No recommendation is printed. |
| I3c | `d383:35-45`, `d396:35-45`. | `d399:37`, `visit399.md`, `guide.md:23`. Checked 2 and 1 versus plain 7 and 6. Both short slides support the explanation. |
| I4c and I4replyc | `d388:35-45`, `d389:35-45`, `d390:35-45`. | `d399:39`, `visit399.md`, `guide.md:24`. Broad holds 5 and 6, narrow 2 and 1. This version requires supported agreement. |
| R400A | `d383:35-45`, `d400:41`. | `d400:55-57`, `x400.md`, host 9C. The child explains the link between the smaller dip and the starting height. |
| R400B | `d385:35-43`, `d400:41`. | `d400:55-57`, `x400.md`. The unequal dips contradict the equal-dip statement. |
| R400C | `d386:35-45`, `d400:43`. | `d400:55-57`, `x400.md`. Left is supported by the smaller dip. |
| R400D | `d388:35-45`, `d400:43`. | `d400:55-57`, `x400.md`. The deeper-dip proposal calls for a reasoned disagreement. |

### Timing and engine checks

The following are the recorded regular clocks, in page order. Every row totals 30 minutes. The regular teaching clocks include the optional three-minute partner repeat as a separate part.

| Days | Minutes in order | Engine observation |
|---|---|---|
| 379 | 4 + 7 + 5 + 3 + 5 + 6 | Retrieval, board check, paired rehearsal and new exit present. |
| 380 | 10 + 3 + 5 + 3 + 5 + 4 | Earlier retrieval is counted. E repair and the short-period exchange need correction. |
| 381, 385, 386, 391 | 5 + 7 + 5 + 3 + 5 + 5 | Guided checks present. The 386 repair consumes solo work. |
| 382-384, 389, 392 | 5 + 4 + 6 + 3 + 6 + 6 | Normal partner and independent minutes fit. The 384 check needs its directional arrow. |
| 387 | 5 + 4 + 6 + 3 + 6 + 6 | Five minutes remain for the drawing before the order. Three screened pairs × 90 seconds + 90 seconds scanning = 360 seconds. |
| 388 | 5 + 6 + 5 + 3 + 5 + 6 | Normal clock contains the vote and reply. The short retry path conflicts. |
| 390 | 5 + 3 + 5 + 3 + 8 + 6 | The five-minute B repair leaves three independent chart minutes. |
| 393-394 | 5 + 3 + 5 + 3 + 5 + 9 | The normal shared-label and icon instruction blocks are counted. Short retry clocks fail. Day 394 repeats the completed model independently. |
| 395 | 5 + 2 + 5 + 3 + 5 + 10 | Exit timing is 45 + 240 + 15 + 240 + 60 = 600 seconds. The two spaces need correct directions. |
| 396 | 5 + 4 + 7 + 3 + 5 + 6 | The C repair replaces the independent task. |
| 397 | 3 + 2 + 12 + 3 + 5 + 5 | Visiting pairs can receive five solo minutes under the stagger. The simultaneous teacher demonstration cannot run. |
| 398 | 2 + 6 + 20 + 2 | Heard work uses 120 + 120 + 90 + 30 = 360 seconds. Ten visits fill 20 minutes. |
| 399 | 3 + 20 + 7 | The ten visits fit. The reserve clock gives 1 + 26 + 3 = 30, including six additional station minutes. |
| 400 | 3 + 3 + 15 + 6 + 3 | The fourth teacher round overlaps independent practice. The drawing starts and the 20-minute route require correction. |

The standard 90-second scan allows three seconds per child. The ordinary spoken exit uses 60 seconds for private commitment, 90 for the scan and 90 for paired rehearsal, totaling four minutes. Six observed practice voices require 270 seconds. The long assessment visits use 45 + 60 + 15 = 120 seconds each. I counted the observation, switch and reserve minutes separately from the students' independent work.

### Late leans

None falls within days 379-400. The unit 18 mathematics warning and the unit 16 social studies overlaps belong to other sections.

**Checked / not checked:**

- Checked the teaching, Check and Respond roles separately. All 19 teaching pages include a retrieval opening and a `Show:` with a stated teacher response. The two assessment days use the Check exemption. The defects in the substance of individual parts are listed above.
- Compared section headings, minutes, `drop_first`, `look_back`, material lists, item references, source paths, withdrawal dates, marking instructions and incoming and outgoing handbacks. All 91 referenced item IDs are present in the matching day data.
- Checked the entry from day 378 and the planned one-minute Collect handoff on day 401. The receiving day 401 and day 403 files do not yet exist. These are the two scoped lesson-check notes.
- Student-page counts were 20 to 48 words using `lesson.words()` and the corresponding question counts. The additional records are directed to be read aloud. Home blocks total 16 to 21 minutes. The current kit's mechanical ceiling differs from the older prose limit in `DEFAULTS.md`, and the current lesson checker reports no word-cap failure.
- No live heating, cooling, food handling, dangerous movement, compelled personal disclosure or required family translation was found. The planned sensitivity and Spanish reads remain outstanding.
- Both verbose dayshape checks produced no scoped fault. The frame check returned zero failures. The full filtered lesson command did not finish in the read-only run. The scoped nonprinting lesson check returned zero failures in 22 days and their pieces. Printed sides and physical writing space were not verified by rendering.
- The outside routine was checked against [Supporting English Language Learners](https://el-education-production.s3.amazonaws.com/media/documents/CurriculumTools_SupportingEnglishLanguageLearners_0119.pdf#page=7) and the [2017 Language Dive guidance](https://curriculum.eleducation.org/sites/default/files/curriculumtools_languagedives_072017.pdf#page=1). No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:english-language-development-grades-k-to-2:379": {"courses/english-language-development-grades-k-to-2/u17-1/d379.md": "b4ec80dc1c7cbf4f"}, "day:english-language-development-grades-k-to-2:380": {"courses/english-language-development-grades-k-to-2/u17-1/d380.md": "f5e6535b4360643f"}, "day:english-language-development-grades-k-to-2:381": {"courses/english-language-development-grades-k-to-2/u17-1/d381.md": "d31af3ead9310b92"}, "day:english-language-development-grades-k-to-2:382": {"courses/english-language-development-grades-k-to-2/u17-1/d382.md": "c95702c5f0eb39fe"}, "day:english-language-development-grades-k-to-2:383": {"courses/english-language-development-grades-k-to-2/u17-1/d383.md": "64b91143aec9afd5"}, "day:english-language-development-grades-k-to-2:384": {"courses/english-language-development-grades-k-to-2/u17-1/d384.md": "cc8e346a31b68f82"}, "day:english-language-development-grades-k-to-2:385": {"courses/english-language-development-grades-k-to-2/u17-1/d385.md": "f054bde06224b473"}, "day:english-language-development-grades-k-to-2:386": {"courses/english-language-development-grades-k-to-2/u17-1/d386.md": "a5b5a378e4809cb1"}, "day:english-language-development-grades-k-to-2:387": {"courses/english-language-development-grades-k-to-2/u17-1/d387.md": "8876e83b440240fa"}, "day:english-language-development-grades-k-to-2:388": {"courses/english-language-development-grades-k-to-2/u17-1/d388.md": "670697e4245493f0"}, "day:english-language-development-grades-k-to-2:389": {"courses/english-language-development-grades-k-to-2/u17-1/d389.md": "7c6cea5fa37655f2"}, "day:english-language-development-grades-k-to-2:390": {"courses/english-language-development-grades-k-to-2/u17-1/d390.md": "8f4c311c14ed72d4"}, "day:english-language-development-grades-k-to-2:391": {"courses/english-language-development-grades-k-to-2/u17-1/d391.md": "da4ed21b390e35e8"}, "day:english-language-development-grades-k-to-2:392": {"courses/english-language-development-grades-k-to-2/u17-1/d392.md": "720de7e93518920b"}, "day:english-language-development-grades-k-to-2:393": {"courses/english-language-development-grades-k-to-2/u17-1/d393.md": "251d63506a0eb138"}, "day:english-language-development-grades-k-to-2:394": {"courses/english-language-development-grades-k-to-2/u17-1/d394.md": "30fc25cc54be9990"}, "day:english-language-development-grades-k-to-2:395": {"courses/english-language-development-grades-k-to-2/u17-1/d395.md": "de86c888d1d0855f"}, "day:english-language-development-grades-k-to-2:396": {"courses/english-language-development-grades-k-to-2/u17-1/d396.md": "5c34c1b6b7e0a28b"}, "day:english-language-development-grades-k-to-2:397": {"courses/english-language-development-grades-k-to-2/u17-1/d397.md": "d87e414521544e91"}, "day:english-language-development-grades-k-to-2:398": {"courses/english-language-development-grades-k-to-2/u17-1/d398.md": "b6c9097cda6e44d8"}, "day:english-language-development-grades-k-to-2:399": {"courses/english-language-development-grades-k-to-2/u17-1/d399.md": "7bba85fcc9af3ec5"}, "day:english-language-development-grades-k-to-2:400": {"courses/english-language-development-grades-k-to-2/u17-1/d400.md": "0e8a529a8348fc5a"}} -->
