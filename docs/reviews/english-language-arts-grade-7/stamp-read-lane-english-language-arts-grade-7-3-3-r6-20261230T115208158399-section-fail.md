STATUS: FAIL  
Line: section english-language-arts-grade-7 3.3

I read the full section plan, all 22 supporting pieces, the unit plan, the relevant course rules, source texts and CSV records. The research sequence, assessment release order and six word-repair routes are substantially coherent. One FIRM stands. The credibility lesson treats the identity of the advertisement's judges as established when the advertisement does not establish it. The section needs correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:139`, `texts/g7-u3-08.md:21`, `items.csv:428` | FIRM | key | Paragraph 1 says the award was given **at** the sales staff's annual meeting. It never identifies the judges or says who selected them. The plan requires the teacher to name the judges, P71-2 requires the sellers' own staff as the answer, and `hard-to-see.csv:72` says the seller chose them. A student who correctly distinguishes the location from the judges' identities cannot earn the stated credit. This breaks W.7.8's distinction between credibility and established fact in `u03-3.md:10`. | Keep the registered advertisement unchanged. Ask students to mark whose meeting hosted the award. Establish the seller's connection to the event, then explain that the judges' independence remains unknown. Change the practice key, error example and associated day 71 teaching and home wording together. |
| `u03-3.md:24,28,32,46` | SOFT | content | Several passages presented as exact questions differ from their current item stems. For example, E70 specifies two quoted questions, while `s03-X70` gives an instruction and a question. The assessed decisions remain substantially equivalent. | Use the exact current stems from `s03-X70`, `s03-X71`, `s03-X72` and `s03-A3` wherever the plan quotes the questions. Keep explanatory directions outside those quotations. |
| `u03-3.md:77` | SOFT | handoff | The opening-repair threshold is expressed as more than ten of thirty. It does not expressly combine nearly and not yet. The unit rule at `s03.md:218` applies proportionally to the actual class. | Write “Count nearly and not yet together. If more than a third of the class misses a component, use the opening repair for the largest need.” Retain the separate groups for other priorities. |
| `u03-3.md:120-121` | SOFT | timing | The short route retains the second group in independent minutes 7 to 11, leaving only minute 12 after that group. The direction to complete comparison, word checking and notes after the group obscures how that student uses the earlier six minutes. The total can fit if the work is reordered. | Specify that group two uses minutes 1 to 2 for selection, 3 to 6 for checking and notes, 7 to 11 for coaching and 12 to complete the further question. Keep the first group and makeup schedules separate. |
| `u03-3.md:97,108` | SOFT | other | The instrument is identified as light and spec only, but field 5 does not expressly judge its fit to the ideal search job as required by `UNIT-PLAN.md:121-126`. | State that `reference-set` partly fits the proposed job because it specifies restricted reference access, while the prepared local file and print index supply the present search route. Retain the outstanding digital-work rule. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead:

- `items.csv`, `s03-P71-2`  
  `stem` = “Whose annual meeting hosted the ribbon award?”  
  `answer` = “The sellers’ sales staff held the meeting.”  
  `steps` = “Needed for has it: Identify the sellers’ sales staff as the group holding the annual meeting. Accept equivalent wording. The advertisement does not identify the judges.”  
  `samples` = “The award was given at the sales staff’s meeting. | It was given at an independent researchers’ meeting.”
- `wrongs.csv`, `s03-P71-2`  
  `shown` = “It was given at an independent researchers’ meeting.”  
  `error` = `K`  
  `note` = “Assumes independent authority without checking the meeting named in the advertisement.”
- `hard-to-see.csv`, day 71  
  `note` = “The award comes from a meeting of the seller’s sales staff. The advertisement does not establish the judges’ independence. The seller selects the letters readers see.”
- `ledger.csv`, day 71, case currently beginning “staff prize”  
  `entry` = “sales staff meeting award, selected customer letters and the mosquito denial”.
- `sources.csv`, `g7-u3-src18`  
  Add `71` to `days` between `69` and `74`. The section expressly uses this source on day 71.

For the layer above:

- `s03.md:59-67,363` contains an earlier version of *The Label Committee*. Its four paragraphs count 263 words with `lesson.words()`. The registered text in `data/plans/ela-texts.csv:702` and `texts/g7-u3-label.md:21-27` counts 250 and differs in wording. Replace the unit-plan draft with the registered four paragraphs or designate the registered file as the sole assessment copy. Retain the 250-word requirement. The section correctly uses the registered text.
- `s03.md:250` and the broader source description at lines 243-250 should reflect the registered editions. In particular, line 247 calls all three cholera pages 2025 editions, while `sources.csv:31` and `g7-u3-07.md` identify the prevention page as December 16, 2026. Update that date without changing the reserved selections.

For the layers below:

- Day 70 does not deliver the recorded five-field citation model before independent use.
- Day 71 inherits the unsupported identification of the judges, counted above.
- The promised day 75 coaching for the E72 citation repair is absent from the receiving plan and day. See the days report.

Checked / not checked:

- Read the kit lessons first, then the specified plans, pieces, course rules, relevant records and registered texts. Checked the earlier instructional examples and the receiving day 75 handoff.
- Both requested `dayshape.py report` runs completed. Neither names section 3.3 or days 70-74.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The fallback `frame.py check english-language-arts-grade-7` returned zero failures. Direct read-only calls to `lesson.check_piece()` found no failures in the 22 pieces.
- Checked the federal selections against [Cholera](https://www.cdc.gov/cholera/about/), [About Yellow Fever Virus](https://www.cdc.gov/yellow-fever/about/index.html), [Yellow Fever: Causes and How It Spreads](https://www.cdc.gov/yellow-fever/causes-and-spread/index.html), [About Polio in the United States](https://www.cdc.gov/polio/about/), [Polio Vaccination](https://www.cdc.gov/polio/vaccines/index.html), [Learn About Polio Factsheet](https://www.cdc.gov/polio/factsheet/index.html), [About Measles](https://www.cdc.gov/measles/about/index.html) and [How Measles Spreads](https://www.cdc.gov/measles/causes/index.html). The selected disease claims are supported.
- Checked the Native nations' losses against [What Happened to the Earthlodge Builders?](https://www.nps.gov/places/what-happened-to-the-earthlodge-builders.htm), the word parts against [epidemic](https://www.etymonline.com/word/epidemic) and [pandemic](https://www.etymonline.com/word/pandemic), and pronunciation against [immunize](https://dictionary.cambridge.org/pronunciation/english/immunize).
- The anticipated errors are the plan's stated judgments from memory. No independent verdict here rests on a remembered external source. Classroom feasibility judgments are estimates. Physical printing and classroom trials were not performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:3.3": {"courses/english-language-arts-grade-7/u03-3/audit-notes.md": "1e24cfdb89346e4f", "courses/english-language-arts-grade-7/u03-3/audit.md": "bb173f34a4acc2be", "courses/english-language-arts-grade-7/u03-3/cross-check.md": "22dbf5b269b42193", "courses/english-language-arts-grade-7/u03-3/e70.md": "c6bb339ce9c89637", "courses/english-language-arts-grade-7/u03-3/e71.md": "30e73d02dc9b8a48", "courses/english-language-arts-grade-7/u03-3/e72.md": "a62b586bc828b0bc", "courses/english-language-arts-grade-7/u03-3/e74-a.md": "6901586b77857d76", "courses/english-language-arts-grade-7/u03-3/e74-d.md": "303863b8f7bd2d30", "courses/english-language-arts-grade-7/u03-3/e74-g.md": "08dd53256a2a729d", "courses/english-language-arts-grade-7/u03-3/e74-j.md": "f4068f35afcd3357", "courses/english-language-arts-grade-7/u03-3/entry.md": "42b52ceb57ae6f5e", "courses/english-language-arts-grade-7/u03-3/leaf-1.md": "cd9ca59fddf8b881", "courses/english-language-arts-grade-7/u03-3/leaf-2.md": "fd6db8f0b2278250", "courses/english-language-arts-grade-7/u03-3/makeup.md": "a093bd6e6ed189ff", "courses/english-language-arts-grade-7/u03-3/opener.md": "1a6ff8f9eadb2734", "courses/english-language-arts-grade-7/u03-3/panel-general.md": "95f6b1088d26f13c", "courses/english-language-arts-grade-7/u03-3/panel-medical.md": "1b91d264eae1e5cc", "courses/english-language-arts-grade-7/u03-3/practice.md": "7b798c8c55455ff0", "courses/english-language-arts-grade-7/u03-3/questions.md": "2426d342182d5b92", "courses/english-language-arts-grade-7/u03-3/repair.md": "16c473e37fd43d01", "courses/english-language-arts-grade-7/u03-3/retrieval.md": "d298a49964a3104f", "courses/english-language-arts-grade-7/u03-3/search.md": "1fa0adb5672c65f3", "docs/courses/english-language-arts-grade-7/u03-3.md": "6f80e54f716d16f7"}} -->
