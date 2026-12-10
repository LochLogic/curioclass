STATUS: PASS
Line: unit english-language-development-grades-k-to-2 19

I read the full unit 19 plan, its data-backed fields, the frame and scope entries, all 27 day rows, the two progression rows and their handoffs, and the ELD planning references. As found, the day list matched the ledger, but the plan was a starter: a teacher could neither administer its checks nor offer families the promised alternative. The six FIRM findings below were fixed in s19.md. Line numbers in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s19.md:88 | FIRM | Sensitive host material | The first day's note promises advance notice and a class-wide alternative to the arrival accounts. The family note, alternative texts and source instructions were blank. | Supply the ribbon-race accounts, English and Spanish notices with a private request route, and the sources and reads needed before using the host accounts. Keep prompts on the supplied texts. |
| s19.md:45 | FIRM | Assessment | The mid-unit and end-of-unit rows named codes but provided no items, accounts, keys or entry-point evidence. | Give a fresh one-source mid-unit case and a new two-source end case. Specify the comparison, writing and vote tasks, section owner, look-fors, accommodations and two samples per entry point for each task. |
| s19.md:11 | FIRM | Language progression | The hook, modeled argument, supports and their withdrawal were writer prompts. The unit gave no path from hearing an account to making an independent claim at the three entry points. | Model the question with two views, build and take apart a comparison, transfer the oral claim to a poster, and name the carry and withdrawal days separately for SS and SI. |
| s19.md:36 | FIRM | Retrieval and handoff | Day 427 reserved ten minutes but gave no prompt, evidence or repair for the grade 1 source claim and vote. The previous unit's handoff and the destination of this unit's record were also blank. | Retrieve one sourced vote before teaching a second reason, model a missing link, and specify the claim-chart handoff, unscored year-end carry and grade 3 return. |
| s19.md:66 | FIRM | Daily evidence | The entire goal map was a placeholder. None of the 23 teaching days had an exit linked to its actual goal and practice. | Give each teaching day its verb, exit kind, fresh case, example that meets the goal, example that misses it, and a distinct practice task. |
| s19.md:72 | FIRM | Response and timing | An empty error register and marking instructions gave no way to form the required groups or fit individual hearings and the next day's response into the scheduled time. | Identify four distinct errors and repairs, hear 15 children per sitting, count marking separately and reserve the first ten minutes of 439 and the response period on 452. |
| s19.md:1 | SOFT | Header | The title repeated “Unit 19” and the header left the reader a drafting instruction about the long section. | Use the frame's title, “Two accounts,” and identify two possible teaching blocks within the ledger's single section. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: No change required. If the lead divides section 19.1, the suggested break is after day 438: 426 to 438, compare accounts and support a claim from one source; 439 to 452, argue from two accounts. All current items belong to 19.1.

For the layers below: none.

Checked:

- Compared the six printed day-list columns literally with days.csv (27 of 27 matched) and checked the section, skills, assess and retrieves columns. The goal map has exactly the 23 teaching days. Course DEFAULTS.md is absent.
- Checked the unit row, seams, host links, course checks, three named standards entries, assumed and receiving rows, ELD approach, rubric, lens, unit fields and repository severity rules. The host originals were outside this read. Field 10 identifies the source checks still needed before use.
- Re-solved the assessment cases from the supplied accounts, checked the samples by entry point and traced each assessed form to earlier teaching. With 30 children the end sittings are 5 + 6 + 17 + 2 and 4 + 18 + 5 + 3 minutes. The two interview blocks each cover 15 one-minute turns. Comparison pages and written claims each receive 15 minutes of after-class marking. On 439 the ten-minute response leaves 17 minutes for the remaining mid-unit interviews during partner work and three for the exit.
- The initial unitplan.py check named s19.md:11, :27, :28, :29 and :30 for writer placeholders, :33 for 21 more, and :137 for the missing Spanish family note. It reported FAIL s19.md (7) and a separate FAIL exit-kind for the missing goal map. These are the checker's data-expanded line numbers. The final check printed `PASS docs/courses/english-language-development-grades-k-to-2/s19.md`. Neither run named a u19 section file.

**Late leans**

- g2-si-argue → ela:e2-opinion: stands as written (d). The reference-year pack places first instruction in week 27. The ELD frame places the opening of the ELA unit in week 24. ELD retrieves a grade 1 vote and models two spoken reasons on 427, so it can run from week 22 on either timetable. ELA handles the opinion piece.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 to 10 provide the alternative pair, family choice in both languages, and sensitivity and source controls.
2. Field 5 gives complete mid-unit and end-of-unit materials and examples, with one vote turn heard per child at the end.
3. Field 2 names the forms, how they are taught and when each entry point works without its teaching frame.
4. Fields 3 and 4 connect the unit to its predecessor and grade 3 and give the day 427 retrieval and repair.
5. Field 5 maps and illustrates all 23 teaching-day exits.
6. Fields 6 and 7 connect marking to four distinct repairs and fit all hearings and response groups to the 30-minute periods.

unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.
<!-- read-hashes {"unit:english-language-development-grades-k-to-2:19": {"docs/courses/english-language-development-grades-k-to-2/s19.md": "db7712b3040cc7d6"}} -->
