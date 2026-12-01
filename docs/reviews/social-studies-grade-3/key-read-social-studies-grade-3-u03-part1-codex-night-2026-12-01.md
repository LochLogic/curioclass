STATUS: EXPOSED

Run: social-studies-grade-3-u03-20261201-1

Course: social-studies-grade-3  Unit: 3

Opened before reveal:

1. Ran the assigned `scripts/keyread.py pack` command.
2. Read `_scratch/keyread/social-studies-grade-3-u03-20261201-1/packet.md`. Its five embedded pages appeared in this order, all under `courses/social-studies-grade-3/`: `u03-1/cards-exits-49-52.md`, `u03-1/d051.md` (student page), `u03-2/cards-exits-53-55.md`, `u03-5/d067.md` (student page), `u03-5/packet-day67.md`.
3. Viewed `u03-1/blank-wonder-day49.md` for `s03-Q10`.
4. Viewed `u03-1/blank-school-needs-day49.md` for `s03-Q10`.
5. Viewed `u03-1/blank-day50-record.md` for `s03-Q11`.
6. Viewed `u03-5/d066.md` for `s03-Q10,s03-Q11`.
7. Viewed `u03-1/d049.md` for `s03-Q10`.
8. Viewed `u03-1/d050.md` for `s03-Q11`.
9. Read the run's `answers.csv`, filled it, and read it again to verify 24 distinct IDs with an answer and method on every row. Then ran `reveal`.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s03-E49 | The workers who deliver clean sheets to the clinic. | An affected group besides patients, such as drivers. | PASS | Sheet delivery workers are an affected group. |
| s03-E49b | They need to know when the clinic needs fresh sheets so they can bring them on time. | A reason linked to sheets or on-time delivery. | PASS | The workers need the schedule to bring sheets on time. |
| s03-E50 | The potter sells a good, the mug. | The potter sells a mug. | FAIL | The answer is correct, but only the potter is described with the verb “sells.” A child can match that word without identifying a good. |
| s03-E50b | The plumber does a service by fixing a sink. | The plumber fixes sinks for people. | PASS | Fixing a customer's sink is work done for that person. |
| s03-E51 | The wrench. | The wrench, a tool people use to make things. | FAIL | The tool is correct. Here it is used for a repair. The wrong-answer note also diagnoses “water” as a money mistake. |
| s03-E51b | The water. | The water. | PASS | Water comes from nature and is used in the repair work. |
| s03-E51c | The repairer's skill at finding what is wrong. | Her skill at finding faults. | FAIL | The key accepts the skill. Its only scoring step excludes naming the repairer who supplies the labor. |
| s03-E52 | The workshop with the writer, illustrator and binder. | The workshop. | PASS | Writing, drawing and binding are three parts of making one book. |
| s03-E52b | The shop sticks to one kind of work, fixing books. | The shop focuses on repairs and leaves other work to other businesses. | FAIL | The card states the shop's entire focus. The scoring steps also require a separate statement about other businesses, although the shop's focus explains its specialty. |
| s03-E53 | She can sell pumpkins to someone who wants them, then pay the bootmaker with the money. | Sell pumpkins for money, then pay the bootmaker. | PASS | The farmer can sell to one person and buy from another. |
| s03-E53b | No. The club still has $30 to spend later. | No. The club keeps the money for later. | FAIL | “No” fully answers the printed question. The scoring step requires the child to say the money is kept. |
| s03-E54 | Pears leave $4. Stew leaves $3. | Pears leave $4 and stew leaves $3. | FAIL | The question asks which. The positive sample is just “The pears.” The scoring steps also require use of costs. |
| s03-E54b | I'd pick pears for the bigger profit. Stew would also make a profit. | Pears, because they leave $1 more per sale. | FAIL | Both choices earn a profit. Only pears maximize the profit on one sale. |
| s03-E55 | Clock repair is a service. | A service. | PASS | The customer pays to have a clock fixed. |
| s03-E55b | The workbench. | The workbench, equipment people use to make things. | FAIL | The keyed choice is correct. Clock repair uses equipment to provide a service, which the key's explanation omits. |
| s03-Q3 | Wood is a natural resource. | Natural. | PASS | The wood comes from trees. |
| s03-Q3b | The skill of joining pieces of wood is a human resource. | Human. | PASS | Joining wood is a learned skill. |
| s03-Q3c | The saw is a capital resource. | Capital. | PASS | The saw is a tool used to make the bench. |
| s03-Q4 | Lee can take the money from fixing Farah's chair to a baker and pay for bread, even if the baker needs no repair. | The baker accepts Lee's money without needing a chair repair. | FAIL | The passage supplies the transaction in the passing sample. The scoring steps also demand Farah's payment even if a child fully explains why the baker accepts money. |
| s03-Q5 | $7 for a bench at the tag price. | $7. | PASS | At the stated tag price, $25 less $18 is $7. |
| s03-Q5b | $4 for a box at the tag price. It would be $1 if the buyer got $3 off. | $4. | FAIL | The box question omits the bench question's tag-price condition. The packet also gives an on-time discount. |
| s03-Q5c | Lee might make more benches because each bench leaves $7 and each box leaves $4 at the tag price. | Lee might make more benches. A reasoned other choice counts. | FAIL | The blind answer supplies a reason. The positive sample gives only the prediction, while the scoring steps require a reason. |
| s03-Q10 | The people who deliver paper to the school need an answer so they can bring it before classrooms run out. | Another affected group and a reason. | PASS | The delivery example fits the school paper question. On the clinic exit record, the same reasoning applies to the people who bring sheets. Score the connection to the child's own record. |
| s03-Q11 | Someone might mean what people need to stay alive, like drinking water. Someone else might mean what they need to do a job, like paper for a class. | Two defensible meanings, with a reason for each. | FAIL | The prompt asks for two meanings. The positive sample gives two meanings, but the scoring steps also demand two reasons. |

Blocking faults:

In the locations below, `items.csv` means `data/plans/social-studies-grade-3/items.csv`. Paths beginning with `u03-` are under `courses/social-studies-grade-3/`. Quoted replacements apply to the named field or passage.

1. **s03-Q4, bread and direct trade.** A child can repeat the sale from the passage and match the passing sample. A child who says “The baker can take money even if he needs no chair fixed” explains the economics but misses the required Farah step. At `u03-5/packet-day67.md:16`, replace the final two sentences with “Farah pays Lee for fixing her chair. Lee wants bread. The baker's chairs are all in good shape.” At `items.csv:461`, replace the steps with “Explains that the baker can take money even when the baker does not need a chair fixed.” Replace the positive sample with “The baker can use Lee's money even if the baker does not need a chair fixed.”
2. **s03-E54b, profit on one sale.** “Stew, because the seller keeps $3” meets the stated aim and loses credit under the key. At `items.csv:371` and `u03-2/cards-exits-53-55.md:24`, use this stem, keeping the card's “Ask 2” label: “Market Card. The seller can sell one bowl of stew or one bag of pears. She wants to keep as much money as she can after costs. Which should she sell? Why?”
3. **s03-Q5b, price of the box.** The $3 on-time discount on `u03-5/packet-day67.md:16` makes $1 a valid result for an on-time sale. Q5 specifies the tag price for the bench, but Q5b is read as its own prompt. At `items.csv:463` and `u03-5/packet-day67.md:29`, replace the stem with “Packet A. At the tag price, how much does one box leave after costs?”
4. **s03-E52b, specialization.** The card supplies the explanation, while the key demands an additional statement about other firms. “It sticks to fixing books” already explains specialization. At `u03-1/cards-exits-49-52.md:37`, replace the second sentence with “At a shop down the street, one customer brings in a book with a torn cover and another brings in a book with loose pages. The shop fixes both.” At `items.csv:360` and in the Ask 2 answer at `u03-1/key-exits-49-52.md:17`, use “The shop focuses on one kind of work, fixing books.” At `items.csv:360`, replace the steps with “Identifies book repair as the shop's focus.”
5. **s03-E50, identifying a good.** The repeated verb points to the potter even for a student who cannot distinguish goods from services. At `u03-1/cards-exits-49-52.md:21`, replace the two sentences with “Customers pay a potter for mugs. Customers pay a plumber for fixing sinks.” This keeps payment common to both choices.
6. **s03-E51 and s03-E55b, equipment used in a service.** Both keys explain capital as equipment people use to make things. Both cards show workers fixing existing things. At `items.csv:351` and in the Ask 1 answer at `u03-1/key-exits-49-52.md:16`, use “The wrench is a tool made by people. The repairer uses it to fix carts.” At `items.csv:379` and in the Ask 2 answer at `u03-2/key-exits-53-55.md:14`, use “The workbench is equipment made by people. The repairer uses it to fix clocks.” For s03-E51, the wrong-answer entry shown at `_scratch/keyread/social-studies-grade-3-u03-20261201-1/reveal.md:96` assigns the money diagnosis to “The water.” For that response, replace the diagnosis with “The child chose a natural resource instead of the tool used to fix carts.” Remove the money code from that response.
7. **s03-E51c, human work.** “The repairer who fixes the carts” identifies the person supplying the labor. The only scoring step is “names the skill.” At `items.csv:353` and in the Extra answer at `u03-1/key-exits-49-52.md:16`, use “The repairer, her work fixing carts, or her skill at finding what is wrong.” At `items.csv:353`, replace the steps with “Names the worker, her work, or her repair skill.”
8. **s03-E53b, yes or no.** A bare “No” answers the question, but the scoring step asks the child to say the money is kept. At `items.csv:365` and `u03-2/cards-exits-53-55.md:17`, use this stem, keeping the card's “Ask 2” label: “Savings Card, invented. A club puts $30 in a jar to save. Does the club still have the money? Explain your answer.”
9. **s03-E54, showing the comparison.** The positive sample “The pears” answers the prompt but omits the required use of costs. At `items.csv:370` and `u03-2/cards-exits-53-55.md:23`, use this stem, keeping the card's “Ask 1” label: “Market Card, invented. Which leaves more money after costs, stew or pears? Show or tell how you know.” At `items.csv:370`, replace the positive sample with “Pears. They leave $4 after costs, and stew leaves $3.”
10. **s03-Q5c, explaining a prediction.** The positive sample “Lee may make more benches” meets the prompt but omits the scored reason. At `items.csv:464` and `u03-5/packet-day67.md:30`, use “Packet A. What might Lee make more of? Use the money left after a sale to explain your thinking.” At `items.csv:464`, replace the positive sample with “Lee might make more benches because one bench leaves $3 more than one box.” Keep credit for other choices supported by the amounts.
11. **s03-Q11, explaining both readings.** The current passing sample gives two meanings. The scoring steps also require a reason for each. At `items.csv:479` and `u03-5/packet-day67.md:68`, use “Day 50 record, revised. What are two things people could mean by ‘needs’? Tell why each one matters.” At `items.csv:479`, replace the positive sample with “The school needs paper today so we can write. It also needs to save money so it can fix a broken sink later.”

Exposure before reveal:

- **s03-E50**, `courses/social-studies-grade-3/u03-1/cards-exits-49-52.md:21` and `:23`. “A potter makes mugs and sells them” names the only person described as selling. The question repeats “sells,” so a word match identifies the keyed person.
- **s03-E52b**, `courses/social-studies-grade-3/u03-1/cards-exits-49-52.md:37` and `:40`. “A shop down the street only repairs books” supplies a complete explanation of the shop's specialty. The prompt already calls the shop a specialist.
- **s03-Q4**, `courses/social-studies-grade-3/u03-5/packet-day67.md:16`. “Farah pays money, and Lee buys bread with it” supplies the transaction that the scoring row accepts as a positive sample. The passage leaves the advantage over direct trade for the child to explain.

Small faults: At `u03-2/cards-exits-53-55.md:21`, “a seller can make stew or pears” sounds as if the seller makes the fruit. Use “At a market, a seller can sell a bowl of stew or a bag of pears.”

Held back: None. The reveal lists zero held-back pages.

Not checked: Individual children's completed day 49 and day 50 records were unavailable. Q10 and Q11 were checked using examples, the blank forms, and the printed revision directions. Items outside the 24 assigned and rendered print pages were outside this read.
