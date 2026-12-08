STATUS: PASS
RIPPLE: yes (section 2.2 and the day 47 packet: the Town model is now Thistle Town with no state or national leader, and the Q2 key changed. Section 2.5: the State card prints nothing on the national plan, so Q7's US Constitution part comes from what was taught. Section 2.3: day 33 now traces one school rule and one town law. Section 2.6: the day 44 exit is now the Cedarbank Card on D3.4, with D1.4 judged from the revised day 44 record.)

This was a small-change read of s02.md's diff. The job gives the parent diff as empty. The current scope and sequence does change unit 2's fold days, though: day 32 now folds into 31, and day 46 no longer folds. s02 is consistent with both. Its day 46 feedback and revision cycle (line 68) now always stands. Nothing in s02 assumes a day 32 fold, and the local-record reserve (line 72) still works. Inside the diff, the Q2 key and Meets line both follow the Thistle Town card: the council makes laws, the mayor carries them out, the town court decides cases, and the place match is mayor, governor and President. The Q7 key and Meets line agree, and "where the US Constitution came from" is taught on day 43 ("where each came from"). The day 44 exit's code (D3.4) and its D1.4 note match days.csv day 44 and line 68's list of judged records. The generated day 33 row matches days.csv. No hard fault was found.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s02.md:73 | SOFT | The day 47 packet now holds two made-up towns: Thistle Town on the Town model, and Harborbrook on the Funding model and Rule record. It is not wrong, but a child may mix them up. | Print the town's name as each card's title. |
| docs/courses/social-studies-grade-3/s02.md:84 | SOFT | The Q2 key names "a judge in the town court", but the card says only "a town court decides cases". | Accept "the town court" in the key. |
| docs/courses/social-studies-grade-3/s02.md:243 | SOFT | This is older than the diff and not in it. Response grouping speaks of the record sheet's "0 and 1 cells", while Teacher judgment (line 102) scores 2, 1 or 0. | When the page is next edited, say "the 0 and 1 cells" means the parts marked partial or missing. |

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:2": {"docs/courses/social-studies-grade-3/s02.md": "428b0b5f850d81a6"}} -->
