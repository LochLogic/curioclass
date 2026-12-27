STATUS: FAIL  
Line: section world-history-i 5.2

I read the complete section plan, opener, both study sheets and both exit pieces against the unit plan, course rules, relevant data and cited sources. The historical sequence and assessment design hold. One student-facing piece supplies an answer that students are supposed to infer. Correct that piece before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| study-68.md:15 | FIRM | key | The final sentence explicitly supplies the network account's inability to identify a mill's first craftworker. `items.csv:592`, s05-P68-2(a), asks for a limit of that same network evidence and credits essentially this answer. The sheet is a student blank listed in `materials.csv:138`. This breaks the same-question copying rule in AGENTS.md:110-115. The embedded version at d068.md:131-133 already avoids the disclosure. | Delete the final sentence beginning “A network account can suggest contact”. Keep the two attributed histories and the blank for the network limit. Make the standalone sheet match the embedded evidence. |
| u05-2.md:21,25 | SOFT | content | The quoted E67 and E68 prompts differ from the actual stems in `items.csv:556-557`. The surrounding instructions preserve the required reasoning, but the quoted versions omit some explicit directions. | Replace both quoted questions with the corresponding CSV stems verbatim. Retain the existing explanations and error examples. |
| u05-2.md:42-44 | SOFT | handoff | The register gives workshop and printing examples for day 69 as well as day 68. The receiving section uses the water survey and shipboard objects instead. Day 69 does address B, D and K, so no repair is lost. | Keep the workshop examples for day 68. For day 69 specify unsupported connections between survey dots, a survey date mistaken for first use, and a heading aid confused with a cargo list. |
| opener.md:8-14 | SOFT | other | The opener gives useful handling and sensitivity directions but little of the adult explanation and plain-language error register required by LESSON-DAY.md:30-34. | Add a short explanation distinguishing evidence of production, adoption and transmission, followed by the H, B, D and K misconceptions and the materials for each day. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: none.

For the layer above: In `s05.md:111`, qualify the A2 Meets sample's assertion that captured specialists carried weapon knowledge west. Replace it with “Mongol campaigns helped spread gunpowder knowledge west into Islamic lands. The forced movement of specialists offers a possible additional connection, but these records do not identify the carriers.” [World History, section 17.3](https://openstax.org/books/world-history-volume-1/pages/17-3-gunpowder-and-nomads-in-a-transitional-age) supports transmission with armies. [Columbia's Mongol history](https://afe.easia.columbia.edu/mongols/main/transcript.pdf) and [Encyclopaedia Iranica](https://www.iranicaonline.org/articles/iran-ii2-islamic-period-page-3/) support the movement of craftworkers without establishing that particular transmission. The section already preserves this uncertainty.

For the layers below: No separate day FIRM. The embedded day 68 evidence correctly omits the answer disclosed by the standalone piece.

Checked / not checked:

- Read `lessons.txt` first, then the assigned files, unit plan, relevant frame and scope lines, defaults, engine and lesson rules, and applicable CSV rows.
- Both dayshape reports completed. Neither named section 5.2 or days 67-68. Other sections had findings. `frame.py check world-history-i` returned zero failures.
- Full `lesson.py check` stopped because the sandbox has no writable temporary directory. Its browser-disabled retry had not finished. The scoped `lesson_course.py world-history-i 67 68` check with browser rendering disabled returned zero failures for both days and all five pieces.
- Verified the printing chronology and technologies against the [British Library production record](https://idp.bl.uk/collection/51FDAEAFB4A24E2E9981692A98130BC8/), [Columbia printing history](https://afe.easia.columbia.edu/songdynasty-module/tech-printing.html) and [UNESCO Cheongju record](https://www.unesco.org/en/memory-world/baegun-hwasang-chorok-buljo-jikji-simche-yojeol-volii-second-volume-anthology-great-buddhist-priests).
- Checked [Columbia's gunpowder account](https://afe.easia.columbia.edu/songdynasty-module/tech-gunpowder.html), [navigation account](https://afe.easia.columbia.edu/songdynasty-module/tech-compass.html), [NOAA's European chronology](https://oceanservice.noaa.gov/education/dyw-make-compass.html), [Vanderbilt's mill history](https://exhibitions.library.vanderbilt.edu/papermaking/section/overview/), [Georgia Tech's paper history](https://paper.gatech.edu/sites/default/files/2021-04/History%20of%20Papermaking%20Around%20the%20World.pdf) and [UNESCO's Silk Roads account](https://whc.unesco.org/en/tentativelists/5500/).
- Verified E68's four dated records against [Schmidl, pp. 82-85](https://www.lancaster.ac.uk/jais/volume/docs/vol1/V1_4_Schmidl.htm), and locator geography against [Dover Museum](https://www.dover.gov.uk/News/Press-Releases/2023/New-Dover-Museum-Exhibition-Charts-History-of-Channel-Crossings.aspx), [Tripoli](https://www.geonames.org/266826/tripoli.html) and [Alexandria](https://www.geonames.org/361058/alexandria.html).
- No historical finding rests on memory. The anticipated student errors are identified as memory-based in the plan. Classroom timing remains an estimate. Physical printing and page fit were not verified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:5.2": {"courses/world-history-i/u05-2/e67.md": "990bdd681643600a", "courses/world-history-i/u05-2/e68.md": "73454e19b28f4c31", "courses/world-history-i/u05-2/opener.md": "4bbb0ea1f7b37e85", "courses/world-history-i/u05-2/study-67.md": "94237dbf067c6be2", "courses/world-history-i/u05-2/study-68.md": "109e8aae2a00534f", "docs/courses/world-history-i/u05-2.md": "ef4a125d14e13317"}} -->
