STATUS: FAIL  
Line: section world-history-i 5.3

I read the complete section plan, all eight pieces, the three day pages, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The section covers the intended agricultural, textile and market comparisons and protects the distinction between medieval Egyptian trade and later European imports. One FIRM stands. The English rotation students apply on day 71 reverses the sequence they learned on day 69. Correct that model and its key before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `study-71.md:32-37`, `study-69.md:48-53`, `d071.md:132-137`, `items.csv:597` | FIRM | content | Day 69 teaches winter crop, spring crop, fallow on each plot. Day 71 starts with winter, spring, fallow across the three fields and moves each use **right**. The next row consequently reads fallow, winter, spring. The western plot goes from winter to fallow, reversing the taught sequence. The P71-2 key reinforces the reversal by moving spring grain onto resting ground. This contradicts the day 69 model that `ledger.csv:392,1187` identifies for application and review on day 71. [Feeding Medieval England, chapter 4](https://ora.ox.ac.uk/objects/uuid%3A2f0be14f-9f3f-4665-bb64-d75086515109/files/rdv13zw08c#page=131) describes winter sowing followed by spring sowing. | Change “right” to “left” in both day 71 copies. The next row should read spring grain, fallow, winter grain. Revise P71-2's example and sample to describe preparing the eastern resting ground for winter grain. Retain the shared maintenance judgment. |
| `u05-3.md:28,34-35`, `items.csv:559-561` | SOFT | other | Three quotations presented as the actual questions differ from their item rows. E70's row explicitly asks for the distinction between visible and inferred work. The plan's quotation leaves that requirement implicit. The other two differences are minor. | Copy the current stems of `s05-X70`, `s05-X71` and `s05-P71f` verbatim into field 3. Preserve their existing keys and cases. |
| `u05-3.md:66`, `ledger.csv:334-335` | SOFT | ladder | The placement of the grade 6 reference makes the plow and fallow appear to come from the same section. The ledger locates the plow in u04-1 and fallow in u02-2. | Write “Review the plow from grade 6 u04-1, day 41, and fallow from grade 6 u02-2, day 17.” |
| `u05-3.md:145`, `sources.csv:421,434,490` | SOFT | other | Field 11 still calls the Niger evidence and crop routes sources to check. The register now contains teaching sources, but the teaching and reserved selections are difficult to distinguish from the short credits. The U5-32 title also contains a corrupted place name. | Name U5-59 for Niger practice, U5-61 for branching canals, U5-32 for the teaching selection on exchange, and U5-4 for E69. Specify the nonreserved passage used for the proposed route. Correct Córdoba in the register. |
| `study-70.md:27-31`, `d070.md:152-156` | SOFT | content | The standalone study note presents preparation, spinning, weaving and printing in production order immediately above the ordering exercise. The embedded student page deliberately separates those definitions. A teacher using the standalone piece gives substantially more help. The unseen exit remains separate. | Use the embedded page's unordered production definitions in `study-70.md` as well. Keep the explanation of a necessary link and the allowance for different finishing orders. |

Counts: 1 FIRM, 4 SOFT.

**Data fixes for the lead**

- `items.csv`, `s05-P71-2`, `answer` and the meeting example in `samples`. Replace “As spring grain shifts east onto resting ground, neighbors may need to prepare that field together before sowing” with “As winter grain shifts onto the resting eastern field, neighbors may need to prepare that field together before autumn sowing.” Retain the dense-soil explanation, alternative-answer allowance and both look-fors.
- `sources.csv`, `U5-32`, `title`, `citation` and `why`. Replace `C�rdoba` with `Córdoba` wherever that corrupted spelling occurs in the row.

**For the layer above**  
None. The unit's agricultural requirements can be met with the corrected rotation.

**For the layers below**

Carry the corrected rotation instruction into `d071.md:132`. The additional day-level observations appear in the days report. The rotation fault is counted once here.

**Checked / not checked**

- Read fields 1 through 11, all three planned day blocks, the opener, three study sheets, three exit evidence slips and the French field strip.
- Checked `s05.md` in full, relevant frame and scope lines, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN, the specified repository rules, kit lessons and the applicable Kit 21 word-count rules.
- Checked day, item, wrong-answer, standard-part, error, materials, handback, hard-to-see, source and ledger records. No missing referenced item ID among the three day files.
- Checked the agricultural evidence against [Jenne-jeno](https://laulima.hawaii.edu/access/content/user/millerg/ANTH_151/Anth151Unit3/Nubia2.html), [Columbia's Song rice account](https://afe.easia.columbia.edu/songdynasty-module/tech-rice.html), [McIntosh's Middle Niger study](https://agrarianstudies.macmillan.yale.edu/sites/default/files/files/colloqpapers/17mcintosh.pdf#page=6), [Butzer and colleagues, p. 501](https://sites.utexas.edu/butzer/wp-content/uploads/sites/6106/2017/07/Butzer-1985-IrrigationEasternSpai.pdf#page=23), [Agresta's irrigation discussion](https://api.pageplace.de/preview/DT0400.9781351809795_A41480738/preview-9781351809795_A41480738.pdf#page=31) and [Hamerow's lecture](https://www.gresham.ac.uk/watch-now/agricultural-rev). McIntosh and Butzer were available through indexed selections. The precise route passage in [Butzer's 1994 account](https://sites.utexas.edu/butzer/wp-content/uploads/sites/6106/2017/07/Butzer-1994-IslamicTradiationAgeroecolog-1.pdf) remains unverified. Browser check.
- Columbia's separate “New Varieties of Rice” passage supports the hillside teaching example. I found no sufficient basis to declare the reserved labor passage disclosed.
- Checked textile attribution, dates and trade against [30.112.32](https://www.metmuseum.org/art/collection/search/448526), [30.112.38](https://www.metmuseum.org/art/collection/search/448532), [Shaikh](https://www.metmuseum.org/essays/red-sea-textile-trade), [Barnes](https://jameelcentre.ashmolean.org/collection/7/10236/10318), [the Kala Cotton Initiative](https://www.khamir.org/crafts/kala-cotton), [Indian textiles](https://www.vam.ac.uk/articles/indian-textiles) and [European-market record 229490](https://www.metmuseum.org/art/collection/search/229490).
- Both verbose dayshape reports ran. Neither identified section 5.3 or its three days. Findings elsewhere in the course were excluded. `frame.py check world-history-i` returned zero failures.
- The full filtered lesson check stopped because the sandbox provided no writable temporary directory. The focused `lesson_course.py world-history-i 69 71` check without rendering returned zero failures for the three days and eight pieces. Printed page count and slip fit remain unverified.
- No classroom trial or visual-quality review. The anticipated student errors are the plan's memory-based predictions. No historical finding above rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:5.3": {"courses/world-history-i/u05-3/e69.md": "549a8ca2b1efad94", "courses/world-history-i/u05-3/e70.md": "fe6987d6c25fdbb7", "courses/world-history-i/u05-3/e71.md": "55bf33f0bfb88bd0", "courses/world-history-i/u05-3/field.md": "2ca847f4f2bec75d", "courses/world-history-i/u05-3/opener.md": "9bcab22e9666eb43", "courses/world-history-i/u05-3/study-69.md": "2ab70b9d4035fc76", "courses/world-history-i/u05-3/study-70.md": "bbfa34274e981853", "courses/world-history-i/u05-3/study-71.md": "128efb2bd37a5e7f", "docs/courses/world-history-i/u05-3.md": "a1e26cd62c98e194"}} -->
