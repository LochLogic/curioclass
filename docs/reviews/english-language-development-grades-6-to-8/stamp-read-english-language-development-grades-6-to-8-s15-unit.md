STATUS: PASS
Line: unit english-language-development-grades-6-to-8 15

I read s15.md in full, both as stored and with its data, against the band frame, scope and sequence, 13 day rows, two ELD skills and their adjacent handoffs, the three named standard ids, the ELD rubric, lens, approach, unit fields, course defaults and read rules. As found, the plan failed. Its calendar was intact, but 21 writer placeholders left the teaching, checks and response incomplete. The table uses original file lines and groups related omissions by the fault they caused.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:73-83 | FIRM | Safety and access | No runnable materials or instructions for handling the science records, home languages, personal disclosures or health topics. The family note and source record were blank. | Specify the paper set, require model data only, treat farmers as experts, protect language and privacy, and supply both family notes and source checks. |
| s15.md:39-53 | FIRM | End-of-unit assessment | Days 289 and 290 had no actual record, items, keys, samples, accommodations or interview allocation. Both science rows also said “begun here” despite unit 7. | Use three independent comparisons from one new pond record in 15.1. Give a key, error links and paired samples per item and entry point. Schedule 15 speakers each day. Identify unit 7 as the earlier use and unit 21 as owner. |
| s15.md:1-22 | FIRM | Teaching sequence | A generic title and empty fields left no route from either science host or the prior forms to independent argument at three entry points. | Restore the frame title, host and minutes. Model the reasoning link, build then release the argument, withdraw supports on the named days and supply the handoffs and host note. |
| s15.md:26-35 | FIRM | Retrieval | Only the day 285 host was listed in the written task table, without a prompt. No student could attempt the three required retrievals as written. | Add a fossil reply on 280, a comparison of plans on 283 and a systems handoff on 285, with evidence and a modeled retry for each. |
| s15.md:55 | FIRM | Daily evidence | No goal map or transfer cases connected the ten teaching days to observable language. | Map each verb to a distinct practice and exit. Supply one new case, look-fors and contrasting answers per day. |
| s15.md:59-69 | FIRM | Response | No error descriptions, explanations or remedies existed to route the paper evidence into day 291. | Link errors A to G to one move each. Separate live and after-class marking from four eight-minute rounds, partner rehearsal and an independent retry. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: Confirm exact science records, rights and the host health note. Before inserting the pond case in student materials, check for prior use across docs/ and data/, including section plans and items.csv. The cold read checked distinctness within this unit only.

Late leans

None in unit 15.

Checked:

- The full day list matched all six printed columns of days.csv word for word. Section 15.1 has days 279 to 291, two Understanding, one Fluency, seven Application, two Check and one Respond. No readiness or mid-unit assessment. No tool column or required device.
- The frame and scope place g7-sc-argue here and g7-si-inform as review. The science ids are carried. The grade 7 year-end check samples data interpretation and writing. The next-grade retrievals are in units 18 and 21.
- Verified the pond key from both sites for each item. Beetles fell only at the inlet, minnows fell at both sites, and snails rose at the inlet and held steady at the dock. Each answer needs evidence beyond a name or choice. Checked all nine pairs of level-specific samples.
- For 30 students, teaching takes 10 + 8 + 10 + 12 + 5 = 45 minutes. Day 289 takes 3 + 9 + 30 + 3 = 45. Day 290 takes 5 + 32 + 8 = 45. Each day's 15 × 2 minutes includes the switch. On 290 the interviews overlap writing, leaving each interrupted writer 30 minutes. Outside marking takes 15 + 60 = 75 minutes. Day 291 takes 4 + 4 × 8 + 5 + 4 = 45.
- Initial unitplan.py check output for s15.md used rendered lines 27, 28, 29, 30 and 33 for TODO(writer), line 34 for 16 more, and line 123 for missing Spanish. It reported FAIL s15.md (7) and FAIL exit-kind for the missing goal map. No u15-*.md lines. Final output was PASS docs/courses/english-language-development-grades-6-to-8/s15.md.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 to 10, lines 140 to 162, now specify print materials, safe participation, language access, the bilingual family note and source limits.
2. Field 5, lines 49 to 85, now contains the pond record, interpretive, talk and writing tasks, responses at all entry points, timing and access.
3. Header and fields 2 and 3, lines 1 to 37, now connect the science hosts, model, support withdrawal, grade transitions and year-end check.
4. Field 4, lines 39 to 47, now provides all three retrievals and repairs.
5. Field 5, lines 87 to 115, now pairs the ten teaching goals with distinct practice and exit cases.
6. Fields 6 and 7, lines 117 to 138, now route the evidence to specific repairs and budget response separately.

unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.
<!-- read-hashes {"unit:english-language-development-grades-6-to-8:15": {"docs/courses/english-language-development-grades-6-to-8/s15.md": "d2dfda73f171b826"}} -->
