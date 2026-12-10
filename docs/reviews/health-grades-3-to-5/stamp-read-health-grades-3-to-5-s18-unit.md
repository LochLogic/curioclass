STATUS: FAIL
Line: unit health-grades-3-to-5 18

I read “Getting along” in full with its rendered facts, the course frame and scope, days 77 to 79, the named standards and the progression handoffs. The plan teaches and checks the three conflict moves and a kind reply. As found, the self-check covered only one step and the item 7 retry could succeed without using a unit fact. Both are fixed. The frame still assigns two different numbers of students to the same observation day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:75, frame.md:325, s18.md:85 | FIRM | Observation schedule | For a class of 30, the frame's general rule explicitly includes unit 18 and requires 10 observations on day 78 and 20 on day 79. Its unit 18 row, the scope and days.csv require 15 and 15. | In the general frame rule, specify that unit 18 hears half on each day. Keep the unit's 15/15 rotation. |
| s18.md:77, s18.md:91 | FIRM | Valuing retry | Error F and its retry required a reason tied to the case. “Because it's her tower” satisfies that instruction but misses the item 7 criterion, using a unit fact. | Define F as a reason using neither fact. Have the student explain how pausing or checking meaning helps in a fresh case. |
| s18.md:83 | FIRM | Self-check coverage | Both daily records call for students to rate their use of the steps. The directions limited each rating to one step. | On both days, rate use of the conflict steps as a whole and name one next step. |
| s18.md:83 | SOFT | Folded day | “Continue the retry” left open whether the repeated retrieval also occupied day 78's opener. | Say the retry replaces that retrieval when day 76 folds. Clarified on the edited line. |
| s18.md:65 | SOFT | Exit scenario | Two pieces landing on the same square need not create a disagreement. A student has to infer what Kit and Sal disagree about. | Add that Kit thinks the square is taken and Sal thinks both pieces can stay. |
| s18.md:89 | SOFT | Short-period directions | The 45-second turns are stated for day 79. Day 78 gives the same 13-minute station block without restating the shorter turns. | Specify that the 45-second turns apply on both short days. |

Counts: 3 FIRM, 3 SOFT.

For the layer above: In frame.md:75–77, add “In unit 18, hear half the class on each of the two days.” Qualify the one-third rule accordingly. This matches the frame's unit row, scope-and-sequence.md:233–234 and the day 78 and 79 records.

For the layers below: none.

Checked:

- All three printed day rows match days.csv word for word. Section 18.1 owns items 1 to 8. Days 77 and 78 retrieve grade 4 learning, day 79 holds the end-of-unit check, and day 80 returns one missed step at the exit.
- Both owned progression rows, their grade 4 prerequisites, their three grade 6 handoffs, the SEL overlap, the unit 20 leave-out path and the year-end check agree with the unit-specific course records.
- The teaching sequence moves from modeled steps to paired scripts, feedback and unaided practice before the individual observation. Checked each retrieval task, exit and assessment item against its prompt, look-for and two sample answers. Day 79 requires “a valuing item on a character who walks away” and its note requires the reason to use a unit fact. The item 7 scoring rule already does this.
- Checked the two NHES indicators, five HECAT outcomes, the health unit fields and both cited 2021 CDC modules. The modules support the grade-band goals. The course frame supplies the specific pause and say-back routines. [Violence Prevention, pp. V-4 and V-30](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf) and [Mental and Emotional Health, pp. MEH-4 and MEH-32](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_meh.pdf).
- Fictional conflicts, an immediate route to adult help, private case swaps, accessible response choices and the English and Spanish family task keep students' experiences private. Unit 18 is an ordinary unit. Its expert read is pending.
- On the unit-specific schedule, 15 pairs at one minute each fit the 15-minute observation block. On day 79, seven responses at 2.5 minutes plus one paired turn take 18.5 of 23 working minutes per child. Short-period station turns take 11 minutes 15 seconds in a 13-minute block. After-class marking is 30 sheets at 90 seconds, or 45 minutes.
- Before and after the edits, the checker printed `PASS docs/courses/health-grades-3-to-5/s18.md` and no unit 18 section-file line.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Field 6 and field 7 now use the same fact-based criterion as item 7 for error F and the day 80 retry.
2. Field 7 now directs both self-checks to cover the conflict routine and one next step.

unitplan.py check: 0 failures on s18.md. Result after fixes: FAIL. The frame's observation counts still conflict.
<!-- read-hashes {"unit:health-grades-3-to-5:18":{"docs/courses/health-grades-3-to-5/s18.md":"4b692fdbe9c7f48d"}} -->
