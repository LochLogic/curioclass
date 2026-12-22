STATUS: PASS
Line: delta frame:health-grades-3-to-5
RIPPLE: yes (the unit 2 entry in the outcome table of scope-and-sequence.md lists only personal health outcome 6. No lesson content changes.)

The change adds HECAT.PHW.HBO5 to the unit 2 row at frame.md:309, beside HBO1 and HBO6. It is correct. Unit 2 day 5 teaches handwashing against germs, which is what HBO5 names. The parent change drops only header lines and changes no standard.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/health-grades-3-to-5/scope-and-sequence.md:290, table "HECAT 2021 healthy behavior outcomes", row "Personal health and wellness" | SOFT | It reads "2 (6)", while the frame, unit 2 and section 2.1 now name outcomes 1, 5 and 6. This is a lower layer, so it does not fail the frame. | Change "2 (6)" to "2 (1, 5, 6)". |

Counts: FIRM 0, SOFT 1.

For the layer above: nothing.

For the lower layers: the one table entry above. Unit 2 and section 2.1 already agree.

Checked

- frame.md:309 against s02.md:15, u02-1.md:7 and the wording of HBO1, HBO5 and HBO6 in data/standards/hecat-topics.txt.
- Unit 2 still has 5 days. No question, skill, minute count or health claim changed.
- No exit question is touched.
- The HECAT module itself was not opened. I used the repository's own list of outcomes.

<!-- read-kind delta -->
<!-- read-hashes {"frame:health-grades-3-to-5": {"docs/courses/health-grades-3-to-5/frame.md": "c0cf9f334d0d1104"}} -->
