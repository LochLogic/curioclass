STATUS: FAIL
Line: days physical-education-grades-3-to-5 1-11

## Reader: clock (its own verdict: fail)

I read days 1–11 in order, including every teacher, student, home and shorter-period block. All full-day headings total 35 minutes, and the home schedules total 30–40 minutes. The day pages need two additional timing fixes. The section report counts the shared scheduling faults at their origin, so the day counts below exclude those duplicates.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d010.md:33,55,57–61,89 | FIRM | timing | The picture block gives four prompts two minutes each, including page turns. That is 4 × 120 = 480 seconds, the entire eight-minute block. The packets are face down out of reach before class. The teacher must first give them to 29 or 30 children and introduce both scenes. Even a 30-second parallel distribution and introduction makes 510 seconds. On the full dictation path the preceding eight minutes are already committed to 120 + 8 × 45 = 480 seconds. The short path retains the same picture block. | Put the closed packets at the numbered response spots before class, screened from view. Budget the last 30 seconds of the station block for moving to those spots and the neutral scene introduction. On the full dictation path include that transition in the dictated child's two-minute settling and return allowance, after the eight responses. Begin the four timed prompts with everyone ready. |
| d011.md:66–70,92 | FIRM | one-adult | The exit's individual feedback rotation leaves no named work for the other groups once copying is complete. Six groups × 25 seconds = 150 seconds. The last group has five other groups' turns, 5 × 25 = 125 seconds, before its own. The first group has the same 125 seconds after feedback before collective filing. Both exceed the brief's two-minute limit. The full and short versions use the same exit. | During the rotation have all children on separate spots repeatedly trace a new clear turn with a finger, indicate where to slow and privately rehearse their selected cue. After feedback, repeat from a different starting side. Keep the final 30 seconds for simultaneous filing. |
| d001.md:61–65 | SOFT | timing | Six 20-second waves plus 60 seconds for setting and clearing use all 180 seconds. The day adds a spoken scene and prompt for each wave. About 26 spoken words per wave leave little of its 20 seconds for the changing pace and separate exception ticks. | Give the shared scene and prompt once during the setup minute with groups facing apart. Use a brief neutral start signal for each wave. Put the family notes at the children's numbered departure spots. |
| d004.md:45,49–53,85 | SOFT | timing | The full station rotation allocates 3 × (6 × 50 + 60) = 1,080 seconds, exactly 18 minutes. Reading the signs and reviewing the circuit have no separate allowance. The short version expressly includes directions in its setup time. | Read the three signs during the preceding station demonstration, or explicitly include the initial directions in the first station's setup and switching allowance. |
| d006.md:46–58,90 | SOFT | timing | Eight two-minute tag rounds fill all 960 seconds of the full game block. The safety briefing, reset demonstration and the initial placement of pairs must therefore come out of a round. The following halt block also uses all 6 × 20 = 120 seconds. The short version explicitly provides briefing time. | Name the briefing and reset practice inside the first full-length round and cover the pictures during the final role change. After addressing the section's Entry timing finding, replace the eight nominal two-minute rounds with the actual remaining play intervals. |
| d008.md:63–67 | SOFT | timing | The exit has 60 + 6 × (5 × 10 + 10) = 420 seconds. The instruction to reveal and name the layout at each turn competes with a ten-second individual approach, observation and two-cue tally. A concise reveal could fit, especially with the stated deferral for longer watches. | Give the neutral layout description in the introduction minute. Reveal the next start during the preceding clearance and use only the short item prompt at the individual turn. |
| d009.md:47–53,83 | SOFT | timing | The day adds the first caller assignment to the adult's observation work. The short path gives 15 seconds for the unaided turn and name, 12 for all needed prompts and replay, and five for tally. This is attainable with a very short approach and abbreviated marks, but the first caller and multiple-miss combinations leave little room for recovery. | Specify the first caller's position and a preordered tick sequence. Use a previously assessed mover as caller from the second visit onward where the layout permits. Keep the existing supervised replacement provision for genuinely interrupted evidence. |

Counts: 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 1 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 1 |
| 5 | 0 | 0 |
| 6 | 0 | 1 |
| 7 | 0 | 0 |
| 8 | 0 | 1 |
| 9 | 0 | 1 |
| 10 | 1 | 0 |
| 11 | 1 | 0 |
| **Total** | **2** | **5** |

**Data fixes for the lead:** none for the additional day findings. The proposed packet placement and exit practice use materials already available. The shared section findings carry their own data changes.

**For the layer above:** The section timing findings affect days 5, 6, 7, 8 and 11. Resolve them in the section plan and corresponding day pages together. The day 10 unit allocation can remain unchanged if the packet transition is explicitly included in the preceding station work.

**Checked / not checked:**
- Checked every timed school part and its shortened counterpart, including what the other children do while the teacher observes, prompts, records or returns work.
- Checked the small- and large-miss branches, private cue returns, 15 simultaneous pairs, six groups of five, separate practice spaces and staggered observation waves.
- Checked home-minute totals in day order, which are 32, 32, 32, 31, 31, 30, 31, 32, 40, 40 and 31.
- Checked the day 10 additional eight-minute dictation slots and ten-minute court completion slots as separately scheduled work. The 70-minute marking allowance correctly includes 30 × 8 × 15 seconds plus ten minutes for grouping.
- No separate unsafe movement arrangement was established in this timing read. Physical clearance and actual classroom pacing remain untested.
- Mechanical reports, independent question solving and the broader promises review were outside this reader's assignment. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all eleven days in order and solved the student prompts against the available materials before comparing the answers with the keys. I checked all 39 section item rows, including 19 practice items, nine exits and eleven end-of-unit items, along with the additional spoken, partner and home prompts. Day 9 needs a correction before the final read. Its student-facing title supplies a sufficient answer to a separately marked knowledge question.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d009.md:21,25,51`, `items.csv:14` | FIRM | key | The title “A turn during tag” names the movement that `s01-E9-2` asks the child to identify. Line 21 directs the teacher to read the student page aloud. `scripts/lesson.py:2526-2536` prints this title on that page. Line 51 accepts one word or sign, and the key explicitly requires neither direction nor location. A child who turned can repeat “turn” from the heading and earn the independent naming mark. This breaks the same-question answer rule in `AGENTS.md:114-119` and the section's requirement to keep cues out of checks at `u01-1.md:25-27`. | Change the heading to `# Day 9: The tag game`. Replace the student instruction at line 109 with “Start when called. Keep moving at your station while you wait.” Use “Join the game when called” for the introductory conduct prompt so the action word is absent from the spoken directions too. Preserve the separate action-naming mark and its existing acceptance of equivalent words and signs. |
| `d003.md:32,40,50`, `routine.md:14-18` | SOFT | content | The classroom directions do not specify when to uncover the finish half of the routine strip. `materials.csv:7` adds that half on day 3. It contains “Slow your walk” and “Smaller steps,” both useful answers to `s01-P3-2`. The home directions explicitly keep the strips hidden until after the question. The classroom sequence leaves that protection uncertain. | Add to Before class, “Keep the easing-down half of the routine strip hidden until children answer the run question.” Reveal it after the response at line 50. |
| `d005.md:37,45-47` | SOFT | content | The paired response follows two different questions. The most recent asks what children can do without reminders. The expected explanation at line 47 concerns why everyone stops before the next group starts. The pair direction simply says to answer, so a correct account of an independent habit could be mistaken for a missing safety reason. | At line 47 explicitly repeat `[[s01-P5-1]]` immediately before the paired answers. Keep the explanation about clearing the path afterward. |
| `d011.md:32,44`, `retry.md:10` | SOFT | key | The movement cards are set out before the opening question about preparing for a brisk march. One card says “Start easy and build up,” which satisfies `s01-P11-1`. The page does not establish whether students can see that card from their starting spots. | Set the movement cards face down and uncover them only after the marching question and class warm-up. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 1 |
| 4 | 0 | 0 |
| 5 | 0 | 1 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 1 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 1 |
| **Total** | **1** | **3** |

Data fixes for the lead: In `items.csv:15`, `s01-E9-3`, replace the stem `Take your turn in the game.` with `Join the game when called.` Increment its version and the day version. Make the matching wording change at `u01-1.md:33`. Leave `s01-E9-2` and its scoring requirements unchanged.

For the layer above: none

Checked / not checked:

- Checked every question against prior instruction, visible and spoken cues, practice examples, associated pieces, teacher keys and wrong-answer rows. Included shortened paths and home alternatives.
- Confirmed the grade 2 basis for the stretch-reason retrieval in `courses/physical-education-grades-k-to-2/u15-1/d164.md:46` and the earlier-grade movement and rule expectations in the progression.
- Checked the museum, skipping, crowded court and changed-path drawings against their prompts. The pictured positions support the expected routes or phase without drawing the answer.
- Checked all eight day 10 picture responses separately. The pictures identify the activities without specifying preparation, recovery or pace. Days 1 and 3 teach the required distinctions, particularly `d001.md:47` and `d003.md:50-58`. The key permits equivalent safe choices.
- Checked the student-page generation code to establish that the day 9 heading reaches students. No built files were opened.
- The day 7 and day 11 weaknesses originating in the section are counted only in the section report. No additional unsafe question or unsupported factual claim was established.
- Mechanical gates, minute calculations and hand-off coverage were outside this reader's assigned part.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 1-11 in full and in order, including their teacher, student, home, alternative-room and shorter versions. I traced each day's obligations to the applicable plan, pieces, item rows, handbacks and receiving pages. Four additional hard faults remain. The section-level findings above are counted only there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d003.md:76-85 | FIRM | lost | The home lesson tells the adult to keep strips hidden, reveal them and match starts and finishes to three activities. It names the skipping sheet but never names `sort.md` or supplies its six movement strips. “Sketch games and moves privately” leaves the adult to invent the material that `u01-1.md:139` and `materials.csv:11` supply for the sort. | In Swap, tell the adult to print or copy one set of **Find a start and finish for each game** (`sort.md`), including the three activity pictures and six movement strips. Keep the set hidden until after the first answer. Retain the separate skipping exit. |
| d005.md:45-53 | FIRM | lost | The planned question on `u01-1.md:270` and the repeated tactics question on line 161 are asked in prose without corresponding day 5 item rows. `items.csv:7,33` contains only the island exit and the reason for stopping. `LESSON-DAY.md:54-56,291-294` requires every question students answer to have a row. The stop-reason question cannot supply the two missing responses. | Add day 5 spoken practice rows for the independent safety question and the space-and-move question. Use their IDs on lines 45 and 53. Explicitly return to `s01-P5-1` for the paired explanation so that the three responses stay distinct. |
| d007.md:51, 59, 104 | FIRM | lost | `u01-1.md:50` explicitly assigns Brook the detailed day 7 observations. The day identifies live signers, checks every change response and says to record leadership separately, but never names Brook as the detailed observation group. Days 1-6 name their assigned groups. The teacher cannot recover this assignment from the opener or the day page. | In the trade directions, name Brook for detailed observation of leadership and sequence. Record those observations separately from the path and change responses on `record.md:24`. Keep the whole-class change and exit checks. |
| d011.md:68-70, 104 | FIRM | handoff | `wrongs.csv:32` assigns B to the final exit. A child who indicates turning toward people receives a safer cue from the teacher, then files the sheet. There is no second independent choice or retry. `handbacks.csv:12` closes the return that day, and Tomorrow hands on only the warm-up. The promised repair rule in `lessons.txt`, points 44 and 56, therefore has no receiving attempt for this miss. | After indicating a safer cue, ask the child to select a safe cue independently for a different imagined turn. Reserve a named retry interval within the exit, with the other children checking their own next-turn choices. Update the same-day handback note and section exit directions to include the retry. |
| d005.md:47, 87 | SOFT | handoff | The full lesson gives “15 pairs 45 seconds each to answer.” The section specifies 45 seconds per child, and the shorter lesson correctly sets aside 90 seconds for the pair. The full wording could lead a teacher to give each pair only one speaking turn. | Say “Give each partner 45 seconds to explain how stopping clears the next group's path.” Keep the 90-second paired interval on the shorter day. |
| d007.md:59, 63-69 | SOFT | handoff | The unit asks for a cue revision after partner feedback (`s01.md:16`). The day gathers an order cue and then asks for a revised moving start on the new map. The revision is present, but the teacher never explicitly connects the feedback to the independent revision. | Before closing the cards, have each author identify the order cue to remember. Ask children to preserve a safe moving start in the independent map revision without showing a route or returning the card. |
| d010.md:77-83 | SOFT | handoff | The home path for a child who deferred the turn on day 9 says to approach the right opening. Day 9 used a single strip for that child. Day 10 does not explicitly tell the adult to replace it with the two-opening layout used for the remaining groups. The generated assessment prompts supply the task but leave that setup implicit. | Add “If the turn is today, mark two openings from a fresh start. Approach the right one from your separate lane.” Keep the picture task for every child. |

**Counts:** 4 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 1 | 0 |
| 4 | 0 | 0 |
| 5 | 1 | 1 |
| 6 | 0 | 0 |
| 7 | 1 | 1 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 1 |
| 11 | 1 | 0 |
| **Total** | **4** | **3** |

**Data fixes for the lead:**

- Add `s01-P5-2` to `items.csv` as day 5 spoken practice, `SHAPE.S3.5.4`, `g3-stay-safe-own`. Stem “What can I do before anyone reminds me?” Accept an independently initiated space check, correct marker use or a response to the shared stop signal. Add the corresponding wrong example “Wait for someone to tell me to stop” as F in `wrongs.csv`.
- Add `s01-P5-3` as day 5 spoken practice, `SHAPE.S2.5.1`, `g3-safe-movement`. Stem “Where is the space, and what is my safe move?” Accept indicating a clear area and an action that preserves room. Add a corresponding B example of moving into an occupied path. Use the same look-fors as `s01-P2-3`.
- `handbacks.csv:12`, retain the same-day return for `s01-X11-1`. Specify the independent second choice after feedback for B and align its minutes with the revised exit.

**For the layer above:** none beyond the section findings already reported.

**Checked / not checked:**

- Checked all 39 existing section item rows against day references, associated materials and the applicable plan wording. All existing IDs occur on their assigned days.
- Checked the ordinary and alternate returns of the museum map, skipping sheet, crowded court map, three-move cards, path map, folded cues, activity packets and private skill sheets. The named five-session reduction and 64-session substitutions preserve the principal assessment and return destinations.
- Checked the day 3 clearance and direction follow-up at day 4 Weave and its day 8 replacement, the two assessment group allocations and the supervised completion arrangements.
- Day 12 has no written day page yet. Its section plan, `u02-1.md:112-113`, carries the moving warm-up before the target challenge. The actual receiving page remains unverified.
- Both day-shape reports named no fault in days 1-11. The course-specific lesson check reported zero failures and three informational notes, concerning the separate response day and the unwritten day 12.
- The full lesson check could not complete its print checks in the read-only sandbox. The structural frame check passed.
- No files changed. No outside factual claim or memory-derived evidence was used for the verdict. Independent timing and question-quality reviews remain with the other readers.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-3-to-5:1": {"courses/physical-education-grades-3-to-5/u01-1/d001.md": "e39fb2671d6e6e52"}, "day:physical-education-grades-3-to-5:10": {"courses/physical-education-grades-3-to-5/u01-1/d010.md": "937a82a40659775f"}, "day:physical-education-grades-3-to-5:11": {"courses/physical-education-grades-3-to-5/u01-1/d011.md": "990e2c92b155cae7"}, "day:physical-education-grades-3-to-5:2": {"courses/physical-education-grades-3-to-5/u01-1/d002.md": "0de3662369d76b6d"}, "day:physical-education-grades-3-to-5:3": {"courses/physical-education-grades-3-to-5/u01-1/d003.md": "78595cf149857d22"}, "day:physical-education-grades-3-to-5:4": {"courses/physical-education-grades-3-to-5/u01-1/d004.md": "b01e29d4578df37a"}, "day:physical-education-grades-3-to-5:5": {"courses/physical-education-grades-3-to-5/u01-1/d005.md": "847e6204179ba6e2"}, "day:physical-education-grades-3-to-5:6": {"courses/physical-education-grades-3-to-5/u01-1/d006.md": "8579c1f70ce7c7a4"}, "day:physical-education-grades-3-to-5:7": {"courses/physical-education-grades-3-to-5/u01-1/d007.md": "ed9e3843e1a1cdd5"}, "day:physical-education-grades-3-to-5:8": {"courses/physical-education-grades-3-to-5/u01-1/d008.md": "1d1b894e71986dd6"}, "day:physical-education-grades-3-to-5:9": {"courses/physical-education-grades-3-to-5/u01-1/d009.md": "62f5956639057aac"}} -->
