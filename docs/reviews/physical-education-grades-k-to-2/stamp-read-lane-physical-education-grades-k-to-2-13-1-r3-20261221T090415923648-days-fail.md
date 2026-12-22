STATUS: FAIL  
Line: days physical-education-grades-k-to-2 136-147

I read all twelve days in order, the complete unit and section plans, all eleven supporting pieces, the applicable course rules and the relevant CSV records. The lessons generally follow the movement engine, preserve the assessment sequence and give the teacher workable observation rotations. Two FIRM findings remain. The tight-room arrangement on day 143 exposes the reserved exit sequence to later groups, and day 147 does not establish complementary roles for children assigned the same leadership retry. Both can be repaired within the existing minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d143.md:47-55 | FIRM | content | The tight-room exit repeats the same reserved sequence in six successive waves while the remaining children pulse seated. The first wave hears all three names and sees both tempo changes before the second wave begins. By the sixth wave, children have heard the sequence five times. This conflicts with `u13-1.md:51-53` and `s13-X143`, which expressly reserve the order until each excerpt arrives. Twenty-five of thirty children receive a preview. | Give all thirty children the first presentation simultaneously at separated spots, using stationary alternating touches, scarf sweeps and a seated or standing circle-step approximation with the hold. Then rotate through the actual arcs for repeats. Use 15 seconds for directions, 30 seconds for the simultaneous first presentation, six 20-second travel waves and 15 seconds for parking. Total 180 seconds. Observe one named dancer per wave and retain both rate changes and the two levels. Relocate if simultaneous scarf clearance is unavailable. |
| d147.md:13,46-60,70-74 | FIRM | engine | Children sharing a final prompt are grouped together. Every child assigned `s13-X147g` receives “You lead first.” Two such children paired together both receive the opening role, with no direction assigning the follower or reversing the roles. The required independent offer and yielding cannot reliably be elicited from both. The section requires every child to show their own assigned action. | Privately assign opposite starting roles within each fresh pair. Give the G prompt to the designated starter, allow the partner to take over, then reverse on a fresh phrase so both demonstrate the handoff. Pair an unmatched dancer with a designated responder or the teacher. Include two short exchanges within the existing movement minute, or two 10-second exchanges in a tight-room wave. Keep the original conduct mark unchanged. |
| d137.md:63-69 | SOFT | ladder | The home practice asks the adult to copy individual sweeps without explicitly teaching the high and low contrast that the exit requires. The classroom version supplies that contrast. | Replace “Separately copy one sweep at a time” with “Show one high sweep below your face. Reset. Show one low sweep. Let your child copy each.” Keep the combined phrase and bell signal for the exit. |
| d145.md:58-62 | SOFT | other | The two spoken cue-recall questions are written directly into the teacher page. Neither has an item row, although the same course records its other unscored spoken questions in `items.csv`. The questions and expected gestures are present, so no assessment evidence is lost. | Add the two unscored spoken practice rows specified below and reference their IDs here. Keep both questions after the assessment and outside the scored record. |
| d145.md:73 | SOFT | content | Literal question marks surround the statement of the pattern requirements. They also appear in the generated home text. | Replace the two stray question marks with quotation marks, following day 146's corresponding sentence. |
| d146.md:58-62 | SOFT | other | The same two unscored recall questions are again outside the item data. | Add the two parallel spoken practice rows below and reference their IDs. Preserve the same cue meanings, gesture options and unscored status. |
| d147.md:76-84 | SOFT | other | The generated home view replaces all eleven item references with the identical label “the question to ask at the end.” The questions appear in order below, but the parent must count through the list to locate the chosen retry. | Number the eleven choices 1 through 11 in the home block, in their existing order. Tell the parent to use the matching question below and skip the other ten. |

**Counts: 2 FIRM, 5 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 136 | 0 | 0 |
| 137 | 0 | 1 |
| 138 | 0 | 0 |
| 139 | 0 | 0 |
| 140 | 0 | 0 |
| 141 | 0 | 0 |
| 142 | 0 | 0 |
| 143 | 1 | 0 |
| 144 | 0 | 0 |
| 145 | 0 | 2 |
| 146 | 0 | 1 |
| 147 | 1 | 1 |
| **Total** | **2** | **5** |

### Data fixes for the lead

Neither FIRM requires changing a goal, assessment criterion, existing stem or allocation of minutes.

For the SOFT findings on cue recall, add the following rows to `data/plans/physical-education-grades-k-to-2/items.csv`. Use `stretch=13`, `unit=13.1`, `check=practice`, `code=SHAPE.S1.2.15`, `part=perform`, `practice=Closure. Unscored.`, `judged=teacher`, `path=spoken`, `skill=g1-dance-moves`. Leave compute, value, figure, source and version empty.

| item_id | day | n | stem | answer |
|---|---:|---:|---|---|
| s13-P145-1 | 145 | 1 | What did the ear remind you to do? | Listen to the beat or show matching taps. |
| s13-P145-2 | 145 | 2 | What did the leader picture mean? | Follow the leader or trace the leader's route. |
| s13-P146-1 | 146 | 1 | What did our ear picture remind you to do? | Listen to the beat or show matching taps. |
| s13-P146-2 | 146 | 2 | What did our leader picture remind you to do? | Follow the leader or trace the leader's route. |

For both ear rows use `steps=After all three tasks, accept a gesture matching the pulse. No pictures or marks.` and `samples=Taps with the beat. | Taps at an unrelated rate.` For both leader rows use `steps=After all three tasks, accept a gesture following another person's route. No pictures or marks.` and `samples=Traces the leader's route. | Starts an unrelated route.`

Add the corresponding four `wrongs.csv` rows using the second sample as `shown`, empty `compute` and `value`, `error=x` and `note=Unscored recall. Keep the original assessment marks.` The parallel wording on day 146 avoids duplicate stems within the unit.

### For the layer above

- `u13-1.md:109,198` specifies six successive 25-second waves for E143 in a narrow room. That arrangement conflicts with the reserved order in lines 51-53. Replace the E143 narrow-room arrangement with the simultaneous first presentation and subsequent travel repeats specified in the first finding. Preserve day 140's separate arrangement.
- `u13-1.md:232` can retain the two cue purposes and the three 40-second waves. Permit the parallel wording on day 146 if the spoken recall questions are entered in data.

### Checked / not checked

- **Mechanical checks.** Both requested `dayshape.py report` runs completed. No finding names section 13.1 or days 136-147. Three existing day findings concern another unit.
- **Lesson check.** The original command stopped because the sandbox provided no writable temporary directory. The read-only rerun with browser printing disabled reported zero failures for all twelve days and eleven pieces. The repository-wide command exited 1 elsewhere. The fallback `frame.py check physical-education-grades-k-to-2` reported zero failures. Printed page fit remains unchecked.
- **Engine and data agreement.** Compared all twelve part sequences and minutes with the section blocks, all 39 item references with the teacher pages, and the shared day fields with their CSV rows. All twelve classroom lessons total 30 minutes. All twelve home versions total 16 minutes, within the course default. The movement engine permits independent or partner practice toward its five-minute floor. The Respond day provides ten moving minutes within its eleven-minute independent block.
- **One-adult arithmetic.** The day 136 baseline takes \(6\times30+60=240\) seconds. Each subsequent three-minute first-try round takes \(6\times25+30=180\) seconds. The regular opening return takes \(6\times10+300+60=420\) seconds. Regular teaching closures take \(240+20+120+40=420\) seconds. The conduct observation covers \(5\times3=15\) pairs in five minutes following one minute of assigned turns. The check rotation takes \(5+1+1+3\times3=16\) minutes. Each check visit takes \(15+45+5+30+10+15+60=180\) seconds. Day 147's slip return takes \(30\times6=180\) seconds, and each repair round takes \(60+6\times40=300\) seconds. These are planned allowances, not classroom measurements.
- **Hand-offs.** Checked the incoming day 135 reminder, consecutive teaching exits, both shortened-path substitutions, the delayed return of day 144 and both assessments, and the outgoing day 147 reminder. Day 148 is unwritten. Its receiving side remains unverified, as the lesson check's NOTE states.
- **Keys and access.** Checked the movement criteria against the spoken prompts, including alternative accessible movements, both tempo shifts, either level order, optional balance in the two-source pattern and separate conduct evidence. Reviewed the SVG content against its intended use. No additional wrong key, student-page giveaway or factual picture contradiction found. Visual finish was outside scope.
- **Dance sources.** Checked the Danish and Dutch attribution against [Nederlandse Liederenbank, example 2](https://www.liederenbank.nl/genre_detail.php?lan=nl&zoek=danslied) and [Folkdance Footnotes](https://folkdancefootnotes.org/dance/a-real-folk-dance-what-is-it/1st-generation-dances/childrens-dances-1st-generation-or-living/seven-jumps-l-syvspring-denmark-de-zevensprong-netherlands/), and the circle movement and sustained balance against [Teacher's Guide 50, page 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00050.pdf#page=11). Checked La Raspa's alternating heel and partner figures against [IMSS activity 18](https://www.imss.gob.mx/sites/all/statics/pdf/guarderias/kit-acvtividades-socioemocionales.pdf#page=108), [The Americas and Self-Identification, PDF page 145](https://files.eric.ed.gov/fulltext/ED052100.pdf#page=145) and [the accompanying dance teaching guide, page 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00630.pdf#page=11). The classroom adaptations are identifiable. Current community teaching permissions remain for the required sensitivity read.
- **Safety sources.** Checked the general precautions against Queensland's [dance guidance](https://education.qld.gov.au/curriculums/school-curriculum/Pages/Dance.aspx) and [outdoor activity guidance](https://education.qld.gov.au/curriculum/stages-of-schooling/CARA/activity-guidelines/track-running). Checked the home support descriptions against the [988 Lifeline](https://988lifeline.org/) and [Childhelp](https://childhelphotline.org/). No personal disclosure is required by the activities.
- **Memory and limits.** The expected errors A through K are marked as memory-derived in the supplied records. Their frequency and the feasibility of the proposed observation speeds have not been established by a classroom trial. No prior review or project memory informed this verdict.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:physical-education-grades-k-to-2:136": {"courses/physical-education-grades-k-to-2/u13-1/d136.md": "015758c026f48706"}, "day:physical-education-grades-k-to-2:137": {"courses/physical-education-grades-k-to-2/u13-1/d137.md": "1b12dfd4eb683bd7"}, "day:physical-education-grades-k-to-2:138": {"courses/physical-education-grades-k-to-2/u13-1/d138.md": "573cf3f9af8555b4"}, "day:physical-education-grades-k-to-2:139": {"courses/physical-education-grades-k-to-2/u13-1/d139.md": "f50045bb04b5d5d1"}, "day:physical-education-grades-k-to-2:140": {"courses/physical-education-grades-k-to-2/u13-1/d140.md": "6623c745b8cacc7d"}, "day:physical-education-grades-k-to-2:141": {"courses/physical-education-grades-k-to-2/u13-1/d141.md": "a5f26b05757ed6d7"}, "day:physical-education-grades-k-to-2:142": {"courses/physical-education-grades-k-to-2/u13-1/d142.md": "e00059339503c17f"}, "day:physical-education-grades-k-to-2:143": {"courses/physical-education-grades-k-to-2/u13-1/d143.md": "1b7ff887e35a9273"}, "day:physical-education-grades-k-to-2:144": {"courses/physical-education-grades-k-to-2/u13-1/d144.md": "99f5539e00c9b1da"}, "day:physical-education-grades-k-to-2:145": {"courses/physical-education-grades-k-to-2/u13-1/d145.md": "1adfd35f6497105d"}, "day:physical-education-grades-k-to-2:146": {"courses/physical-education-grades-k-to-2/u13-1/d146.md": "48621637d80b010b"}, "day:physical-education-grades-k-to-2:147": {"courses/physical-education-grades-k-to-2/u13-1/d147.md": "aa0735e843a9d48c"}} -->
