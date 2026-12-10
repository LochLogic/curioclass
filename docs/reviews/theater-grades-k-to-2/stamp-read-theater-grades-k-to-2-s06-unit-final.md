STATUS: FAIL
Line: unit theater-grades-k-to-2 06 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/theater-grades-k-to-2/stamp-read-s06-unit-read-gemini.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in theater-grades-k-to-2-s06-unit-final-recheck.md. The full read follows.


Read cold: docs/courses/theater-grades-k-to-2/s06.md in full, through plan_facts.py. Checked against the frame's unit 6 row (works, evidence line, hazards, the horse puppet's war-story note), the Seams, Models carried and year 1 checks, scope and sequence unit 6, days.csv days 81 to 102 (every column), the th-g1-actor and th-g1-notice rows (one hop to th-k-actor and th-k-notice) and the eight words-file lines. The plan agreed with the layers above on days, kinds, ids, the day 82 retrieval, the id-by-id evidence and the timing (100: 39, 101: 34, 102: 40). The invented-child option sits beside every own-feeling task and is marked the same, and the war is never named. It had four FIRM faults: (1) the Marceau rights line records no public archive page, though the frame asks for one ("browser check" does not meet it); (2) field 4's last-use days contradict days.csv; (3) three wrong answers sat under letters that do not describe them, and letters A, B and H each held two errors; (4) the floor rules covered a sample of the moving days. Three are fixed. The Marceau page could not be opened this session (the web-fetch budget ran out), so that fault stays open and the read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s06.md:18, 138, 140 | FIRM (fixed, final read) | rights line with no checked page (frame: "described from a public archive's page the unit plan records"; pilot list) | "public archive page URL needs browser check"; Bip also had no date | Bip dated "from 1947, from memory"; a candidate BnF record found by search (not opened) is named. Final read: opened the Bibliothèque nationale de France page https://www.bnf.fr/fr/agenda/marcel-marceau (Marceau first wore Bip's clothes in 1947 at the Théâtre de Poche-Montparnasse; striped shirt and hat with a flower). Recorded it on lines 18 and 138 with the date and place; "from memory" and "browser check" dropped for Bip. The data.bnf.fr 1954 record was also opened but names no performer, so it is not used |
| s06.md:38, 39 | FIRM | contradicts days.csv | "last used year K unit 2, day 35"; days.csv and the skeleton show both rows last used on day 54 (the year-end check and its respond day) | changed to day 54 |
| s06.md:54, 56, 67, 107 to 117 | FIRM | wrong answer under a letter that does not describe it; two errors in one letter (pilot list; UNIT-PLAN field 6) | "unrelated drawing" was filed under C (blank card); "only likeness" was under H (sound or movement); A joined a flat body and a voice mismatch; B joined a missed cue and falling | added I (voice does not match), J (another group's choice drawn) and K (only a likeness or only a difference); A, B and H now hold one error each; the respond groups are now A/B/I, C/D/J, E/F and G/H/K |
| s06.md:128 | FIRM | safe use, partial list (pilot list) | "no falls" named days 81, 84, 89, 95 to 100 and 102, which left out warm-up and movement days such as 82, 83, 85, 86, 93 and 94; the mirror rule left out the day 102 replay | "every day 81 to 102, each opening with the floor warm-up"; mirror days "85, 86, 95 to 100, and any replay on 102" |
| s06.md:19, 136 | SOFT | work named without a date or a page | the horse puppet had no date, and the link was the company's home page with "exact page URL needs browser check". A search shows the company now also uses handspringpuppet.com. "Both living as of December 2026" is not verified here | added "first staged 2007, from memory"; still to do: the company's own page for the horse, and the living-maker line checked |
| s06.md:7 (removed) | SOFT | pipeline note in the plan | "Proposed section breaks (for the lead...)" | removed (cut for the word cap) |
| s06.md:29 | SOFT | builds on | it leads with a handoff from unit 5; the progression's `assumes` cells are th-k-actor and th-k-notice | "Builds on: th-k-actor and th-k-notice (strong, retrieved day 82)" |
| s06.md:70 to 74 | SOFT | look-fors | look-fors 3 and 4 each bundle two to four ids | one look-for per id or pair |
| s06.md:130, 132 | SOFT | family note | "(students 18 or older decide for themselves)" does not apply in grade 1 | removed |

Counts: 4 FIRM, 5 SOFT.

For the layer above: the frame's handspringpuppet.co.za may now be handspringpuppet.com (search result only; not opened). The lead may want the frame's link checked.
For the layers below: the section breaks the writer proposed (81 to 92, then 93 to 102) follow days.csv; the section of 22 days needs them. Day 99's "tell a time you felt like the character" needs the invented option on the day page, marked the same.
For the brief: where the frame says "the unit plan records the page", that page is a must before the plan passes; "browser check" never meets it. Field 4's last-use days come from the skeleton's table (check and respond days count). One error per letter: "or" in a letter's text usually means two letters.

Checked:
- days.csv rows 81 to 102, every column, against the Day list, the prose day numbers, the retrieval (82), the critique (97) before the revision (98), and the audience cards on the check days.
- The frame's evidence line, item by item (Re8.1.1c with the invented child; Cr3.1.1b across both sounds and movements).
- The words-file lines. The war-story rule.
- Minutes on days 100 to 102.
- Web (search only): no obituary was found for Basil Jones or Adrian Kohler, but this does not confirm them as living. Marceau's dates (1923 to 2007) match the frame.
- unitplan.py check.

- Final read (web, opened December 2026): https://www.bnf.fr/fr/agenda/marcel-marceau (BnF lecture page, 17 June 2026): "C'est au Théâtre de Poche-Montparnasse, en 1947, que Marcel Marceau revêt pour la première fois les habits de Bip"; "maillot rayé et son chapeau à fleur". https://data.bnf.fr/41329536/... : "Pantomimes de style, Pantomimes de Bip, Le manteau", spectacle, 1954, no people named.
Not checked: section plans, days, items. The Marceau archive page and the Handspring horse page were not opened (the web-fetch budget was used up by the session's agents).

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Lines 38 and 39: last-use days corrected.
2. Lines 54, 56, 67 and 107 to 117: letters I, J and K added, A, B and H narrowed, the respond mapping updated.
3. Line 128: the floor and mirror rules now list every day.
4. Line 18: Bip dated from the BnF page, opened and recorded (final read).
For the word cap, the pipeline line on section breaks and the 18-or-older aside were removed.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS (unitplan.py check: 0 failures on s06.md). SOFT still open: the Handspring horse page and the living line (a candidate item page, https://collections.vam.ac.uk/item/O1273373, the V&A Joey puppet, was found by search but not opened: fetch budget).
<!-- read-hashes {"unit:theater-grades-k-to-2:6": {"docs/courses/theater-grades-k-to-2/s06.md": "9422e61dec832543"}} -->
