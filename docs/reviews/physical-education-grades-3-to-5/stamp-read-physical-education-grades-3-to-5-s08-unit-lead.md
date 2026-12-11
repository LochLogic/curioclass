STATUS: PASS
Line: unit physical-education-grades-3-to-5 8

Lead read of Unit 8, Dance steps (days 73 to 80), in full with plan_facts.py, against the frame row and Models carried table, the scope section, the eight days.csv rows, g3-dance-steps with one hop to g2-dance-sequence and g4-dance-sequence/g4-dance-ideas, the three named indicators, and the PE APPROACH, lens and UNIT-PLAN fields. The three contributor reads' unit-plan FIRMs (timing, day 78 practice, communication aid, growth record, substitution) were fixed earlier and still hold. Their remaining FIRM, "the frame names no model for this unit" in field 2, is printed by the generator (scripts/unit_skeleton.py), not authored in s08.md, so it is a generator note. The authored field 2 names cue-words correctly. Verdict as found: PASS, no FIRM in s08.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:10 | SOFT | Source fit | The Alunelul four actions are the guide's 2nd part. The 1st part, as in the guide, has a double stamp and an eight-beat phrase, so a teacher who starts at the 1st part meets a phrase that is not four counts. | Add "(2nd part only)" after the four actions. |
| s08.md:53 | SOFT | Sample | The miss sample "Nice shoes" is off-topic, not a timing misread. | Use a cue that gets the timing backward, such as "Go faster." |
| s08.md:67 | SOFT | Timing | 18 seconds for each private comparison is tight for children who need dictation. | The closure fallback already covers this. Name it in field 7's full-period line too. |
| s08.md:29 | SOFT | Retrieval | Both retrievals share 5 minutes for 30 children, with only the teacher watching. | Say that partners watch each other and the teacher samples one group. |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none in frame, scope, days.csv or rows. Generator note: plan_facts.py / unit_skeleton.py prints "Carried (frame, models carried): the frame names no model for this unit." frame.md:268 lists unit 8 under cue-words in "Used again here", and g3-dance-steps has model_in/model_out cue-words. The lookup should read that column and print cue-words.
For the layers below: none.

Checked:
- All eight day-list rows match days.csv (day, school day, kind, goal, codes, note) by script. Section 8.1 holds days 73 to 80. Retrieval and baseline are on 73, the check on 79 with S3.5.3 in review, and respond on 80. No readiness check is placed. The short path drops day 75 as the scope says.
- Skills and codes: g3-dance-steps begins S1.5.1 (unit 13) and S1.5.5 (unit 15). The handoffs on days 126 and 146 match days.csv retrieves. The dance cross-subject seam (PE teaches the motor skill only) is kept.
- Skill arc: teacher-watched first tries on days 74 and 76, then partners, then formations. The card goes away on day 78. The check gives the beat unaided. Row words (step, hop, pattern, four counts, phrase, partner) are taught.
- Items: 1a, 1b, 2 and 3 each have one ask in a new place and with new partners. Each has look-fors, a meets sample and a miss sample. The comparison is asked privately after the dances. Six exits are each a fresh case.
- Time: teaching days 5+4+19+3+4=35 and 5+2+14+2+2=25. Check 5+24+3+3=35, with six 4-minute turns of five covering 30 children. Short check 1+2+18+2+2=25. Respond 5+20+5+5=35 and 2+2+14+2+5=25. The shorter-period rule in the scope is kept.
- Safety: dry floor, arm's length, no-contact turn option with free release, no gender roles, wet day, warm weather, medical and rest roles, body talk out, private sheets. Cultural content stays with the sensitivity reader, with swap rules. Both family-note languages are present.
- Fact check (1 WebFetch): the EDB guide's Alunelul 2nd part is "step RF to R, cross LF behind, step RF to R, stamp LF once" in four beats, facing centre in a circle, as the plan says.
- unitplan.py check: PASS on s08.md. No unit 8 section-file lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:8": {"docs/courses/physical-education-grades-3-to-5/s08.md": "c8be9cb7d55c6901"}} -->
