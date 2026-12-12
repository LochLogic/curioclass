STATUS: FAIL
Line: unit computer-science-grade-12 4

Read docs/courses/computer-science-grade-12/s04.md in full with its facts from data (plan_facts.py). I judged it against the frame's unit 4 row, course-level check 2, Devices, Evidence, Sensitivity and C1 lines; against the scope's unit 4, year-end check, Readiness and Standards sections; against days.csv days 46 to 56; and against the progression rows g12-attribution and g12-refine-with-users, plus g11-evaluate-generated-code and g11-evaluate-vs-spec one hop back. Context was APPROACH.md, STANDARD.md, the lens, UNIT-PLAN.md, DEFAULTS.md, and the statements for HS-PRO-PD-14, HS-PRO-TR-20 and S1-SWD-UX-05. Verdict as found: one FIRM. In year-end item 1 the generated sample's license card names Curio Class as the supplier of an "all rights reserved, classroom use only" packet, and the teacher-judgment sample says "Curio Class card Z, classroom license". That contradicts the plan's own field 10 (Curio Class originals, the cards included, are CC BY) and STANDARD.md (Curio Class pages are CC BY). It would also teach that Curio Class material may not be shared. Everything else matches the layers above:
- the days, kinds and device days (48, 50 to 53), with the unplugged days 47 and 49;
- the readiness on day 46 (1+3+5+1);
- the year-end check contents and minutes (day 54 5+3+10+12+13+2; day 55 5+3+10+10+10+5+2);
- the product rubric with meets and does-not-meet records, and a draft, feedback and revision chain before the day 53 score;
- respond day 56 (5+21+7+2+10);
- the user-round roles, and consent to take part or decline.

I traced the code and keys and found them correct (w<41 against w<=41 at 41; the loom counter test values; the label module). I checked the USGS fact at source: the April 21, 2023 page says prices before 2008 were prohibitive, and "In August 2009, downloads reached the one-million mark."

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:76, 92, 106 | FIRM | wrong content, self-contradiction | Card S and sample Z make a Curio Class-supplied generated packet "all rights reserved, classroom use only". Field 10 and STANDARD.md say Curio Class material is CC BY. | Make the restricted packets fictional third parties: "saved generated sample S in Rowan's sample packet ... All rights reserved on Rowan's packet"; key "Rowan's packet S dated December 11, 2026"; sample "Wren's packet Z, classroom-only permission". |
| s04.md:80-88 | SOFT | item giveaway | Item 3's stem names every fault the key wants: English only, green alone, no way back, "pickup" wording, date conventions. The review can be passed by restating the stem. | Cut the stem to the users and setting ("visiting families from several countries at a departure kiosk; the earlier screen said 'pickup'") and let the screen show the faults. |
| s04.md:3 | SOFT | header | The header lacks the section's days and the days by kind (UNIT-PLAN field 1). | Add "(7 course days). Sections: 4.1 (days 47 to 53). Days by kind: understanding 3, application 4." |
| s04.md:147 | SOFT | tools | The frame names a heuristic review checklist and the design-document and log template as unit 4 tools. Field 8 gives them only as paper, with no day, mark, job or verdict. The TOOL-ASKS.md link points to a file that does not exist. | Add a line: "Heuristic review checklist (light, spec only), day 49, show why; printed form used. Design-document and log template (light), days 51 to 53, practice with feedback." Write TOOL-ASKS.md (lead). |
| s04.md:33 | SOFT | time | With both readiness gaps taught whole-class, day 47 keeps 8 minutes for the hook and the worked credits across four license kinds. | Cap the readiness repair at ten minutes in all (rule 6) and give the worked example 18. |
| s04.md:194 | SOFT | wording | The five-device visit-day rotation ("each host pair one six-minute keyboard turn across two waves of four teams") is hard to follow with eight teams and five devices. | "Four teams host at a time on four devices, six minutes per visitor; the second wave of four teams follows." |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: the section plan u04-1 and the day 54 item pages, if already written, must carry the renamed packets (Rowan's packet S; Wren's packet Z) and must not show a Curio Class card as all rights reserved.

Checked:
- Days 47 to 53, kinds, school days and the day list against days.csv (unitplan.py); device days and safety lines.
- Field 2: own-words parts, practices by day (ESR2 47, HCD10 49, IC3 50 and 52, CT9 and HCD11 51, HCD12 52), carried program shown on 47 and withdrawn for 54, limits from the row notes (no legal reading, two rounds, no survey).
- Field 4: readiness on day 46, item keys, minutes, repairs; every retrieval prompt.
- Field 5: product rubric P1 to P3 and Q with two records; feedback and revision before the score; year-end items 1 to 6 against the frame's check contents, keys traced, minutes summed; license facts on the cards (MIT-style notices, share-alike terms, public domain); USGS fact at source; WCAG 1.4.1 and 3.3.2.
- Goal map, error register, U3 exits (new cases, keys), U4 rounds against day 56.
- Fields 7 to 10 and U5 to U11: marking and response minutes, four-ways device paths, $4 cost, technical staff line, family note in English and Spanish, sources, sensitivity notes (no student asked about disability or home language; visitors may decline).
- No company names, no em dashes; unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md line 76 (item 1, card S): "supplied by Curio Class ... All rights reserved on the supplied packet" became "in Rowan's sample packet ... All rights reserved on Rowan's packet".
2. s04.md line 92 (item 1 key): "Curio Class S dated December 11, 2026" became "Rowan's packet S dated December 11, 2026".
3. s04.md line 106 (teacher-judgment sample): "Curio Class card Z, classroom license" became "Wren's packet Z, classroom-only permission".
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-12:4": {"docs/courses/computer-science-grade-12/s04.md": "54b03bbee9b1bd06"}} -->
