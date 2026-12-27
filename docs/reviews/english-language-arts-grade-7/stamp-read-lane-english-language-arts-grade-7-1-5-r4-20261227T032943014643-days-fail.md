STATUS: FAIL
Line: days english-language-arts-grade-7 17-20

I read days 17 through 20 in order, the complete section and unit plans, both section pieces, the assigned texts, the relevant course records and the teaching and assessment rules. The four days are not ready for the final read. The main obstacle is the timetable. Required reading and repairs depend on additional school minutes that the course has not allocated. The exit questions have identifiable teaching and use fresh passages. I found no scored answer given away.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d017.md:74-86, d018.md:26,48-50,78-80, d019.md:44,74 | FIRM | timing | The supported class route requires additional reading periods. `frame.md:180-181` allows one 50-minute lesson and only the existing home reading sessions in addition. `scope-and-sequence.md:49,63,255` requires the no-home route within the school allocation. On the full route, day 18 needs 7 additional minutes for 810 words and day 19 needs 10 for 1,151 words. Both already use 50 minutes. On the short route, day 17 needs 8 extra minutes for 850 words, day 18 needs 12 for 1,376 words and day 19 needs 21 for 2,453 words. At 120 words per minute these are genuine reading demands. The four days therefore require at least 217 of 200 minutes or 201 of 160 minutes, before the separately displaced repairs below. Day 17 explicitly says the extra windows have no timetable location. | Obtain the unit-level reallocation described below. Then replace every instruction to have the lead find additional reading time with the actual receiving day, passage boundaries and minutes. Preserve the complete book, both reading/conference blocks, the writing floors and the held passages. Recalculate both schedules before release. |
| d018.md:32,48-50,78-80, d020.md:77 | FIRM | handoff | The short routes remove required repair time from their advertised 40 minutes. Day 18 uses 3 + 8 + 20 + 9 = 40, then requires 5 opening repair minutes separately, plus another 5 for a distinct group. That is 45 or 50 before the additional reading. Day 20 uses 3 conference/retrieval minutes + 7 together + 20 alone + 1 collection + 9 exit = 40, again with 5 or 10 repair minutes elsewhere. On the full day 18 route, a second group also displaces five more reading minutes. `DEFAULTS.md` requires handbacks to fit their named parts. `s01.md:257` and `u01-5.md:45,101` place the smaller setting group in practice, while day 18 moves an ordinary smaller group to opening. | Put the five-minute priority repair inside each short timetable and reserve a distinct five-minute practice slot when a second group is needed. On day 18 route the smaller setting group through practice as the unit requires. Retain twenty genuine solo minutes. Reconcile the routing rows and obtain the necessary time through the unit reallocation, without assuming an extra period. |
| d018.md:38-44 | SOFT | content | The redirection tells students to cite Len's missed cue and the sagging river. Those details belong to 18.31, outside the two trial passages students have just marked. The worked discussion move is harder to follow across three passages. | Redirect with the cardboard catching in 16.77 or Len's concern about the floor in 17.68. Use the missed handle for the optional stagehand question. |
| d019.md:13,26,32,46 | SOFT | handoff | Day 19 uses the returned discussion record for repairs, but its materials line and the discussion-record row omit that use. The notebook and filed records are available, so the repair can run. | Add the returned day 18 discussion record to the materials line and add day 19 to its existing materials row. |
| d020.md:7 | SOFT | other | The day budgets ten minutes of preparation. The section plan gives eight at lines 67 and 131. The extra sheet makes the longer estimate plausible. | Reconcile the estimate with the section plan. State the extra copying and staging work if retaining ten minutes. |
| d020.md:57, items.csv:48 | SOFT | key | X20(b) directs students to B1's last sentence and B2. The sample's 150-year figure appears in B1's first sentence. January 2024 is available in the prescribed caption, and the current look-fors permit equivalent evidence. | Explicitly accept the caption date as numerical evidence, or say students may use the rest of B1 for the number while still requiring its last sentence and B2. |

Counts: 2 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 17 | 1 | 0 |
| 18 | 1 | 1 |
| 19 | 0 | 1 |
| 20 | 0 | 2 |

Repeated faults are counted at their first occurrence. Both timing findings affect later days.

**Data fixes for the lead**

- `materials.csv:9`, discussion record, change `used_days` from `9 10 18 26` to `9 10 18 19 26`.
- `handbacks.csv:36`, Small group for day 17, retain `own,5` and replace the note with “Guide the smaller setting group during practice. Protect twenty solo writing minutes. D”.
- `handbacks.csv:40`, Small group for day 19, retain `own,5` and replace the note with “Guide the smaller theme group during revision. Protect twenty solo writing minutes. C”.
- `items.csv:48`, `s01-X20`, clarify the numerical-evidence look-for to accept the dated January 2024 observation or the 150-year span from B1. Retain both required source details and the bounded inference.

**For the layer above**

- `u01-5.md:82,101-102,120,160-162` needs a reconciled supported-reading schedule within `scope-and-sequence.md:63`. At 70 words per minute the last two installments take approximately 46 and 50 minutes. The section assumes advance supervision. The day pages still require additional school time even with neutral reading at 120. Rebalance the existing days 1 through 20 reading allocation, identify the specific earlier minutes released, and publish separate 50- and 40-minute routes with their stopping places. If those minutes cannot be released, return the allocation to the owner. The current evidence does not establish a workable no-home schedule.
- `u01-5.md:67` assigns missing responses to the next five-minute Share. The actual replacement windows on `d018.md:24`, `d019.md:24` and `d020.md:25` are nine, nine and seven minutes respectively, before any replacement discussion. Change the section instruction to restore the full missed window in supervised study before feedback, as the receiving pages already specify.
- `u01-5.md:37` and `items.csv:48` differ in their wording of E20(b). Synchronize the section's question with the current item, retaining the unworked final B1 sentence and B2 required by `s01.md:190,215`.
- The later `s01-A24` sample in `items.csv:40` cites 20.45 to 54, which `u01-5.md:23` excludes from the essay for the day 29 discussion. Use released evidence such as 20.1 to 5 in that sample. Keep the discussion reserve intact.

**Checked / not checked**

- Both verbose day-shape reports ran. No finding named these four days or section 1.5. Nine findings concerned other section plans. `frame.py check english-language-arts-grade-7` returned zero failures.
- The original filtered `lesson.py check` stopped at the sandbox's unavailable temporary directory. The print-disabled rerun reported zero failures on all four days. The scoped check also returned zero failures for the four days and both pieces. Printed page and ticket fit were not verified.
- I1 through I4 checked in substance. Each day has retrieval, an allowed `Show:` with a teacher response and an individual exit. The nominal solo floors are ten minutes for Understanding and twenty for Application. The timetable findings concern the additional time required to preserve them.
- The ten simultaneous trios on day 18 permit one teacher to hear two trios in sequence. The full Together block totals 130 + 50 + 10 + 180 + 10 + 180 + 40 = 600 seconds. Day 20's Together allocation totals 35 + 40 + 15 + 240 + 90 = 420 seconds. Both are tight. The planned marking arithmetic is ten minutes for 30 short tickets at twenty seconds each and thirty minutes for the two day 20 samples at thirty seconds each.
- Recounted the student pages and supplements with `lesson.words()`. The stated review ceilings yield 383, 389, 394 and 382 words respectively, assuming teachers enforce the review limits and complete the named read-alouds.

| Scored question or product | Where taught | Where checked for an available answer |
|---|---|---|
| X17(a), conditions and Mae's action | d005.md:40-48, d016.md:41, d017.md:38-40 | 17.44 to 54, 18.1 to 5, the sill model, returned cue and draft. The student must connect the wind and moving load to the decision. |
| X17(b), revised account | d003.md:34-42, d007.md:34-40, d017.md:38-46 | Both held accounts and narrator columns. Mae supplies her experience. The comparison remains the reader's work. |
| X18(a), both siblings' possible choices | d007.md:34-40, d013.md:44-50, d018.md:38-44 | 16.89 to 92, 17.9 to 16, the separate trial passages and discussion record. The seat and bell interpretation remains unworked. |
| X18(b), contribution and effect | d009.md:35-49, d018.md:42-44 | The actual partner exchange and private record. The student must apply the contribution to the new paired interpretation. |
| X19, earlier message and turning point | d011.md:34,48-50, d019.md:38,46,78 | Day 11 slip, theme log, 19.53 to 65 and the waiting model. The earlier message is available as intended. Its connection to the new decision is not supplied. |
| X20(a), literary inference | d001.md:40-46, d013.md:44-50, d020.md:33-47 | 20.60 to 67, preceding models, essay and dated notes. The ticket requires a fresh inference about what the family can keep. |
| X20(b), federal details, inference and limit | d012.md:36-44,60, d013.md:32, d020.md:39-41,81 | Agency A1 and A4, released B1 clauses, sealed final B1 sentence, B2, ending and teacher wording. No complete paired conclusion was supplied. Numerical wording noted above. |
| Day 20 analysis and later reading/writing records | d013.md:38-50, d014.md:37-51, d017.md:46-50, d018.md:48, d020.md:43-53,85 | Assignment, drafts, feedback, released ending evidence and discussion reserves. The original submission and later revised extracts have distinct purposes. |

- Verified the federal forecast and Fort Goff observation against [NOAA Fisheries](https://www.fisheries.noaa.gov/feature-story/building-network-restored-habitat-klamath-river-watershed). The [USGS study](https://www.usgs.gov/centers/california-water-science-center/science/klamath-dam-removal-studies) opening and January 2024 caption matched the indexed source text and saved excerpt. Direct opening of that page failed. Also checked the [2023 recreational closure](https://wildlife.ca.gov/News/Archive/recreational-ocean-in-river-salmon-fisheries-in-california-to-close-for-remainder-of-2023) and [Copco No. 2 removal chronology](https://klamathrenewal.org/work-on-copco-no-2-dam-removal-comes-to-a-close/).
- Checked the safety and disclosure guidance, source and materials records and incoming day 16 handoff. Days 21, 22 and 29 were unwritten, so their receiving actions could be checked only against the plans and ledger.
- No outside factual conclusion rests on memory. The anticipated errors are identified by the curriculum as memory-based and untested. Classroom pacing was calculated, not field-tested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:17": {"courses/english-language-arts-grade-7/u01-5/d017.md": "07f4926d830ffd06"}, "day:english-language-arts-grade-7:18": {"courses/english-language-arts-grade-7/u01-5/d018.md": "c2e49c0bb84057dd"}, "day:english-language-arts-grade-7:19": {"courses/english-language-arts-grade-7/u01-5/d019.md": "af34b18a9712d989"}, "day:english-language-arts-grade-7:20": {"courses/english-language-arts-grade-7/u01-5/d020.md": "d7cad59b04c595ba"}} -->
