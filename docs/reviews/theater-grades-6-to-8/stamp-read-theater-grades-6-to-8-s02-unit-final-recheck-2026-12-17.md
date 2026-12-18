STATUS: PASS
Line: unit theater-grades-6-to-8 02 (trusted final re-check of the fixed text)

The fix (drift 0.126) added the fluency and making days to the `TH:Pr4.1.6a` part, replaced the Gutenberg pointer with the Italian Wikisource text and Goldoni's death date, rewrote Bean's line with a London premiere, an "As of December 2026" agent-page check and a Concord licensing link, narrowed the Callot work to one Met plate (plate 13, *Capitano Bonbardon and Capitano Grillo*) with a teacher preview, added a content note (both plots carry a killing told, not shown, and Goldoni's sword fight) to Sensitive ground and the family note in both languages, split error letters D and E, moved the baseline look to day 24 as days.csv says, rebuilt the day 32 arithmetic (40) and named the floor days. The content note follows the frame's content-note rule (a killing, even when only described). Facts checked hold. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s02.md:107 | SOFT | Named floor days skip 19 to 22 and 25, which hold the frame's daily 5-minute warm-up | "days 19 to 30, and day 32's second tries" |
| s02.md:14 | SOFT | `TH:Pr4.1.6a` part omits fluency day 29, coded in days.csv | "fluency days 23, 29" |
| s02.md:22 | SOFT | Callot plate "designed in Florence, published in Nancy": sound, but one catalogue (Royal Collection) dates the series to Lorraine 1623; "about 1621 to 1622" is the Met's date and stands | none needed; optional "(the Met's date)" |

Counts: 0 FIRM, 3 SOFT.
For the layer above: frame.md "Content notes to families" lists the units that carry the note (units 10 and 12) but not unit 2; suggested addition: "unit 2 (a killing told in the backstory of Goldoni's and Bean's plays, described only)".
For the layers below: section 2.1 should carry the content note, error letters D and E, the baseline look on day 24 and the Callot plate 13 only.
Checked:
- Goldoni, *Il servitore di due padroni* (1746), Goldoni d. 1793: public domain; plot: Beatrice disguised as her brother Federigo, killed by her lover Florindo; a sword fight between Silvio and "Federigo" (known; Wikipedia plot cited in the plan).
- Bean, *One Man, Two Guvnors*: National Theatre 2011, Brighton 1963; Rachel disguised as twin Roscoe, killed by her boyfriend Stanley (consistent with the plan).
- Callot, *Capitano Bonbardon and Capitano Grillo*, plate 13 of *Balli di Sfessania*, ca. 1621 to 1622, Met object 421480 (web search; the Met page returned 429 to a direct read).
- Day list matches days.csv; arithmetic 3 + 3 + 26 + 4 + 4 = 40.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-6-to-8:2": {"docs/courses/theater-grades-6-to-8/s02.md": "f6b35b9b2e8fa868"}} -->
