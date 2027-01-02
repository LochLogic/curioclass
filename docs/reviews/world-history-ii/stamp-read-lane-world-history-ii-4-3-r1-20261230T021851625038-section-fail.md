STATUS: FAIL
Line: section world-history-ii 4.3

## Reader: clock (its own verdict: fail)

I read the section plan, all seven pieces, both days, the unit plan and the relevant course rules and data. The section needs another pass before Claude's final read. The preparation allowance cannot cover the hand-copied route, and the independent work assigned during the repair groups leaves fast readers without enough work. The 45-minute version also needs an explicit allocation that preserves independent work on day 48.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md:53,57,66,88 | FIRM | timing | The equipment-free route calls for individually hand-copied excerpts, within ten minutes of preparation. The exit evidence and question alone contain 65 words on day 48 and 64 on day 49. Even allowing an unusually fast one second per copied word, 30 copies take 1,950 and 1,920 seconds respectively, against 600 available. This excludes teaching sources, folding, filing and key preparation. | Specify separate advance preparation for 30 reusable teaching sets and 30 separately folded exit sets per day. Budget the handwriting explicitly, including the questions and evidence. Students mark notebooks and answer on individual slips. Reserve the ten daily minutes for arranging the prepared sets and returns. Add the estimates and storage instructions to materials.csv. |
| u04-3.md:79,100 | FIRM | one-adult | During each 300-second repair, the remaining students have only identification or checking work. On day 48 even allowing 60 seconds to reread, 60 to fill the two short cells and 30 to check leaves 150 seconds. On day 49 a fast reader allowing 20 seconds each for the six records and 30 seconds to flag missing dates also has 150 seconds left. Neither day supplies another task until the group finishes. These are walkthrough estimates. | On day 48 have the others complete the columns, cite the wording behind each entry and write one limit for each record. On day 49 have them make a dated attribution list and explain what each of two government statements cannot establish about the earlier events. Give returners the existing main writing tasks without requiring this additional work. Carry these directions into both day pages. |
| u04-3.md:59,69,79-80 | FIRM | timing | Day 48 provides five guided minutes inside fourteen independent minutes. The full route protects the thirteen-minute floor by converting Partners to solo work. Dropping Partners on the short route leaves only 14 − 5 = 9 minutes alone if the conference runs as specified. The incoming repair row, handbacks.csv:71, already supplies a workable alternative. | Specify one minute of guidance or cue reading and four minutes of independent written retry, including the final self-check, on both paths. This leaves 4 + 4 + 5 = 13 independent minutes before any additional revision minute. State the short allocation in the plan. |

Counts: 3 FIRM, 0 SOFT.

Data fixes for the lead: In materials.csv, add the advance handwriting, folding, private storage and notebook instructions to the `note` cells for `E48 | Evidence`, `E49 | Evidence`, `Whose observation?` and `Evidence and state positions`. Set `used_days` for `E48 | Evidence` to `48 49` and for `E49 | Evidence` to `49 50`. Add a room supply row for the board and writing implement used on days 48 and 49.

For the layer above: none.

For the layers below: Both warm-up scans exceed their allowances. Both short routes lose usable revision time for the last students. Day 49 also leaves an extended gap during the Together scan. Details follow in the days report.

Checked / not checked:

- Checked the full and shortened allocations, repair branches, preparation, marking, print quantities, existing paper pieces and private handling for 30 students.
- Confirmed the course shape with `scripts/dayshape.py shape --course world-history-ii`. The course meets daily. Its 154-day route does not combine either day in this section.
- Checked the stated safety arrangements for sensitive material. No unsafe activity found.
- Mechanical reports, question quality, historical source verification and independent hand-off review were outside this reader's assignment. Timing estimates are arithmetic walkthroughs, with no classroom trial or outside factual claims.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, the applicable course rules and the relevant data rows. I checked the historical sources directly and worked through the questions against the materials students receive. The section needs revision before the final read. Its principal problems are an exit that supplies a required inference, independent practice that repeats the guided case, missing source identification and a historical attribution stronger than its cited document.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:23-29`, `e48.md:12`, `items.csv:309` | FIRM | key | E48 requires students to establish that the group size is uncertain. The slip explicitly says “Hundreds gives an estimate.” It also supplies the group deportation in the preceding sentence. A student can reproduce the entire first required finding without interpreting Bahadourian's words. This breaks `lessons.txt:37` and the unit's requirement at `s04.md:109,118` that students reason from the supplied evidence. The separate diplomatic inference remains genuine. | Delete the estimate gloss from the plan and slip. Retain the short quotation and factual departure context. Ask “What does Bahadourian establish about the departure, and what remains uncertain? What does Morgenthau's report add about the reach of persecution?” Require the existing three features. |
| `u04-3.md:77-80`, `sources-48.md:16-28`, `d048.md:47-61` | FIRM | key | The plan uses Terzian and the policy history for both guided and independent work. The teacher models the publication label, supplies the escape in the neutral version, and guides identification of the experience and scope of the same records. P48a then asks for those same people, records and connection. The independent case breaks `lessons.txt:43`, which expressly requires a different case from the one guided. | Model provenance and corroboration using a separate, previously taught pair of records, such as the day 20 workplace accounts. Use those for the guided marks. Reserve Terzian paragraph 2 and the policy history for the individual comparison. Keep the two exit witnesses and Terzian paragraphs 3 and 4 reserved. Change the plan and day together. |
| `sources-48.md:18-24`, `d048.md:59` | FIRM | content | Students must identify the institution behind B. The heading gives the publication, *Holocaust Encyclopedia*, without naming its institution. The other institutions immediately below it concern different records. The required identification cannot be established from the page. Source 48C identifies the [United States Holocaust Memorial Museum](https://encyclopedia.ushmm.org/content/en/article/the-armenian-genocide-1915-16-in-depth). | Print “B. United States Holocaust Memorial Museum, Holocaust Encyclopedia” above the summary. Label the B column “Institution, policy and actors.” Preserve that attribution when the sheet returns on day 49. |
| `sources-49.md:14`, `u04-3.md:99`, `sources.csv:235` | FIRM | content | The sheet describes the April 24, 2025 statement as rejecting recognition statements. The [ministry's statement 91](https://www.mfa.gov.tr/no_-91_-bazi-ulkelerin-yetkililerince-1915-olaylarina-iliskin-yapilan-beyanlar-hk.en.mfa) and its [archived reproduction](https://avim.org.tr/en/Bulten/NO-91-24-APRIL-2025-REGARDING-THE-STATEMENTS-BY-AUTHORITIES-OF-SOME-COUNTRIES-ON-THE-EVENTS-OF-1915) reject foreign statements concerning 1915 without naming genocide recognition. Row 49C itself limits the evidence to the ministry's rejection. The lesson attributes a more specific proposition to that document than it states, breaking `lessons.txt:74`. The state's denial is independently documented. | Describe statement 91 as rejecting foreign statements about the events of 1915. Add a separate attributed paraphrase of the [ministry's published questions and answers](https://www.mfa.gov.tr/questions.en.mfa), under its question about describing 1915 as genocide, where it expressly rejects that designation. Identify this as evidence of state denial. Keep the historical finding of genocide explicit. |
| `e48.md:12`, `e49.md:12`, `u04-3.md:23,31` | SOFT | content | The slips identify published interviews without naming their collection. E48 also combines the first paragraph's recollection with Albistan, which appears in the following paragraph of the [published accounts](https://genocideeducation.org/resources/survivor_accounts/). The quotation itself is accurate. The abbreviated credit obscures the provenance distinction being taught. | Name the Genocide Education Project's *Survivor Accounts* on each slip. Identify the E48 quotation as paragraph 1 and its separate route context as paragraph 2, or omit Albistan and use the account's published locality heading. |
| `e49.md:12-14`, `items.csv:310` | SOFT | key | The introduction calls the departure a deportation. Students have already learned that deportation means forced removal. This gives them a second defensible way to challenge free choice without attending to Massikian's particular observation. The independent-record question still requires transfer. | Introduce the quotation with “Describing his family's departure from Kessab, Massikian recalls how they…” Keep the exact guard detail. Credit a supported explanation of coercion and an appropriate independent record with geographic reach. |

Counts: 4 FIRM, 2 SOFT

**Data fixes for the lead:**

- `items.csv`, `s04-X48`, retain the id, code, part and required evidence. Replace `stem` with the question in the first finding. Set `steps` to “Needed for has it: Identify group deportation, explain why the precise group size is uncertain, and connect independent evidence of persecution elsewhere to the wider pattern.” Advance the version.
- `sources.csv`, retain `49C` with its existing restricted use. Add `49E`, document, Turkish Ministry of Foreign Affairs, *Questions*, undated, [ministry questions and answers](https://www.mfa.gov.tr/questions.en.mfa), paraphrase only, grade 10 with context, day `49`, use `teach`, checked `2026-12-29`. Specify that only the ministry's own position on describing the events as genocide is used.
- `source-map.csv`, section `4.3`, add `49E` to the evidence arrangement. Update `ledger.csv`'s day 49 official-statements entry to distinguish the dated rejection from the separate explicit denial.
- `ledger.csv`, day 48 model entry, identify the separate guided comparison and the independent Terzian comparison. If Albistan remains on E48, record the paragraph 2 route context in the Bahadourian entry.

**For the layer above:** `s04.md:183` makes the same overly specific attribution to statement 91. Replace it with the bounded description and separate ministry source in the fourth finding. At `s04.md:119`, replace “armed guards establish coercion” with “the guarded departure is evidence of coercion and challenges free choice.” The [published account](https://genocideeducation.org/resources/survivor_accounts/) supplies the historical context, but the isolated observation is evidence supporting the inference. The section's wording at line 35 already makes this distinction.

**For the layers below:** Correct the day 48 guided and independent source sequence, carry the institutional credit into both days, and use the revised E48 and official-statement evidence. The separate question and scoring faults appear in the days report.

**Checked / not checked:**

- Checked all seven section pieces against the section and unit plans, relevant item, error, ledger, source, material and standards rows, and the applicable question rules.
- Verified the three [survivor accounts](https://genocideeducation.org/resources/survivor_accounts/), [Morgenthau's telegram](https://history.state.gov/historicaldocuments/frus1915Supp/d1399), [Holocaust Encyclopedia history](https://encyclopedia.ushmm.org/content/en/article/the-armenian-genocide-1915-16-in-depth) and [Armenian Genocide Museum-Institute account](https://www.genocide-museum.am/eng/armenian_genocide.php).
- Checked the [Seyfo Center](https://seyfocenter.com/), [Greek Genocide Resource Center](https://www.greek-genocide.net/index.php/contact/about) and [Armenian Museum of America history](https://www.armenianmuseum.org/history).
- Verified the [House resolution](https://www.govinfo.gov/content/pkg/BILLS-116hres296eh/html/BILLS-116hres296eh.htm), [Senate resolution](https://www.govinfo.gov/content/pkg/BILLS-116sres150ats/html/BILLS-116sres150ats.htm), [2021 presidential statement](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/04/24/statement-by-president-joe-biden-on-armenian-remembrance-day/) and Turkish ministry texts. No historical finding above rests on memory.
- The section has no new student drawings. Checked the returned day 47 poster images and graph code used during repair.
- Ran the read-only course shape command. Mechanical gates, minute accounting and handoff completeness were assigned to the other readers. No independent sensitivity study or classroom trial was undertaken.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan and all seven pieces against the unit plan, course requirements, relevant ledger rows and adjoining sections. The historical sequence, separation of teaching and reserved testimony, and unscored practice are consistent. Five FIRM findings remain. The section needs to restore the promised corroboration model, complete the source information, supply the missing retrieval case and reconcile its paper and print requirements before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:77-79`, `s04.md:23,35` | FIRM | lost | The unit explicitly requires the teacher to model corroboration on day 48. The section models recording a speaker and publisher, then asks students to connect two accounts. Neither step demonstrates how a historian tests agreement between independent records and limits the resulting claim. `d048.md:47-61` carries the same omission. | Include a short worked comparison in Teach or Together using a different, neutral pair of records. Demonstrate tracing the makers, identifying agreement and stating one limit. Retain Terzian and the policy history for student application and keep the reserved ticket details closed. Add the worked example to the item ledger. |
| `u04-3.md:23,31,128`, `e48.md:12`, `e49.md:12`, `sources-48.md:16-20`, `sources-49.md:14-16` | FIRM | handoff | E48 specifically promises identification of the published interview collection. Both slips identify a published interview without naming its collection or publisher. The source sheets and slips also lack the source-specific rights lines required by `LESSON-DAY.md:441-444`. The generic generated footer in `scripts/lesson.py:3577-3580` does not supply them. | Identify *Survivor Accounts*, Genocide Education Project, beside each interview. Add compact rights and attribution lines beneath the selections using `sources.csv:226-236`, distinguishing retained copyright and brief critical quotations, original paraphrases and the public-domain diplomatic report. Preserve the existing paragraph references and dates. |
| `u04-3.md:98`, `ledger.csv:604`, `sources-49.md:12`, `items.csv:359` | FIRM | lost | The plan and ledger promise an invented exhibition attendance report. The only printed item asks what an organizer might emphasize to attract sponsors. There is no report or attendance detail to mark, although `d049.md:41` directs the teacher to scan the emphasized details. | Supply a short, explicitly invented attendance report with contrasting details in `s04-P49w`. Ask which detail the organizer would emphasize and why. Update its answer, look-fors, sample, `key-49.md:12` and the day wording together. |
| `materials.csv:116-117,136`, `u04-3.md:59,98,102`, `handbacks.csv:72-73` | FIRM | handoff | The ledger ends both evidence slips on their issue days. Day 49 explicitly brackets the estimate on E48. Day 50 returns E49 and uses the family record and policy history for the denial repair in `d050.md:37`. Those two records are on *Whose observation?*, whose `used_days` ends at 49 and which day 50 does not list. A teacher preparing from the ledger could put away required evidence. | Extend the three `used_days` cells as specified below. Name the returned E48 and E49 evidence explicitly on the receiving materials lines. Add *Whose observation?* and its path to day 50 and keep it available through the repair. |
| `u04-3.md:116`, `DEFAULTS.md:7`, `scripts/lesson.py:3722-3727` | FIRM | mechanical | The plan promises daily print at 12 point or larger. All four student source and evidence pieces use `piece: blank`. The builder explicitly sets those pieces to 11 point for grades 9 through 12. This course is grade 10 in `data/plans/frames.csv:118`. | Apply a 12-point minimum to these four pieces through a course-compatible print style or a lead-owned builder correction. Recheck the full-sheet and half-slip layouts at that size. Keep the stated minimum. |
| `u04-3.md:41` | SOFT | other | “More than ten of thirty” gives the intended threshold for thirty students, but `UNIT-PLAN.md:114` and the opener use a proportion applicable to other class sizes. | Replace it with “If more than a third of the class miss”. |
| `u04-3.md:25,33`, `s04.md:118-119`, `items.csv:309-310` | SOFT | other | Both exit stems have several versions. The required historical reasoning remains consistent, so the paraphrases do not change credit or the action a teacher takes. | Use the existing `s04-X48` and `s04-X49` stems verbatim in the section plan and keep their item IDs beside them. |

**Counts: 5 FIRM, 2 SOFT**

**Data fixes for the lead:**

- `materials.csv:116`, `E48 | Evidence`, change `used_days` from `48` to `48 49`.
- `materials.csv:117`, `E49 | Evidence`, change `used_days` from `49` to `49 50`.
- `materials.csv:136`, `Whose observation?`, change `used_days` from `48 49` to `48 49 50`.
- `items.csv:359`, retain `s04-P49w` and raise its version. A suitable replacement stem is “An invented exhibition report says attendance rose from 80 to 120, but fewer visitors returned. Which detail might the organizer emphasize to attract sponsors? Why?” Require a detail connected to the organizer's purpose. Accept another defensible emphasis. Update the matching sample and key.
- Add a day 48 worked-example row for the independent-record comparison, using a new ID and a neutral case distinct from both exits. Record its case in `ledger.csv`.
- Keep the existing handback dates and five-minute return allocations.

**For the layer above:** None. The unit's corroboration and source requirements can be met within the section. The 11-point builder setting is a shared implementation issue for the lead.

**For the layers below:** Restore the ordered E47 retry, the promised questions and sentence frames, the practice-paper return, missed-practice arrangements, home and equipment-free directions, the paired provenance comparison and the separate routes for concurrent or persistent errors. The days report gives the locations and fixes.

**Checked / not checked:**

- Read the complete section and unit plans, all seven pieces, relevant course rules, ledger rows, previous and receiving day promises, and the later portfolio instructions.
- Checked the two reserved interview selections against the internal source reservations and traced the day 56 continuity selection. The earlier practice remains unscored.
- Both day-shape reports returned no findings for this section.
- `lesson.py check` stopped because the read-only sandbox provided no usable temporary directory. `frame.py check world-history-ii` returned zero failures. The course-specific lesson check with browser printing disabled returned zero failures for all seven pieces and both days.
- The print-size finding comes from the builder's explicit style rule. Rendered sizes and pagination were not tested.
- This was the assigned independent read of promises and mechanical checks. Historical source verification, blind solving, full timing and the separate sensitivity study were outside this allocation. No external or memory-derived historical finding is asserted.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.3": {"courses/world-history-ii/u04-3/e48.md": "1bb5379b04e6878c", "courses/world-history-ii/u04-3/e49.md": "bb10dd0eaad1bd35", "courses/world-history-ii/u04-3/key-48.md": "cdc4f6b61c61cba1", "courses/world-history-ii/u04-3/key-49.md": "48507fd063e66514", "courses/world-history-ii/u04-3/opener.md": "05ed516c8d0cb7d6", "courses/world-history-ii/u04-3/sources-48.md": "b2c5d013152490a8", "courses/world-history-ii/u04-3/sources-49.md": "896a1449ca3d2212", "docs/courses/world-history-ii/u04-3.md": "72a77e9286ca67cf"}} -->
