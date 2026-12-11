STATUS: FAIL
Line: unit health-grades-3-to-5 10

I read unit 10 in full, including its generated facts, against the frame, scope and sequence, day rows, progression handoffs and health planning requirements. As found, the mechanical check passed, but the rendered standards reversed two grade handoffs, two directions restricted access to the assessment, the short schedule lost a rehearsal, and the source record omitted the required grade-band match. The locations in the table are from the plan as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:6 (rendered field 2) | FIRM | Standards ownership | The generated text says NHES.S4.5.1 and NHES.S3.5.1 begin here and are owned and assessed later. The frame assigns them to grade 3 units 4 and 3 respectively, and the authored text at line 10 agrees. | In the shared facts renderer, use the owning unit to label each as previously taught and practiced here. Reserve “begun here” for an indicator owned later. |
| s10.md:40, 75 | FIRM | Assessment access | Item 5 tells everyone to show the emergency response on paper. The station directions also require the first ten children to answer item 1 on paper. The day 43 row permits writing, pointing or responding with an adult on every item. | Remove “On paper” from item 5 and let the previously observed ten use their chosen mode at their seats for item 1. Keep the same look-fors. |
| s10.md:72–75 | FIRM | Short-path timing | The scope folds day 41 into days 40 and 42 in a short year. Day 42 already uses all 30 minutes (4 + 6 + 5 + 9 + 3 + 3). Adding the required five-minute listening rehearsal takes 35. The 30-minute check also gives no way to remove a scenario card for a 20-minute period while retaining both communication performances. | Allocate five existing pair minutes to the ask on day 40. Rebudget day 42 to include five minutes for listening, both roles and the hurt-friend script. For the shorter check, use one case for two separately scored performances and keep the facts and valuing items. |
| s10.md:98–100 | FIRM | Source match | Field 10 credits HECAT 2021 generally. It never records how the grades 3 to 5 module expectations match this unit's actions, as required by health STANDARD section 1 and the scope's source instructions. | Identify the two MEH expectations for asking and offering support, the safety expectations for injury and getting help, and the two grade-band tables consulted. |
| s10.md:55 | SOFT | Exit evidence | Ren can earn full credit by telling an adult and naming a worry sign. The answer gives little evidence of day 40's choice of a calming tool. | Ask for one line Ren could say to an adult explaining which calming action might help and why. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: The frame, scope, days.csv and progression agree on ownership. In the shared facts renderer, label NHES.S4.5.1 as practiced here after grade 3 unit 4, and NHES.S3.5.1 as practiced here after grade 3 unit 3. Re-render unit 10 before rereading it.

For the layers below: none.

Checked:

- All four day-list rows matched days.csv word for word across day, school day, kind, goal, codes and note. Section 10.1 owns days 40 to 43 and all six end items. Day 40 retrieves both grade 3 rows. Day 43 is the end assessment.
- Checked the three grade 4 skills, both incoming rows, four outgoing rows, the SEL handoffs, the carried spoken record on day 44 and the day 45 response to the mid-year check. Checked the three named NHES indicators and three HECAT behavior outcomes.
- Solved the three exits and six check items against the teaching cases, scoring criteria, samples and error letters. Checked the ask and listening rehearsals, withdrawal of the ask card, both private self-checks, accessible response modes and the valuing item scored on its reason.
- Checked fictional scenes, paper-phone practice, the adult disclosure route, the family contact and the English and Spanish home task. Unit 10 can run if units 13 and 14 are omitted.
- For 30 children, the day 42 teacher record takes 5 pairs × 90 seconds plus 90 seconds to move, or 9 minutes. On day 43, the remaining 10 pairs take 15 of 22 individual-work minutes. The short-year day 42 totals 30 minutes. The 20-minute check leaves 18 minutes for concurrent individual work and stations. Marking is budgeted separately at 60 minutes. The day 43 retry is counted once at the day 44 exit.
- Checked the dated stress-sign, coping and emergency-report references. The module tables support asking for help, giving support and seeking help for injury. [Helping Children Handle Stress](https://www.healthychildren.org/English/healthy-living/emotional-wellness/Pages/Helping-Children-Handle-Stress.aspx), [Why Kids Act Out](https://www.healthychildren.org/English/healthy-living/emotional-wellness/Building-Resilience/Pages/why-kids-act-out-tips-to-help-your-child-cope-with-stress.aspx), [Calling 911](https://www.911.gov/calling-911/), [HECAT Mental and Emotional Health](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_meh.pdf), [HECAT Safety](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_s.pdf).
- Before and after the fixes, the relevant unitplan.py output was `PASS docs/courses/health-grades-3-to-5/s10.md`. No output line named a unit 10 section file.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Fields 5 and 7 now let students show the same emergency response and ask using their chosen response mode.
2. Fields 5 and 7 now fit both short schedules. The short-year version retains both private self-checks, the family contact and the independent ask record. The short-period check retains all six scored responses.
3. Field 10 now names the grades 3 to 5 expectations and links their source tables. The local emergency-plan comparison remains assigned to the safety read.

unitplan.py check: 0 failures on s10.md. Result after fixes: FAIL. A fresh render still places both grade 3 indicators later.

<!-- read-hashes {"unit:health-grades-3-to-5:10": {"docs/courses/health-grades-3-to-5/s10.md": "0bf4f927763bd001"}} -->
