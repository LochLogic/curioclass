STATUS: FAIL
Line: section world-history-i 9.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 19 non-day pieces, the unit plan and the relevant course rules and ledger rows. I checked the timetable for one adult and 30 students, including the shorter routes and repairs. The classroom assessment loses a required minute of rereading. The separate feedback period and the compressed school-year route also need scheduling decisions above the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u09-3.md:198-199`, `d136.md:49-51,76` | FIRM | timing | `s09.md:150` requires five minutes of student rereading. `days.csv:137` also specifies five. The section reserves the last minute for collecting closed booklets. The day explicitly gives four minutes to rereading. Required time is 45 minutes answering + 5 rereading + 1 collecting = 51 minutes. This also fails the protected 50-minute assessment on the short timetable. | Give students all five minutes to reread without pencils. At the final signal close booklets and leave them face down at desks. Reserve one minute immediately after the sitting for the teacher to collect them before another class enters. Update the section and day together. |
| `u09-3.md:141` | SOFT | one-adult | Four one-minute speaking observations consume 240 of 300 seconds. That leaves 60 seconds to read the two dated location paragraphs, 107 words, and trace the connection again. At 120 words per minute the reading takes about 54 seconds, leaving six seconds for tracing and transitions. | Read only the six relevant location phrases aloud during the first 40 seconds, trace the connection for 20 seconds, then hear the four speakers. Keep the full location notes available for independent mapping. |
| `u09-3.md:181`, `opener.md:27` | SOFT | timing | On the full day 135 comparison, hearing three speakers takes 180 seconds and scanning one mark per student takes another 90. Only 30 seconds remain for launching the comparison, drafting the question and recovering missed evidence. The short route has an explicit allocation, but the full route has little room for movement or correction. | Launch the comparison and draft the question during the preceding full-day citation part. Reserve the comparison's first 90 seconds for scanning, 180 for speakers and 30 for correction. Keep the short route's written observations. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead: none. Preserve the five-minute reread in `days.csv:137`.

For the layer above:

- **Separate feedback allocation.** `frame.md:8` and `scope-and-sequence.md:5` provide one 50-minute period daily. `u09-3.md:189,199,203` correctly keeps the five-minute E135 return and retry outside the 50-minute sitting. `handbacks.csv:338` says scheduling is pending. The actual requirement is 55 instructional minutes, including on the route that extends a 45-minute period to 50. Add a funded five-minute instructional allocation before the sitting to the unit schedule and identify its source. Keep the assessment intact. The section explicitly conditions this route on that allocation, so I have not counted it as another overrun inside the sitting.
- **Compressed year.** `scope-and-sequence.md:187-190` folds day 134 into 135 but explicitly leaves feasibility unconfirmed. Day 135 already uses 5 + 5 + 5 + 10 + 20 + 5 = 50 minutes. Even adding only the four-minute discussion gives 54. Dropping the second citation allows 49 minutes with discussion, but adding the 15-minute closing claim required by `s09.md:22` gives 64 before its private reading or E134. Retain day 134 as a separate meeting on this route until a combined allocation preserves the required claim, discussion and assessment preparation. Identify another consolidation if the shorter year must remain 153 days.

For the layers below: Restore the full reread on day 136 as specified above. Day 134 also needs an explicit place for its review before independent planning. Day 136 needs a feasible interpreter retry check. The latter two findings are counted in the days report.

Checked / not checked:

- Checked the five section schedules, short-day cuts, observation rotations, teaching and repair allocations, paper sets, private returns, preparation and marking arithmetic.
- Checked the non-day pieces, including the embedded image pairs, dated layers, assessment response sheets, scoring grid and repair folds, for their availability during the scheduled work.
- The section's day 135 marking allocation is 30 × 90 seconds for reports plus 30 × 20 seconds for exits, totaling 55 minutes. The day 136 allocation is 30 × 8 minutes, totaling 240 minutes.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course world-history-i`. No once-a-week route is specified.
- Mechanical gates, historical verification, question quality and cross-page promises were left to the other readers as assigned. No outside sources or memory-derived factual claims were needed. Timing estimates are desk calculations, untested in class.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 19 non-day pieces, the unit plan, applicable course rules and supporting records. I checked the questions against the teaching sequence and inspected the drawings and embedded photographs. Two assessment requirements need correction before the final read. The cork question lacks the comparison its key requires, and the maritime question permits a broader answer than its scoring criterion accepts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u09-3.md:57`, `science.md:16`, `items.csv:1051` | FIRM | key | A2 requires students to explain how magnified compartments challenge apparent continuity. S supplies only the magnified observation. The question asks for a revised description without supplying the earlier description. Day 129 taught magnification and resolution, but gave no unaided cork observation. A student could correctly explain that magnification reveals previously indistinguishable walls and still miss the specific comparison required by `steps`. The unit's own Meets sample at `s09.md:99` also falls short of this requirement. | Give S a contrasting observation grounded in [Hooke's account of cork, Observation XVIII](https://www.gutenberg.org/cache/epub/15491/pg15491-images.html). For example, “Hooke cut a smooth cork surface. A thin slice under magnification showed repeating compartments.” Ask how the second observation changes what can be inferred from the first. Credit equivalent explanations of previously unresolved structure. |
| `u09-3.md:57`, `items.csv:1052`, `responses-1.md:86-100` | FIRM | key | A2's maritime question asks for “one remaining limit” across ship design and navigation. The key requires a navigation limit, as does `s09.md:99`. A student could correctly explain cargo capacity, maneuvering, chart use and compass direction, then explain that a loaded vessel still cannot enter shallow water. That answers the question but misses the specified navigation limitation. The response heading “Navigation” does not resolve which kind of limitation is required. | Change the section's maritime question and the item stem to “How did hulls, sails and navigation aids help exploration? Explain one limit that remained in finding a ship’s position.” Keep the existing two criteria. |
| `u09-3.md:63-73`, `responses-7.md:12`, `items.csv:1056` | SOFT | key | A3d explicitly asks whose views the report represents. The key separates bounded source reliability from the representation limit, and the section shape calls for a mediation limit. One well-explained limitation could reasonably address both, but the scoring instructions leave that decision unclear. | Ask explicitly how mediation limits what the report can establish and whose views remain unknown. State whether one sentence can earn both relevant marks when it explains both distinctions. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: In `items.csv`, revise `s09-A2.stem` to ask how the two cork observations support a changed description. Revise `s09-A2b.stem` as specified above. For `s09-A3d.stem`, add “Explain one limit arising from mediation.” Retain the scoring totals and item IDs.

For the layer above:

- `s09.md:99` should replace “Hooke’s microscope revealed compartments in cork” with a Meets example explaining why the newly distinguishable structure changes the description. Section 9.3 correctly requires explanation, but the unit example supplies identification alone.
- `s09.md:98` should distinguish documented instrument purchases from possible support for microscopy. [Duke University Libraries' Blaeu account](https://exhibits.library.duke.edu/exhibits/show/mappingthecity/blaeu) supports rich merchants purchasing globes. `sources-127.md:18-20` and `d127.md:56` explicitly treat lens funding as hypothetical. Replace the categorical microscopy purchase claim with “Wealthy buyers supported painters and bought globes. Their money could also have funded materials for microscope lenses.”

For the layers below: Carry the A2 and A2b corrections into the day 136 booklet and generated key. The separate day findings follow below.

Checked / not checked:

- Read all section pieces, including the private scoring grid, both dated layers, both response sheets and the folded practice materials. Inspected the SVG code and all four embedded photographs.
- Checked the selection and separation of sources against `sources.csv`, including [Fadli's interview](https://www.insideindonesia.org/editions/edition-155-jan-mar-2024/interview-muhammad-fadli-a-history-of-the-banda-islands), [The Banda Journal](https://thebandajournal.org/about-us), [Bandanese oral history](https://pala.westfriesmuseum.nl/echo/echo-article/?lang=en), [the 1621 conquest](https://pala.westfriesmuseum.nl/1621-2/1621-article/?lang=en), [Maddison's economic history](https://www.stat.berkeley.edu/users/aldous/157/Papers/world_economy.pdf) and [Dutch painting buyers](https://amsterdam.staedelmuseum.de/en).
- Checked the science evidence against [Museo Galileo](https://catalogue.museogalileo.it/indepth/PhasesVenus.html), [NASA's Kepler history](https://science.nasa.gov/solar-system/orbits-and-keplers-laws/), [Hooke's account](https://www.gutenberg.org/cache/epub/15491/pg15491-images.html) and [the Mariners' Museum](https://exploration.marinersmuseum.org/watercraft/caravel/).
- Checked the geographical and account evidence against [Columbia's dynasty timeline](https://afe.easia.columbia.edu/timelines/china_timeline.htm), [Magdalen College's Nieuhof history](https://www.magd.ox.ac.uk/blog/from-two-chinas-to-the-emperors-presents-reading-nieuhofs-travelogue/), [the published embassy account](https://www.e-rara.ch/download/pdf/11656113.pdf#page=57), [UNESCO's Cairo history](https://whc.unesco.org/en/list/89/), [MIT's Macau history](https://visualizingcultures.mit.edu/rise_fall_canton_01/pdf/cw_essay01.pdf), [Macau language history](https://www.cambridge.org/core/journals/itinerario/article/abs/negotiating-barriers-crosscultural-communication-and-the-portuguese-mercantile-community-in-macau-15501640/EC6F8F886D98CF2A689EBB85AC22B8E6), [NASA's estuary image](https://science.nasa.gov/earth/earth-observatory/bridging-the-pearl-river-delta-88033/) and [Bristol's harbor photograph](https://hpcbristol.net/visual/VH03-64).
- The registered Brill Cairo PDF did not open. The [Encyclopedia of the Ottoman Empire](https://psi424.cankaya.edu.tr/uploads/files/Agoston%20and%20Masters%2C%20Enc%20of%20Ott%20Empire.PDF#page=152) independently supports the coffee trade. Exact McGill scan pagination remains unconfirmed. No finding rests on historical recall alone.
- Ran the course shape reference. Mechanical checks, timing and handoff audits were assigned to the other readers. No rendered print inspection or classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 21 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The section is not ready for the final read. The assessment packet omits information the unit plan explicitly assigns to it, the rereading procedure changes a promised support, and the discussion instructions disagree with two earlier openers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `science.md:16,20` | FIRM | lost | `s09.md:88` promises contextual notes on Kepler using Tycho's observations to formulate elliptical paths and a navigation note including uncertain longitude. `u09-3.md:57` expressly requires S from that field. S stops at Kepler studying Tycho's data and lists three navigation aids without the promised uncertainty. Students receive less supporting information than the unit specifies. | Restore both details in S. Use “Kepler used Tycho's observations to describe elliptical paths.” Add “Longitude remained uncertain.” Keep the questions asking students to explain the contributions and consequences. Recount the complete booklet. |
| `u09-3.md:199` | FIRM | handoff | `s09.md:150` gives students five minutes to reread against posted look-fors. The section substitutes an oral reading and reserves the fifth minute for collection. `d136.md:51` implements four minutes of rereading. The posted reference and one promised rereading minute disappear. | Prepare the answer-free checklist on a covered display. Reveal it only after writing closes. Keep it visible through five minutes of rereading, with students closing and passing booklets at the end. Make the same change on day 136 and provide the written checklist at home. |
| `opener.md:12`, `u09-3.md:160` | FIRM | handoff | The earlier instructions in `u09-1/opener.md:12` and `u09-2/opener.md:22` explicitly promise six one-minute pair samples on day 134. This opener and the day instead specify six 30-second samples. A teacher following the earlier directions would plan six minutes of hearing where the new discussion provides three minutes plus one for recording. | The lead should reconcile the two earlier openers with the current day 134 procedure. Replace each one-minute instruction with six different pairs, one speaker per pair for 30 seconds, followed by one minute to record observations. Preserve the six sampled voices. |
| `u09-3.md:158` | SOFT | other | “Why a road alone cannot explain sign languages” describes a different question from `items.csv:1150`, which concerns the languages printed on bilingual signs. The item and its key agree. | Change the plan wording to “why a road alone cannot explain the languages on the signs.” |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead: none for the three section findings.

For the layer above:

- `s09.md:83,94,150` and `handbacks.csv:338` need a settled allocation for the separate five-minute feedback and retry before day 136. The unit allocates all 50 assessment minutes already. The section correctly identifies the dependency at `u09-3.md:189,203`, and the handback row still says “Unit scheduling pending.” Name the funded instructional period in the unit plan and update that note once settled. Preserve the full assessment.
- `scope-and-sequence.md:187-190` proposes folding day 134 into 135 on the approximately 153-day calendar. Neither the unit nor the section supplies the combined route. Specify where the five-source discussion, independent claim, E134, its differentiated repair and the complete R135 and E135 occur before representing that route as runnable.
- `days.csv:137` and `s09.md:69` describe assessing how location shaped each empire. The detailed assessment at `s09.md:76-77,100,103` scores six placements but geographic explanations for only two networks. Resolve the intended geographic coverage in the upper assessment specification. The section follows the detailed specification.

For the layers below:

- Days 134 and 136 have the findings in the days report.
- `d133.md:15-18,32` substitutes a globe for the specific blank Day 1 outline promised at `s09.md:46`, `u09-3.md:138` and `materials.csv:306`. Include the outline in the print and dependency lines and use it for the Europe repair.
- `d135.md:39,55,71,80` needs the differentiated day 134 repair and second attempts described in the days report.
- `d135.md:82-86` omits the sentence frame and changes the extension promised at `u09-3.md:234`. Supply “The writer could observe ___ because ___.” Extend by identifying an independent local record that could test the visitor's account.
- `d137.md:10,76` drops the second contrast despite `u09-3.md:209,214`, `opener.md:29` and `scope-and-sequence.md:189` expressly protecting it. Set `drop_first` to `none, protect all 50 minutes` and retain the contiguous five-minute extension.
- `d137.md:84` offers an oral correction before day 138. Align it with `u09-3.md:222`, `opener.md:29` and `handbacks.csv:341`. Return the revision, exit and cue together, then use the four minutes after the hook for reading, independent correction and a private check with the other detail for a repeated miss.

Checked / not checked:

- Checked the complete section plan and supporting pieces, including the assessment response sheets, scoring grid, repair contrasts and both A through P folds.
- Traced the incoming day 132 work, section handbacks, assessment component assignments and outgoing day 138 and unit 10 commitments.
- Both requested `dayshape.py report` runs completed without a relevant finding. The section pieces had zero failures in the scoped nonprinting lesson check.
- The full lesson check could not create a temporary directory. The nonprinting repository retry had not finished. `frame.py check world-history-i` returned zero failures.
- Day 138 has a receiving plan at `u10-1.md:68` and an opener, but no day page yet. Its eventual implementation remains unverified.
- No outside historical claims were needed for this handoff read. No finding rests on memory. Visual quality, independent question solving and general pacing were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:9.3": {"courses/world-history-i/u09-3/alternate.md": "c309cfc7245ba377", "courses/world-history-i/u09-3/bay.md": "d383c2c9a1f4cb3d", "courses/world-history-i/u09-3/caption.md": "992ff1e72478dd48", "courses/world-history-i/u09-3/channel.md": "2ea437a948bac878", "courses/world-history-i/u09-3/corridors.md": "195cae36665770f8", "courses/world-history-i/u09-3/embassy.md": "51c6899e5aa6892e", "courses/world-history-i/u09-3/final.md": "d48f877878fa67e2", "courses/world-history-i/u09-3/groups.md": "7f8585d40b3f4293", "courses/world-history-i/u09-3/layer-1600.md": "22514ee3bf29107a", "courses/world-history-i/u09-3/layer-1680.md": "2b15d40992fc56a0", "courses/world-history-i/u09-3/ledger.md": "7c1b21c20531a955", "courses/world-history-i/u09-3/opener.md": "b1dc67958c313036", "courses/world-history-i/u09-3/responses-1.md": "eb6c6b58a4bbb924", "courses/world-history-i/u09-3/responses-7.md": "1bd73733f673bb84", "courses/world-history-i/u09-3/revision.md": "2d0e2102a5b2e679", "courses/world-history-i/u09-3/roads.md": "bb7bec9bebd22a3c", "courses/world-history-i/u09-3/science.md": "6bbb9eb9c0524461", "courses/world-history-i/u09-3/scoring.md": "6f536db8d40c1150", "courses/world-history-i/u09-3/sources-133.md": "54d98d828c846a55", "courses/world-history-i/u09-3/sources-134.md": "20dcc3b8079b1eb5", "courses/world-history-i/u09-3/sources-135.md": "ed8754d1ffbe8555", "docs/courses/world-history-i/u09-3.md": "a3ab480b4d0ac2d2"}} -->
