STATUS: PASS
Line: days us-history-i 11-13

I read days 11 through 13 in order, the complete section and unit plans, all five supporting pieces, the relevant course rules and ledger rows, and the adjoining lessons needed to verify hand-offs. All three days are ready for Claude's final read. They teach their assigned goals, preserve individual written evidence, and use fresh exit cases. The historical sources support the central claims. I found four SOFT issues and no FIRM faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d011.md:15–16,27 | SOFT | other | The preparation instructions require plain paper to conceal the grievances and conclusion. The materials list omits it. The listed notebook supplies a workable cover, so the lesson can run. | Replace “Leave plain paper over the grievances and conclusion” with “Cover the grievances and conclusion with a notebook or spare sheet.” |
| d012.md:47–53,83 | SOFT | content | P12-2 accepts the 1778 rejection of draft authority as political action obscured by the 1776 grievance. The later decision challenges the generalization, but students could mistakenly conclude that Congress omitted an event that had already occurred. The [Onondaga Nation timeline](https://www.onondaganation.org/history/timeline/) establishes the chronology. | Add “The 1775 decision predates the grievance. The 1778 decision tests its generalization afterward.” Preserve that distinction in the home discussion. |
| d013.md:51–55,114–116 | SOFT | ladder | The five-row judgment asks students to reason from place, audience and purpose. Some available selections, particularly the short Fiske and Becker excerpts in `u01-1/sources-2.md:28–38`, do not establish every circumstance. The lesson allows an unresolved corroboration gap but leaves the treatment of missing provenance implicit. | Add “When a circumstance is unknown, say so and explain how that limits your use.” Accept that reasoning for the corresponding row. |
| d013.md:92,106–116 | SOFT | other | The sentence frame offered under Words and supports is absent from the student page. `LESSON-DAY.md:207–208` calls for the frame to appear there too. The teacher can still supply it orally. | Print “Because ___ addressed ___ in ___, I can use this for ___.” beneath the judgment prompt. |

**Counts: 0 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 11 | 0 | 1 |
| 12 | 0 | 1 |
| 13 | 0 | 2 |

**Data fixes for the lead:** none.

**For the layer above:** `docs/courses/us-history-i/u01-3.md:28,30` retains earlier versions of E12's opening and E13's meeting sample. At the next permitted reconciliation, replace E12's opening with the exact opening of `items.csv:130` and E13's sample with `items.csv:131`. Preserve the current ticket wording. E12's printed leaflet leaves its political purpose to inference, and E13's printed sample explicitly uses 1775. The differences do not lose either assessment goal.

**Checked / not checked:**

- **Mechanical checks.** Both requested `dayshape.py` reports returned no finding against section 1.3 or days 11–13. `frame.py check us-history-i` returned zero failures. The engine reports identified unrelated unit 5 faults.
- **Lesson check.** The original run stopped because the sandbox had no writable temporary directory. The repeat with browser printing disabled reported zero failures for all three days. The scoped `lesson_course.py` check also returned zero failures for all three days and five pieces. The full repeat had not finished at reporting time. Printed page and ticket fit remain unverified.
- **Engine and minutes.** Day 11 runs 7 + 9 + 9 + 15 + 5 + 5 = 50. Day 12 runs 7 + 7 + 10 + 16 + 5 + 5 = 50. Day 13 runs 7 + 6 + 26 + 5 + 6 = 50. Dropping Partners leaves 45 minutes each, preserving the individual work and exit. Home versions total 35, 35 and 38 minutes.
- **One adult.** Each Together check specifies an observable mark, a teacher scan and a response to widespread errors. Fifteen simultaneous pairs use 2 minutes for contributions and 3 for checking. Day 12's ten simultaneous trios use 3 + 3 + 4 minutes. Ticket marking takes 30 × 16 seconds = 8 minutes. Additional folder work takes 4 × 2 = 8 minutes on day 11 and 2 × 2 = 4 on day 12. Day 13 judgment comments take 30 × 30 seconds = 15 minutes. The resulting marking totals match the headers. These are planning estimates, untested in classrooms.
- **Reading load.** Using `lesson.words`, I counted the printed student work, source sheets, current and previous slips, relevant additional prompts and excerpts, excluding explicit whole-class read-alouds. The fixed-material estimates are 388, 321 and 353 words respectively, below 450. Individual handwritten drafts and comments vary in length and cannot be counted exactly from these files.
- **Hand-offs.** Day 10's chain and alternative return at `d011.md:33–37`. The next two openings carry errors B and C. Day 13 returns the early inquiry work and protects the first eight revision minutes. Day 14 receives both day 13 products at `d014.md:26–32,54`, with the repair directions attached under `d013.md:98–100`. Days 15 and 17 reuse the retained evidence. The day 17 portfolio remains the scored version.

**Question-by-question teaching and answer exposure**

| Item | Where taught or established | Answer exposure and judgment |
|---|---|---|
| P11-1 | `d001.md:41–43`, `sources-1.md:10–16` | The new town example requires identifying the governing power. Pass. |
| P11-2 | `d011.md:41`, `sources-11.md:14–24` | Students predict the needed evidence while the complaints remain covered. Pass. |
| P11-3 | `d011.md:45–53`, `sources-11.md:18–22` | The teacher explains the significance of repetition after asking. Pass. |
| P11-4 | `d011.md:41–55` | The model uses taxation. Students supply the connection for trade. Pass. |
| X11a | `d001.md:41–43`, `d007.md:61`, `d011.md:41–45` | Neither dismissal of assemblies nor dependent judges appears in the practice selections. Pass. |
| X11b | `d011.md:55–59` | Students apply the taught pattern-of-injury reasoning to the new abuses with readings closed. Pass. |
| P12-1 | `d002.md:52`, `d010.md:33–37` | The request gives the printer's task. Students infer the intended effect on readers. Pass. |
| P12-2a–b | `d008.md:53–57`, `u01-2/sources-8.md:29`, `d012.md:47–53` | Students identify recorded actors and infer a rhetorical purpose. The chronology clarification above would improve this task. |
| P12-3 | `d012.md:41–57`, `sources-12.md:10–42` | The records provide evidence. Students must combine three dated details to judge equality. Pass. |
| X12a | `d012.md:47–53` | The new leaflet supplies a political decision and audience. The student must infer the intended political effect. No completed answer is supplied. Pass. |
| X12b | `d012.md:47–59` | The April account is withheld until the ticket. The warning names the sensitive content without supplying the evidentiary judgment. Pass. |
| P13-2 | `d003.md:34–44` | A new announcement and reprint require tracing independent origins. Pass. |
| P13-3 | `d002.md:52–56`, `d013.md:41–45` | The task is identifying the maker and later publisher in a provenance label. Pass. |
| P13-1a–b | `d002.md:52,103,122–124`, `d003.md:42–54`, `d004.md:36–54`, `d013.md:41–55` | The student uses a chosen register entry and revises a personal inquiry. The completed teacher sample stays private. See the missing-circumstance support above. |
| P13-4 | `d012.md:57–63,115` | The invented bulletin requires distinguishing publication from event date. Pass. |
| X13a | `d002.md:52,103,122–124`, `d013.md:41–55` | Students apply five circumstances to a new merchant's purpose and evidentiary use. No completed cargo analysis is available. Pass. |
| X13b | `d003.md:42–54`, `d013.md:33–37,51–57` | The conflicting counts first appear on the ticket. Students must generate a question from the discrepancy. Pass. |

**Outside-source verification**

- Day 11's selections and argument agree with the [National Archives Declaration transcription](https://www.archives.gov/founding-docs/declaration-transcript). The earlier reconciliation passage agrees with the [July 1775 petition](https://avalon.law.yale.edu/18th_century/contcong_07-08-75.asp).
- The [National Park Service](https://www.nps.gov/liho/learn/historyculture/slavery-cause-civil-war.htm), [National Museum of African American History and Culture](https://www.searchablemuseum.com/colonial-slave-laws/) and [Virginia's 1662 enactment](https://encyclopediavirginia.org/primary-documents/negro-womens-children-to-serve-according-to-the-condition-of-the-mother-1662/) support the slavery and maternal-status statements. The [University of Maryland historical account](https://www2.umbc.edu/che/tahlessons/pdf/How_Did_the_Public_View_Women%27s_Contributions_to_the_Revolutionary_War_Effort.PrinterFriendly.pdf) supports the 1780 appeal and qualified attribution.
- The Onondaga Nation's [timeline](https://www.onondaganation.org/history/timeline/), [treaty history](https://www.onondaganation.org/government/the-canandaigua-treaty-of-1794/) and [present-day account](https://www.onondaganation.org/aboutus/today/) support the decisions, April attack and continuing sovereignty. The [Seneca Nation](https://sni.org/about/) confirms its present territories. [Binghamton University's historical collection](https://www.binghamton.edu/programs/public-archaeology-facility/projects/chemung-battlefield/historical-perspectives.html) supports the Cornplanter passage.
- The [1701 Pennsylvania Charter of Privileges](https://avalon.law.yale.edu/18th_century/pa07.asp) supports the provenance and assembly-power example used for day 13.
- No historical finding rests solely on memory. The anticipated misconceptions are identified in the plans as memory-based. I did not conduct a classroom trial, a separate blind key read or an image-quality review. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:us-history-i:11": {"courses/us-history-i/u01-3/d011.md": "0f3c6937dd785753"}, "day:us-history-i:12": {"courses/us-history-i/u01-3/d012.md": "5e6678d9114719c8"}, "day:us-history-i:13": {"courses/us-history-i/u01-3/d013.md": "eb9f56d6c2c56ad8"}} -->
