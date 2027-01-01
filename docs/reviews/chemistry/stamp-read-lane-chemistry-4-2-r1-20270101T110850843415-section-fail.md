STATUS: FAIL
Line: section chemistry 4.2

## Reader: clock (its own verdict: fail)

I read the section plan, all five pieces, the unit plan and the relevant course rules and data. The section needs a timing fix before the final read. Day 48 gives the teacher enough time to inspect thirty papers but gives the other students too little work during that inspection. The day pages also introduce a separate, repeated timing fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-2.md:145`, `d048.md:50` | FIRM | one-adult | The inspection takes 30 × 10 = 300 seconds. Students have already traced the hydrogen marks in Groups. Even allowing five seconds for each of 24 hydrogen marks across both sides, 30 seconds to file and ten seconds for inspection, a student inspected first has 300 − 120 − 30 − 10 = 140 seconds without work. The last student cannot file until the inspection ends. This also happens when Share is dropped. | Keep the five-minute inspection. Have everyone independently number corresponding hydrogen atoms on both sides, reconstruct the other two group-to-mass links and verify the mass sum. Leave the underlined link visible throughout. File the record during the closing collection. Change both the plan and day page. |
| `docs/courses/chemistry/u04-2.md:79`, `opener.md:11` | SOFT | timing | A secure student has two ten-minute passes comparing equivalent forms of two already answered questions. The second pass particularly risks running out of work once the student has written four equal terms, converted the result and reversed it. The plan gives no further case. | Add an independent sequence to the follow-up sheet. Have secure students generate two different groupings for the same total, write each in ordinary and scientific notation and verify each by reversing it. Supply a check after the attempts. |
| `docs/courses/chemistry/u04-2.md:62` | SOFT | timing | Eight minutes answering plus two collecting and filing consume all 600 seconds of each close. The day pages also require covering displays and handing out thirty slips. Even one second per slip costs 30 seconds. The close can fit if distribution is prepared in advance. | Put each folded half slip under its owner's opaque cover before class. Use 15 seconds to close and uncover, 480 seconds to answer and 105 seconds for collection and filing. State this arrangement on all four pages. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead: none for the section timing finding. Retain the existing 15-minute independent block and the day 48 link chart.

For the layer above: none.

For the layers below: The repeated one-minute scan fault affects days 45, 46, 47 and 48. The day 48 inspection finding above is counted only here.

Checked / not checked:
- Checked the 50-minute periods, thirty students, ten trios, fifteen pairs, individual inspection, readiness repairs, shorter paths, paper handling and the four home schedules.
- Checked the relevant materials, handbacks and item rows against the available source pages.
- The timing estimates use the brief's allowances and the printed directions. They are not classroom measurements.
- Mechanical checks, question quality and other readers' assignments were excluded as directed. No outside source or memory-derived fact was needed for this timing review.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all five supporting pieces, the unit plan and the relevant course and data records. The four exit calculations are correct. Three independent tasks repeat answers from guided work, and one practice key requires particular representations that the student directions do not specify. The section needs revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-2.md:80-81` | FIRM | content | Together establishes that the eight 7 g objects weigh 56 g and the eight 9 g objects weigh 72 g. On your own asks students to compare those very rows again. `groups.md:23-27` retains the completed totals. This breaks `lessons.txt:60`. The doubled molecule count is fresh, but the mass comparison is already answered. | Keep the original comparison in Together. Give the independent comparison five objects of 11 g each and five of 8 g each. Ask which group is heavier and why equal counts do not settle the question. Expect 55 g versus 40 g. Change the sheet and `d045.md:55,106` together. |
| `docs/courses/chemistry/u04-2.md:123-124` | FIRM | content | Groups explicitly links four starting molecules to two resulting molecules. The independent molecular comparison requires that same result in `items.csv:432`. `d047.md:18,46` also gives the answer in the title and the preceding discussion. The backward calculation from 17 g is new, but the keyed molecule comparison can be copied. This breaks `lessons.txt:58,60`. | Retain the independent 17 g calculation. Replace the repeated comparison with a new atom-tracing problem. Ask whether the two H atoms from one starting H₂ molecule could finish in different NH₃ molecules. Require a drawing tracking both atoms and an explanation of why regrouping can change molecule counts while preserving mass. Use a neutral day title and update `masses.md:32` and `s04-P47-4`. |
| `docs/courses/chemistry/u04-2.md:144-145` | FIRM | content | Groups completes the 56 g nitrogen record and asks what evidence could conflict with it. On your own reuses that record and the same challenge. `nitrogen.md:15-25` holds the group's completed links. The keyed example in `items.csv:436`, six H₂ groups representing six moles and 12 g, is already available. Withholding examples of conflicting evidence preserves part of the reasoning, but the required group-to-mass link is supplied. This breaks `lessons.txt:60`. | Keep the 56 g team record. Give an independent record with 84 g N₂ and the same equation and molar masses. Ask for one independently derived group-to-mass link and a conflicting result at fixed inputs. Expect three N₂ groups, nine H₂ groups and six NH₃ groups at mole scale, with 84 g + 18 g = 102 g. Give the independent record its own blank area and use it at home too. |
| `courses/chemistry/u04-2/groups.md:29` | FIRM | key | The sheet asks for two ways to write the count. `items.csv:422` requires the particular pair 12.044 × 10²³ and 1.2044 × 10²⁴. For example, 120.44 × 10²² and 1.2044 × 10²⁴ are also two correct equivalent expressions. The student directions do not specify that one must be the unnormalized doubling product. This breaks `lessons.txt:73,82`. | Print “Show the product before moving the decimal. Then write it in scientific notation. Explain why both expressions count the same molecules.” Use those requirements in `s04-P45-5` and accept equivalent explanations. |
| `data/plans/chemistry/sources.csv:88` | SOFT | content | C4S10 links to PDF page 27. The sulfur dioxide oxidation equation and explanation appear on [page 26](https://homepages.gac.edu/~anienow/CHE-102/Lectures/Chapter%206.pdf#page=26). Page 27 describes subsequent reactions with water. The cited document supports the chemistry. | Change the C4S10 URL fragment from `#page=27` to `#page=26`. |

**Counts:** 4 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s04-P45-5`. Replace the stem with the revised direction above. Set `steps` to “Needed for has it: Double the supplied count, show the product and its normalized scientific notation, and explain the compensating change in the power of ten.”
- `items.csv`, `s04-P47-4`. Retain the backward calculation. Add the atom-tracing question above. Require 14 g N₂ and 3 g H₂, a valid trace of the two selected H atoms into separate ammonia molecules and a conservation explanation. Update the answer and passing sample accordingly.
- `items.csv`, `s04-P48-4`. Specify the independent 84 g nitrogen record. Replace the six-group example in `answer`, `steps` and `samples` with nine H₂ groups representing nine moles and 18 g, or another equivalent correct link. Accept any demonstrated conflict with the fixed inputs.
- `wrongs.csv`, `s04-P48-4`. Change the example to “Nine groups alone establish 9 g.” Retain J.
- `ledger.csv`, add the independent five-object comparison and 84 g nitrogen case under days 45 and 48 respectively. Preserve the guided cases.
- `sources.csv`, C4S10. Correct the page fragment as above.

**For the layer above:**

- `docs/courses/chemistry/s04.md:164-165` still specifies water formation for E47 and carbon oxidation for E48. The section, `items.csv:380-381` and written ledger entries `1792,1794` instead use sulfur trioxide formation and the water-gas shift reaction. The older planned entries remain at `ledger.csv:686,689`. The data kit explicitly permits a case replacement with the stale unit line reported to the lead, and `day.txt:15` directs day writers to retain the existing item rows. The older reactions also overlap earlier work in `u04-1/frames.md:33-35` and `items.csv:104-106`. The lead should resolve the unit-plan discrepancy explicitly. If retaining the written cases, replace U3's E47 and E48 questions and keys with `s04-X47` and `s04-X48` and reconcile the two planned ledger entries. No change to the goals is needed.

**For the layers below:** Carry the four section fixes through the named day pages, home directions and item rows. Additional day findings follow.

**Checked / not checked:**

- Checked all section pieces, including the actual ion grid, folded tables, reaction symbols, blank areas and retained earlier sheets. No separate illustration files are referenced.
- Verified the mole and entity language against [C4S1, the SI mole definition](https://www.bipm.org/en/si-base-units/mole) and [C4S7, formula mass and the mole concept](https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept). Checked rounded masses against [C4S6, abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm).
- Verified the equations and proportional reasoning against [C4S8, balancing equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), [C4S9, reaction stoichiometry](https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry), [C4S10, sulfur trioxide formation](https://homepages.gac.edu/~anienow/CHE-102/Lectures/Chapter%206.pdf#page=26) and [C4S11, water-gas shift](https://www.energy.gov/cmei/fuels/hydrogen-production-natural-gas-reforming).
- The proposed replacement numbers are original arithmetic examples, untested. The anticipated misconceptions are marked from memory in the course records. No factual finding rests on memory.
- Read the course shape. Mechanical checks, timing and general handoffs were left to the other readers as assigned.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and CSV rows, and the adjoining handoffs. The section is not ready for the final read. Two exit cases contradict the unit plan, the day 45 cut removes required work, and three instructional commitments need correction. The four day plans otherwise agree with the written days on their part order, minutes and Show lines.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-2.md:31-35` | FIRM | content | `s04.md:164-165` specifies water formation for E47 and carbon reacting with oxygen for E48. The section substitutes sulfur trioxide formation and the water-gas shift reaction. `items.csv:380-381` follows the substitutions. `ledger.csv:686,689` still reserves the original cases, while rows 1792 and 1794 record different cases as written. The two plans give teachers different questions and keys. | Restore the two unit-plan cases in section field 3, their shape descriptions, the exit rows, keys, samples, wrong answers and written ledger entries. Keep the existing item IDs. Preserve the explanation of coefficient limits on E47 and both inventory and proportional evidence on E48. |
| `u04-2.md:74,80-83` | FIRM | handoff | The named cut is an equivalent-form extension in Together. That five-minute part also carries the second half of the E44 repair, the mole definition, entity distinctions and the count needed for independent work. `d045.md:11,80` names the whole part in the header but expressly preserves all five minutes in the prose. This breaks `voice.txt:9` and `lessons.txt:33,49`. The remaining path is still 5 + 20 + 5 + 10 + 10 = 50 minutes. | Replace the cut with a genuinely removable five-minute activity and show where every displaced commitment runs. Keep both notation passes, the E44 repair and the independent exit. If the specified allocations cannot change, obtain the unit-level scheduling decision described below before claiming a shorter path. |
| `u04-2.md:41` | FIRM | handoff | “Above ten misses” conflicts with `s04.md:172` and `UNIT-PLAN.md:114`, which require more than a third of the class. In a class of 18, seven misses require the whole-class repair under the unit plan but a small group under the section plan. The opener and days already use the correct threshold. | Replace “above ten misses” with “when more than a third of the class are nearly or not yet, counted together.” Keep the other branch for fewer misses. |
| `u04-2.md:39,48,79` | FIRM | lost | `s04.md:40` reserves the second readiness pass for drawing equal groups and multiplying the coefficient while retaining the power. The section and `readiness.md:19` specify written terms only. `d045.md:43` also skips the drawing. The equal-group representation promised for the repair never appears. | In the second ten-minute pass, have students draw four separate groups labeled 2 × 10⁵, write one term below each, then combine the coefficients and retain the common power. Put the drawing instruction on the second fold and in P45-3. |
| `u04-2.md:51,100` | FIRM | handoff | `s04.md:50` requires comparing both orientations when units fail to cancel. The section's day 46 opening triggers that response only when 1.5 kg is missing. A student can arrive at 1.5 kg while writing an invalid factor. The plan's own G repair requires both orientations on the kilogram example before carbon. | Check the written cancellation as well as the number. Compare both kilogram factors whenever either the result or the cancellation is wrong. Carry that condition into `d046.md:35`. |
| `u04-2.md:58,91` | SOFT | other | The tool link leads to `TOOL-ASKS.md`, whose headings at lines 3, 18 and 33 contain no mole-and-balance request. `instruments.csv:81` does list the instrument, and the folded paper route is usable. | Add the missing specification under the existing instrument ID, with the day 44 and 46 uses from `s04.md:116` and the fixed-count reveal from this section. |

**Counts:** 5 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s04-X47` — restore 2H₂ + O₂ → 2H₂O, with 2, 32 and 18 g/mol. Key the ordered ratio 4 g to 32 g to 36 g or an equivalent ratio, with the coefficient explanation. Update `answer`, `steps` and `samples` together.
- `items.csv`, `s04-X48` — restore C + O₂ → CO₂, with 12, 32 and 44 g/mol and the 9 g, 24 g, 33 g report. Key one C and two O atoms on each side, 0.75 mol in each position and the supporting mass equality. Update `answer`, `steps` and `samples` together.
- `wrongs.csv:453`, `s04-X48` — change “all four coefficients” to “all three coefficients” and retain J. The existing X47 J example still fits the restored coefficient pattern.
- `ledger.csv:1792,1794` — reconcile the written cases with the reserved cases at 686 and 689 through the ledger script. Remove the conflicting exit-only designations. Recheck the day-use designations for `sources.csv` C4S10 and C4S11 after restoring the cases.
- `items.csv:420`, `s04-P45-3` — add the four labeled groups to the stem, answer, required evidence and meeting sample.

**For the layer above:** `s04.md:40,187` and `handbacks.csv:95,97,105-106` leave no five-minute dispensable activity on day 45 under the current allocation. The two notation passes take 20 minutes, E44 takes ten guided minutes outside them, independent work takes ten and the exit takes ten. If those allocations must all remain, specify a full-period exception for day 45 or authorize a revised allocation that preserves the readiness and return commitments.

**For the layers below:** Restore the day 44 retry, the missing second attempts, the planned talk and support frame, the class-table handoff, the ammonia drawing and row-cover routine, and the promised evidence check and extension. Details follow. The section faults above are counted only here.

**Checked / not checked:**

- Checked all five pieces, both plans, relevant frame and scope lines, defaults, engine and lesson rules, and the linked chemistry records.
- Checked both verbose day-shape reports. Neither names this section or its days. Eight findings concern other section plans.
- `frame.py check chemistry` returned zero failures. The filtered lesson check stopped because the sandbox provided no usable temporary directory. The read-only course check with printing disabled returned zero failures on all five pieces and four days.
- Print fit was not checked. This was the assigned promises read. Independent timing and question solving belong to the other readers. No outside factual finding or memory-derived finding is used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.2": {"courses/chemistry/u04-2/conversion.md": "4eb1db5cb8601507", "courses/chemistry/u04-2/groups.md": "cd991c7f36b7edd4", "courses/chemistry/u04-2/masses.md": "e465184278f261f8", "courses/chemistry/u04-2/nitrogen.md": "8f472177d11f7694", "courses/chemistry/u04-2/opener.md": "3ef0a96d1356ac3f", "docs/courses/chemistry/u04-2.md": "aa89f2f948d9a20a"}} -->
