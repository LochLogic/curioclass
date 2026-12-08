STATUS: PASS
RIPPLE: yes (the generated key-exits-60-62.md block and its wrongs.csv row for s05-X62, and the day 62 page, need a look: see "For the lower layers")

Small-change read of 5.2 against its own diff and the s05 diff. The X62 mark now reads "draw arrows for the route, from where the family started to where it ended" in the plan, the exit card, the key and s05's day 62 row, all four the same. The plan's X62 wrong answer that skips Jordan now "takes no letter: record not yet seen", which matches s05's day 62 row ("an arrow that skips Jordan takes no letter"). The items-owned line drops "(items 3 and 4 with 5.1)", and s05 field 5 gives items 2, 3 and 4 to 5.2 alone, so they agree. Field 11 swaps "Omar's route" for the invented Route Card, which matches s05 ("no real refugee's case is used"). The s05 item 7 sample change does not touch 5.2. No hard fault in this node's own files.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| courses/social-studies-grade-2/u05-2/key-exits-60-62.md:43 | SOFT (for the lower layers) | The generated key still tags the skip-Jordan wrong "(error I, ...; record not yet seen)". The plan (u05-2.md:33) and s05 day 62 row say it takes no letter, so a child could be sent to the I repair on day 63 for a missed middle stop. | Change the s05-X62 row in wrongs.csv so it carries no error letter (or whatever keypages.py allows for "not yet seen"), then rebuild the key. The section plan already matches its parent, so nothing changes here. |

## For the lower layers

- wrongs.csv s05-X62, second wrong: drop letter I to match s05 and u05-2 ("takes no letter"), then rebuild key-exits-60-62.md.
- Day 62 page (d062.md): check that the X62 ask uses the new "draw arrows ... from where the family started to where it ended" wording and that the skip-Jordan miss is not sent to the I repair. I did not open this page.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:5.2": {"courses/social-studies-grade-2/u05-2/blank-world-map-62.md": "8391c970ed881b03", "courses/social-studies-grade-2/u05-2/cards-cherokee-today.md": "cac0f30418cdaf18", "courses/social-studies-grade-2/u05-2/cards-day-62.md": "55be25a159784e2d", "courses/social-studies-grade-2/u05-2/cards-exits-60-62.md": "b4770a5b236df102", "courses/social-studies-grade-2/u05-2/cards-repairs-61-63.md": "a33af2b7818c9df9", "courses/social-studies-grade-2/u05-2/cards-smith-life.md": "0c7c8a1fe004ed30", "courses/social-studies-grade-2/u05-2/cards-statements-day-60.md": "23d3d59d4968197e", "courses/social-studies-grade-2/u05-2/key-exits-60-62.md": "b1426bec906af6bd", "courses/social-studies-grade-2/u05-2/opener.md": "97f2ead01cc12aea", "docs/courses/social-studies-grade-2/u05-2.md": "bfdcf292ae278363"}} -->
