STATUS: PASS
Line: unit music-grades-6-to-8 11 (trusted final re-check of the fixed text)

This was a full read because drift was over 0.15. The first reader added a public domain recording for Finlandia (Stokowski, Victor 74698, 1921). The Butterfly Lovers line now has the composers' dates, Chen Gang's death in July 2026 and He Zhanhao's status. Selaocoe's track is now named as track 14 with its meaning and As of status. The baseline day was moved to day 171 to match days.csv, and field 8's safe use was rewritten by day. The unit agrees with the frame (works, the named track, the living status recorded), scope-and-sequence.md and days.csv on days 167 to 178, kinds, codes, the retrieves on days 168 and 170, and the day 177 check. Every changed fact I checked on the web holds. No FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s11.md:18 | SOFT | "An abridged version on one record side" is inferred: the archive.org item page does not say it is abridged, though one 78 side cannot hold the full piece. | Say "on one record side (about four minutes, so shortened)", or leave it as is. |
| s11.md:20 | SOFT | "His newer album, Four Spirits" is a live recording of his cello concerto, not a studio album. | Write "the live recording of his cello concerto Four Spirits". |
| s11.md (Error register) | SOFT | Error B covers two different faults, a missing accompaniment and miscounted beats, and two items use it. | Split it into B (no accompaniment) and D (bar math or staff alignment), and update the day 178 groups. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Finlandia: archive.org item, Philadelphia Symphony Orchestra, creator Stokowski, Victrola 74698, published 1921. It is public domain in the US as a recording published before 1926.
- Chen Gang died in Shanghai on July 18, 2026, aged 91 (Limelight, The Violin Channel, Interlude). He Zhanhao was born in 1933, and no report of his death was found.
- Selaocoe: "Ka Bohaleng / On the Sharp Side" is track 14 of "Where Is Home (Hae Ke Kae)" (Warner Classics, 2022). His NPR Tiny Desk concert was posted March 3, 2025. "Four Spirits (Live)" exists.
- Day list, retrieval rows, the Butterfly Lovers one-sentence framing, Finlandia instrumental only, and the family note in English and Spanish.
- Day 177 timing: 3 + 24 + 5 + 3 = 35 of 40 minutes.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:music-grades-6-to-8:11": {"docs/courses/music-grades-6-to-8/s11.md": "ff7097ff70bd2540"}} -->
