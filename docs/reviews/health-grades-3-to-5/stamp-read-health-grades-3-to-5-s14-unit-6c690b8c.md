STATUS: FAIL
Line: unit health-grades-3-to-5 14

I read unit 14 in full, including its generated facts, against the frame, scope and sequence, day rows, linked progression rows, named standards and health planning guidance. As found, the rendered plan put two assessments after unit 14 that had already taken place, and the day 57 rehearsal required writing. The rehearsal now offers the response modes in the frame. The incorrect assessment order remains in the generated facts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:8 (rendered field 2, lines 15 and 16) | FIRM | Assessment ownership | Both generated indicator entries say the skill begins here and is assessed later. The frame assigns NHES.S4.5.3 to unit 10 and NHES.S4.5.4 to unit 12. Their checks occurred on days 43 and 54, before unit 14 opens on day 57. | In the shared facts renderer, use the owner's position when describing a practice indicator. For unit 14, print “Practiced here, assessed in unit 10” for S4.5.3 and “Practiced here, assessed in unit 12” for S4.5.4. |
| s14.md:16 | FIRM | Rehearsal access | Both partners had to write a reply. The frame at line 116 also permits pointing or working with an adult for every rehearsal. The alternative modes in field 5 applied to the assessment. | Extend pointing and verbatim scribing to day 57. Keep the fictional telling line and the friend's offer of help. |
| s14.md:16 | SOFT | Independent practice | Students revised their completed telling line after the card was withdrawn. The earlier script could still supply the steps. | Turn over the scripts before students compose the request back at school. Keep an unsequenced communication board available. |

Counts: 2 FIRM, 1 SOFT.

For the layer above: The frame, scope, day rows and progression already agree. The lead should correct the two generated field 2 labels as specified above. Both still print after the unit-plan edit.

For the layers below: none.

Checked:

- Compared all six printed cells for each of days 57 and 58 with days.csv. Both rows match word for word. Section 14.1 owns all six items. The day 57 opener retrieves grade 3 respect and states the grade 2 bridge. Day 59 samples core units, day 60 returns this sheet privately, and day 86 supplies the later sensitive-unit bridge.
- Traced the help-steps through the teacher model, paired requests and replies, feedback and independent use. Checked the exit, six unseen items, look-fors, sample answers, error letters, private marking and response. The three facts have one item each. The valuing item scores the reason.
- Day 57 takes 5 + 6 + 4 + 7 + 3 + 5 = 30 minutes with 15 pairs working together. Day 58 takes 5 + 2 + (3 × 2) + (3 × 4) + 3 + 2 = 30 minutes with students answering concurrently. Marking takes 30 × 2 = 60 minutes after class.
- Checked the dated sources for hormones, variation in timing, sweat and hygiene, and the two grade-band expectations against HBO 1. [AAP on physical development](https://www.healthychildren.org/English/ages-stages/gradeschool/puberty/Pages/Physical-Development-Whats-Normal-Whats-Not.aspx), [AAP on body odor](https://www.healthychildren.org/English/ages-stages/teen/Pages/Body-Odor-in-Teens-video.aspx), [CDC HECAT, page SH-4](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_sh.pdf#page=4).
- Checked the day 53 English and Spanish notes, leave-out choice, unit 11 alternative, access to a private school adult, anonymous questions, disclosure steps and limits on drawings and personal information. Reviewed fields 1 through 10. The course has no DEFAULTS.md.
- The final checker line was `PASS docs/courses/health-grades-3-to-5/s14.md`. It reported no unit 14 section-file lines.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. Field 2, line 16 now allows a student to compose the fictional response in writing, by pointing, or through an adult scribe. The same line puts the rehearsal scripts away before independent use. The remaining FIRM comes from the generated indicator labels.

unitplan.py check: 0 failures on s14.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-3-to-5:14": {"docs/courses/health-grades-3-to-5/s14.md": "6c690b8cc83c20d8"}} -->
