STATUS: FAIL  
Line: section english-language-development-grades-k-to-2 9.1

I read the complete section plan, all 40 non-day pieces, the unit plan, the specified course rules and the associated ledger rows. The progression from identifying a choice to defending it with evidence is sound. The assessment pictures and both versions of the private talk task agree with their keys. One timing fault remains in the class vote. The section needs a fix before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u09-1.md:353; d220.md:54 | FIRM | timing | The eight-minute exit spends 1 minute introducing the songs, 3 exchanging reasons, 1 marking ballots and 3 collecting and tallying. That is 480 of 480 seconds before breaking a tie and giving both songs their promised turn. The short route explicitly reserves another 30 seconds for these actions at line 477. | On the regular route give 2½ minutes for the partner exchange, including two 45-second reasons and 60 seconds for listener signals and changes. Keep 1 minute to introduce, 1 to mark and 3 to collect and tally. Reserve the final 30 seconds for the tie and both brief song turns. Update both copies. |
| u09-1.md:320; d218.md:50 | SOFT | engine | The plan assigns the last half-minute of the five-minute independent part to turning toward trios. The day says children finish independently while turning. If regrouping occupies that half-minute, only 4½ minutes remain against the five-minute floor. | Keep children facing their own work throughout the five minutes. Turn to preassigned neighbors during the first minute of the exit, alongside revealing the two choices. |
| record.md:1-16 | SOFT | other | The individual record has the necessary fields. The generated class list defaults to 28 rows under `scripts/lesson.py:3750`, although this plan schedules 30 children. The individual copies still provide a usable record. | Add `rows: 30` to the record header and provide a compact class list with one exit column per day, as required by LESSON-DAY.md:244-246. |
| opener.md:12-18; frame.md:122-123 | SOFT | lost | The frame says the teacher page identifies the year to use with a mixed-grade group. The opener gives the proficiency supports but omits that placement reminder. | Add “In a mixed-grade group, use the year of the youngest grade” to the opener and the first teacher page. |
| family.md:18; s09.md:166 | SOFT | content | The Spanish family note changes the punctuation between the introductory clause and the example. The meaning is preserved, but the copy differs from the unit note. | Restore the unit note's colon after `algo` and retain the Spanish quotation marks. |

**Counts: 1 FIRM, 4 SOFT.**

**Data fixes for the lead:** None. The proposed timing repair preserves the existing eight-minute exit in `days.csv` and the return on day 221.

**For the layer above:**

- Reconcile `scope-and-sequence.md:24-25` with `s09.md:22-24`, `days.csv` day 222 and `frame.md:92-94`. The scope removes levels 1-4 frames for “make alone,” while the unit expressly supplies the final framed line on 222. Specify a unit 9 exception in the scope if 222 is to retain that help. The section follows the unit and day ledger.
- Reconcile `s09.md:150-152` with the engine and day ledger. The prescribed day 208 allocation is 10 + 5 + 10 + 5 = 30 minutes, without an independent part. Day 223 is 3 + 17 + 6 + 4 = 30, again without one. Replace these allocations with the ledger's engine-compatible times for 208 and 223. Retain the ten retrieval minutes on 208 and the 17 private-visit minutes on 223.
- Clarify the teacher prose ceiling in `DEFAULTS.md:5`. It says 450 words. The current kit 21 checker at `scripts/lesson.py:602-605` allows 720 for this course. All 15 pages fall between 675 and 719. I used the current kit's implemented ceiling for the mechanical verdict.

**For the layers below:** Repair the day 214 partner schedule and the day-specific issues in the days report. Carry the section's day 220 timing correction into the teacher page. The repeated vote fault is counted here only.

### Assessment evidence

| Item | Teaching location | Answer exposure and key check |
|---|---|---|
| 208 retrieval, vote and helper | u09-1.md:15, 37-38, 152; earlier picture vote and helper routine | Drawing, blocks and the shelving helper are reserved from 207. Reading the helper picture is the intended skill. Alternate pictures support the retry. |
| 1a, common decision | d210.md:36-42 | `voices.md:8-12` offers two locations without supplying the shared decision. The record remains covered. |
| 1b, requested detail | d211.md:36-42 | `books.md:12` has four Tuesday rug dots and six Monday rug dots. Locating the requested row is the skill. |
| 1c first statement | d212.md:36-42; d213.md:36-42 | The Monday window dot supports the fact. Both response categories remain available in `books.md:14-16`. |
| 1c second statement | d212.md:36-42; d213.md:54 | The judgment about the nicest place needs a sign of personal taste. No category is premarked. |
| 1d, supported choice | d215.md:36-46; d217.md:36-46 | The rug has the larger count on both days. Neither the choice pictures nor the comparison is prelinked. |
| 2, towel message | d215.md:36-54; d219.md:36-54; u09-1.md:378-385 | `towel.md:12-16` records sink 4 and 3, cart 1 and 0. The recommendation and link must be made by the child. The individual word bank supplies no completed reason. |
| 3, original tray reply | d208.md:36-46; d217.md:36-54; d218.md:36-54 | `tray.md:12` gives round 2 and 5, square 0 and 0. The listener favors square. The model answer is absent from the card. |
| 3, exchanged tray reply | Same teaching | `swap.md:12` reverses both measures. The section and item rows reverse the preference and supported reply correctly. |
| R226 A | d212.md:36-42; u09-1.md:442 | The fresh windsock preference requires a personal judgment. Neither category is selected. |
| R226 B | d215.md:36-42; u09-1.md:443 | The fence observation supports movement. No recommendation is supplied. |
| R226 C | d211.md:36-42; u09-1.md:444 | The shed view shows the hanging windsock. Reading the requested view is the skill. |
| R226 D | d208.md:36-46; u09-1.md:444 | The shed preference is the other speaker's proposal. The child must supply a grounded reply. |

### Timing and observation

- The regular private visits fit. Ten visits × (17 + 13 + 60 + 10 seconds) = 1,000 seconds, or 16:40 of 17 minutes. Three groups cover 30 children once. The 20-minute roster covers 4 + 7 + 5 + 9 + 5 = 30 children. Its corresponding visit blocks total 6:40, 11:40, 8:20, 15:00 and 8:20.
- Short day 222 totals 1 + 1 + 6:40 + 5 + 6:20 = 20 minutes. Day 223 totals 2 + 11:40 + 3:20 + 3 = 20. Day 224 totals 9 + 2 + 8:20 + 0:40 = 20. Day 225 totals 3 + 15 + 1:15 + 0:45 = 20. Day 226 totals 1:40 + 8:20 + 1 + 1 + 2 + 6 = 20.
- On short day 224, the first pair has 500 − 200 − 180 = 120 seconds to begin its messages. The next day supplies completion time. On short day 226, a speaker has 500 − 100 = 400 seconds outside the visit. The one-priority grouping and simultaneous rehearsals keep the adult with one group.
- The full assessment's after-class allowance is 30 × 50 seconds plus 30 × 40 seconds = 45 minutes, explicitly divided between two days. Daily marking allows five or ten minutes.

### Late leans

- `g1-si-argue → ela:e1-opinion` — **(d) stands as written.** The unit teaches spoken opinions, linked reasons and the short chart line locally. The later ELA opinion piece is unnecessary here.
- `g1-ss-argue → social-studies:ss1-voting` — **(d) stands as written.** The school problems are supplied locally. The opener and day 207 model voting before the host lesson if necessary.

### Checked / not checked

- Read all eleven section fields, all twenty planned day blocks, both shorter routes, all 40 pieces, the unit plan, relevant frame and scope lines, defaults, engine rules and associated course data.
- Checked the picture records, neutral response spaces, frame withdrawal, private visits, error routing, accessible response paths and invented school contexts. No unsafe physical activity or required personal disclosure found.
- Both verbose day-shape reports produced no finding for section 9.1. The course frame check returned zero failures.
- The filtered full `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only course-specific fallback returned zero failures for the 15 assigned days and their section pieces with browser printing disabled.
- Checked the routine against the publisher's [2017 Language Dives guide](https://curriculum.eleducation.org/sites/default/files/curriculumtools_languagedives_072017.pdf#page=1). The exact [reference recorded in s09-study](https://el-education-production.s3.amazonaws.com/media/documents/CurriculumTools_SupportingEnglishLanguageLearners_0119.pdf#page=6) was not independently confirmed. The edition and credit were checked against `docs/sources/BASE-TEXTS.md:25`.
- Did not render or print the pages, conduct a classroom trial, perform the separate blind key read or judge artistic quality. No finding rests on memory. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-development-grades-k-to-2:9.1": {"courses/english-language-development-grades-k-to-2/u09-1/bank.md": "a841598e7683a44e", "courses/english-language-development-grades-k-to-2/u09-1/bell.md": "b0d7d6ec74f8cc25", "courses/english-language-development-grades-k-to-2/u09-1/bench.md": "58846e477161a7f6", "courses/english-language-development-grades-k-to-2/u09-1/books.md": "913ea46b81beb6ef", "courses/english-language-development-grades-k-to-2/u09-1/chart.md": "53092cc54a6039f4", "courses/english-language-development-grades-k-to-2/u09-1/clock.md": "60868bd98f01912a", "courses/english-language-development-grades-k-to-2/u09-1/coats.md": "3aa33290958fcb9b", "courses/english-language-development-grades-k-to-2/u09-1/display.md": "5c9c335ccb8d910e", "courses/english-language-development-grades-k-to-2/u09-1/family.md": "5b724bb66a1ea21f", "courses/english-language-development-grades-k-to-2/u09-1/frames.md": "9f4d8eed28c6583a", "courses/english-language-development-grades-k-to-2/u09-1/fruit.md": "b9e66fc1ffa32f51", "courses/english-language-development-grades-k-to-2/u09-1/games.md": "4068b30e526d1244", "courses/english-language-development-grades-k-to-2/u09-1/helpers.md": "aa2935aa18d55810", "courses/english-language-development-grades-k-to-2/u09-1/jars.md": "da23992175804c4b", "courses/english-language-development-grades-k-to-2/u09-1/lamp.md": "1892f00b2f5f232c", "courses/english-language-development-grades-k-to-2/u09-1/lid.md": "582c2547f7286201", "courses/english-language-development-grades-k-to-2/u09-1/map.md": "cb5b9309322b07da", "courses/english-language-development-grades-k-to-2/u09-1/mats.md": "a153bc0d9803c205", "courses/english-language-development-grades-k-to-2/u09-1/opener.md": "82665c6fda4eac10", "courses/english-language-development-grades-k-to-2/u09-1/plant.md": "2bce20f14722e95e", "courses/english-language-development-grades-k-to-2/u09-1/poster.md": "9377850d6926684c", "courses/english-language-development-grades-k-to-2/u09-1/reading.md": "d38007cf845147b8", "courses/english-language-development-grades-k-to-2/u09-1/recess.md": "ff550973f151ae75", "courses/english-language-development-grades-k-to-2/u09-1/record.md": "e8fee82fe4a7b0b1", "courses/english-language-development-grades-k-to-2/u09-1/rounds.md": "5619e6b76d778333", "courses/english-language-development-grades-k-to-2/u09-1/sample.md": "2dcd8ad12dd73a61", "courses/english-language-development-grades-k-to-2/u09-1/self.md": "34a572a0e27ecbd0", "courses/english-language-development-grades-k-to-2/u09-1/shelf.md": "ca82c199320b9cc9", "courses/english-language-development-grades-k-to-2/u09-1/sign.md": "df4631a4945aa65a", "courses/english-language-development-grades-k-to-2/u09-1/songs.md": "4d4d29f1df0905d4", "courses/english-language-development-grades-k-to-2/u09-1/star.md": "355673e8c9d73742", "courses/english-language-development-grades-k-to-2/u09-1/strips.md": "e09461b85de2c44f", "courses/english-language-development-grades-k-to-2/u09-1/survey.md": "3578729c6588f789", "courses/english-language-development-grades-k-to-2/u09-1/swap.md": "63d020d7493134a2", "courses/english-language-development-grades-k-to-2/u09-1/towel.md": "d7ea2e76334b65da", "courses/english-language-development-grades-k-to-2/u09-1/train.md": "ac4d38ac71893184", "courses/english-language-development-grades-k-to-2/u09-1/tray.md": "2db3315647d5fcd2", "courses/english-language-development-grades-k-to-2/u09-1/trio.md": "68d2c646d752afc9", "courses/english-language-development-grades-k-to-2/u09-1/voices.md": "0c8bec7a9b06bff2", "courses/english-language-development-grades-k-to-2/u09-1/wind.md": "f70967826ea85954", "docs/courses/english-language-development-grades-k-to-2/u09-1.md": "ed9f0606b5fe5afe"}} -->
