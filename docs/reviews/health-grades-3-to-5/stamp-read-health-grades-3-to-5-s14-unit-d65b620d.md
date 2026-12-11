STATUS: FAIL
Line: unit health-grades-3-to-5 14

I read the written and rendered unit plan against the frame, scope and sequence, day ledger, progression, named standards and health planning guidance. The two days match the ledger, and families can leave them out without losing core instruction. As found, the assessment missed one half of the communication skill and gave full credit without one of the taught help-steps. Both are fixed. The rendered plan still tells teachers that two indicators already taught in grade 4 will first be assessed later.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:8 (rendered lines 15 and 16) | FIRM | Indicator ownership | The generated field says both NHES.S4.5.3 and NHES.S4.5.4 begin here and are owned later. The frame assigns them to units 10 and 12 respectively. Unit 14 practices both. | Have the shared renderer use the owning unit in the frame when it describes practice. For these two indicators print “Practiced here. Owned and assessed in unit 10” and “Practiced here. Owned and assessed in unit 12,” respectively. |
| s14.md:12 | FIRM | Teaching and assessment coverage | Scope and sequence lines 43 to 48 require both parts when a check lists S4.5.3. The museum rehearsal and day 58 item 4 put every child in the role of asking. Giving a classmate feedback on a script does not show how to give a friend help. | Model and rehearse a friend's written offer on day 57. Add item 6 on day 58 with its own look-for and samples. Give feedback on that role separately. |
| s14.md:37 | FIRM | Skill-step scoring | The plan teaches a child to explain why help matters. The model, item 4 key and record let a child earn full credit with a generic request to discuss a change. | Model a reason in Jo's message. Give item 4 a specific change, show a reason in the meeting sample, and record the reason alongside helper, privacy and concern. |
| s14.md:35 | SOFT | Item cue | Item 2 sets up the same birthday for everyone. A student can advise the opposite without explaining what can vary. | Ask what the editor should consider when choosing dates for two same-age characters. Accept any answer explaining that their changes may start at different times. |

Counts: 3 FIRM, 1 SOFT.

For the layer above: Correct the shared field 2 renderer in scripts/unit_skeleton.py so previously owned indicators show their actual owning units. The existing frame, progression and day rows already supply the correct placement.
For the layers below: none.

Checked:

- Compared both day-list rows word for word with days.csv, including goals, codes and notes. Confirmed section 14.1, school days 283 and 288, HECAT.SH.HBO1 both days, the two day 57 retrievals, and the grade 5 bridge. The grade 4 year-end check on day 59 excludes unit 14. The marked unit sheet comes back on day 60.
- The day 58 ledger goal is “Answer the anonymous question box, then the end-of-unit check on unseen scenes: a hygiene step and who to ask”. The frame names “limits and asking for help practiced”. The scope names “giving and asking in S4.5.3” and requires a prompt for each part on a check that lists the code. Both roles receive practice feedback here. Unit 10 owns the indicator.
- Checked the day 53 bilingual notice, dates, leave-out choice, unit 11 alternative, private nurse or counselor route, disclosure steps, screened questions, and limits on body comparisons and drawings. The family task uses a character and offers a school adult.
- Checked the knowing, valuing and doing objectives, modeling, pair feedback, card withdrawal, both self-checks, teacher scoring, look-fors and two samples per judged prompt. The health claims and dates match the cited sources. [Growth and timing, 2015](https://www.healthychildren.org/English/ages-stages/gradeschool/puberty/Pages/Physical-Development-Whats-Normal-Whats-Not.aspx), [sweat and hygiene, 2025](https://www.healthychildren.org/English/ages-stages/teen/Pages/Body-Odor-in-Teens-video.aspx), [HECAT 2021, p. SH-4](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_sh.pdf#page=4)
- Day 57 totals 5 + 6 + 4 + 7 + 3 + 5 = 30 minutes, with 15 pairs working together. Day 58 totals 5 + 2 + (3 × 2) + (3 × 4) + 3 + 2 = 30 minutes, with all 30 students answering concurrently. Marking takes 30 × 2 = 60 minutes outside class. The day 60 retry takes four minutes once.
- The checker printed `PASS docs/courses/health-grades-3-to-5/s14.md` before and after the edits. It printed no unit 14 section lines. The safety scan passed.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2, 5 and 7 now teach, sample and respond to giving help as well as asking for it. Section 14.1 owns the added item 6.
2. Fields 2, 5 and 7 now model, elicit and record a reason for the private request. Rendering after the edits confirmed that the separate indicator-ownership fault remains.

unitplan.py check: 0 failures on s14.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-3-to-5:14": {"docs/courses/health-grades-3-to-5/s14.md": "d65b620d1eed1269"}} -->
