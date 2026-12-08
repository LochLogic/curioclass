STATUS: PASS
Line: section social-studies-grade-3 2.4 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u02-4.md in full and all nine pieces of courses/social-studies-grade-3/u02-4/ (three blanks, four card pieces, the key page and the opener). I judged them against s02.md (field 5's day 40 retry, the D2.Civ.7, 9 and 10 look-fors, and the real-class-decision rules), the days.csv rows for days 38 to 40, the items.csv rows s02-E38 to s02-E40b and Q12 to Q14, UNIT-PLAN.md and DEFAULTS.md. As found, there were two faults. The Book Box Card had Zoe say "I want everyone to reach books safely", which gives away E39b ("What does Zoe care about?" Key: safety). The day 40 slip, the scored retry for Q13 (D2.Civ.9: offers a reason, considers another, takes part), had no line for the child's own reason or view. So for children outside the teacher's rotating six, the first look-for had no place to be recorded. Both are now fixed. The minutes match the days.csv note (feedback 5, hear 10, deliberate 10, vote 5, reflect 8, exit 2). Ballots are private and no public cause is chosen.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u02-4/cards-exits-38-40.md:21 | FIRM | card gives the answer away | Zoe's quote "I want everyone to reach books safely" prints E39b's answer (safety). | The quote now reads "Last week I tripped on a bag walking to it. Near the door, no bags are in the way." The value must be inferred (done). |
| courses/social-studies-grade-3/u02-4/blank-day40-slip.md:12 | FIRM | record step with no place on the sheet | Q13's first look-for (a reason offered or chosen) and the plan's "My view held / changed" marks had no line on the slip. | Added "My reason (or the reason card I chose): ___" and "My view held / changed" to the slip and to the plan's field 3 slip text (done). |
| docs/courses/social-studies-grade-3/u02-4.md:34 | SOFT | copy of data | The plan's E40 stem drops "Tell how Hugo's ballot should count." | Copy the items.csv stem. |
| courses/social-studies-grade-3/u02-4/opener.md:32 | SOFT | wording | "P and K come from day 37 and day 32", but the plan routes both from E37. | "P and K come from day 37". |
| docs/courses/social-studies-grade-3/u02-4.md:29 | SOFT | marking load | Partner marks stand in for teacher hearing for 24 of 30 children each day. This is a stated limit, but it rests on peer marks for a scored part. | Keep; note it on the cue sheet. |

Counts: 2 FIRM, 3 SOFT.

Items whose printed task or key changed: s02-E39b (the card text it reads from changed; stem and key unchanged); s02-Q13 (its record sheet, the day 40 slip, gained two lines; stem and key unchanged)
For the layer above: none
For the layers below: d039 (if it prints the Book Box Card text, match the new quote); d040 (if its student page prints the slip, add the two lines).

Checked:
- Days 38 to 40 against days.csv, unit plan field 5's retry rules and the field 6 real-decision rules
- Exits E38 to E40b against items.csv and the key page
- Minutes: 5+3+9+4+10+4+3+2, 5+4+4+5+12+7+3, 5+10+10+5+8+2, all 40; ballot arithmetic (30 children at about 6 seconds, 3 minutes)
- Safety and sensitivity: experiences from class only, no home; anyone may pass; signing and pointing count
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. cards-exits-38-40.md: the Book Box quote no longer states the value.
2. blank-day40-slip.md and u02-4.md field 3: lines added for the child's own reason and whether their view held or changed.
Checks: unitplan.py PASS u02-4.md; plan.py no line names u02-4; printday.py and keypages.py no FAIL; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:2.4": {"courses/social-studies-grade-3/u02-4/blank-class-decision-record.md": "2a0b236b79cfb5f1", "courses/social-studies-grade-3/u02-4/blank-day39-values-record.md": "0cf68281a30ef961", "courses/social-studies-grade-3/u02-4/blank-day40-slip.md": "86e2219313948ad6", "courses/social-studies-grade-3/u02-4/cards-exits-38-40.md": "70ebd494d1da4c1b", "courses/social-studies-grade-3/u02-4/cards-ideas-ballot.md": "b7c1e2ce668aafe2", "courses/social-studies-grade-3/u02-4/cards-norms-perspective.md": "f88e0d13e4b518fe", "courses/social-studies-grade-3/u02-4/cards-retrieval-38.md": "e95ae02b1359238f", "courses/social-studies-grade-3/u02-4/key-exits-38-40.md": "b9fb8b4f53531441", "courses/social-studies-grade-3/u02-4/opener.md": "16fb8859e080414e", "docs/courses/social-studies-grade-3/u02-4.md": "896a5395b704caa3"}} -->
