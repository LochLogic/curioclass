STATUS: PASS
Line: unit theater-grades-6-to-8 02 (trusted final read)

Read s02.md in full in its merged view against the arts.csv rows, frame.md unit 2 row, Seams and Models carried, scope-and-sequence.md unit 2, and days.csv days 19 to 32; the Day list matched days.csv (14 rows, 0 mismatches). As found, the plan had nine hard faults: a parts day that does not carry its code, two works linked only to home pages, a living maker with no "As of" line, a print named as a series rather than one plate, no content note although both plots include a killing (told in backstory) and Goldoni has a sword fight, wrong answers filed under letters that do not describe them, a respond day without set-up or close, a baseline day that does not match days.csv, and a safe-use line that did not list floor days. All are fixed with the Edit tool.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:13 | FIRM | layers above | `TH:Pr4.1.6a` making day given as 27; day 27 does not carry it | "(study day 20; fluency day 23; making days 26, 28)" |
| s02.md:21 | FIRM | works, rights | Goldoni text linked to a home page | Public domain (Goldoni died 1793), https://it.wikisource.org/wiki/Il_servitore_di_due_padroni |
| s02.md:22 | FIRM | works | Bean (living) had no "As of" line or item page | "As of December 2026: a current client on his agent's page, latest listed play 2024 (https://www.unitedagents.co.uk/richard-bean/)"; licensing page https://www.concordtheatricals.co.uk/s/12820/one-man-two-guvnors |
| s02.md:23 | FIRM | works | Callot named as the *Balli di Sfessania* series | One plate: *Capitano Bonbardon and Capitano Grillo*, plate 13, about 1621 to 1622, Met Open Access https://www.metmuseum.org/art/collection/search/421480; only this plate shown, teacher previews |
| s02.md:27, 111, 112 | FIRM | sensitive | "No killing (no content note)" though both plots include a killing told, not shown, and a sword fight | Content note in Sensitive ground and in the family note EN and ES |
| s02.md:56, 64 | FIRM | items | "one idea" filed under B; "only one version" filed under C | New D and E; register rows D, E added (s02.md:94, 95) |
| s02.md:69 | FIRM | items | Baseline day 23; days.csv puts the baseline rehearsal on day 24 | "day 24 (first rehearsal of the fixes)" |
| s02.md:101 | FIRM | time fit | Respond day 32 ran 5+25+10 with no set-up or close | set-up 3, sort 3, groups 26, one line 4, close 4; missing marks taken live |
| s02.md:107 | FIRM | safe use | Floor line and floor days not listed | Floor line added; days 23, 24, 26 to 30 and day 32 re-runs |
| s02.md:29 | SOFT | layers above | Carried omits `given-circumstances` from the frame row | Copy the frame row |
| s02.md:69 | SOFT | items | Portfolio "script markup or idea sheet" where day 28 keeps the markup | "script markup" |
| s02.md | SOFT | retrieval | Retrieval prompt only loosely fits th-g5-imagine; miss plan covers new students only | Tie to the g5 row; add absent students |
| s02.md:111 | SOFT | family | Family note dates now given; 18+ line removed for the word cap | none further |

Counts: 9 FIRM, 4 SOFT.

For the layer above: frame.md unit 2 sensitive line should add the content note: "both plots include a killing told in backstory, not shown; Goldoni has a sword fight; only the double-dinner scene is staged". days.csv day 21 says "Brighton, 1963" while the licensing page says the 1960s; change to "Brighton, 1960s".

For the layers below: section days must keep the backstory killing to one told line and stage only the double-dinner scene.

For the brief: plan-arts.md should say a print from a series is named as one plate with its museum object page, and the content-note test covers backstory deaths in a plot summary.

Checked:
- Day list against days.csv (14 rows, 0 mismatches); no em dashes; word cap.
- Goldoni: written 1746, Venice; Federigo killed by Florindo before the play; a Beatrice and Silvio sword fight (Wikipedia).
- *One Man, Two Guvnors*: National Theatre 2011, set in 1960s Brighton, a killing in backstory (Concord Theatricals page; the National Theatre page refused an automated read).
- Richard Bean: born 1956, current client, latest credit 2024 (United Agents).
- Callot plate 13, accession 57.650.305(13): public domain in the Met open data; other plates checked are not.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:
1. Parts day for `TH:Pr4.1.6a`.
2. Goldoni item page.
3. Bean "As of" line and licensing page.
4. Callot single plate.
5. Content note in Sensitive ground and family note EN and ES.
6. Error letters D and E with register rows.
7. Baseline day 24.
8. Respond day 32 minutes.
9. Safe use floor line and days; Sources and Still to make lines updated.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:theater-grades-6-to-8:2": {"docs/courses/theater-grades-6-to-8/s02.md": "f6b35b9b2e8fa868"}} -->
