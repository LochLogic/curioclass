STATUS: FAIL
Line: section english-language-arts-grade-7 3.1

I read the complete section plan, all seven non-day pieces, both anchor articles, the unit plan and the applicable course rules and ledger rows. The section develops a coherent progression from comparing authors' choices to interpreting individual words. Two FIRM findings prevent readiness for the final read. The shortened opening sequence releases readers before the required check, and the final vocabulary ticket requires an impractical whole-class inspection.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:81 | FIRM | engine | The 40-minute route puts the first whole reading inside independent reading, followed by supported rereading, then the model and Show. ENGINES.md:53 requires the Show and teacher response before release to independent work. The existing opening scan checks lead choices and supplies no response to a miss. | Read the reporting sentence in Arden 2 during the two-minute word opening. Move the two-minute Together model and Show ahead of independent reading. Keep the remaining order and allocations at 3 + 2 + 2 + 15 + 12 + 2 + 1 + 3 = 40. Make the same change in d061.md:78-80. |
| u03-1.md:37,121,123 | FIRM | one-adult | E63 requires checking every ruled-off first guess in ink before revealing the entry. Fifteen seconds for thirty papers allows at most 0.5 seconds each, before ruling off, raising papers or revealing the entry. Even one second per check requires 30 seconds. The short route retains this entire sequence. | Have students write and rule off the first sense during the first two minutes. Scan the thirty completed first-sense fields at two seconds each during minute three while students annotate the edit. Finish annotations during minute four. Reveal the entry at four minutes, allow 90 seconds for the practical effect and 30 seconds to collect. Update d063.md:61 and the delayed-reveal directions together. |
| u03-1.md:118 | SOFT | content | The proposed model locates “exposure” in Rowan 2. That paragraph contains “near,” while Rowan 3 contains “exposed.” The idea is accurate, but students cannot mark the stated headword in paragraph 2. | Model a note on “exposed” in Rowan 3. Use Rowan 2's imagined summer to explain why the checked meaning matters. |
| u03-1.md:43 | SOFT | other | “More than ten of thirty” works for the assumed class but loses the proportional rule in UNIT-PLAN.md:114 and lessons.txt:23. | Replace with “Many means more than a third of the class.” |
| chart.md:8-20 | SOFT | content | The supplied chart has one set of fields. The section calls for two lead columns, and the scope and sequence at line 145 calls for side-by-side evidence. Students can reproduce the headings twice in their notebooks, but the piece does not show that arrangement. | Print two parallel sets of headings, one for each author, or direct students to copy the headings into two notebook columns. |
| u03-1.md:30-32 | SOFT | key | Arden 7 explicitly states the inference about organization. A reader could present that sentence as their own inference. The complete comparison still requires independent interpretation of Rowan and both selections, so this is not a copied answer to the whole item. | Specify that the student's inference must add a supported conclusion about the writers' priorities beyond what either paragraph directly states. Preserve acceptance of other defensible readings. |

Counts: 2 FIRM, 4 SOFT.

**Data fixes for the lead:**  

- `wordlist.csv:106,108,109` assigns *context*, *immunity* and *eradication* to `g7-u3-02`. They occur in `g7-u3-01`, paragraphs 8, 4 and 10 respectively. Change `text_id` to `g7-u3-01` on those three rows, retaining the other fields. Keep the paragraph 8 reservation for day 74.
- On `days.csv:84`, day 83, replace the instruction to observe one talk per group and review six missing clips with the unit plan's five complete live observations in one group and private review of the other 25 recordings. Preserve the existing sitting minutes. This reconciles the record sheet with the unit plan and section 3.6.

**For the layer above:**

- `s03.md:93,285,358` gives incompatible day 83 observation routes. Six simultaneous groups have five four-minute speaking slots each. A teacher cannot observe six complete formal and informal performances in 20 minutes because 6 × 4 = 24 minutes before movement. Retain the one-group route at line 93, which `record.md:15` correctly follows, and regenerate the day list after correcting the CSV.
- `s03.md:19-24`, `scope-and-sequence.md:204,220-221` and `wordlist.csv:98-113` need one consistent vocabulary schedule now that the articles exist. The unit and ledger place sixteen words in week 13, while the scope reserves eight and the frame specifies about eight to ten. Identify the eight focus words and label other necessary terms as supporting or returning vocabulary. Preserve the scheduled day 63 introduction of *immun* and the day 65 teaching of *epi* and *pan*.
- `s03.md:363` correctly requires distinct actual authors before using RI.7.9 results. The anchor files identify classroom pen names and list Curio Class as author. Keep the authorship hold until actual separate authorship is established. The section explicitly preserves that limitation.

**For the layers below:**

- Carry the two FIRM section corrections into days 61 and 63. They are counted here only.
- Day 61's shortened retrieval scan and day 62's final retrieval minute need executable timing. Day 62 also needs the promised evidence contrast. See the days report.

**Checked / not checked:**

- Read `lessons.txt` first, then the requested section, seven pieces, unit plan, applicable frame and scope lines, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN and repository read rules.
- Checked the teaching and assessment links for RI.7.9, RI.7.1, RI.7.4 and L.7.6. The section's assessment references correspond to `s03-A1`, `s03-A9`, `s03-A10` and `s03-A16`.
- Checked both anchors against [CDC History of Smallpox](https://www.cdc.gov/smallpox/about/history.html), [WHO History of smallpox vaccination](https://www.who.int/news-room/spotlight/history-of-vaccination/history-of-smallpox-vaccination), [National Park Service history of the Earthlodge Builders](https://www.nps.gov/places/what-happened-to-the-earthlodge-builders.htm), [Boston's historical account](https://www.boston.gov/sites/default/files/file/document_files/2016/12/hbgi_spring_2015_newsletter.pdf), [Jenner's Inquiry](https://www.gutenberg.org/ebooks/29414.html.images) and [Montagu's letters](https://www.gutenberg.org/ebooks/17520.html.images).
- The [Wellcome transcription](https://iiif.wellcomecollection.org/annotations/v2/b21017633/b21017633_0014.jp2/line) was inaccessible through the web tool. The reported reply and scar are corroborated by [Ohio State historical scholarship](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send%3Faccession%3Dosu1281568979%26disposition%3Dinline#page=80). Direct transcription remains a browser check.
- Both verbose day-shape reports identified no fault in section 3.1. The frame check returned zero failures.
- The ordinary lesson check stopped because the sandbox supplied no usable temporary directory. The non-rendering course check returned zero failures for these three days and seven pieces. The full non-rendering check also reported zero failures for these days before the remaining repository checks continued. Print fit was not verified.
- Anticipated errors are explicitly marked as memory-based in the plan. Timing judgments are arithmetic estimates, untested with students. No prior review was consulted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:3.1": {"courses/english-language-arts-grade-7/u03-1/chart.md": "bd4e9d89832436d8", "courses/english-language-arts-grade-7/u03-1/e63.md": "8a67741abf04f2e6", "courses/english-language-arts-grade-7/u03-1/family.md": "a2de046a6419944e", "courses/english-language-arts-grade-7/u03-1/notes.md": "e8afdcc92cc75596", "courses/english-language-arts-grade-7/u03-1/opener.md": "d1b2fb176e08d756", "courses/english-language-arts-grade-7/u03-1/record.md": "e86c680c861296a1", "courses/english-language-arts-grade-7/u03-1/storage.md": "7d8983e5dc42d3d9", "docs/courses/english-language-arts-grade-7/u03-1.md": "d3aa28266162dc1f"}} -->
