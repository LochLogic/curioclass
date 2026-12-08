STATUS: PASS
Line: section social-studies-kindergarten 5.1 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u05-1.md in full and all twelve pieces in courses/social-studies-kindergarten/u05-1/ (opener, day 41 holiday board and key, day 42 record and question cards, key for 42 and 43, King pages for day 43, day 44 holiday strip cards, exit cards 41 to 44 and key, A Thank-You Wall, Two Presidents, record sheet, family note). I judged them against s05.md, the days.csv rows for days 41 to 44, and the course frame. As found, the section had two FIRM faults. The plan said the "first president" line was cut, but the Two Presidents read-aloud and day 44 print it. The day 42 record card's source line sat after the Aquinnah quote, so it called the tribe's own page "a reference article read 2026-11-19". Both are fixed. Facts I spot-checked hold: the Aquinnah page says the Wampanoag assisted the Pilgrims, still occupy Aquinnah and are governed by a Tribal Council; the Emancipation Proclamation date is right; the Juneteenth line matches the unit plan word for word. The timings fit (25, 28, 25 and 29 minutes).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u05-1.md:99 | FIRM | self-contradiction | The plan says "The first-president line is cut (no checked page)", but readaloud-two-presidents.md:12 and d044 both print "George Washington was the first president", sourced to a reference article read 2026-11-20. | Done: "Washington was the first president (a reference article, read 2026-11-20) and the law names the day for his birthday"; the "cut" sentence removed. |
| courses/social-studies-kindergarten/u05-1/cards-day42-record-and-questions.md:14 | FIRM | wrong source attribution | "Name the source aloud: a reference article ... read 2026-11-19" followed the Aquinnah quote, so it named the tribe's own page (read 2026-12-08) as a reference article. | Done: the source line moved to just after the record sentences ("Name the source of these record sentences aloud: ..."). |
| docs/courses/social-studies-kindergarten/u05-1.md:58 | SOFT | spelling | "neighbouring" is UK spelling. | Done: "neighboring". |
| docs/courses/social-studies-kindergarten/u05-1.md:8 | SOFT | wording | "item 1 is heard revised on day 49 and fresh on day 50"; the unit plan scores item 1 from the fresh scene on 50 or 51 and gathers holiday explanations on 48 to 49. | "item 1 is practiced here, gathered again on 48 and 49, and scored fresh on day 50 or 51". |
| courses/social-studies-kindergarten/u05-1/readaloud-a-thank-you-wall.md:26 | SOFT | stale description | It says the day 42 exit card shows "a visiting veteran and a harvest table". The exit shows a veteran, a costumes card and a record paper with a ribbon and a basket. | "(a visiting veteran, a costume night and a ribbon-and-basket record paper)". |
| courses/social-studies-kindergarten/u05-1/cards-day42-record-and-questions.md:20 | SOFT | wording drift | Card B reads "Who was at the 1621 meal?"; the plan (lines 77 and 108) says "Who shared the 1621 meal?". | Align the plan to the card or the card to the plan; the meaning is the same. |
| docs/courses/social-studies-kindergarten/u05-1.md:132 | SOFT | stale still-to-make | "Peters paraphrased and named" is still listed, although day 42 says the Peters statement is cut until a page is reached. | "(Winslow and Peters only once reached on a free page)". |
| courses/social-studies-kindergarten/u05-1/family.md:7 | SOFT | front matter | "spanish: later" is set, but the Spanish text is present. | Update the front-matter flag. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: none (d044 already prints the first-president line the plan now matches).

Checked:
- The plan against s05.md fields 2 to 9 and the days.csv rows 41 to 44 (goals, codes, item 1 ownership, exits E41 to E44 against the unit exit table, errors A, G and H, the H repair handed to 5.2 day 45).
- Every piece's facts and sources. I web-checked the Aquinnah history page.
- Every exit and key: one ask each, not given away, every right answer credited (the key for day 42 credits the flag and ship picks).
- Safety and sensitivity: no costume or acting, no family questions, Native nations in the present tense, unfair laws named plainly.
- Timings.
- The family note against field 9.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u05-1.md day 44 teaching line now matches the Two Presidents read-aloud on Washington as first president, with its source.
2. cards-day42-record-and-questions.md: the reference-article source line now sits with the record sentences, not after the Aquinnah quote.
3. Also fixed (SOFT): "neighbouring" changed to "neighboring" in u05-1.md.

Checks: unitplan.py PASS for u05-1.md. plan.py: no lines name u05-1. gate.py: 0 new failing findings (note lines only), no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:5.1": {"courses/social-studies-kindergarten/u05-1/cards-day41-holiday-board.md": "a5e0c052051cdd3a", "courses/social-studies-kindergarten/u05-1/cards-day42-record-and-questions.md": "df2a35c1504fb128", "courses/social-studies-kindergarten/u05-1/cards-day44-holidays-strip.md": "46459cf7b49065b8", "courses/social-studies-kindergarten/u05-1/cards-exit-41-44.md": "1e2f93a255365c9b", "courses/social-studies-kindergarten/u05-1/family.md": "a62da14bfa47faab", "courses/social-studies-kindergarten/u05-1/key-cards-41.md": "693b7fb30d5b11cb", "courses/social-studies-kindergarten/u05-1/key-cards-42-43.md": "8deb222ba9733520", "courses/social-studies-kindergarten/u05-1/key-exits-41-44.md": "525bc7e4294b4d4a", "courses/social-studies-kindergarten/u05-1/opener.md": "6cf04aaac3d74a09", "courses/social-studies-kindergarten/u05-1/pages-king-day43.md": "5ce1732b6a449a3a", "courses/social-studies-kindergarten/u05-1/readaloud-a-thank-you-wall.md": "47c76f95592ca0bb", "courses/social-studies-kindergarten/u05-1/readaloud-two-presidents.md": "9c46a58c982be3c6", "courses/social-studies-kindergarten/u05-1/record.md": "338c74ba943b5731", "docs/courses/social-studies-kindergarten/u05-1.md": "67c091d746cfeae9"}} -->
