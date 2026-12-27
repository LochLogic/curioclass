STATUS: FAIL
Line: days world-history-i 61-63

I read days 61–63 in full against the section plan, all 17 accompanying pieces, the unit plan, the applicable course rules and data, and the earlier teaching needed to verify the checks. Two FIRM findings prevent readiness for Claude’s final read. Day 62 reuses the teaching grids despite the reservation of fresh assessment maps. Day 63 gives the teacher more work than the protected readiness minutes can accommodate. The three days otherwise have coherent instructional sequences, and the assessment samples the required content. A separate scoring contradiction in the governing data needs the lead’s attention.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d062.md:15,105,129`, `coast-3.md:10`, `coast-6.md:10` | FIRM | content | `u04-4.md:43` reserves the A3 grid from teaching forms. Lines 53–55 require a fresh A6 coast and grid. `s04.md:94,104,122` requires a new outline and separate teaching and check forms. The entire 2,382-character A3 SVG interior is the opening portion of `d057.md:129`. All 3,899 characters of the A6 SVG interior likewise occur at the beginning of `d053.md:132`. The assessment removes the answer marks and scale bars but retains exactly the same coastline geometry, framing, grid intervals and positions. The label order changes correctly. The reserved grids do not. | Produce independent A3 and A6 assessment masters with different geographic framing and graticule intervals or origins. Keep north up, degree labels, historically accurate coastlines, the seven required placements, blank answer positions and the original scoring tolerances. Check all seven anchors against the replacement masters. Keep the teaching forms unchanged. |
| `d063.md:50–58,76–78` | FIRM | timing | `u04-4.md:172–173` protects 14 independent minutes followed by two five-minute readiness tasks. Kit 21 rule 7 includes distribution, movement and collection in the minutes. The day allocates 11 + 3 minutes to independent work, then promises five **full** minutes for each question. Sorting 30 revision strips at 10 seconds each consumes all 300 seconds of R1. The teacher cannot begin that complete sort before collecting the strips. Closing folders, turning sheets, covering the maps and collecting the final responses also have no allocated time. Even 15 seconds for each transition makes the total 50:30, or 45:30 after dropping the optional example. | Have students prepare the map cover and put their readiness sheet in position during the eleven-minute independent block. Collect completed revisions by row at the transition. Divide the teacher’s scan across both readiness windows, 15 strips × 10 seconds in each, and add the private cue in the same pass. Include the first collection and final return by row inside the respective five-minute task windows. Specify the brief transition allowance in each window. Preserve all 14 independent minutes and the ten-minute readiness block on both paths. |
| `d061.md:49,53,89,121–127` | SOFT | other | The section’s practice support at `u04-4.md:191` supplies a counterclaim frame and a gloss of source purpose. The day supplies a definition of counterclaim and the tribute gloss, but leaves out these two supports. The main task remains teachable through the earlier counterclaim work. | Add the optional frame “One might argue __ because __. Yet __.” and define purpose as what the writer hopes the reader will think or do. Keep the comparison model withdrawn. |
| `d061.md:31,47,53` | SOFT | timing | The fixed student reading is 304 words on the student page plus 17 on the evidence card and 19 in X61, totaling 340. That leaves 110 words under the 450-word cap for the returned material and the partner’s draft. The draft has no stated length. A longer partner paragraph could exceed the limit even before the returned comments are counted. The actual excess depends on student writing. | Ask for a concise draft of about 75–85 words and direct partners to read that paragraph. Limit solo rereading of returned comments and ticket material to the relevant flagged lines. Read shared credits aloud as the section provides. |
| `d062.md:129–131`, `items.csv:428–429` | SOFT | key | A6a supplies “Iberian kingdoms” immediately before A6b asks why the regions were not uniform nation-states. The key’s first sufficient explanation is that Iberia held several kingdoms. The plural label strongly cues that answer, although the student still has to express the historical reasoning. | In A6b ask for a specific historical example supporting the qualification. Accept named coexisting kingdoms, overlapping jurisdictions or divided princely authority. Keep all five placements and the historical explanation. |
| `d063.md:50–52`, `retry-63-2.md:32`, `key-routes-63.md:29` | SOFT | key | Strip 11’s camp is at 89.4° W. The keyed sites are only 0.22° and 0.26° away in longitude, so the permitted one-degree placement tolerance allows a correctly placed dot to fall on the opposite side of the camp’s meridian. The key gives the precise-site directions without explaining how to judge a consistent direction from an approximate mark. | Keep the precise-site directions as examples. Add that a direction accurately describing an accepted student mark earns the spatial reasoning credit. Alternatively, place the camp outside both longitude tolerance bands and update the directions consistently. |

**Counts: 2 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 61 | 0 | 2 |
| 62 | 1 | 1 |
| 63 | 1 | 1 |

**Data fixes for the lead**

- `days.csv:63`, day 62, `note`. Replace the existing note with “unseen source (bar item 7); E50 and the day 61 claim are unscored practice; score the earlier day 56 comparison only after written feedback and revision”. This restores agreement with `s04.md:102,120,284`, `d062.md:41`, the individual record and A9.
- `items.csv:429`, `s04-A6b`. For the SOFT improvement, use the stem “Give a specific historical example showing why these regions were not uniform nation-states.” Require an example that explains divided, changing or overlapping authority.
- `items.csv:524`, `s04-P63r11`. Add the accepted-mark qualification above to `answer` and the meeting sample. Apply the same qualification to the teacher’s strip key.
- `materials.csv`, add the missing teacher record row `diagnostic record,63,63,teacher file,room,One copy of diagnostic.md for the four separate unit 5 readiness decisions.` The day already lists and prints it, so its absence from the register does not prevent the activity.

**For the layer above**

`days.csv:63` directs scoring the closing claim after revision. The unit plan explicitly leaves it unscored in fields 2 and 5 and in its generated day list. The section plan agrees at lines 19 and 139. Correct the CSV note as specified above and regenerate its dependent table. Retain the existing day-level scoring decision. This is one upstream contradiction, excluded from the day fault counts.

**Checked / not checked**

- **Mechanical checks.** Both verbose `dayshape.py report` runs completed. Neither named section 4.4 or days 61–63. `frame.py check world-history-i` returned zero failures. `kit21.py check world-history-i` returned zero failures.
- **Lesson check.** The standard run failed because the sandbox had no usable temporary directory. The full text-only rerun and the targeted course check reported zero failures for all three days and all 17 pieces. The full repository run exited 1 outside this scope. Chrome print fit and ticket fit remain unverified.
- **Engine and minutes.** Day 61 has visible retrieval, a marked timeline with a scan and correction, the E60 group, twenty protected drafting minutes, revision and an independent exit. Its parts total 5 + 5 + 25 + 5 + 5 + 5 = 50. Day 62 correctly uses the Check exceptions. Its allocations total 4 + 7 + 4 + 4 + 4 + 6 + 8 + 8 = 45, followed by five for collection. Day 63 uses the Respond sort and two parallel group rounds, each 2 + 2 + 3 + 1 = 8, then fourteen independent minutes. Its nominal total is 5 + 16 + 5 + 14 + 10 = 50. The transition fault is recorded above.
- **Reading load.** Using `lesson.words()`, day 62 totals 331 + 17 + 20 + 24 + 53 = 445 words including the four inserts. Day 63 totals 209 + 82 + 100 = 391 on the longest numbered strip with its stated earlier-reading allowance. Day 61’s variable partner reading is addressed above. Kit 21’s teacher-page allowance applies.
- **Handoffs.** Checked the comparison feedback, revision, scoring and transfer through days 56–62, the E60 return, the delayed E61 repair, and the assessment return on day 63. The day 64–66 files do not exist yet. `u05-1.md:63–66,79–82,95` provides the intended receiving slots. Actual receipt of the revision cue and both diagnostic responses awaits those pages.
- **Safety and access.** Checked the opener, private feedback arrangements, religious and historical sensitivities, paper alternatives, accommodations and home routes. No unsafe activity or compelled personal disclosure found. Image appearance was outside this read.

**Question-by-question teaching and answer check**

| Check | Where taught or prepared | Where the answer was sought |
|---|---|---|
| X61 | `d058.md:38–50`, `d060.md:37–55`, `d061.md:31–49` | Day 61 summaries, discussion, claim, feedback and `card-61.md:10`. The paired praise and demand case is fresh. |
| A1a | `d050.md:42,125`, `d051.md:31–33` | Booklet questions 1–3 and all inserts. No supplied appointment or access explanation. |
| A1b | `d051.md:39–45,106–108` | Questions 1–3 and S. No completed art interpretation. |
| A1c | `d051.md:41,110`, `d052.md:33` | Question 3 and remaining booklet. The traditions are named, but the exchange and disagreement require recall. |
| A2a | `d052.md:39,123`, `d056.md:150` | Questions 4–8 and S. The petition does not supply the imperial and military relationship. |
| A2b | `d052.md:39,125`, `d053.md:31` | Question 5 and `axes.md:10–12`. Both dates and outcomes are absent. |
| A2c | `d052.md:41–43` | Questions 6–8 and S. Students must supply a function. |
| A2d | `d052.md:43,57,137–139` | Questions 6–8 and S. No supplied transmission explanation. |
| A2e | `d052.md:41,129–131` | Question 8 names the two effects and requires explanation of how rebuilding enabled them. |
| A3a | `d057.md:35,121,129` | Question 9 and `coast-3.md:10`. No answer dots. The reserved-grid breach is listed above. |
| A3b | `d057.md:37,121–123` | Question 10 and `axes.md:14–16`. The later bands are supplied as planned. The Classic interval is absent. |
| A3c | `d057.md:37–45,51,135–143` | Question 11 and both A3 inserts. The goods are supplied, but their relationship to urban life and authority must be explained. |
| A4a | `d058.md:38–46,113–117` | Questions 12–14. No completed causal explanation. |
| A4b | `d058.md:38,56` | Questions 12–14. No specified community loss is supplied. |
| A4c | `d058.md:40,115`, `d059.md:31` | Questions 12–14. No caption, image or completed source limit. |
| A5a | `d059.md:39–41,55,110–114`, `d060.md:31,53` | Questions 15–16. The components are named, but their administrative relationship is absent. |
| A5b | `d059.md:41,110`, `d060.md:31` | Question 16 and inserts. Neither place’s role is printed. |
| A6a | `d053.md:37,114–118,132` | Question 17 and `coast-6.md:10`. No answer dots. The reserved-grid breach is listed above. |
| A6b | `d053.md:37–39,57,116–118`, `d054.md:31` | Questions 17–18 and `coast-6.md`. The plural cue is identified above. |
| A7a | `d054.md:39`, `d055.md:31` | Questions 19–24. No income mechanism supplied. |
| A7b | `d054.md:39–51,110–114` | Question 20. The royal dispute is identified for comparison. The internal dispute and distinction must be recalled. |
| A7c | `d053.md:39,114`, `d056.md:40` | Question 21 and S. No local-defense explanation supplied. |
| A7d | `d054.md:37,104`, `d055.md:31` | Question 22. Neither role nor ideal is defined there. |
| A7e | `d055.md:37,104–108`, `d061.md:115` | Question 23 and enclosed sources. All charter readings are put away. |
| A7f | `d055.md:39,110`, `d056.md:32`, `d061.md:115` | Question 24. The participation limit requires a particular explanation. |
| A8a | `d011.md:39–45`, `d060.md:37–47` | `source-s.md:10–14` and question 25. Reading the parties from the fresh source is the intended skill. |
| A8b | `d060.md:37–55`, `d061.md:31–49` | S and question 26. Neither the inferred purpose nor the supported limit is supplied. |
| A8c | `d050.md:58`, `d060.md:49–55` | S and question 27. No independent verifying record is named. |
| A9 | `d056.md:38–54,147–154`, `d057.md:49`, `d058.md:54,66` | `d062.md:41,155`, individual record and A9 row. Six earlier judgments transfer once. No new student response. |
| X63 | `d063.md:32–52` and the earlier readings identified in `key-routes-63.md:19–60` | All seven retry masters, 42 guided contrasts, 42 independent cases, their item rows, original responses and teacher key. Checked the separation of guided and independent evidence. Strip 11 needs the tolerance clarification above. |
| R1 | `d023.md:37–48`, `u02-3/how-buddhism-traveled.md:32` | `d063.md:120–128`, both readiness masters and preceding repair materials. The journey is plausible from the record. Adoption and its barrier are left for the student. |
| R2 | `d023.md:38–48`, `d050.md:40`, `d060.md:49–55` | `d063.md:130–146`, both maps and R1. No route, carrier or completed inference is printed. |

**Outside source checks**

- The day 61 loan summaries agree with [Wang Anshi’s memorial](https://afe.easia.columbia.edu/main_pop/ps/ps_china-wang-anshi-crop-loans.htm) and [Cheng Hao’s remonstrance](https://afe.easia.columbia.edu/main_pop/ps/ps_china-chenghao-remonstrance.htm). The grain-payment rule and merchant exception agree with [Magna Carta, clauses 28 and 41](https://sourcebooks.fordham.edu/source/magnacarta.asp). County representation agrees with [Knights of the shire](https://www.parliament.uk/about/living-heritage/evolutionofparliament/originsofparliament/birthofparliament/overview/knights/).
- The tribute description is supported by [Codex Mendoza, folio 37r](https://commons.wikimedia.org/wiki/File:Codex_Mendoza_folio_37r.jpg). [Fernández Peychaux, page 116](https://revistas.uncu.edu.ar/ojs3/index.php/anuariocuyo/article/download/7131/5838/32483#page=26) supports the three-way land allocation on Poma 336 [338]. **Browser check** remains for the [original folio](https://poma.kb.dk/permalink/2006/poma/338/en/text/) and [Spanish transcription](https://es.wikisource.org/wiki/Nueva_cor%C3%B3nica_y_buen_gobierno/El_cap%C3%ADtulo_de_los_bienes_del_Ynga), which did not open here. I could not independently confirm the stores wording.
- A8 matches the supplied unit translation. The underlying [Japanese transcription, question 3, page 21](https://toin.ac.jp/univ/wp-content/uploads/sites/10/2026/04/0207_chireki_ippan_R8.pdf#page=21) supports the steward’s demands and the workers being turned back. The excerpt stops before the threats.
- Checked the additional factual retry details against [Song examinations](https://afe.easia.columbia.edu/songdynasty-module/confucian-scholar.html), [Todai-ji’s Great Buddha Hall](https://www.todaiji.or.jp/en/information/daibutsuden/), [Copan’s archaeological sequence](https://whc.unesco.org/en/list/129) and [the Andean road system](https://whc.unesco.org/en/list/1459/).
- The readiness map dates are supported by [Mauryan India and Ashoka’s Buddhist edicts](https://www.metmuseum.org/essays/mauryan-empire-ca-323-185-b-c) and [second-century Chinese Buddhist translations](https://languagelog.ldc.upenn.edu/nll/?p=46827).
- No FIRM rests on historical recall from memory. Remaining historical comparisons were checked against the supplied teaching pages and source register. I did not independently reopen every background reference. The transition seconds are explicit feasibility estimates, not classroom observations.

**Fixed and re-checked: none** (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:61": {"courses/world-history-i/u04-4/d061.md": "3abe5fa41c4ce891"}, "day:world-history-i:62": {"courses/world-history-i/u04-4/d062.md": "f620ec9e202299a6"}, "day:world-history-i:63": {"courses/world-history-i/u04-4/d063.md": "05d44c1fdcbb9c5a"}} -->
