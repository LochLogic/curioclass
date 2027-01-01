STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 8.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 13 supporting pieces, the unit plan and the applicable course rules and data. The six parts total 50 minutes, and removing Partners gives 45. The section needs revision before final reading. Two independent-work assignments leave students without enough work during coaching, and the marking allowance for E90 does not cover its six written entries.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:90,134 | FIRM | one-adult | During five minutes of coaching, day 87 gives peers only date labeling and day 89 gives them only underlining the speaker and recorder. Work 87:17-23 supplies three date periods. Even allowing 60 seconds to locate them and 30 seconds per label leaves 300 − 150 = 150 seconds. Work 89:11-13 supplies both names in one short passage. Allowing 60 seconds to read and 30 seconds per name leaves 180 seconds. Both exceed the two-minute gap threshold. The day pages already supply additional work. | Carry the day-page assignments into the plan. On 87 give two minutes to date the readings and three to match symbols to evidence. On 89 give two minutes to identify speaker and recorder and three to explain what their account cannot establish. |
| u08-1.md:33,70,144; case-90.md:11-17 | FIRM | timing | The blanket 20-second marking allowance covers only 600 seconds for 30 papers. E90 requires separate written entries for Solon, Cleisthenes, council, assembly, offices and the purpose of writing. Six written entries × 5 seconds × 30 = 900 seconds before sorting or writing the private correction. Day 90:102 promises both within ten minutes. | Give E90 its own marking allowance of 20 minutes. Allow 30 seconds to check the six entries and 10 seconds to sort and cue each paper. Change `mark_min` to 20 in the plan and day 90, and amend the ordinary-slip exception in opener.md:18 and day 90's Tomorrow. |
| record.md:12-14; materials.csv:229 | SOFT | other | The individual record and day 87 print directions require 30 copies. The inventory specifies one per room. A teacher following the inventory alone would be short 29 records. | Set the Unit 8 record's `per` field to `student`. Keep all copies in teacher custody. |
| materials.csv:223-241; opener.md:10-18 | SOFT | other | The inventory omits the shared cutting and covering supplies and the daily teacher keys named on the day pages. It also omits the next-day use of the paired practice and case papers. The pages themselves exist and the day headers identify the equipment, so the work can run. | Add the shared supplies to the Question board row and extend the relevant Work and Case `used_days` entries through their private return dates. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv`, Unit 8 record, made day 87, change `per` from `room` to `student`. Add day 88 to `used_days` for the earlier recall notes.
- `materials.csv`, Question board, made day 87, add the marker, covers, stack cutter, section opener and private daily teacher keys to `note`.
- `materials.csv`, Case 87 through Case 91, append days 88, 89, 90, 91 and 92 respectively to `used_days`.
- `materials.csv`, Work 87 through Work 91, add the corresponding next-day return dates, preserving existing later uses.

For the layer above: none.

For the layers below: The day pages need the recall scans, day 87 recording, day 88 three-mark checks and the start of practice feedback on days 87 and 90 retimed. The E90 marking change originates in the section plan and is counted there only.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, repair allocation, simultaneous pairs, preparation, marking, materials and paper custody for 30 students.
- Checked the course shape with `dayshape.py shape`. The independent-work floor is 13 minutes.
- The shorter school-year route does not fold any of days 87-91. There is no once-a-week route for this course.
- Mechanical reports, question validity and cross-page promise review belong to the other readers. No outside factual research was needed for this assignment.
- Timing estimates use the brief's inspection rates and the supplied pages. They are walkthrough estimates, without a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan, and the relevant course rules and data rows. I checked the questions against their sources, illustrations, and answer requirements. Four FIRM findings stand. The most consequential is that the day 89 exit supplies one of the conclusions it assesses.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `case-89.md:11–15` | FIRM | key | `s08-X89` requires students to explain self-government over town and farms. Panel A already says Athens makes its own decisions for both. A student can reproduce that entire required component without understanding a polis. This breaks `lessons.txt:54,69` and defeats the evidence required by `u08-1.md:29`. | Replace A with two concrete instances of jurisdiction. For example, “An Athenian public body settles a dispute about a town street. The same body settles a dispute about a path between outlying farms. Both decisions stand without another country's permission.” Label the illustrations as invented. Retain the repairer and all three scoring requirements. |
| `work-90.md:27–31` | FIRM | key | The instruction beginning “Compare democracy among citizens” supplies the complete three-way comparison required by `s08-P90-6`, including the distinction between oligarchy and tyranny. The answer is embedded in the instruction for that very comparison. This breaks `lessons.txt:54,60,63`. | Teach the three definitions before independent work. Replace line 27 with three unlabeled invented governments in which eligible citizens vote, five families control decisions, and one commander seizes authority. Ask students to identify each form and explain the distribution of power. |
| `work-88.md:19,31` | FIRM | key | The sentence “The valley offered a route through the region” supplies one complete accepted answer to `s08-P88`, which asks for one alternative to sea travel. The student can copy that sentence and satisfy the key without using the geographical comparison. This breaks `lessons.txt:54,69`. | Retain the geographical evidence. Give a fresh decision, such as delivering grain to an inland village and to a ship at Gythio. Ask which journey could stay on land throughout and why. Require a link to the valley or port evidence. |
| `work-88.md:27–29` and `d088.md:43` | FIRM | content | The cited `GR8col` identifies Emporion as a commercial settlement. Its discussion of local inhabitants specifically concerns Sicily and southern Italy. `GR8sea` identifies Emporion and discusses encounters generally. Neither establishes the particular Emporion encounter attributed to these readings. The claim is historically supportable, but exceeds the cited evidence under `lessons.txt:94`. The [Archaeology Museum of Catalonia's Empúries account](https://www.mac.cat/ca/Visita-ns-Portada/Empuries-Portada-Seu/jaciment-empuries) supplies the missing evidence. | Add the museum account to `sources.csv` and credit it on the settlement panel and day. Alternatively, use Sicily as the inhabited-shore example throughout, supported by the existing [Museum of Cycladic Art account](https://cycladic.gr/en/essay/ellinikos-apoikismos/). |
| `work-89.md:11–13` and `work-87.md:25–27` | SOFT | content | The two summaries shift from government serving the many to the many sharing in public affairs. The distinction matters to the question about participation. The registered [Crawley translation](https://www.gutenberg.org/files/7142/7142-h/7142-h.htm) emphasizes whom administration favors. The alternative translation reproduced in [Western Civilization, chapter 3, p. 73](https://content.ctcd.edu/courses/hist2311/m21/ebook/hist2311_ch03.pdf#page=19) emphasizes who holds power. A registered source supports each interpretation, but the summaries obscure the change. | Use the same interpretation in both summaries, or credit the second interpretation to `GR8life` and explicitly ask whether serving many people establishes that many people governed. |
| `work-88.md:11–23` | SOFT | content | The diagram supplies cities, ports, coasts and a possible land link. It supplies no Eurotas River, valley outline or agricultural boundary. Students can make a rough mark near Sparta from the prose, but the diagram cannot support a precise farming-area judgment. | Add a schematic valley band or river with a neutral legend. Until then accept an approximate mark around inland Sparta and do not judge its boundaries. |

**Counts: 4 FIRM, 2 SOFT.**

**Data fixes for the lead**

- `items.csv`, `s08-P88` — replace the stem with “One delivery goes to another village in the Eurotas valley. A second goes aboard a ship at Gythio. Which journey could stay on land throughout? Explain using the map and reading.” Update `answer`, `steps` and `samples` to require the inland journey and a geographical reason. Update its `wrongs.csv` note.
- `items.csv`, `s08-P90-6` — replace the stem with “Identify the form of government in each case. Compare who controls decisions in the three cases.” Require the correct case assignments and comparison in `answer`, `steps` and `samples`. Synchronize its `wrongs.csv` note.
- `sources.csv` — add `GR8emp`, kind `reference`, title `Jaciment d’Empúries`, author `Museu d’Arqueologia de Catalunya`, URL [museum site account](https://www.mac.cat/ca/Visita-ns-Portada/Empuries-Portada-Seu/jaciment-empuries), rights `paraphrase only`, days `88`, use `teach`, why `Earlier inhabitants and contact with Greek settlers at Emporion`, status `checked: 2026-12-31`. This preserves the existing `ledger.csv:2211` case.

**For the layer above:** none. The unit's questions and intended evidence can be preserved through changes to the pieces.

**For the layers below:** Apply the revised valley decision on day 88, keep the revised participation evidence on day 89, and teach the forms of rule before the fresh comparison on day 90. Additional question faults are counted in the days report.

**Checked / not checked**

- Checked all five practice sheets and five exit cases, the opener, family note and record, including the SVG drawing code and symbol positions.
- Checked geographical evidence against the registered [Mycenaean](https://www.metmuseum.org/essays/mycenaean-civilization), [colonization](https://www.worldhistory.org/Greek_Colonization/), [Hellenistic](https://www.metmuseum.org/essays/art-of-the-hellenistic-age-and-the-hellenistic-tradition), [Corinth](https://www.worldhistory.org/Corinth/), [Eurotas](https://culture.gr/DocLib/en_route.pdf), [Gythio](https://www.visitgreece.gr/en/mainland/Peloponnese/Gythio), [Sparta](https://www.worldhistory.org/Sparta/) and [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) sources.
- Checked participation and institutional evidence against [Polis](https://www.worldhistory.org/Polis/), [Athenian Democracy](https://www.worldhistory.org/Athenian_Democracy/), [Ancient Greek Government](https://www.worldhistory.org/Greek_Government/), the [Athenian Constitution](https://www.gutenberg.org/files/26095/26095-h/26095-h.htm), [Blackwell's procedural account](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf) and [Hodkinson's discussion of helotage](https://edithhall.co.uk/wp-content/uploads/2023/03/ancient-slavery-and-abolition.pdf).
- No factual finding rests on memory. The plan's anticipated student errors remain predictions.
- Mechanical checks, timing and handoffs were outside this reader's assigned scope. No rendered pages were opened.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 13 accompanying pieces, the unit plan and the relevant course records. The five exit prompts agree with the unit plan and item ledger. Four promises remain unresolved, including conflicting printing instructions and a discrepancy in the number of individual records required.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| materials.csv:229, record.md:14,40, d087.md:14-15 | FIRM | handoff | The materials ledger specifies one Unit 8 record per room. The record itself and day 87 require one per student. The individual key and cause observations need separate records. | Change the Unit 8 record copy count to `student`. Retain the existing use days and private filing directions. |
| case-90.md:7, d090.md:15,73 | FIRM | content | The case's teacher note directs the teacher to provide writing space on the face. Day 90 reserves the face for the prompt and requires every answer on the reverse strip. Both instructions appear on the teacher page. | Replace the case note with “Print behind the half slip. Enlarge the strip across the reverse. Read neutrally. Students write short labels on the strip only.” |
| u08-1.md:68, work-87.md:19-23, work-88.md:17-29, work-89.md:17, work-90.md:21,29, work-91.md:21 | FIRM | lost | The section promises maker, date, purpose and rights on every source panel. The frame at lines 50-52 also requires a rights line. Several printed credits identify only a reference and a Curio Class summary. The rights recorded in sources.csv do not reach those panels. | Give each original summary a compact maker, date, purpose and rights credit. Identify the underlying reference and its paraphrase status where applicable. Preserve the existing public-domain credits and keep each panel within its word allowance. |
| s08.md:90-91, u08-1.md:113,134-135 | FIRM | lost | The unit promises that pairs match city-states **and colonies** to map evidence on 88 and sort residents by status and permitted activities on 89. The section substitutes one city **or** settlement region and an activity sort. The written days consequently check Corinth and jury eligibility without completing the two promised comparisons. | On 88 assign one city connection and one settlement-region connection to each pair. On 89 have partners check a resident-by-activity sort covering the eligible and excluded groups. Retain the exchange example and unanswered speech question. Update the corresponding practice directions and item rows together. |

Counts: 4 FIRM, 0 SOFT.

Data fixes for the lead:

- `materials.csv:229`, `Unit 8 record`, change `per=room` to `per=student`.
- `items.csv:1076`, `s08-P88-6`, require both the Corinth route clue and a settlement-region route clue. Update its answer, look-fors, samples and corresponding wrong-answer row.
- `items.csv:1049`, `s08-P89`, retain the three activities and judgment about the speech, explicitly assigning the activity sort across resident statuses. Update its answer and look-fors accordingly.

For the layer above:

- `days.csv:88-92` needs a corrected goal-to-item trace. The rule in `data/plans/README.md:68-76` makes an item reference a claim about what the question actually asks.
  - Day 87, replace the map-location `none` with `s08-E1`. Add `s08-E1` to the chronological reach entry, since X87 stops at 550 BCE.
  - Day 88, replace `Athens, Corinth, Sparta = none` with `Athens, Corinth, Sparta = s08-E1 s08-E2`. Replace `colonies from Spain to the Black Sea = s08-X88` with `colonies from Spain to the Black Sea = s08-E1 s08-E2`. X88 asks about an unnamed settlement's motives and exchange. It cannot establish the geographic range. Retain X88 for trade and settlement reasoning.
  - Day 89, add `s08-E3a` and `s08-E3b` to their respective goal pieces.
  - Day 90, replace `juries = none` with `juries = s08-E3c`. Add `s08-E3c` to institutional procedures and `s08-E3d` to the reforms.
  - Day 91, add `s08-E3e` to rule of law and `s08-E3` to the government comparison.
- The supporting day 99 items are at `items.csv:1036-1042,1046`. Preserve the exit goals and the unit's reserved assessment cases.

For the layers below: Restore the missing repair distinctions, printed sentence frames, home practice prompts and rival-route extension detailed in the days report. Carry the corrected partner tasks and case 90 printing directions into the affected days.

Checked / not checked:

- Read the section and unit plans, pieces, applicable standards, defaults, course rules and supporting CSV rows. Checked the map symbols and matching coast panels from the SVG source.
- Both requested day-shape reports returned zero mismatches. The structural frame check returned zero failures.
- The browser-enabled lesson check stopped because the sandbox had no usable temporary directory. Its browser-disabled repository-wide retry had not finished at reporting time. Direct read-only lesson checks on all 18 section files found no failures. Printed page counts remain unchecked.
- This was the promises and mechanical-check read. Independent timing and blind question solving belong to the other readers. No external historical claims were assessed from memory or independently researched.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:8.1": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/case-87.md": "22ba1fee4287a5b9", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-88.md": "c51fd955a0f05710", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-89.md": "fc6e82a9dd0fafc1", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-90.md": "31f0dff15910f822", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-91.md": "22fc671a3b9633a3", "courses/world-geography-and-ancient-civilizations-ii/u08-1/family.md": "53806a827601de3e", "courses/world-geography-and-ancient-civilizations-ii/u08-1/opener.md": "0902d1ea123be0af", "courses/world-geography-and-ancient-civilizations-ii/u08-1/record.md": "ea385ea2226800ab", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-87.md": "5b3ffc69cc4feb89", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-88.md": "5b9747161e5d6f07", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-89.md": "b1656118c2c505ce", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-90.md": "9497db1ce76a6791", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-91.md": "0f6b17c837275528", "docs/courses/world-geography-and-ancient-civilizations-ii/u08-1.md": "16154376ac945e68"}} -->
