STATUS: FAIL
Line: section us-history-i 8.1

## Reader: clock (its own verdict: pass)

I read the complete section plan, all 18 non-day pieces, the unit plan and the relevant course rules and ledger rows. The section's ordinary 50-minute allocations and its 45-minute route can accommodate the work, including the separate readiness and exit repairs. Two preparation and staffing details need clarification. The day pages have additional timing faults listed below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:66,72-73,92 | SOFT | timing | The private three-minute absence sitting has no separate allowance in preparation. Regular preparation already uses 6 + 3 = 9 minutes, or 15 minutes on day 123 with the reusable pages. A separate sitting brings those totals to 12 and 18 minutes respectively. The plan places it before the return, so it need not consume lesson time. | State that an ordinary missed ticket requires an additional three supervised minutes before class when needed. Distinguish this from unfinished day 122 readiness and transfer work. |
| u08-1.md:136,139 and opener.md:18-20 | SOFT | one-adult | Mixed B and L groups on 126 can fit because the reusable pages contain both routes and the opener permits private checking. The two-minute contrast is tight if the teacher reads both groups' directions and models both contrasts aloud. Two separately delivered two-minute contrasts would take 240 seconds against 120 available. | Specify that the teacher voices both short directions first, then teaches the larger group while the other follows its printed comparison and checks privately. Retain the two independent minutes and final checking minute. |

Counts: 0 FIRM, 2 SOFT.

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 123 needs its absence instructions and actor-mark scan reconciled with the available minutes. Day 125 needs a workable scan of all three transit records. Day 127 needs an explicit source for the graph used in its opening.

Checked / not checked:
- Checked the section's preparation, marking, paper sets, board alternative, hand-backs, repair allocations and second opportunities against the unit plan and relevant CSV rows.
- Checked the course shape with `python -X utf8 scripts/dayshape.py shape --course us-history-i`. The course meets daily. No once-a-week version applies.
- The narrowed assignment excludes the mechanical reports, question review and independent historical source verification. No outside factual claims or memory-based historical judgments enter this verdict.
- Timing estimates are desk calculations for 30 students, untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 19 supporting pieces, the unit plan, the relevant course rules and the matching data rows. I traced the questions and their answers through the six lessons, including the alternative readings. The section needs one source correction before final review. The six reserved exit cases are distinct from their teaching examples.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/us-history-i/u08-1/sources-126.md:12`, `data/plans/us-history-i/sources.csv:660`, `items.csv:1115` | FIRM | content | The second Oregon case in `s08-P126-7` requires recognizing a referendum submitted by lawmakers. U8-51, the [Oregon Historical Society account](https://www.oregonhistoryproject.org/articles/historical-records/oregon-system-cartoon/), describes citizen petitions and recall but does not establish that the legislature could itself refer an act. The classification is historically correct. The recorded source does not support the particular route the question tests. This breaks lessons.txt 13. | Add the [1910 Senate account of Oregon's system, page 4](https://www.govinfo.gov/content/pkg/SERIALSET-05659_00_00-034-0524-0000/pdf/SERIALSET-05659_00_00-034-0524-0000.pdf#page=4). Credit it alongside the existing history. Explain that voters could propose a law by initiative and approve or reject a legislative act by referendum, including one referred by the legislature itself. Keep the three cases. |
| `courses/us-history-i/u08-1/dossier.md:10-18`, `data/plans/us-history-i/items.csv:1076` | SOFT | key | `s08-P126-5` offers a choice of original provisions. Its required-answer text supplies only the section 8 and cider route. Section 7 and notice 1000 support a different valid target claim. The general allowance for equivalent reasoning helps, but the alternative is absent from the actual look-fors. | Give a common minimum covering the question, two credited sources, their purposes, a target and a supported comparison. Add an example pairing section 7 with notice 1000. Credit evidence of an adulteration target without claiming that the notice establishes substitution specifically. |
| `courses/us-history-i/u08-1/opener.md:12`, `sources-128.md:18-31`, `data/plans/us-history-i/items.csv:1085,1128` | SOFT | key | The opener correctly supplies the Indiana alternative. The generated answers for `s08-P128-4` and `s08-P128-9` describe only the Disability route. The Dates answer even identifies the Disability summary as undated where an Indiana reader has a dated law instead. | Put the opener's Indiana alternatives in both item keys. Accept March 9, 1907, or 1907 for Indiana and accept no date for Advocacy. Credit authorization of compulsory sterilization without demanding proof that an individual underwent it. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead:

- `sources.csv` add `U8-8F`, kind `primary`, title `Popular Versus Delegated Government`, author `Jonathan Bourne Jr.`, date `1910-05-05`, citation `Senate Document 524, 61st Congress, second session, page 4`, [source](https://www.govinfo.gov/content/pkg/SERIALSET-05659_00_00-034-0524-0000/pdf/SERIALSET-05659_00_00-034-0524-0000.pdf#page=4), rights `public domain in the US. Congressional document.`, difficulty `grade 11`, why `Oregon initiative and referendum, including referral by the legislature`, days `126`, use `teach`, status `checked: 2026-12-31`.
- `items.csv` update `answer`, `steps` and `samples` for `s08-P126-5`, `s08-P128-4` and `s08-P128-9` as specified above. Match the corresponding `wrongs.csv` notes.

For the layer above: none.

For the layers below: Days 123 and 124 disclose answers during instruction. Day 127 overstates what the notice dates establish. Day 128 contains a retrieval question answerable by copying its stem. See the days report.

Checked / not checked:

- Checked all six exit sources and keys, both Wells selections, both day 128 reading choices, the amendment comparison, dossier, record, opener and family note.
- Checked [Addams's memoir, chapters X and XIII](https://www.gutenberg.org/cache/epub/1325/pg1325-images.html), [Wells's 1892 pamphlet](https://www.gutenberg.org/cache/epub/14975/pg14975-images.html), the [Omaha Platform](https://billofrightsinstitute.org/activities/handout-e-excerpts-from-the-populist-party-omaha-platform-1892/) and [Kelly's socialism text](https://www.gutenberg.org/files/34979/34979-h/34979-h.htm).
- Checked the [Fourteenth Amendment](https://www.archives.gov/milestone-documents/14th-amendment), [Fifteenth Amendment](https://www.archives.gov/milestone-documents/15th-amendment), [National Park Service campaign history](https://www.nps.gov/articles/african-american-women-and-the-nineteenth-amendment.htm) and [National Archives suffrage history](https://www.archives.gov/education/lessons/woman-suffrage).
- Checked the [1906 act](https://www.govinfo.gov/content/pkg/STATUTE-34/pdf/STATUTE-34-Pg768.pdf), [judgment review](https://www.nlm.nih.gov/hmd/digicolls/fdanj/fda1.pdf), [1912 amendment](https://www.govinfo.gov/content/pkg/STATUTE-37/pdf/STATUTE-37-Pg416.pdf) and [1916 decision](https://www.govinfo.gov/content/pkg/USREPORTS-239/pdf/USREPORTS-239-510.pdf).
- Checked the [Roosevelt letter](https://dnalc.cshl.edu/view/11219-T-Roosevelt-letter-to-C-Davenport-about-degenerates-reproducing-.html), [federal genetics history](https://www.genome.gov/about-genomics/fact-sheets/Eugenics-and-Scientific-Racism), [Davenport biography](https://embryo.asu.edu/pages/charles-benedict-davenport-1866-1944), [Indiana legal history](https://www.in.gov/history/state-historical-markers/find-a-marker/1907-indiana-eugenics-law/), [disability history](https://disabilitystudies.washington.edu/eugenics-and-disability-history-and-legacy-washington) and [federal employment and protest account](https://www.loc.gov/exhibits/civil-rights-act/segregation-era.html).
- No historical finding rests on memory. Invented cases were assessed as invented evidence. No separate image or drawing asset was present. I inspected the textual river diagram and timeline.
- Mechanical checks, timing and hand-off review were assigned to the other readers and were not run here.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 18 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the six day pages. I traced the incoming work from section 7.2 and the outgoing work into sections 8.2 through 8.4. The section retains the principal historical sequence and most of its repair arrangements. Three promises need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:139, dossier.md:22, items.csv:1077 | FIRM | lost | `s08.md:110`, `days.csv:127` and `scope-and-sequence.md:111` require each student to identify a present-day local **problem** related to the researched policy. The section substitutes a question about public information. Its accepted example asks where to find a refreshments list without identifying any problem to investigate. Day 136 is supposed to retrieve that problem. | Require the private leaf to identify a possible local problem and a question that public records could answer about it. For example, uncertainty about whether ingredient information is available before a public event. Keep the prohibition on accusations and personal details. Carry both entries into day 136. |
| u08-1.md:20, case-127.md:10, case-128.md:10 | FIRM | lost | The section promises that **each** slip supplies its own gloss. Notice 10 gives no gloss for the legal disposition or declaration requirement. A letter gives no gloss for inherited worth. The practice sheets and teacher explanations are put away for these exits. | Add a brief neutral gloss to each case. For Notice 10, explain that declaring a quantity means stating how much is present. For A letter, explain that inherited means passed from parents to children. Keep the interpretation and rights judgment for students. |
| u08-1.md:139, sources-126.md:14-24, dossier.md:10-18 | FIRM | lost | The plan promises a selection from sections 7 and 8 and federal histories. The collection supplies two original statutory excerpts, a single historical study and another summary of section 7. The only independent historical account is C. Day 126 then prescribes C for every student, despite the unit's requirement that students select at least two credited sources (`s08.md:65`). | Supply another credited historical account of the target or early enforcement, distinct from the statute and C and outside the reserved assessment passages. Have students choose an original and a historical account, explain both purposes and test their own claim. Preserve C for the common day 127 comparison. |
| u08-1.md:22-32, items.csv:1033-1038 | SOFT | other | The written exit stems for E123, E124 and E126 differ from the production stems. The core demands survive, but the section plan presents its versions as the actual questions. | Replace the quoted stems in field 3 with the corresponding `items.csv` stems, including the case titles. Retain the existing explanations and error letters. |
| u08-1.md:37,41, opener.md:22 | SOFT | handoff | The general direction sends smaller groups to independent work. The specific coverage arrangement on 124 instead depends on readiness, and the opener identifies this as an exception. A reader using only the general paragraph could allocate the wrong slot. | Add the coverage exception to line 37 alongside the double-reporting exception. State that readiness determines which five-minute slot carries coverage on 124. |

**Counts: 3 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `items.csv:1077`, `s08-P126-6`. Change the stem to “On a separate leaf, name a possible local problem related to the policy's target. Write a question that public information could help answer.” Update the answer, required steps and passing sample to include the possible problem as well as the question. Keep the existing warning against alleging misconduct in `wrongs.csv:1181`.
- `materials.csv:306`, `Private local question`. Retain `made_day=126` and `used_days=126 136 137`. Set the note to “Keep the possible local problem and its public-information question together on a separate private leaf.”
- Record the additional historical account in `sources.csv` with its actual citation, rights, selection, checked status and teaching days before adding it to the collection. Update `s08-P126-5` to accept evidence from either historical account alongside a chosen original.

**For the layer above:** None. The unit's research and informed-action requirements can be met without changing them.

**For the layers below:** Carry the day 122 makeup arrangements into day 123, make the purpose comparison explicit on 124, identify the retained graph and research sheets on 127, and complete the day 128 handoff on day 129. See the days report. Apply the local-problem and source-selection fixes on day 126 as well, counted above only.

**Checked / not checked:**

- Checked all section-plan day blocks against the six files, including kind, part order and minutes, `Show:`, preparation, marking, print counts, retrieval and `drop_first`.
- Checked the section's source sheets, cases, comparison, dossier, opener, family note, key and evidence record against the stated uses and relevant CSV rows.
- Both verbose `dayshape.py` reports completed. Neither named section 8.1 or days 123-128. The reported exceptions were in Unit 5.
- `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. The fallback `frame.py check us-history-i` passed with zero failures. Separate read-only calls to the lesson checker's day and piece checks found no in-scope failures.
- The assigned read concerned promises between pages. I did not independently verify external historical facts, solve the assessments blind, measure classroom pacing or inspect rendered print output. No finding rests on historical information recalled from memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:8.1": {"courses/us-history-i/u08-1/case-123.md": "823de3cd99be946d", "courses/us-history-i/u08-1/case-124.md": "237cd75269180e93", "courses/us-history-i/u08-1/case-125.md": "f1a0cbe53c5d9edd", "courses/us-history-i/u08-1/case-126.md": "0f41464e74e62b57", "courses/us-history-i/u08-1/case-127.md": "eb528d7245d788c6", "courses/us-history-i/u08-1/case-128.md": "b5dfb33e23cedce9", "courses/us-history-i/u08-1/comparison.md": "1dbcb6e6b1cf52f8", "courses/us-history-i/u08-1/dossier.md": "0d3908ceeff5a79f", "courses/us-history-i/u08-1/family.md": "a1d7c394d9514843", "courses/us-history-i/u08-1/key.md": "2175c7b1174cf7ce", "courses/us-history-i/u08-1/opener.md": "f96dba5320b81493", "courses/us-history-i/u08-1/record.md": "bf1516f99934d046", "courses/us-history-i/u08-1/sources-123.md": "f95b2831a042ec09", "courses/us-history-i/u08-1/sources-124.md": "36e1b8775675f17e", "courses/us-history-i/u08-1/sources-125.md": "81f967fcb5c2c77e", "courses/us-history-i/u08-1/sources-126.md": "ef6120ca1f5eb932", "courses/us-history-i/u08-1/sources-127.md": "80ab44bdebf1d011", "courses/us-history-i/u08-1/sources-128.md": "511d425ca4f05597", "docs/courses/us-history-i/u08-1.md": "2734baa026a97850"}} -->
