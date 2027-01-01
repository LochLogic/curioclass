STATUS: FAIL
Line: section world-history-ii 6.3

## Reader: clock (its own verdict: fail)

I read the section plan, all six supporting pieces, both day pages, the unit plan and the relevant course rules and data. The 50-minute schedules add up, but two recurring problems remain in the allocation of teacher attention and independent work. Both survive the shorter routes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-3.md:78,100` | FIRM | timing | Both seven-minute openings reserve five minutes for the returned ticket. The remaining 120 seconds must hold the new prompt, writing and checking. Reading 30 written responses for the requested distinction takes at least 30 × 5 = 150 seconds before introducing the prompt or allowing writing. The same problem appears in `d081.md:35` and `d082.md:35`. | Keep the five-minute return. Use 15 seconds to introduce the retrieval, 45 seconds for everyone to write, 50 seconds to inspect ten responses while everyone checks their evidence, and ten seconds for a common correction. Specify that sampling here, retaining the separate whole-class check in Together. |
| `u06-3.md:53,81,102` | FIRM | one-adult | When ten students need coaching, the other twenty have five minutes of preliminary annotation. On day 81 the two accounts contain just 39 words. Even allowing 60 seconds to read and 15 seconds apiece for two speakers, two dates and two periods gives 150 seconds, leaving 150 seconds unassigned. Day 82 has a similar risk because the comparison cells explicitly stay open during coaching. | Give independent readers two minutes for annotation and three minutes to draft evidence-based notes. On day 81 draft the observation and its limit. On day 82 draft one author comparison and identify a record that could test it. During common work have early starters verify and revise while returning writers draft. Print these directions on the student pages. |
| `u06-3.md:59,61` | SOFT | other | The no-copy route requires a board for the sequence and labeled accounts. Both day headers list a board, but the materials ledger has no board row covering either day. The existing board rows cover earlier units. | Add a room supply row for a coverable board and writing implement covering days 81 and 82. Specify that the teacher prepares the sequence and source labels before class when individual copies are unavailable. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: Add the following row to `data/plans/world-history-ii/materials.csv`, in its existing column order.

```csv
Unit 6 coverable board and writing implement,81,81 82,classroom,room,Prepare the sequence and labeled source notes before class when copies are unavailable. Cover before the exit ticket.,no
```

For the layer above: none. The unit's five-minute opening repair and five-minute follow-up can remain in place.

For the layers below: Days 81 and 82 need the opening and independent-work changes above. Day 81 also needs time for both cutoff marks and the written retry check. Day 82 needs an explicit allocation for reading the earlier evidence aloud. See the days report.

Checked / not checked:

- Checked the 50-minute and 45-minute routes, repair branches, paper requirements, preparation, marking and home schedules.
- Checked the course's shorter-year route. Neither day folds into another. The course meets daily and has no once-a-week route.
- Used the read-only course shape command. The individual-work floor is 13 minutes.
- Mechanical gates, question quality, historical source verification and substantive hand-off judgments were outside this reader's assignment. No outside sources or remembered historical facts were used. Activity durations beyond the printed figures are estimates, not classroom observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all six pieces, the unit plan, the relevant course rules and data rows, and both days. The section needs corrections before the final read. The Hiroshima account reverses the timing of a survivor's teaching career, the August chronology needs a supporting source, and one independent question prints its own answer. The two exit tickets use genuinely different situations from the classroom examples.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| sources-81.md:26 | FIRM | content | Nagaishi did not begin teaching in Tokyo after the bombing as this summary claims. Her daughter's [2025 account of Nagaishi's memoir](https://note.com/fine_tern3559/n/nfbc9d5faba52), opening August 6 section, places her employment as a science teacher before the journey on which she experienced the bombing. U6S17 identifies science teaching but supplies no support for the reversed chronology. P81c and P81d repeat the error. This breaks lessons.txt 13. | Replace the sentence with “Before the bombing, Nagaishi taught science at an elementary school in Tokyo. She recalled stopping unexpectedly in Hiroshima during a train journey.” Credit the daughter's summary separately. Change the practice keys and the immediate-versus-later comparison to distinguish an experience during the bombing from the circumstances that brought another survivor to Hiroshima. |
| sources-81.md:18 | FIRM | content | The mapped [museum chronology, U6S86](https://encyclopedia.ushmm.org/content/en/article/world-war-ii-key-dates), dates the invasion of Manchuria August 8. The [Soviet declaration, U6S73](https://avalon.law.yale.edu/wwii/s4.asp), establishes when the state of war would begin, without documenting the actual launch of operations. The printed August 9 operational date is defensible, but the source rows do not establish it as printed. The distinction is used in P82r. | Retain August 9 and add the [National WWII Museum chronology](https://www.nationalww2museum.org/war/articles/what-and-when-v-j-day), paragraphs on August 9 and the August 15 broadcast. Distinguish the August 8 declaration from the August 9 invasion in East Asia. |
| sources-82.md:13 | FIRM | key | P82s1 asks what a reader studying technological change might notice. The sentence immediately above gives “the emergence of a nuclear age,” exactly the full-credit answer in items.csv:698. Day 82:39 also models the same reading before assigning it independently at line 49. This breaks lessons.txt 29 and 46. | Keep the park paragraph as the model. Replace the independent question with “What question about the people affected would this technological account leave open? Name another record that could help.” Require a specific omission and a relevant record. Change the printed question and P82s1 together. |

Counts: 3 FIRM, 0 SOFT.

Data fixes for the lead:

- **sources.csv** Add U6S115 for the [Nagaishi family account](https://note.com/fine_tern3559/n/nfbc9d5faba52), August 6 opening, published August 6, 2025, daughter’s Japanese summary of the 1965 memoir, day 81, teach, paraphrase only. Add U6S116 for [What (and When) Is V-J Day?](https://www.nationalww2museum.org/war/articles/what-and-when-v-j-day), August 12, 2025, invasion and surrender broadcast paragraphs, days 81 and 82, teach, paraphrase only. Record the actual check dates. Add both IDs to source-map.csv:135.
- **items.csv:691–692** Replace the later-teaching answers, required steps and samples in P81c and P81d with the corrected chronology. Update wrongs.csv:876 to refer to surviving the bombing rather than a subsequent career.
- **items.csv:698** Replace P82s1's stem as above. Require a human consequence missing from the technological account and an appropriate independent source. A valid sample is “How many people died in Hiroshima? The city's estimate through December 1945 helps answer that.” Update the contrasting sample and wrongs.csv:883 accordingly. Increment changed item versions.

For the layer above: none. Unit plan s06.md:185 specifies the science-teacher passage without assigning the erroneous chronology.

For the layers below: Carry the Nagaishi correction into d081.md:55 and the changed park question into d082.md:49. Additional day findings follow.

Checked / not checked:

- Checked the fission SVG and its labels against the [Department of Energy explanation](https://www.energy.gov/ne/articles/fission-and-fusion-what-difference). Checked both cutoff dates against [Hiroshima's estimate](https://www.city.hiroshima.lg.jp/english/peace/1029920/1009857.html) and [Nagasaki's museum record](https://nagasaki-bunkanet.jp/institution/%E9%95%B7%E5%B4%8E%E5%8E%9F%E7%88%86%E8%B3%87%E6%96%99%E9%A4%A8/).
- Checked the blackout against [Yoshitomi's published memoir](https://www.mofa.go.jp/mofaj/files/100520804.pdf#page=1). The original memorial-hall URLs for [Yoshitomi](https://www.global-peace.go.jp/en/taikenki/en_taikenki_syousai.php?gbID=6) and [Nagaishi](https://www.global-peace.go.jp/en/taikenki/en_taikenki_syousai.php?gbID=2251) were inaccessible through the web tool. Their English versions remain browser checks.
- Checked the [park lesson](https://www.nps.gov/teachers/classrooms/debating-the-atomic-bombs.htm), [2025 Hiroshima declaration](https://www.city.hiroshima.lg.jp/english/peace/1029846/1029847/1029848/1052168.html), [2017 prize addresses](https://www.icanw.org/nobel_prize) and [Nihon Hidankyo statement](https://docs-library.unoda.org/Treaty_on_the_Prohibition_of_Nuclear_Weapons_-ThirdMeeting_of_States_Parties_%282025%29/NH_-_Hamasumi-MSP3-HighLevel-EN.pdf).
- No historical finding rests on memory. Mechanical checks, timing and handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all six supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. The section preserves the two historical goals, the distinction between testimony and interpretation, and the reserved assessment material. Three promises remain unfulfilled across the plans, pieces and records. The section needs correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-3.md:81`, `sources-81.md:15-28`, `source-map.csv:48,135`, `ledger.csv:985` | FIRM | lost | The plan promises each reader a chapter 13 summary alongside two survivor accounts. `days.csv:82` names that base and `source-map.csv:48` records the decision to keep it. The piece supplies a diplomatic history attributed collectively to other sources. The chapter summary remains planned in the ledger. No chapter 13 source row covers day 81, and the day's credit claims original work. | Supply the promised short, corrected chapter 13 summary in *Two cities*. Identify its passage and adaptation in the source record, credit it on day 81, and retain the separate diplomatic evidence and both survivor accounts. Update the source map and ledger together. |
| `u06-3.md:47-53`, `opener.md:14` | FIRM | handoff | The section gives a first correction and a fresh retry on days 82 and 83. Neither the plan nor the opener assigns a correction or follow-up when that retry still fails. This loses the second opportunity required by `lessons.txt` point 44 for O, E, P, Y and F. Day 88's allocation is expressly for scored omissions (`u06-4.md:136`), so it does not automatically receive these unresolved daily errors. | Within each receiving day's existing five guided minutes, reserve three minutes for the contrast, 90 seconds for the appropriate fresh response and 30 seconds for correction against the evidence. Record unresolved letters under Follow-up during common work. Name the corresponding second evidence check in the receiving day's common task, with a separate written route for each secondary error. Carry this instruction into the opener and the day 83 handoff. |
| `sources-81.md:15-28`, `sources-82.md:12-24`, `e81.md:10-14` | FIRM | content | `LESSON-DAY.md:441-445` requires a rights line under each social studies source. `u06-3.md:128` also promises source identification and mediation. The pieces give general descriptions of original summaries or no rights statement. The teacher cannot distinguish the public-domain presidential record from the copyrighted testimony and other paraphrase-only records on the printed pieces. | Add a short source and rights line under each record, using the corresponding `sources.csv` entry. Identify the memorial translations, the municipal and prefectural records, the government report and the separate campaign selections. Keep the exit recollection separate from the teaching passage. |
| `u06-3.md:126`, `ledger.csv:986`, `sources.csv:405-406,464` | SOFT | other | The plan and written ledger still describe the survivor selections as pending, although the source register records the two accounts as checked. The 2024 prize context uses the organization's checked 2025 statement, while the plan still describes a different verification route. | Reconcile the selection instructions with the actual checked records. Mark the chosen memoir passages as the main selections and identify the checked statement supporting the prize context. Preserve alternatives as contingencies. |
| `u06-3.md:37`, `items.csv:613`, `e82.md:10` | SOFT | content | E82's quoted question differs from the question the ticket generator uses. The two versions ask for the same diplomatic inference and editorial choice, and the key accepts the same answers. | Use the exact `s06-X82` stem in the plan, keeping the fictional assignment on the evidence sheet. |
| `opener.md:10-14` | SOFT | other | The opener gives the general correction procedure but omits the section's specific error register and supply list called for in `LESSON-DAY.md:32-34`. The individual days recover most of this information. | Add the five brief error contrasts, their receiving days, the two reading titles, the evidence slips and the numbered folder routine. |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- `sources.csv` add a checked chapter 13 bombing-decision passage for day 81 with its actual page range, adaptation credit, CC BY 4.0 rights and corrections. Do not extend `U6S108` without checking the applicable passage. Its current citation covers different material.
- `source-map.csv:135` include the new source ID and identify the corrected chapter 13 adaptation alongside the original activities. Retain the `etsu-13-bomb` keep decision at line 48.
- `ledger.csv:985` assign day 81 and change the chapter-summary entry to written once supplied. At line 986 remove the obsolete pending-selection qualification after confirming the existing checked entries.
- `sources.csv:393-394` change `U6S4` and `U6S5` days from `81 83 87` to `81 82 83 87`. Day 82 explicitly reopens both estimates.
- `handbacks.csv:111-112` retain the present days and five-minute Warm-up allocations. Add the correction and follow-up procedure to the notes for the five guided minutes.

For the layer above: none

For the layers below: Days 81 and 82 need the handoff and delivery corrections detailed in the days report. Day 83 must receive E82, preserve separate Y and F corrections, and reopen *Two cities*. Its section plan schedules those activities, but its day page does not yet exist.

Checked / not checked:

- Read `s06.md`, `u06-3.md`, all six section pieces, applicable frame and scope lines, course defaults, engine and lesson rules, and the relevant CSV rows.
- Traced the day 80 handoff, day 83 receiving plan, saved readings, error letters and the reserved 3a and 3b assessment work.
- Both verbose day-shape reports found no fault here. Eight plan findings concern later sections. `frame.py check world-history-ii` reported zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The course-specific check with browser printing disabled reported zero failures across both days and all six pieces. Print fit remains unverified.
- This was the assigned promises read. Historical sources were compared against their repository records, not independently reopened on the web. No finding rests on my memory. The unit's anticipated errors are explicitly marked as originating from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:6.3": {"courses/world-history-ii/u06-3/e81.md": "2505055a5ded7848", "courses/world-history-ii/u06-3/e82.md": "71aa88612f931035", "courses/world-history-ii/u06-3/key-exits.md": "d9a26ec8ab9aaf44", "courses/world-history-ii/u06-3/opener.md": "22cc1af795eb7560", "courses/world-history-ii/u06-3/sources-81.md": "046a5b01d4a32b55", "courses/world-history-ii/u06-3/sources-82.md": "153bd5623e3e9410", "docs/courses/world-history-ii/u06-3.md": "93c2d6f5bbf50773"}} -->
