STATUS: FAIL
Line: unit theater-grades-k-to-2 05 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/theater-grades-k-to-2/stamp-read-s05-unit-read-gemini.md) found 5 FIRM. The fixes were made in the unit plan in the same change; at least one FIRM is still open (see the table). The full read follows.


Read cold: docs/courses/theater-grades-k-to-2/s05.md in full, through plan_facts.py. Checked against the frame's unit 5 row, the Seams and Models carried lines, the year 1 checks, scope and sequence unit 5, days.csv days 65 to 80 (every column), the th-g1-imagine and th-g1-show rows (one hop to th-k-imagine and th-k-show) and the six words-file lines. The plan agreed with the layers above on days, kinds, ids, the day 66 retrieval, the evidence line, the partner-class showing and the timing, but it had five FIRM faults: (1) the Turnip's rights line named an English telling the source does not hold, and pointed to site home pages; (2) field 4 gave last-use days that contradict days.csv; (3) two wrong answers sat under letters that do not describe them; (4) the floor rules left out day 65; (5) the family note treated the partner-class showing as needing no yes. Four are fixed. The first cannot be fully fixed here: days.csv day 65 and the frame require "a public domain English telling the unit plan records". I could not find and check one this session (the web-fetch budget ran out), so the rights line now says plainly that it is not yet recorded, and the read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s05.md:18, 126 | FIRM, unfixed in part | rights line, claim not supported (pilot list) | "public domain English telling such as William Ralston / *Russian Fairy Tales*", with gutenberg.org and archive.org home pages. The contents of Ralston's 1873 book list no turnip tale, and none of Magnus 1915 or Carrick's More Russian Picture Tales holds it either. No checked telling is named, as days.csv's day 65 note and the frame ask | removed the false example and the home pages; the line now says the Russian tale is public domain and the English telling is not yet recorded. Still needed: one public domain English telling of the turnip tale, named with its page and date, checked before day 65 |
| s05.md:37, 38 | FIRM | contradicts days.csv | "last used year K unit 1, day 17" and "day 16"; days.csv shows th-k-imagine last on day 54 (year-end check and respond) and th-k-show last on day 38 | changed to day 54 and day 38 (the rule's outcome, retrieval, is unchanged) |
| s05.md:54, 64, 99 to 105 | FIRM | wrong answer under a letter that does not describe it (pilot list) | "drops out of changed ending" was filed under B (reverting to the original ending); letter F held two errors (fewer than two gestures, unrelated movements) | added G (stops when the changed part comes) and H (a movement that does not fit); F is now one gesture only; the respond groups are now A/B/G and E/F/H |
| s05.md:116 | FIRM | safe use, partial list (pilot list) | the floor rules named days 66 to 80; day 65 also opens with the floor warm-up | "every day 65 to 80, each opening with the floor warm-up" |
| s05.md:120, 122 | FIRM | family's yes (APPROACH "Rights"; brief check 6) | day 78 is shown to a partner class, which is outside the class, but the note called it "inside school" and asked a yes only for other showings | the note now asks the family's yes for the partner-class showing; without it, the child shows the scene to their own class only (English and Spanish) |
| s05.md:7 (removed) | SOFT | pipeline note in the plan | "Proposed section breaks (for the lead...)" | removed (cut for the word cap); the breaks go under "For the layers below" |
| s05.md:28 | SOFT | builds on | it leads with "Strong handoff from Year K (s04.md day 64 ...)"; Builds on should come from the `assumes` cells (th-k-imagine, th-k-show) and the Seams row, each marked strong or weak | "Builds on: th-k-imagine and th-k-show (strong, retrieved day 66)" |
| s05.md:67 to 71 | SOFT | look-fors | look-fors 2 and 4 each join two ids (the vote card and the changed ending; the choice and the gestures) | one look-for per id |
| s05.md:126 | SOFT | sources | the unit 1 kamishibai collection page is named with no URL | carry the URL from s01.md |
| s05.md:120, 122 | SOFT | family note | "(students 18 or older decide for themselves)" does not apply in grade 1 | removed |

Counts: 5 FIRM, 4 SOFT.

For the layer above: none required. If no public domain English telling of the turnip tale can be found, the lead may want the frame and day 65's note to allow a Curio Class retelling "from Afanasyev's Russian telling (public domain)", with the Russian source's page named.
For the layers below: the section breaks the writer proposed (65 to 72, then 73 to 80) follow days.csv. The section plan should name the heap and no-contact pulling controls on day 72 as well, if the changed endings are acted that day.
For the brief: name the exact public domain telling of a traditional tale (book, year, page URL) before writing; "such as" an edition is not a source. Field 4's last-use days come from the skeleton's table, which counts check and respond days. A partner-class or other-class showing is a showing outside the class and needs the family's yes.

Checked:
- days.csv rows 65 to 80, every column, against the Day list, the prose day numbers, the retrieval (day 66), the vote card made on day 77 and scored with day 78, and the critique (75) before the revision (76).
- The frame's evidence line, item by item. The words-file lines. The progression rows and their assumes.
- Minutes: day 78 is 39, day 79 is 31 and day 80 is 40.
- The Cn10-style day 77 tie has its story option marked the same.
- Web: the contents of Ralston's Russian Fairy Tales (Gutenberg 22373), Magnus's Russian Folk-Tales (1915, Gutenberg 62509) and Carrick's More Russian Picture Tales (Gutenberg 23462). None holds the turnip tale.
- unitplan.py check.

Not checked: section plans, days, items. A public domain English turnip telling: none was found before the session's web-fetch budget ran out.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Lines 37 and 38: last-use days corrected.
2. Lines 54, 64 and 99 to 105: letters G and H added, F narrowed, the respond mapping updated.
3. Line 116: the floor rules now cover every day 65 to 80.
4. Lines 120 and 122: the yes for the partner-class showing is asked in both languages.
5. Lines 18, 126 and 128: the unsupported Ralston example and the home-page URLs are removed, and the telling is shown as not yet recorded. This one stays open.
For the word cap, the pipeline line on section breaks and the 18-or-older aside were removed.
unitplan.py check: 0 failures on s05.md. Result after fixes: FAIL (one FIRM needs a checked public domain English telling of the turnip tale). Final read: also searched and opened, with no turnip tale found: de Blumenthal, Folk Tales from the Russian (1903, Gutenberg 12851); Houghton, The Russian Grandmother's Wonder Tales (1906, Gutenberg 45214); Wikipedia "The Gigantic Turnip" (Afanasyev no. 89, ATU 2044) lists no English telling before 1931; the CU Boulder page is a 1997 in-copyright book. A person must find a pre-1931 English telling (for example by HathiTrust full-text search for "turnip" with "granddaughter" in children's readers, 1880 to 1930) and record its item page and date, or the lead lets the frame allow a Curio Class retelling from Afanasyev no. 89.
<!-- read-hashes {"unit:theater-grades-k-to-2:5": {"docs/courses/theater-grades-k-to-2/s05.md": "2f4cd268a7b59e9e"}} -->
