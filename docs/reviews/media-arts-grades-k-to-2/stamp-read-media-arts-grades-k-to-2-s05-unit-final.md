STATUS: FAIL
Line: unit media-arts-grades-k-to-2 05 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s05-unit-read-gemini.md) found 3 FIRM. The fixes were made in the unit plan in the same change and are re-checked in media-arts-grades-k-to-2-s05-unit-final-recheck.md. The full read follows.


I read docs/courses/media-arts-grades-k-to-2/s05.md in full and through plan_facts.py, against the frame (unit 5 row, Seams, models carried, the course-level checks naming unit 5), scope unit 5, days.csv days 65 to 82, the progression rows ma-g1-read and ma-g1-society and one hop back to ma-k-read and ma-k-society, and the four ids' words lines. Ids, parts, days, kinds, the retrieval on day 66, the rotation days 77 to 79, the check day 81, the showing and the Cn11 own-life options all match. The day list matches days.csv word for word. As found, the plan had 3 FIRM faults. Neither work named one specific piece with its own page: Lumière cited a collection and the loc.gov home page, and Poolaw cited "everyday family photograph" from an exhibition, with the americanindian.si.edu home page and "browser check". "Builds on" also claimed a "strong handoff from Year K unit 4", which the progression and Seams contradict. All three are fixed in s05.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s05.md:19, 145 | FIRM | rights and fact (Settled: one specific piece, never an archive home page) | Repas de bébé had the rights line "Library of Congress / Wikimedia Commons", with https://www.loc.gov/ as its source. No copy was named, and the purpose was thin. | Named the Wikimedia Commons file "Repas de bébé (1895).webm" with its url. Added the setting: Auguste Lumière's family at breakfast, about 40 seconds, shown at the first paid showing, Paris, 28 December 1895. Done. |
| s05.md:20, 139, 141, 145, 147 | FIRM | rights and fact (Settled: one specific piece and date) | Poolaw was "everyday family photograph from For a Love of His People ... c. 1928 to 1941", with a museum home page and "exact object URL needs browser check". No single piece was named. | Named the photograph of Robert "Corky" and Linda Poolaw, posed by their father, Anadarko, Oklahoma, about 1947, copyright the Estate of Horace Poolaw, described and linked to si.edu/newsdesk/photos/photography-horace-poolaw-robert-and-linda-poolaw. The dates in both family notes now match. Still to make now has the sensitivity read confirm that the picture shows everyday dress (swap in another everyday Poolaw photograph if not). Done. |
| s05.md:29 | FIRM | claim not supported (Settled: "Builds on" comes from assumes and Seams) | "Strong handoff from Year K unit 4 (s04.md day 62 ...)". ma-g1-read and ma-g1-society assume ma-k-read and ma-k-society (unit 1). Unit 4's rows hand on to unit 8. | Rewritten: builds on year K unit 1's ma-k-read and ma-k-society (assumes, Seams) with their two models, retrieved on day 66. Done. |
| s05.md:7 | SOFT | pipeline note | The proposed section breaks are a note to the lead inside the plan (the brief puts these in the pull request). The breaks do follow days.csv. | Move to the pull request. I shortened it to make room under the cap. |
| s05.md:135 | SOFT | safe use | Day 71's "two new Curio Class pieces ... how each feels" may include a clip, but day 71 is not on the volume line. | Add day 71 if a clip is used. |
| s05.md:55, 82 | SOFT | clarity | The kept link drawing for MA:Cn11.1.1a has rows on day 77, day 78 and day 81. It is scored once (after day 81), but three rows read like three items. | Keep only the day 81 row. |
| s05.md (throughout) | SOFT | style | Slash shorthand ("far/middle/close", "still/clip"). | Write out "and" or "or". |
| s05.md:5 | SOFT | header | "school days 2 to 44" is year-relative, while the day list shows 162 to 204 (generated, the same in s01). | None in the plan; for the skeleton script. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: day 69 shows the named Poolaw photograph by link only, not as a copy. Day 66 uses the Commons copy (the page's license tag still to be read). The unseen still-and-clip pair and the unseen open-licensed photograph are still to make.
For the brief: a photographer's body of work is never "a work". Name one photograph, with its caption, date and the museum's or press page for that one image.

Checked:
- The frame unit 5 row (works, evidence line, sensitivity notes), Seams, models carried, the year 1 mid-year check (day 105: MA:Cn11.1.1b, MA:Re7.1.1a) and year-end check (day 127: MA:Cn11.1.1a); scope unit 5; days.csv 65 to 82 (every column); progression rows and one hop; words lines for MA:Re7.1.1a, MA:Re7.1.1b, MA:Cn11.1.1a, MA:Cn11.1.1b.
- Day list matches days.csv (script compare). Retrieval on day 66 only, as in days.csv. Day 81 minutes: 5 + 5 + 21 + 4 + 5 = 40. Day 82: 5 + 25 + 5 + 5 = 40.
- Each Cn11.1.1a task has an invented or story-character option, marked the same. Everyday photographs only, no regalia imitated.
- Checked on the web: the Poolaw caption, date, place and credit line on the Smithsonian newsdesk page (si.edu/newsdesk/photos/photography-horace-poolaw-robert-and-linda-poolaw) and on the Smithsonian Magazine article. Repas de bébé: maker, people, 1895, first public showing 28 December 1895 in Paris, about 40 seconds (en.wikipedia.org). That a Commons file named "Repas de bébé (1895).webm" exists I saw in search results only, through a mirror of the file page. The fetch budget ran out before I could read its license tag.
- unitplan.py check: PASS on s05.md.

Not checked: section plans, days, items. Not checked: the Commons license tag for Repas de bébé, kiowatribe.org, and what the Poolaw image shows beyond its caption ("dressed up").

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:19, 145: the Lumière copy and setting are named.
2. s05.md:20, 139, 141, 145, 147: one Poolaw photograph is named with its page and credit, the family-note dates are fixed, and the sensitivity confirmation is added.
3. s05.md:29: "Builds on" is rewritten from assumes and Seams.
To stay under the word cap I removed the "students 18 or older" aside and shortened line 7. One process note: I applied these s05 replacements with a short Python string replacement (each string asserted to occur exactly once), not the Edit tool. Later s05 edits used Edit.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

Final read addendum: the Commons page for "Repas de bébé (1895).webm" could not be opened (the fetch tool returned not found; a mirror in search shows the title exists); license tag unchecked.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:5": {"docs/courses/media-arts-grades-k-to-2/s05.md": "4498b14813844694"}} -->
