STATUS: FAIL
Line: section english-language-arts-grade-7 4.5

I read the complete section plan, all five nondaily pieces, the complete Unit 4 plan, the relevant course rules, source texts, earlier teaching and ledger rows. The assessment sequence is coherent, and the cold reading and media tasks have identifiable teaching behind them. The section needs revision before Claude's final read. The seminar checks the wrong evidence, two repair routes repeat earlier tasks, and the response allocation loses six minutes of targeted repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-5.md:133` | FIRM | engine | `ENGINES.md:97` requires the seminar's written claim to be collected or scanned. The plan scans two location numbers while students are still composing claims. A student with two correct numbers and no claim passes this check. This breaks I2 in substance. | Have everyone write a short claim beside the two locations before the scan. Keep one minute for coaching, one for the claim and locations, 150 seconds for 30 five-second scans of the claim and citations, and 30 seconds for correction. Have students check their returned language work during the scan. Carry this change into `d104.md:39`. |
| `u04-5.md:212-216`, `routes.md:33` | FIRM | content | The fresh repair requirement in `opener.md:24` and `ENGINES.md:108` fails for M and R. Day 103's `s04-P103-8` already asks about explaining entry under Pike 3 and a settled foreigner's voting eligibility. `s04-P103-9` already asks for the clerk's role in Moss 4 and whether growing up nearby and reaching eighteen establish eligibility. Day 108 repeats these same decisions, including the independent dictation explanation and boy's eligibility test. The students needing the retry can have solved both already. | Give M two different exchanges, such as explaining Pike 8's practice budget and Moss 7's public record to a novice. Give R two different applications, such as whether an enslaved resident gains a vote by living near the hill and whether a citizen mother can vote because her standing counts toward her son's enrollment. Require the relevant boundary and a source location. Update the student language line, route, plan, items and samples together. |
| `u04-5.md:212-214` | FIRM | timing | `s04.md:305` reserves 16 minutes for one targeted repair. The five-minute contrast plus eleven-minute transfer appears to preserve it, but six transfer minutes are assigned to eight general vocabulary entries and four civic explanations for everyone. Only 5 + (11 − 6) = 10 minutes address the assigned component. The full day has 15 reading + 3 word-part + 4 rereading + 5 returns + 10 targeted repair + 6 general vocabulary + 7 exit = 50. Restoring the promised repair without changing another task requires 56 minutes. The separate language work remains compulsory even for media, grammar and discussion repairs. | Restore the full 16 minutes for one component. Make any vocabulary work occupying those minutes serve the assigned repair itself. Where the eight-word cycle cannot be integrated honestly, obtain the unit-level scheduling change described below. Preserve the reading, feedback and exit allocations. |
| `u04-5.md:110`, `:216`, `routes.md:41` | SOFT | other | The plan applies the 400-word limit to each printed face. `DEFAULTS.md:7` and `LESSON-DAY.md:21` apply it to everything a student must read independently across the day, except long class texts governed by reading minutes. This distinction matters particularly on day 108. | Replace the per-face instruction with the cumulative rule. Identify which common directions the teacher reads aloud and count the longest assigned route with all its sheets and slip. See the day 108 finding below. |
| `u04-5.md:240` | SOFT | content | The plan says the assessment texts still need text records. All three now have written manuscripts, `ela-texts.csv` entries and `sources.csv` records. Actual recordings and film remain pending. | State that the appeal pair, model scene and agenda editorial are registered and written. Retain the production, accessibility and playback verification requirements. |
| `u04-5.md:99` | SOFT | content | The categorical claim that “will only read the names” limits the action is stronger than `errors.csv:119`. Placement can leave the intended focus unclear. The day 103 model correctly makes that distinction. | Use the register's distinction between potentially ambiguous placement and placing *only* immediately before the intended restricted group. |

Counts: 3 FIRM, 3 SOFT.

**Data fixes for the lead**

- `items.csv`, `s04-P108-3` and `s04-P108-4`, lines 607-608. Replace the M and R portions of `answer`, `samples` and `text_ref` with the new paired and independent cases. For the proposed M cases, accept a rehearsal with an invented budget before handling real funds and a published answer that voters can later compare with conduct. For R, use Ames 8 for both distinct exclusions. Preserve the existing IDs, general stems, acceptance of equivalent responses and separate error routing.
- `ledger.csv:1330-1332`. Remove the outdated assertion that registration is pending. Record the written text IDs and retain pending media production for the two day 106 texts.
- No changes to `days.csv`, `parts.csv` or `handbacks.csv` are needed for the seminar correction.

**For the layer above**

- `s04.md:18-26,268,305` requires all eight Week 22 words to receive inference, verification and use on day 108 while reserving the complete 50 minutes for other named work. The current implementation takes six minutes from targeted repair. Specify where the eight applications fit without reducing that repair. If they cannot be embedded in the different assigned routes, move a defined portion of the cycle to an earlier unassessed teaching day, replacing an equal amount of duplicate practice there. Update the affected weekly schedule and word rows together. Preserve day 108's separate three-minute *demo-* work.
- `s04.md:207-213` still describes the original manuscripts as unavailable. Update the production inventory against the written text records while keeping the outstanding film and audio work explicit.

**For the layers below**

- Apply the seminar, fresh-case and response-allocation corrections to days 104 and 108. The days report identifies the independent reading-load fault and additional implementation issues. Shared faults are counted once above.

**Checked / not checked**

- Read `lessons.txt` first, followed by the section, pieces, days, unit plan, applicable frame and scope lines, defaults, engine rules, lesson and section specifications, and relevant course data.
- Checked the two exit cards, publication index, opener and repair routes against the item rows, source passages and earlier tasks. The assessment ownership and answer restrictions agree with the unit plan.
- Verified the appeal, five accusers, enslavement penalty and appointment distinctions against [Aristotle, The Athenian Constitution, sections 42-43](https://classics.mit.edu/Aristotle/athenian_const.2.2.html). Verified the distinction between women's citizen standing and political participation against [Christopher Blackwell, Athenian Democracy, an Overview, pages 5-6](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf).
- The anticipated errors are expressly identified as memory-based in the course register. Timing estimates are planning estimates, untested with a class. No independent factual finding here rests on memory.
- `dayshape.py shape` and both verbose reports completed. No finding names this section or its five days. `frame.py check english-language-arts-grade-7` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox supplied no usable temporary directory. The supplemental section-only `lesson_course.py` check with printing disabled returned zero failures across the five days and five pieces.
- Actual audio, film, rendered print sides and classroom performance were not verified. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:4.5": {"courses/english-language-arts-grade-7/u04-5/e104.md": "aa18485bbae8fa55", "courses/english-language-arts-grade-7/u04-5/e108.md": "e5e32d961ee7b8df", "courses/english-language-arts-grade-7/u04-5/index.md": "58e522520673bd95", "courses/english-language-arts-grade-7/u04-5/opener.md": "12957fd361985ba8", "courses/english-language-arts-grade-7/u04-5/routes.md": "40ef6415a4de6e5e", "docs/courses/english-language-arts-grade-7/u04-5.md": "50e6e831a5716bad"}} -->
