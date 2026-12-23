STATUS: FAIL
Line: days physical-education-grades-k-to-2 136,139,142

Read days 136, 139 and 142 in full against section 13.1, its eleven supporting pieces, unit 13, the applicable course rules and the underlying data. All three days teach their intended movement goals and preserve their exit tasks and handoffs. Each has the same blocking mechanical fault. The separate Cool-down heading violates the movement engine's role list and disagrees with the section plan. Combining the closing parts as planned resolves all three findings without changing instructional time.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d136.md:57-69 | FIRM | mechanical | `dayshape.py report` flags `Cool-down` as an invalid role word. The section plan at u13-1.md:119 specifies one seven-minute Exit ticket. | Replace the two timed headings with `#### 7 min. Exit ticket`. Introduce the existing paragraphs with `Cool-down (4 min).` and `Final 3 min.` Keep the discussion, count-in, E136 and observation schedule unchanged. |
| d139.md:49-61 | FIRM | mechanical | The separate `Cool-down` heading fails the role-word check and disagrees with u13-1.md:152. | Use `#### 7 min. Exit ticket` with the same two internal time labels. Preserve the balance discussion, unused arcs, late sustained note and restart. |
| d142.md:49-61 | FIRM | mechanical | The separate `Cool-down` heading fails the role-word check and disagrees with u13-1.md:186. | Use `#### 7 min. Exit ticket` with the same two internal time labels. Preserve the final called turn before the independent reversed exchange. |
| d136.md:49 | SOFT | content | “Everyone marks taps in place” leaves some ambiguity about whether the watched five travel during their baseline. The ledger's first drum pattern specifies a stepped line followed by stationary claps. | Replace the opening directions with “Others march in place. Watch each five step along their lines and clap in place.” Keep the 30-second turns and record before feedback. |
| d142.md:57,73 | SOFT | content | “One short phrase is a round” uses a word the ledger at line 1336 identifies as a teacher term. A first grader may understand the alternating movement without knowing when the round ends. | In both settings say “One round lasts until the music pauses.” Keep the pause neutral and let the next dancer choose the restart. Match the wording in the exit administration instructions. |
| d142.md:51 / items.csv:501 | SOFT | other | The discussion item `s13-P142-1` uses `share` for SHAPE.S3.2.5. The course's recorded part for that code is `kind` (parts.csv:39,43). `share` belongs to SHAPE.S3.2.3. The prompt and expected behavior themselves fit the intended kindness review. | Change the item's `part` from `share` to `kind`. Keep its code, skill, prompt and unscored status. |

**Counts: 3 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 136 | 1 | 1 |
| 139 | 1 | 0 |
| 142 | 1 | 2 |

**Data fixes for the lead:**

- `items.csv`, `s13-P142-1`, change `part` from `share` to `kind`.
- `items.csv`, `s13-X142`, in `steps` replace “One short phrase is a round. Use our heel dance.” with “One round lasts until the music pauses. Use our heel dance.” Retain the independent restart and all marking criteria. Apply the item and day version rule if adopting this wording change.

**For the layer above:** none.

**Checked / not checked:**

- Read the full unit and section plans, all eleven non-day pieces, the three assigned days, applicable frame and scope rules, course defaults, engine and lesson specifications, and relevant CSV records. Checked incoming and outgoing handoffs, including the shorter path.
- `dayshape.py shape` confirmed the movement engine, five-minute independent or partner floor and required Together signal. Both verbose reports ran. The day report returned the three findings above. The plans report found zero departures across 172 teaching days.
- `lesson.py check` could not create its temporary print files in the sandbox. The rerun with printing disabled returned zero FAIL lines in the specified folder, although the repository-wide command exited 1. `frame.py check physical-education-grades-k-to-2` returned zero failures. Printed page counts remain unchecked.
- Tested the proposed combined closing blocks in memory against `dayshape.check_block`, `lesson.check_day` and the additional day checks. All three proposed blocks passed. No files changed.
- **Day 136 timing.** 7 + 2 + 4 + 10 + 4 + 3 = 30 minutes. Baseline observation takes 6 × 30 seconds + 60 seconds for the retry = 240 seconds. Independent practice allocates 4 + 5 + 1 minutes, including water. The previous day's reminder fits the first instant minute.
- **Day 139 timing.** 7 + 1 + 6 + 9 + 4 + 3 = 30 minutes. Each action receives 6 × 25 seconds + 30 seconds = 180 seconds. Two actions take six minutes. Independent work allocates five minutes to travel, three to holds and one to water and changes.
- **Day 142 timing.** 7 + 2 + 8 + 6 + 4 + 3 = 30 minutes. Six minutes of independent repetition exceed the floor, with two minutes for water and placement. Fifteen pairs observed three at a time require five one-minute sets, plus one minute of assigned practice. Other pairs retain named moving work. The conduct mark remains separate from E142.
- **Shared timing.** On 139 and 142, six ten-second reminders, five moving repair minutes and one retrieval minute fill seven minutes. Fifteen simultaneous discussions take 2 × 45 = 90 seconds within each four-minute cool-down. Closure takes 20 + 120 + 40 = 180 seconds. The tight-room travel alternative takes 6 × 20 = 120 seconds of movement. All children answer, with six named observations. Each home version totals 16 minutes.
- Checked retrieval, teacher responses to `Show:`, independent practice, flexible groups, fresh exit conditions, error routing, accessible alternatives, spacing, weather provisions, disclosure wording and student-page answer exposure. No additional hard fault found. Actual movement intensity, observation accuracy and classroom transitions remain untested.
- Verified the Seven Jumps attribution and selected movement against the [Dutch song archive](https://www.liederenbank.nl/genre_detail.php?lan=nl&zoek=danslied), [dance tradition notes](https://folkdancefootnotes.org/dance/a-real-folk-dance-what-is-it/1st-generation-dances/childrens-dances-1st-generation-or-living/seven-jumps-l-syvspring-denmark-de-zevensprong-netherlands/) and [teaching guide, page 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00050.pdf#page=11). Verified La Raspa's alternating heels and partner figure against [The Americas and Self-Identification, PDF page 145](https://files.eric.ed.gov/fulltext/ED052100.pdf#page=145). Current community teaching permission remains subject to the required sensitivity read.
- Checked safety references against [Queensland dance guidance](https://education.qld.gov.au/curriculums/school-curriculum/Pages/Dance.aspx) and [outdoor activity guidance](https://education.qld.gov.au/curriculum/stages-of-schooling/CARA/activity-guidelines/track-running). Checked home support purposes against [Childhelp](https://www.childhelphotline.org/) and [988 Lifeline](https://988lifeline.org/).
- The anticipated errors A through K are explicitly from memory in the supplied register. Their frequency was not independently established. No verdict finding relies on an unverified outside fact recalled from memory. Artwork was considered for factual agreement only.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:136": {"courses/physical-education-grades-k-to-2/u13-1/d136.md": "03254eb2c350a612"}, "day:physical-education-grades-k-to-2:139": {"courses/physical-education-grades-k-to-2/u13-1/d139.md": "cb3171fddbe0c940"}, "day:physical-education-grades-k-to-2:142": {"courses/physical-education-grades-k-to-2/u13-1/d142.md": "b76160c71b7a5f05"}} -->
