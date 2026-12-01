STATUS: DONE
Run: social-studies-grade-3-u03-20261201-3
Course: social-studies-grade-3  Unit: 3

Opened before reveal, in order

1. Ran `scripts/keyread.py pack` for the four assigned items.
2. Read `_scratch/keyread/social-studies-grade-3-u03-20261201-3/packet.md`. Its embedded pages appeared in this order: `courses/social-studies-grade-3/u03-5/cards-exits-65.md`, `courses/social-studies-grade-3/u03-5/d067.md` (student page), and `courses/social-studies-grade-3/u03-5/packet-day67.md`.
3. Viewed `courses/social-studies-grade-3/u03-5/cards-exits-65.md` with `--for s03-E65`.
4. Viewed `courses/social-studies-grade-3/u03-5/packet-day67.md` with `--for s03-Q8,s03-Q8b,s03-Q8c`.
5. Read `_scratch/keyread/social-studies-grade-3-u03-20261201-3/answers.csv`, filled all four rows, and read it back to verify every answer and method. The cards and packets supplied evidence. No page identified an answer to an assigned item before reveal.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s03-E65 | A town gets what it needs from people who sell things and provide services. The shop gets plums from a farm for neighbors to buy. At the bus depot, riders buy tickets so they can travel. | A town gets goods and services from places such as the greengrocer selling farm plums and the depot selling tickets. | PASS | Food and travel explain how the town meets two needs. Each detail comes from the corresponding card. |
| s03-Q8 | People in our community do different jobs so others can buy things they need or get things fixed. | A defensible claim linking both sources to needs, with a detail from each. | FAIL | The claim fits both sources. A child who puts the details on the two lines that ask for them can lose credit on the claim line under this key. |
| s03-Q8b | Farah pays Lee to fix her chair, so she can use it again. | An accurate detail from A, such as Lee repairing chairs. | FAIL | The answer supports the claim. On the printed packet, a child following the prompts reaches “your claim” before being asked to write one. |
| s03-Q8c | At the Techiman market, the women work in groups. Each group handles a different kind of goods for shoppers. | A different accurate detail from B, such as the groups of sellers or the market opening in 1944 beside a palace. | FAIL | The sellers' groups support my claim about different jobs. The key also accepts the founding date and location on their own, even though neither supports that claim. |

Blocking faults

1. **s03-Q8, scoring the claim.** In `data/plans/social-studies-grade-3/items.csv:472`, replace the answer field with “A claim that fits both packets and explains how a community gets what it needs. Score the supporting details in Q8b and Q8c.” This also agrees with the two steps already given for Q8, a claim and a link to needs. The matching teacher-key replacement is below.
2. **s03-Q8b, printed order.** Move the full line at `courses/social-studies-grade-3/u03-5/packet-day67.md:31` immediately after the claim prompt at line 37, before the Packet B detail at line 38. The exact moved line is “Packet A. Give a detail from A that supports your claim.” This puts all three prompts together in the order used on the day 67 student page. In `data/plans/social-studies-grade-3/items.csv:473`, replace the steps field with “an accurate detail from A that supports the student's claim”.
3. **s03-Q8c, relevance of evidence.** In `data/plans/social-studies-grade-3/items.csv:474`, replace the answer field with “A different detail from Packet B that supports the student's claim. For a claim about people doing different jobs, the market women work in groups, one for each kind of goods.” Replace the steps field with “a different, accurate detail from B that supports the student's claim”. A child may use the founding detail if it supports the particular claim the child made.

For all three scoring changes, replace the full line at `courses/social-studies-grade-3/u03-5/key-day67.md:19` with the following wording.

> - Q8: Credit a claim that fits both packets and explains how a community gets what it needs. Score the supporting details in Q8b and Q8c. Q8b: Credit an accurate detail from Packet A that supports the child's claim. For a claim about people doing different jobs, Farah pays Lee to fix her chair. Q8c: Credit a different, accurate detail from Packet B that supports the claim. For that same claim, the market women work in groups, one for each kind of goods.

Small faults: None beyond the blocking faults.

Held back: None listed in reveal.md.

Not checked: Other items, other unit pages, outside sources, and the rendered assessment.
