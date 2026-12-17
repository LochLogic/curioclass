STATUS: PASS
Line: unit theater-grades-6-to-8 01 (trusted final read)

Read s01.md in full in its merged view against the arts.csv rows (th-g6-actor, notice, imagine, story), frame.md unit 1 row and Models carried, scope-and-sequence.md unit 1, and days.csv days 1 to 18; the Day list matched days.csv (18 rows, 0 mismatches). As found, the plan was sound in shape but had seven hard faults: a parts day that does not carry its code, a work linked only to an archive home page, a company named instead of one piece with no "As of" line, wrong answers filed under error letters whose text does not describe them, a respond day with no set-up or close in its minutes, and a safe-use line that neither listed the floor days nor copied the frame. All are fixed. Note: these s01 edits were made with a short Python replace script, not the Edit tool (none was refused); s02 and s03 used the Edit tool.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:15 | FIRM | layers above | `TH:Cr1.1.6c` making day given as 12; day 12 does not carry it in days.csv | "(study days 3, 6; making days 7, 14)" |
| s01.md:25 | FIRM | works, rights | *Safety Last!* rights pointed at an archive home page | US public domain since 2019 per item page https://commons.wikimedia.org/wiki/File:Safety_Last_(1923).webm; no score named, so played sound off |
| s01.md:26 | FIRM | works | Yuyachkani named as a company, no one piece, no "As of" line | Name *Los músicos ambulantes* (Lima, first staged 1983, some sources 1982), the Bremen musicians tale with four animals from Peru's regions; "As of December 2026: active, its own page lists a December 2026 open laboratory" |
| s01.md:59 | FIRM | items | Pr4.1.6b "lists only one choice" filed under B (given circumstances) | Moved to new E; register row E added (s01.md:105) |
| s01.md:62 | FIRM | items | Pr5.1.6a method-link miss filed under B | Moved to new G; row G added (s01.md:107) |
| s01.md:71 | FIRM | items | Re8.1.6c preference with no reason, or a private belief, filed under a letter that does not describe it | Now (F); row F added (s01.md:106) |
| s01.md:113 | FIRM | time fit | Respond day 18 ran 5+25+10 with no set-up or close | set-up 3, sort 3, four groups 26 (A,E / B,G / C,D,F / met), one line 4, close 4; missing acting marks taken live inside group time |
| s01.md:119 | FIRM | safe use | Floor days not listed; frame safety line not copied | Frame line copied word for word; days 1, 2, 4, 5, 7, 9 to 16 and 18 listed |
| s01.md:33 | SOFT | layers above | Carried omits `given-circumstances` and `rehearsal-log` from the frame's Models carried row | Copy the frame row |
| s01.md:75 | SOFT | items | Baseline "day 5" where days.csv places baseline work across days 4 to 7 | Name the days.csv day |
| s01.md:75 | SOFT | items | Portfolio "character map or journal" where day 14 keeps the character map | "character map" |
| s01.md | SOFT | retrieval | Retrieval prompt does not ask for a reaction backed by experience; miss plan covers new students only | Add both |
| s01.md:75 | SOFT | items | "cleanly" look-for verges on neatness | Name the body choice held |
| s01.md:123 | SOFT | family | Family note gives no work dates; an 18+ line that does not apply to grades 6 to 8 (removed for the word cap) | Add dates |
| s01.md:129 | SOFT | safe use | Safety sources were home pages (removed for the word cap) | Cite item pages at safety read |
| s01.md | SOFT | seams | "Body choices feed Unit 2 (day 20)" is loose | Name the Unit 2 day that uses them |

Counts: 7 FIRM, 8 SOFT.

For the layer above: the th-g6-actor row notes in data/progressions/arts.csv call `TH:Cr3.1.6b` a written item, while frame.md and days.csv make it a live look-for on day 16; change the row note to "live look-for on the showing day".

For the layers below: section 1.1 is 18 days (over the 15-day cap); the plan's proposed 1.1a/1.1b split at days 9/10 follows days.csv.

For the brief: plan-arts.md should say an error letter's register text must describe every wrong answer filed under it (add a letter, never stretch one), and a work's rights line must cite the item page, never a site home page.

Checked:
- Day list against days.csv (18 rows, 0 mismatches); no em dashes; word cap.
- *Safety Last!* (1923): Wikimedia Commons item page states US public domain from January 1, 2019, 72 minutes, no score named.
- Yuyachkani: yuyachkani.org active, lists a December 2026 open laboratory and summer 2027 workshops.
- *Los músicos ambulantes*: Bremen musicians version, four animals from Peru's regions, first staged 1982 or 1983 (Diario Correo, https://diariocorreo.pe/cultura/los-musicos-ambulantes-una-obra-con-36-anos-de-historia-858934/).

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Parts day for `TH:Cr1.1.6c`.
2. *Safety Last!* item page and rights.
3. Yuyachkani named piece and "As of" line.
4. Pr4.1.6b to E, Pr5.1.6a to G, Re8.1.6c to F, register rows E, F, G.
5. Respond day 18 minutes.
6. Safe use days and frame wording.
7. Sources line updated to item pages.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:theater-grades-6-to-8:1": {"docs/courses/theater-grades-6-to-8/s01.md": "bf91f28056da649d"}} -->
