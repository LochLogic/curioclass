STATUS: FAIL
Line: days world-history-ii 10-15

I read days 10 through 15 in order, the complete section and unit plans, all 15 section pieces, the applicable course rules and ledger rows, and the earlier teaching and materials supporting the assessment. The six days follow their prescribed engines and total 50 minutes each. Two FIRM findings remain. The day 10 exit supplies part of its own answer, and the day 13 comparison requires a carried source missing from its materials list. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d010.md:66`, `e10.md:10`, `items.csv:11` | FIRM | key | `s01-X10` asks students to tell what Bolívar hoped for from his reader. The evidence heading says, “He was seeking support for independence.” This supplies the requested purpose word for word. The governing difficulty and evidentiary limit still require reasoning, but the purpose itself breaks the same-question rule in `AGENTS.md:110-115`. | Keep Bolívar, Cullen, Jamaica and 1815 in the heading. Replace the purpose sentence with a neutral circumstance, such as “Cullen had asked about conditions in Spanish America.” Include a separately identified detail from the letter about the advantages independence could bring both hemispheres. Students can infer the appeal and explain its limit. Keep both demands in the item and key. |
| `d013.md:16-19,55`, `d011.md:40,79`, `materials.csv:8` | FIRM | handoff | Day 11 explicitly saves the dated French voting note on the France lane of the Parallel timeline for day 13. Day 13 requires the teacher to read that note during the regional comparison. Its materials and dependencies omit the timeline, and the timeline's `used_days` omits 13. The listed regional sheets contain no French voting note. This breaks the promised handoff and the materials rule in `LESSON-DAY.md:108-113`. | Add Parallel timeline to day 13's materials and `courses/world-history-ii/u01-2/timeline.md` to `leans_on`. Add day 13 to the timeline's materials row. Have writers open their saved France lane before the regional reading. No new print is needed. |
| `d010.md:40,52-56`, `maps-10.md:12-20` | SOFT | content | The section plan at `u01-5.md:169` calls for comparing the letter with a map of governing centers. The supplied maps show regions and modern outlines. The lesson mentions control of Lima without locating the governing center on the map. Students can still complete the assigned map-limit question. | During the campaign tour, point out and mark Lima on the Peru inset. Distinguish the city's government from control of inland territory. Retain that mark on the shorter route. |
| `d010.md:62` | SOFT | timing | The three-minute allowance for private collection, scanning and return is tight at maximum demand. Using the neighboring day's explicit handling rate in `d009.md:58` gives 60 seconds for handling plus 30 × 5 seconds for scans, or 210 seconds against 180. The current task might permit a four-second scan, so this is a risk rather than a demonstrated impossibility. | Specify a single-feature scan of the community action, with 60 seconds for handling and 30 × 4 seconds for scanning. Check the explanation during the subsequent conference. |
| `d011.md:54-58` | SOFT | engine | The five-minute group is selected specifically for error F. Students whose E10 difficulty was evidence without an inference receive a warm-up repair at line 34, but the teacher has no explicit follow-up for that group during individual work. | During circulation, check one revised inference from the E10 error A writers alongside the regional revisions. Retain the existing warm-up contrast and independent work. |
| `d012.md:46`, `outlines.md:10-26` | SOFT | content | Students are directed to copy two headings and mark their concepts. The accompanying `s01-P12-b` also requires marking the compelling question. The Inquiry folder makes this possible, but the location of the third mark is unclear. | Tell students to mark the disputed concept in the compelling question on their Inquiry folder and the other concepts on their two outline headings. Check all three locations. |
| `d013.md:53-55`, `sources-6.md:12` in section 1.3 | SOFT | ladder | The political comparison sample in `items.csv:28` names France's restored monarchy. The Vienna account reads only that ruling families were restored. The lesson supplies other named European cases, so an accurate alternative remains possible. | In the day 10 Vienna comparison, identify France as a particular restoration example with a checked date. Retain the broader distinction between restoring rulers and dissolving a federation. |
| `d015.md:53`, `parallel.md:16,28`, `sources.csv:21` | SOFT | other | The causation strip credits source 4C for the Directory account, but its source row does not record day 15. The dated information is already taught and supported elsewhere in the unit. | Add day 15 to source 4C's `days` field, or replace that credit with the source actually used for the Directory sentence and update its use days. |

**Counts: 2 FIRM, 6 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 10 | 1 | 2 |
| 11 | 0 | 1 |
| 12 | 0 | 1 |
| 13 | 1 | 1 |
| 14 | 0 | 0 |
| 15 | 0 | 1 |

### Data fixes for the lead

- `data/plans/world-history-ii/materials.csv:8`, `Parallel timeline`, change `used_days` from `2 3 4 5 6 7 8 9 10 11 15` to `2 3 4 5 6 7 8 9 10 11 13 15`.
- `sources.csv:21`, `4C`, change `days` from `4 5 6 8 9 12 13` to `4 5 6 8 9 12 13 15` if retaining the existing strip credit.
- `sources.csv:31`, `2F`, add day 11 to `days` because day 11 explicitly uses Independence regions. The resulting cell is `2 8 10 11 12 13`.
- For the E10 evidence change, expand `sources.csv:44`, `10G`, to identify the additional contextual passage used. Preserve the existing assessment demands and scoring components.

### For the layer above

- Resolve the quotation instruction for day 14. `s01.md:105-106` and `u01-5.md:101-103` require the reserved Hunt sentence and Moyn's complete first answer. `LESSON-DAY.md:441-445` requires modern copyrighted interpretations to be paraphrased and attributed. The source records at `sources.csv:60-61` also describe paraphrase-only reuse. The day follows its immediate plan. The lead should settle the permitted presentation in the governing instructions and source records before changing the packet. Preserve Hunt's claim, Moyn's qualification about common English speech, the disputed continuity and both applications.
- Reconcile the teacher prose limits in `DEFAULTS.md:5` and `LESSON-DAY.md:432-436` with the kit 21 exception in `scripts/lesson.py:602-605`. The documented 750-word limit and the implemented 1,200-word ceiling give different results on days 10, 11, 13 and 15. The current kit's direct checks accept those pages. This is a documentation discrepancy, not a mechanical failure against these days.
- The 154-day alternative in `scope-and-sequence.md:189` folds day 12 into day 13. The present plans depend on separate collection and private feedback on both outlines before drafting. Day 12's 18 minutes of individual planning plus day 13's 50 minutes already require 68 minutes, before retaining day 12's other instruction and exit. Specify a separate allocation for planning and feedback before treating that alternative as available. The ordinary six-day sequence remains usable.

### Checked / not checked

**Mechanical checks**

- `dayshape.py shape --course world-history-ii` confirmed the sources engine and 13-minute individual floor, with separate Check and Respond arrangements.
- Both required verbose `dayshape.py report` runs completed. No finding named section 1.5 or its six days. Eight findings concerned other section plans.
- `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory found` before completing the print checks. The fallback `frame.py check world-history-ii` returned zero failures.
- Direct read-only calls to the lesson checker's day, piece and additional gate functions returned no FAIL for these six days or 15 pieces. The informational notes included the unwritten day 16 handoff. Printed page count and physical slip fit remain unverified.

**Engines, arithmetic and handoffs**

| Day | Full classroom minutes | Short route | Individual work and return |
|---|---|---|---|
| 10 | 10 + 5 + 12 + 13 + 10 = 50 | 45, removing five minutes of exchange | 13 minutes. E9 private cue returned, original retained. Everyone marks the federation change before partners. |
| 11 | 5 + 7 + 5 + 13 + 5 + 15 = 50 | 45 without Partners | 13 minutes. E10 returned. Every land decision is checked before independent comparison. Three simultaneous readers per trio use 3 × 1 minute plus one for assignment and one for revision. |
| 12 | 5 + 7 + 5 + 18 + 5 + 10 = 50 | 45 without Partners | 18 minutes, divided 5 + 7 + 6. E11 returned. Both outlines collected separately for feedback. |
| 13 | 3 + 5 + 2 + 26 + 10 + 4 = 50 | 45 without Teach | 26 minutes, divided 8 + 10 + 8. The two-minute check remains on both routes. Feedback takes six minutes and revision four. |
| 14 | 3 + 42 + 5 = 50 | 45 without optional completeness scan | Assessment allocation is 8 + 4 + 8 + 4 + 6 + 12 = 42. No Warm-up, Show or exit required. Revised products remain separate. |
| 15 | 5 + 15 + 20 + 5 + 5 = 50 | 45 without preview | Four groups at most. Ten concurrent guided or paired minutes, five for private correction and 20 for parallel work. |

- Home totals are 37, 38, 39, 40, 50 and 38 minutes respectively. The assessment falls within the separate 40-to-50-minute home allowance.
- Marking calculations agree with the stated rates. Day 14 requires 30 × 8 = 240 minutes, explicitly divided into two sessions. Day 12 requires 30 × (30 + 15 + 15) seconds = 30 minutes.
- Checked day 9's outgoing cue, the delayed grid return, E10 through E13, the two outlines, the revised products, assessment and reflection against handbacks. The day 16 plan at `u02-1.md:90,93` receives the reflection and provides further support. Its day file is not yet written.
- Checked the combined reading load using `lesson.words()` and the specified whole-class readings. Day 14's 434 student-page words lose 116 words of opening prompts and 28 of prior-work notices read aloud. Adding the independently read expert material stays within 450. Day 13's teacher readings materially reduce the independent load. Actual peer writing length and oral reading speeds remain untested.
- No required family disclosure, unsafe physical activity, reenactment of oppression or factually contradictory map depiction found. Art quality was outside this read.

**Question-by-question teaching and answer search**

The references below identify where the required knowledge or reasoning was taught and where I checked for an available answer.

| Question | Teaching evidence | Answer search and result |
|---|---|---|
| E10(a) | `d010.md:40-62`, `sources-10.md:10-14` | Checked the regional sheet, map, oral campaign tour and `e10.md:10-12`. The governing difficulty requires an inference. |
| E10(b) | `d001.md:42-44,60-62`, `d010.md:54,62` | Checked the letter headings, assignment, oral discussion and slip. The printed purpose is the FIRM above. |
| E11(a) | `d010.md:50-54`, `d011.md:38-50,62` | Checked regional accounts, oral modeling and `e11.md:10-18`. The Paraguay and Italy comparison remains fresh. |
| E11(b) | `d010.md:56`, `d011.md:42,54-58` | Checked both community summaries, `reading-11.md:10-14` and the mission. The present claim and limit on historical inference must be connected by the student. |
| Both day 12 outlines | `d001.md:46-50,56-58`, `d007.md:38-50`, `d012.md:38-54` | Checked the inquiry folder, interpretation cards, Gonaïves selection and blank outlines. Neither completed outline is supplied. |
| E12(a) | `d009.md:40-44`, `d012.md:38-54` | The evidence card gives the general agreement. A particular group, date and documented application remain necessary. |
| E12(b) | `d001.md:46-50`, `d007.md:42-50`, `d012.md:38-54,62` | Checked the invented views and practice sources. Neither supplies a completed dated judgment under both tests. |
| E13(a) | `d007.md:38-56`, `d009.md:40-58`, `d013.md:33-51` | Checked the decree, indexed passages, attachment, exchange and prediction. Students submit their products before the fresh counterclaim. |
| E13(b) | `d010.md:50-54`, `d011.md:38-62`, `d013.md:55-67` | Checked regional contrasts and the invented prediction. Students select and apply a counterexample to a new absolute claim. |
| 1 | `d002.md:37-41`, `d003.md:40-52` | Checked the assessment booklet, legal extracts and oral directions. No completed mechanism and exception are supplied. |
| 1a | `d002.md:37-51`, section 1.2 `sources-2.md:10-14`, `e2.md:10` | Checked recall prompts and the complete assessment packet. Both motives and two settlement results were previously available. |
| 1b | `d003.md:40,52,62`, section 1.2 `sources-3.md:10` | Checked the booklet and source packet for a completed policy, dependence and display explanation. None found. |
| 1c | `d003.md:44,54,66`, section 1.2 `sources-3.md:14-16`, `e3.md:12-18` | Checked the recall prompts and packet. The mill extension and three regional trajectories were taught. |
| 2 | `d003.md:42,50-52`, section 1.2 `sources-3.md:12` | Checked the printed and spoken assessment directions. Removal and parliamentary constraint require recall. |
| 3 | `d004.md:42-54,64`, `d005.md:34` | Checked the booklet and all five selections. No completed causal paragraph is available. |
| 4 | `d005.md:38-48,64`, `d006.md:33-41`, `d007.md:38-56` | Checked P1, its glosses and the other prompts. The provision supplies evidence. The sequence and dated judgment remain independent. |
| 5 | `d005.md:40,64`, section 1.3 `e5.md:10-16`, `d008.md:40-54`, `d009.md:40-58` | Checked P2 and the blank grid. The imperial provision is evidence for the comparison. The French Convention and revolutionary outcomes must come from earlier learning. |
| 5a | `d008.md:40-54`, `d009.md:40-58`, `d012.md:50-54`, `d013.md:49-63` | Checked the source index, unfilled attachment, peer directions and retained E9 grid. The completed E9 grid stays away. |
| 6 | `d010.md:50-56`, `d011.md:38-62` | Checked P3's full master, glosses, oral context and two-name box. The country comparison and living peoples are not supplied as an answer. |
| 6a | `d010.md:42-56`, `d011.md:38-62`, `d013.md:55-63` | Checked the nine blank cells and regional sources. The French voting note handoff is the FIRM above. |
| 7 | `d001.md:46-50`, `d007.md:42-50`, `d012.md:38-54` | Checked teaching paraphrases, P4, P5 and the compelling question. The actual continuity dispute is reserved. |
| 8 | `d001.md:46-58`, `d012.md:38-54` | Checked P2, P4, P5 and item 7. Applying the readings to freedom and testing them against lawmaking power requires additional reasoning. |
| 9, revised argument | `d001.md:42-58`, `d012.md:38-58`, `d013.md:33-63` | Checked all seven required voices, the blank attachment, oral rereading and feedback directions. No completed argument is supplied. |
| E15(a) | `d006.md:41`, `d012.md:38-46`, `d015.md:32-55` | Checked all five parallel strips, the posting rule and `e15.md:10`. No earlier repair uses the meeting hall or the June cutoff. |
| E15(b) | `d001.md:42-44`, `d012.md:50-58`, `d015.md:51-55` | Checked the archive note and teacher wording. The missing evidence about other meeting places remains unstated. |

**Outside source checks**

- The [Jamaica Letter in Spanish](https://cervantesvirtual.com/portales/constitucion_1812/obra-visor/doctrina-del-libertador--0/html/ff6f5f94-82b1-11df-acc7-002185ce6064_28.html), [Sherwell selection](https://faculty.chass.ncsu.edu/slatta/hi216/documents/bolivar/sbjamaica1815.htm) and [ADHILAC edition](https://adhilac.com.ar/?p=938) support the restrictions, offices and addressee. The Spanish text supplies additional contextual evidence for the proposed E10 repair.
- Checked the [Central American Federation account](https://history.state.gov/countries/central-american-federation), [South American campaigns](https://openstax.org/books/world-history-volume-2/pages/8-3-spanish-south-america) and [Huejotzingo resistance account](https://blogs.loc.gov/kluge/2022/06/a-16th-century-codex-tells-a-story-of-resistance-to-colonial-rule/).
- Checked the [Salvadoran land account](https://countrystudies.us/el-salvador/24.htm), [Brazilian abolition record](https://www.gov.br/arquivonacional/pt-br/canais_atendimento/imprensa/noticias/lei-aurea-faz-parte-do-acervo-do-arquivo-nacional), [Palmares account of resistance](https://www.gov.br/palmares/pt-br/departamentos/protecao-preservacao-e-articulacao/serra-da-barriga-1/quilombo), [French voting chronology](https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/histoire/le-suffrage-universel/la-conquete-de-la-citoyennete-politique-des-femmes/chronologie-du-droit-de-vote-et-d-eligibilite-des-femmes) and [French abolition decree account](https://www.assemblee-nationale.fr/dyn/histoire-et-patrimoine/deuxieme-republique/l-abolition-de-l-esclavage).
- Checked the [ECUARUNARI introduction and mission](https://ecuarunari.net/quienes-somos/) against the classroom rendering. The direct CNI retrieval returned an internal error. Search results for the organization's [self-description](https://www.congresonacionalindigena.org/what-is-the-cni/) and [Nahua community statement](https://www.congresonacionalindigena.org/2024/06/29/comunicado-de-la-comunidad-indigena-nahua-de-cuentepec-morelos/) corroborate the present-day framing.
- Checked [World History Volume 2, section 9.1](https://openstax.org/books/world-history-volume-2/pages/9-1-the-second-industrial-revolution) for the Paraguay, Italy, manufacturing and imports selections.
- Checked the [1804 Haitian declaration](https://mjp.univ-perp.fr/constit/ht1804.htm), [1805 Haitian Constitution](https://mjp.univ-perp.fr/constit/ht1805.htm), [1789 French declaration](https://www.elysee.fr/la-presidence/la-declaration-des-droits-de-l-homme-et-du-citoyen), [Hunt address](https://www.historians.org/presidential-address/lynn-hunt/) and [Moyn interview](https://www.magazine.columbia.edu/article/human-rights-newer-you-think). The reserved expert passages preserve the qualifications relevant to the questions.
- Earlier historical claims beyond these external checks were assessed against the supplied teaching pages and source records. No FIRM finding rests on historical memory. Classroom speed estimates are untested. This was a contributor page read, not a blind key read, sensitivity read or rendered-image review.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:10": {"courses/world-history-ii/u01-5/d010.md": "ae43ea5f7dd48e4e"}, "day:world-history-ii:11": {"courses/world-history-ii/u01-5/d011.md": "a0a967d3cf73a8b9"}, "day:world-history-ii:12": {"courses/world-history-ii/u01-5/d012.md": "de713273c9013186"}, "day:world-history-ii:13": {"courses/world-history-ii/u01-5/d013.md": "dc14111822755bd1"}, "day:world-history-ii:14": {"courses/world-history-ii/u01-5/d014.md": "1e8d465b595e36cd"}, "day:world-history-ii:15": {"courses/world-history-ii/u01-5/d015.md": "567f70b2660346c6"}} -->
