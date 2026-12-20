STATUS: FAIL
RIPPLE: none

# Section 4.1 full day read, days 89 to 113

**English language development, grades K to 2, kindergarten year**  
**Unit 4, Pushes, pulls and the sun**

The instructional sequence is coherent. The movement from ordered actions to observation, cause, comparison and independent explanation is well supported. The principal faults concern evidence collection, time allocation, missing practice rows and what the printed pages actually provide.

## FIRM faults

### 1. Spoken exits leave most children without observable exit evidence

**Locations:** `d089.md:46`, `d090.md:46`, `d091.md:42`, `d096.md:42`, `d097.md:42`, `d098.md:46`, `d099.md:42`, `d101.md:42`, `d105.md:42`, `d109.md:42`, `d110.md:46`, `d113.md:44`.

All children are asked to speak, but the adult hears between two and six. The remaining children have no independently observable exit response. Day 110 provides the clearest example. The teacher hears one pair, although the day's response is supposed to establish whether each child can connect the pull to the result.

The course's `DEFAULTS.md:10` explicitly prohibits a rotating six from standing in for an exit. The day-writing rule in `docs/pipeline/kit/day.txt:27` requires an answer every child shows and the teacher scans. Hearing all 30 individually at 45 seconds each would take 22½ minutes before setup.

**Exact fix:** Retain the independent spoken production and sampled verbatim evidence. Add a simultaneous, individually prepared response that the teacher checks across the room before the sampled tellings. For example, on day 96 everyone privately selects the matching speed picture and reveals it together. On day 110 everyone independently indicates the action and resulting change in order. Record that visible evidence separately from spoken production. Preserve blank cells for unheard language features. Reconcile the section plan and item paths as described under “For the layer above.”

### 2. Four independent-work blocks spend their entire allocation before the final task

**Locations:** `d104.md:36–38`, `d106.md:36–38`, `d107.md:36–38`, `d108.md:36–38`.

Each block has five minutes. Each assigns one minute of contrast, three minutes of retry and one minute of checking. Each then requires additional independent work.

| Day | Additional work left without time |
|---|---|
| 104 | Sketch the low shelf and whisper its distinguishing detail |
| 106 | Name the cooling goal, sketch a tied seat and whisper the comparison |
| 107 | Place the push-to-roll arrow and give the reason |
| 108 | Sketch the cooling goal and identify success |

The five-minute handbacks in `handbacks.csv:110,112–114` are real commitments. The section plan also requires the independent tasks.

**Exact fix:** Write the independent task into the three-minute retry or the final checking minute, explicitly identifying what children do while the teacher coaches. Where the returned skill and the new task differ, give the flagged group its full repair and let the other children complete the independent task concurrently. State what counts as the final individual response for each group.

### 3. The teacher-page formatter suppresses six required prompts

**Locations:** `d104.md:44`, `d113.md:44`.

The teacher formatter in `scripts/lesson.py:1204–1211` converts an item reference preceded by an unfinished phrase into an item label.

Consequently, day 104 produces “Then item X104c” instead of the required question about what changed. Day 113 produces five item labels where the teacher is instructed to read one assigned question. These prompts exist in the ledger, but the teacher page does not supply their wording at the point of use.

**Exact fix:** Put `[[s04-X104c]]` on its own line after the preceding response. On day 113 give each route its own completed label and put its item reference on the following line. Preserve the five existing IDs and keys. Verify that the teacher page prints the full prompts while the child receives only the assigned case.

### 4. Planned questions have no practice rows

**Locations:** `d089.md:26,34,38`, `d090.md:30,38`, `d091.md:34`, `d092.md:26`, `d093.md:30,38`, `d094.md:26`, `d095.md:30`, `d100.md:30`, `d106.md:34`.

Unit 4 has 39 exit rows and nine end-of-unit rows. It has **zero practice rows**. Several questions that children answer are written directly into teacher prose. These include the day 92 retrieval task, the day 93 direction question and the day 95 question identifying the reason clause.

`LESSON-DAY.md:54–56,129–131,273–276` requires questions to live in data and planned asks to include the expected response. The missing rows also prevent systematic comparison of those practice cases with reserved checks.

**Exact fix:** Add practice rows for the actual elicited questions and retrieval tasks, with their expected responses, relevant wrongs and skill IDs. Reference them from the teacher pages using the planned Ask format. Keep purely explanatory teacher statements and unassessed echoes in prose.

### 5. The printed day 106 ticket lacks the two designated drawing spaces

**Location:** `d106.md:9,42`.

The key for `s04-X106a` in `items.csv:311` directs the child to use two spaces in order. The day gives each child one generated half slip and reserves the scene for viewing. The slip generator produces one drawing box for that single paper item. There is no second designated space and no order instruction for the shared box.

That distinction matters because exchanging the two shadow positions is error C.

**Exact fix:** Have the adult divide the drawing box into two spaces before distribution, with a neutral tree symbol on the left and sheet symbol on the right. Read the order aloud before drawing. Keep the shadow positions blank and the spoken explanation separate.

### 6. Four At home totals disagree with the actual directions

**Locations:** `d104.md:62`, `d106.md:60`, `d107.md:60`, `d108.md:60`.

Each home block prints a five-minute exit and then tells the adult to allow six additional minutes. The generated total is 20 minutes, while the instructions require 26. `LESSON-DAY.md:243–245` requires all minutes to be carried by the part headings.

**Exact fix:** Change each affected exit heading to `11 min. Exit ticket.` and remove the instruction to add six minutes. The resulting 26-minute home day fits the course's 15-to-30-minute range.

### 7. An At home reading is absent from the day's dependencies

**Location:** `d108.md:8–10,54`.

The adult must echo a reason from *Two Pushes*. The text is `pushes.md`, but day 108 neither lists nor links it. `materials.csv:176` assigns that reading to days 95, 96, 97 and 109. The home path expressly allows skipping earlier days.

**Exact fix:** Replace the home instruction with the complete familiar reason already modeled at line 30, “It rolled farther because we pushed harder.” Have the adult point to the two corresponding pictures. This preserves the task without introducing another required reading.

### 8. Required disclosure guidance is incomplete throughout the home path

**Locations:** `d089.md:66` through `d113.md:64`, the final paragraph of every At home block.

The repeated guidance tells families to seek “a crisis line.” The section plan at `u04-1.md:14` incorporates the health disclosure procedure. `docs/courses/health/APPROACH.md:80–83` requires the named national child abuse and crisis services, distinguished by purpose, together with the instruction to involve another safe adult.

**Exact fix:** Use the complete existing home disclosure wording at `u05-1/d114.md:66` throughout these 25 blocks. Retain the separate classroom directions about privacy, reporting and the next adult.

### 9. The adaptation credits are incomplete

**Locations:** `d095.md:11,86`, `d100.md:11,86`.

Both headers say `credit: ours`, while both teacher pages expressly identify adapted material. The day 95 credit omits the originating curriculum and author. Neither adaptation line provides the license link required by the lesson credit rules.

**Exact fix:** Supply the appropriate short adaptation credit in the header and teacher Credit section, naming the original, author, edition or table, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the change made by Curio Class. Distinguish the original ball example from the adapted sentence routine, and the original slide model from the published concrete comparison.

The [2017 Language Dives guidance](https://curriculum.eleducation.org/sites/default/files/curriculumtools_languagedives_072017.pdf#page=1) supports the teaching routine. The [publisher's terms](https://www.eleducation.org/terms-of-use) identify the relevant 2017 curriculum edition as CC BY 4.0. The [temperature study](https://link.springer.com/article/10.1007/s00484-021-02074-4) also confirms its CC BY 4.0 terms.

## SOFT notes

1. **Shorter paths throughout, particularly `d104.md:68`, `d110.md:70` and `d111.md:64`.** Precutting, prearranging and preseating are often already required before class. They provide little guidance when an actual teaching block runs short. Name a repeat or extension that may be omitted while protecting the independent response and assessment.

2. **`d091.md:38`, `d094.md:42`, `d096.md:38`, `d098.md:42`, `d099.md:38`, `d101.md:38`, `d102.md:42`, `d109.md:38`.** The material ledger generally supplies practice pieces per pair. These individual activities would run more reliably with duplicate loose pictures or a stated staggered turn. Several student pages provide a blank placement space rather than the referenced picture itself.

3. **`d101.md:54–58`.** The home adult is asked to read two model slide lines. The slide card has no printed captions. Repeat both sentences in the home block so a family starting here can run the practice.

4. **`d110.md:36–38`, `d111.md:28–34`, `d112.md:24–30`.** Explicitly cover the cart and bench captions after the required readings, leaving the stimulus pictures available. This would distinguish the listening input from the later independent explanation without changing the supplied evidence.

5. **`d096.md:42`.** The speed exit tests recognition of the later speed through spoken production. It is narrower than the full day's work with movement vocabulary. The section plan deliberately specifies that narrower exit, so it does not fail this read.

## For the layer above

1. **The section's spoken-evidence plan conflicts with the course exit rule.** `u04-1.md:136–140` designs sampling with unheard cells left blank. The individual day blocks implement that design. The section needs an explicit way to collect visible evidence from everyone while preserving the spoken production required by the unit. Changing all these exits to recognition alone would reduce the assessed demand.

2. **The repair schedule needs a consistent concurrent model.** `u04-1.md:103,136` assigns full five-minute repairs within five-minute individual blocks. Specify which practice those repairs replace and which final action constitutes the check. Day 92 needs the same clarification when the job-purpose repair precedes the private ball recount.

3. **The assessment schedule has essentially no margin for additional adult directions.** `s04.md:54–56` and `u04-1.md:419,425–440` allocate all 20 conference minutes every day. Day 110's four-minute listening allotment is also entirely allocated. The section should state when the adult previews criteria and releases successive writing prompts while honoring the instruction at `u04-1.md:24` to wait between separate turns. The mathematical conference capacity is sound. The management of those additional directions remains unproved.

4. **Day 113 needs the returned assessment pictures in its material record.** `d113.md:33–35` requires two observations and the same cart's two pushes. The cart, bench and listening pictures in `materials.csv:211–214` end on days 111 or 112. Identify the returned pictures explicitly in the day 113 supply list, dependencies and corresponding material rows.

5. **Mixed-grade placement is absent from the teacher pages.** The course frame at lines 122–123 and `docs/courses/eld/STANDARD.md:72–73` require stating that a mixed-grade group follows its youngest grade's frame. The unit and section plans specify kindergarten content. Carry that instruction into the shared teacher-facing directions.

## Late leans

**`k-sc-explain` → `science:sk-sun-warms` — (d) stands as written.** This is the only applicable overlap identified by the calendar pack. The unit stays with pushes and pulls through day 99. Day 100 supplies the exposure vocabulary and an attributed morning concrete comparison if science meets later. The slide model remains separate, and no child needs to conduct a live test.

## What I checked

- Read all 25 day files in order, including teacher, home and student sections.
- Read the section and unit plans, the course defaults, the relevant frame provisions and the textual content and teacher notes of all 49 non-day pieces.
- Compared all 25 day schedules, material lists, dependencies and exit IDs against the section blocks and CSV rows. All named dependency paths exist. Every class schedule totals 30 minutes.
- Checked all 48 assessment and exit rows, 54 associated wrong-answer rows, the error register, materials and handbacks. Checked the incoming day 85 and 88 obligations and the day 114 opening.
- Traced the progression from job purpose to recount, cause, distance versus speed, goal-based comparison, shade, revision and independent explanation. The cart, bench and chair assessment cases are reserved from instructional practice.
- Checked the paper-only safety controls, private passes, adult translation, language access, invented records and family note. I found no requirement for personal disclosure or use of a child as the example of a mistake.
- Verified the morning concrete comparison against [Dzyuban and colleagues, Table 3a, page 6](https://link.springer.com/content/pdf/10.1007/s00484-021-02074-4.pdf#page=6). The recorded means were 38.3 °C in sun and 32.9 °C in shade. The original linked repository copy presented a browser challenge. The publisher's copy supplied the verification.
- Checked the Spanish correspondences for [porque](https://dictionary.cambridge.org/dictionary/spanish-english/porque) and [rápido](https://dictionary.cambridge.org/dictionary/spanish-english/rapido), and the distinction between language difference and disorder against [multilingual assessment guidance](https://www.asha.org/practice-portal/professional-issues/multilingual-service-delivery/).

**Gates.** `frame.py check` passed with zero failures. `school_year.py pack` completed. The full course gate writes output and was excluded by the read-only restriction. The standalone plan check lacked the Markdown dependency. An in-memory run of the non-rendering checks found three unrelated unit 3 plan failures, no section 4.1 day or piece failures, and two advisory response-group notes on days 111 and 112. The groups are present on day 113.

**Not checked.** Artwork, actual printed pagination, physical classroom timing, classroom outcomes, a formal Spanish-language review and an independent blind key read. The error explanations A through P remain hypotheses from memory, as the plans identify them. Timing judgments above come from the written allocations, not a taught trial. No files were changed.

<!-- read-hashes {"day:english-language-development-grades-k-to-2:100": {"courses/english-language-development-grades-k-to-2/u04-1/d100.md": "6af217f7d5694793"}, "day:english-language-development-grades-k-to-2:101": {"courses/english-language-development-grades-k-to-2/u04-1/d101.md": "abbe07286a783dff"}, "day:english-language-development-grades-k-to-2:102": {"courses/english-language-development-grades-k-to-2/u04-1/d102.md": "924d28474e49d6f2"}, "day:english-language-development-grades-k-to-2:103": {"courses/english-language-development-grades-k-to-2/u04-1/d103.md": "38714fbd5594f578"}, "day:english-language-development-grades-k-to-2:104": {"courses/english-language-development-grades-k-to-2/u04-1/d104.md": "4a44bfc98eab1ee2"}, "day:english-language-development-grades-k-to-2:105": {"courses/english-language-development-grades-k-to-2/u04-1/d105.md": "e7f31f0030c4e454"}, "day:english-language-development-grades-k-to-2:106": {"courses/english-language-development-grades-k-to-2/u04-1/d106.md": "0205e288812affda"}, "day:english-language-development-grades-k-to-2:107": {"courses/english-language-development-grades-k-to-2/u04-1/d107.md": "911d8303b06437bc"}, "day:english-language-development-grades-k-to-2:108": {"courses/english-language-development-grades-k-to-2/u04-1/d108.md": "5d656d0b16ef738b"}, "day:english-language-development-grades-k-to-2:109": {"courses/english-language-development-grades-k-to-2/u04-1/d109.md": "e8daf572fb9cc1cc"}, "day:english-language-development-grades-k-to-2:110": {"courses/english-language-development-grades-k-to-2/u04-1/d110.md": "16ef310f77498cc7"}, "day:english-language-development-grades-k-to-2:111": {"courses/english-language-development-grades-k-to-2/u04-1/d111.md": "dc01884342fefd8c"}, "day:english-language-development-grades-k-to-2:112": {"courses/english-language-development-grades-k-to-2/u04-1/d112.md": "3a131b0a15cfbdcd"}, "day:english-language-development-grades-k-to-2:113": {"courses/english-language-development-grades-k-to-2/u04-1/d113.md": "53f5b8a7e9a65912"}, "day:english-language-development-grades-k-to-2:89": {"courses/english-language-development-grades-k-to-2/u04-1/d089.md": "a6cff4e86acafdbb"}, "day:english-language-development-grades-k-to-2:90": {"courses/english-language-development-grades-k-to-2/u04-1/d090.md": "a562b9b93f364a25"}, "day:english-language-development-grades-k-to-2:91": {"courses/english-language-development-grades-k-to-2/u04-1/d091.md": "f6b82da584999db9"}, "day:english-language-development-grades-k-to-2:92": {"courses/english-language-development-grades-k-to-2/u04-1/d092.md": "e24cd5827bd5e924"}, "day:english-language-development-grades-k-to-2:93": {"courses/english-language-development-grades-k-to-2/u04-1/d093.md": "12875e3d278f93b1"}, "day:english-language-development-grades-k-to-2:94": {"courses/english-language-development-grades-k-to-2/u04-1/d094.md": "a04a5e46579fd624"}, "day:english-language-development-grades-k-to-2:95": {"courses/english-language-development-grades-k-to-2/u04-1/d095.md": "6eb15ebe54348a79"}, "day:english-language-development-grades-k-to-2:96": {"courses/english-language-development-grades-k-to-2/u04-1/d096.md": "d4282efd490d640a"}, "day:english-language-development-grades-k-to-2:97": {"courses/english-language-development-grades-k-to-2/u04-1/d097.md": "796e4da5fed6c29d"}, "day:english-language-development-grades-k-to-2:98": {"courses/english-language-development-grades-k-to-2/u04-1/d098.md": "92c217bcb71fe067"}, "day:english-language-development-grades-k-to-2:99": {"courses/english-language-development-grades-k-to-2/u04-1/d099.md": "2affba7f45fe4a5f"}} -->
