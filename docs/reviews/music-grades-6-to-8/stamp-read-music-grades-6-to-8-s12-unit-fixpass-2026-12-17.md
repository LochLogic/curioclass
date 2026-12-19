STATUS: PASS
Line: unit music-grades-6-to-8 12 (trusted final read)

I read docs/courses/music-grades-6-to-8/s12.md in full and checked it against the frame's unit 12 row (with unit 4's performing and hazard rules), the scope's unit 12 lines, and days.csv days 179 to 190 with their retrieves column. The day span, kinds, codes, concert check, respond day, baseline look, family's yes and concert minutes all match the layers above. The concert timing is 3 + 24 + 5 + 3 = 35 minutes.

As found, the plan failed on four hard faults:
- No samba de roda group was named. There was no performance source, setting, classification or "As of" line, which days.csv day 179 and the frame require. It linked only the IPHAN home page and left a "browser check".
- "Sambalelê" had no named published source, which the frame requires.
- Four wrong answers sat under error letters whose text did not describe them.
- Safe use named no days and left out several of the frame's rules.

All four are fixed in s12.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s12.md:21, field 2 | FIRM | layers above, rights page, living maker | No group named. Source, setting and classification were not recorded. Only home pages were linked, and a "browser check" was left in field 10. | Named the Samba de Roda de Dona Dalva of Cachoeira (founded 1958). It is heard on secular tracks in the Chamber of Deputies radio episode of September 22, 2024, and seen on the Carnaval do Pelô stage on February 16, 2026 (Bahia state photos). Both pages are linked, the sacred tracks are excluded, it is classed secular, and an "As of December 2026" line is added. |
| s12.md:22 | FIRM | layers above, unsupported claim | "Published Brazilian cultural/educator teaching" was never named. | Named Mário de Andrade, *Ensaio sobre a Música Brasileira* (1928), collected in Laranjal, São Paulo, with its IMSLP page and public domain basis. Call and response follows its verse and refrain, and clapping is the steady beat at a set level, with a note that the page prints only the tune and text. |
| s12.md:57 to 62, field 6 | FIRM | error letters | Four wrong answers were filed under the wrong letter: Cr3.1.8a under A, Pr6.1.8a under B, Pr5.1.8a under C, and Pr6.1.8b under D. | Added letter E (judges with no criteria) and letter F (rushes the clapping or shouts the call and response). Narrowed B. Reworded the C and D wrong answers to match their letters, and updated the field 7 groups. |
| s12.md:98, field 8 | FIRM | safety | Safe use named no days and left out frame rules: recording level, headphones, quiet seat, quiet rest, voice rest and water, no one made to sing alone, loose parts, and bells wiped. | Rewrote Safe use to name every playback day and every singing, clapping and playing day (the concert and day 190 included), with the frame's rules and unit 4's cleared front. |
| s12.md:24 | SOFT | words | The frame lists six words, but the plan has five ("practice" is missing). | Add `practice`. |
| s12.md:47 to 48 | SOFT | field 4 | The retrieval rows did not name mu-g8-document or mu-g8-read. | Fixed in passing: both ids are now named. |
| s12.md:62 | SOFT | look-for | "Poised stage presence" leans toward judging confidence. | Name observable manners instead: enters, waits, bows, faces the audience. |
| s12.md:57 | SOFT | look-for | "Applied honestly" judges effort. | Use "applied to named bars". |
| s12.md:66 (goal map, day 180) | SOFT | exit kind | Judging on the note is marked recognize, but it should be produce. | Mark it produce. |
| s12.md:29 | SOFT | carried | The critique protocol is "carried days 180, 182, 186", but days.csv places the critique on day 186 only. | Carry it on day 186. |
| s12.md:13 to 18 | SOFT | style | Slash chains such as "educator/cultural" and "stage/audience". | Write them out. |

Counts: 4 FIRM, 7 SOFT.

For the layer above: frame.md unit 12 says "Sambalelê" is performed with "the call and response and the clapping pattern as its published teaching gives them". The open, verifiable Brazilian source found, Andrade's 1928 *Ensaio* (on IMSLP), prints only the tune and text. Two Brazilian education pages that might describe a clapping game returned 403. The frame should allow the clapping to be the steady beat, or name a source that prints a pattern. Separately, days.csv day 181 retrieves "samba's roots in Bahia" to open "Sambalelê". Andrade collected the song in São Paulo, so the note should not tie the two together.

For the layers below:
- Section 12.1 plays only the secular tracks named in field 2, never "Minha Oyá" or "São Cosme".
- Day 179's "watch" uses the state photo gallery. If a video is wanted, pick one from the group's or a Brazilian public body's page and record its setting.
- The lead sheet must follow Andrade's 1928 tune and text.

For the brief: a frame's call for a "named published teaching" of a performance practice may have no open source that gives the practice. Readers should record what the source actually prints and send the gap up, not invent a pattern.

Checked:
- The day list matches days.csv. The kinds and the 35-minute concert fit. Retrievals on days 180 (mu-g7-revise, mu-g7-perform, mu-g8-document) and 181 (mu-g8-read) are handled. The baseline look is on day 184. The family's yes is in place for showing outside class.
- Web checks:
  - UNESCO page: listed since 2008. The samba is performed at Catholic and Afro-Brazilian religious occasions as well as spontaneous ones, its songs are responsorial, and the circle claps.
  - Rádio Câmara episode, September 22, 2024: its track list, with Dona Dalva described as nearly 97 and founder of the group in 1958.
  - Bahia state culture office page: the Carnaval do Pelô stage performance on February 16, 2026, led by singer Ana Olga.
  - Black Women Radicals feature of August 11, 2026: Dona Dalva, 99, interviewed in July 2026, with no death reported.
  - IMSLP "Sambalelê": Andrade's *Ensaio* (1928), collected in Laranjal, public domain.
- The gpef.fe.usp.br reports returned 403 and one returned 404, so I used other sources.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Samba de roda group, sources, setting, classification and "As of" line (field 2 and the hook). The "browser check" line in field 10 was removed and the sources now point to field 2.
2. The "Sambalelê" source is named, with its rights basis and practice (field 2), and a sensitive-ground line is added.
3. Error letters E and F were added, B was narrowed, and the item letters and field 7 groups were corrected.
4. Safe use was rewritten with every day and the frame's rules (field 8).

To stay under the word cap, I removed the Teaching moves line, the range note and the "18 or over" family-note sentences, and shortened field 10.

unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:music-grades-6-to-8:12": {"docs/courses/music-grades-6-to-8/s12.md": "aca0dd977ccd6a0c"}} -->
