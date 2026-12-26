STATUS: FAIL
Line: section science-grade-8 5.3

I read `u05-3.md`, all 13 pieces, the full unit plan, the relevant course rules and ledger rows, and the five day pages. The genetics progression, probability models and separation of the mid-unit assessment cases are sound. Two faults prevent a pass. The draft master does not enforce the required separation of prompts, and the source-sheet instructions conflict about whether students receive clean readings for their individual synthesis.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `drafts-120.md:10-24` | FIRM | content | `u05-3.md:38,174,178` requires the nursery prompt alone on the front and both pond prompts on the reverse. The master uses ordinary Markdown headings. The blank-piece renderer in `scripts/lesson.py:3654-3660` produces two ordinary headings without a page break. Covering the reverse as directed in `d120.md:25` does not reliably conceal P1 and P2. | Insert an explicit print page break immediately before Side 2 in the master. Keep P3 alone on the front and P1 and P2 together on the reverse. Verify the two printed sides and the separate cover over P2. |
| `u05-3.md:77,125,149,174,178` | FIRM | handoff | Line 174 requires clean copies for P3, but line 178 directs teachers to reuse previously issued readings. Students mark those readings on days 118 and 119. The day 118 copy also has completed practice on its other side. Reusing it conflicts with the instruction to clear practice materials before the private draft. | Replace the reuse instruction with “Give each student a separate, unmarked copy of the three readings for P3. Collect it before P1. Keep the marked practice copy in the closed folder.” Name the clean copies in the day 120 print instructions and materials record. |
| `readings-118.md:10-26` | SOFT | content | The section offers numbered source references at line 77, and day 120 allows citations by number. The actual sheet has three unnumbered headings. | Number the three readings 1, 2 and 3 in their present order. Keep the agency names attached. |
| `feedback-118.md:2,8-12` | SOFT | other | The piece identifies itself as teacher feedback but is classified as a student blank. The renderer recognizes teacher keys by filename (`scripts/lesson.py:3377-3380,3649-3655`). The day instructions do protect the answers during prediction, so I found no demonstrated giveaway on an exit. | Make the feedback a teacher-only sheet using the supported teacher-piece convention. Preserve the covered sample strips and reveal each prediction check only after commitment. |
| `u05-3.md:171-174` | SOFT | engine | The plan puts Partners before On your own without stating the reason for the reversal required by `ENGINES.md:72`. The reason is apparent from the work. | Add that partners rehearse competing priorities before the individual synthesis and that all discussion notes are then put away. |
| `u05-3.md:221` | SOFT | other | The closing paragraph still lists existing pieces as work to make and leaves maize verification open, although `sources.csv:55` records the check and the supplied source supports the account. | Replace the completed-work list with the remaining print and classroom trials. Retain the unbuilt sampler and the memory qualification for error forecasts. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead: `materials.csv:244`, `Three agency readings`, change `note` to `Mark the practice copy on days 118 and 119. Supply separate clean copies for the day 120 draft and day 129 revision. Collect each clean copy after use.` Keep the existing days and per-student allocation.

For the layer above: none.

For the layers below: The home route loses the sample-size explanation on day 118 and the preparation of retained-record comments on day 120. The days report gives the fixes. Carry the clean-copy and draft concealment fixes through the day 120 print directions.

Checked / not checked:

- Read the recurring-fault list first, then the section, pieces, unit, relevant frame and scope lines, defaults, engine and lesson rules, assessment tests, and matching CSV records.
- Both verbose day-shape reports completed. Their findings concern Unit 4 only. `frame.py check science-grade-8` reported zero failures.
- The ordinary lesson check stopped because the sandbox supplied no writable temporary directory. The rerun with browser printing disabled reported zero failures for all 13 pieces and five days. The repository-wide process exited 1 without a scoped FAIL.
- Checked the rendered markup for the draft master in memory. Physical pagination and ticket fit remain unverified.
- Verified the maize account against [UC Davis, Maize History](https://rilab.ucdavis.edu/maize_history.html), crop methods against the [FDA crop methods page](https://www.fda.gov/food/agricultural-biotechnology/types-genetic-modification-methods-crops), and the medical passages against [What is gene therapy?](https://medlineplus.gov/genetics/understanding/therapy/genetherapy/) and [Ethical issues surrounding gene therapy](https://medlineplus.gov/genetics/understanding/therapy/ethics/). The intermediate cattle phenotype is supported by the [Piedmontese inheritance study](https://pubmed.ncbi.nlm.nih.gov/11811461/). The unit's direct cattle PDF address did not open through the web tool.
- Checked the graph positions, sampler counts, chromosome representations, privacy safeguards and coin controls. The anticipated misconceptions remain explicitly from memory. Classroom timing estimates are untested.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:5.3": {"courses/science-grade-8/u05-3/backup-117.md": "ca71998f1dbbc2c3", "courses/science-grade-8/u05-3/drafts-120.md": "8f3b19e78103c541", "courses/science-grade-8/u05-3/draws-117.md": "72afe008ab85c05e", "courses/science-grade-8/u05-3/feedback-118.md": "7474581fed81dbc1", "courses/science-grade-8/u05-3/maize-118.md": "541753c984fd7391", "courses/science-grade-8/u05-3/notice-119.md": "e7b774b620e73b74", "courses/science-grade-8/u05-3/opener.md": "4396d461900c0517", "courses/science-grade-8/u05-3/proposal-120.md": "3f78f6113c4fcb43", "courses/science-grade-8/u05-3/readings-118.md": "a8039eb291f5179e", "courses/science-grade-8/u05-3/sampler-118.md": "a6ebc04f00c28c0f", "courses/science-grade-8/u05-3/sheet1-121.md": "fe03a81c3343843b", "courses/science-grade-8/u05-3/sheet2-121.md": "6ab41660f3605efa", "courses/science-grade-8/u05-3/tally-117.md": "22eaef9df16b790e", "docs/courses/science-grade-8/u05-3.md": "7bdee9999882fb59"}} -->
