STATUS: PASS
Line: section social-studies-grade-3 3.5 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u03-5.md in full and all 13 pieces in courses/social-studies-grade-3/u03-5/: blank-day66-savings, cards-day71, cards-exits-65, cards-redo-day68, key-check1, key-day67, key-day68, key-exits-65, key-exits-71, opener, packet-check1, packet-day67 and written-moves-day68. I judged them against s03.md, days.csv days 65 to 71 and items.csv. As found, the read was a FAIL with 5 FIRMs, four of them in the day 66 scored-revision chain. The plan said children read cues they wrote themselves, but scoring needs the teacher's written feedback first. The fresh savings attempt was spoken, and the revision was aimed at the class ledger, not at the written attempt that Q9 to Q9c score. The revision sheet did not ask for the reasons Q11 scores. The plan's interest look-for differed from the Q9c key. A fifth FIRM was a day 71 exit card missing the direction its key needs. The day 67 packet supports every Q1 to Q8 key; the minutes on days 65 to 68 fit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-5.md:86 | FIRM | contradicts layer above | "Children read the cues they wrote". Unit plan field 5 and UNIT-PLAN require written teacher feedback before a scored revision; the cue sheet holds the teacher's cue. | Now "the teacher's written cues ... (the cue sheet, written by day 62)" (done) |
| u03-5.md:88,90 | FIRM | scored record not made or revised | The fresh savings try was spoken and the revision was aimed at the class ledger. Q9 to Q9c score the revised fresh attempt ("ten to revise that attempt"). | The fresh try is now written on the sheet, and the revision is of that attempt, in a second color, after the teacher's check (done) |
| blank-day66-savings.md:24 | FIRM | record step with no ask | The day 50 revision line asks for two meanings but no reasons; Q11 scores a reason for each | Added "Give a reason for each." (done) |
| u03-5.md:28 | FIRM | plan contradicts key | Look-for (2) said "a little extra a bank pays"; the Q9c key says "payment for using money" | Aligned to the key (done); see For the layer above |
| cards-day71.md:16 | FIRM | piece missing what the key needs | Exit Card A gave no direction from the post office to the school; the key needs "up the page" | Now "2 bars up the page from the post office" (done) |
| items.csv s03-Q9c, s03-P66d steps | SOFT | key may miss a right answer | Day 60 also teaches the grade 1 words "a little extra a bank pays for keeping savings there" | For the layer above |
| s03.md field 5 packet B | SOFT | layer drift | The packet uses the Daily Graphic's held-back paragraphs (U3K). The unit plan describes a Techiman Assembly Facilities Record, which was never read. | For the layer above |
| u03-5.md:12 | SOFT | stale line | "until the grade 3 sources file exists": sources.csv exists | Drop the clause |
| written-moves-day68.md | SOFT | layout | Five moves against the four-group cap. Elm and Ash (interest, H) sits in group 5, though H is listed in group 3. | Move Elm and Ash to group 3 |
| cards-day71.md:14,16 | SOFT | names | The practice card is "Fox Pond Map", but P71a and the key say "Fresh Map Card". Exit Card A has no warm or cold dot, though the key lists one. | Use one name; add a warm or cold dot or drop that key line |
| u03-5.md:26 | SOFT | owned list | Q8 is described as "from two cards", though it uses packets A and B; Q8b and Q8c are not named | Name Q8, Q8b and Q8c, from packets A and B |

Counts: 5 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: in items.csv s03-Q9c and s03-P66d steps, add "or a little extra a bank pays for keeping savings there". In s03.md field 5, rewrite packet B as "Facts from a Ghanaian newspaper report, 24 June 2023 (the held-back paragraphs, sources.csv U3K)", replacing the Techiman Assembly Facilities Record, and change Q8's key to a B detail (women run the market in groups, one for each kind of goods).
For the layers below: the day 66 file should have children write the fresh attempt and revise that attempt (not the class ledger), and use the teacher's cues.

Checked:
- Plan against s03.md fields 5 and 7 and days.csv days 65 to 71
- Packet day 67 against every Q key (Q1 to Q11), and the redo bank against the F68 keys
- Course check 1 cards against sc1 keys (map directions, grid cell, hemispheres)
- Minutes for each day; the scored-from-revision rule (UNIT-PLAN field 5)
Not checked: day files.

The read found 5 FIRM. Fixed and re-checked:
1. u03-5.md day 66 cues are now the teacher's written cues.
2. u03-5.md day 66 fresh attempt is now written and is what gets revised.
3. blank-day66-savings.md now asks for a reason for each meaning.
4. u03-5.md look-for (2) now matches Q9c.
5. cards-day71.md Exit Card A now gives the school's direction.
Checks: unitplan.py PASS for s03.md and u03-1 to u03-5; plan.py names this section only in course-wide "FAIL shape-note" lines (91 in the course, present before this read; listed as SOFT); printday.py and keypages.py no FAIL; gate.py against its stored baseline: 0 failing findings, 0 new note lines, no "changed upstream" line. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: yes

Delta read of section 3.5 against the layer-above pass. The one own-file change (u03-5.md:28, look-for (2) now also accepts "a little extra a bank pays for keeping savings there") is right. It matches the new s03-Q9c and s03-P66d steps and day 60's look-for. The day 67 packet already carries the new unit plan cases: A (Farah pays Lee, and the baker's chairs need no repair), B (the held-back U3K paragraphs), C (a Canadian supplier, with monthly orders this year) and D (the three reworded needs). The built key-day67 Q4, Q6, Q7 and Q8c keys fit the packet. As found, there was 1 FIRM: the packet printed B as "facts from a Ghanaian newspaper (2023)", but unit plan field 5 says to print it as "Facts from a Ghanaian newspaper report, 24 June 2023". That is fixed. E65 matches the unit plan's day 65 exit. RIPPLE is yes because the printed label for packet B changed, and the day 67 page may show it.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| packet-day67.md:6,32 | FIRM | Packet B was labeled "facts from a Ghanaian newspaper (2023)"; unit plan field 5 prints it as "Facts from a Ghanaian newspaper report, 24 June 2023" | Heading and credit now give the full label and date (done) |
| u03-5.md:26 | SOFT | Still open: Q8 is described as "from two cards"; it uses packets A and B, and Q8b and Q8c (D4.1, now this section's in the unit plan) are not named | Name Q8, Q8b and Q8c from packets A and B |
| u03-5.md:12 | SOFT | Still open: "until the grade 3 sources file exists" is stale | Drop the clause |

For the lower layers: the day 67 page, if it prints packet B's heading, should use the new label.

Fixed and re-checked:
1. packet-day67.md: the Page 2 heading and the credit now read "facts from a Ghanaian newspaper report, 24 June 2023". I re-read both against s03.md:67 and :74 and they agree.
Checks after the edits: unitplan.py check social-studies-grade-3 PASS on every file; printday.py check shows only the unit 5 lines (s05-S1 to S8), none for this section.

<!-- read-hashes {"section:social-studies-grade-3:3.5": {"courses/social-studies-grade-3/u03-5/blank-day66-savings.md": "c030ae9e81f67508", "courses/social-studies-grade-3/u03-5/cards-day71.md": "1d06dfb056dece7b", "courses/social-studies-grade-3/u03-5/cards-exits-65.md": "68c0ccbf4d0e4581", "courses/social-studies-grade-3/u03-5/cards-redo-day68.md": "9cd40978fc97e044", "courses/social-studies-grade-3/u03-5/key-check1.md": "e1afc48ab48f3b83", "courses/social-studies-grade-3/u03-5/key-day67.md": "e4fd122fa9133ca8", "courses/social-studies-grade-3/u03-5/key-day68.md": "8c6038380c15109d", "courses/social-studies-grade-3/u03-5/key-exits-65.md": "4b91ad9790037c86", "courses/social-studies-grade-3/u03-5/key-exits-71.md": "c2989c760424090d", "courses/social-studies-grade-3/u03-5/opener.md": "f20fd042beff01ab", "courses/social-studies-grade-3/u03-5/packet-check1.md": "ac042ff882728e6c", "courses/social-studies-grade-3/u03-5/packet-day67.md": "5b967ab59ce64d2a", "courses/social-studies-grade-3/u03-5/written-moves-day68.md": "493d0a6d225ace34", "docs/courses/social-studies-grade-3/u03-5.md": "f8caa3ebecdc213b"}} -->
