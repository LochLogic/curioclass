STATUS: PASS
Line: section math-grade-1 5.1

Read in full: docs/courses/math-grade-1/u05-1.md and its pieces (opener, family, readiness, key-readiness, tens-and-ones-mat, hundred-chart, record, exit-96 to exit-99, key-exits, key-practice, caption-practice, no-exchange-cards, whole-tens-card, partner-record), against s05.md, the days.csv rows 96 to 99, items.csv, wrongs.csv, parts.csv, materials.csv, errors.csv and handbacks.csv rows of the section, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md (day shape) and the math lens. Codes, kinds, goals, exit ids, keys and wrong answers agree with data; every picture counts true (16 scattered squares; 4 strips and 2; 53 and 3; 34 and 5 strips; 6|2 and 3|4; 1|4 and 6|8; 21 and 14; chart 0 to 99). As found, the section had three FIRM faults: the plan contradicted itself, DEFAULTS and the days on repair minutes; the plan's day 96 line contradicted the day 95 hand-off and day 96; and readiness.md placed the readiness after the hook, which the day shape and the day contradict. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u05-1.md:47 | FIRM | timing | "Each Warm-up or small group is 10 minutes: five ... five" contradicts the table above (5 minutes), DEFAULTS ("a warm-up holds one repair of at most 5 minutes") and days 97 to 99 (5-minute Warm-up repair, 10-minute small group, handbacks.csv `own` 10) | Now: "A Warm-up repair is 5 minutes, the move and its fresh retry together. A small group during On your own takes up to 10 minutes ...; Fewer than a third: a small group during On your own while the rest work their own page." |
| docs/courses/math-grade-1/u05-1.md:66 | FIRM | handoff | "No exit flags a group today" contradicts d095 Tomorrow ("Children whose transfer slip still shows a gap get one retry in a unit 5 practice slot") and d096, which runs that group | Plan line now gives the day 95 Next need gaps one retry at the side table (5 minutes), then circulating |
| courses/math-grade-1/u05-1/readiness.md:7 | FIRM | other | teacher_note "Use in day 96 Retrieval after the hook" contradicts the day shape and d096 (Warm-up, with the readiness, comes before the Teach hook) | Now "Use in the day 96 Warm-up, before the Teach hook." Data and unit plan wording: see below |
| courses/math-grade-1/u05-1/opener.md:10 | SOFT | content | The opener named repairs for C, D, E but never said what each error is, nor the plan's "must explain" points (a strip is worth ten; ones-only and tens-only additions leave the other place unchanged) | Added one paragraph naming C, D and E in plain words with their contrasts |
| courses/math-grade-1/u05-1/no-exchange-cards.md:11 | SOFT | other | The piece holds 24 + 3, 24 + 30 and 32 + 15, but the plan (day 99 Together and On your own) and d099 also call the page items "No-exchange movement cards" | When next touched: call the page items "cards like the movement cards", or add them to the piece |
| courses/math-grade-1/u05-1/record.md:18 | SOFT | other | Days say "write names in the Heard column"; the sheet's column is "Link heard, date" | Name the column "Heard (Synthesis or link), date", or change the days' wording |
| courses/math-grade-1/u05-1/record.md:14 | SOFT | other | The rotation lists roster 13 to 18 on day 110 and 1 to 6 or 7 to 12 on days 108 to 109, beside the P5 interviews; s05 field 5 says day 110 interviews no one again | The 5.4 reader or the lead decides: drop day 110 from the rotation, or say that the 108 to 109 turns are the P5 links |
| courses/math-grade-1/u05-1/key-practice.md:12 | SOFT | key | Covers 7 of the section's practice rows; the other rows' answers are only in the days' Check lines | Generate the rest from items.csv when the key is rebuilt |

Counts: 3 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- days.csv day 96 `note`: replace "In the five-minute Retrieval slot use the two readiness papers after the hook." with "In the five-minute Warm-up use the two readiness papers, before the Teach hook." (The same row's parts cell, "Warm-up 5; Teach 9; ...", and the 2026-12-14 day shape put the Warm-up first, so the note contradicts its own row.)
For the layer above:
- s05.md field 4 ("After the hook, within five minutes, circle ten ...") and U6 ("Day 96's five-minute hook comes before retrieval and uses middle minutes"): under the 2026-12-14 day shape the readiness runs in the Warm-up before the Teach hook. Change to "In the day 96 Warm-up, before the hook, ...".
- s05.md U3 rows 96, 97 and 98 (62 to 65 and 34 to 84; 31 + 26; 42 + 15) do not match the items.csv exits the section and days use (s05-X96a 53 + 3, s05-X96b 34 + 50, s05-X97 22 + 44, s05-X98 62 + 34). Bring U3 to the items rows, or point it at items.csv.
For the layers below: day faults fixed in the days report (model piece counts on days 96 and 98); none left open.
Checked / not checked:
- Checked: header, fields 1 to 11 against s05 and data; every exit, readiness key and wrong answer against items.csv and wrongs.csv; error letters against errors.csv; hand-backs against handbacks.csv; every SVG picture counted; rule 4 across the section; materials.csv rows; safety lines; family note (both languages, under 150 words).
- Not checked: other sections' pieces beyond the day 95 and day 100 hand-off lines; the base text (unreachable); a blind solve of every key (the key reader's job).
The read found 3 FIRM. Fixed and re-checked:
1. u05-1.md section 4: repair minutes now 5 in the Warm-up and up to 10 in an On your own group.
2. u05-1.md Day 96 On your own: the day 95 Next need retry group added.
3. readiness.md teacher_note: Warm-up, before the Teach hook.
daycheck.py after fixes: clean
