STATUS: FAIL
Line: unit physical-education-grades-k-to-2 9

I read the full unit 9 plan and its rendered facts against the frame, scope and sequence, daily ledger, progression handoffs, named standards and PE planning requirements. The starter had the correct day list and check dates, but no usable teaching sequence, check items or response plan. Six unit-level faults are fixed. One assessment requirement still cannot run on an allowed equipment path, and two generated facts still contradict the frame. Locations for starter findings refer to the file as found. Rendered line numbers below refer to the final output of plan_facts.py.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:238 and days.csv day 99 | FIRM | Conduct and equipment | A school may teach on fixed carpet or dry grass without a mat, yet each child must carry and place a mat with a partner. There is nothing to carry on that path. | Add the paired flat-rope alternative below to the frame and day 99 note. Until then, leave the mat observation open when the school has no mat. |
| s09.md:47 as found and rendered s09.md:14–15 | FIRM | Standard ownership | Both the starter and generated facts call jumping/landing and still balance newly begun and owned later. Kindergarten already owns both indicators. | The written plan now gives the actual owners. Make the rendered facts distinguish reuse after ownership from work toward later ownership. |
| Rendered s09.md:21 | FIRM | Carried model | The render says the frame names no model. The frame's cue-words row says every later unit uses it, and both grade 1 skill rows carry it in and out. | Render cue-words for unit 9. The written plan already names its use and withdrawal. |
| s09.md:10 | FIRM | Skill sequence | The prompts for the hook, watched first tries, cues, withdrawal and handoffs contained no instruction. There was no path from a first shift to the day 97 partner routine. | Fields 2 and 3 now give the demonstrations, baseline, changing practice, routine, day 98 withdrawal and later checks. |
| s09.md:35 | FIRM | Retrieval | Days 91, 94 and 96 had no prompt or way to act on a missed prerequisite. | Field 4 now retrieves a still balance, a soft landing and an earlier rope try, with a retry for each. |
| s09.md:46 | FIRM | Assessment | The item cells and scoring guidance were blank. The prescribed knowledge and conduct evidence could not be collected from the starter. | Field 5 now gives section 9.1 the movement tasks, demonstrated-shift question and practice observation, with observable keys, meets/miss examples and accommodations. The equipment conflict is recorded separately. |
| s09.md:61 | FIRM | Daily evidence | All eight teaching days lacked their goal-to-exit entries. There was no check on the intermediate learning before day 99. | Field 5 now gives one produced exit, a success and a miss, and a distinct practice task for each day from 91 through 98. |
| s09.md:67 and s09.md:75 | FIRM | Marking and response | The error register and response instructions were blank. A teacher could neither allocate the class's observation time nor group day 101 practice by the missed cue. | Fields 6 and 7 now link six observed errors to repairs, budget the two check rotations, schedule the conduct observations during practice and reserve response for day 101. |
| s09.md:79 and s09.md:87 | FIRM | Safety and access | Day 96 requires an overhead rope swing. The starter named ropes laid flat and gave no way to keep the swing clear of other children or a low ceiling. It also left safety sources blank. | Fields 8 and 10 now specify clearance throughout the arc, separated lanes, one small group at a time, a space-limited rehearsal, the conditions for the real swing and the safety sources still to check. |
| Rendered s09.md:63 and :67 | SOFT | Timing label | Two identical time notes say three minutes without saying that this is per group. The day notes and field 7 resolve it. | Label the generated budget “up to three minutes per group, three groups per check day” and show it once for the pair of days. |

Counts: 9 FIRM, 1 SOFT.

For the layer above: In frame.md unit 9 and the day 99 conduct note in days.csv, use “Carries and places a mat with a partner. On carpet or dry grass without mats, partners check the lane, lay a rope flat together and step clear before anyone jumps.” This preserves the SHAPE.S3.2.7 equipment-handling review. Two shared rendering fixes are also needed: mark ~SHAPE.S1.2.2 and ~SHAPE.S1.2.5 as “used in a new setting, owned in kindergarten units 1 and 2 respectively,” and render cue-words from the frame's “Every later unit” entry and the two skill rows. The progression rows already give the right ownership and model.

For the layers below: none.

Checked:

- Section 9.1 spans days 91 to 101. All 11 displayed rows matched the school day, kind, goal, codes and note in days.csv verbatim. The skill ids, retrieval entries, two end checks, one respond day and shorter path matched the ledger.
- Followed the two grade 1 progression rows one hop through their prerequisites and handoffs. Checked the mid-year sample on days 123 and 124, returns in units 15 and 18, and all five named indicator paraphrases. No new cross-subject dependency or cultural activity appears.
- Checked each teaching-day exit and each end item for its ask, evidence, key, fresh case and placement after instruction. Checked individual baseline and check marks, independent movement and communication access.
- Checked soft surfaces, standing-only fallback, rope clearance, dry-land activity, weather, partner roles, injury guidance and privacy. Conduct remains open on the mat-free path.
- Checked all PE unit fields, including bilingual family directions. Three groups of five per check day receive nine observation minutes: five children × 30 seconds plus 30 seconds changeover per group. The full session totals 30 minutes. The day 91 baseline takes 12 minutes for six groups. The conduct schedule covers 15 pairs during five practice days.
- Initial unitplan.py output for s09.md reported outstanding writer prompts, missing Spanish and a missing goal map. The final run printed PASS for s09.md and no lines for u09 section files. The optional course DEFAULTS.md was absent.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 3 now identify the frame's unit, teach the skill arc and carry it to the later checks.
2. Field 4 now gives a prompt and immediate repair on each retrieval day.
3. Field 5 now supplies the end tasks, observation criteria, examples and accessible response options.
4. Field 5 now maps all eight teaching-day goals to separate practice and exit cases.
5. Fields 6 and 7 now connect marking, error groups and day 101 practice within the allotted minutes.
6. Fields 8 and 10 now give safe setups, access alternatives and source checks. Field 9's required English and Spanish active break is also filled.

unitplan.py check: 0 failures on s09.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:9": {"docs/courses/physical-education-grades-k-to-2/s09.md": "c9fa09779fbe4710"}} -->
