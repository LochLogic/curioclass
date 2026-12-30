STATUS: FAIL
Line: days english-language-arts-grade-7 61-63

I read days 61 through 63 in order, the complete section and unit plans, all seven supporting pieces, both anchor articles, the relevant course rules and data rows, and the hand-offs from day 60 through day 64. All three days follow the text engine, and the three exit tickets have identifiable teaching and reserved evidence. Day 61 loses a required vocabulary return during chart work. That needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d061.md:37-45, 53 | FIRM | lost | `u03-1.md:131` requires locating the vocabulary in the articles and explicitly says “Reuse them in chart labels.” `s03.md:19` requires reuse after reading. The lesson introduces the words, but its chart model names only selection, paragraph, position and telling words. Neither the subsequent chart instruction nor `s03-P61-3` returns students to the required vocabulary. The blank chart supplies no such labels either. This loses the planned return on both classroom paths. | During the existing supported pauses, locate the terms in Rowan 5 and Arden 9 and connect Rowan 6 to the change in material. Have readers label a notebook chart margin “Inoculation: smallpox material” and “Vaccination: cowpox.” Use “Evidence” and “Emphasis” when modeling the two opening choices. Retain these moves in the short rereads and home word block. Replace existing prose to stay within 750 words. Keep the endings and reserved paragraphs out of the model. |
| d061.md:49 | SOFT | one-adult | The eight conferences fit the time, but requiring eight **other** readers assumes at least eight students outside the repair and makeup groups. If 23 students need the repair, only seven remain, even before absences. The section plan provides for retaining rotation places. | Say to confer with the next eight available readers after the first five minutes, including readers who have rejoined, and retain any missed rotation places. |
| d062.md:47 | SOFT | timing | The 90-second scan allows three seconds per student. Early finishers have only one supporting phrase to underline during that interval. The eight-minute part has room for the scan, but the waiting task is thin. | Have readers underline the uncertainty and mark the later phrase that rules it out while the teacher scans. Preserve the individual jot before either cue. |
| d063.md:63 and items.csv:332 | SOFT | key | The E63 meeting example explains the enthusiasm of “lavish praise” but leaves its sense of abundance implicit. The section key at `u03-1.md:37` supplies both. The existing look-fors allow a correct answer, so this does not invalidate the key. | Replace the sample sentence with “Lavish means generous or abundant here. Like extraordinary, it sounds enthusiastic.” Keep the existing acceptance of other supported effects. |

**Counts: 1 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 61 | 1 | 1 |
| 62 | 0 | 1 |
| 63 | 0 | 1 |

**Data fixes for the lead:**

- `wordlist.csv:106,108-109` — change `text_id` from `g7-u3-02` to `g7-u3-01` for `context`, `immunity` and `eradication`, respectively. The corresponding occurrences are Rowan 8, 4 and 10. None occurs in Arden's numbered prose. Keep all other cells unchanged.
- `items.csv:332`, `s03-X63` — apply the SOFT sample clarification above to both `answer` and the meeting example in `samples`. Preserve the stem, standard, error examples and look-fors.

**For the layer above:**

Reconcile the week 13 vocabulary allocation in `s03.md:19-24` and `wordlist.csv:98-113` with `frame.md:51-52` and `scope-and-sequence.md:204,220-221`. The unit currently assigns sixteen words to week 13, all marked `before`, while the frame anticipates about eight to ten and the scope assigns eight. The second group is scheduled for days 62 through 65, after both whole articles on day 61. Distinguish initial teaching from subsequent study and record the actual encounter timing. Preserve the required medical vocabulary, the day 63 introduction of `immun` and the reserved passages. This allocation needs a decision at the unit-plan layer.

**Checked / not checked:**

- **Mechanical checks.** Both verbose day-shape reports returned no finding for section 3.1 or days 61 through 63. Other sections have findings. `frame.py check english-language-arts-grade-7` returned zero failures.
- **Lesson check.** The first filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The rerun with printing disabled reached all three days without a scoped FAIL. The separate `lesson_course.py` check confirmed zero failures across the three days and seven pieces. The three kit-number 21 NOTEs are informational. Printed sides and physical slip fit remain unverified.
- **Engine and minutes.** Each day retrieves visible work, checks every student's response in Together, provides independent work and ends with an individual exit. The group work and makeups have separate routes. All three normal and shortened schedules add up.

| Day | Classroom minutes | Short classroom minutes | Home minutes | Individual work after five-minute group |
|---|---|---|---:|---|
| 61 | 4 + 3 + 19 + 15 + 5 + 4 = 50 | 3 + 2 + 2 + 15 + 12 + 3 + 3 = 40 | 40 | 10 minutes |
| 62 | 6 + 4 + 8 + 15 + 13 + 4 = 50 | 6 + 3 + 6 + 15 + 6 + 4 = 40 | 36 | 10 minutes |
| 63 | 8 + 3 + 10 + 17 + 6 + 6 = 50 | 8 + 3 + 8 + 15 + 6 = 40 | 36 | 12 minutes normally, 10 shortened |

- **One-adult arithmetic.** Day 61's final Together sequence uses 15 + 30 + (30 × 2) + 15 = 120 seconds. Its reading block uses 5 + 8 × 1 + 2 = 15 minutes. Day 62 uses 5 + 7 × 1 + 3 = 15 minutes. Day 63's E63 scan takes 30 × 2 = 60 seconds while students annotate. Its exit uses 2 + 1 + 1 + 1.5 + 0.5 = 6 minutes. Each day's marking estimate is 30 × 20 seconds = 10 minutes.
- **Reading load.** Both articles contain 600 numbered prose words apiece. The initial reading takes ten minutes at the course's 120-word planning rate, including on day 61's short route after the five-minute group. Day 63's final read-aloud contains 227 words, approximately 114 seconds at that rate. The student pages contain 63, 68 and 63 words. The additional prompts, chart, word notes and delayed-entry materials fit the 400-word allowance with the separately timed long-text exception in `LESSON-DAY.md:21`.
- **Hand-offs.** Checked `d060.md:82-86`, `handbacks.csv:111-114,129-132`, each Tomorrow block, and `d064.md:31,49-51,79`. The day 60 retrieval flags carry forward. E61 has its evidence repair, E62 has separate C and U routes, and E63 has distinct A, B and W repair opportunities on day 64. The short routes preserve the relevant makeup and repair time.
- **Safety and access.** The articles and teacher directions name deaths, the danger to James, Native nations' losses and Mather's enslavement of Onesimus. No illness reenactment, family-health disclosure or medical decision is required. The author-verification limitation is preserved. No factual picture conflict was found.

**Exit evidence and answer exposure**

| Item | Where taught | Where the answer was checked |
|---|---|---|
| `s03-X61` | `d061.md:31,37-45,49,53` teach selection, credit, supporting details and comparison through the leads. | Checked both complete articles, particularly Rowan 11 and Arden 11, the opener, chart, student prompts and home directions. The endings supply the evidence. Students must construct the contrast themselves. |
| `s03-X62` | `d001.md:46,115` and `d062.md:31-49,57-59` teach direct information, inference, located support, selection and the difference between emphasis and contradiction. | Checked both paragraph 7s against the earlier chart, summer model, pair work and home directions. Arden explicitly discusses organization, but the cross-author inference and three-detail comparison are not supplied. |
| `s03-X63` | `d061.md:39`, `d063.md:35-49,53-59,89` teach technical sense, figurative interpretation, connotation, substitution, tone and the contribution of a checked entry. | Checked Rowan 9, Arden 10, the proposed edit, medical glossary, word-note sheet, delayed entry and parent directions. The first sense is recorded before the definition appears. Students still have to explain its practical consequence and interpret the fresh editorial language. |

**Outside sources checked**

- The [CDC history of smallpox](https://www.cdc.gov/smallpox/about/history.html) and [WHO history of smallpox vaccination](https://www.who.int/news-room/spotlight/history-of-vaccination/history-of-smallpox-vaccination) support the historical distinctions, vaccine change, storage development and campaign account.
- The [CDC Vaccine Glossary](https://www.cdc.gov/vaccines/glossary/) supports the distinction between immunity and immunization.
- [Jenner's 1798 Inquiry](https://www.gutenberg.org/ebooks/29414.html.images) and [Montagu's letters](https://www.gutenberg.org/ebooks/17520.html.images) support the professional uncertainty and seasonal organization used in E62.
- The [National Park Service account](https://www.nps.gov/places/what-happened-to-the-earthlodge-builders.htm) supports the 1837 losses. The [City of Boston account](https://www.boston.gov/sites/default/files/file/document_files/2016/12/hbgi_spring_2015_newsletter.pdf) supports the Boston history, enslavement and inoculation deaths.
- The [listed Wellcome transcript](https://iiif.wellcomecollection.org/annotations/v2/b21017633/b21017633_0014.jp2/line) was inaccessible through the web tool. The [James Lind Library historical account](https://www.jameslindlibrary.org/articles/the-origins-of-inoculation/) independently supports the reported answer and scar. The exact archive-page citation remains a browser check.
- Independent authorship and classroom timing were not verified. The anticipated error patterns are identified in the plans as coming from memory. No factual finding in this report rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:english-language-arts-grade-7:61": {"courses/english-language-arts-grade-7/u03-1/d061.md": "5cf0fbe10f157a5f"}, "day:english-language-arts-grade-7:62": {"courses/english-language-arts-grade-7/u03-1/d062.md": "58bb360f116b7f2e"}, "day:english-language-arts-grade-7:63": {"courses/english-language-arts-grade-7/u03-1/d063.md": "ce109d4e62a4acac"}} -->
