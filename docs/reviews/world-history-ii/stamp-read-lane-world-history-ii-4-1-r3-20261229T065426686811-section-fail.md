STATUS: FAIL
Line: section world-history-ii 4.1

I read the section plan, all ten pieces, the full unit plan, the applicable course rules and ledger rows, and both days. The progression from causal chains to a defended historical ranking is sound. The two exits require different judgments and preserve the assessment's five-factor argument. The section needs a correction to its source-reading routine before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:53,75,96` and `e43.md:12`, `e44.md:12-16` | FIRM | lost | `s04.md:23` requires sourcing before reading. Section line 53 explicitly requires maker, date and intended reader before **each** source. The exit records give historical event dates and abbreviated credits, but neither identifies the date and audience of the classroom account. Both exit instructions proceed directly to reading and answering. A student cannot complete the promised source check from those records. | Identify each as a Curio Class classroom summary for grade 10 readers, with its preparation year and underlying sources. Have students check that heading before reading the evidence, inside the existing independent reading time. Keep the causal interpretation off the records. |
| `u04-1.md:53,92-94` | SOFT | content | The unit plan at line 23 asks students to revise questions after reading. The section repeatedly reopens the question, but gives no example of how students sharpen it using newly discovered evidence. | During day 44's existing proposal test, have each writer revise the supporting question to identify one unresolved decision or missing perspective. |
| `u04-1.md:39,71` | SOFT | other | The fixed threshold of ten assumes thirty students. `UNIT-PLAN.md:114` defines many as more than a third of the class. The day pages use the portable wording. | Replace both occurrences of “more than ten” with “more than a third of the class.” |
| `u04-1.md:104` | SOFT | ladder | The section calls the earlier plans “planned only.” Days 17, 27 and 29 already exist. The imperial-competition review is also attached to day 28 in `ledger.csv:515`, although day 29 explicitly teaches competition for resources and routes. | Remove the outdated statement about those earlier sections. Retain the fallback sketch for unavailable earlier work. Point the imperial-competition review to day 29. |
| `wrongs.csv:473,475` | SOFT | key | The Black Death single-cause response and the mill affordability mistake both receive unit 4 error A. The register at `errors.csv:71` defines A as automatic escalation through alliances. Neither practice response alone establishes that misconception. | Use `x` for these two unscored retrieval errors. Give each its own brief corrective note. Retain A for evidence that a commitment supposedly removes government choice. |
| `sources-44.md:12` | SOFT | other | The embedded `s04-P44f` asks for two sketches without a designated space. The notebook direction at line 10 covers longer answers, but the sketch location is left implicit. | Add “Sketch both responses in your notebook” or provide a small two-branch sketch box immediately after the prompt. |
| `sources.csv:210` | SOFT | content | Source 43B is recorded as undated. The [Canadian government page](https://www.canada.ca/en/news/archive/2014/08/canada-beginning-first-world-war.html) supplies August 4, 2014 in its page details. | Record the displayed page date, identifying it as the page-details date. Keep the warning about its erroneous description of Sarajevo. |

Counts: 1 FIRM, 6 SOFT

Data fixes for the lead:

- `ledger.csv:515`, retain the entry and change `note` to `review of world-history-ii u03-2 day 29`.
- `wrongs.csv:473`, `s04-P43a`, change `error` to `x` and `note` to `An initiating event alone does not explain geographic reach. Trace movement between ports.`
- `wrongs.csv:475`, `s04-P44w`, change `error` to `x` and `note` to `Compare the remaining $800 with each cost after removing the loan.`
- `sources.csv:210`, `43B`, change `date` to `2014-08-04 (page details)`.

For the layer above:

- The shared renderer at `scripts/lesson.py:3722-3727` sets high-school blank source sheets to 11-point type. `DEFAULTS.md` and `u04-1.md:110` require 12-point student text. Have the lead reconcile the renderer with the course requirement and verify the resulting sheets. The discrepancy is in the shared rendering rule. I did not count it against the section's authored text.

For the layers below:

- Day 43 promises a five-minute model that day 44 cannot accommodate as written.
- Day 45 needs to receive the complete day 44 handoff, including the named practice sheet and the broader many-misses condition.
- Carry the corrected source-reading routine onto both exit instructions.

Checked / not checked:

- Read all eleven plan fields, the opener, bilingual family note, both records, both practice keys, both source sheets and both exit evidence sheets. Checked against `s04.md`, applicable frame and scope lines, defaults, engine and lesson rules, and relevant CSV rows.
- Both `dayshape.py` reports ran. No fault names section 4.1 or its days. Eight plan days elsewhere were off their engines. `frame.py check world-history-ii` returned zero failures.
- The ordinary lesson check stopped because the sandbox had no writable temporary directory. The rerun with print rendering disabled completed with exit 1 overall and zero filtered failures here. The scoped check independently reported zero failures. Printed fit remains unverified.
- Confirmed Wilson's two paraphrases against [National Archives, point IV](https://www.archives.gov/milestone-documents/president-woodrow-wilsons-14-points), the shipping account against the [Swedish History Museum](https://historiska.se/en/explore-history/history-hub/the-black-death/), and the alliance groupings and partial reply against [Canada's account](https://www.canada.ca/en/news/archive/2014/08/canada-beginning-first-world-war.html). The Canadian account's incorrect description of Sarajevo does not appear on the pieces.
- Checked the naval dates through indexed text from [Stephan Huck, High Seas Fleet](https://encyclopedia.1914-1918-online.net/article/high-seas-fleet/?format=pdf#page=1), the planning chronology through [Oliver Stein, Pre-war Military Planning](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959509/pdf/1914-1918-Online-pre-war_military_planning_germany-2021-03-03.pdf#page=4), and the July sequence through [Germany's Blank Cheque](https://encyclopedia.1914-1918-online.net/article/germanys-blank-cheque-to-austria-hungary/?format=pdf#page=1), [July Crisis 1914](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959198/pdf/1914-1918-Online-july_crisis_1914-2017-01-06.pdf#page=6) and [The ultimatum](https://ww1.habsburger.net/en/chapters/ultimatum).
- The exact [Imperial War Museums article](https://www.iwm.org.uk/history/how-the-world-went-to-war-in-1914) did not open. Its separate [August 1914 factsheet](https://www.iwm.org.uk/sites/default/files/press-release/4_August_1914_Factsheet.pdf#page=1) corroborates the groupings and declaration. Verified the [Rankin and Weise edition and license](https://dc.etsu.edu/etsu-oer/13/), but could not independently inspect the full chapter PDF. Browser check remains for those exact passages.
- Anticipated misconceptions are from memory, as the plan states. Timing is calculated, untested. No classroom trial or rendered-image review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.1": {"courses/world-history-ii/u04-1/e43.md": "4cc4c987633ee869", "courses/world-history-ii/u04-1/e44.md": "57c55b17493c5db1", "courses/world-history-ii/u04-1/family.md": "183213e590222c44", "courses/world-history-ii/u04-1/key-43.md": "886c69c94516f0a1", "courses/world-history-ii/u04-1/key-44.md": "568675a756661798", "courses/world-history-ii/u04-1/opener.md": "cc247f3c7bd5804c", "courses/world-history-ii/u04-1/quick-record.md": "10ab121660ac5b32", "courses/world-history-ii/u04-1/record.md": "8e7a962fa2fcb5fb", "courses/world-history-ii/u04-1/sources-43.md": "7bc1183434aa61bd", "courses/world-history-ii/u04-1/sources-44.md": "b79273b8bb40efc5", "docs/courses/world-history-ii/u04-1.md": "b6bcdab818c29963"}} -->
