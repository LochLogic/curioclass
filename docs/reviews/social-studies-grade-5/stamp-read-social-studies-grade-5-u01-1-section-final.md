STATUS: PASS
Line: section social-studies-grade-5 1.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-5/u01-1.md in full and every piece of courses/social-studies-grade-5/u01-1/ that is not a day file (exits.md, key-exits.md, opener.md, family.md, record.md, source-log.md, sources-1.md, sources-2.md, sources-3.md, timeline.md, topic-cards.md, and homeland-sketch.svg, which sources-1 shows), judged against s01.md, days.csv days 1 to 3, the items, sources and key rows the section names, DEFAULTS.md and UNIT-PLAN.md. As found, the section was sound on facts, safety and minutes (each day 40 minutes, opens_min 23, 20, 20 agree). It had three hard faults. The day 1 retrieval on grade 4 ss4-native-nations-sites, which days.csv and s01.md field 4 require, was missing. s01-X1b printed on both the half-slip and the student-page Exit box. And the day 3 Exit box item s01-X3b, which days.csv names as the only evidence for the goal's "trade" part, was absent from the plan and the record sheet. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u01-1.md:82 | FIRM | contradicts layer above | Day 1 Retrieve has no ss4-native-nations-sites task (preserved places and the living nations who count their builders as ancestors). days.csv day 1 note and s01.md field 4 require it, with a day 2 repair. sources-1.md does not print it either. | Retrieve now collects preserved-place slips, with the s01.md prompt and key. Day 2 Return and repair names the preserved-place repair beside the nations' pages. sources-1.md Individual work adds the prompt (two sentences, 15 words or fewer each). |
| courses/social-studies-grade-5/u01-1/exits.md:25 | FIRM | same item on two pages | The day 1 half-slip printed s01-X1b, which day 1 also prints in its covered student-page Exit box (days.csv shows only X1a; the half-slip is X1a). A child answers X1b twice and the scored copy is ambiguous. | Removed the X1b block from the half-slip and replaced it with "s01-X1b is in the covered student-page Exit box, not on this slip." Plan day 1 exit line now says X1a half-slip, X1b Exit box. |
| docs/courses/social-studies-grade-5/u01-1.md:51 (field 3) and :124 | FIRM | contradicts days.csv; record step with no place | days.csv day 3 shows "Trade = s01-X3b" (items.csv row, Exit box). The plan never gives it, so the goal's trade part has no evidence. record.md had no place to record it. | Added s01-X3b to Exact exit data, copied word for word from items.csv, with its key. The day 3 exit line now gives X3 on the half-slip and X3b in the Exit box. record.md row is now "X3/X3b: promise; limit; trade arrow". |
| docs/courses/social-studies-grade-5/u01-1.md:151 | SOFT | stale note | Says sources.csv is absent. Rows s01-01-* to s01-03-* exist and are checked. | Next edit: drop the sentence. |
| docs/courses/social-studies-grade-5/u01-1.md:45 (s01-X2) | SOFT | weak exit | The stem states "devastated" and "collective" against "inheritable private", so the key is nearly a copy of the stem. | Next item revision: give the facts, ask for the effect and difference in the child's words. |
| courses/social-studies-grade-5/u01-1/sources-1.md:20 | SOFT | credit | The sketch labels Narragansett homelands, but s01-01-narragansett is not credited (d001 credits it). | Add s01-01-narragansett to the Sources line. |
| docs/courses/social-studies-grade-5/u01-1.md:28 | SOFT | voice | Q7 line reads as a job instruction ("Implement this replacement") rather than a plan statement. | Restate as "Q7 (items.csv) uses a made-up town path, no invented Native person." |
| courses/social-studies-grade-5/u01-1/topic-cards.md:13 | SOFT | run without prep | The topic-day sort (s01-P1) depends on a schedule only in the key. | Print the day range under the table or say the teacher posts it. |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: none in wording. s01-X1b no longer prints on the half-slip (it stays in the Exit box). The new preserved-place retrieval prompt on sources-1.md has no item row.
For the layer above:
- s01.md field 5 Q7 still shows the invented Native fisher and mill builder. items.csv s01-Q7 is the made-up town path (gardener, walker). Copy the item row's stem, key and look-fors into s01.md Q7.
- s01.md field 5 Owner column says "section 1.1" for Q1 to Q7. Set Q7 to 1.1, Q1 to 1.2 (disease and land taught in 1.1), Q2 and Q3 to 1.3, and Q4, Q5 and Q6 to 1.4.
- s01.md "Daily evidence" X1 to X3 prose (Native neighbor meadow, Aquinnah X2, mutual-help card) does not match items.csv s01-X1a/X1b/X2/X3. Rewrite it from the rows.
- items.csv needs a row for the ss4-native-nations-sites retrieval (for example s01-T4, day 1), so it prints with a key.
- days.csv day 3 shows s01-X3b, which is a practice row, so plan.py reports "neither an exit". Either mark X3b's check as exit or name only exits in shows.
For the layers below: d001 does not ask the preserved-place retrieval; add it to Retrieve and the student page. d001's half-slip now holds X1a only, which matches its print line. d003 already uses X3b in the Exit box.

Checked:
- Plan fields against s01.md, days.csv days 1 to 3, DEFAULTS (40-minute day) and UNIT-PLAN section fields.
- Every exit (X1a, X1b, X2, X3, X3b) and the owned Q7 against items.csv, wrongs and key-exits.md (built).
- Facts on source cards: 1616 to 1620 epidemic, 1620 Plymouth, 1621 mutual-protection agreement, 1663 Rhode Island charter, Wampanoag and Narragansett homelands. Each was checked against its sources.csv row.
- Sensitivity: no invented Native person, no reenactment, no family disclosure. The family note is under 150 words, in English and Spanish.
- Minutes per part, and Return and repair routing.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u01-1.md Day 1 Retrieve and Day 2 Return and repair, plus sources-1.md: added the ss4-native-nations-sites retrieval and its repair.
2. exits.md: removed the duplicate s01-X1b. Plan exit line updated.
3. u01-1.md: added the s01-X3b exit data and day 3 exit line. record.md: added the X3b component.
Checks: unitplan.py PASS (u01-1.md, s01.md). plan.py shows no line naming u01-1.md; the day 3 X3b line is the days.csv shows fault, on baseline. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:1.1": {"courses/social-studies-grade-5/u01-1/exits.md": "b9a2a98587ab2399", "courses/social-studies-grade-5/u01-1/family.md": "8d7f055696a0f370", "courses/social-studies-grade-5/u01-1/key-exits.md": "286af835732ec4e0", "courses/social-studies-grade-5/u01-1/opener.md": "811ac7c0fc5b5000", "courses/social-studies-grade-5/u01-1/record.md": "165c100030a73c74", "courses/social-studies-grade-5/u01-1/source-log.md": "36a2675deedb2f4b", "courses/social-studies-grade-5/u01-1/sources-1.md": "5f9302ac067ac17a", "courses/social-studies-grade-5/u01-1/sources-2.md": "96282d707768bd7f", "courses/social-studies-grade-5/u01-1/sources-3.md": "a2d992078b0becb8", "courses/social-studies-grade-5/u01-1/timeline.md": "4c7d573bc92ccc70", "courses/social-studies-grade-5/u01-1/topic-cards.md": "2235662c1ab83154", "docs/courses/social-studies-grade-5/u01-1.md": "6f392f2f2422fa20"}} -->
