STATUS: PASS
Line: unit english-language-arts-grade-6 02 (trusted final read)

Read docs/courses/english-language-arts-grade-6/s02.md in full against the frame's unit 2 row, seams, cross-subject leans and checks, the scope and sequence's unit 2 section, text records and word table, days.csv days 33 to 58, the five owned progression rows, DEFAULTS.md, the ELA rubric and lens, the CCSS codes named, and the King translation and Louvre record the plan cites. Day span, sections, kind counts (9/1/12/2/2), weeks 7 to 12, codes, assessed days (45 mid, 56 portfolio, 57 end), respond days 46 and 58, retrieval days, discussion days 40, 50 and 58, the 25 chosen laws (sexual-offence laws excluded; laws 122 and 196 to 199 read correctly), the no-enactment rule, Iraq named with respect, the Louvre location, and the minutes on every U6 row and check day (45: 3+8+14+10+15; 57: 3+7+8+5+6+5+6+10; 56: 5+20+15+5+5) all match. As found, the read had two FIRMs. First, the plan's title, "The first written laws: Hammurabi's code", is not the frame's unit name ("Laws on stone in ancient Babylon"). It is also false (older law collections exist, such as Ur-Nammu's) and contradicts the plan's own line 33, "Do not claim the code was the first law collection". Second, the unit word list dropped the frame's named L.6.6 thread words law, code, society and justice. Both are fixed. Verdict as found: FAIL. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:1 | FIRM | contradicts frame; false fact; self-contradiction | The title "Unit 2: The first written laws: Hammurabi's code" differs from the frame's unit 2 name. It is also false, and line 33 of the plan says not to claim the code was the first law collection. | Done: the title now reads "# Unit 2: Laws on stone in ancient Babylon". |
| s02.md:24, 27 | FIRM | contradicts frame (L.6.6 word list) | The frame names the unit word list "law, code, record, society, justice, protect" and makes law, code, society and justice thread 1's returning words. The plan's list had only record and protect. | Done: law, code and society are added to the day 33 row and justice to the days 41 to 44 row. |
| s02.md:80, 111, 214, 312 | SOFT | spelling | British spellings: "favour" (R4 key, error F, E37 key), "traveller" (M-B). | Change to "favor" and "traveler". |
| s02.md:66-198 | SOFT | mechanical | The Owner column reads "section 2.1" for every item, including the day 56 argument rows taught in section 2.3. | Name the teaching section, or define Owner. |
| s02.md:258 | SOFT | source date | The plan dates King's translation to 1915 from the CDLI record. The frame says 1910. Both are pre-1931 and public domain, so rights are unaffected. | State "the 1915 printing (CDLI record); the frame's 1910 date is to check". |
| s02.md:308 (E33) | SOFT | exit timing | E33 asks for a central idea on day 33, before the day 34 central-idea model. It is passable as e5-several-main-ideas retrieval. | Label it retrieval, or ask for two ideas and their details. |
| s02.md:15, U9 | SOFT | consistency | The paragraph frame is withdrawn day 49 in field 2, but the English learner frame "fades after shared practice on 48" in U9. | Name one day for both. |
| s02.md:86 | SOFT | wording | "W.6.1 and each part use revised A2, scored on day 56" is right, but days.csv carries no assess value on day 56 (see the layer above). | None in the plan. |

Counts: 2 FIRM, 6 SOFT.

For the layer above:
- days.csv day 56 has an empty `assess` field. Its note, the frame ("unit 2 days 56 to 57 with response 58") and the scope ("end task collects A2 on day 56") all make it end part 1. Suggested change: set day 56 `assess` to `end` (or `observe` for a portfolio), matching how unit 1 day 30 is flagged.
- data/plans/calendar.csv line 455 still names unit 2 "The first written laws: Hammurabi's code", which is the frame's old title and a false claim. Suggested change: "Laws on stone in ancient Babylon".
- Frame unit 2 row and Base text line: the King translation is dated 1910. The edition record the plan cites (CDLI 1757760) gives 1915. Suggested change: "L. W. King's translation (1910; 1915 printing), public domain".

For the layers below: Section plans should use the unit title "Laws on stone in ancient Babylon" and carry the thread words law, code, society and justice in days 33 and 41 to 44.

Checked:
- Day span, sections, kinds and weeks.
- Codes and assess against days.csv; retrieval rows against days.csv retrieves and notes.
- Check-day and portfolio arithmetic.
- Every cold text complete and labeled as invented; keys consistent with the texts; the text-dependence count (57 of 60).
- Law selection count (25) and content.
- King's law 122 and the epilogue's "let him read the inscription".
- Louvre Sb 8 location and the 1901 discovery.
- Sensitivity controls.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. The title on line 1 now carries the frame's unit name, which removes the false "first written laws" claim.
2. The word table (lines 24 and 27) now includes law, code, society and justice.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-6:2": {"docs/courses/english-language-arts-grade-6/s02.md": "2a94d0cf1662afbe"}} -->
