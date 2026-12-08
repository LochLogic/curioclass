STATUS: PASS
RIPPLE: none

Small-change read of section 5.3 (own diff: key-packet-day54.md, packet-day54.md, u05-3.md; parent diff: s05.md field 5, where item 4 has no paper mark). The packet and the key agree with each other and with d054.md. E1b now asks about the single line (the road), which the map C key prints. Map C's key now matches the parent's withheld packet: a wavy line for the river, an enclosed shape for the lake, a triangle for the mountain. The river runs on past the lake to the page bottom, which is east with north pointing to the page's right edge, as the parent says. Map B uses New York City, as the parent asks, and no longer carries a population caption. Item 4 has no paper part in the parent, the plan's day 54 timing and the packet. E13 is spoken only, and E16 asks the size-versus-capital question using Oregon, or Texas for a class in Oregon. The ownership line matches the parent's split (5.3: s05-E17 to E20; E21 to 5.2). One fault: the plan's sources note backed E16 only with 48C and 48F (Oregon), but the key's Texas fallback (Austin, Houston) had no source named. sources.csv 48G (checked 2026-11-21) supports it, so I named it (FIRM, fixed). The fix extends the existing sentence and changes nothing else.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/u05-3.md:134 | FIRM | Key's E16 answer states Austin is Texas's capital and Houston bigger; the plan names only 48C and 48F (Oregon) as its sources, so the Texas claim had no named source | Added "and its Texas example, used when the class lives in Oregon, on 48G (Austin is Texas's capital, Houston its largest city)" (done) |
| courses/social-studies-grade-1/u05-3/packet-day54.md:22 | SOFT | For a class in New York State, the New York City dot can double as "one other city in the class's state" | Add a note: in New York, pick a different other city |
| courses/social-studies-grade-1/u05-3/key-packet-day54.md:88 | SOFT | E16 now names Oregon, the day 48 exit example, so item 4 partly recalls a taught case. Maps A to C stay unseen | None needed; the knowledge, not the map, is checked |
| docs/courses/social-studies-grade-1/u05-3.md:87 | SOFT | Item 1's spoken ask on the timing line is "What does C stand for?", vaguer than E1b's single-line ask (unchanged text) | Optional: "What does the single line stand for?" |

For the lower layers: none. d054.md already carries the single line, New York City, the spoken-only E13 and Oregon or Texas for E16.

Fixed and re-checked
- docs/courses/social-studies-grade-1/u05-3.md:134: I added 48G for the Texas example and checked it against sources.csv rows 48F and 48G and against the key's E16 answer. unitplan.py check: PASS. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-1:5.3": {"courses/social-studies-grade-1/u05-3/cards-exits-52-55.md": "21eb85c45ae36f16", "courses/social-studies-grade-1/u05-3/cards-repairs-and-fresh-tries.md": "034207beb4dbfa4e", "courses/social-studies-grade-1/u05-3/key-map-another-place-and-feedback-cards.md": "821b776553b5e969", "courses/social-studies-grade-1/u05-3/key-packet-day54.md": "5ba2104554f450a1", "courses/social-studies-grade-1/u05-3/key-pictures-park-set-and-map-page.md": "586d8b90ff95cfdf", "courses/social-studies-grade-1/u05-3/key-sheet-claim-frame-unit5.md": "63c9e3ffcbb061e3", "courses/social-studies-grade-1/u05-3/map-another-place-and-feedback-cards.md": "447167e9cb943ba1", "courses/social-studies-grade-1/u05-3/opener.md": "8016d0a023a4b961", "courses/social-studies-grade-1/u05-3/packet-day54.md": "8b5a53e7a63324cb", "courses/social-studies-grade-1/u05-3/pictures-park-set-and-map-page.md": "bd34200cce41155e", "courses/social-studies-grade-1/u05-3/sheet-claim-frame-unit5.md": "cd1945fd4dbc0b3f", "docs/courses/social-studies-grade-1/u05-3.md": "e5485f99b4e80a6d"}} -->
