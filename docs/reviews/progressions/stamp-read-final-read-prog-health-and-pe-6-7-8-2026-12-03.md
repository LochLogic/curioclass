STATUS: PASS
Line: prog health-and-pe 6,7,8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/health.csv and data/progressions/physical-education.csv, the grade 6 to 8 rows (63 health, 58 PE), with the grade 5 rows they assume and the grade 9 and 10 rows that receive them; the NHES and SHAPE indicators each row owns; `progression.py check health` and `check physical-education` (0 failures each); the cross-grade read v59 and the row fixes merged since (PR 441, kept from the closed PR 424). No grade-band Codex read of this slice was ever run, so this is a first full read of the rows.

Verdict: Every grade 6 to 8 indicator has one owner in its grade; the "works toward" rows in grades 6 and 7 hand off to the grade 7 and 8 owners by name, and the skips name where the idea returns. The facts the rows state hold: back seat until 13 and never ride with an impaired driver, a ten- or fifteen-second count scaled to a minute, the talk test, dynamic stretches before and static after, FITT with progression, overload and specificity, and "most middle school students do not use tobacco" with a source required. The sensitive units (unwanted touch, dating and harassment, self-harm, suicide, sexual health) each carry their leave-out and family notes, safe-messaging rules and a counselor on call, and the help skills are also taught in non-sensitive rows. PE privacy holds throughout: fitness test results are the student's own, never posted, graded or compared. PR 441 fixed the v59 row faults in this band: the grade 8 standard codes and the grade 8 outdoor rows (dry-land paddling, a low traverse only on the school's own equipment with trained staff). No hard fault remains in the rows.

Earlier findings: v59 (cross-grade) FIRM items in grades 6 to 8: the g8 standard codes and g8 outdoor safety are fixed by PR 441. The g6 heart-rate item does not stand as a fault: g6-heart-rate makes no target-zone claim in its notes; it lists "target zone" in words only (SOFT below). The g6 and g7 cross_subject timing items are lower-layer scheduling, below. Of the v59 SOFT, the g6-phw science gloss and the g8-volley words are below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/health.csv:159 | g7-s-ride-gear-places | SOFT | source | "(NHTSA, year at the expert read)" is a placeholder, and "(Cory, 2026-11-20)" is a working note in a row | cite the NHTSA child passenger page with its date; move the name and date to the change log | grade 7 safety unit |
| data/progressions/physical-education.csv:111 | g6-heart-rate | SOFT | words | "target zone" is a word the row never teaches | drop "target zone" from words, or add one line on a working range by effort, not by a formula | grade 6 heart-rate days |
| data/progressions/physical-education.csv:137 | g8-volley | SOFT | words | the words "overhead; forearm pass; set" are hand-volley terms, but the row's skill is the tool volley | "volley; ready; contact in front; net; rally" | none |
| data/progressions/health.csv:119 | g6-phw-habits-for-each-part | SOFT | cross-subject | MS-LS1-1 is about cells, not how habits affect body systems | MS-LS1-3 (body systems work together), as g7 rows use | none |

For the lower layers:
- Grade 6 health and PE days: the math links (6.SP.B.5, 6.RP.A.3) say "after the grade 6 unit"; days early in the year use the times-six count without ratio language, as the rows say.
- Grade 7 and 8 PE outdoor days: copy the dry-land and low-traverse wording from the rows as merged in PR 441.

For the layer above: none.

For the owner: no row fix is needed for this slice to pass.

Counts: FIRM 0. SOFT 4. Lower-layer items 2.

<!-- read-hashes {"prog:health-and-pe:6": {"data/progressions/health.csv#6": "21edfe99a225a794", "data/progressions/physical-education.csv#6": "6f0a65c568ca41e7"}, "prog:health-and-pe:7": {"data/progressions/health.csv#7": "5be69ff559811d9d", "data/progressions/physical-education.csv#7": "0b4edd63bccdc094"}, "prog:health-and-pe:8": {"data/progressions/health.csv#8": "621a6bdac010b62b", "data/progressions/physical-education.csv#8": "861ffd3b8fa58d55"}} -->
