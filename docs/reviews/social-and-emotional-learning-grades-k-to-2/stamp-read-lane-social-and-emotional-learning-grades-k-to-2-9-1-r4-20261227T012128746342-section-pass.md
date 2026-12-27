STATUS: PASS
Line: section social-and-emotional-learning-grades-k-to-2 9.1

I read the complete section plan, all 15 non-day pieces, unit plan 9, the relevant course rules and data rows, and the receiving hand-offs. The section teaches all three intended skills, reserves distinct exit situations and provides credible rehearsals for unit assessment items 4–6. The ordinary, bridge and shortened schedules can fit their allocated minutes at the planning level. Three documentation issues remain. The day 84 timing fault belongs to the day page.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u09-1.md:39,97` and `ledger.csv:854` | SOFT | content | The ledger describes the lost crayon as “Day 84 help retrieval only.” The section deliberately brings it back for error M on day 85. Both uses are legitimate practice, and neither reveals the exit answer, but the record understates the case's use. | Amend the lost-crayon ledger note to cover both uses, retaining the separate dropped-crayon exit case. |
| `steps.md:7,11` and `ledger.csv:833` | SOFT | content | The ledger describes an open hand and waiting palm, then an eye and a hand beginning a job. The supplied card uses a question bubble and palm, then a pointing hand and arrow. The symbols support the intended moves, but the written inventory describes different pictures. | Update the model's ledger note to name the actual four symbols in their printed order. |
| `opener.md:10–16` | SOFT | safety | The opener supplies the classroom disclosure procedure and directs home adults to the health guidance. The home route depends on following that link. `health/APPROACH.md:80–83` specifies that the parent guidance names the two help services by purpose. | Put the two service names and purposes directly beside the existing home instruction, retaining the link and the direction to involve another trusted adult. |

**Counts:** 0 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `ledger.csv:854`, `u09-1`, day 84, `case`, `lost crayon`. Replace `note` with `Day 84 help retrieval and day 85 error M request repair.`
- `ledger.csv:833`, `u09-1`, day 83, `model`, `help and start cues`. Replace `note` with `Question bubble and waiting palm for offering help. Pointing hand and arrow for noticing and starting a job.` Use the ledger's prescribed update mechanism.

**For the layer above:** none.

**For the layers below:** Day 84's written Warm-up assigns its second minute to retrieval and leaves the planned one-minute contrast without time. See the days report. The other day findings are SOFT.

**Checked / not checked:**

- Read `lessons.txt` first, then the complete section and unit plans, all pieces, relevant frame and scope lines, DEFAULTS, engine rules, lesson-day requirements, section-plan rules and the specified AGENTS.md provisions.
- Checked RD3, RS8 and SM6 against `parts.csv:52–54`, the local standards and `s09.md:17–19,79–81`. The three section-owned assessment items have teaching opportunities for each required move.
- Checked the section's three exit stems against `items.csv:380–382`, their wrong-answer rows and `key1.md:11–15`. All three stems and the key's answer and look-for text match the corresponding data.
- Checked the bridge arithmetic. Four minutes opening + one minute pause model + five minutes puzzle exchanges + 150 seconds modeling + 90 seconds paired application + three minutes private work + three minutes exit = 20 minutes. The weekly combination also totals 20 minutes. The four-session-short replacement opening totals five minutes.
- Checked the paper materials, picture content, invented cases, adult-only distress rule, disclosure route, private records, bilingual family note and omission IDs. No factual picture contradiction with an exit key was found. Visual quality and formal translation review were outside this read.
- Verified the external alignment against [What Is SEL?](https://casel.org/what-is-sel/), [What Is the CASEL Framework?](https://casel.org/fundamentals-of-sel/what--is-the-casel-framework/) and the cited [Terms of Use](https://casel.org/terms-of-use/). The local standards and original situations supply the specific teaching language. No external factual finding rests on memory.
- Both `dayshape.py report` commands found no fault in section 9.1. The unrelated plan finding was day 27 in section 3.2. `frame.py check` returned zero failures.
- The ordinary lesson check stopped because the sandbox provided no writable temporary directory. The filtered retry with browser printing disabled returned zero failures for all 15 pieces and all three days, despite a repository-wide exit code of 1. The independent course-filtered check also returned zero failures. Printed page and slip fit were not verified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:9.1": {"courses/social-and-emotional-learning-grades-k-to-2/u09-1/83.md": "4d5cdfb6e765bba1", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/84.md": "0454d96aecb15694", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/85.md": "7f61018c89efc9b7", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/family.md": "555e23b62dec0a5d", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/fold.md": "c298113ee5d9ab82", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/jobs.md": "b13c7363c2c09120", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/key1.md": "b7feea648cf33fe1", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/log.md": "6daf8f407f19a621", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/loose.md": "3f7cb2891689c501", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/meter.md": "105eb75afb7d9c5e", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/opener.md": "e790917ac01e708a", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/record.md": "330f61ceacc5780f", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/shelf.md": "7a9a55f9e89b9b56", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/sort.md": "3ffd32d797f58619", "courses/social-and-emotional-learning-grades-k-to-2/u09-1/steps.md": "ee4bd3e57b6afbff", "docs/courses/social-and-emotional-learning-grades-k-to-2/u09-1.md": "68f206796536b0a3"}} -->
