STATUS: FAIL  
Line: days world-history-ii 10-15

I read all six days in order, the complete section and unit plans, every section piece, the applicable course rules and CSV records, and the earlier teaching needed to check the assessment. Two FIRM findings remain on day 10. The exit supplies part of its own answer, and the colonial-history retry repeats the example just modeled. Days 11 through 15 have no independent FIRM findings. A separate conflict between the assessment plan and the repository's rule for modern historical interpretations needs lead resolution before final approval.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d010.md:66`, `e10.md:10`, `items.csv:11` | FIRM | key | E10(b) asks students to name the reader and tell what Bolívar hoped for from him. The evidence heading supplies Henry Cullen and explicitly says Bolívar sought support for independence. These are two requested answers, including the purpose needed for the audience inference. This breaks the same-question copying rule in AGENTS.md and `lessons.txt` 1 and 38. The final limitation still requires reasoning. | Keep the attributed reader and occasion, remove the sentence stating the purpose, and change (b) to “Why might Bolívar have chosen these examples for Henry Cullen? Explain what response he hoped for and why that limits what his letter can prove.” Require an inference from the selection and the audience. Coordinate the prompt change with the plans above. |
| `d010.md:56,60`, `items.csv:79` | FIRM | ladder | `s01.md:49` requires five minutes of modeling followed by five minutes trying **a different example**. The teacher tells students how the Huejotzingo community recorded demands and joined a legal challenge, then models that contrast. The retry asks where Huejotzingo was and how its record could challenge demands. Both facts have just been supplied for that very case. The minutes exist, but the required independent transfer does not. | Reserve the Huejotzingo account for the retry. Model the distinction between imposed control and community action using a different checked colonial account alongside the present CNI passage. Give the retry group the Huejotzingo evidence without the sentence explaining its legal use. Retain the full five-minute retry, private scan and return. Update the home reading and print directions accordingly. |
| `d010.md:52,86` | SOFT | content | The instruction points to Venezuela immediately before naming the victory at Boyacá. The battle was in present-day Colombia. Neither route explicitly moves the map pointer there, so students could locate the battle in Venezuela. The [campaign account, section 8.3](https://openstax.org/books/world-history-volume-2/pages/8-3-spanish-south-america) distinguishes these locations. | Say “Locate Venezuela, then move west into New Granada, in present-day Colombia, where Bolívar’s army won at Boyacá in 1819.” Retain this distinction in the shorter campaign tour. |
| `d010.md:66`, `e10.md:14` | SOFT | content | The printed 10G link and the checked 10G ledger URL differ. `sources.csv:44` explicitly leaves the printed location for a browser check. The [checked Spanish edition](https://adhilac.com.ar/?p=938) supplies the addressee and relevant paragraphs. | Point the printed 10G reference to the checked edition and remove the outstanding-link note when the replacement is verified. |
| `d012.md:34`, `d013.md:33`, `ledger.csv:130,2191` | SOFT | other | The day 12 case row groups the port count and fair-trial decree together. The decree actually opens day 13 and has its own correct row there. The pages themselves are correctly sequenced. | Remove the fair-trial decree from the day 12 case entry. Retain the day 13 entry. |
| `d013.md:55`, `u01-3/sources-6.md:12`, `items.csv:28` | SOFT | ladder | The regional grid's sufficient sample repeatedly uses France's restored monarchy. The assigned Vienna sentence says that European powers restored ruling families, without identifying France as one of those restorations. Other named European comparisons remain available, so this does not make the grid unsolvable. | During the earlier Vienna comparison, identify the Bourbon restoration in France explicitly and have students record the country on the timeline. The existing [Vienna reference](https://courses.lumenlearning.com/suny-worldhistory/chapter/the-congress-of-vienna/) supports it. Preserve the blank grid. |
| `d013.md:67`, `items.csv:14` | SOFT | key | The sufficient E13 sample says American independence left slavery intact but leaves the specific promise and affected group implicit. The question expressly asks for both. The response criterion itself permits a correct, complete answer. | Begin the sufficient sample “The American Declaration promised equality, yet enslaved people remained enslaved after independence.” Keep the regional comparison and concluding inference. |
| `d015.md:43,53`, `parallel.md:14` | SOFT | content | The Baltic strip recombines the Pomeranian gain already printed in `u01-2/maps-2.md:14` with the Livonian loss from `u01-2/sources-3.md:16` and `e3.md:17`. The combined question differs from the assessment, but the evidence offers little distance from the immediately preceding correction. | Supply a different checked pair of dated territorial observations showing Sweden's earlier expansion and subsequent retreat. Keep the question about the reversal and the requirement to distinguish the territories. |

### Counts

**2 FIRM, 6 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 10 | 2 | 2 |
| 11 | 0 | 0 |
| 12 | 0 | 1 |
| 13 | 0 | 2 |
| 14 | 0 | 0 |
| 15 | 0 | 1 |

### Data fixes for the lead

- `items.csv`, `s01-X10`, retain the ID, raise version 3 to 4, and replace part (b) with the question in the first finding. Replace the second look-for in `answer` and `steps` with “Infer the intended response from Bolívar’s selection and audience and explain the resulting limit on his testimony.” Update the sufficient sample to demonstrate that inference.
- `items.csv`, `s01-X13`, retain the ID, raise version 2 to 3, and replace the opening sentence of the sufficient sample as specified above.
- `ledger.csv`, day 12, `kind=case`, change `invented port count and fair trial decree for spaced retrieval` to `invented port count for spaced retrieval`, through the ledger's prescribed correction procedure.
- `sources.csv`, 10G, retain the checked ADHILAC URL and remove the pending original-link sentence once the printed reference matches.
- Add the distinct colonial modeling source and, if adopted, the replacement Baltic source to `sources.csv` with their actual selections, rights, use, days and verification dates. Do not mark either checked in advance.
- `days.csv` days 10 and 11 still name ETSU chapters as the base, while `source-map.csv` records `etsu-06-south-america` and `etsu-08-latin-america` as cut and the section as original. Replace the two `base:` clauses with `original regional accounts and separately attributed sources`. Preserve the retrieval, candidate and sensitivity notes.

### For the layer above

1. **E10 audience question.** `s01.md:133` and `u01-5.md:27-33` jointly require identification of the reader in the supporting material and ask students to reproduce that identification. Adopt the revised audience question in both places. Preserve the named movement, governing difficulty, intended response and limitation on testimony. The [Sherwell selection](https://faculty.chass.ncsu.edu/slatta/hi216/documents/bolivar/sbjamaica1815.htm) and [Spanish edition](https://adhilac.com.ar/?p=938) support retaining the office evidence and the named addressee.
2. **Modern interpretations in the assessment.** `LESSON-DAY.md:441-446` requires attributed paraphrases of copyrighted modern interpretations and says never to quote them. `s01.md:105-106` and `u01-5.md:101-103` require the opposite, including both sentences of Moyn's answer verbatim. `sources-14.md:24-34` follows that specific assessment instruction. Resolve the conflict upstream by authorizing attributed paraphrases that retain Hunt's enduring legacy claim and Moyn's qualification about common English speech and historical continuity, or by recording an explicit exception to the governing lesson rule. Preserve the unseen comparison, the two applications and both experts' distinct positions. The [Hunt address](https://historycooperative.org/journal/the-world-we-have-gainedthe-future-of-the-french-revolution/) and [Moyn interview](https://www.magazine.columbia.edu/article/human-rights-newer-you-think) confirm the interpretive distinction. This is a repository instruction conflict, not a legal determination.
3. **Day 10 source selection.** `s01.md:133,230` specifies the Spanish paragraph in translation, whereas `u01-5.md:27` specifies the Sherwell rendering. The current piece summarizes the latter. State consistently that the selection is a summary of the office passage, with the Spanish edition used to check context and addressee. Preserve the inference about administrative experience for the student.

### Checked / not checked

- **Mechanical checks.** Both requested `dayshape.py report` commands returned zero findings for this section. The eight reported plan exceptions concern later units. The filtered `lesson.py check` produced no lines for `courses/world-history-ii/u01-5/`, although the overall command exited 1. `frame.py check world-history-ii` returned zero failures.
- **Engines.** Days 10 to 13 have visible retrieval, `Show: mark the page` with teacher intervention, individual source work and an exit. Day 14 uses the Check exemption. Day 15 has a visible sort, four repair categories, an independent parallel task and an individual exit. The shorter routes retain the individual checks and closing evidence.
- **Minutes.** The following sums include the stated distribution, collection and repair windows. Simultaneous written responses and seated partner exchanges were counted concurrently.

| Day | Full route | Short route | Individual block | Home |
|---|---|---|---:|---:|
| 10 | 10 + 5 + 12 + 13 + 10 = 50 | 10 + 5 + 7 + 13 + 10 = 45 | 13 | 37 |
| 11 | 5 + 7 + 5 + 13 + 5 + 15 = 50 | 5 + 7 + 5 + 13 + 15 = 45 | 13 | 38 |
| 12 | 5 + 7 + 5 + 18 + 5 + 10 = 50 | 5 + 7 + 5 + 18 + 10 = 45 | 18 | 39 |
| 13 | 3 + 5 + 2 + 26 + 10 + 4 = 50 | 3 + 2 + 26 + 10 + 4 = 45 | 26 | 40 |
| 14 | 3 + 42 + 5 = 50 | 3 + 42 = 45 | 42 | 50 |
| 15 | 5 + 15 + 20 + 5 + 5 = 50 | 5 + 15 + 20 + 5 = 45 | 20 | 38 |

- **One adult and marking.** Day 10 permits 180 seconds for retry handling and scanning, at most six seconds per student before handling. Day 13 permits 120 seconds for the objection check, four seconds per student before any recheck. These are tight simultaneous written checks, without enough evidence to call them impossible. Day 13's exchange preserves six minutes of feedback and four of revision. Day 14's individual allocations total 42 minutes. Marking at 30 students gives 15, 30, 30, 10, 240 and 10 minutes respectively. The extended marking burden is disclosed.
- **Reading load.** Used `lesson.words()` with expanded item stems and inspected the associated readings. Day 14 has 432 student-page words and 256 source-sheet words before the stated oral exclusions. Removing the 144 words of oral prompts and notices and 138 words of legal material and manufacturing glosses gives 406 independently read words. The P3 master has approximately 175 words of context and selections, requiring about 117 words per minute for its stated 90 seconds. I found no demonstrated mandatory printed-reading overrun. Variable peer writing and actual classroom reading speeds were not measured.
- **Hand-offs.** Checked day 9's retained grid and private cue, E10 through E13 returns, both outline comments, the delayed scoring of revised work, the assessment return, the saved E13 priority and the E15 return recorded for day 16. The next section plan names the return at `u02-1.md:17,90`. No written `d016.md` was present to verify its implementation.
- **Safety and access.** Checked the paper alternatives, private exchanges, missed-work arrangements, living-community attribution, explicit treatment of coercion, and absence of required personal disclosure or reenactments. Inspected the map content and labels. Visual finish and rendered pagination were outside this read.

#### Question-by-question teaching and answer exposure

| Question | Teaching evidence | Answer exposure checked |
|---|---|---|
| E10(a) | `d010:40-56,62`, `sources-10:10-14`, earlier sourcing at `d001:42-44` | The reserved office list supports a new governing inference. It does not give a completed explanation of the staffing problem. |
| E10(b) | `d001:42-44,62`, `d010:54,62` | `e10:10` supplies the reader and intended support. FIRM above. |
| E11(a) | `d011:38-50,62` | Checked `sources-11`, the regional comparisons and `e11:14-18`. Paraguay and Italy are reserved. Students must make the comparison. |
| E11(b) | `d010:56`, `d011:42,54-58` | Checked both community accounts and `reading-11:10-14`. Students must distinguish present testimony from proof of past conditions. |
| E12(a), (b) | `d001:46-50`, `d007:38-54`, `d009:40-52`, `d012:38-54` | `e12:10-16` supplies the rival tests. A specific dated application and its evidence remain for the writer. |
| Both supporting outlines | `d012:38-54`, `outlines:10-28` | The headings and empty fields supply no completed rival applications. |
| E13(a) | `d005:38-48`, `d007:38-54`, `d008:42-54`, `d009:40-52` | Checked the declaration excerpts, index, attachment and invented claim. The answer requires selecting a qualified result for a group. |
| E13(b) | `d010:42-56`, `d011:38-62`, `d013:55-63` | The revised grid is submitted before the new prediction. The regional teaching examples are available for recall. |
| Assessment 1 | `d002:39-51`, `d003:40-52` | No completed mechanism and exception appear in the booklet or P1 to P5. |
| 1a | `d002:37-53`, `sources-2:10-14`, `e2:10` | The two causes and settlement results must be retrieved. |
| 1b | `d003:40,52,62`, `sources-3:10` | No policy, dependence and design explanation is supplied. |
| 1c | `d003:44,54`, `sources-3:14-16`, `e3:12-18` | The separate reform, extension and regional spaces cue the structure only. |
| 2 | `d003:42,50-52`, `sources-3:12` | The booklet does not supply the removal reason or parliamentary constraint. |
| 3 | `d004:42-54,64`, `sources-4:10-12` | The four categories are named. Their causal interaction is not given. |
| 4 | `d005:38-48,64`, `d006:37-41`, `d007:54` | P1 supplies unfamiliar legal evidence. The chronology and dated judgment still require independent reasoning. |
| 5 | `d005:40,64`, `e5:10`, `d008:42-54`, `d009:40-58` | P2 establishes Haitian lawmaking authority. Students must identify the French comparison and supply the two revolutionary rows. |
| 5a | `d009:40-58`, `d012:50-54`, `d013:49-63` | The E9 grid is withheld. The blank attachment requires the American entry and four explicit comparisons. No additional answer is requested on day 14. |
| 6 | `d010:50-56`, `d011:38-62` | P3 provides manufacturing and import evidence. The spoken century supplies context as planned. Students must compare and recall two living peoples. |
| 6a | `d006:47-49`, `d010:42-56`, `d011:38-62`, `d013:55-63` | The nine pairs require selection and combination. The named restoration example needs the clarification above. |
| 7 | `d001:46-58`, `d007:42-54`, `d012:38-54` | P4 and P5 supply the positions. The agreement, disputed continuity and application are not worked in advance. |
| 8 | `d007:38-54`, `d012:40-54` | Checked P2, P4, P5 and question 7. The shared premise may carry over as the key permits. The freedom application and political test remain distinct. |
| 9, revised argument | `d001:42-58`, `d007:38-54`, `d012:38-58`, `d013:33-63` | The seven voices are available. The attachment contains no completed argument or counterclaim response. |
| E15(a), (b) | `d006:41`, `d012:38-54`, `d015:32-55` | Checked all five parallel strips, the repair language and `e15:10`. No earlier task settles the June judgment or identifies the missing venue evidence. |

- **Outside sources.** In addition to the sources linked in the findings, I checked the [Huexotzinco Codex overview](https://www.loc.gov/static/classroom-materials/huexotzinco-codex/documents/overview.pdf) and [account of the legal challenge](https://blogs.loc.gov/kluge/2022/06/a-16th-century-codex-tells-a-story-of-resistance-to-colonial-rule/), [Mexican independence](https://openstax.org/books/world-history-volume-2/pages/8-2-spanish-north-america), [Brazilian independence](https://openstax.org/books/world-history-volume-2/pages/8-4-portuguese-south-america) and [Central American Federation](https://history.state.gov/countries/central-american-federation).
- The living-community passages and oral rendering were checked against the [Congreso Nacional Indígena](https://www.congresonacionalindigena.org/que-es-el-cni/) and [ECUARUNARI](https://ecuarunari.net/quienes-somos/). The regional teaching was also checked against the [Salvadoran land account](https://countrystudies.us/el-salvador/24.htm), [Palmares account of resistance](https://www.gov.br/palmares/pt-br/departamentos/protecao-preservacao-e-articulacao/serra-da-barriga-1/quilombo) and [French voting chronology](https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/histoire/le-suffrage-universel/la-conquete-de-la-citoyennete-politique-des-femmes/chronologie-du-droit-de-vote-et-d-eligibilite-des-femmes).
- The reserved economic passages were checked against [World History Volume 2, section 9.1](https://openstax.org/books/world-history-volume-2/pages/9-1-the-second-industrial-revolution). The constitutional selections were checked against the [1804 Haitian declaration](https://mjp.univ-perp.fr/constit/ht1804.htm), [1805 Haitian Constitution](https://mjp.univ-perp.fr/constit/ht1805.htm) and [1789 French declaration](https://www.elysee.fr/la-presidence/la-declaration-des-droits-de-l-homme-et-du-citoyen).
- **Limits.** This was a contributor page read. It did not replace the blind key read, sensitivity study, complete rights review, or classroom trial. Historical details outside the linked checks were assessed against the supplied curriculum and source records, with general historical background from memory. Timing judgments are estimates. No FIRM depends solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:world-history-ii:10": {"courses/world-history-ii/u01-5/d010.md": "ae43ea5f7dd48e4e"}, "day:world-history-ii:11": {"courses/world-history-ii/u01-5/d011.md": "a0a967d3cf73a8b9"}, "day:world-history-ii:12": {"courses/world-history-ii/u01-5/d012.md": "de713273c9013186"}, "day:world-history-ii:13": {"courses/world-history-ii/u01-5/d013.md": "693559c097d27c31"}, "day:world-history-ii:14": {"courses/world-history-ii/u01-5/d014.md": "1e8d465b595e36cd"}, "day:world-history-ii:15": {"courses/world-history-ii/u01-5/d015.md": "567f70b2660346c6"}} -->
