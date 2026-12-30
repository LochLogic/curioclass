STATUS: FAIL  
Line: section english-language-arts-grade-7 3.1

I read the complete section plan, all seven accompanying pieces, both anchor articles, the unit plan, the relevant course rules and the supporting ledger rows. The section builds a coherent progression from evidence selection to interpretation and word choice. Its assessment passages remain reserved appropriately. Two discrepancies need correction before the final read, concerning the comparison chart and the routing of repairs.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| chart.md:8–20, u03-1.md:55,76 | FIRM | lost | Scope and sequence line 145 requires separate records for each article and a side-by-side evidence chart. Ledger row 873 specifies two lead columns. The supplied chart provides one set of four single-entry lines, despite P61-3 requiring an entry for each writer and day 62 adding selections. | Replace the single-entry chart with two adjacent columns headed Rowan and Arden, each with space for selection, paragraph location, position and telling words. Provide rows for the leads and subsequent choices. Identify the same layout in the notebook fallback. |
| u03-1.md:43,116,119 | FIRM | handoff | Unit plan s03.md:218 assigns a component missed by more than a third to the next opening and smaller groups to practice. The section expressly directs the larger group to the opening even when both are small. With four C misses and three U misses in thirty, neither qualifies. The same instruction reaches d062.md:92 and d063.md:31. | Apply the one-third threshold. When neither group qualifies, return written cues at the opening and guide the larger group during independent work. Give the smaller group its own written repair using the specified C or U contrast. Retain the separate guided slot for a second priority when the opening already serves a widespread need. Resolve the two-widespread-needs case above. |
| u03-1.md:43 | SOFT | other | “More than ten of thirty” expresses the correct threshold for this class size but does not travel to smaller classes as UNIT-PLAN.md:114 requires. | Say “more than a third of the class.” |
| u03-1.md:131 | SOFT | ladder | The statement that earlier grade 7 units are planned only is stale. The relevant day 1, 32 and 48 pages exist, and day 60 supplies the incoming retrieval. | Remove the obsolete qualification. Keep the self-contained cues and name the earlier work as review. |
| opener.md:14–26 | SOFT | other | The opener describes the reading sequence and care notes but omits the consolidated supply list required by LESSON-DAY.md:32–35. Teachers must reconstruct the list from three headers. | Add a short list covering booklets, folders, notebook charts, choice books and logs, slips, reference sets, pens, the proposed edit and the delayed entry. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- `wordlist.csv:106,108,109`: Change `text_id` from `g7-u3-02` to `g7-u3-01` for `context`, `immunity` and `eradication`, respectively. The words occur in Rowan 8, 4 and 10. None occurs in Arden.
- `ledger.csv:853–854,866–867,980`: Remove the obsolete “planned only” qualifications from the earlier grade 7 review notes after confirming the existing pages. Preserve the named retrieval routines.
- Retain the existing section handback slots. Clarify `handbacks.csv:113,130` to distinguish a widespread opening repair from the small-group and written-cue alternatives.

For the layer above:

- `s03.md:218` needs an explicit rule for two widespread component errors. For example, twelve C and eleven U priorities among thirty both exceed one third. Two five-minute guided repairs require ten minutes, while ENGINES.md:79 permits five in the opening. Specify that the largest widespread need takes the opening, the second takes the independent-work group, and remaining readers receive individual written cues.
- `DEFAULTS.md:13` prohibits invented exit cards, while `s03.md:299` expressly requires the invented editorial sentences for E63. Clarify whether a short editorial stimulus alongside reserved anchor passages is permitted. The section follows the specific unit instruction, so I have not charged it another finding for this conflict.
- `s03.md:285` describes observing one speaker in each of six groups. Lines 93 and 149 and `record.md:15` instead use one complete five-person group and twenty-five recordings. Reconcile the day 83 `days.csv` note with the latter arrangement. Six three-minute formal observations take eighteen minutes and exclude the six informal turns. Five complete four-minute performances take twenty minutes and fit the stated observation block.

For the layers below: The day 61 home instructions refer to missing classroom directions, and the day 63 home instructions omit the material needed to run the delayed-entry exit. The comparison-chart and repair-routing findings extend to the days and are counted once above.

Checked / not checked:

- Checked all eleven section fields, assessment ownership, errors A, B, C, U and W, materials, source records, vocabulary, practice items, wrong answers, and the incoming and outgoing handbacks.
- Checked the four owned assessment tasks against `s03.md:86,127–128,134` and `items.csv` A1, A9, A10 and A16. The A21 citation record correctly reuses the comparison.
- Verified the historical and medical claims against the [CDC smallpox history](https://www.cdc.gov/smallpox/about/history.html), [CDC Vaccine Glossary](https://www.cdc.gov/vaccines/glossary/), [WHO vaccination history](https://www.who.int/news-room/spotlight/history-of-vaccination/history-of-smallpox-vaccination), [National Park Service account](https://www.nps.gov/places/what-happened-to-the-earthlodge-builders.htm), [Boston historical account](https://www.boston.gov/sites/default/files/file/document_files/2016/12/hbgi_spring_2015_newsletter.pdf), [Montagu's letters](https://www.gutenberg.org/ebooks/17520.html.images) and [Jenner's Inquiry](https://www.gutenberg.org/ebooks/29414.html.images).
- The [Wellcome letter transcription](https://iiif.wellcomecollection.org/annotations/v2/b21017633/b21017633_0014.jp2/line) was inaccessible through the web tool. The [James Lind Library transcription](https://www.jameslindlibrary.org/articles/the-origins-of-inoculation/) corroborates the exchange, scar and attribution.
- Both articles contain 600 numbered prose words. Distinct actual authorship remains unverified. The plan correctly withholds that judgment.
- Both verbose day-shape reports ran and identified no fault in this section. The frame check returned zero failures.
- The full lesson check stopped because the sandbox had no usable temporary directory. Direct read-only checks of all seven pieces returned no failures. Printed dimensions were not verified.
- No classroom trial or independent verification of the anticipated error frequencies was performed. Those expectations remain identified as from memory in the plan.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:3.1": {"courses/english-language-arts-grade-7/u03-1/chart.md": "bd4e9d89832436d8", "courses/english-language-arts-grade-7/u03-1/e63.md": "8a67741abf04f2e6", "courses/english-language-arts-grade-7/u03-1/family.md": "a2de046a6419944e", "courses/english-language-arts-grade-7/u03-1/notes.md": "e8afdcc92cc75596", "courses/english-language-arts-grade-7/u03-1/opener.md": "d1b2fb176e08d756", "courses/english-language-arts-grade-7/u03-1/record.md": "e86c680c861296a1", "courses/english-language-arts-grade-7/u03-1/storage.md": "7d8983e5dc42d3d9", "docs/courses/english-language-arts-grade-7/u03-1.md": "3b695ba607d5e543"}} -->
