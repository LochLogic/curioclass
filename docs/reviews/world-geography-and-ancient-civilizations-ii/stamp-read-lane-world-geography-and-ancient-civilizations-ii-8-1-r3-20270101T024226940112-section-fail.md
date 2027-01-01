STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 8.1

I read the complete section plan, all 13 supporting pieces, the unit plan, the relevant course rules and ledger rows, and days 87–91. The sequence builds a coherent distinction between geographical reach, political authority and participation. Two FIRM findings prevent a pass. The speech evidence changes meaning between the cited translation and the teaching materials, and the supplied exit map layout conflicts with its printing instructions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:87`, `work-87.md:25–27`, `work-89.md:11–13`, `sources.csv:333` | FIRM | content | Unit plan `s08.md:14` requires government **by** the many. Work 87 says government **for** the many. Work 89 makes the many participants. The recorded [Crawley translation, 2.37](https://www.gutenberg.org/files/7142/7142-h/7142-h.htm) supports the benefit claim. The [Dale translation](https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0003.tlg001.1st1K-eng2/chapter:2.37/) also describes beneficiaries. These readings do not establish who actually governed. The first teaching question and the later participation test depend on that difference. This breaks the source rule in `lessons.txt:94`. | Use the [Jowett translation, book II, section 37](https://www.handprint.com/SC/THU/pelwar.bj.html), which explicitly places administration in the hands of the many. Credit that translation on both panels and record it separately. Give both panels the consistent paraphrase “Pericles says that many people share in governing Athens.” Leave who qualified open for investigation. |
| `case-87.md:7–21`, `d087.md:15` | FIRM | content | The print line requires two equal-scale maps side by side on each half-slip reverse. The piece puts the SVGs in separate paragraphs with intervening captions. The lesson renderer retains those separate paragraphs. The two drawings alone occupy 324 vertical pixels. Even at 12 point, four single-line text paragraphs, the heading and minimum paragraph spacing bring the height above the available 456 pixels, before the footer. The actual text wraps further. This breaks `lessons.txt:25,77`. | Put each date above its map in a shared two-column container, with the locator, symbol explanation and credit across the full width below. Retain both 252 by 162 drawings, equal scales and unmarked areas. Prepare two identical reverse panels matching the two slip positions. Check the resulting duplex print. |
| `work-87.md:9–33`, `work-88.md:9–35` | SOFT | other | Both reading sheets are close to or beyond the single reverse side promised by the day headers at the renderer's default 14-point size. A font-metric estimate gives approximately 947 and 988 pixels respectively before the footer, against 960 printable pixels. Actual pagination could not be tested. | Specify the course's 12-point size on these pieces, tighten paragraph spacing where needed and verify that each complete sheet, including credits and writing space, occupies one reverse side. |
| `case-88.md:9–11`, `case-91.md:9–11` | SOFT | content | Both identify their situations as invented but omit the maker and date supplied on the other cases. Section plan line 68 and unit plan line 65 call for provenance on the supplied panels. | Add a short credit to each, such as “Curio Class, 2026. Fictional dispatch for comparison” and “Curio Class, 2026. Fictional permit dispute.” |
| `u08-1.md:201` | SOFT | other | The outstanding-work paragraph still describes geographical and institutional source checking as future work although the corresponding `sources.csv` rows now carry checked dates. The sensitivity study remains a separately identified obligation. | Replace the obsolete source-check list with the outstanding print verification, translation correction and sensitivity-study status. Retain the untested timing and predicted-error qualifications. |

Counts: 2 FIRM, 3 SOFT.

**Data fixes for the lead**

- In `sources.csv`, add `GR8thJ` with kind `reference`, title `History of the Peloponnesian War 2.37`, author `Thucydides`, citation `Thucydides 2.37, Benjamin Jowett translation`, URL [Jowett text](https://www.handprint.com/SC/THU/pelwar.bj.html), rights `public domain. Historical translation by Benjamin Jowett.`, difficulty `Short supported reading`, why `Pericles' claim about participation in government`, days `87 89`, use `teach`, status `checked: 2026-12-31`. Remove `87 89` from `GR8th.days` if those days no longer use Crawley. Preserve its later uses.

**For the layer above**

- `days.csv:88–89,91` understates or misattributes assessed coverage. Under `data/plans/README.md:61–76`, `none` is for genuine setup. Locating Greece, connecting three cities to their geography and distinguishing jury selection are substantive goals. The existing day 99 items now cover them. Update the `shows` cells without weakening the daily questions.

| Day | Replacement `shows` |
|---|---|
| 87 | `Greece on a historical map of the Mediterranean = s08-E1; how far its influence reached, about 1200 to 300 BCE = s08-X87 s08-E1` |
| 88 | `Why mountains made city-states = s08-E2; the sea made traders = s08-X88 s08-E2; Athens, Corinth, Sparta = s08-E1 s08-E2; colonies from Spain to the Black Sea = s08-E1 s08-E2` |
| 90 | `Assemblies and councils that made laws, selection by lot = s08-X90 s08-E3c; juries = s08-E3c; Solon and Cleisthenes writing down a constitution = s08-X90 s08-E3d` |

- Day 88's geographical influence claim needs an explicit mountain constraint in `s08-E2` if that item is to carry the first phrase above. Unit plan `s08.md:43` already includes that connection. Add “Explain one difficulty mountains created for travel” to the directions and accept a supported land-route constraint in the key. Preserve the existing city, settlement and exchange demands.
- The unit plan's sensitivity study at `s08.md:186` remains identified as owed. I did not establish its completion in this cold read.

**For the layers below**

The days report identifies the makeup-feedback conflict, the shortened day 88 route comparison and the smaller classroom implementation issues. The translation and exit-map findings above are counted only here.

**Checked / not checked**

- Read the required kit lessons first, then the section, pieces, days, unit plan, defaults, relevant frame and scope lines, engine and lesson rules, and targeted supporting CSV rows.
- Verified the geography against [Mycenaean Civilization](https://www.metmuseum.org/essays/mycenaean-civilization), [Greek colonization](https://cycladic.gr/en/essay/ellinikos-apoikismos/), [Greek settlement regions](https://www.worldhistory.org/Greek_Colonization/), [Hellenistic expansion](https://www.metmuseum.org/essays/art-of-the-hellenistic-age-and-the-hellenistic-tradition), [Empúries](https://www.mac.cat/ca/Visita-ns-Portada/Empuries-Portada-Seu/jaciment-empuries) and [Natural Earth rights](https://www.naturalearthdata.com/about/terms-of-use/).
- Checked institutional distinctions against the [Athenian Constitution](https://www.gutenberg.org/files/26095/26095-h/26095-h.htm), [Blackwell's account of Athenian democracy](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf), [Polis](https://www.worldhistory.org/Polis/), [Athenian Democracy](https://www.worldhistory.org/Athenian_Democracy/) and [Ancient Greek Government](https://www.worldhistory.org/Greek_Government/).
- Checked the SVG symbols, coordinates, route geometry, matching coastlines and scales from their source. Visual quality and physical print output were not assessed.
- Both requested day-shape reports and the course frame check passed. Direct read-only lesson checks found no FAIL in the 13 pieces. The full filtered lesson checker stopped because the sandbox had no writable temporary directory.
- The anticipated misconceptions are marked from memory in the plan. Timing estimates are untested. No historical finding above rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:8.1": {"courses/world-geography-and-ancient-civilizations-ii/u08-1/case-87.md": "22ba1fee4287a5b9", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-88.md": "c51fd955a0f05710", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-89.md": "223fdb335384e029", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-90.md": "0e879ac6c060f199", "courses/world-geography-and-ancient-civilizations-ii/u08-1/case-91.md": "22fc671a3b9633a3", "courses/world-geography-and-ancient-civilizations-ii/u08-1/family.md": "53806a827601de3e", "courses/world-geography-and-ancient-civilizations-ii/u08-1/opener.md": "a676fd34375340da", "courses/world-geography-and-ancient-civilizations-ii/u08-1/record.md": "ea385ea2226800ab", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-87.md": "33107e91ac07c95f", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-88.md": "9cb3afa06994b5ac", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-89.md": "aa61587199e216d8", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-90.md": "ca04734b332652f3", "courses/world-geography-and-ancient-civilizations-ii/u08-1/work-91.md": "1ca3b153c4511757", "docs/courses/world-geography-and-ancient-civilizations-ii/u08-1.md": "69d41185215afb4d"}} -->
