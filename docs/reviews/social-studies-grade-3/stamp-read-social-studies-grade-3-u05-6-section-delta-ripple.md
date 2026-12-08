STATUS: PASS
RIPPLE: none

Small-change read of section 5.6 (days 111 and 112) against the layer-above diff: s05.md field 5 (Owner column now 5.8 for day 120; Q5 split into Q5 and Q5b; dossier A's law summary now sources the all-thirteen fact to U5AL, Georgia from 1751), exit row 112 ("excluding its family lines"), field 10 (the petition's "family lines are used nowhere"; U5AL listed for 111 and dossier A), and the new sources.csv row U5AL. Days.csv rows 111 and 112 and items E111, E111b and E112 are unchanged. No own file changed since the full read. Both layer-above notes from that read are settled above (family lines used nowhere; all-thirteen fact now has a checked row). The section's teaching of the all-thirteen fact, Boston's free and enslaved Africans and the 1774 request clause still supports Q5 and Q5b, and no teaching card uses A's law card or the Atkins record. One ownership line contradicted the unit plan and is fixed; one older self-contradiction, outside the diff, was found and fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-6.md:27 | FIRM (fixed) | Plan said the section owns Q5; s05.md field 5 now gives Q5 and Q5b to section 5.8 (items.csv agrees). | "Unit assessment items owned: none. This section teaches what Q5 and Q5b (MA.3.T5.4, owned by section 5.8) ask on day 120 ..." |
| docs/courses/social-studies-grade-3/u05-6.md:106 | FIRM (fixed; outside the diff) | "Not here: ... Native enslavement (no day names it)" contradicts s05.md line 17 (day 111 names African and Native people) and cards-days111-112.md:31 ("In Boston both African and Native American people were enslaved"). | "Native enslavement in depth (day 111 only names that Native and African people were enslaved in Boston)." |
| courses/social-studies-grade-3/u05-6/cards-days111-112.md:27; opener.md:16; u05-6.md:59 | SOFT | The all-thirteen line still says "source to check"; sources.csv U5AL now holds it (Georgia permitted slavery from 1 January 1751) and its note says it replaces "source to check" on day 111's card. | Replace "(source to check)" with "(U5AL)" on the card, opener and plan. |
| docs/courses/social-studies-grade-3/u05-6.md:106 | SOFT | "Still to make: ... the family-line clause held back" reads as if a family-line card is made; s05.md now says the family lines are used nowhere (line 14 of the plan agrees). | Drop "the family-line clause held back". |

Fixed and re-checked:
1. u05-6.md:27, ownership line rewritten; re-read against s05.md field 5 Q5 and Q5b rows, now agrees.
2. u05-6.md:106, Native enslavement line rewritten; re-read against s05.md line 17 and cards-days111-112.md:31, now agrees.
Checks: `unitplan.py check social-studies-grade-3` PASS on every file including u05-6.md. `printday.py check social-studies-grade-3`: 8 FAIL lines, s05-S1 to s05-S8 (day 120) print on no piece; section 5.8 items added above, not this section's.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-3:5.6": {"courses/social-studies-grade-3/u05-6/cards-days111-112.md": "d27c80340baf408c", "courses/social-studies-grade-3/u05-6/cards-exits-111-112.md": "21f9542804fafdf1", "courses/social-studies-grade-3/u05-6/key-exits-111-112.md": "0c27daf09359126a", "courses/social-studies-grade-3/u05-6/opener.md": "a8ba4788672aab4a", "docs/courses/social-studies-grade-3/u05-6.md": "c79ef61fad9bb467"}} -->
