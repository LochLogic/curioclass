STATUS: FAIL  
Line: section english-language-arts-grade-7 4.2

I read the complete section plan, all six pieces, the three days, the complete unit plan, the relevant course rules, source texts and ledger rows. The section has a coherent progression from sound to film to recorded argument. The three exits use fresh material and the repair sequence is specific. The principal fault is that the section reallocates instructional minutes explicitly assigned by the unit plan without reconciling the two schedules. The missing media are acknowledged production dependencies.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-2.md:70-72,94-96,117-119,138-141 | FIRM | timing | Unit plan `s04.md:290-292` assigns 12 minutes of playback and 12 of paired annotation on days 93 and 94. Day 93 actually allows 5 for playback and 6.5 + 5 = 11.5 for paired work. Day 94 allows 5 for playback and 1.5 + 2 + 1 + 5 = 9.5 for paired work. Day 95 assigns 5 minutes of modeling and 8 of listening, annotation and checking, against the unit's 8 and 12. The missing 7 minutes on day 95 fund the repair and retry. The section reaches 50 minutes by changing the allocation above it. | Reconcile U6 with the engine and the required repairs before signing the section. Retain the 12-minute solo block, its 10 genuine individual minutes, the full anchor presentations, and the private rereading. Send the proposed revised allocations below to the lead. Do not silently restore the old paired minutes by cutting individual work. |
| u04-2.md:76,137-140 | SOFT | content | “Preview four weekly words daily” promises another four-word cycle on day 95. The actual day reviews sentence stress, delivery, pause and pace. Only delivery belongs to the week 19 list. The unit assigns the eight weekly words to days 93 and 94. | Replace the general instruction with “Preview four weekly words on day 93 and the other four on day 94. On day 95 review delivery, sentence stress, pause and pace beside Pike's words.” |
| u04-2.md:148; items.csv:561 | SOFT | content | “Who loses the light?” presupposes a loss that the text does not establish. The key correctly recognizes that Meles loses shade and gains light. The student page cautions readers to check the assumption, which keeps the task answerable. | Ask “Does anyone lose the light? Trace the change in shade as the stranger moves.” Keep the existing evidence requirement and acceptance of supported observations from the actual film. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s04-P94-2`, `stem` → `Does anyone lose the light? Trace the change in shade as the stranger moves.`
- `sources.csv`, `g7-u4-src04` and `g7-u4-src05`, add `93` to `days`. Day 93 uses Jowett 2.37 directly. The reading's own day list in `texts/g7-u4-04.md:10` also needs day 93.
- Retain the existing `days.csv` goals and `handbacks.csv` repair allocations.

For the layer above:

- `s04.md:290-292`. The lead should reconcile the old U6 allocations with the engine. The current unit totals leave only five individual minutes on days 93 and 94. Even before allowing a teacher model and joint check, that is five below the ten-minute individual floor. The proposed replacement for each full day is 4 opening + 5 vocabulary + 8 teaching + 12 Together + 12 individual block + 5 Partners + 4 exit = 50. Specify the actual playback, guided checking and partner subdivisions from `u04-2.md:94,117,139`. On day 95 distinguish five minutes of teacher modeling from three minutes of student explanation within teaching. Preserve the 13 minutes of portrayal work and four minutes of private rereading.
- `DEFAULTS.md:13` prohibits invented exit cards, while `s04.md:244,254-256` explicitly commissions these three fresh media cards. The items correctly carry `needs_text=no`. Resolve this course-level conflict by explicitly permitting the unit's registered fresh media stimuli, or identify replacement reserved passages and commission matching versions. Do not change the three exits locally while the governing instructions disagree.

For the layers below:

- Day 96 is unwritten. Its existing section plan `u04-3.md:60,98-102` receives the listening slip but provides only a general wording repair during drafting. It omits the B repair, the specified Pike 6 and 7 comparison, and the recorded Pike 8 retry promised by `u04-2.md:52` and `handbacks.csv:183`. Revise that receiving block to carry both branches, their minute-five checks and the conditional minutes-six-and-seven retry. Keep the seminar cue separate.
- The day-level refinements are listed in the days report.

Checked / not checked:

- Read the kit lessons first, then the complete section and pieces, unit plan, relevant course rules, engine requirements and section data. Checked the neighboring hand-offs.
- Both verbose day-shape reports returned no line against this section or its three days. `frame.py check english-language-arts-grade-7` returned zero failures.
- The filtered full lesson check stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py` check with printing disabled returned zero failures for all nine files.
- Checked the historical limits against [Thucydides 2.37](https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0003.tlg001.1st1K-eng1/chapter:2.37/) and [The Athenian Constitution, sections 42 and 43](https://classics.mit.edu/Aristotle/athenian_const.2.2.html). The first supports limiting the justice claim to private disputes. The second supports the military-officer exception and the opener's statement about enslavement. The [Jowett scan](https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/ldpd_7914460_001/pages/ldpd_7914460_001_000001141.html) was inaccessible in the web tool, so I could verify the meaning independently but not the exact edition against that scan.
- The anticipated misconceptions are marked from memory in the plan and error register. No classroom outcomes were assumed.
- Actual recordings, film, stills, captions, printed fit and playback timing remain unverified. The plan explicitly identifies those production dependencies.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:4.2": {"courses/english-language-arts-grade-7/u04-2/e93.md": "58ff5b47aa270e77", "courses/english-language-arts-grade-7/u04-2/e94.md": "55dd7fa0ee506d2b", "courses/english-language-arts-grade-7/u04-2/e95.md": "7293bb1552a1ebd5", "courses/english-language-arts-grade-7/u04-2/media.md": "2f1204773475f44b", "courses/english-language-arts-grade-7/u04-2/opener.md": "bf4357ded268e52e", "courses/english-language-arts-grade-7/u04-2/shots.md": "5b3ad98bcba9e901", "docs/courses/english-language-arts-grade-7/u04-2.md": "aa25f0eefcdf66be"}} -->
