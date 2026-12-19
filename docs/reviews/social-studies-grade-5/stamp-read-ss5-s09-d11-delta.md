STATUS: PASS
RIPPLE: none

delta unit:social-studies-grade-5:9

The diff in docs/courses/social-studies-grade-5/s09.md has seven changes:
- The Owner cells of the day 141 table now name each code's own section.
- A new row records the D1.1 observation on day 127 (X127).
- Packet C now uses the 1871 National Woman Suffrage Association petition, since the 1866 petition is taught on 131.
- X128 now uses Mississippi's school law instead of Kentucky's.
- X138 is replaced by X138S, a 1970 Salinas Valley case, because grade 4 assessed Delano.
- Marking went from three to four minutes per pupil.
- The source table now carries the 1871 petition and the Salinas timeline.

No FIRM found.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| docs/courses/social-studies-grade-5/s09.md:56 | SOFT | The X127 row does not say "marked after class". s08.md:68 and days.csv day 113 do. | Change `(final six minutes)` to `(final six minutes, marked after class)`. |
| docs/courses/social-studies-grade-5/s09.md:62 | SOFT | "(the 1866 petition is taught on 131, so C uses a later one)" is a writer's note in a packet line that the lesson writer copies. | Optional: move the parenthesis to the source table row at line 179, which already says "withheld for C". |

## For the layer above

None. days.csv day 127 is assess=observe with code D1.1.3-5, matching the new row. Day 141's codes do not include D1.1, as s09.md:68 already states.

## For the layers below

None. The items and section pages already match the plan:
- s09-X127: day 127, end, D1.1.3-5, importance. Its wrong sample, "Only our class grade matters.", is register N.
- s09-X128 and u09-1.md:42 use Mississippi.
- s09-X138S (9.4, day 138) and u09-4.md:60 carry the Salinas case.
- u09-5.md:52 carries the 1871 petition.

## Checked and not checked

Checked:
- The Owner cells against days.csv:
  - MA.5.T5.7: days 128 to 130, 9.1.
  - MA.5.T5.6a: 131, 9.2, with the D (1966) link taught on 136 in 9.4.
  - MA.5.T5.6b: 132, 9.2.
  - MA.5.T5.9: last day 139, 9.4.
  - D2.His.14 and D4.1: 140, 9.5.
  - D1.1: 127, 9.1.
  All correct.
- Facts against their cited sources, fetched today:
  - archives.gov/education/lessons/woman-suffrage: the NWSA, led by Stanton and Anthony, sent an 1871 petition to Congress asking that voting rights be extended to women. Supports C.
  - nps.gov/malu Jim Crow laws: the Mississippi education entry reads "Separate schools shall be maintained for the children of the white and colored races". Kentucky's only entry is about reform schools, so the switch fixes an unsupported claim. Supports X128.
  - guides.loc.gov UFW timeline: August 27, 1970, a strike against 40 Salinas Valley growers protesting Teamsters-linked agreements. November 1970: further contracts, with strikes and boycotts across the valley. Supports X138S and its key.
- Grade 4 assessed Delano: s07-C5-7 (day 159) in social-studies-grade-4 items.csv. Supports the switch.
- Marking: 4 x 30 = 120.
- Error letters cited in the changed rows (A, E, F, L, N) exist in the register.
- `scripts/unitplan.py check social-studies-grade-5`: PASS.

Not checked: unchanged packet items and their sources.

## Fixed and re-checked

Nothing fixed.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-5:9": {"docs/courses/social-studies-grade-5/s09.md": "db2638948e08b979"}} -->
