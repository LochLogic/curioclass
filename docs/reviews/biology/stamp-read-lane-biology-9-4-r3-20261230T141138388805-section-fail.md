STATUS: FAIL  
Line: section biology 9.4

I read `u09-4.md` and all nine non-day pieces in full, against the unit plan, relevant course rules, assessment records and earlier teaching. The transfer sequence preserves the distinction between a forecast and a trial, and the scoring grid correctly totals 100 points. Two FIRM findings remain. The marking allocation contradicts the unit plan, and the readiness preparation makes an incorrect generalization about multiplication.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u09-4.md:119-120,132` and `courses/biology/u09-4/grid.md:26` | FIRM | timing | `s09.md:162` allocates 90 teacher minutes after day 139. The section requires 240. Its own arithmetic is correct: 300 + 100 + 20 + 60 = 480 seconds per student, and 480 × 30 ÷ 60 = 240 minutes. The unit allows only 180 seconds per student. Even the transfer and short responses alone require 150 minutes under the section's estimate. | Resolve the upstream allocation as specified below. Retain component marking, private cues, separate literacy advice and both marking sessions. Do not compress the estimate to 90 minutes. |
| `docs/courses/biology/u09-4.md:143` | FIRM | content | “Changing both the number of users and use per user changes the total” is false in general. The prerequisite actually teaches a counterexample in `courses/science-grade-7/u06-4/d144.md:129`. Both factors change, but 10,000 × 40 = 20,000 × 20 = 400,000. The statement also differs from `hard-to-see.csv:140`. | Replace the sentence with the ledger wording, “The number of users and the amount each uses can rise together.” Keep the multiplication explanation until after readiness collection. |
| `courses/biology/u09-4/front.md:19-34`, `reverse.md:9-24` | SOFT | lost | The staged packet contains item 1 and the evidence for items 2 through 4, but the latter prompts occur only in the plan and item records. A teacher following the packet's reveal directions needs another way to present them. The prompts do exist, so this is a delivery risk rather than a missing assessment item. | Put item 2A and its closing instruction on the front. Put 2B through D, 3 and 4 on the reverse, with separate covers for each release. The expanded counts would be about 180 front and 144 reverse, within the 205 and 155 limits. Alternatively name the exact staged board prompts in the administration directions. |
| `docs/courses/biology/u09-4.md:45,67` | SOFT | mechanical | The quoted item 3 omits the ledger's “For the revision,” which distinguishes the revised result from the first trial. Short prompt 1 differs from both `items.csv:859` and `short.md:11`. | Copy the complete stem of `s09-E3` and the exact stem of `s09-E5` into the plan. Keep the existing ledger rows. |
| `docs/courses/biology/u09-4.md:164,176` | SOFT | other | The plan still calls biology sections 5.3 and 9.1 through 9.3 planned only and asks for pieces already present. Days 66 and 124 through 138 now exist. | Update the availability note and remove the completed packet, panel, grid and strips from the outstanding work list. Retain the contingency for unavailable earlier work. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead: none. The correct population statement already exists in `hard-to-see.csv:140`. The assessment stems already exist in `items.csv`.

For the layer above:

- `docs/courses/biology/s09.md:162` needs a revised marking allocation. Replace 90 minutes with 240 estimated teacher minutes, split into 120 after school and 120 that evening before day 140, subject to timing the first folders. The supporting calculation is in finding 1.
- `docs/courses/biology/scope-and-sequence.md:180` promises local-to-large-scale comparisons on day 139. `s09.md:84-91` and the four saved products do not explicitly assess that comparison. Day 129 teaches it and saves the work (`d129.md:52-58`), but the report checklist and its look-fors do not require it. Add a required evidence-based comparison of one local intervention with the larger-scale proposal to the retained impact evidence, with a stated scoring location and revision opportunity. Resolve this in the unit assessment specification before changing the lower pages.

For the layers below: day 140 has two SOFT findings in the days report. No additional day-level FIRM. Day 139 has no lesson file in this checkout and was outside the requested day read.

Checked / not checked:

- Read `lessons.txt` first, the complete section and unit plans, all nine pieces, applicable defaults and rules, relevant frame and scope lines, and the relevant rows of the course ledgers.
- Both verbose dayshape reports completed with no finding naming section 9.4 or day 140. The normal lesson check encountered the sandbox's unavailable temporary directory. Its print-disabled rerun reported zero failures for all nine pieces. `frame.py check biology` returned zero failures. Printed pagination and physical answer space remain unverified.
- Verified the packet values against unit field 5. The ordinary phased design passes, its drought trial misses adults and pollutant, and the 88-credit revision passes with zero water and power margin. The starred grid components give 4 × (18 + 2 + 5) = 100.
- Day 139 timing is 7 + 9 + 7 + 7 = 30 transfer minutes, 4 + 4 + 4 + 3 = 15 short-response minutes, and 3 + 2 = 5 checking and collection minutes. The plan explicitly requires a protected 47-minute minimum when the private check is omitted. The 30 duplex packets consume the entire 60-side allowance.
- Expanded the question references with the lesson word counter. Current front, reverse and short panels contain 164, 69 and 72 counted words respectively.
- Checked the assessed questions individually against teaching and possible answer exposure.

| Item | Teaching evidence | Answer exposure checked |
|---|---|---|
| `s09-E1` | `d125.md:40-52`, `d126.md:43,59` teach fragmentation, measurable and descriptive conditions, and constraints. | Public needs and the clean diagram provide observations. The later thresholds remain covered. |
| `s09-E2` | `d131.md:40-58`, `d132.md:49-57`, `d133.md:57`, `d135.md:41-57` teach forecasts, tests, mechanisms, margins and refinement. | The forecast closes before the dry trials. Neither panel supplies the completed audit or uncertainty judgment. |
| `s09-E3` | `d128.md:53-59,97`, `d130.md:44-48,58-60`, `d131.md:46-50` teach change, attribution, dissolved material and directed returns. | The reverse supplies observations. Students must compare measurements, construct the loop, classify its direction and identify a limit. |
| `s09-E4` | `d126.md:43-45`, `d134.md:49-55`, `d135.md:57`, `d137.md:53` teach screening, trade-offs and revised rankings. | The front supplies a priority order, but its justification and the four-way evaluation remain student work. |
| `s09-E5` | `d125.md:50-52`, `d134.md:49-51` teach service reliability and binding limits. | The fixed supply and doubled demand are new. The packet supplies the requirement, not the retest argument. |
| `s09-E6` | `d124.md:53-55`, `d127.md:47-55`, `d128.md:59` teach species counts, invasive pressure and matched comparisons. | No predator-control comparison is given in the packet. |
| `s09-E7` | `d072.md:43`, `d130.md:44-48` teach food limitation and feedback direction. | The reservoir stem supplies the causal chain but leaves its return and contrast to the student. Transfer answers are closed. |
| `s09-E8` | `d126.md:43-45`, `d134.md:55` teach binding constraints before rankings. | Fishing access is a stated condition. Students must explain why the new offer fails it. |
| `s09-E9` | `d126.md:59`, `d128.md:57` establish and revise the Mill matrix. | Previously produced evidence, first scored here. |
| `s09-E10` | `d131.md:56-58`, `d132.md:55-57`, `d133.md:57`, `d135.md:57` establish the Version log. | Original forecast, failure and both revisions retained. No repeated performance. |
| `s09-E11` | `d130.md:58-60`, `d131.md:50`, `d133.md:55` establish feedback evidence and revision. | The original and advised revision are scored together. |
| `s09-E12` | `d134.md:55`, `d135.md:41`, `d137.md:53` establish the ranking, feedback and revision. | The saved comparison is the scored evidence. |

- Checked the worldwide fragmentation and spawning-access claim against [Barbarossa and colleagues, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7035475/), the section's linked background research. The classroom trial values are explicitly invented. The error hypotheses are marked from memory in the unit and section records.
- Paper-only activity, privacy, no required community impersonation, no stream visit and no hazardous equipment. No rendered figure in this section required a factual correction. No classroom trial or independent print inspection was conducted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.4": {"courses/biology/u09-4/changed.md": "23e4562e80e7a9e5", "courses/biology/u09-4/front.md": "166dd91f75f817c0", "courses/biology/u09-4/grid.md": "9c90395dc676aa25", "courses/biology/u09-4/key-mill.md": "e8ec91467796cab9", "courses/biology/u09-4/mill.md": "b50269f3f03c6b55", "courses/biology/u09-4/opener.md": "dd985313c6dffd82", "courses/biology/u09-4/repair.md": "764595449eecef18", "courses/biology/u09-4/reverse.md": "ed2ce8d5c1850979", "courses/biology/u09-4/short.md": "14471203869ea07e", "docs/courses/biology/u09-4.md": "3aec4dada884f363"}} -->
