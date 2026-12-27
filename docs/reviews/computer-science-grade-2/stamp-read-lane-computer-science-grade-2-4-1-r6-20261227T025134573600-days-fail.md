STATUS: FAIL
Line: days computer-science-grade-2 21-25

I read days 21–25 in order, the complete section and unit plans, all 24 supporting pieces, the relevant course rules and ledger rows, and the incoming day 20 handoff. The five days follow their planned engines, and the exit questions and observation use fresh cases. One FIRM remains on day 25. The first observation group needs enough independent work during the second group's drawing time. The recommendation is to repair that block before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d025.md:53–61,86 | FIRM | one-adult | `DEFAULTS.md:6` requires eight minutes of actual independent work. `lessons.txt:7,13` excludes cleanup and partner listening and requires work lasting through the teacher's private turns. The first fifteen have five minutes of individual trials, including two minutes already spent checking all five predictions and sketching the misses. Their next 225 seconds consist solely of checking those completed sketches against the same poses. Even repeating the entire preceding 120-second check leaves 105 seconds unprovided for, giving 5 + 2 = 7 minutes of substantive solo work. The remaining 120 seconds packing, 45 listening and 30 filing cannot count. The teacher may be occupied for 5 × 60 = 300 seconds. Both schedules retain this allocation. | Keep the 12-minute block. Within the first five minutes explicitly include P25-9 in the final two minutes. During the next 225 seconds have the first fifteen independently retrace each of the five predictions on the back of their existing sheet, drawing a line from each picture to the training side that supplied its guess, then circle the two missing-pose cases. Allow 30 seconds per trace and 75 seconds to compare and explain the two misses. Keep the private clarification turns within the existing five turns, allowing a child called away to finish tracing during the envelope-packing interval. Keep the observation, exit and four-minute cleanup intact. |
| d021.md:49 | SOFT | content | P21-3 asks where the leaf went on the graph immediately before the teacher draws its first picture. The intended destination is clear from the key, but the question sounds retrospective when the graph may still be blank. | Draw the first wavy leaf, ask P21-3, then trace it into the table. |
| d022.md:65–67 | SOFT | other | The pair invents and refines a spoken question, then is told to file its question separately. Neither partner has been directed to make a record to file. | Have the navigator sketch the proposed record on the back of the game tally during the first exchange. File that tally with the pair's practice work. |
| d023.md:49–55,67,92 | SOFT | content | The teacher supplies the causal explanation of the unfair result. The children's explicit prompts elicit the two winners and which vote is visible. The navigator's explanation and X23 provide a route to the intended reasoning, but the short schedule leaves the connection between missing votes and the changed winner less explicit. | During the two invitation signals, have everyone point to the four omitted seats and trace their votes to the changed winner. Ask partners to include that link when explaining the result. Retain it in the short Together block. |
| d024.md:55, items.csv:193 | SOFT | mechanical | P24-7 retrieves the missing invitations from day 23 but carries `g2-ai-training-data`. The question and its key correctly concern the four uninvited seats. The skill metadata disagrees with the work and with X23. | Change P24-7's `skill` to `g2-data-questions`. Keep the question, answer, error D and five-minute repair unchanged. |
| d025.md:55, items.csv:202 | SOFT | key | The P25-9 sample starts “It learned from flying birds only.” The strip also contains two leaves. The next sentence supplies that context, so the intended reasoning is recoverable, but the opening sentence is imprecise. | Begin the answer and sample with “Every bird it learned from was flying.” Keep the explanation of the narrow leaves and the missing pose. |

**Counts:** 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 21 | 0 | 1 |
| 22 | 0 | 1 |
| 23 | 0 | 1 |
| 24 | 0 | 1 |
| 25 | 1 | 1 |

**Data fixes for the lead**

- `items.csv`, `s04-P24-7`, change `skill` from `g2-ai-training-data` to `g2-data-questions`.
- `items.csv`, `s04-P25-9`, replace the opening sentence of `answer` and `samples` with “Every bird it learned from was flying.” Preserve the remaining sentences and look-fors.
- The day 25 repair can use P25-5, P25-6 and P25-9 with the existing guess sheet and paper kit. No change to `days.csv`, assessment evidence or handback minutes is needed.

**For the layer above**

None. The section plan's day 25 allocation permits independent tracing while the teacher hears the scheduled private responses. The day can fulfill that allocation without changing the unit's observation requirements.

**Checked / not checked**

- Both verbose `dayshape.py` reports completed. The only findings named days 8 and 9 in section 2.1. No finding named section 4.1 or days 21–25.
- The filtered `lesson.py check` stopped because the sandbox had no writable temporary directory for printing. The scoped `lesson_course.py computer-science-grade-2 21 25` check with printing disabled reported zero failures across all five days and their 24 pieces. Print dimensions and slip fit remain unverified.
- `frame.py check computer-science-grade-2` reported zero failures and one pending base-text marker.
- Kit 21's explicit teacher-prose ceiling applies under `voice.txt:1–4` and `lesson.py:602–606`. The measured counts of 716, 710, 718, 718 and 718 fit its 720-word ceiling. Student-page counts including referenced questions were 49, 40, 44, 48 and 45. Each print line directs the teacher to read every word and picture aloud. No additional compulsory independent reading exceeded the 150-word limit.
- All five Warm-ups retrieve earlier work. Together uses fingers on day 21, boards on day 22 and cards on days 23–25. Each includes a teacher check and response to errors. The individual blocks name their incoming repair groups or cues. All five exits require an individual response before partner explanation.

| Day | Full schedule, minutes | Short schedule, minutes | Individual work and exit arithmetic |
|---|---|---|---|
| 21 | 3 + 5 + 3 + 8 + 4 + 7 = 30 | 3 + 4 + 3 + 8 + 7 = 25 | Solo 5 + 3. Exit 30 + 60 + 90 + 240 = 420 seconds. |
| 22 | 3 + 3 + 5 + 8 + 3 + 8 = 30 | 3 + 2 + 4 + 8 + 8 = 25 | Solo 5 + 3. Exit 30 + 90 + 30 + 90 + 240 = 480 seconds. |
| 23 | 3 + 4 + 4 + 10 + 3 + 6 = 30 | 3 + 2 + 4 + 10 + 6 = 25 | Scheduled fifteen have 5 + 3 solo minutes. Observation 45 + 180 + 75 = 300 seconds, with 3 × 60 private turns during drawing. Exit 30 + 90 + 240 = 360 seconds. |
| 24 | 3 + 3 + 5 + 10 + 3 + 6 = 30 | 3 + 2 + 4 + 10 + 6 = 25 | Solo 5 + 5. Together's first four scans and choice check take 4 × 20 + 40 = 120 seconds. Exit 60 + 60 + 240 = 360 seconds. |
| 25 | 3 + 3 + 5 + 12 + 7 = 30 | 3 + 3.5 + 12 + 6.5 = 25 | Observation 45 + 300 + 75 = 420 seconds, with 5 × 60 private turns during drawing. The scheduled fifteen have 5 + 5 solo minutes. The first fifteen have the FIRM above. Exit 45 + 45 + 90 + 240 = 420 seconds, reduced to 390 on the short path. |

- After-class marking fits the stated estimates. Days 21 and 24 use 30 × 10 seconds. Day 22 uses 30 × 20 seconds. Days 23 and 25 each use 30 × 10 plus 15 × 20 seconds. These are planning estimates, untested with a class.
- The day 20 return matches the day 21 opening. The day 21–24 returns match `handbacks.csv:52–56`. Days 26 and 27 are unwritten. Their transfer and repair obligations are present in `days.csv`, `handbacks.csv:57–59`, the unit plan and the sending pages. Receiving-page execution could not be checked.

**Exit and observation evidence**

| Item | Where taught | Where checked for an available answer | Result |
|---|---|---|---|
| X21 | d021.md:45–55, asking, observing or feeling, measuring and distinguishing a description from an amount | Student page, object and leaf cards, mat, opening cards, `span.md:11`, teacher talk and home instructions | The ribbon records are supplied. The methods must be inferred. No same-question answer supplied. |
| X22 | d022.md:45–55,65–67, refining an opinion and identifying a usable record | Student page, game slips and tally, `shelves.md:9–11`, exit directions and home instructions | The shelf picture and vague judgment are fresh. The child must supply the question. |
| X23 | d023.md:45–55,59,67, invitations and omitted votes | Seat diagram, slips, student page, `visits.md:11`, spoken sequence and home instructions | The sequence supplies the events. Linking departure to the missed opportunity is the requested picture-reading skill. |
| X24 | d024.md:43–51,57–61, rejecting a mixed split and following the separating question | `examples.md`, `paths.md`, `trials.md`, `perch.md`, student page and teacher directions | The unseen sitter has a beak. Both routes remain available. The correct route is not preselected. Practice remains unscored. |
| X25 | d024.md:43–51 and d025.md:43–55, learning a fixed question and tracing errors to the training examples | `mixed.md`, `poses.md`, `broad.md`, student page, teacher talk and home instructions | The supplied guess is the stimulus. The child must connect the new leaf's width to the three training birds. The worked rule is removed before the exit. |
| E1, day 23 | d022.md:45–55,65–73 and d023.md:37,59 | `marks.md`, `tabs.md`, earlier shelf and game work, d023.md:61–63 and the home version | Both bookmark versions permit a checkable comparison. Models and notes are covered. The scored evidence is individual. |
| E1, day 25 | d022.md:45–55,65–73 and d023.md:59 | `covers.md`, `jackets.md`, earlier question work, d025.md:57–61 and the home version | Both cover versions permit a checkable comparison. No fit question is modeled for this group. Earlier clarifications use the original private drawing and count within the five turns. |

- Checked the factual content of the SVGs against the questions and keys. The two leaf trays, six-seat vote, balanced training splits, uneven training strip and five test pictures support the intended results. The uneven strip predicts leaf, bird, leaf, bird, leaf, with two sitting-bird misses and no flying-bird misses. Visual polish was outside this read.
- Checked the public overviews for [Yes or no questions](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases/yes-or-no-questions) and [Making groups](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases/making-groups). They support the attributed grouping idea. The downloadable lesson packages require sign-in. Their contents and third-party rights remain unverified. Day 24 uses original artwork and credits the grouping idea once.
- Error H's provenance is explicitly marked **from memory** in `errors.csv:40`. The paper sorter's behavior can be checked directly from its printed rule and examples. No additional outside factual claim in this report rests on memory.
- Checked anonymous fictional choices, privacy, use of large paper tokens, adult preparation of cut materials, alternative responses and home paths. No safety or compelled-disclosure fault found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:computer-science-grade-2:21": {"courses/computer-science-grade-2/u04-1/d021.md": "9ad8634ef56d4e2a"}, "day:computer-science-grade-2:22": {"courses/computer-science-grade-2/u04-1/d022.md": "dea2f23ba2d439f4"}, "day:computer-science-grade-2:23": {"courses/computer-science-grade-2/u04-1/d023.md": "8812c7592d01b324"}, "day:computer-science-grade-2:24": {"courses/computer-science-grade-2/u04-1/d024.md": "bd7e9c382d9607f4"}, "day:computer-science-grade-2:25": {"courses/computer-science-grade-2/u04-1/d025.md": "30e7b71e95841793"}} -->
