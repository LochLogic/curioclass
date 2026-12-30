STATUS: FAIL
Line: section world-history-ii 4.3

## Reader: clock (its own verdict: fail)

I read the section plan, all seven supporting pieces, the unit plan and the applicable course rules and data. I walked the 50-minute and 45-minute routes for one teacher and 30 students. The hand-copy preparation allowance for day 49 runs over its stated limit. The guided checks also need clearer instructions about which marks the teacher inspects.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md:57, opener.md:16-20, sources-49.md:36-46, key-49.md:8-26 | FIRM | timing | The additional 90 minutes must cover the private key, response leaves, checking, folding and filing. Day 49 requires both feedback choices and the three return contrasts on each loose response leaf. At the stated copying rate, 30 × (11 + 29) words ÷ 15 = 80 minutes. The 291-word private key takes another 19.4 minutes. That is 99.4 minutes before numbering, checking, folding or filing. | For day 49 allocate 12 hours for teaching sets, three hours for exit sets and 150 minutes for the remaining preparation. The actual exit evidence and question contain 79 prose words, requiring 158 minutes for 30 copies. This redistribution preserves the existing total preparation allowance. Update the opener and materials rows together. |
| u04-3.md:78,101 | SOFT | timing | Both guided checks allow 150 seconds. Day 48 explicitly requires an underline and a circle. Inspecting both separately costs 30 × 2 × 3 = 180 seconds before movement. Day 49 likewise names two features. The nine-minute parts have room to clarify the inspection, and a single combined mark could work. | Specify one diagnostic mark per student for the timed scan, with the other feature checked during the subsequent correction. Alternatively reserve 195 seconds for the two-mark scan, including 15 seconds of movement, and shorten the remaining discussion by 45 seconds. Keep the correction on both routes. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: In `materials.csv`, row 117 (`E49 | Evidence`), change the hand-copy allowance to three hours for up to 90 words per set. In row 138 (`Evidence and state positions`), change the additional preparation allowance to 150 minutes for day 49, explicitly including the response-leaf cue choices and three return contrasts.

For the layer above: none.

For the layers below: Day 49 needs time for the Warm-up redirection and for reading both independent responses before giving written feedback. Day 48 should specify the teacher's reading copy. See the days report.

Checked / not checked:

- Checked all section pieces, the relevant materials and handback rows, the daily preparation arrangements and the full and shortened schedules.
- Counted the hand-copy text with the repository's `words()` function after inserting the question stems. The counts exclude standalone numerals, making the copying estimate conservative.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course world-history-ii`. The course specifies 50 minutes and a 13-minute independent-work floor.
- No once-a-week route applies. The shorter school-year route leaves days 48 and 49 intact.
- Mechanical reports, historical source verification, keys and handoff completeness were outside this reader's assigned scope. No outside sources or memory-derived factual claims were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the section plan, all seven pieces, the unit plan and the relevant course and data rows. The historical sources support the teaching passages and both reserved interview extracts. One FIRM stands. The day 48 exit permits a broader answer about uncertainty than its scoring rule accepts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-ii/u04-3.md:25-29`, `items.csv:309` | FIRM | key | E48 asks “what remains uncertain.” The required scoring features specify the precise group size and an explanation of why it is uncertain. A student could correctly identify group deportation, explain that the excerpt leaves the departure date uncertain and connect the Constantinople executions to wider persecution. That answers the printed question but misses the required numerical uncertainty. This breaks `lessons.txt:56,63`. | Replace the question in both places with “Use E48. Explain what Bahadourian establishes about the departure, how precisely his account lets you describe the size of the group and why. What does Morgenthau’s report add about the reach of persecution?” Keep the existing required features and the unseen evidence. |

Counts: 1 FIRM, 0 SOFT

Data fixes for the lead: In `data/plans/world-history-ii/items.csv`, replace `s04-X48.stem` with the question above. Retain its answer, steps and samples.

For the layer above: `s04.md:105` gives January through April 1918 rifle totals of 994, 1179, 1388 and 1533 thousand. The returned evidence used on day 48, `u04-2/e47.md:24-28`, and source row `47D` give 1199, 1388, 1533 and 1687 thousand. `sources-47.md:36` places 994 in December 1917. Reconcile the unit plan with the latter sequence after checking [Ayres, diagram 26, printed page 64](https://archive.org/download/warwithgermanyst01unit/warwithgermanyst01unit.pdf). The external scan was inaccessible during this read. The discrepancy is confirmed internally and does not change the rising trend used in the repair.

For the layers below: Clarify the mechanic’s firsthand knowledge on day 48. Align the guided question and key on day 49 and reserve a different official statement for independent analysis.

Checked / not checked:

- Checked the reserved passages, speakers, routes and publication credits against [Survivor Accounts](https://genocideeducation.org/resources/survivor_accounts/) and the arrest and execution details against [Morgenthau’s telegram](https://history.state.gov/historicaldocuments/frus1915Supp/d1399).
- Checked historical scope and community attributions against the [United States Holocaust Memorial Museum](https://encyclopedia.ushmm.org/content/en/article/the-armenian-genocide-1915-16-in-depth), [Armenian Genocide Museum-Institute](https://www.genocide-museum.am/eng/armenian_genocide.php), [Seyfo Center](https://seyfocenter.com/) and [Greek Genocide Resource Center](https://www.greek-genocide.net/index.php/contact/about).
- Checked the official positions against [H.Res.296](https://www.govinfo.gov/content/pkg/BILLS-116hres296eh/html/BILLS-116hres296eh.htm), [S.Res.150](https://www.govinfo.gov/content/pkg/BILLS-116sres150ats/html/BILLS-116sres150ats.htm), the [2021 presidential statement](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/24/statement-by-president-joe-biden-on-armenian-remembrance-day/), [statement 91](https://avim.org.tr/en/Bulten/NO-91-24-APRIL-2025-REGARDING-THE-STATEMENTS-BY-AUTHORITIES-OF-SOME-COUNTRIES-ON-THE-EVENTS-OF-1915) and the [ministry’s separate answers](https://www.mfa.gov.tr/questions.en.mfa). The distinction between the two Turkish texts holds.
- Checked collecting, public opening and the gallery against the [Armenian Museum of America](https://www.armenianmuseum.org/history).
- No historical finding rests on memory. The plan’s anticipated errors remain predictions from memory.
- Mechanical checks, timing and handoffs were assigned to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan and all seven pieces against the unit plan, relevant course rules, ledger rows and adjoining lessons. The section preserves the two reserved exits, the distinction between historical evidence and state positions, and the progression toward portfolio item 3f. Three promises need repair before the final read. The first use of corroboration lacks its promised retrieval, the continuity repair differs from its register entry, and the day 50 return set outlasts two of its materials records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:53,76-77` | FIRM | ladder | `frame.md:106,113` requires a short retrieval task at the first use of corroboration, and `s04.md:35` explicitly assigns that retrieval to day 48. The clerk question retrieves speaker versus recorder. The next encounter is the teacher's worked comparison. Neither the plan nor `d048.md:37,45` gives students a turn to retrieve corroboration before the teacher supplies it. | In Teach, have everyone attempt the existing `s04-W48` question independently before revealing its steps. Ask writers to mark agreement and a limit, then model the two independent paths. Keep this initial attempt on the 45-minute route and omit only the repeated tracing. Update `d048.md:45` alongside the plan. |
| `u04-3.md:104`, `materials.csv:117,136,138` | FIRM | handoff | The plan, `opener.md:20`, `key-49.md:20` and `handbacks.csv:73` require both *Whose observation?* and *E49 \| Evidence* through day 50's retry. Their own `used_days` end on day 49. The enclosing folder lists day 50, but its contents' records disagree about when they are used. `u04-4/d050.md:16,19` also omits the first sheet's title and dependency. | Add day 50 to both materials rows. Name both carried sheets in day 50's materials and add `courses/world-history-ii/u04-3/sources-48.md` to its dependencies. Keep the folder intact until the retry ends. |
| `u04-3.md:49`, `errors.csv:90` | FIRM | handoff | Error T's registered many-miss repair calls for matching a dated collection notice to its community. `sources-49.md:26-28,44` supplies an institutional history and dates the public opening. It supplies no dated collection notice. The key and `handbacks.csv:73` instead direct students to connect collecting, the opening and today's gallery. These are different instructions for the teacher preparing day 50. | Align the register's `if_many` cell with the supplied community history and the existing handback instruction. Preserve the requirement to explain continuity using the community's own evidence. |
| `u04-3.md:43-49,76` | SOFT | handoff | Field 4 omits J and Y, although the opening assigns both. Its H contrast also combines the graph repair on day 48 with the different estimate repair on day 49. The preceding section's register and the receiving day supply the missing distinctions. | Add J and Y using `u04-2.md:58-59`. Split H into the measured-change contrast on day 48 and the event-versus-estimate contrast on day 49. |
| `u04-3.md:33`, `items.csv:310` | SOFT | other | The E49 question differs in wording from the row that prints. Both versions require contrary evidence and an independent record testing wider scope. | Replace the plan quotation with “Use E49. Which detail challenges that claim of free choice? Name an independent record that could test how widely this happened.” |

Counts: 3 FIRM, 2 SOFT

**Data fixes for the lead:**

- `materials.csv:117`, *E49 | Evidence*, change `used_days` from `49` to `49 50`.
- `materials.csv:136`, *Whose observation?*, change `used_days` from `48 49` to `48 49 50`.
- `errors.csv:90`, stretch `4`, letter `T`, change `if_many` to “Link Armenian community collecting and the 1985 public opening to today's gallery on Armenian life in the United States. Explain how this shows continuity.” Keep day `50` and the existing error and repair meaning.

**For the layer above:** None. The unit's retrieval requirement and its expectations for corroboration and survival can be met within the existing section.

**For the layers below:** Carry the day 48 retrieval change into Teach. Coordinate the day 50 materials correction with the receiving section. See the days report for the additional handoff findings.

**Checked / not checked:**

- Read the complete unit and section plans, opener, both evidence slips, both teaching sheets and both teacher keys. Traced the relevant standards, goals, item IDs, source reservations, error letters, materials and returns.
- Checked the course shape and both verbose day-shape reports. Neither report names section 4.3 or days 48-49. Eight findings concern other section plans.
- `frame.py check world-history-ii` reported zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The read-only `lesson_course.py world-history-ii 48 49` check with browser printing disabled reported zero failures across both days and their pieces. Printed sides and slip fit remain unchecked.
- Reviewed promises and safety boundaries only. Independent timing calculations, blind item solving and historical source verification belong to the other reads. No outside source or historical claim from memory informed these findings. The plan identifies its anticipated errors as memory-derived.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.3": {"courses/world-history-ii/u04-3/e48.md": "d7e18f8f0926aa48", "courses/world-history-ii/u04-3/e49.md": "8c00433bb2e96e4e", "courses/world-history-ii/u04-3/key-48.md": "80098013308b1152", "courses/world-history-ii/u04-3/key-49.md": "e9fcfbe2bc4bf16c", "courses/world-history-ii/u04-3/opener.md": "397d6d586f4aec36", "courses/world-history-ii/u04-3/sources-48.md": "e30f600eca3fd70e", "courses/world-history-ii/u04-3/sources-49.md": "2551b848bd62d907", "docs/courses/world-history-ii/u04-3.md": "d7db2984f0dafafd"}} -->
