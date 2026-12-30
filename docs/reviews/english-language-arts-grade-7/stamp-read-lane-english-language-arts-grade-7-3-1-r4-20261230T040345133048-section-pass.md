STATUS: PASS  
Line: section english-language-arts-grade-7 3.1

I read the complete section plan, all seven pieces, both anchor articles, the unit plan and the applicable course rules and ledger rows. The section is ready for Claude's final read. Its sequence develops comparison, evidence selection and word effects through distinct passages. The three exits preserve the intended transfer. Two minor corrections would improve the plan. The day pages have separate findings below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:131 | SOFT | content | The statement that earlier grade 7 units are planned only is outdated. The earlier teaching pages exist, including days 1, 32, 48 and 60. The accompanying cues remain useful. | Delete “Earlier grade 7 units are planned only.” Retain the instruction to supply the retrieval cues. |
| opener.md:16–20 | SOFT | handoff | The opener explains the evidence and contradiction repairs but omits the three word-effect errors that determine the next section's opening groups. LESSON-DAY.md:32–34 calls for the section's error register in plain words. The day pages still provide the hand-off. | Add a sentence directing teachers to distinguish a literal reading of an image, a missed attitude and a definition detached from its sentence, and to record one priority for day 64. |

Counts: 0 FIRM, 2 SOFT

**Data fixes for the lead:** `wordlist.csv:106,108–109` assigns *context*, *immunity* and *eradication* to `g7-u3-02`. All three occur in Rowan, paragraphs 8, 4 and 10 respectively, and none occurs in Arden. Change `text_id` to `g7-u3-01` on those three rows, keeping the other fields. Remove the outdated “planned only” qualification from the same-course review notes in `ledger.csv:853–854,866–867,980` through the ledger script.

**For the layer above:** `DEFAULTS.md:13` prohibits an invented exit card, while `s03.md:299` expressly requires the invented editorial note alongside two reserved anchor passages. Clarify the course rule to permit a unit-plan-specified editorial stimulus when the response also requires evidence from reserved anchor language. Keep the existing assessment demand. The section follows its prescribed unit item.

**For the layers below:** Day 63 premarks a retrieval answer for some readers and omits the required contrast for error W. See the days report. The day 61 and 63 teaching directions also warrant minor clarification.

**Checked / not checked:**

- Read `u03-1.md` in full, `chart.md`, `e63.md`, `family.md`, `notes.md`, `opener.md`, `record.md` and `storage.md`, together with the relevant source and course records.
- Both verbose day-shape reports completed. Neither names this section or days 61–63. Other sections have findings.
- The filtered full `lesson.py check` stopped with a traceback before returning section results. `frame.py check english-language-arts-grade-7` returned zero failures. Direct read-only lesson and piece checks found no failures in the seven pieces. Printed pagination and slip fit remain unverified.
- The assessment ownership references correspond to `s03-A1`, `s03-A9`, `s03-A10` and `s03-A16`. `s03-A21` carries forward citation evidence without another response. The section keeps their assessed passages and exact target language out of instruction.
- Checked the historical and vocabulary claims against the [CDC history of smallpox](https://www.cdc.gov/smallpox/about/history.html), [CDC Vaccine Glossary](https://www.cdc.gov/vaccines/glossary/), [WHO vaccination history](https://www.who.int/news-room/spotlight/history-of-vaccination/history-of-smallpox-vaccination), [National Park Service account](https://www.nps.gov/places/what-happened-to-the-earthlodge-builders.htm), [Boston historical account](https://www.boston.gov/sites/default/files/file/document_files/2016/12/hbgi_spring_2015_newsletter.pdf), [Montagu's letters](https://www.gutenberg.org/ebooks/17520.html.images) and [Jenner's inquiry](https://www.gutenberg.org/ebooks/29414.html.images).
- The [Wellcome transcription link](https://iiif.wellcomecollection.org/annotations/v2/b21017633/b21017633_0014.jp2/line) was inaccessible through the web tool. An [independent historical study quoting Mather's letter](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send%3Faccession%3Dosu1281568979%26disposition%3Dinline#page=136) supports the reported exchange and scar. Direct inspection of the cited Wellcome transcription remains a browser check.
- The articles each contain 600 numbered prose words. Their bylines are expressly identified as pen names. Distinct actual authorship remains unverified, and the section appropriately withholds a two-author judgment.
- The safety and family provisions preserve private participation and avoid medical advice, demonstrations and personal health disclosures. No factual picture issue was present.
- The anticipated errors are identified in the plan as coming from memory. No historical finding here rests solely on memory. Classroom timings are planning calculations, not observed results.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:3.1": {"courses/english-language-arts-grade-7/u03-1/chart.md": "3c354fa31127893a", "courses/english-language-arts-grade-7/u03-1/e63.md": "8a67741abf04f2e6", "courses/english-language-arts-grade-7/u03-1/family.md": "a2de046a6419944e", "courses/english-language-arts-grade-7/u03-1/notes.md": "e8afdcc92cc75596", "courses/english-language-arts-grade-7/u03-1/opener.md": "d1b2fb176e08d756", "courses/english-language-arts-grade-7/u03-1/record.md": "e86c680c861296a1", "courses/english-language-arts-grade-7/u03-1/storage.md": "7d8983e5dc42d3d9", "docs/courses/english-language-arts-grade-7/u03-1.md": "faf4a5ad28b08c4b"}} -->
