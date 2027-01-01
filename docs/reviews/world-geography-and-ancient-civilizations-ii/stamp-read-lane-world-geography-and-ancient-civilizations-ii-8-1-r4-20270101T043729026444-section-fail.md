STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 8.1

## Reader: clock (its own verdict: pass)

I read the section plan, all 13 supporting pieces, the unit plan, the relevant course rules and the associated data rows. The section's schedule can accommodate one teacher and 30 students. The five-day plan preserves the independent work and exit windows on the shorter route. Two preparation and materials issues need clarification. The day pages introduce additional timing faults reported below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `case-88.md:7-11`, `case-89.md:7-15`, `case-90.md:7-25`, `case-91.md:7-11` | SOFT | other | Each reverse master contains one case. The exit generator prints two fronts per sheet. Unlike Case 87, these masters require the teacher to arrange a second copy on the reverse. Fifteen sheets copied directly would give 30 fronts but only 15 cases. This is particularly risky for the full-width Day 90 writing strip. | Supply two vertically aligned copies on each reverse master, following Case 87. Keep both Day 90 strips full width. Specify actual-size duplex printing and the flip edge. |
| `u08-1.md:68-70`, `materials.csv:224,233,235,237,239,240-241` | SOFT | other | The materials ledger omits several days on which the returned practice sheets are physically used. The room supplies also omit the marker, covers, stack cutter and teacher key named throughout the day headers. The materials exist or are ordinary classroom supplies, so the omission does not itself prevent the lessons from running. | Correct the use dates and room inventory as listed below. Keep the returned sheets in numbered folders. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead:

- `materials.csv` Work 87 `used_days` = `87 88 89 98`.
- Work 88 `used_days` = `88 89`.
- Work 89 `used_days` = `89 90 92 98`.
- Work 90 `used_days` = `90 91 98`.
- Work 91 and Case 91 `used_days` = `91 92`. Add the unused backed makeup slip instruction to Case 91.
- Add to the Question board row made on Day 87 the note `Include marker, display covers, paper covers, adult-operated stack cutter and private daily teacher keys.`
- Extend the Folded transfer row made on Day 86 to `used_days` = `86 87` for the retained work named in `d087.md:31`.

For the layer above: none.

For the layers below: The day pages need corrected scan windows, explicit time for instructions and a feasible Day 91 makeup route. See the days report.

Checked / not checked:

- Checked the 50-minute schedule, 45-minute route, repair allocations, preparation, marking, paper quantities, previous work and handling arrangements.
- Checked `dayshape.py shape` for the 13-minute independent-work floor.
- The course meets daily. No once-a-week route is specified. The shorter school-year route does not combine these five days.
- The mechanical reports, question review and general handoff review belong to the other readers.
- No physical print test or classroom trial. Timing judgments use the brief's prescribed rates and the pages' stated allowances. No outside factual claims or memory-derived evidence were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan, the relevant course rules and data rows, and the source material behind the questions. The five exit cases provide fresh stimuli. Two independent practice sheets, however, supply answers to parts of their own questions. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| work-89.md:15,25; items.csv:1049 | FIRM | key | `s08-P89` asks students to sort four groups against three activities. Line 15 gives that entire classification, including the additional jury qualification, in the same group and activity order. Day 89:51 has the class read it before the independent sort at line 61. A student can reproduce every eligibility entry without applying the rule. The separate judgment about the speech remains a genuine question. This breaks lessons 4 and 46. | Keep the participation reading. Replace the independent sort with four previously unseen individual profiles, including an adult male citizen whose jury qualifications are unspecified. Ask students to determine each person's access to debate, voting and jury service, then defend their choice of activity for testing the speech. Retain all four groups and all three activities. |
| work-90.md:23,31; items.csv:1050 | FIRM | key | `s08-P90` asks what the draw decided and what the jurors decided. Line 23 supplies both answers in one clause, immediately above the question. The first question about access to power requires inference, but the other two answers can be copied. This breaks lessons 1, 4 and 46. | Keep the historical selection note. Give an invented trial in which a qualified citizen's token is drawn and the selected panel subsequently considers conflicting evidence. Ask whether the token establishes the result of the case, who still has to decide, and how the selection method affects access to judging. Require application to the new trial. |
| case-89.md:15; items.csv:1021 | SOFT | key | The printed direction requests two activities for eligible citizens. The key also identifies the eligible population. A student could reasonably supply the requested activities without explicitly identifying that population. The section plan at line 29 specifies the three required elements more narrowly. | Print “Identify who was eligible to vote in the assembly and give two activities eligible citizens could undertake.” Keep the territorial and repairer requirements. |
| case-90.md:11-23 | SOFT | content | The sole date heading, “Sixth century BCE,” sits above both reformers and the subsequent institutional diagram. It can be read as dating the entire procedure to that century, although work-90.md:19 and u08-1.md:11 distinguish the later procedures. | Label the reform portion “Sixth-century BCE reforms” and give the institutional portion a separate heading, “Later democratic Athens.” Keep the functions blank. |
| work-87.md:17,19; work-88.md:27,29 | SOFT | content | The abbreviated credits omit the course sources that most directly establish independent colonies, encounters involving conflict and the geographical distribution of settlements. The relevant evidence exists in `GR8sea` and `GR8life`. | Add World History Encyclopedia, *Greek Colonization*, to the settlement credits, and identify the Western Civilization chapter where its account is used. Preserve the existing museum credits. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s08-P89` and `s08-P90`: replace the stems and corresponding `answer`, `steps` and `samples` cells with the changed cases above. Raise both versions from 2 to 3. Keep the existing codes and skills.
- `wrongs.csv`, `s08-P89` and `s08-P90`: update the feedback notes to refer to the new profiles and trial. Preserve errors D and E respectively.
- If adopting the revised eligibility direction, synchronize `s08-X89` with the direction and raise its version from 2 to 3.

For the layer above: none. The unit plan permits different practice cases while preserving the required historical distinctions.

For the layers below: Day 89's independent and home directions and day 90's independent and home directions must use the revised practice cases. The separate day-level findings follow below.

Checked / not checked:

- Checked the section's five exit specifications against `s08.md:65-73`, the five `days.csv` rows and the item keys, samples and wrong-answer rows.
- Read the drawing code for both practice maps and both copies of the paired exit maps. The exit panels share the same coastline and scale. The later panel adds two eastern settlement marks without supplying a political boundary.
- Checked the geography and settlement evidence against [Mycenaean Civilization](https://www.metmuseum.org/essays/mycenaean-civilization), [Greek colonisation](https://cycladic.gr/en/essay/ellinikos-apoikismos/), [Greek Colonization](https://www.worldhistory.org/Greek_Colonization/), [Hellenistic expansion](https://www.metmuseum.org/essays/art-of-the-hellenistic-age-and-the-hellenistic-tradition), [Empúries](https://www.mac.cat/ca/Visita-ns-Portada/Empuries-Portada-Seu/jaciment-empuries) and [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/).
- Checked location and labor claims against [Western Civilization, chapter 3](https://content.ctcd.edu/courses/hist2311/m21/ebook/hist2311_ch03.pdf), [Corinth](https://www.worldhistory.org/Corinth/), [Sparta](https://www.worldhistory.org/Sparta/), [the Eurotas valley account](https://culture.gr/DocLib/en_route.pdf) and [Hodkinson and Hall](https://edithhall.co.uk/wp-content/uploads/2023/03/ancient-slavery-and-abolition.pdf). The listed [Gythio page](https://www.visitgreece.gr/en/mainland/Peloponnese/Gythio) was inaccessible to the web tool. [Strabo 8.5.2](https://topostext.org/work/144) independently confirms its seaport role.
- Checked the political and historical evidence against [Thucydides 2.37](https://www.handprint.com/SC/THU/pelwar.bj.html), [Athenian Constitution](https://www.gutenberg.org/files/26095/26095-h/26095-h.htm), [Polis](https://www.worldhistory.org/Polis/), [Athenian Democracy](https://www.worldhistory.org/Athenian_Democracy/), [Ancient Greek Government](https://www.worldhistory.org/Greek_Government/) and [Blackwell's overview](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf).
- The predicted student errors are marked as memory-derived in the plan and error register. No historical finding above rests solely on memory.
- Mechanical checks, timing, handoffs and visual quality were outside this reader's assigned scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all 13 pieces, the unit plan, the relevant course rules and ledger rows, and traced their promises through days 87–91 and the adjoining lessons. The ordinary exit returns and the teaching sequence agree. The materials ledger omits required uses, and the makeup procedure does not complete the promised feedback cycle. Both need repair before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `materials.csv:233–241` | FIRM | handoff | The `used_days` records omit actual uses. Day 88 expressly reuses Work 87 for Partners (`d088.md:14,65`). Days 89–91 check repairs against the previous day's returned reading (`d089.md:33`, `d090.md:34`, `d091.md:33,55`). Day 92 returns Work 91 (`d092.md:14,31`). The ledger omits all five receiving days. A teacher assembling materials from those rows would omit papers the lessons require. | Add the receiving days to the five Work rows as specified below. Name the returned Work sheets explicitly in the receiving headers and include their paths in `leans_on` where missing. Preserve the later uses already recorded. |
| `u08-1.md:70`, `handbacks.csv:158–167` | FIRM | handoff | The plan gives makeup writers five minutes to complete the previous slip and includes them in coaching. The receiving pages check late slips during coaching (`d088.md:57`, `d089.md:59`, `d090.md:58`, `d091.md:55`, `d092.md:59`). No line specifies when the newly marked paper goes back, when its writer acts on the actual cue, or where a writer who misses that repair gets another try. The ordinary opening return happened before the makeup was written. This breaks `lessons.txt:40,89` and the brief's requirement for a named return and second place. | Give late slips an explicit private return, correction and fresh retry on the receiving day or a named following day. Identify the minutes replaced, preserve the ordinary repair and independent floor, and put the same conditional route in the opener, receiving pages and existing handback notes. Include the day 91 to 92 boundary. |
| `u08-1.md:185` | SOFT | other | The two quoted discussion questions differ from their actual rows. `s08-P87-1` names Pericles, and `s08-P90-4` adds the condition about focusing on recorded law. The intended work survives, but the second qualification affects which omission the student is considering. | Use the exact stems from `items.csv:1064,1087` in field 7. Preserve the existing item IDs and questions. |
| `u08-1.md:68`, `case-88.md:11`, `case-91.md:11` | SOFT | other | The invented dispatch and road-office case are identified as invented, but unlike the other case panels they lack a dated description of their instructional purpose. The generated footer supplies ownership and licensing. | Add a short original-case credit to each, identifying Curio Class, 2026 and the comparison being practiced, without supplying either answer. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `materials.csv`, `Work 87`, change `used_days` to `87 88 89 98`.
- `materials.csv`, `Work 88`, change `used_days` to `88 89`.
- `materials.csv`, `Work 89`, change `used_days` to `89 90 92 98`.
- `materials.csv`, `Work 90`, change `used_days` to `90 91 98`.
- `materials.csv`, `Work 91`, change `used_days` to `91 92`.
- `handbacks.csv:158–167`, retain the ordinary five-minute contrast and five-minute retry rows. Add the conditional late-paper return, cue, fresh attempt and verification to their notes once the receiving pages allocate those minutes. Do not book a third simultaneous repair.

For the layer above:

- `days.csv:88–89`, correct the `shows` claims. Day 87's `s08-X87` compares approximately 1200 and 550 BCE, not the full reach through 300 BCE. Assign the location claim to `s08-E1` and include `s08-E1` for the full dated reach. Day 88's `s08-X88` asks about settlement motives and exchange without naming Spain, the Black Sea or any of the three cities. Assign the three-city claim to `s08-E2` and the geographic extent to `s08-E1`. Keep `s08-X88` for the settlement and trade inference it actually elicits. Evidence is in `items.csv:1019–1020,1036–1037` and `data/plans/README.md:64–76`. Keep the unit's exit prompts intact.
- `days.csv:89`, add the slavery sensitivity note required by `scope-and-sequence.md:5`. Day 88 explicitly reads about forced helot labor in `work-88.md:19` and gives the warning in `d088.md:53`. The current note cell is blank.

For the layers below: Preserve the geographic work on the shorter day 88, name the essential reading on the day 90 home page, and complete the day 91 makeup handoff. See the days report.

Checked / not checked:

- Read the complete section and unit plans, opener, family note, record, five Work sheets and five Case sheets. Checked applicable frame, scope, defaults, engine, day and section-plan rules.
- Traced all five day blocks, named practices, frames, contrasts, extensions, exits, collection and return routes, and the later use of saved institutional evidence. Day 98's plan receives the retained evidence at `u08-3.md:197`. Its day page is not yet present.
- Both verbose day-shape reports passed, with zero days or plans off their engines. The structural frame check passed.
- The repository-wide filtered lesson check did not finish. The scoped `lesson_course.py` check reported zero failures on all five days and 13 pieces with print rendering disabled. Physical print fit was not verified.
- This was the promises and mechanical-check read. Independent timing, historical source verification and blind question solving belong to the other readers. No outside factual conclusion rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:8.1": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/case-87.md": "8c6b6bb3edf009d8", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-88.md": "c51fd955a0f05710", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-89.md": "223fdb335384e029", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-90.md": "0e879ac6c060f199", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-91.md": "22fc671a3b9633a3", "courses/world-geography-and-ancient-civilizations-ii/u08-1/family.md": "53806a827601de3e", "courses/world-geography-and-ancient-civilizations-ii/u08-1/opener.md": "a676fd34375340da", "courses/world-geography-and-ancient-civilizations-ii/u08-1/record.md": "ea385ea2226800ab", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-87.md": "9d77127bad36138a", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-88.md": "9cb3afa06994b5ac", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-89.md": "3e78f9a7e0b53ac2", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-90.md": "ca04734b332652f3", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-91.md": "1ca3b153c4511757", "docs/courses/world-geography-and-ancient-civilizations-ii/u08-1.md": "58ba17e555346bd2"}} -->
