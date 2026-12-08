STATUS: PASS
Line: section social-studies-grade-3 7.5 (trusted final read)

I read the section plan u07-5.md in full with its pieces, judged against the layers above. The pieces were cards-exits-158-160.md, key-exits-158-160.md, opener.md, sheets-day158.md, packet-day159.md and key-day159.md. Above them I used s07.md, the days.csv rows for days 158 to 160, the items.csv, wrongs.csv and sources.csv rows involved, and AGENTS.md. I checked card B's new photograph most closely. Its caption (National Park Service, the Lewis and Harriet Hayden House, 66 Phillips Street, Boston, May 31, 2018) agrees with sources.csv U7HP and with the unit plan's line 74. The description of the photograph (brick, a green door and green shutters, a plaque) agrees with the NPS place page for the house; the white entry arch is in the source row's note. As found, the section had one FIRM: its day 159 Q1 line added a requirement that the unit plan and the key do not have. I fixed it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-5.md:86 | FIRM | contradicts the layer above | The Q1 part said "two groups ..., one of them workers, and one change in who lived or worked there". s07 field 5 and s07-Q1's key take "any two supported groups" (for example Hayden as a business owner and the Irish neighbors, neither a group of workers). Q1c asks only "who lived there". Q1b was missing from the line. | Changed to "two groups who shaped the transfer town, what a card says about one of them, and one change in who lived there (6)." (done) |
| courses/social-studies-grade-3/u07-5/packet-day159.md:30 | SOFT | picture described | "three-story" is in neither the U7HP note nor the NPS place page. Children see the print, so no item depends on it. | Check it against the printed photograph and add it to the U7HP note, or drop the word |
| courses/social-studies-grade-3/u07-5/packet-day159.md:38, 40, 44 | SOFT | copy of data | The printed stems differ from items.csv. Q1 and Q3 lack "Cards B and C.", and Q1b reads "one of your groups" where items.csv has "a group you named". The meaning is the same. Not changed, because these stems go to the blind key reader. | Print the items.csv stems word for word at the next key-read round (s07-Q1, s07-Q1b, s07-Q3) |
| courses/social-studies-grade-3/u07-5/packet-day159.md:10, 46 | SOFT | label wording | Card D is labeled "made up, for practice". s07 field 5 and the section header say to print "invented for practice". | Relabel to "invented for practice" when the packet is next edited |
| docs/courses/social-studies-grade-3/u07-5.md:133 | SOFT | still to make | The line lists the Boston B and C as still to make, but the packet now holds Boston card B and its photograph. What remains open is C's audio check and the four regional editions. | Reword to "card C's audio check and the four regional editions of B and C" |
| docs/courses/social-studies-grade-3/u07-5.md (days 158, 160) | SOFT | format | plan.py reports shape-note FAILs: these days have no "Shared shape" note. The gate baseline already holds these lines. | Add a "Shared shape" note naming each day's practice shape against its exit |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: the day 159 day file (d159.md) should print the same card B photograph caption and the same Q1 part as the section plan now does; not opened.

Checked:
- Agreement with s07 field 5 and the days.csv rows for days 158 to 160: kinds, goals, codes, check minutes (directions 2; Q1 9; Q2 6; Q3 3; Q4 4; Q5 8; reflection 8).
- Minutes: day 158 is 5+15+10+8+2 = 40. Day 159 is 2+30+8 = 40. Day 160 is 5+15+10+10 = 40. The day 158 retry is 5 groups of 6 at 2 minutes each, 10 minutes for 30 children.
- key-day159.md against items.csv and wrongs.csv for s07-Q1 to s07-R8c: matches.
- Photograph facts against sources.csv U7HP and the NPS place page. The Commons file page could not be fetched, so the date and rights rest on the row's own browser check.
- Safety and sensitivity: no family or status questions, enslavement named plainly, no graphic detail, Native nations in the present tense.

Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u07-5.md line 86: the day 159 Q1 part now matches s07 field 5 and items.csv. Before the fix I quoted the day 159 goal from days.csv: "who has lived in the community over time (a Native nation, founders, enslaved and free workers, newcomers) from an interview excerpt and a photograph". The new line still asks for groups, a card fact and a change, as the unit plan's key does, so the item tests no less.

Checks: unitplan.py check shows PASS for s07.md and u07-5.md. plan.py shows only the two shape-note lines for this section (already in the baseline) and notes. gate.py --course social-studies-grade-3 reports 0 failing findings, no NEW failing lines and no "day changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:7.5": {"courses/social-studies-grade-3/u07-5/cards-exits-158-160.md": "4d4e4308899c56a1", "courses/social-studies-grade-3/u07-5/key-day159.md": "a85138c7e366d438", "courses/social-studies-grade-3/u07-5/key-exits-158-160.md": "d10077b593d0536a", "courses/social-studies-grade-3/u07-5/opener.md": "0db3a2e2c73db08a", "courses/social-studies-grade-3/u07-5/packet-day159.md": "929cd27a8fa844fd", "courses/social-studies-grade-3/u07-5/sheets-day158.md": "c3586aaabdede4b3", "docs/courses/social-studies-grade-3/u07-5.md": "d3601dfce8822e69"}} -->
