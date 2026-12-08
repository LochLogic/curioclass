# Key read: social-studies-grade-3, unit 6 (full read, cold)

- Reader: Claude (cloud subagent), 2026-12-08. I did not write, read, review or fix any part of this unit before.
- Run: social-studies-grade-3-u06-20261208-1
- Items: 45 (ids = all; no directions file; no open points given)
- Solved cold: 45. The six record items (R1, R2, R2b, R3, R4, R4b) were solved with my own made-up sample, labeled in answers.csv "Sample for checking keys only. Not class data.", as the job file says.
- Exposed: none.
- Unsolved: none.

## Exposure

None. No answer was seen before reveal. Before reveal I opened only: my job file (/tmp/ss-sec/g3-key-u6.md), packet.md, answers.csv, and these pages through `keyread.py view`:

- u06-1: d125.md, cards-day125.md, record-card-day125.md, d126.md, cards-day126.md, strip-day126.md, cards-repair-day126.md (--for none), d127.md, cards-day127.md
- u06-2: d128.md, cards-day128.md, d129.md, cards-day129.md
- u06-3: d130.md, cards-day130.md, d131.md, cards-day131.md, d132.md, cards-day132.md
- u06-4: d133.md, cards-day133.md, d134.md, cards-day134.md, d136.md, cards-day136-fresh.md, written-moves-day136.md, packet-check3.md (--for none)

The packet named no pictures and no texts, and no page I viewed named a PNG.

After reveal I opened: reveal.md, AGENTS.md, courses/social-studies-grade-3/u06-4/key-day135.md (word notes and keys), u06-4/d134.md, u06-3/d131.md, u06-4/d133.md (teacher page, first 50 lines), data/plans/social-studies-grade-3/sources.csv (lines 1 to 70 and 120 to 191, the U6 rows), and ran `ledger.py show social-studies --before social-studies-grade-3 --term "Pinewood"`.

## Comparison with the key

Every one of my 45 answers agrees with its key. No mismatch from my side. Items where the key settled a doubt I noted while solving:

- s06-E131b: I noted that "equal rights" could also be argued. The key already accepts equal rights with a reason. No fault in scoring (wording point below).
- s06-Q1: I could not see the word notes before reveal. key-day135.md has them read aloud before packet A (dissolved, Representative Houses, alter, abolish, "these ends"). With them, a child can do Q1 to Q1c.
- s06-Q4: Packet B never names the President ("he shall take Care..."). The word note for Packet B says Article II, Section 3 means the President, and the key accepts "Article II" too. Fine.

## Faults

### Blocking

1. **s06-R3 (scores something the child was never asked to write).** The stem asks "Day 131 sort, revised. Does being denied a vote make someone not a citizen?" The day 131 sort (d131.md, cards-day131.md, P131a) has four cases, and none of them is a person denied a vote; the child writes a pocket and a reason for each. Day 134 asks only to revise "the three-question sort (131)" from the teacher's free note. So a child can revise the sort perfectly and the folder holds no answer to the R3 question; the score then depends on what the teacher happened to write in the note. That is a scoring step that rests on nothing the child is asked to do, and it could change a score.
   - Change: either (a) add the question to the day 134 revision, for example a line on the d134 student page and teacher page: "Day 131: does being denied a vote make someone not a citizen? Say why." or (b) change the R3 item row (stem, answer, steps) to score what the revised sort really holds, for example "Each case is in the right pocket with a reason; case 1 answers the voting question, not citizenship."
   - Stage: section plan and item data (items.csv row), with the day 134 page if (a) is chosen.

### Small

2. **s06-R1 (asked only by the teacher, not on the record).** The day 125 record card (record-card-day125.md) has boxes 1 to 4 and no "who else cares" box; the "___ cares because ___" frame was the shop card on the day 125 page (P125b). Day 134's teacher page does say "who else cares about the big question (125)", so the task is said; the child's student page says only "Read your note. Write a new line." Change: add to the d134 student page beside the three revision lines "125: who else cares about the big question, and why?" (or add a box 5 to the record card). Stage: page.
3. **s06-R3 overlaps s06-E131** (same idea: a denied vote does not end citizenship). Overlap only; log, not blocking.
4. **s06-E131b wording.** "Which kind of rights case is this?" The day's word was "question" (citizenship, voting or equal rights question); "rights case" leans toward "equal rights". The key accepts voting or equal rights with a reason, so no score is hurt. Change: "Reza Card. Which question does this case answer: citizenship, voting or equal rights?" Stage: item data.
5. **s06-Q4b key text.** The key lists "Pinewood has one House of Delegates" as a difference "the two texts show", but Packet B never says how many houses Congress has (day 128 also cut the "Senate and House of Representatives" words from the Article I crop, U6C). The answer is true, so crediting it does not mark a wrong answer right. Change the key line to "Pinewood has one House of Delegates (Congress has two houses: accept, though Packet B does not show it)" or drop it from the list. Stage: item data.
6. **Packet D read before the check (s06-Q3, Q3b, Q5d, Q5e).** Day 133's teacher page reads almost the whole first part of Packet D aloud (Prince Hall and seven other Black men, January 1777, the Council and House, all people have a natural right to freedom, a handwritten copy). sources.csv U6P says this split is planned (day 133 the natural-right part, packet D adds the comparison with Britain). The day 135 goal says "from a source not seen before", so packet D is not fully cold. I call it small under the owner's bar: the early read gives nothing the packet itself does not print on day 135, and each item still asks the child to name a virtue, a principle or a detail. Change: either make the day 133 description a different line (or a different petition), or drop "not seen before" for packet D from the day goal. Stage: section plan.
7. **Packet C case 2 (Samuel) is close to taught cases.** A free Black man of full age with enough property in New Jersey before 1807 is the same case as Isaac (cards-day130) and Cato (d131 repair), with new names and years. Near transfer, numbers and names new. Log only. Stage: section plan.
8. **Typos and small mismatches outside items.** cards-day127.md "Sort six phrases ours into two columns" (stray "ours"). written-moves-day136.md says group J gets "one before 1807 and one after, in a state where property decided the vote", but card J in cards-day136-fresh.md is Cedar State with a change in 1806. cards-day126.md says the class "places 1620 ... and 1776 and checks the gap with a ruler", while strip-day126.md says 1620 is off the strip and marked with an arrow. Stage: page.

## Step 6 checks (full read)

- **Rule 4 reuse (ledger).** `ledger.py show social-studies --before social-studies-grade-3 --term "Pinewood"` printed "(the social-studies ledger is empty so far)", so no reuse check against earlier courses was possible. I ran no other terms. Not checked: reuse against earlier courses.
- **Sources.** I opened the U6 rows of data/plans/social-studies-grade-3/sources.csv. Rows exist for every outside fact the items rest on: U6A/U6AP (Declaration, packet A crops), U6C/U6CP/U6E (Constitution, packet B crops, drafting and approval), U6D/U6DE/U6DP (Bill of Rights speech line, religion exit phrase, petition clause), U6F/U6G (New Jersey 1776 to 1807; who could vote), U6H (Oneida 1777 message), U6I (Eastern Band of Cherokee), U6P (Prince Hall petition), U6Q (1774 harbor act, Resolves), U6R (Massachusetts Declaration of Rights Articles V and IX; 1780 origins). I did not open any of the web pages; the facts I only judged against the rows and my own knowledge (all consistent). No browser checks arise from this unit's items. The U6O flag resolution row rests on Wikipedia as last resort (not an item fact).
- **Held passages before the check.** U6AP, U6CP and U6DP are marked withheld from every teaching day, and none of the day pages I viewed print them. U6DE (religion phrase) appears only on the day 129 exit. U6R Articles V and IX appear only on day 136. The one exception is packet D (fault 6 above).

## My own errors, limits and rules

- No errors of mine found against the key.
- I read my job file once with `cat` in Bash before I reached its line asking that every file be opened with the Read tool. Every other file was opened with Read or `keyread.py view`. No other rule broken.
- Not checked: pictures (none named), pages for days 137 to 140 and cards-day139/140 (course check 3, not this unit's items), the day 135 teacher page itself (d135.md was shown only as the student page in the packet), rule 4 reuse against other courses (ledger empty), the live source pages.
