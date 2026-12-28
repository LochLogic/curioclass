STATUS: FAIL
Line: section math-grade-6 5.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine accompanying pieces, the unit plan, the applicable course rules and the relevant data rows. I traced the assessment and response schedules for one adult and 30 students. The shorter schedule removes required assessment and response time, the missing-paper branch leaves the class without work, and the final scoring allocation is insufficient.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:93,102,113,123,134,146` | FIRM | timing | The 45-minute routes implemented on days 93–95 drop Share and retain the unrelated opening. `scope-and-sequence.md:139–143` explicitly preserves the 45-minute assessment or response core. Day 93 retains 34 + 6 = 40 product minutes instead of 45. Day 94 retains 10 + 13 + 17 = 40 minutes without its five marking minutes. Day 95 retains 5 + 10 + 15 + 10 = 40 response minutes instead of 45. The missing five minutes are required by `s05.md:46,51,54,99–100`. | Distinguish a scheduled 45-minute period from an unexpected delay. On the scheduled short path omit the unrelated opening and retain all five Share minutes on each day. Preposition assessment papers and keep E92 securely filed through both sittings. Confirm day 95 groups during preparation. Change the three corresponding Shorter or longer paragraphs. |
| `u05-4.md:123` | FIRM | one-adult | When any assessment attempt is outstanding, the teacher withholds the key and uses private notes. Both student activities depend on the withheld display. This removes 120 seconds of comparison and 180 seconds of reporting, leaving up to 300 seconds without assigned student work. The same branch appears in `d094.md:53`. | Give the class a five-minute private alternative using the existing answer lists. Allow two minutes to estimate the sizes of their results and three to identify and explain two results they would check again. Keep all keys hidden. The teacher uses the same five minutes for grouping. |
| `u05-4.md:131–132,153` and `u05-1/record.md:16–43` | FIRM | timing | The plan allows 60 seconds per revised record. The record contains 22 accuracy and independent-method ratings, a sketch rating, 16 decision ratings and six additional checks. Even reading the 11 written algorithms and three separate multiplication checks at five seconds each takes 14 × 5 × 30 = 2,100 seconds, or 35 minutes, before examining the sketch, estimates, reasons, units, recording judgments or filing. Adding the separately budgeted ten minutes for retries already exceeds the stated 40 minutes. The same allocation appears in `d095.md:105–107`. | Budget three minutes per complete revised record, 90 minutes for 30, plus ten minutes for retry sorting. Use separate marking sessions if needed. Preserve every rating and the single final scoring decision. Update the section and day marking estimates together with the unit allocation identified below. |

**Counts:** 3 FIRM, 0 SOFT.

**Data fixes for the lead:** none. Preserve the full-period allocations in `days.csv`. The scheduled shorter-period exception is already established in the scope and sequence.

**For the layer above:** `docs/courses/math-grade-6/s05.md:99` allows 30 minutes after revisions to score the complete records. Replace that allowance with 90 minutes for 30 complete records, plus ten minutes for separate retry sorting. The current 30-minute allocation fails even the limited 35-minute calculation above. The proposed replacement is a planning estimate, untested.

**For the layers below:** Apply the three shared fixes to `d093.md:70`, `d094.md:53,70` and `d095.md:10–11,97,105–107`. The separate classroom scan and materials findings appear in the days report.

**Checked / not checked:**

- Checked the full and shortened schedules, independent sittings, repair routes, missing-work arrangements, paper quantities and marking workload.
- Checked the five-minute feedback allocation against the three incoming `handbacks.csv` rows.
- Checked the section pieces and the retained Algorithm record against their classroom uses.
- No physical safety fault found. The measurements, inventory and cutting contexts require written calculations only.
- Mechanical checks, question quality, keys and other hand-off judgments were left to the assigned readers.
- Timing is a desk simulation using the brief's minimum reading times. No classroom trial or outside source was used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: pass)

I read the complete section plan, opener, short numerical key, four repair routes and six retry masters against the unit plan and relevant course records. The questions and numerical answers agree with the planned mathematics. The repair sheet presents worked contrasts for tracing, and the separate retry masters preserve independent calculation. One repeated story originates in the unit plan and is referred upward.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| | | | No section-level findings. | |

Counts: 0 FIRM, 0 SOFT

Data fixes for the lead: none

For the layer above: `docs/courses/math-grade-6/s05.md:147,150` uses the same story for E90b and E95f, sharing centimeters equally among projects without waste. `UNIT-PLAN.md:98-106` reserves stories as well as numbers. The earlier answer cannot supply the new result, so this is not a copyable-answer failure. Change E95f to “Invented for practice. A track 42,773 centimeters long has 84 equal sections. What is the exact length of each section?” Retain the algorithm, explanation and answer. Carry the approved change into `u05-4.md:55`, `items.csv` row `s05-X95f` and the corresponding ledger entry.

For the layers below: Two SOFT key clarifications on days 94 and 95, detailed below.

Checked / not checked:

- Independently calculated all six short-key results, nine repair contrasts and six retry answers.
- Checked the assessment reservations, earlier examples, student-facing pieces, answer visibility and independent retry separation.
- Verified `source-map.csv:85` against [Illustrative Mathematics, Grade 6, Unit 5, Lesson 14](https://im.kendallhunt.com/MS/teachers/1/5/14/preparation.html). The measurement application and operation-choice structure are supported. The particular quantities are original practice cases.
- Error predictions A through I are explicitly identified as from memory in `errors.csv:58-66`. Their arithmetic was independently checked.
- Mechanical checks, timing and handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read `u05-4.md` in full, its opener, short key, four-route sheet and six retry masters against the unit plan, course rules, relevant ledger rows and neighboring sections. The assessment sequence and individual repair examples agree with the intended mathematics. One incoming hand-off is lost. The section does not explicitly pick up the unresolved needs that all three preceding sections reserved for day 95.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:15,142-145` | FIRM | handoff | `u05-1/opener.md:18`, `u05-2/opener.md:16` and `u05-3/opener.md:16` explicitly reserve unresolved needs for day 95. The receiving plan names E92 and the two assessments as the evidence for forming groups. It never retrieves the earlier persistent needs. A student whose earlier difficulty remains flagged but does not appear on these papers can be assigned verification instead. | Add the earlier unresolved A through I flags to the records reviewed before day 95. Use the first five-minute round for the priority unresolved step and the second for another distinct need or verification. Carry further flagged steps into individual revision. Mirror this in `d095.md:28,34,42,55,59`. |
| `u05-4.md:49-54` | SOFT | handoff | The retry descriptions give wrong samples for C, G and E but leave the alternative D, H and I errors implicit. `wrongs.csv:840,842,844` supplies those additional wrong answers for the same cards. The correction routes exist, so this does not lose a repair. | Add the three alternative wrong samples beside their respective retry descriptions, with their error letters and the matching contrast from field 4. |
| `u05-4.md:93,102,113,123,134,146` | SOFT | other | The plan names Share as the first late-class cut without distinguishing that contingency from the course's planned 45-minute calendar. The day pages apply the cut to that calendar, reported below. | State that `drop_first` applies to an unexpected delay. Specify separately that scheduled 45-minute assessment and response periods omit unrelated opening practice and retain the full core. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none for the section findings.

For the layer above: none.

For the layers below: Carry the unresolved needs into day 95 as specified above. The days report also identifies the shortened-calendar conflict, the missing home hand-off and a materials discrepancy.

Checked / not checked:
- Checked the full unit plan, relevant frame and scope rules, defaults, engine and lesson rules, section fields, all nine pieces and the relevant course ledger rows.
- Traced P1, P2, S1 through S6 and all six E95 variants through their item references, written records and repair routes. Checked the day 96 receiving plan.
- Both verbose engine reports returned zero engine faults. The scoped lesson check returned zero failures on the nine pieces.
- The full lesson check stopped because the sandbox supplied no writable temporary directory. The fallback frame check returned zero failures. Printed page fit was not checked.
- This read covers promises and mechanical agreement. Independent timing and question-quality judgments belong to the other readers. No outside source was required for the hand-off findings. The unit's error predictions are identified as from memory in its own register.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:5.4": {"courses/math-grade-6/u05-4/key-94.md": "20e7308091f0984b", "courses/math-grade-6/u05-4/opener.md": "da6aa96dc8f69be6", "courses/math-grade-6/u05-4/retry-1.md": "0c436bd5cb9624f2", "courses/math-grade-6/u05-4/retry-2.md": "fc4eb03b57e5457e", "courses/math-grade-6/u05-4/retry-3.md": "052ed5dc5b4d6192", "courses/math-grade-6/u05-4/retry-4.md": "751505a5dd154ad7", "courses/math-grade-6/u05-4/retry-5.md": "5a2156ea37e9d695", "courses/math-grade-6/u05-4/retry-6.md": "11dcbfb96bf07d97", "courses/math-grade-6/u05-4/routes.md": "4d95430af8125a19", "docs/courses/math-grade-6/u05-4.md": "1b420f6d67330015"}} -->
