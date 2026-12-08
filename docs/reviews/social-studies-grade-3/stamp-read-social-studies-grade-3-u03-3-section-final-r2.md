STATUS: PASS
Line: section social-studies-grade-3 3.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u03-3.md in full and all 9 pieces in courses/social-studies-grade-3/u03-3/: blank-benefit-cost, cards-day56 to cards-day60, cards-exits-56-60, key-exits-56-60 and opener. I judged them against s03.md, days.csv days 56 to 60, items.csv and sources.csv U3D to U3G. As found, the read was a FAIL with 6 FIRMs. Three were plan-versus-piece or plan-versus-data contradictions: the header's exit cases, the owner of D2.Eco.10, and E56 and E58 wording that did not match the cards and keys. Three were parts a teacher with no prep could not run: day 56 had one sentence card where the plan sorts four, and printed the answer on it; day 58 left six of eight sort cards for the teacher to make; day 59 left three of six need cards for the teacher to make. The interest arithmetic, the incentive wording ("might") and the no-family-finance limits are sound. Every day sums to 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-3.md:5 | FIRM | plan contradicts pieces | Names "the library" and "Maple Credit Union" as exit cases. The cards are the canoe stand and Sedge Credit Union. | Corrected (done) |
| u03-3.md:28 | FIRM | contradicts data | Says D2.Eco.10 "is listed in 3.5". items.csv and unit plan field 5 give Q9 to Q9c to 3.3. | Now owns Q9, Q9b, Q9c, judged from the day 66 record made in 3.5 (done) |
| u03-3.md:31,33,44 | FIRM | plan contradicts card and key | E56 refers to a gate and says "not the $6", but the card is about repotting and the key accepts "earning $6 by repotting". E58 gives the wrong answer as "the free hour"; the card has a free paddle. | E56 stem and answer now match the item; D example now about repotting; E58 now "the free paddle" (done) |
| cards-day56.md:24 | FIRM | cannot run as planned | The plan sorts four sentences; the piece has one and prints the answer under it | Four sentence cards (C and X included), answer marked teacher only (done) |
| cards-day58.md:18 | FIRM | no-prep fault | Cards 1, 2 and 5 to 8 were "made by the teacher" | Wrote all eight, with a teacher-only key; none is a service fee (done) |
| cards-day59.md:30 | FIRM | no-prep fault | Three of the six need cards were left to make; P59c needs two for each place | Wrote the three, with a teacher-only match (done) |
| cards-exits-56-60.md:14 | SOFT | given away | The card prints "Weeding makes the beds look neat", the E56 answer | Leave the benefit to infer (for example "the beds are full of weeds") |
| items.csv s03-E59b steps | SOFT | key may be narrow | "pays listed losses" could be read to reject "pays when a covered thing is lost" | For the layer above: add "pays a covered loss" |
| plan.py | SOFT | gate | "FAIL shape-note" for days 56 to 60 (course-wide) | Add when the course adopts it |

Counts: 6 FIRM, 3 SOFT.

Items whose printed task or key changed: none (only the plan's copies and the teaching cards changed; P58a, P58b and P59c stems and keys are unchanged)
For the layer above: in items.csv s03-E59b steps, add "or pays a covered loss".
For the layers below: day 56, 58 and 59 files that list the sentence, sort or need cards should use the now-complete card sets.

Checked:
- Plan against s03.md fields 5 to 7 and days.csv days 56 to 60
- Each exit against its built key, and rule 4 against teaching numbers ($2 and $6, $1 and $3, $8 and $5, $4 and $9)
- Source claims for the credit union, insurance and interest against sources.csv
- Limits on family finance and recommendations; minutes for each day
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked:
1. u03-3.md header now names the canoe stand and Sedge.
2. u03-3.md field 3 now owns Q9 to Q9c.
3. u03-3.md E56, the D row and E58 now match the cards and keys.
4. cards-day56.md has four sentence cards with a teacher-only answer.
5. cards-day58.md has eight written sort cards.
6. cards-day59.md has six written need cards (its farm loss avoids the hail story used in redo card F68f).
Checks: unitplan.py PASS for s03.md and u03-1 to u03-5; plan.py names this section only in course-wide "FAIL shape-note" lines (91 in the course, present before this read; listed as SOFT); printday.py and keypages.py no FAIL; gate.py against its stored baseline: 0 failing findings, 0 new note lines, no "changed upstream" line. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 3.3 against the layer-above pass. The one own-file change (u03-3.md:136, day 60 look-for (1) now also accepts "a little extra a bank pays for keeping savings there") is right: it matches the new s03-Q9c and s03-P66d steps, the grade 1 words reviewed on day 60 (u03-3.md:16, 124) and the day 66 look-for in u03-5.md:28. The unit plan's day 56 to 60 exit prompts and goal-map row 58 now match E56 to E60 (gardener and repotting, reading corner with the shelf second, canoe stand, Sedge and Tern, Oak and Fir). The widened s03-E59b steps ("or pays a covered loss") settle the earlier note and fit E59's answer. The new packet D (members' savings place, a saver who owns no part, a monthly fee for a listed fire loss) fits Q6's key and what day 59 teaches. unitplan.py PASS; printday.py shows only unit 5 lines (s05-S1 to S8).

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| s03.md:102 | SOFT | For the layer above: the Q6 "meets the look-fors" line says insurance pays "the storm loss it covers", but packet D need 3 is now a listed fire loss | Say "the fire loss it covers" |

<!-- read-hashes {"section:social-studies-grade-3:3.3": {"courses/social-studies-grade-3/u03-3/blank-benefit-cost.md": "740e3d4ff984be8a", "courses/social-studies-grade-3/u03-3/cards-day56.md": "a17cad7f127746a8", "courses/social-studies-grade-3/u03-3/cards-day57.md": "c4e2a9fd5521556a", "courses/social-studies-grade-3/u03-3/cards-day58.md": "cae5019aabba8ed8", "courses/social-studies-grade-3/u03-3/cards-day59.md": "8015e848cbc74117", "courses/social-studies-grade-3/u03-3/cards-day60.md": "9df2ff16c63f09dd", "courses/social-studies-grade-3/u03-3/cards-exits-56-60.md": "a79f846488eebfc3", "courses/social-studies-grade-3/u03-3/key-exits-56-60.md": "f4af9758bb8b2c63", "courses/social-studies-grade-3/u03-3/opener.md": "9e33839552774fa5", "docs/courses/social-studies-grade-3/u03-3.md": "b76e1f71846ef837"}} -->
