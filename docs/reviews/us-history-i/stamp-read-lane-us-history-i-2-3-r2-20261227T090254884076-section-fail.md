STATUS: FAIL  
Line: section us-history-i 2.3

I read the complete section plan, all 14 non-day pieces, the six days, the unit plan and the relevant course rules and ledger rows. The assessment preserves the five unit tasks, both journalism routes and the separate readiness records. The section needs a repair to the placement of continuing readiness work before the final read. The correction bank is substantially stronger than the directions for assigning it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-3.md:147-149`, `opener.md:10` | FIRM | engine | Day 30 assigns the continuing Order repair to Teach and Court to Together. `LESSON-DAY.md:187-188` places repairs in Warm-up or On your own. `s02.md:52` specifically assigns remaining readiness gaps to the opening and a small group during pairs or independent work. The two repairs consume four minutes outside those slots. | Keep the eight-minute opening and its five-minute E29 repair. Make Teach seven minutes, Together six and On your own eighteen. Use two separate two-minute correction intervals at the start of independent work, followed by the existing fourteen-minute policy and election work. Give unaffected writers the existing crisis and statutory-condition annotations. Retain the five-minute E29 group within the fourteen minutes. Update the opener, day 30, day 29 Tomorrow and both handback rows together. |
| `u02-3.md:29-36` | SOFT | content | The four ticket descriptions reproduce the questions in wording different from `items.csv:237-240`. E31's plan asks which entries complicate the promise, while the actual ticket expressly requires reasoning about each entry. The actual ticket preserves the intended coverage. | Use the exact four ledger stems in field 3. Keep the teaching restrictions and explanatory notes separately. |
| `u02-3.md:126`, `opener.md:10` | SOFT | timing | The first three minutes require the return, two prompts, writing, card ordering, debt placement and a scan of both records. The preceding section uses six seconds per sheet for comparable scans (`d028.md:46`). At that rate, 30 × 6 = 180 seconds before directions or writing. A faster simultaneous check is possible, but the page does not describe one. | Put both brief responses in fixed positions on the card face. Allow one minute for the prepared folder and prompts, one for writing and one for a simultaneous raised-page scan of the two marked positions. Use the later closed retries for the detailed record. |
| `opener.md:20`, `key.md:33` | SOFT | handoff | The teacher must consult the section plan to determine which case matches the priority. The key explains the numbering offset but lacks the component-to-case lookup. `LESSON-DAY.md:313-314` expects the day and opener to stand alone. | Add a private lookup to the opener or key covering all 29 cases, including component-only gaps and the distinction between the printed case number and item suffix. |
| `u02-3.md:5,114-229` | SOFT | other | The header omits the day range and counts by kind specified in `UNIT-PLAN.md:237-238`. The individual blocks do not identify their kinds either. The ledger supplies them unambiguously. | Add days 29-34, three Understanding, one Application, one Check and one Respond. Identify the kind in each day block. |

Counts: 1 FIRM, 4 SOFT.

**Data fixes for the lead**

- `handbacks.csv:111`, `s02-P29-6`, change `where` from `together` to `own`, retaining two minutes.
- `handbacks.csv:112`, `s02-P29-7`, change `where` from `teach` to `own`, retaining two minutes. Specify Order first and Court second in the two notes.
- Preserve both separate day 19 readiness records and the existing E29 handback.

**For the layer above:** none.

**For the layers below:** Day 30 needs a concrete exercise of authority over noncitizens. Day 32's scoring example uses a clause outside the permitted selections. Days 33-34 need one consistent priority and correction assignment. The corresponding findings are counted in the days report.

**Checked / not checked**

- Read `lessons.txt` first. Checked the unit plan in full, the applicable frame and scope lines, defaults, engine rules, lesson rules, section-plan requirements and relevant CSV rows. Checked the earlier source sheets and teaching passages needed to establish the assessment ladder.
- Both verbose `dayshape.py` reports completed. All eight reported exceptions are in unit 5. None names section 2.3 or its days.
- The full filtered `lesson.py check` encountered a sandbox temporary-directory error. The direct nonprinting day and piece checks returned no FAIL for any of the 20 files. The repository-wide nonprinting retry had not finished at reporting time. `frame.py check us-history-i` returned zero failures.
- Checked the constitutional and chronology evidence against the [Articles of Confederation](https://www.archives.gov/milestone-documents/articles-of-confederation), [Constitution](https://www.archives.gov/founding-docs/constitution-transcript), [ratification vote totals](https://www.archives.gov/founding-docs/constitution-q-and-a) and [Puyallup Tribe's account of the Boldt decision](https://www.puyalluptribe-nsn.gov/news/reflecting-on-50-years-since-the-boldt-decision/).
- Checked the quotations against [Federalist 10](https://avalon.law.yale.edu/18th_century/fed10.asp), [Brutus No. 1](https://teachingamericanhistory.org/document/brutus-i/), [Douglass's editorial](https://macmillan.yale.edu/glc/our-paper-and-its-prospects) and the [Library of Congress opening editorial and issue caption](https://www.loc.gov/exhibits/african-american-odyssey/free-blacks-in-the-antebellum-period.html). Both clean inserts reproduce the day 28 quoted selections. The [Smithsonian exhibit](https://www.searchablemuseum.com/black-newspapers-issues-for-the-times/) confirms the March 30 issue, but its linked scan supplied no readable text for an independent transcription check.
- The unpublished Alien Enemies Act background was outside the student tasks. I did not independently verify its dated litigation update. No finding rests on remembered historical facts. Timing estimates are untested classroom judgments.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:2.3": {"courses/us-history-i/u02-3/cases-1.md": "445b659aafe499f8", "courses/us-history-i/u02-3/cases-2.md": "b3c5e4159e0817bd", "courses/us-history-i/u02-3/cases-3.md": "9d451c053064b30f", "courses/us-history-i/u02-3/cases-4.md": "83f7f6bc1f26d60f", "courses/us-history-i/u02-3/cases-5.md": "c0e7835283caa61e", "courses/us-history-i/u02-3/insert-a.md": "d2ccdf12f0e2bcac", "courses/us-history-i/u02-3/insert-b.md": "1f050ea2c5f1b1fb", "courses/us-history-i/u02-3/key.md": "f31b66ec38359b3e", "courses/us-history-i/u02-3/opener.md": "63ece99f42a89ee5", "courses/us-history-i/u02-3/readiness.md": "e10fdeae6e21e856", "courses/us-history-i/u02-3/response.md": "defd367094f0cc9a", "courses/us-history-i/u02-3/sources-29.md": "e9e59c4ac7b8c8f3", "courses/us-history-i/u02-3/sources-30.md": "7fd8911c89867f57", "courses/us-history-i/u02-3/sources-31.md": "1fd20eabecc884d9", "docs/courses/us-history-i/u02-3.md": "10a6090af4193293"}} -->
