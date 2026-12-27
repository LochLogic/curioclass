STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 86-88

I read d086.md, d087.md and d088.md in order, including their headers, teacher pages, home versions, student pages and referenced questions. All three days total 20 minutes and have an individual exit with a receiving repair. The principal day-level omissions are the planned listening question on day 86 and the children's spoken decision routine on day 87. The section-level engine, shared-card and calm-down faults above are counted only where they originate.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d086.md:45,53 | FIRM | lost | u09-2.md:102 assigns day 86 the question “What did Kit need the chair for?” The teacher voices Kit's reply and explains the switch, but never asks children to retrieve what they heard. None of the three day 86 practice rows asks it. LESSON-DAY.md:54–56 requires a row for every planned question. | Add a spoken practice row `s09-P86-4`. In the chair exchange at line 53, after the adult voices Kit and before the child proposes a switch, ask `[[s09-P86-4]]`. Listen for the song as the reason for the timing. Keep it inside each existing 45-second turn. |
| d087.md:49–55 | FIRM | lost | days.csv:88 expressly requires children to **say** “stop, think, choose” with two people's results. The page assigns pointing through the steps to coaches and tells the teacher to listen for results. It never directs the speaker to say the sequence. That loses a named part of the fluency goal. | Replace the first two sentences of line 55 with “Coaches point. Speakers say ‘stop, think, choose,’ predict a result for each figure, then give a fair end.” Keep each speaker's reply and prediction inside the existing 45 seconds. |
| d086.md:89–91 | SOFT | handoff | Tomorrow names the return but omits the sign that selects the group. LESSON-DAY.md:145–148 calls for the observed error and next action. Day 87 does supply the correct F repair, so the handoff survives. | Write “If one note was left behind (error F), return the drawings on day 87 and trace both turns with the chair token.” |
| d087.md:91–93 | SOFT | handoff | Tomorrow does not name the missing feeling or the planned repair. Day 88 correctly supplies both at lines 37–39. | Write “If Min's message lacked a feeling (error L), return it on day 88 and rebuild the song message starting with a feeling.” |
| d088.md:89–91 | SOFT | handoff | Tomorrow names the search strips without identifying the missing second result. Day 89 does receive G and has a repair, so there is no lost slot. | Write “If only one searcher got a result (error G), return the strips on day 89 and trace both desks as the screen moves.” |
| d088.md:39 | SOFT | other | “Good morning . Kit!” has a stray period before the name. The example is meant to demonstrate waiting through the final word, so the punctuation makes the intended pause unclear. | Write “Begin ‘Good morning,’ pause, then finish ‘Kit!’ Check that everyone waits through the name.” |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 86 | 1 | 1 |
| 87 | 1 | 1 |
| 88 | 0 | 2 |

**Data fixes for the lead**

- Add `items.csv` row `s09-P86-4`, `stretch=9`, `unit=9.2`, `day=86`, `check=practice`, `n=4`, `code=~CASEL.Relationship Skills.5`, `part=settle`, `judged=teacher`, `stem=What did Kit need the chair for?`, `answer=For this song.`, `path=spoken`, `steps=Accept a word or sign showing that Kit needs the chair for the song.`, `samples=Shown: For this song. | Not yet seen: For the whole session. (x)`, `skill=g1-rel-settle-disagreements`. Leave the other cells empty.
- Add `wrongs.csv` row `s09-P86-4` with `shown=For the whole session.`, `error=x`, `note=Listen again for when Kit finishes.` Leave `compute` and `value` empty.
- No exit, assessment or handback row needs changing.

**For the layer above:** The three section-level FIRMs are recorded in the section report. No further change to the unit plan, scope, frame or progression is needed.

**Checked / not checked**

- **Mechanical checks.** Both day-shape reports had no finding for these days. The full lesson check stopped on the sandbox's unavailable temporary directory. The scoped check with browser printing disabled reported zero failures and one informational note for day 88 about references to 86 and 9.3 in the once-weekly paragraph. The frame check passed. Printed sides and slip fit remain unverified.
- **Day 86 engine and time.** Lines 37–39 retrieve safe action, the pause and one result. Line 49 scans every point and retraces Kit's shade on a miss. Line 61 gives individual screen trials and the E85 group. Lines 65 and 91 deliver and return the drawing. The parts total 5 + 5 + 3 + 2 + 3 + 2 = 20 minutes. The chair and screen exchanges take 2 × 90 = 180 seconds. The swap takes 90 + 30 = 120 seconds. The exit has 100 seconds for reading and drawing plus 20 for collection.
- **Day 87 engine and time.** Line 39 retrieves the marker pause. Line 45 scans all hands and replays a missed speaker change. Line 63 gives private banner planning and the E86 group. Lines 67 and 93 secure and return the messages. The parts total 5 + 1 + 6 + 2 + 3 + 3 = 20 minutes. Three rounds take 3 × (15 + 90 + 15) = 360 seconds. The replay takes 90 + 30 = 120 seconds.
- **Day 88 engine and time.** Line 39 retrieves listening through the last word. Line 45 checks all desk cards and retraces both positions on a miss. Lines 49–53 withdraw cues before both artists try and restore them for feedback. Line 61 gives private order trials and the E87 group. Lines 65 and 91 secure and return both predictions. The parts total 5 + 2 + 5 + 2 + 3 + 3 = 20 minutes. The artists take 60 + 90 + 90 + 60 = 300 seconds. The replay takes 90 + 30 = 120 seconds.
- **One adult and shorter paths.** Fifteen simultaneous pairs make an exchange 2 × 45 = 90 seconds. On days 87 and 88 the individual arrangement, simultaneous show, partner dictation and collection take 15 + 60 + 90 + 15 = 180 seconds. The teacher retains each child's fixed record instead of hearing 30 sequential answers. Private clarification is allocated at arrival at 45 seconds per unclear record while others draw. Marking takes 30 × 20 = 600 seconds. The three-minute independent periods provide two unaided minutes after coaching for the selected group and three for peers. Dropping each extra partner part leaves 18 minutes. The combined 86/87 session totals 5 + 3 + 6 + 3 + 3 = 20 minutes. Each home version totals 15 minutes.
- **X86, fair ending.** Day 42:37 teaches making room for both. Day 86:43–53 models a workable switch and tracks how a change affects two people. I checked the mail scene at 65, View 86, the chair and screen pictures, the earlier story and loose signs, the student page, and key2.md:11. The empty envelope and single stamp establish the constraint. They do not show a completed delivery. The key accepts workable alternatives.
- **X87, I-statement.** Day 86:43–45 teaches the feeling, neutral event and need. Day 87:49–55 rehearses them on three disagreements. I checked the teacher's replies, wishes.md, talk.md, the loose signs and blanks, View 87, the student page and key2.md:13. No complete response to Min's line-up problem is supplied. The key accepts equivalent messages without demanding an ending.
- **X88, two effects.** Day 86:47–53 teaches following the other person's result. Day 88:43–53 and 61 require comparing the two artists' outcomes. I checked both rehearsals, artists.md, the desk and song views, the folder, loose signs, View 88, the student page and key2.md:15. The moon and ship pictures identify the searches without supplying the results. Either order is accepted.
- **Practice and handoffs.** Checked all nine existing practice rows against their prompts and earlier instruction, including d012.md:36–48, d042.md:37, d053.md:35–47 and d065.md:39–49. Confirmed E85 → 86, E86 → 87, E87 → 88 and E88 → 89 against handbacks.csv:85–88 and the receiving pages. Confirmed the once-weekly E83 and E87 returns against sections 9.1 and 9.3.
- **Access, materials and safety.** Checked the individual folders, removable tabs, loose figures, screen pieces, paper glue-stick representation, private record, disclosure directions and adult-only pressure roles. The student page counts are 26, 24 and 25 words. The headers direct the adult to read or sign all material, with no required independent reading of the additional pieces. No personal disclosure is required.
- **Limits.** This was a document and source-code read. I did not observe classroom use, render the pictures, conduct a separate blind key read or change any file. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:86": {"courses/social-and-emotional-learning-grades-k-to-2/u09-2/d086.md": "dc30a4ef14991b0c"}, "day:social-and-emotional-learning-grades-k-to-2:87": {"courses/social-and-emotional-learning-grades-k-to-2/u09-2/d087.md": "2ab58559a0c08a3c"}, "day:social-and-emotional-learning-grades-k-to-2:88": {"courses/social-and-emotional-learning-grades-k-to-2/u09-2/d088.md": "24f12312531f340f"}} -->
