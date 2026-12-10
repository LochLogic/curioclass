STATUS: FAIL
Line: unit computer-science-grade-4 4

I read the Unit 4 plan and its rendered facts against the subject guidance, frame, scope, day ledger, progression handoffs and named standards. The five-question quiz gives students a working program to trace before they debug additions and build their own parts. The cold read found four hard faults. Three were repairable in the plan. The default calendar still assigns a device activity to all five teaching days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:10 | FIRM | Unplugged day | STANDARD.md lines 208 to 214 require an unplugged Understanding day in each unit and distinguish it from the paper fallback. Day 19 teaches with counters, but also requires the editor. The frame and ledger require device activities on days 20 to 23 as well. | Make day 19 a paper trace day and verify its saved predictions in the editor on day 20, as specified below. |
| s04.md:79 | FIRM | Program input | Pressing R was the only specified input to the third added event. Its condition needed a square or circle, so a pair could not reproduce both outputs from the stated controls. | Supply the shape before pressing R on the device or on paper. Run once per shape before and after the repair. |
| s04.md:120,122 | FIRM | Retry gives away the answer | Day 25 requires fresh evidence of the missed skill. The debug directions told the author which key to change. The umbrella and network entries supplied conclusions without a question for the student. | Put the test or decision on the student slip. Put the edit, effects, connection choice and contrasting responses on the covered key. |
| s04.md:121 | FIRM | Team contribution | Day 22 calls for “each member's two questions”. Field 5 scores a “working two-question part to the shared plan and build”. The F/G retry accepted one question in a supplied slot without requiring a contribution to a team quiz. | Retry with two new questions in the shared paper quiz. Keep each author's reader note, revision and retests, and use the day 23 look-fors. |
| s04.md:85 | SOFT | Exit closely follows practice | The pencil and eraser exit changes the letters and pictures but repeats the wrong-key repair pairs just performed for the bird. Students still have to show their tests. | Give two working key events and add a third card with feedback in the wrong order. Ask for the same repair and retest record. |
| s04.md:119 | SOFT | Retry scoring example | The clarity retry gives the correct output and an acceptance rule, but no example of a student's failing verdict. | Pair “Both give two messages. The repeat shows the count” with “Only the repeat works because it is shorter.” |

Counts: 4 FIRM, 2 SOFT.

For the layer above: In the frame's Unit 4 row and Devices count, designate day 19 as unplugged. Run the working and broken quiz on printed cards, then have students predict, trace and check with a partner acting as the computer. At the start of day 20 practice, step through a saved counter trace and score trace in the editor before comparing programs. Make the same changes in the scope's Unit 4 section and device-day list and in the goals and notes for days 19 and 20 in days.csv. The unit would then have one unplugged day, four device days and the same five teaching days. The frame's count would move from ten to nine device days out of 22.

For the layers below: none.

Checked:

- Section 4.1 owns days 19 to 23, three Understanding and two Application. All five day-list rows match the ledger word for word. Checked skills, codes, retrievals, the four grade 3 and four grade 5 handoffs, the day 27 return, and the ELA timing bridge. No grade-specific DEFAULTS.md is present.
- Traced the counter through 1, 2, 3 and the score through 1, 1, 2. With all eight answers right the stale value 2 misses the final comparison with 12, yielding 7. Moving the ask restores 8. Tested both choice branches on paper and checked the event, repeat, trace, comparison and branch keys.
- Day 22 supplies the score logic. Day 23 scores each revised contribution after a written reader note. Day 24 uses the three individual programming items and three course samples, with day 17 carried unscored. Day 25 records support and retry evidence. Checked each exit, scored look-for, sample answer and section owner.
- Ten teams of three build in parallel. Day 22 takes 3 + 4 + 5 + 18 + 6 + 4 = 40 minutes, or 3 + 3 + 4 + 12 + 4 + 4 = 30. Fifteen pairs can run both five-minute paper debug turns together. Day 24 uses 5 + 5 + 10 + 6 = 26 minutes of work, leaving four minutes even in the short period. These are paper estimates.
- Checked the subject fields, four device arrangements, private project codes, class-topic questions, accessible roles, local saving and four-minute device close. The unit has no society lesson, battery activity, live account or generated-text task.
- Confirmed the six lesson titles and the 2023 date in the archived overview, plus the exception for third-party material in section 4 of the terms. The unit identifies individual lesson files and their rights as unchecked. [Archived quiz unit](https://www.raspberrypi.org/curriculum/archived/key-stage-2/programming-b-selection-in-quizzes) and [resource terms](https://teachcomputing.org/terms-conditions).

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies the square or circle before R runs. The broken outputs are ball, tile. After swapping the outputs they are tile, ball.
2. Field 7 now asks students to diagnose the wrong event and answer the data and network questions before seeing the key.
3. Field 7 now requires an identifiable two-question contribution to the team's program for the F/G retry.

unitplan.py check: 0 failures on s04.md. The checker printed `PASS docs/courses/computer-science-grade-4/s04.md` and no Unit 4 section-file line. Result after fixes: FAIL.

<!-- read-hashes {"unit:computer-science-grade-4:4": {"docs/courses/computer-science-grade-4/s04.md": "8cbacd96f135ea05"}} -->
