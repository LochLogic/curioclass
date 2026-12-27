STATUS: FAIL  
Line: section biology 3.1

I read the section plan and all eight non-day pieces in full, against the unit plan, relevant course rules, ledger rows and cited background sources. The investigation has a coherent progression from dry-mass evidence to atom accounting. Three FIRM findings prevent a pass. The practical route needs a supervision limit, the student planning task loses replication, and the prescribed fresh-mass repair changes the comparison required by the unit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-1.md:55,97-105` | FIRM | safety | The plan provides a live rotation for ten trios with one teacher. That is 30 students. The [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction) cited in `s03.md:186` explicitly identifies more than 24 students as exceeding safe supervision by one teacher. The general instruction to switch when supervision falls short leaves the stated 30-student route available. | Make the supplied-record route explicit for one adult with 30 students. Retain live handling only where supervision, occupancy, equipment and washing capacity meet the cited guidance. Carry this condition into `opener.md:27` and `d027.md:26-30,48-50`. |
| `u03-1.md:57,79` | FIRM | lost | `days.csv:27` requires students to “Plan replicated cohorts.” The teacher prepares three matched sets, but the student plans only three groups, one baseline, one light and one dark. Those are three different roles within one comparison. There is no independent repeat in the student's planning task. `items.csv:166` confirms that a single set earns the full answer. | Supply a three-row planning diagram with baseline, light and dark columns. Have each student designate three independent matched sets of ten per group, identify each destructive baseline and mark the intended difference. Keep the two-minute planning slot by preprinting the grid. Update P26-6 and carry the plan into day 27. |
| `u03-1.md:40,102` | FIRM | handoff | `s03.md:143` and `errors.csv:18` prescribe comparing one cohort before and after drying for error D. The section substitutes a towel or pad. This demonstrates water uptake but loses the named repair involving the plant cohort. The substitution continues in `opener.md:23` and `d027.md:56`. | Give an invented paired fresh and dried mass record for the same harvested cohort. In the existing second five-minute slot, have students identify the water contribution and explain which measurement supports a dry-matter comparison. Retain the pad as an optional illustration. |
| `u03-1.md:43,78,102,126` | SOFT | engine | The investigation has 45 nominal independent minutes across 150 minutes. The two day 26 teacher models consume ten of those minutes. For students receiving both day 27 repairs and the day 28 repair, the plan does not specify how much of each five-minute contrast remains individual work. The run requires 30 individual minutes. | Within each five-minute repair on days 27 and 28, reserve one minute for the teacher contrast and four for individual application. This protects 10 + 8 + 14 = 32 individual minutes across the run, including the students receiving every repair. |
| `u03-1.md:25-31,73,95,121,142` | SOFT | content | The exit keys and hard-to-see statements have been paraphrased from their ledger rows. For example, E28's printed key includes carbon dioxide and water as the sources of sugar, while `items.csv:129` gives a shorter evidence explanation. The underlying science agrees, but the copies do not agree word for word. | Use the canonical exit stems, look-fors and hard-to-see statements verbatim where the plan reproduces them. Keep additional teaching explanations separately labeled. |
| `u03-1.md:49,53` | SOFT | other | The statement about staying within the unit allowance needs reconciliation with `scope-and-sequence.md:232,238`. The four assigned student sheets alone require 30 × (2 + 2 + 2 + 1) = 210 printed sides. The provisional allowance is 60 sides for the entire unit. The four half-slip runs and day 27 reverse add another 75 sides, bringing this section to $8.55 at the scope's $0.03 per side. | Specify a reusable display and notebook route for the ordinary prompts and count the remaining individual printing. Report the actual section printing requirement against the unit allowance. |
| `u03-1.md:157` | SOFT | lost | The plan calls for new graphs for the runner and pea-pore cases and a supplied comparison diagram. The runner graph can be drawn from the supplied values. No corresponding pore graph or comparison diagram appears among the pieces. Students can still answer the prose questions. | Include the comparison diagram with the replication repair and add a small invented pore comparison representation, or explicitly describe the pore reminder as a verbal case. |

**Counts:** 3 FIRM, 4 SOFT.

**Data fixes for the lead:**

- `items.csv:166`, `s03-P26-6`, stem: “Plan three independent matched sets. In each set mark the starting group and the one condition you will vary.”
- For that row, update `answer`, `steps` and the successful `samples` response to require three independent sets, each with ten matched plants per baseline, light and dark group, a separate harvested starting group and light as the intended difference. Retain the existing fresh-mass misconception.
- `days.csv:28`, day 27 `safety`, append “Use supplied records for a class of 30 with one teacher. Live handling requires adequate supervision and facilities.”
- Keep `errors.csv:18` unchanged. Restore its prescribed cohort repair in the teaching materials.

**For the layer above:**

- `s03.md:165-171` and `frame.md:125` should specify the supervision condition for the equipped route. The cited [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction) identifies 24 students as the supervision threshold for one teacher. Preserve the supplied-record route for the stated class of 30.
- Reconcile the provisional 60 printed sides per unit in `scope-and-sequence.md:232` with the individual evidence and exit requirements before treating the stated unit allowance as sufficient.

**For the layers below:** Restore replicated planning on day 26, the cohort-based D repair and safe practical route on day 27. Address the independent reading loads identified in the days report.

**Checked / not checked:**

- Read `u03-1.md`, `cohorts.md`, `family.md`, `leaf.md`, `opener.md`, `readiness.md`, `record.md`, `return.md` and `series.md` in full.
- Read `s03.md` in full, the relevant frame and sequence lines, defaults, engine rules, lesson instructions, section-plan rules and requested ledger rows.
- Both verbose shape reports produced no finding for section 3.1 or days 26-29. Other biology sections have findings. `frame.py check biology` returned zero failures.
- The full lesson check did not finish in the sandbox. With printing disabled it reported zero failures for all four days. Direct read-only calls to its piece checks and additional piece gates returned no failures for all eight pieces. Printed fit was not verified.
- Verified the fast-cycle account against [The Carbon Cycle](https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle/), the transfer of reserves and inclusion of roots, shoots and cotyledons against [Growth and Allocation of Dry Matter in Bean Seedlings](https://hrcak.srce.hr/file/49504), pages 204-205, and the safety qualifications against [Safety and School Science Instruction](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction). The supplied classroom measurements remain invented practice records.
- Verified the day 38 plan supplies the two further matched records and separate longer gain promised here.
- Expected-error frequencies are anticipated from memory, as the plan states. Classroom feasibility estimates are unpiloted. No visual-quality judgment or independent blind key read was conducted.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:3.1": {"courses/biology/u03-1/cohorts.md": "bc1254bd6582a0c8", "courses/biology/u03-1/family.md": "bf41fab31d22a941", "courses/biology/u03-1/leaf.md": "14ba02e6ee10fc67", "courses/biology/u03-1/opener.md": "458c0f5ab6fd0467", "courses/biology/u03-1/readiness.md": "b717b98319819abf", "courses/biology/u03-1/record.md": "3b10075c4511a467", "courses/biology/u03-1/return.md": "141b65e3cf19af03", "courses/biology/u03-1/series.md": "da5ae50be27feecf", "docs/courses/biology/u03-1.md": "580c24ba514ec754"}} -->
