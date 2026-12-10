STATUS: FAIL
Line: unit health-grades-3-to-5 8

I read Unit 8, “A plan for a goal,” with its generated facts, frame, scope and sequence, four day rows, progression handoffs, standards and health planning guidance. The four-day sequence takes a fourth grader from a modeled plan to independent planning. As found, the generated facts put one indicator in the wrong year, and four faults affected how the day 34 check could be taken or marked. The four assessment faults are fixed. The generated ownership statement still conflicts with the progression.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:3 (linked facts, line 14) | FIRM | Indicator ownership | The displayed facts say NHES.S1.5.1 begins here and is assessed later. The owner is grade 3's g3-phw-grow-strengths (health.csv:58, frame.md:312). Day 31 retrieves it. The authored explanation at s08.md:16 already gives the correct owner. | Have the shared facts formatter print “revisited here, owned and assessed in grade 3, unit 5” for ~NHES.S1.5.1. Keep the later-owner description for ~NHES.S7.5.2. |
| s08.md:40 | FIRM | Private assessment evidence | A student could show a personal plan privately and keep it. The teacher then had no copy to mark after class. The schedule reserved no individual scoring time during the check. | Let students choose the character or shareable steps before writing. Collect one check sheet on either route and let students keep their personal notes. |
| s08.md:44, 49 | FIRM | Prompt and key | Item 1 required a purpose for full credit, but the prompt asked only for a plan and the passing sample restated the rest goal. | Ask for a plan showing why the goal matters. In the passing sample, Ari wants the quiet break to unwind after the busy club. |
| s08.md:60 | FIRM | Wrong-answer diagnosis | Five more minutes leaves the child at 40 minutes. That answer alone does not show error E, which means treating one short bout as the whole daily target. | Keep the correct key of at least 25 more minutes. Make the error sample say the 15-minute walk by itself meets the day's need. |
| s08.md:61 | FIRM | Unseen valuing case | Item 8 returned to Jules from item 5. The same water break and sweat explanation earned both marks without a new decision for the character. | Give Mae one place to mark on a map for younger buddies. Score the fact that explains why the place would help them. |
| s08.md:35 | SOFT | Retrieval wording | The opener asks who might help Kit. The teacher listens for a reason the arrangement fits. | Ask “What arrangement would work for Kit, and why?” |

Counts: 5 FIRM, 1 SOFT.

For the layer above: Correct the shared generated label for ~NHES.S1.5.1 to identify grade 3, Unit 5 as the earlier owner. The frame, scope and progression already place it correctly.
For the layers below: none.

Checked:

- Compared every day-list cell for days 31 to 34 against days.csv, word for word. All four match. Section 8.1 owns all eight assessment items. Days 31 to 33 have retrieval openers and day 34 is the only assessed day.
- Traced the three grade 4 skills back to grade 3 units 1 and 5 and forward to grade 5 unit 15. Checked the SEL unit 8 and PE unit 9 handoffs, the day 44 and 59 checks, and response on days 45 and 60.
- Followed the model on day 31, partner feedback on day 32, card withdrawal on day 33 and unaided check on day 34. Checked all three exits and eight assessment prompts against their goals, look-fors and paired samples. The day 34 ledger goal calls for the plan to be “scored on the plan steps”; its note calls for “one valuing item scored on whether the reason uses a unit fact.” Both requirements remain in the revised check.
- Checked the four named NHES codes and six HECAT outcomes. Verified the activity figure for ages 6 to 17, the warm-up and cool-down reasons, and the guidance on hydration and pain against the dated sources in field 10. [CDC, 2025](https://www.cdc.gov/physical-activity-basics/guidelines/children.html), [American Heart Association, 2024](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down), [American Academy of Pediatrics, 2023](https://www.healthychildren.org/English/health-issues/injuries-emergencies/sports-injuries/Pages/Sports-Injuries-Treatment.aspx).
- Checked the three objectives, two private self-checks, safe-list goals, optional and seated movement, water, clear space, help from an adult, private marking and the bilingual home task. Unit 8 is a core unit and assumes no sensitive unit. No course DEFAULTS.md is present.
- Each session totals 30 minutes. Day 33 includes five minutes for cleanup. On day 34, 30 students work concurrently: 2 minutes to start, 8 for the plan, 4 for the block, 10 for five facts-in-use responses, 3 for valuing and 3 to check and collect. Marking takes an estimated 30 × 3 = 90 minutes after class. The day 35 exit reserves five minutes for one repair.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now gives the teacher one scorable sheet for each student while keeping personal notes private.
2. Field 5 item 1 and its passing sample both make the purpose of the goal explicit.
3. Field 5 item 7 now shows the exact misconception recorded under E.
4. Field 5 item 8 now asks for a reasoned choice in a fresh case.

unitplan.py check: 0 failures on s08.md. The command printed `PASS docs/courses/health-grades-3-to-5/s08.md` and no u08 section lines. Result after fixes: FAIL. The linked facts still assign NHES.S1.5.1 to a later owner.
<!-- read-hashes {"unit:health-grades-3-to-5:8": {"docs/courses/health-grades-3-to-5/s08.md": "4d232ec6be3751ae"}} -->
