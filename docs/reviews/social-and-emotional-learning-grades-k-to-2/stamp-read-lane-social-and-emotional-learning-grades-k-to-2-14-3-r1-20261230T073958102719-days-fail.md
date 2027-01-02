STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 143-147

## Reader: clock (its own verdict: fail)

I read each day in order and walked the classroom, shorter, weekly and home versions. The observation windows themselves can accommodate simultaneous silent performances with individual marks. Day 147 has additional problems with competing opening duties and collecting reliable evidence from a simultaneous physical retry. The section-origin findings above also apply to their respective day pages and are counted only once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d147.md:34-42 | FIRM | timing | The four-minute opening assigns two minutes to each assessment return, including the listening retrieval. The teacher must check all 30 waiting responses and all 30 assignment matches. Those scans cost 2 × 30 × 3 = 180 seconds. A replay for ten and a second check of ten redirected matches add 2 × 10 × 3 = 60 seconds. That consumes all 240 seconds before asking the retrieval question, replaying the line or giving private directions. Both shorter paths retain the opening unchanged. | Make the retrieval and assignment one visible action. Children open the preplaced packets and inspect the two slips for 60 seconds. Give the guide's line and matching direction in 15 seconds. Children indicate their assigned picture after the final word and keep the match visible while reviewing the remaining feedback. Allow 90 seconds to inspect all matches, 15 to redirect, 30 to recheck ten and 30 to finish packet review. Keep the two packets in their existing order and preserve private feedback. |
| d147.md:21,65-68; retry6.md:7 | FIRM | one-adult | The attempt-only branch directs the teacher to watch everyone together on cue, scan every disk and create the record personally. A purposeful failed turn earns credit even if the disk returns to its original position. With ten children, individual looks require 10 × 3 = 30 seconds, but all ten can finish their single movement during the first few seconds. The final position cannot establish which children actually tried. A child who makes one five-second turn has 180 − 5 = 175 seconds of the solo part with no further task. This remains on both short paths. | Have the disk group work through repeated independent reposition-and-turn attempts throughout the response period. Observe each child during a live attempt, recording a roster tick immediately. Allow three seconds to see the attempt and two for the tick, up to 30 × 5 = 150 seconds. Use the remaining 30 seconds to finish and cover the disks. Other groups complete their paper responses throughout. Preserve credit for unsuccessful attempts and have the teacher write the later picture feedback. |
| d143.md:53-55; d144.md:49-53 | SOFT | timing | The first partner blocks use every written second. Day 143 has 4 × 45 = 180 seconds. Day 144 has 4 × 45 + 60 = 240 seconds. The opening talk-card review and role directions have no separate allowance. A familiar routine can fit if the review occurs before the timed turns. | Give the talk-card reminder and role directions at the end of Together, before starting the partner clock. Include passing and switching inside each 45-second window. Preserve the full contribution time when giving the cue. |
| d145.md:21; d146.md:17-21 | SOFT | other | The weekly paper route changes the materials in use. Day 145 returns the painter proposal. Day 146 sends the family note and needs an observation-repair example, but its materials and copying instructions cover the ordinary check only. The note exists in `u14-1/family.md` and is listed only for 147 in `materials.csv:631`. The earlier weekly follow-up is listed for 143 and 146 in `materials.csv:627` but absent from those day headers. | Name the prefiled painter proposal on weekly 145. Add the bilingual note and the selected repair picture to weekly 146, with their copy quantities. Add the already-filed weekly follow-up to the 143 and 146 materials and dependency lists. Keep both prior work-time retries separate from the four-minute observation response. |
| d147.md:21,61-66 | SOFT | timing | The longer combination of four retry directions, Nia, the stamp, the disk and the singers, runs about 94 spoken words including group labels. At an estimated 120 words per minute that is 47 seconds, leaving 13 seconds to close models, reveal four screened pictures and locate each group. It is possible with prepositioned views, but the transitions have little margin. | Close models in the final seconds of rehearsal on every path. Preplace each assigned view face down and have each group uncover it when its symbol is called. Keep the entire three-minute response period. |
| d147.md:21,74-76 | SOFT | timing | The last named minute is for comparing marked feedback. Each outstanding step also receives a guided minute during continuing supervised work. Ten individual outstanding steps therefore require 1 + 10 = 11 minutes of supervised work, apart from the ten minutes of marking. The page names continuing work but gives no way to calculate its required length in advance. | Add a preparation line directing the teacher to count outstanding steps and reserve one return minute plus one guided minute per outstanding step, separately from marking. Keep the existing independent reading task within sight. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 143 | 0 | 1 |
| 144 | 0 | 0 |
| 145 | 0 | 1 |
| 146 | 0 | 0 |
| 147 | 2 | 2 |

Repeated findings are counted on their first affected day. The five section-origin FIRMs are excluded from these day counts.

**Data fixes for the lead:** In `materials.csv`, change the `used_days` for `A pause at home / Una pausa en casa` to `146 147` and note that 146 is weekly only. Add 146 as a weekly-only use to the selected observation-repair material. In `days.csv`, add `Steady me` and its `u14-2/opener.md` dependency on 143 and 146. Add the weekly family note and selected repair piece to day 146 `supplies` and `leans_on`. Extend the `143,144,s14-X143` hand-back note to specify the weekly return on 145. Preserve the ordinary return on 144.

**For the layer above:** The two opening and independent-work changes to `s14.md` identified in the section report. No additional change to assessment scope is needed.

**Checked / not checked:**
- Checked all five classroom schedules and their shorter alternatives, including both cuts on 147, the three combined weekly meetings, and the one-child home versions.
- Checked the 12-pair and three-pair observation split, the weekly five rounds of three pairs, the eight scene tasks, private returns, marking sessions, and the A through L repair routes.
- Verified that the referenced day dependencies exist. Checked the printed masters and physical supplies in source form, including the separate disk and tab, tent scrap, screened pictures, response spaces, self-check and bilingual note.
- Mechanical checks and question or key review were outside this reader's narrowed assignment. No files were changed. No outside research or memory-derived evidence was used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 143 through 147 in full and in order. I traced all 37 item rows, including the separate judgment of Kit's second attempt, and checked the additional rehearsal, independent, home and self-check directions. I also verified the generated home text in memory. Day 147's home instructions depend on missing material. The other blocking question faults originate in the section plan or its pieces and are counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d147.md:84-90 | FIRM | content | The home instructions say to read the matching booth contrast and scene “above.” Neither appears in the standalone home view. `scripts/lesson.py:2539-2610` builds that view from the home block and referenced question rows. For example, the adult receives “What new ending could follow from Nia's wish?” without being told Nia wishes for company. The boots picture cannot supply that information. The singers' missed start, the requirement to return the blotted page and several other conditions are also missing. Reading the answer table to reconstruct them would expose the solutions. | Supply a separate adult reading master containing the four booth contrasts and all nine retry setups, using the existing question references. Name it in the home Swap, Practice and Exit ticket directions, materials, print line and source records. Direct the adult to read only the assigned contrast, hide it, then read the corresponding fresh setup and question. Include the required response components without model answers. |
| d145.md:38 | SOFT | key | The teacher reviews “Listen, then reply” with the waiting-hand card immediately before asking when a partner can reply. The live wait through the last word still provides evidence, but the spoken answer can echo the reminder. | Ask `[[s14-P145-1]]` before showing the talk card. Describe the change and check the waiting gesture. Restore the card afterward if needed. |
| d145.md:78 | SOFT | key | The home Kit introduction names the words or symbol but leaves the next mark implicit. The classroom introduction at line 54 explicitly names both. A child may supply the cue alone even though the adult needs to inspect a second attempt. | Say “Show Kit's reminder and the next mark on the path. A picture can stand for the reminder.” Then read the existing question and judge the two criteria separately. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 143 | 0 | 0 |
| 144 | 0 | 0 |
| 145 | 0 | 2 |
| 146 | 0 | 0 |
| 147 | 1 | 0 |

Data fixes for the lead:

- For the day 147 home master, add `Scene questions for day 147` to the `days.csv` day 147 `supplies` cell and append `courses/social-and-emotional-learning-grades-k-to-2/u14-3/d147-read-aloud.md` to `leans_on`.
- Add a `materials.csv` row with `material=Scene questions for day 147`, `made_day=147`, `used_days=147`, `kept_in=Unit 14 folder, checks screened`, `per=class`, `note=courses/social-and-emotional-learning-grades-k-to-2/u14-3/d147-read-aloud.md. One adult copy for home practice and the assigned fresh retry.`, `scored=no`.
- Add a `sources.csv` row with `source_id=s14-3-d147-read-aloud`, `kind=original`, `title=Scene questions for day 147`, `author=Curio Class`, `citation=courses/social-and-emotional-learning-grades-k-to-2/u14-3/d147-read-aloud.md`, `rights=ours`, `difficulty=Read aloud`, `why=Supply the booth contrasts and fresh retry setups for the adult at home.`, `days=147`, `use=packet`, `status=written: courses/social-and-emotional-learning-grades-k-to-2/u14-3/d147-read-aloud.md`, `note=Read only the assigned contrast and retry. Hide the practice model before the independent response.` Leave date and URL empty. File this row when the piece exists.
- No additional item-key changes beyond those in the section report.

For the layer above: none.

Checked / not checked:

- **143:** Checked Cal, both puzzle roles, the calm-corner vote, proposed signals, their effects, the individual vote and the painter proposal, including home variants. Earlier teaching includes `d076.md:43,51-55`.
- **144:** Checked the vote, wave, changed fit, unfinished gap, sorting transition, independent attempt and Eli's bead. The bead problem requires a new application of the puzzle routine.
- **145:** Checked both retrieval items, the trial discussion, both watched cases, the map decision and both judgments of the blocked path. The path drawing has open alternatives and supplies no completed reroute. The calm routine was taught at `d140.md:44` and practiced at `d141.md:43-53`.
- **146:** Checked both watched cases, Inez, Bo, both Dee links, Paz, Noa, cleanup, Uma and the tent, including the adult reading sheet and home route. Earlier teaching includes `d137.md:46-60`, `d139.md:38-64`, `d140.md:44-56`, `d141.md:39` and `d143.md:43-59`. The two adult-sheet omissions are counted above.
- **147:** Checked the listening question, booth rehearsals, all nine retries, the private self-check and the bilingual family activity. Verified that the home view lacks the referenced scene text.
- Checked source rows, student-facing drawings, titles, other sides, response spaces, available cues and adult-only answer placement. No outside factual claims required research. No finding relies on an earlier review.
- Mechanical checks, timing and hand-offs were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all five day files in order, including their headers, home versions, student pages and Tomorrow sections, against the section plan, unit plan, supporting pieces and CSV rows. The ordinary sequence correctly returns the spill papers, painter proposal and bead slip, continues the watched assessment across both days, and retains the calm column. The pages lose specific planned language, weekly follow-up directions and repair contrasts. The day 147 home version also relies on teacher-only text absent from the home view. Faults originating in the section or its pieces are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d143.md:55,90; d144.md:51,88 | FIRM | lost | `u14-3.md:166` explicitly supplies “Stopping leaves ___” and “We could ___.” Neither frame appears on either day or the opener. The pages also say to review “Ask, then add” without carrying its actual sequence of asking about an idea and building on the answer. `talk.md:7` supplies only the abbreviated cue. | On 143 give the proposer “We could ___” and have the listener ask about the proposal and add its effect. On 144 give the coach “Stopping leaves ___” alongside the existing changed-move frame. Put the spoken frames and turn sequence in the coached practice directions or opener, then withdraw them for independent work. |
| d146.md:17,19,21 | FIRM | handoff | `d140.md:23,95`, `u14-2/opener.md:34-36`, `handbacks.csv:145` and `materials.csv:627` send the open weekly spill costs to supervised work after 146 marking. The receiving page omits *Steady me*, the kite retry and the instruction to keep these costs separate. Its direction to retain only the calm column can end that follow-up prematurely. | List the filed *Steady me* weekly follow-up in materials and dependencies. After marking on weekly 146, explicitly run its guided minute, private `s14-P140-6` minute and another guided minute on a miss, separately from Min's step-record retry and the observation response. Clear entries only after checking. |
| d146.md:17,21,83 | FIRM | lost | The weekly instructions promise a model, private retry, next-step choice and bilingual message in the combined session. `u14-3.md:162` and `s14.md:69,131-135` require them. The page lists neither the family note nor the response materials and gives no fresh observation case or retrieval instructions for them. Tomorrow sends the work to the separate 147 that this calendar omits. | Add a weekly-only materials and print line for *A pause at home / Una pausa en casa*, *My next step*, the appropriate rehearsal picture and unseen retry, with the relevant day 147 directions. Name the observed step, model, fresh ask, private response and next-step choice inside the four-minute weekly block. Give Tomorrow the weekly branch. |
| d147.md:21,46-53,94 | FIRM | lost | `u14-3.md:59,63-74,155` promises error-specific contrasts. The day mostly states correct booth outcomes. It never supplies the unrelated facts beside the linked story for B, two different people beside the same guide for C, the face-covering move for A, or preference alone beside the weighed signal for G. The foldouts contain pictures only. On the shorter route pairs are told to check the other contrasts using those foldouts. | Put each missing wrong/right comparison and corresponding corrective action in the teacher directions or a named rehearsal guide. Include the face-covering action, unchanged versus revised thought, two figures versus one, pause alone versus a completed tool, and preference versus benefit and cost. Tell pairs how to use the relevant contrast when the common demonstration is shortened. Keep children out of the mistaken roles. |
| d147.md:84-90 | FIRM | handoff | The home parent is told to read the matching booth contrast and matching scene “above.” Those are in the teacher's day section at lines 46-66. `LESSON-DAY.md:250-255` and `lesson.py:2556-2560,2600-2606` establish that the standalone home view contains the home block and named item questions. It does not include those teacher paragraphs. The retry stems alone omit essential facts, such as the missed verse or what happened to the stamp. | Supply a named adult home sheet containing the four booth contrasts and the seven fresh setups, with the three wheel alternatives identified. Name that sheet, the selected *Fresh view*, *My next step*, the family note and the disk and tab when needed in Swap. Direct the parent to read the assigned setup and matching existing question only. |
| d143.md:55,59; d144.md:51,57 | SOFT | handoff | The instruction to watch six is attached to the optional replay on both days. `u14-3.md:82` explicitly says to record only what was seen when that replay is cut. The general print instructions retain the rotation and blank unseen turns, but the short-day reader must combine those directions. | Move the observation instruction into the required partner part on each day and repeat the instruction to leave unseen turns blank when the replay is dropped. |
| d145.md:72,76 | SOFT | other | The home recall uses the previous bead slip, but Swap lists only the trial record, two assessment slips, figure and row picture. The preceding home day does produce the bead response. | Add the saved Eli slip to Swap and say to inspect it without coaching before covering it. |

Counts: 5 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 143 | 1 | 1 |
| 144 | 0 | 0 |
| 145 | 0 | 1 |
| 146 | 2 | 0 |
| 147 | 2 | 0 |

The two findings shared by 143 and 144 are counted on 143. The four mechanical failures affecting 146 are counted at their source in the section report, as are the shared opening, weekly calendar and retry-routing faults.

Data fixes for the lead:

- `days.csv:144,147` and the matching day headers. Add the weekly *Steady me* dependency already recorded in `materials.csv:627`.
- `days.csv:147` and `d146.md:17,19`. Add the weekly response materials and paths. For a calm-plan response these include `u14-1/family.md`, `u14-2/calm.md`, `u14-3/booth.md`, `u14-3/retry4.md` and `u14-3/self.md`. Add 146 as a weekly use in `materials.csv:631,640,662,666,670` and the corresponding source-day lists. Include additional matching retry materials if the weekly response selects other observation steps.
- `days.csv:148` and `d147.md:17,19`. Register the adult home directions if supplied as a separate piece, with corresponding materials and source rows. Preserve the existing nine retry item IDs.
- Apply the weekly handback exceptions listed in the section report.

For the layer above: none.

Checked / not checked:

- Checked all five goals, part sequences, minute allocations, `Show:` entries, `drop_first`, look-backs, item references, sheet dependencies, paper returns, error letters A through L, and both ends of the handoffs.
- Checked the day 142 return promise, the earlier weekly Min and spill commitments, and the day 147 handoff against `days.csv:149-150` and the scope. Days 148 and 149 are not yet written, so their actual receipt and disposal remain unverified.
- Both day-shape reports were clear for these days. The course frame check passed. The scoped lesson check reported four day 146 failures for `s14-E146p2`, `s14-E146p3`, `s14-E146p4` and `s14-E146p5`, addressed in the section report. Browser printing was unavailable in the read-only sandbox.
- No independent minute-by-minute feasibility verdict, blind key solve or rendered-image review was performed. No outside sources or memory were needed for the findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:143": {"courses/social-and-emotional-learning-grades-k-to-2/u14-3/d143.md": "0c5dd47d2f3f1a62"}, "day:social-and-emotional-learning-grades-k-to-2:144": {"courses/social-and-emotional-learning-grades-k-to-2/u14-3/d144.md": "7ac0da2fa7b2f20d"}, "day:social-and-emotional-learning-grades-k-to-2:145": {"courses/social-and-emotional-learning-grades-k-to-2/u14-3/d145.md": "4a758d8bf3af8c64"}, "day:social-and-emotional-learning-grades-k-to-2:146": {"courses/social-and-emotional-learning-grades-k-to-2/u14-3/d146.md": "04297f77724c03a0"}, "day:social-and-emotional-learning-grades-k-to-2:147": {"courses/social-and-emotional-learning-grades-k-to-2/u14-3/d147.md": "775a97f1da660793"}} -->
