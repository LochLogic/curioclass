STATUS: FAIL
Line: days world-history-ii 27

## Reader: clock (its own verdict: fail)

I walked day 27 through the 50-minute classroom lesson, the 45-minute lesson, the no-copy alternative and the 33-minute home lesson. The opening scan cannot fit the stated minutes for 30 students under the brief's timing rule. The shorter lesson retains that entire opening. The guided evidence check, simultaneous partner turns, exit collection and separate supervised support can fit their allocations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u03-1/d027.md:31–35,87` | FIRM | timing | The page gives five minutes to the private return and correction, one minute to P27-a, and one minute to scan 30 arrows at two seconds each. The brief allows three seconds for one mark. The minimum is 300 + 60 + (30 × 3) = 450 seconds against 420 available. The last ten arrows have no time. Both classroom paths run at least 30 seconds over, even counting the Vienna review inside the retrieval minute. | Keep the five-minute return. Use 30 seconds to recall Vienna, read the short invented case and draw one large arrow. Give 90 seconds to scan all 30 arrows while students write how the third state might respond. Specify that students leave their arrows visible throughout. This gives 300 + 30 + 90 = 420 seconds on both paths. |
| `courses/world-history-ii/u03-1/d027.md:53–59` | SOFT | one-adult | The five-minute E26 group and eight-minute paragraph consume all 780 seconds of On your own. The timeline review and removal of the sample arrow have no explicit transition time. The schedule can work if students start the timeline independently and the teacher finishes the shared directions before taking the group. | Use the final 30 seconds of Together to review the two lanes and common scale, open notebooks and erase the sample arrow. Start the five-minute group immediately afterward. Keep the full eight minutes for the paragraph. |
| `courses/world-history-ii/u03-1/d027.md:16–19,33,57,71` and `data/plans/world-history-ii/materials.csv:47,65,105–106` | SOFT | other | The named materials exist, but the day 27 inventory is incomplete. The E26 evidence row includes day 27 while its answer-slip row stops at 26. The unit supplies row omits the notebook and board. The section opener and family note have no day 27 entries. The teacher can still run the lesson from the header and existing pages. | Extend the E26 half-slip record through day 27, specify notebook paper in the supplies row, and record the board, section opener and bilingual family note for day 27. |

Counts: 1 FIRM, 2 SOFT  
Day 27: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `materials.csv:47`, `half slips`, made day 16. Change `used_days` to `16 17 18 19 20 21 22 23 24 26 27`.
- `materials.csv:105`, `unit 3 supplies`. Replace `paper` with `notebook and loose paper` in the note.
- Add these rows in the existing column order.

```csv
classroom board,27,27,classroom,room,Use for the sample arrow and the no-copy map display.,no
section 3.1 opener,27,27,teacher file,room,courses/world-history-ii/u03-1/opener.md,no
unit 3 bilingual family note,27,27,teacher file,room,Use family.md for electronic distribution or a separate reading to families.,no
```

For the layer above: none

Checked / not checked:

- Checked all six classroom parts, the 45-minute cut and the 33-minute home alternative. The short classroom path preserves the return, teacher group, independent paragraph and exit.
- Together allows 60 seconds to mark, 90 seconds to scan 30 marks and 30 seconds to recheck ten marks. That leaves 420 seconds for instruction, movement and repair.
- Fifteen simultaneous pairs use 60 + 60 + 180 = 300 seconds. The exit's final 60 seconds remain available for row collection. Sorting 30 slips at 20 seconds each takes the stated ten minutes.
- Checked both E26 correction branches, the separate five-minute supervised recheck and the separate five-minute completion slot. The E27 return is allocated in the section 3.2 plan and handbacks ledger. Day 28's lesson file was absent when checked, so its execution was not verified.
- Verified all ten paths named in `leans_on`. No immediate safety or personal-disclosure issue surfaced.
- Ran the course shape command. Mechanical checks and the independent question and handoff reviews were outside this assignment. No files changed. Timing estimates remain untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved the day 26 correction, all six day 27 practice questions, the timeline task, both exit parts, the home questions and the optional family prompt. I compared each with the preceding teaching, student materials and applicable key. The independent France case differs from the teacher's Italian example, but three practice prompts leave required reasoning or evidence unstated.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:193`; `sources-27.md:27`; `d027.md:59,82,117` | FIRM | key | P27-d asks only “What changed for France?” The student page adds a date and evidence. A student could correctly explain that France supported Piedmont against Austria in 1859 and later fought Prussia. That answers the printed question with dated evidence but misses the required new political unit, capacity and relative strength. The key's own successful sample also omits the requested date. `u03-1.md:68,76` requires the more specific comparison. | Replace the prompt with “By 1871, how had German unification changed France’s position? Use a dated map detail and explain how one German resource or capability affected the balance of power.” Use it on the sheet and in the home directions. Add the date requirement to the key and date the successful sample. |
| `items.csv:194`; `d027.md:63,119` | FIRM | key | P27-e asks how the southern regions entered larger states. The key requires dates for both. “Garibaldi’s volunteers conquered southern Italy, while war with France encouraged Bavaria to join Germany” correctly answers the entire question but can miss the required dates. The key therefore asks for more than the printed question under `lessons.txt` rule 41. | Change the stem to “How did the two southern regions enter larger states? Give a date for each and explain one difference between their paths.” Keep the dated key and accept equivalent comparisons. |
| `items.csv:195`; `d027.md:39` | FIRM | key | P27-f asks whether a movement could seek both independence and power over others. Its required criterion is a distinction between a national claim and evidence of treatment of others. The question never asks for that distinction. A correct affirmative answer can fail the stated criterion. | Ask “Could a movement demand independence for itself and seek power over others? Explain what its demand alone can and cannot tell you about how it treats other people.” Retain the distinction in the key. |
| `sources-27.md:22–27`; `d027.md:57`; `items.csv:190–195` | SOFT | key | The completed parallel timeline has no practice row or matching answer guidance. `LESSON-DAY.md:446` identifies a completed organizer as practice. The available columns also omit 1861 even though it is the Italian map's endpoint. | Add 1861 to the date headings and a practice row covering the supported events. Tell students to leave unsupported cells blank and distinguish the 1860 campaign from the 1861 kingdom. |
| `items.csv:192`; `d027.md:47–53,81` | SOFT | key | P27-c asks for any political action beyond the trade agreement, while the expected answer emphasizes diplomacy or military power. A student may reasonably mark the decision to establish a common government. | Accept a supported decision to join or form the political union as well as diplomacy or military action. Ask the student to explain why a customs agreement alone could not accomplish it. |

Counts: 3 FIRM, 2 SOFT  
Day 27: 3 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s03-P27-d`: replace `stem` as above. Set `answer` and the required portion of `steps` to “Use a dated map detail to identify the new political unit and explain how one capability changed France’s relative position.” Use the successful sample “By 1871 France faced a united German Empire whose industries could supply a larger military effort.” Update `wrongs.csv:293` accordingly.
- `s03-P27-e` and `s03-P27-f`: replace the stems as above and retain their current required reasoning.
- `s03-P27-c`: broaden `answer`, `steps` and `wrongs.csv:292` to accept a supported political-union decision.
- Add `s03-P27-g`, practice number `2707`, for the timeline. Require supported placement of the failed 1848 revolts, Lombardy in 1859, Garibaldi's southern campaign in 1860, the Italian kingdom in 1861, Prussia's victory in 1866 and the German Empire in 1871. Accept blanks where evidence is absent.
- Raise changed item versions from 1 to 2 and update the day version. Use the existing item IDs in the student and home directions so the revised questions and parent guidance agree.

For the layer above: none beyond the X27 evidence gap counted in the section report.

Checked / not checked:

- Checked the returned E26 evidence and the earlier teaching in `d006.md:49`, `d018.md:39–41` and `d026.md:48–53`. The balance-of-power retrieval agrees with the [Congress of Vienna account](https://courses.lumenlearning.com/suny-worldhistory/chapter/the-congress-of-vienna/).
- Checked the lesson title, goal, modeling, printed definitions, source summaries, map labels, timeline, partner questions, home directions and private teacher guidance for answer exposure.
- P27-a requires a fresh security inference. P27-b requires interpretation of two sources. The France paragraph requires an application beyond the worked Italian arrow. E27 is a fresh territorial case with the evidence limitation reported above.
- Checked the home and optional family questions. No unsafe disclosure found.
- No historical conclusion rests on memory. The base-text PDF limitation is recorded in the section report.
- Mechanical checks, timing and handoffs were outside this reader's assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read day 27 in full and traced its promises against section 3.1, the unit plan, the day 26 exit and Tomorrow instructions, the day 28 plan, the day 37 reuse instructions and the relevant CSV rows. The six parts, their minutes, the Show move, the E26 opening return and the E27 exit agree. Five FIRM findings remain. The receiving day 28 page is unwritten in this checkout, so its implementation cannot yet be verified.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d027.md:39–53` | FIRM | lost | `u03-1.md:76` explicitly requires “Whose help did Piedmont need?” and “What could merchants share while their rulers stayed separate?” Neither question appears among `items.csv:190–195` or on the day. P27-c asks for a political action beyond a trade agreement, which is the opposite side of the second contrast. | Add the two questions as practice rows. Ask the Piedmont question during Teach and the merchants question during Together before P27-c. Supply their expected answers through the rows and retain the political-action check. |
| `d027.md:57`, `sources-27.md:22–27` | FIRM | lost | The section promises a dated action tied to each map at `u03-1.md:44,68`. The sheet asks students to complete a parallel timeline and the day directs them to match actions to dates. No day 27 practice row records that organizer or its expected matches. `LESSON-DAY.md:441–446` expressly requires a practice row for an organizer students complete. | Add a practice row directing students to place supported dates and actions in the two lanes. Include the expected dated matches and accept appropriately empty cells. Reference the row in the five-minute date-matching task and identify the equivalent notebook task. |
| `d027.md:87–91,103–119` | FIRM | lost | `u03-1.md:84` promises the sentence frame “The boundary changed after ___ because ___.” and an extension identifying another cause the border alone cannot establish. Neither the opener nor the teacher or student page carries the frame. The extension instead asks students to narrow their existing France claim. | Put the exact frame in Words and supports and under the corresponding student practice question. Replace the extension with the planned additional-cause task, asking students to distinguish the map evidence from the evidence needed to establish the cause. |
| `d027.md:71,75–83` | FIRM | handoff | The alternative versions omit required materials and directions. `u03-1.md:44,90` requires individual headed sketches without copies, alternating dated crops on one screen, and an adult date check at the table. The day merely says to display one reading at a time. Home calls for correcting the loom report without naming the returned E26 slip or `exit-26.md`, and refers generically to maps. Its France task has no item reference, so the home view cannot retrieve P27-d's look-fors. `LESSON-DAY.md:250–269` requires the same named items. | Name the returned day 26 ticket and E26 evidence, *Borders and choices*, notebook, pencil and separate E27 evidence-backed ticket in Swap. Have the adult check dates. Put P27-d on the student page and reference it in Write. Specify headed individual sketches for the no-copy room and alternate the dated crops while retaining the individual sheets in the one-screen room. Keep the E27 exit last. |
| `d027.md:59–63,77,87` | FIRM | lost | `days.csv:28` requires comparing Italian and German unification on before-and-after maps. `s03.md:120` locates that comparison in pairs. P27-e is the only question requiring students to compare the two southern paths. Dropping Partners removes it entirely on the 45-minute route, and home skips the same comparison. The France paragraph addresses Germany's changed strength. It does not compare the two unifications. `scope-and-sequence.md:186–188` preserves required performances on shorter routes. | Keep Partners first to drop. On the shorter route, incorporate a brief individual P27-e comparison into the existing eight-minute writing task alongside the France explanation. On the home route, use P27-e during the ten-minute map reading before independent writing. Preserve the full E26 repair and E27 exit on both applicable routes. |
| `d027.md:16,33`, `materials.csv:47,65` | SOFT | handoff | The E26 evidence row correctly lists days 26 and 27. The separate unit 2 half-slip row ends on day 26, although the marked slip is physically needed on day 27. The day itself clearly directs the teacher to return it. | Add day 27 to the half-slip row's `used_days` and identify the returned day 26 half slip explicitly in Materials. |

Counts: 5 FIRM, 1 SOFT  
Day 27: 5 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`: add `s03-P27-g`, `s03-P27-h` and `s03-P27-i` as day 27 teacher-judged practice rows, using `stretch=3`, `unit=3.1`, `code=MA.WHII.T1.6`, `part=union`, `skill=wh2-nationalism-unification`, and unused numbers `2707`, `2708`, `2709`.
  - `s03-P27-g` asks “Whose help did Piedmont need?” Credit France's support against Austria.
  - `s03-P27-h` asks “What could merchants share while their rulers stayed separate?” Credit common customs or trade rules while retaining separate governments.
  - `s03-P27-i` asks students to match dated actions to the Italian and German timeline lanes using the supplied accounts and maps. Credit supported matches, including Lombardy in 1859, the southern campaign in 1860, Austria's defeat in 1866 and German union in 1871.
- Give each new practice row its look-fors, contrasting samples and corresponding `wrongs.csv` entry. Retain the existing P27-c, P27-d, P27-e and X27 IDs and demands.
- `materials.csv`, `half slips`, made day `16`. Append `27` to `used_days` for the private return.
- Retain `handbacks.csv:35` for the E26 opening return and separate recheck. The E27 repair clarification is listed once in the section report.

For the layer above: none

Checked / not checked:

- Checked all six timed parts against `u03-1.md:65–70`. The minutes agree at 7 + 10 + 10 + 13 + 5 + 5 = 50. Both files name Partners first to drop. Home totals 33 minutes.
- Checked E26 against `d026.md:109`, `handbacks.csv:35` and `d027.md:33,57,95`. Its five-minute opening return and separate five-minute supervised recheck are present.
- Checked E27 against `items.csv:163`, `wrongs.csv:215–216`, `handbacks.csv:48` and `u03-2.md:98,101`. The receiving plan reserves five minutes at opening and five for the group. `u03-2/d028.md` is absent. The lesson checker reports this as a NOTE.
- Checked the retained 1871 map against `materials.csv:90` and `d037.md:16,19,27,49`. The later day names the sheet and uses its marked labels.
- Both engine reports found no fault on day 27. The full lesson check stopped for lack of a usable temporary directory. The nonprinting course-only check and frame check returned zero failures. Printed fit remains unverified.
- No independent timing or blind question review was undertaken. No day finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:27": {"courses/world-history-ii/u03-1/d027.md": "75c89760de866025"}} -->
