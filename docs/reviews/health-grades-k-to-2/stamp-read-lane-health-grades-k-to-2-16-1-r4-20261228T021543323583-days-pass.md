STATUS: PASS
Line: days health-grades-k-to-2 79-80

I read both days in full, the section plan and all ten accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the earlier materials and hand-offs. Both days teach the intended body-safety skills without requiring personal disclosure. The assessment uses new situations and preserves independent evidence. I found no FIRM fault in these two days. They are ready for the final read, with the timing and advance-notice cautions below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d079.md:18,76 | SOFT | handoff | The twice-weekly instruction correctly requires unit 17's notice four lessons before day 81. That deadline is day 77. When both sensitive units run, d077.md:19 assigns its two papers to unit 16, and d076.md:108 sends those papers early. Day 79 verifies a separate delivery that the earlier pages do not explicitly assign. | Retain day 79's verification. Add the earlier dispatch instruction to day 77 as detailed below. If verification fails, postpone unit 17 until its full notice period has elapsed. |
| d080.md:18,50,54 | SOFT | timing | Item 3 has almost no margin on the maximum-tally path. Thirty verifications at 3 seconds plus 20 additional tallies at 3 seconds consume 150 seconds. Covering takes 15 more, leaving 15 of 180 seconds for the scene and question before the first verification. Children can continue drawing during the scan, and the page provides overflow time, so the part remains runnable with fewer early tallies. | Specify that verification takes priority. Reserve 30 seconds for reading and 45 for uninterrupted answering, then 90 for verification and 15 for covering. Carry untallied responses into the announced overflow window at the existing rate. |
| d080.md:55,132 | SOFT | content | The day correctly pulls the current `s16-E4` stem from items.csv:855. Section plan u16-1.md:37 still gives the earlier wording. Both assess a benefit of telling again, but the two copies differ. | Keep the current item and its key. Update the section plan's quoted question to “How could telling one of them now help Inez?” |

**Counts: 0 FIRM, 3 SOFT.** Day 79 has 0 FIRM and 1 SOFT. Day 80 has 0 FIRM and 2 SOFT.

**Data fixes for the lead:**

- `materials.csv:371`, Separate preview notices. Add to `note` that when both units run twice weekly, the separate unit 17 preview and choice sheet must also go home by day 77, or earlier if actual dates require it.
- `sources.csv:195`, source `16G`. Change `date` from `undated` to `2026` and replace `undated` in `citation` with `2026`. The [educator reporting article](https://www.nea.org/nea-today/all-news-articles/understanding-your-duty-mandatory-reporter) displays September 23, 2026.

**For the layer above:**

- In `u15-1.md:147,168`, explicitly schedule the separate unit 17 papers by day 77 when both units run twice weekly. Carry that instruction into `d077.md:19,67`. Scope-and-sequence.md:273 places day 79 in week 28 and day 81 in week 29. Sending for the first time on day 79 cannot supply the required two weeks.
- In `u16-1.md:37`, synchronize the item 4 quotation with `items.csv:855`. Preserve the existing scoring requirement.

**Checked / not checked:**

- **Mechanical checks.** Both requested dayshape reports returned zero days or plans off their engine. `frame.py check health-grades-k-to-2` returned zero failures.
- **Lesson check.** The full filtered check stopped because the sandbox had no writable temporary directory. The repository's equivalent `lesson_course.py health-grades-k-to-2 79 80` with browser printing disabled reported zero failures across both days and their pieces. Printed page and ticket fit remain unchecked.
- **Engine.** Day 79 retrieves the earlier helper map at lines 36–44. Together checks every child's mixed picture and specifies correction at lines 48–54. Lines 68–70 provide five minutes of individual work with targeted coaching. Lines 72–76 and 101–103 provide the independent exit and return. Day 80 follows the Check engine's exceptions in ENGINES.md and additionally includes rehearsal, a visible signal, independent assessment and private retry.
- **Minutes.** Day 79 totals 5 + 5 + 5 + 3 + 5 + 7 = 30. Day 80 totals 5 + 13 + 5 + 2 + 3 + 2 = 30. Fifteen simultaneous pairs take 90 seconds per round. Day 80's first scan allows 40 × 5 + 100 = 300 seconds. Annual and short schedules preserve the adjacent teaching and response minutes. The alternative sort totals 1 + 4 + 10 + 1 + 9 + 5 = 30 minutes and requires the separately assigned adult. Both pages specify what happens without coverage.
- **Marking.** Day 79 allows 30 × 20 seconds = 10 minutes. Day 80 explicitly budgets 30 + 5 + 3 = 38 minutes. The later repair windows are separate from unit 17 and day 84.
- **Reading and access.** The check counted 17 and 43 student-page words respectively. The teacher reads or signs the additional scripts, scenarios and questions. Independent reading stays within the 60-word limit. The supported response and private clarification routes preserve access without requiring speech.
- **Safety and pictures.** I inspected the setting drawings, scripts, ordinary alternative, record, bilingual task and disclosure instructions for content. No depicted contact, compulsory disclosure, marked answer route or factual picture conflict found. Visual quality, local procedures, actual staffing and classroom execution remain untested.

**Exit and assessment evidence**

| Item | Where taught | Answer exposure checked |
|---|---|---|
| `s16-X79` | d079.md:42–54,60. Another trusted listener can act when help has not come. | Lines 62–76, arrival.md, lines.md and the student page. Kit's school choice and protective reason remain the child's own. |
| `s16-E1` | d079.md:48–60,70 and lines.md:13–27. Addressing a listener, reporting the event and requesting help. | d080.md:38–52, booth.md and spaces.md. Jo's fixed report is withdrawn. Mo's message is new. |
| `s16-E2` | d079.md:42–54. Continue to another trusted adult. | d080.md:46–53 and fair.md. The previous answer is covered before the failed report is disclosed. No second listener or route is supplied. |
| `s16-E3` | d079.md:38,99. Silence does not make the child responsible. | d080.md:40–54 and choir.md. The scene supplies Inez's mistaken belief. The corrective model occurs after collection at line 69. |
| `s16-E4` | d079.md:42,48,54,60. A listener can act to protect the child and obtain help. | d080.md:54–55, choir.md and items.csv:855. The setup names trusted listeners but leaves the benefit to the child. The key correctly requires more than repeating that help is still needed. |

**Outside sources checked**

- [CDC HECAT, CHE-11](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_che.pdf#page=11) supports the unwanted-touch, trusted-adult and no-blame teaching. [Utah elementary prevention standards, page 4](https://schools.utah.gov/prevention/_childsexualabuseandhumantraffickingprevention/Minimum%20Standards%20for%20Elementary%20Student%20Instructional%20Materials.pdf#page=4) supports persistence until help arrives.
- [National Health Education Standards](https://shapeamerica.org/standards/health/new-he-standards/) supports the two practice indicators.
- [Australian Institute of Family Studies disclosure guidance](https://aifs.gov.au/resources/practice-guides/responding-children-and-young-peoples-disclosures-abuse) and [educator reporting guidance](https://www.nea.org/nea-today/all-news-articles/understanding-your-duty-mandatory-reporter) support the response and reporting distinctions. Individual state requirements remain for local confirmation.
- [Child Welfare Information Gateway, page 5](https://artifacts.childwelfare.gov/public/documents/what-is-child-abuse-neglect-recognizing-signs-symptoms.pdf?VersionId=09Onrqkk1hD1tkCnyOFJs4EZDRjNHdTZ#page=5), [Childhelp](https://childhelphotline.org/), [Childhelp text instructions](https://childhelphotline.org/text/) and the [988 Lifeline](https://988lifeline.org/) support the stated service purposes and contact information.
- **Memory.** No external factual conclusion rests solely on memory. The plan's anticipated errors remain predictions, and its classroom timing remains untested.

**Fixed and re-checked: none** (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:health-grades-k-to-2:79": {"courses/health-grades-k-to-2/u16-1/d079.md": "2433eec5eeefb1db"}, "day:health-grades-k-to-2:80": {"courses/health-grades-k-to-2/u16-1/d080.md": "02ca09cfd5692088"}} -->
