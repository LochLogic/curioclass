STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 76-80

I read days 76 through 80 in order, including their headers, classroom and home directions, student pages, named pieces, item rows and incoming and outgoing handoffs. The ordinary day headings, minutes, goals and `Show:` methods match the section blocks. The teaching sequence gives children practice before the scored situations. The days still lose planned questions, leave an assessment response mode without a reliable record, and contradict the return ledger. Defects originating in the section plan are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d079.md:19,50-62` | FIRM | lost | The page accepts arranged loose symbols for scored responses, directs children to put all symbols away before item 7, then gathers loose pieces separately. The teacher scores the six responses after class. There is no instruction to attach, trace, copy or otherwise preserve the arrangement in each box. `materials.csv:330,344,347,358` supplies loose pictures, two sheets, covers and pencils but no fastener. A child using the offered route can hand in an empty box despite a correct response. This loses evidence required by `s08.md:59,70,110` and `u08-2.md:22`. | Require a permanent record before each box closes. Let children trace or copy their chosen symbols into the box, or direct a scribe to record them. For an accessible physical arrangement, list an attachment method and leave attached answers in their covered boxes. Remove only unused symbols before item 7. Count and collect the six recorded answers with the story. Keep the extra-time route for anyone needing it. |
| `d080.md:60-74`, `handbacks.csv:80` | FIRM | handoff | Day 80 and `key2.md:39-51` promise same-day private return. The ledger sends all seven retries to day 84's five-minute E83 return. `u09-1.md:77` already uses that opening for E83, with no day 80 work. The day also puts the return sentence in a different timed part from its item references. This breaks `lessons.txt:9` and the handback rules in `LESSON-DAY.md:157-159`. The mechanical NOTE is corroborated by the actual conflicting instructions. | Keep the same-day return. In the fresh-try part, immediately after the retry references, say “After class, check and return each paper slip privately today. Give performers their result privately today.” Retain the marking arithmetic and discard rule. Record the same-day handback under the part containing the item references, and remove the day 84 reservation. |
| `d076.md:43-57`, `d077.md:47-55` | FIRM | lost | Section field 7 at `u08-2.md:191` assigns two day 76 questions and one day 77 question. None appears in the corresponding lesson or the practice rows at `items.csv:359-363`. The day 76 book-and-plant choice and first-next retrieval are narrated as reviews, although `s08.md:41,43` and `days.csv:77` require children to retrieve them. `LESSON-DAY.md:54-56,130-132` requires planned questions to be present and backed by rows. The actions cover much of the skill but do not deliver these promised questions. | Put “Where will the paper fit?” into the day 76 desk demonstration and “How might this help another worker?” into its mock vote. Have children show first and next and supply a job choice before the teacher supplies the words. Put “What shows the drawing is going on?” into day 77's existing listener check. Replace the corresponding generic directions with the item references, without adding another exchange. Add the matching practice and wrong-answer rows. |
| `d077.md:20,63` | SOFT | one-adult | The simultaneous spoken exit has a workable preserved-message route. The direction to keep spoken or signed words when clarification is needed does not specify how to handle several unclear messages. The 90-second scan allows 90 ÷ 30 = 3 seconds per display. It cannot also accommodate a separate 45-second clarification from each of several children. The general private completion allowance prevents this from being a missing route. | During the scan flag unclear messages. Leave their arrangements in place and hear those children privately during the named completion window before day 78 feedback. Record the clarified words alongside the arrangement. |
| `d078.md:21,48-52` | SOFT | one-adult | The lesson says to whisper the kite invitation to the speaker but does not explain how the teacher cues all 15 speakers at once. The two-minute interval is already 2 × 45 + 30 = 120 seconds. A whole-group cue is feasible because each pair has a speaker picture and the answer remains open. | Have all first speakers uncover their kite picture together and listen to one quiet teacher reading while workers face their signs. Switch roles on the signal using the same scripted line. Include the cue in each worker's 45-second turn. |
| `d080.md:38-40` | SOFT | engine | The teacher checks a private point to a matching practice picture, but the day does not identify which pictures on the display correspond to the assigned steps. `mural.md` shows four scenes for seven errors. The teacher's redirect is present, so this is not a missing `Show:` move. | Name the four displayed group pictures and explain which feedback mark goes with each. Keep individual retry assignments separate from the group picture. |

Counts: 3 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 76 | 1 | 0 |
| 77 | 0 | 1 |
| 78 | 0 | 1 |
| 79 | 1 | 0 |
| 80 | 1 | 1 |

The missing planned questions spanning days 76 and 77 are counted once at day 76.

Data fixes for the lead:

- `handbacks.csv:80` change `to_day` from `84` to `80`, `where` from `Warm-up: E83 return` to `On your own: fresh try`, and `minutes` from `5` to `0` for the after-class return. Retain the seven item IDs and replace the prefill note with “Return paper retries privately the same day after marking. Give performance feedback privately. Keep retries separate from the original assessment.” Place the return sentence in that same timed part as required by `scripts/lesson.py:830-840`.
- Add the following teacher-judged spoken practice rows to `items.csv`, all in stretch 8, section 8.2. Add their paired `wrongs.csv` examples with the stated error letters. Keep existing IDs unchanged.

| New item | Day and practice number | Code, part, skill | Stem | Accept | Wrong |
|---|---|---|---|---|---|
| `s08-P76-4` | 76, 4 | SM5, prepare, `g1-sm-plan-and-tidy` | Where will the paper fit? | Points to or names a cleared space. | Puts paper on the clutter (F). |
| `s08-P76-5` | 76, 5 | SM7, use, `g1-sm-have-a-say` | How might this help another worker? | Shows another worker using the chosen picture. | Gives only a preference (G). |
| `s08-P76-6` | 76, 6 | SM5, the existing kindergarten preparation part, `k-sm-plan-and-tidy` | The puzzle is finished. Show first and next. | Gathers the pieces, then puts the box away. | Shelves the empty box and leaves the pieces out (x). |
| `s08-P76-7` | 76, 7 | SM7, the existing kindergarten choice part, `k-sm-have-a-say` | What could the puppet say to pick one job? | “I choose the book job,” or another clear choice. | Names both jobs without choosing (x). |
| `s08-P77-3` | 77, 3 | SM3, return, `g1-sm-stay-on-task` | What shows the drawing is going on? | Points to the next stroke after the comment. | Points only to the speaker (x). |

Use the full existing `~CASEL.Self-Management` codes, `check=practice`, `judged=teacher`, `path=spoken`, and the indicated look-fors and contrasting samples. The section report covers the separate map-strip and observation schedule corrections.

For the layer above:

- The section-level findings cover the day 76 opening, day 77 independent time, day 78 map-strip return, observation allocation and seven-way retry scheduling. Resolve those at their originating layer before closing these days.

Checked / not checked:

- **Engine and timing.** The standard totals are 76, 5 + 2 + 2 + 5 + 3 + 3 = 20. Day 77, 5 + 2 + 5 + 2 + 3 + 3 = 20. Day 78, 3 + 1 + 5 + 2 + 6 + 3 = 20. Day 79, 4 + 4 + 10 + 2 = 20. Day 80, 4 + 3 + 4 + 2 + 5 + 2 = 20. The home totals are 15, 15, 16, 20 and 15 minutes. The weekly instructions total 20 minutes for each of the three meetings covered here. The section report identifies the internal allocations that fail despite those totals.
- **Every-child evidence.** Day 76 retrieves the focus cue and checks pointing at lines 39 and 51. Day 77 retrieves the pause and checks raised preparation cards at lines 39 and 45. Day 78 retrieves waiting and checks the speaker switch at lines 38 and 44. Day 79 uses the Check exemption and an additional sight-line check at line 38. Day 80 retrieves stopping and checks the private sort at lines 36-40. The teacher has a response to a miss in each case. Days 76-78 name the prior-exit group. The individual performance and independent rehearsal exceptions are addressed in the section report.
- **One adult and marking.** Fifteen pairs can exchange simultaneously in 90 seconds. The observation method gives each group 5 + 45 + 10 = 60 seconds, two groups per set. The pictured assessment gives six responses × (15 + 75 + 10) seconds = 600 seconds. Marking is 30 × 20 seconds = 10 minutes on day 76, 30 × 15 seconds plus 30 seconds = 8 minutes on day 77, 10 + 2 = 12 minutes on day 78, 30 × 6 × 15 seconds plus five minutes = 50 minutes on day 79, and at most 30 × 20 seconds = 10 minutes on day 80. The longer marking days explain their totals.
- **Mechanical checks.** Both shape reports had no finding for these days or this section. The frame check returned zero failures. The full lesson check stopped at the sandbox's unavailable temporary directory. The scoped check without printing returned zero failures and advisory notes. Physical print fit remains unchecked.
- **Data and safety.** The five header material and safety lists match the day rows. The numbered assessment prompts match the flag reading sheet and the teacher-key look-fors match the corresponding data. I checked the concealed views, voting privacy, rehearsal roles, optional private responses, family-note handoff and record disposal. Days 81 and 82 are not written in this checkout, so their receipt and disposal of the retained column can be verified only against the scope and day rows.

**Item-by-item teaching and answer check**

The references below identify the teaching lines and the student-visible or spoken material checked for each answer. I found no same-question answer supplied to copy. The loose-symbol recording finding concerns preservation of evidence.

| Item | Where taught | Where I checked for the answer |
|---|---|---|
| X76 | `d076.md:45,49-57` | `desk.md:7-11`, the window mat and exit directions at 61-65. The teaching card is hidden. |
| X77 | `d076.md:43,57`, `d077.md:49-59` | `paint.md:7-11`, `bank.md:7-11`, day 77 lines 59-63 and student page. Mixed symbols leave the message to the child. |
| X78 | `d076.md:49-57`, `d077.md:43-51` | `map.md:7-11`, `sign.md:7-19`, day 78 lines 48-68. The map supplies are packed and the response strip is empty. |
| E1 | `d076.md:43,57`, `d077.md:49-55` | `invite.md:7-11` and `d078.md:48-50`. The invitation supplies the interruption only. |
| E2 | `d076.md:49-57`, `d077.md:43-51` | `sign.md:7-11` and `d078.md:42-48`. The checklist has two blank spaces. |
| E3 | `d076.md:53-57` | `shelf.md:7-11`, `sign.md:15` and `d078.md:52`. Both choices count. |
| E3b | `d076.md:53-57` | `sign.md:19` and `d078.md:52`. The comparison example follows the child's sketch. |
| E4 | `d073.md:39-43`, `d074.md:37-39,51`, `d075.md:39,43-49` | Both `watch78.md` and `watch79.md`, day 78 lines 60-64 and day 79 lines 42-44. The concealed pictures and single cue require performance. |
| E5 | `d073.md:45`, `d074.md:43-45,53` | `flag.md:7-11`, `read79.md:18`, `page.md:11`, day 79 lines 46-53. The face and event are the intended evidence. |
| E6 | `d073.md:53-57`, `d075.md:43-57`, `d076.md:37-39` | `flag.md:7-11`, `read79.md:22` and the second empty space. Lee's reaction is not shown. |
| E7 | `d073.md:43`, `d074.md:39,51` | `read79.md:26`, the flag panels and `d079.md:54-55`. Symbols are removed and the breath-picture view remains covered until this answer closes. |
| E8 | `d076.md:53-57`, `d078.md:52` | `corner.md:7-11`, `read79.md:30` and the fourth empty space. The child supplies the reason. |
| E9 | `d076.md:49-57`, `d077.md:43-51` | `crowd.md:7-11`, `read79.md:34`, `d079.md:56`. No ordered preparation is pictured. |
| E10 | `d076.md:43`, `d077.md:49-59` | `page.md:7-11`, `read79.md:38` and `d079.md:58`. The bubble is empty. |
| X80a | `d073.md:43`, `d080.md:36,50` | `bird.md:7-11`, day 80 lines 60-68. The signal requires an actual pause and tool. |
| X80b | `d073.md:43`, `d080.md:50` | `bird.md:7-11` and the separate choice prompt at day 80 line 62. |
| X80c | `d074.md:43-45`, `d080.md:50` | `pot.md:7-11` and day 80 line 63. The pictured clues require interpretation. |
| X80d | `d075.md:43-57`, `d080.md:50` | `seat.md:7-11` and day 80 line 64. The seat is shown without a decision or consequence. |
| X80e | `d077.md:49-59`, `d080.md:52` | `beads.md:7-11` and day 80 lines 60-68. The pattern is unfinished and no return is supplied. |
| X80f | `d076.md:49-57`, `d080.md:52` | `mat.md:7-11` and day 80 line 66. Preparation order was taught. The unfamiliar rubbing context is noted above. |
| X80g | `d076.md:53-57`, `d078.md:52`, `d080.md:52` | `new.md:7-11` and day 80 lines 60-72. The balloon is the stimulus. The requested use for a newcomer is left open. |

- No external source was required for these original cases. No finding rests on memory. I did not conduct a blind key read, judge rendered art, or test the lessons in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:76": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d076.md": "fc4acb1c2292c3bf"}, "day:social-and-emotional-learning-grades-k-to-2:77": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d077.md": "dbe38254a4c2ce2f"}, "day:social-and-emotional-learning-grades-k-to-2:78": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d078.md": "cab6453262f3b2a4"}, "day:social-and-emotional-learning-grades-k-to-2:79": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d079.md": "8644a4c4ac7b7128"}, "day:social-and-emotional-learning-grades-k-to-2:80": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d080.md": "3dac898ea84b2255"}} -->
