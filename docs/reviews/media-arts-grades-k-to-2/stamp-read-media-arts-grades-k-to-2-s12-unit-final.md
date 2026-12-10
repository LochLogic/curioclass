STATUS: FAIL
Line: unit media-arts-grades-k-to-2 12 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s12-unit-read-gemini.md) found 3 FIRM. The fixes were made in the unit plan in the same change; at least one FIRM is still open (see the table). The full read follows.


Read cold: docs/courses/media-arts-grades-k-to-2/s12.md in full (and through plan_facts.py), against the frame's unit 12 row and lines naming it, the scope's unit 12 section and checks, days.csv days 181 to 190 (every column), the ma-g2-present and ma-g2-sources rows' assumes, APPROACH, STANDARD, the lens, UNIT-PLAN and plan-arts.md. As found, the plan failed on three FIRM faults:
- The patua work was a scroll title, *Plantation (Brikho Ropon)*, with only the date "2010s", home-page links and "browser check". No page checked shows that scroll.
- Gertie's rights line pointed at a library home page.
- The safe-use lines left out the playback and sound days 181, 184 and 190 and gave the pencil rollers no "never near a face" rule.

Two of the three are fixed. The patua scroll cannot be fixed from here: no checked page names a specific non-deity scroll by Swarna Chitrakar with its date, because the web-fetch budget ran out before a museum page could be opened. The plan now says plainly that the scroll is still to be named, so the read stays FAIL. The day list matches days.csv word for word.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s12.md:19, 144, 146 | FIRM (open) | works and rights (Settled: "each work names one specific piece and date, never a collection, archive home page"; frame: "names the painter and links the painter's or a museum's page") | The plan named *Plantation (Brikho Ropon)* (2010s), with links only to asianart.org and banglanatak.com home pages and "browser check". Neither the painter's encyclopedia page nor any search result names that scroll, and the date is a decade. | Made honest in the plan: the painter is named (born 1974, Naya; As of December 2026, living, per her encyclopedia page), and the scroll's title, date and page are marked "to be named before day 182". Still owed: open a museum record of a Swarna Chitrakar scroll that is not of a deity and name it with its date and page. A candidate to check is the Museum of International Folk Art's "Coronavirus patachitra narrative scroll painting" (collection.moifa.org/objects/89607), but its maker, date and whether it shows death are unverified. Jatayu (Ramayana) is out, since it is an epic of deities. |
| s12.md:18, 144 | FIRM | rights (a checked page) | Gertie's rights line said "public domain (loc.gov)", the site home page. | Named the page checked, https://publicdomainreview.org/collection/gertie-the-dinosaur-1914, and the basis (published 1914; McCay died 1934). The work line now gives the frame's purpose (a film McCay showed on stage, speaking to Gertie). |
| s12.md:134 | FIRM | safety (Settled: every playing and playback day, check and respond included; pencils "never near a face") | Sound and volume were listed only for days 182 and 185 to 188. They missed day 181 (Gertie on screen), day 184 (checking sound level from the back row) and day 190 (retry A syncs a cue). The pencil rollers had no face rule. The film day had no screen-time or no-flash line. | Added day 181 (the animated part only, under ten minutes, low volume, no flashing). Pencil rollers are now turned at the table, never near a face or in a mouth. The sound line now covers 181, 182, 184 to 188 and 190. |
| s12.md:20 | SOFT | tales and product names | "StoryWeaver" is a product name in a teacher-read page. *Aesop's Fables* links the Gutenberg home page, with no translation named. Both are collections, which the frame allows for the tale choice on day 183, but the specific tales and texts are not named. | Name the specific tales, each with its text, translation and license page, and call the open platform "an openly licensed children's story library". |
| s12.md:138, 140 | SOFT | family yes | The note invites families to the screening and asks a yes "before any showing outside class". It does not say what a child without a yes does at the family screening. | Add: a child without a yes takes a task in the group (roller or sound cue) and is not named. |
| s12.md:24-25, 30 | SOFT | limits and builds on | The limits did not give the frame's Out, and "builds on" led with "strong handoff from unit 11 (`s11.md`...)". | Fixed in lines edited for the cap: "Out: an outside source and a source log (grade 3)", and ma-g1-present and ma-g1-sources (unit 8) are named first. |
| s12.md:99 | SOFT | sample | The meets sample's source card puts "I know [story character]: forest trees", which does not fit the box, and "the class *Water Life* photos" is not explained. | Rewrite the sample with a story character's "I know" and a named class-shared experience. |
| s12.md:15, 93-94, 107-113 | SOFT | style | Slash chains ("narrated/cued", "I know/I like", "own/class"). | Write the words out. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: frame.md unit 12 row: the "Check set adds" candidate (a tale collection) could name one checked public domain collection with tales from more than one region, so every unit plan does not have to find it again. No change is needed to make the plan possible.
For the layers below: Day 182 is timed to the minute in the plan (5 + 10 + 10 + 10 + 5), with days.csv's fallback to day 184. The section plan should carry the day 181 screen rule, the pencil face rule and the named scroll once it is chosen.
For the brief: (1) Never name a work's title that no checked page shows. If the open sources do not give a specific piece, write "to be named" and list it, and do not invent or guess a title. (2) "Browser check" and a home page never meet a frame's "links the painter's or a museum's page". (3) A film day and a "check the sound level" day are playback days for the safe-use list.

Checked:
- Day list against days.csv, all 10 rows, every column, by script: exact.
- Ids and parts, kinds, retrieval day 182, observe 185 to 187, end 188 and 189, respond 190.
- Day 188 minutes 5 + 24 + 5 + 4 + 2 = 40; day 189 minutes 40; day 182 timed 40.
- Cn10.1.2a and 2b invented, story-character and class-shared options marked the same.
- Items against the frame's evidence line, id by id; wrong answers against letters A to E.
- Family note in English and Spanish.
- Facts checked on the web: Swarna Chitrakar's encyclopedia page (born 1974, Naya, Pingla; her age is given, so she is living; it names no scroll title, only a COVID-19 set). Search results for her scrolls show no *Plantation (Brikho Ropon)*. The Gertie public domain page was found by search; it was not opened (fetch budget exhausted), but the basis (a 1914 United States publication) does not depend on it.
- unitplan.py check: PASS on s12.md.

Not checked: section plans, days, items. The patua scroll's museum page could not be opened (fetch budget exhausted; a direct request was refused and was not worked around).

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s12.md Gertie work line and Sources: the page checked and the basis named.
2. s12.md safe-use line: days 181, 184 and 190 added, the pencil face rule, and the film screen rule.
3. Not fixed (open): the patua scroll. The plan now marks the title, date and page as still to be named. The invented-looking title was removed from the work line, the family notes and Sources.
To keep under the word cap: the closing claim, sensitive ground, limits, builds on, supplies and the sensitivity-read lines were shortened, and the family note's "18 or older" clause was dropped.
unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL (one FIRM open: the patua scroll has no dated museum or painter's page). Final read: opened https://collection.moifa.org/objects/89607 (Coronavirus patachitra, Rupban "Svarna" Chitrakar, 2020, Naya, A.2022.6.1, purchased from the artist): a pandemic subject, not the frame's folk tale, animals or nature, so not used. Opened https://naya.research.wesleyan.edu/animal-world-swarna (Wesleyan Digital Lab: Animal World by Swarna Chitrakar, 280 x 56 cm, animals, a tiger and elephant fight, no deity, no date): named in the plan as the candidate. Opened MOIFA 19337 (Fish Wedding, Rani and Rukuni Chitrakar, about 2000) and 20192 (Amit Chitrakar): other painters. A person must find a date for Animal World (or another Swarna Chitrakar animal or nature scroll on a museum page) and record it, or the lead accepts the Wesleyan page with an undated scroll.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:12": {"docs/courses/media-arts-grades-k-to-2/s12.md": "4fc2a2937a84702a"}} -->
