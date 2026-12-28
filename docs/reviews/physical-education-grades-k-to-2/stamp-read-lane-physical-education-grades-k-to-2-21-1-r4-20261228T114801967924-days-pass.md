STATUS: PASS
Line: days physical-education-grades-k-to-2 219-225

I read all seven day files in order, including their headers, student pages, home versions, short paths, supports and Tomorrow entries. I compared the live prompts and scoring requirements with the section, unit, ledger and accompanying pieces. I found no additional independent FIRM in the day files. Day 224 carries the assessment timing conflict already counted in the section report. The days pass their separate read subject to that parent correction.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, handoff, safety, ladder, mechanical, lost, other) | what is wrong | the exact fix |
|---|---|---|---|---|
| d219.md:46,66 | SOFT | handoff | The opening gives the prior unit's missed tactics appropriate priority. The baseline direction says to start with stop or tactic retries, which could suggest repeating the earlier tactic during the unscored dance watch. The preceding return already supplies its retries. | Say to watch the dancers who needed the earlier retries first and record only their first framed dance in the baseline grid. |
| d220.md:68-78,100 | SOFT | timing | The 27-minute path drops the mirrors that contribute two active minutes to the section's 15-minute calculation. Its explicitly counted remainder is 13 minutes against 13 minutes 30 seconds for half of 27. | Name 30 seconds of brisk stepping during the remaining partner work or between exit repetitions, as in the section report. Count this once in the section totals. |
| d221.md:18,21,38 | SOFT | other | The returned trail slip is correctly named in print, dependencies and `materials.csv`, but missing from the day’s supplies summary. The teacher can still prepare the return from the print line. | Append `trail slip` to `days.csv` day 221 `supplies` and the matching day header. |
| d222.md:48-56 | SOFT | content | The first solo minute uses three fresh actions for yesterday's retry. Immediately afterward, “the same three actions” could be read as those fresh actions instead of today's fixed sweep, bend and side step. The section plan resolves the ambiguity. | Say “Face another direction. Choose both holds around the sweep, bend and side step on my call.” |
| d223.md:56-66,108 | SOFT | handoff | The teacher records orders for the next day's assessment, but the choice direction could more clearly protect the requirement that all three moves be different. A repeated action in the recorded order makes tomorrow's same-moves comparison difficult. | Ask for three different familiar actions, including one active scarf move second or last. During the existing order watch, flag an incomplete or repeated set separately and leave an unavailable comparison pending on 224. Do not supply a replacement order. |
| d224.md:37-45,59-69 | SOFT | content | The entire class hears both movement prompts before the rotation. A child in the final group may wait roughly 15 minutes before performing. The neutral reminders are permitted but unspecified, increasing the chance that remembering the task directions interferes with demonstrating the skill. | At the station, repeat the applicable printed prompt verbatim when needed, within the positioning or independent preparation interval. Keep the examples, cue list, answers and order record private. |
| d225.md:67-77,107 | SOFT | handoff | The six individual moving-sentence retries and the remaining visual watches are distinguished properly. The teacher could more clearly separate a visible repair from a still-unheard description when completing the record. | Enter the visible cue in Watched and retain the outstanding message in Heard/Next try with its follow-up date. Keep the day 226 sign separate from the supervised hearing. |

**Counts: 0 additional FIRM, 6 distinct day-level SOFT.** The day 220 timing observation is carried from the section report and counted there only.

| Day | FIRM | SOFT |
|---|---:|---:|
| 219 | 0 | 1 |
| 220 | 0 | 0 |
| 221 | 0 | 1 |
| 222 | 0 | 1 |
| 223 | 0 | 1 |
| 224 | 0 | 1 |
| 225 | 0 | 1 |
| **Total** | **0** | **6** |

**Data fixes for the lead:** `days.csv`, day 221, change `supplies` to `dance spots, dance roster, dance cues, line figure, dance reminder, dance scarves, trail slip`. Make the matching change to `d221.md:18`. No scored answer or error-letter change requested.

**For the layer above:** Resolve the day 224 minimum-turn conflict and complete the unit error register as specified in the section report. The day files should retain the unit's assessment demands.

**Checked / not checked:**

- `dayshape.py shape` identified the movement engine with a five-minute independent or partner floor for teaching days. The respond shape reports six minutes. The verbose day report named only days 73, 75 and 76 in another section. There were no departures for days 219-225. The verbose plan report had zero departures.
- The filtered full lesson check could not finish because the sandbox had no usable temporary directory. The fallback frame check passed. In-memory `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` found zero failures in these seven days and nine pieces. Notes concerned the separate respond day after 224 and the unwritten receiving day 226.
- The current Kit 21 teacher-prose ceiling is 24 words per minute. The measured teacher counts were 719, 720, 712, 718, 712, 684 and 717 respectively. Student frames were 21-25 words, with teacher-read pictures and spoken prompts. Home blocks were 133-167 words. No rendered pagination check was possible.
- Checked the prior handoff in `d218.md:107-111`, `handbacks.csv:346-362` and the unscored carry in `days.csv` days 226-227. Day 226 has no written receiving page yet. Its promised one-minute return remains for its writer.
- Verified the home support references against the [National Child Abuse Hotline contact page](https://childhelphotline.org/contact-us/) and [988 Lifeline](https://988lifeline.org/). Checked disclosure language, alternate movement and communication, private changing, equipment clearance, stop procedures, weather and the absence of compulsory personal disclosure.

**Engine and timing walk-through**

| Day | Retrieval, Show and teacher action | Independent work, exit and timing |
|---|---|---|
| 219 | Lines 36-52 retrieve the earlier tactic and changing pulse. Lines 54-62 check every freeze and repeat more slowly after extra steps. | Six-minute baseline. Last start at 29 × 9 + 5 × 10 = 311 seconds, finishing at 356 of 360. Opening totals 20 + 15 + 100 + 45 + 240 = 420 seconds. Exit scans six fives for 120 seconds. Tomorrow names the four exit needs. |
| 220 | Lines 36-44 return the previous cue and retrieve pathways. Lines 46-54 check every trace and retrace the bend. | First-minute retry plus 14 × 18 + 45 = 297 of the remaining 300 seconds. Guided work and sketch take 90 + 15 + 15 + 90 + 15 + 15 = 240 seconds. Exit takes 15 + 45 + 270 + 30 + 120 = 480 seconds. Single-lane exit takes 29 × 10 + 45 = 335 seconds plus 25 seconds for directions and clearance. |
| 221 | Lines 36-44 return the sketch and movement cues and retrieve turns. Lines 46-58 elicit the timing decision before demonstrating the insert, then check every entry. | One retry minute and five one-minute sets. The second trio has 48 seconds from entry. Five conduct visits take 5 × 40 + 40 = 240 seconds, leaving two minutes for another phrase and revisits. Single-lane visits take 5 × 68 + 20 = 360 seconds. |
| 222 | Lines 36-44 return the sung phrase and retrieve changing scarf waves. Lines 46-52 check every opening and lengthen the pause after drift. | One retry minute plus 4 × 75 = 300 seconds. Conduct watches fit their four minutes and the repeat watch takes 5 × 12 = 60 seconds. Exit takes 120 + 60 + 90 + 30 = 300 seconds. The card is withdrawn before the last practice. |
| 223 | Lines 36-46 give the private sign return and retrieve speed. Lines 48-52 match speed to action and repeat with greater contrast. | Five minutes of independent work including the retry. Five conduct-pair visits take 5 × 36 = 180 seconds, repeats take 60, and ten order visits take 10 × 15 + 30 = 180. Exit gives every child a first response and six individual hearings within eight minutes. |
| 224 | Check-day exception. Lines 35-51 establish safe routes and check clearance without supplying dance answers. | The proposed 18-minute rotation adds correctly at the parent plan's stated 30 seconds per child. The conflicting minimum-turn requirement is counted in the section report. Closure gives two minutes to slow, two minutes to return the previous cues and one minute for storage. |
| 225 | Lines 35-43 retrieve level, scan all six groups and regroup. Lines 45-59 allocate support, two check needs and the outstanding teaching cue separately. | The regular solo block takes 60 + 6 × 45 + 30 + 12 × 20 = 600 seconds. The short block takes 60 + 30 + 6 × 20 + 12 × 7 + 6 = 300 seconds. Exit takes 120 + 60 + 90 + 30 = 300 seconds, with all children responding. |

The teaching-day parts total 30 minutes individually. Dropping the named extra round leaves 27. The opener's shorter teaching and respond schedules total 20 minutes before their additions. The short first-choice rotations on 220 and 221 end at 9 × 7 + 10 + 45 = 118 seconds. The shorter hearings on 220 and 223 fit inside ongoing one-minute partner leads. The 24- and 25-minute assessment alternatives retain the assessment timing issue already reported.

**Exit and assessment evidence**

| Item | Where the skill was taught | Where I looked for an answer the child could copy |
|---|---|---|
| `s21-X219` | d219:56-70 models boundaries, linkage, pulse and the whole echo. | Teacher model, cue card, partner figure, student page and home echo. The required replacement middle at the unused facing point remains the child's choice. |
| `s21-X220` | d220:48-66 teaches level, curved travel, object movement and joined descriptions. | Spoken frames, movement pictures, downward-trail slip, partner mirrors and home practice. The practiced continuous sentence begins with travel. The island route and independently described scarf action remain fresh. |
| `s21-X221` | d221:50-68 teaches the gap between walking parts, insertion and return to the pulse. | Sung demonstration, source card, cue card, agreed inserts and home walk. The six-pulse passage and far-end start are reserved. No completed answer is printed. |
| `s21-X222` | d219:58-70 and d222:48-64 teach held boundaries, a linked scarf phrase and feedback. | Fixed called pattern, withdrawn cue card, partner corrections and home drawing. The new phrase and independently chosen entry remain unmodeled. |
| `s21-X223` | d220:48-62 supplies movement descriptions. d223:38-66 teaches quality changes and teaching the ordered pieces. | Partner echoes, speed demonstration, student page, private order record and home practice. The uninterrupted revision is the child's own. |
| `s21-E3` | d221:44,66-68 introduces encouragement in a different incident. d222:60-62 and d223:60-64 revisit spontaneous support. | Pretend catch, partner instructions and cards. The observed restart receives no scripted supportive answer. |
| `s21-E1` | d219:58-70 teaches the framed sequence. d221:54-68 and d222:48-64 develop links on the pulse. d223:56-66 establishes the child's own order. Earlier day 136 also practiced reversing a movement pattern. | Day 224 directions, student page, waiting work, withheld reminders and private roster. Neither the reordered sequence nor its holds are supplied. |
| `s21-E1r` | d219:58-66 and d222:48-64 establish the cues to recall. | Day 224 directions and the preceding skill turn. Recall follows the independent performance without a displayed cue list or rehearsed answer. |
| `s21-E2` | d220:48-78 teaches all three movement types and matching descriptions. d223:52-78 develops descriptions during action. | Spoken models, fixed scarf practice, sketch, home practice, assessment directions and hidden materials. The earlier fixed order warrants the section SOFT, but there is no supplied complete answer for the self-selected moving sentence. |
| `s21-X225` | d225:43-69 teaches the assigned repair, with separate returns for conduct, assessment needs and unfinished partner teaching. | Private reminders, repair demonstrations, prior order and earlier retry links. The closing dance and spot change. The key judges only the assigned cue and leaves unheard evidence pending. |

No key reviewed here requires rejecting a demonstrated correct alternative. The anticipated errors are identified as memory-based in the plans. I did not conduct a separate blind key read, observe children, establish actual classroom transition rates, inspect rendered images or complete the independent cultural sensitivity read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:219": {"courses/physical-education-grades-k-to-2/u21-1/d219.md": "437fe913d1e762e1"}, "day:physical-education-grades-k-to-2:220": {"courses/physical-education-grades-k-to-2/u21-1/d220.md": "6fc3ef0ff3c8a1ac"}, "day:physical-education-grades-k-to-2:221": {"courses/physical-education-grades-k-to-2/u21-1/d221.md": "ae0cd7b1bd7ec533"}, "day:physical-education-grades-k-to-2:222": {"courses/physical-education-grades-k-to-2/u21-1/d222.md": "c6611893fdb12a42"}, "day:physical-education-grades-k-to-2:223": {"courses/physical-education-grades-k-to-2/u21-1/d223.md": "ef6de7fcc144ab28"}, "day:physical-education-grades-k-to-2:224": {"courses/physical-education-grades-k-to-2/u21-1/d224.md": "faf1388bec94b296"}, "day:physical-education-grades-k-to-2:225": {"courses/physical-education-grades-k-to-2/u21-1/d225.md": "812c98060e5eddc1"}} -->
