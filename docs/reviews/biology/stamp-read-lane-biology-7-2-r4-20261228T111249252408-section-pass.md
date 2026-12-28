STATUS: PASS
Line: section biology 7.2

I read `docs/courses/biology/u07-2.md`, all four section pieces, the complete unit plan, the relevant course rules and ledger rows, and the three accompanying days. The section is ready for Claude's final read. The four-factor explanation develops coherently across the three days, the research and invented records remain distinct, and the assessment cases require fresh applications. The remaining section findings are SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-2.md:7` | SOFT | other | The header omits the day range and counts by kind required by `UNIT-PLAN.md:237-238`. Both can be recovered from the day blocks. | Add “Days 99 to 101. One Understanding day and two Application days.” |
| `docs/courses/biology/u07-2.md:20,82,103` | SOFT | content | Unit plan `s07.md:115-117` distinguishes daily notebook evidence from the section ticket. Day 99 identifies its loose notebook leaf, but day 100 leaves the status of its collected response implicit. | State that E99 and E100 are the final notebook entries, collected on numbered loose leaves and returned to the notebooks. E101 is the section ticket. |
| `docs/courses/biology/u07-2.md:109-125` | SOFT | engine | The reason for the explicit engine is given, but the reason for putting Partners before On your own is implicit. `ENGINES.md:72` asks the plan to explain that swap. The relocated five-minute group also leaves 12 independent minutes on the 45-minute path. That is 26.7% of the shortened block and within the share tolerance in `ENGINES.md:81,155-156`. | Explain that Partners comes first so students can resolve the inheritance error before revising the fish model. State the shortened schedule's 12 independent minutes explicitly. |
| `courses/biology/u07-2/opener.md:31` | SOFT | timing | The general correction routine gives 150 seconds for 30 responses, or five seconds each. Day 99's B repair asks the teacher to check a prediction, two independent tests and a challenge. That allows 1.25 seconds per feature on the largest path. A compact written response could fit, but the format is unspecified. | Require four short labeled entries for `s07-P99-8`. Have students underline the conflicting result and keep their entries visible during the scan. |

Counts: 0 FIRM, 4 SOFT

Data fixes for the lead: none for section 7.2.

For the layer above: none.

For the layers below: The day 101 to 102 handoff loses two promised independent retries on the receiving page. See the days report. The section plan already routes both correctly.

Checked / not checked:

- Read `lessons.txt` first, followed by the section, `cross.md`, `opener.md`, `runs.md`, `substitute.md`, days 99 to 101, and the specified governing documents and data.
- Checked HS-LS4-2 and HS-LS4-1 against `parts.csv:20-21`, the unit assessment and the course's limits. The section prepares item 2 without exposing its lizard case.
- All three exit stems match their `items.csv` rows after the separately required invented-data label. Checked the associated wrong answers and repair letters.
- Verified the fish evidence against [Colosimo and colleagues, 2004, Figure 1 and Results](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The 360 fish, 160 markers, ten missing readings, linkage-group result and modifier effects are supported. The evidence does not establish a particular lake pressure.
- Checked the selection and theory explanations against [National Academies, Evolution Resources](https://www.nationalacademies.org/evolution-resources) and [Teaching About Evolution and the Nature of Science, chapter 5](https://www.nationalacademies.org/read/5787/chapter/5).
- The expected misconceptions about need and acquired differences are identified as from memory in the plan. I did not independently establish their prevalence.
- Both verbose `dayshape.py` reports returned no finding for this section or its three days. `frame.py check biology` returned zero failures.
- The unrestricted filtered lesson check stopped because the sandbox had no writable temporary directory. The read-only course-specific check with printing disabled returned zero failures across all seven files. The full text-only rerun also reported zero failures for the three day files before the remaining repository checks continued. Printed dimensions were not checked.
- Paper supplies, three records per trio, no-kit alternatives, invented-data labels and belief privacy were checked. No physical investigation hazard was present. No classroom trial was conducted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.2": {"courses/biology/u07-2/cross.md": "be2cc3d0fdc65fc0", "courses/biology/u07-2/opener.md": "81e411c67b125786", "courses/biology/u07-2/runs.md": "6b519dad97307c02", "courses/biology/u07-2/substitute.md": "54c9385952eb0b5d", "docs/courses/biology/u07-2.md": "607162589863b703"}} -->
