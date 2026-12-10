STATUS: FAIL
Line: unit media-arts-grades-k-to-2 01 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s01-unit-read-gemini.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in media-arts-grades-k-to-2-s01-unit-final-recheck.md. The full read follows.


I read docs/courses/media-arts-grades-k-to-2/s01.md in full (and its plan_facts.py view) against the frame's unit 1 row, the Seams, Models carried, Course-level checks and Cross-subject lines, the scope's unit 1 section, days.csv days 1 to 18 (every column), the ma-k-read and ma-k-society progression rows, the words-file lines for the four ids, APPROACH, UNIT-PLAN, the arts lens and the plan-arts.md "Settled" list. Day span, kinds, ids by day, rotation and end days, the talk-check minutes, the Cn11 story-character option, the readiness line and the Day list all agree with the layers above. As found, the read failed on four FIRMs. Two broke the Settled list: the Keïta work was a generic "Untitled" with an unsupported date, and all three works were linked only to site home pages with "browser check". The safety line inverted the screen rule. Error letter B held two misconceptions. All four are fixed in the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s01.md:18, 126, 128, 133 | FIRM | work and fact (Settled: one specific piece and date) | Keïta was named as a generic "Untitled (Bamako Studio Portrait)", c. 1952 to 1955, with no object behind it. The rights line pointed to "metmuseum.org / moma.org; exact object URL needs browser check" | Named The Met's object 1997.364, *Untitled [Seated Woman with Chevron Print Dress]*, Bamako, 1956, printed 1997, and its page. Gave Keïta's dates and the studio's purpose. Set the family note date to 1956 in both languages |
| s01.md:17, 19, 133 | FIRM | rights line not checked on the item's page (Settled: never an archive home page) | Muybridge was cited to https://www.loc.gov/ and Westerkamp to her home page, both with "browser check". The Muybridge purpose was missing | Muybridge now names the "Sallie Gardner" row, June 19, 1878, made for Leland Stanford, citing LOC item 97502309 and the National Gallery of Art page (public domain). Westerkamp links her own page for the piece, with the line "As of December 2026: ... living and still working" |
| s01.md:123 | FIRM | safety content wrong | "max 10-minute screen breaks" turns the frame's rule (no child at a screen for more than about ten minutes at a stretch) into a limit on breaks | Replaced it with the frame's rule. Added day 1 to the card-edge days (SOFT, same line) |
| s01.md:107, 45, 54, 62, 118 | FIRM | error register (UNIT-PLAN field 6, Settled: one misconception per letter) | B was "one hand or aiming near a classmate's face", so the items filed two different errors under one letter | B is now the one-hand hold. New G is aiming at a face. Items and respond groups are re-lettered |
| s01.md:7 (removed) | SOFT | pipeline note in plan | The "Proposed section breaks" line belongs in the pull request. It was removed to stay under the word cap | (done) |
| s01.md:126, 128 | SOFT | family note | "(students 18 or older decide for themselves)" does not fit kindergarten | Removed (word cap) |
| s01.md:20 | SOFT | showing audience | The audience is implied ("tells a partner"), not named | Add "for the class" |
| s01.md:24 | SOFT | carried | The rules card is "withdrawn 13, from memory 13", but the step cards are "withdrawn 13, from memory 14". The two lines do not match | Make them match |
| s01.md:123 | SOFT | safe use | No explicit surface or space line for table days (tables and set-down are only implied) | Add "at tables, tools set flat on the table" |
| s01.md:13 to 21 | SOFT | style | Slash chains ("picture/sound", "Canadian/German") and "vs." | Plain words |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none.
For the layers below:
- Section 1.1 is 18 days. The plan's proposed breaks (days 1 to 8 and 9 to 18) follow days.csv. They are now out of the plan and are for the lead.
- Day 7: the artist's page for Kits Beach Soundwalk has no audio excerpt. The section plan must say where the teacher hears the piece (a linked stream or the published recording), never a copied file.
For the brief:
- Name the museum object number or the library item id, never a site home page.
- Write the frame's screen rule word for word ("no child at a screen for more than about ten minutes at a stretch").
- An error letter joined by "or" is two letters.

Checked:
- Day list, header counts, days by kind, ids per day, and observe and end days against days.csv.
- Talk-check minutes 5 + 5 + 21 + 4 + 5 = 40, and respond day 5 + 25 + 5 + 5 = 40.
- Retrieves column empty for days 1 to 18.
- Cn11.1.Ka story-character option, marked the same.
- Look-fors: none judges talent, speed, neatness, effort or identity.
- Family note in English and Spanish, asking the family's yes.
- Web:
  - National Gallery of Art page for The Horse in Motion: 1878, Sallie Gardner, Stanford, public domain.
  - LOC item 2007678037: "No known restrictions". The LOC 97502309 page refused the fetch; its title came from search results.
  - The Met 1997.364: Keïta, about 1921 to 2001, Bamako, 1956.
  - Westerkamp's own page for Kits Beach Soundwalk: 1989, voice and two-channel audio, Kitsilano Beach.
  - Westerkamp living: Wikipedia (September 2026 copy, no death date), plus 2026 events in search results.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Works lines 17 to 19: specific Muybridge, Keïta and Westerkamp pieces with purpose and item-page rights.
2. Field 10 sources (line 133): the item URLs. Family note (lines 126 and 128): Keïta date set to 1956.
3. Safe use (line 123): the screen rule restated; day 1 added to the card-edge days.
4. Error register: B split into B and G, with items on lines 45, 54 and 62 and the respond groups on line 118 re-lettered.
Word cap kept by removing the section-break line and the age-18 clause.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:1": {"docs/courses/media-arts-grades-k-to-2/s01.md": "c8db0a7b56046d9c"}} -->
