STATUS: PASS
Line: delta unit:visual-arts-grades-6-to-8:9
RIPPLE: yes

Kehinde Wiley's Obama portrait was removed (the owner's call). The day 129 hook now studies Rigaud's Louis XIV alone, and Morimura's day 142 self-portrait is named as the unit's second portrait. The Range line, sensitivity note, family notes (English and Spanish), goal map day 129 and Day list day 129 were updated to match. The unit was split into 9.1 (days 129 to 137) and 9.2 (days 138 to 146), with the day 145 items owned by 9.2. Everything matches days.csv, the scope (arc, candidate, sections) and the frame's unit 9 row, which already names only Rigaud, Samba and the candidate self-portrait. No Wiley or Obama is left anywhere in the course.

The check of the Morimura work found one FIRM. The unit named *Daughter of Art History: Princess B* (Iwaki City Art Museum) and described the artist "in a blue dress". The cited record (Art Platform Japan W1042895) confirms the title, the 1990 date, the medium and the museum. But it shows no image and no description, and no reputable open page with an image or description of Princess B could be found. So the dress claim is unsupported, the no-nudity claim cannot be checked, and students cannot see the work on day 142. The fix swaps to the same series' *Princess A* (1990, Wakayama Prefectural Museum of Modern Art). Japan's Agency for Cultural Affairs record (Cultural Heritage Online) shows the museum's image: the artist as the young Margarita in a wide pale court dress with red bows before a red curtain, fully clothed, suitable for grades 6 to 8. It is still Morimura's self-portrait, so the owner's call stands. Fixed; PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s09.md:23 (also :12, :27) | FIRM | *Princess B* is "described and linked" to a record with no image or description. The "blue dress" claim is unsupported by any source found, so the no-nudity suitability cannot be checked, and day 142 studies a work nobody can see. | Swapped to *Daughter of Art History: Princess A* (1990, Wakayama Prefectural Museum of Modern Art), described from the museum's image on `https://online.bunka.go.jp/heritages/detail/160174`; title updated on lines 12 and 27. |
| s09.md:9 | SOFT | The hook names "Morimura's self-portrait" without the title. That is fine since line 23 names it. | none |

Counts: 1 FIRM (fixed), 1 SOFT.
For the layer above: none (the frame, scope and days.csv day 142 say only "a self-portrait by a living maker from Asia or Latin America", which still holds).
For the lower layers: section plans (u09) and the day 142 written day, if any name Princess B or Wiley, should follow: *Princess A*, Wakayama, Cultural Heritage Online link; nothing of Wiley.
Checked:
- Rigaud, *Louis XIV*: Joconde record 000PE002386 gives oil on canvas, 1701, Musée du Louvre, INV 7492. Rigaud died in 1743, so the work is public domain.
- Morimura: born 1951 and living. His show "Nostalgia, where to?" ran at the Ohara Museum of Art (Ohara main building, Yurinso, Kojima Torajiro Memorial Hall) from 7 October to 9 November 2025, matching "October to November 2025". The Osaka Nakanoshima Museum of Art also has a 2026 show.
- *Princess A*: 1990, color photograph with transparent medium, 210.7 x 164.8 cm, Wakayama Prefectural Museum of Modern Art (Cultural Heritage Online). I viewed the image: clothed, no nudity or adult content. Shiseido Gallery and artscape sources confirm the 1990 series is Morimura posing as Velázquez's Princess Margarita.
- Range: France (Rigaud, d. 1743), DR Congo (Samba, living) and Japan (Morimura, living), so "two living makers" is correct.
- Day list rows 129 to 146 match days.csv word for word. Sections 9.1 (129 to 137) and 9.2 (138 to 146) match days.csv and scope line 139, and day 145 falls in 9.2.
- Day 129 goal map "explain" with one portrait fits a 40-minute single-work study.
Fixed and re-checked:
1. s09.md:23: the Princess B entry was replaced by Princess A (Wakayama, Cultural Heritage Online link, description from the image).
2. s09.md:12 and :27: "Princess B" was changed to "Princess A".
Re-read lines 12, 23 and 27; no "Princess B", "Iwaki" or "artplatform" is left. unitplan.py check: PASS (s09.md); sequence.py and plan.py check: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-6-to-8:9": {"docs/courses/visual-arts-grades-6-to-8/s09.md": "1b0c9c6f266dfe18"}} -->
<!-- read-kind delta -->
