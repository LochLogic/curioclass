STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 12-15

I read d012.md through d015.md in order, including the home routes, shorter schedules, student prompts and evidence cards. Each day uses the sources engine and provides visible retrieval, an individual mark with a teacher response, independent source work and a collected exit. The four exits have teaching support and fresh applications. One shared FIRM affects the no-printer route on days 13-15. The section-level faults above are counted only where they originate.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d013.md:7-8,74; d014.md:7,75; d015.md:7,71 | FIRM | one-adult | The no-printer routes require the teacher to handwrite individual credited source sheets for thirty students in advance. Kit 21 voice.txt:6 explicitly includes copying for the whole class in preparation. The minimum source and credit counts are 126 × 30 = 3,780 words on day 13, 86 × 30 = 2,580 on day 14 and 78 × 30 = 2,340 on day 15. Even allowing an unusually fast 60 handwritten words per minute gives 63, 43 and 39 minutes, against 10, 9 and 9 declared preparation minutes. This excludes exits and other setup. Reusability does not supply the first set. | Replace thirty handwritten copies with one prepared board master per day, using the section's board route. Read the credited sources aloud and have students enter the necessary short excerpts and chart labels in notebooks during explicitly allocated instruction minutes. Preserve the personal mark and scan before pairs, both passages for the day 13 comparison, individual charts, and separately revealed exits. Give the 45-minute route its own workable transcription allocation. |
| d012.md:37 | SOFT | content | The attribution model ends in “Buddhist traditions teach .” The missing proposition leaves a teacher to invent the example that s02.md:43 asks the teacher to contrast. | Supply a complete attributed statement about a previously taught belief alongside its unqualified version. Keep the Buddhist content reserved for day 16 if using an already familiar grade 6 example instead. |
| d012.md:51,65,133; items.csv:126 | SOFT | content | P12-4 asks which band uses inherited evidence. Students already mark that answer during Together. The teacher also asks for ordering and justification of an uncertain endpoint, but the student-facing question gives no indication of that second task. The teacher directions preserve the intended practice. | Add a student-facing instruction beside P12-4 to check the bands' order and justify one dotted endpoint using the available evidence. Retain the inherited-evidence check. |
| d013.md:58-64 | SOFT | timing | The comparison procedure assumes fifteen ready drafts after five writing minutes. Fifteen checks at twenty seconds consume all five remaining writing minutes, followed by another fifteen checks in five minutes. A late first batch leaves no recovery margin. | Have every writer mark the two attributions and comparison as each is written. Start scanning those three locations as soon as they are available. Keep the existing private revision opportunity and require the completed record before filing. |
| d014.md:57-61 | SOFT | content | The students outside the repair group mark duration, variation and a missing local date in two short readings. Those marks may finish well before the five minutes expire. A defined follow-up would make the independent work more durable. | Ask early finishers to write one sentence explaining why a regional variation claim cannot establish a particular community's starting date, using both source labels. |

**Counts: 1 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 12 | 0 | 2 |
| 13 | 1 | 1 |
| 14 | 0 | 1 |
| 15 | 0 | 0 |

The shared preparation finding is counted once on day 13 and also requires correction on days 14 and 15.

**Data fixes for the lead:** none. The existing exit items, keys, error letters, days.csv goals and handback rows can stand.

**For the layer above:** The day 14 paired classification, day 15 short retrieval allocation and day 13 grade 6 source substitution are reported and counted in the section report.

**Checked / not checked:**

- `dayshape.py shape` specifies the sources engine, a 13-minute individual-work floor and Show in Together. Both requested reports returned zero mismatches. The normal lesson check encountered the temporary-directory restriction. Its nonprinting rerun and the targeted `lesson_course.py` check found zero failures for these four days. The four notes about 21 refer to the kit version. `frame.py check` and `kit21.py check` returned zero failures.
- Kit 21's explicit teacher-length rule supersedes the older 750-word default. The four teacher counts were 987, 1,102, 1,032 and 979, within the 1,200-word ceiling. Home blocks were 35, 36, 35 and 35 minutes, respectively, within the home word limit.
- Used `lesson.words()` to count student frames, all question stems including exits, source sheets and evidence cards. The current-day totals before read-aloud deductions were 378, 349, 252 and 246 words. Checked retained work and the longest day 11 panel as well. With the specified source and evidence readings aloud, no required independent reading path exceeded 400 words.
- The mountain inset's south arrow points right, so the keyed north direction is left. No unsafe movement, sharp-tool activity, caste assignment, religious performance or required personal disclosure was found. The family note's Spanish characters are intact in UTF-8.

**Engine and timing checks**

| Day | Full minutes | Short repair minutes | Retrieval, Show and independent work |
|---|---|---|---|
| 12 | 8 + 11 + 8 + 13 + 5 + 5 = 50 | 8 + 9 + 5 + 18 + 5 = 45 | Lines 29-33 retrieve attribution and direction. Lines 47-53 require an inherited-evidence mark, scan and correction before pairs. Lines 57-65 give five minutes for the prior reflection, eight for the comparison and five silent checking minutes on repair paths. |
| 13 | 6 + 11 + 7 + 15 + 5 + 6 = 50 | 6 + 8 + 5 + 20 + 6 = 45 | Line 32 retrieves both texts and the evidence distinction before revealing the sheet. Lines 44-50 check every action arrow. Lines 54-64 give five repair or annotation minutes, ten independent comparison minutes and five checking minutes. |
| 14 | 6 + 12 + 8 + 14 + 5 + 5 = 50 | 6 + 10 + 5 + 19 + 5 = 45 | Line 31 retrieves farming effects. Lines 45-51 check each marriage passage and correct errors. Lines 57-65 give five repair or annotation minutes, nine independent chart minutes and five silent checking minutes when needed. |
| 15 | 6 + 10 + 10 + 14 + 5 + 5 = 50 | 6 + 8 + 7 + 19 + 5 = 45 | Line 31 retrieves land change and membership. Lines 43-49 check campaign identification before pairs. Lines 53-61 protect five repair minutes, nine chart minutes and five silent checking minutes. The separate retrieval timing conflict is counted above. |

- Fifteen simultaneous seated pairs at one minute each way consume two minutes. Ordinary partner checks add three written minutes. The five-minute exits allocate four minutes including distribution and reading, then one minute for collection. Day 13 allows five plus one. Marking costs 30 × 20 seconds = 10 minutes on days 12, 14 and 15, and 30 × 30 seconds = 15 minutes on day 13, with the longer marking reason stated.
- Checked day 11's retained transfer and day 12's repair, the day 12-15 ticket and practice returns against handbacks.csv:19-26, and the receiving day 16 at d016.md:25-31,55-57. The latter explicitly receives error C and the law and organizing rows. Day 17 retrieves the timeline. Later scheduled uses were checked against the plans where the day pages were unavailable.

**Individual exit and answer-exposure checks**

| Item | Where each demand was taught | Where the answer was sought and result |
|---|---|---|
| s02-X12 | d012.md:37-43 teaches attributed development, chronology, ancestry and the language hypothesis. Lines 47-61 compare the kinds of evidence. | Checked the title, teacher model, sources-12.md:15-31, timeline labels, practice rows P12-1 through P12-6 and evidence-12.md:11-15. The slip supplies the combined clues. Students must explain plausible language spread and the limit on a single founding account. No complete answer to that combination is supplied. |
| s02-X13 | d012.md:39 and d013.md:36-40 teach the sacred texts, divine diversity, dharma, karma, rebirth and liberation. Lines 44-64 teach attribution and limits. | Checked sources-13.md:11-33, the spoken arrow model, both comparison strips, P13-1 through P13-5 and evidence-13.md:11-15. The definitions and invented account provide substantial support. Students still have to connect the named principles and qualify the account's reach. This is a fresh daily application. |
| s02-X14 | d014.md:37-41 teaches the two classifications, inherited membership, marriage and uneven development. Lines 45-61 return to the mechanism and its evidence. | Checked sources-14.md:11-28, the chart, spoken contrasts, P14-1 through P14-5 and evidence-14.md:11-13. The puzzle supplies its membership and marriage clues. Students infer the two levels and explain persistence. The exact nested case is withheld. |
| s02-X15 | d014.md:53 introduces exclusion and resistance. d015.md:35-49 teaches the law, its date and limits, and organized action. Lines 53-61 require a sourced continuity-and-change judgment. | Checked sources-14.md:19-28, sources-15.md:10-27, the teacher model, P15-1 through P15-5 and evidence-15.md:11-15. The local well dispute is fresh. Students must connect the legal protection to continuing denial and the organizers' challenge. The supplied case does not state that explanation. |

- No exit key was found to reject a supported right answer. The daily source definitions and models were treated under the new-example rule in AGENTS.md:110-115.
- Outside factual checks and the inaccessible source are documented in the section report. No additional historical judgment rests on memory. Printed fit, classroom execution and actual writing speed were not measured. The preparation calculation uses a deliberately generous hypothetical handwriting rate.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:12": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d012.md": "157c1944c8a73852"}, "day:world-geography-and-ancient-civilizations-ii:13": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d013.md": "b804b4c62433d857"}, "day:world-geography-and-ancient-civilizations-ii:14": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d014.md": "6710590d05ca1dc3"}, "day:world-geography-and-ancient-civilizations-ii:15": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d015.md": "b55f31ef5e5435d3"}} -->
