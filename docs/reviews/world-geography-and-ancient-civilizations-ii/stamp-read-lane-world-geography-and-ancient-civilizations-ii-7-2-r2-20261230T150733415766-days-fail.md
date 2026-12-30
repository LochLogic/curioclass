STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 82-84,86

I read days 82, 83, 84 and 86 in order, including teacher instructions, home versions, student pages, referenced questions, keys, wrong answers and receiving arrangements. The day-specific blocking finding is a practice key on 84 that explicitly rejects another correct response. The shared engine, repair and writing-space faults are counted once in the section report. The pages should return together after correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d084.md:42,75-76,112-114; items.csv:941; wrongs.csv:1083 | FIRM | key | `s07-P84-13` asks which clock is already ahead of Tower and by how much. Work-84.md:19 lists both Lake three hours ahead and Mill seven hours ahead. The key accepts only Lake and explicitly classifies “Mill, seven hours ahead” as error G. That is a correct reading of the supplied offsets. The intended distinction is which clock has the supplied 18:20 reading. | Ask “Which city has the given 18:20 reading, and how far ahead of Tower is it?” Retain Lake, three hours ahead. Change the wrong example to “Lake, three hours behind.” Put P84-13 before P84-5 on the student page and at home. |
| d082.md:39,43,53; items.csv:886 | SOFT | content | The workshop contains three accounts, but P82-6 asks for a detail from “each account” while the key and teacher directions expect two. The museum note has its own question. A student could reasonably supply three details or be unsure which two are required. | Specify Evans's account and the French mapping account in P82-6. Keep the museum note for P82-7. |
| d083.md:52-54; work-83.md:15-17 | SOFT | ladder | Both museum summaries omit their publication dates. The practice key accepts “undated,” but the page asks learners to distinguish object and account dates without explicitly telling them what to record when a publication date is absent. | Tell students to record “undated” for a missing account date and to keep 1759 as the watch's completion date. |
| d086.md:31-35,55,147-159 | SOFT | other | The student Start and Groups prompts are printed on the outside revision page, but students receive that page during independent revision. The teacher can deliver the earlier prompts orally and the opener provides the group cases, so the activities remain possible. The printed sequence is nevertheless confusing. | Explicitly post or read P86-1 and the appropriate P86-2 through P86-6 directions before the relevant activities. Keep Fresh evidence folded and private until the exit. |
| d086.md:133-135 | SOFT | handoff | Tomorrow protects day 87's opening but does not repeat the section's direction to retain unresolved transfer needs separately. The exit instructions do retain them, so the handoff is present elsewhere on the page. | Add “Keep unresolved transfer needs in the private record without taking time from day 87.” |

**Counts: 1 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 82 | 0 | 1 |
| 83 | 0 | 1 |
| 84 | 1 | 0 |
| 86 | 0 | 2 |

**Data fixes for the lead:**

- `items.csv`, `s07-P84-13`, change `stem` to “Which city has the given 18:20 reading, and how far ahead of Tower is it?” Change `samples` to “Lake, three hours ahead. / Lake, three hours behind.” Raise `version` from 1 to 2. Keep the answer and required steps.
- `wrongs.csv`, `s07-P84-13`, replace `shown` with “Lake, three hours behind.” Keep error G.
- `items.csv`, `s07-P82-6`, optionally replace `stem` with “Could another observatory have served? Use one detail from Evans and one from the French mapping account. Explain why a shared starting point helps and identify a voice those accounts leave out.” Raise `version` from 2 to 3 if adopted.
- Retain all published item IDs. Update the corresponding day versions with revised text.

**For the layer above:** The Together ordering, the two competing repair commitments on 86, the Respond independent-work floor and the two undersized response formats are detailed and counted in the section report. No additional unit-plan change is needed.

**Checked / not checked:**

- `dayshape.py shape` confirms the sources, explicit and respond engines and the thirteen-minute independent floor. Both verbose reports found zero exceptions. The filtered lesson check without browser printing found zero failures in the four day files. The ordinary printing check could not use a temporary directory. The frame check passed.
- **Day 82:** Opening 60 + 240 + 30 + 30 + 90 + 30 = 480 seconds. The complete sequence is 8 + 9 + 5 + 18 + 5 + 5 = 50 minutes. The repair group occupies five minutes, leaving thirteen alone. Ten close claim checks × 30 seconds = five minutes. Marking is 30 × 40 seconds = twenty minutes. E81 return, map-link recheck and E82 handoff are present.
- **Day 83:** Opening 60 + 240 + 180 = 480 seconds. The sequence is 8 + 9 + 5 + 18 + 5 + 5 = 50 minutes. The independent sequence is 5 + 8 + 3 + 2 = eighteen minutes, including two source-log minutes within the returning group's eight. Thirty comparison checks × ten seconds = five minutes. Marking is ten minutes.
- **Day 84:** Opening 60 + 240 + 120 = 420 seconds. The sequence is 7 + 6 + 9 + 18 + 5 + 5 = 50 minutes. Together allocates 120 + 3 × (15 + 90 + 15) + 60 = 540 seconds. The teacher checks thirty weekday changes in five minutes. Marking is ten minutes. The signed-arithmetic alternative is available.
- **Day 86:** Opening 60 + 120 + 120 = 300 seconds. The sequence is 5 + 15 + 15 + 5 + 10 = 50 minutes. Thirty folded-question deliveries × fourteen seconds = seven minutes. Thirty revision inspections × ten seconds = five minutes. Thirty exit inspections × ten seconds = five minutes. These allocations have no spare time. The overlapping repair and parallel-work issues are counted above.
- **Short and home paths:** Dropping Partners gives 45 minutes on 82-84 without cutting the thirteen independent minutes. Day 86 explicitly retains fifty minutes. The home versions total 36, 36, 35 and 40 minutes respectively.
- **Reading:** Student page, workshop, case and exit stem total 312 words on 82, 346 on 83 and 253 on 84 using `lesson.words()`. Even adding the longest matching posted return question and answer leaves 83 and 84 below 400. Day 86's assigned-route reading, including the transfer evidence, matching board work and second test, fits the limit. I did not verify rendered side counts.
- **E82:** Rotation and ideal width are taught at d082:39, civil choices at 39-47 and reference evidence at 51-53. Checked work-82:13-27, case-82:13-17, teacher talk, question board and P82-1 through P82-8. The district and Sampson combination is fresh. The statement supplies evidence students must interpret.
- **E83:** Retained time, noon order and angular rate are taught at d083:38,44-48. Calendar directions are taught at 40,54. Checked work-83:13-29, case-83:13-17, the opener return choices and all P83 rows. The 10:00 observation is fresh. Two hours give 30° east, and crossing east subtracts one day.
- **E84:** Ahead and behind are taught at d082:39-47 and d084:38-46. Midnight and reversal are taught at d083:40 and d084:52-56. Checked work-84:13-27, case-84:13-20 and P84 rows. Neither city conversion was supplied in practice. Seoul is Wednesday 13:00 and New York Tuesday 23:00.
- **E86a-f:** Bearings use d078:39,55 and d086:43,57. Coordinates use d079:43-47 and opener:53. Political roles use d079:39-47 and opener:48-49. Legend interpretation, outlets and scale use d078:39-41 and opener:47,51-52. Checked transfer:15-17 against the rotated grid and fresh scale. The results are north, 26° S and 34° E, country/capital/other city, ridge, Reed Bay and 90 km respectively.
- **E86g-i:** Layer comparison is taught at d081:41-55 and opener:55. Settlement reasoning and concentration are taught at d080:34,40,56 and opener:56-57. Checked transfer:15-19. The new orchard comparison supports a qualified explanation. The bench has 85 residents per square against 30 on the plain.
- **E86j-m:** Clock selection uses d083:38,44-54 and opener:60. Crossing uses d083:40,54 and opener:64. Signal conversion uses d084:38-52 and opener:58. Historical timekeepers use d083:38 and opener:61. Checked transfer:21-25. The retained clock, one-day advance, Saturday 01:30 and accurate marine timekeeper are supported.
- **E86n-r:** Civil exceptions use d082:39-47 and opener:65. The two reference lines use d082:39, d083:40 and opener:63. Purpose and authority use d072:47,55, d082:51-53 and opener:68-70. Longitude calculation and axis use d083:38-48 and opener:59,62. Checked transfer:21-27, all assigned group checks and the follow-up cases. The committee evidence remains fresh. The retained 11:00 reading gives 15° east. Follow-up answers are scheduled after responses close.
- No additional direct copying fault, personal-disclosure requirement or safety issue identified. The source verification is recorded in the section report. The timing assessments are estimates, not observations of a taught class. Days 85 and 87 are unavailable for receiving-page verification.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:82": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/d082.md": "03cf4cd30aa2e697"}, "day:world-geography-and-ancient-civilizations-ii:83": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/d083.md": "4e3baf308d8bf38e"}, "day:world-geography-and-ancient-civilizations-ii:84": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/d084.md": "fd586b97f83a1fa7"}, "day:world-geography-and-ancient-civilizations-ii:86": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/d086.md": "effef721718d1a64"}} -->
