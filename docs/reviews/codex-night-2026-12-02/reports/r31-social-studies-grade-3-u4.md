STATUS: EXPOSED
Run: social-studies-grade-3-u04-20261201-5
Course: social-studies-grade-3  Unit: 4

## Opened before reveal

1. After the requested pack command, I opened `_scratch/keyread/social-studies-grade-3-u04-20261201-5/packet.md`. It showed the student section of `courses/social-studies-grade-3/u04-5/d088.md`, then the contents of `courses/social-studies-grade-3/u04-5/packet-day88.md`.
2. `view social-studies-grade-3-u04-20261201-5 courses/social-studies-grade-3/u04-5/packet-day88.md --for s04-Q7b,s04-Q7c,s04-Q7d,s04-Q7e,s04-Q7f,s04-Q8,s04-Q8b,s04-Q8c,s04-Q9,s04-Q9b`
3. `view social-studies-grade-3-u04-20261201-5 courses/social-studies-grade-3/u04-1/blank-day72-importance-record.md --for s04-Q9,s04-Q9b`
4. `view social-studies-grade-3-u04-20261201-5 courses/social-studies-grade-3/u04-5/d087.md --for s04-Q9,s04-Q9b` showed the student section.
5. I opened the run's `answers.csv` to read its template, reopened it to fill it, and read it back to verify all ten answers and methods before reveal.

Each view used `python -X utf8 scripts/keyread.py`. In the citations below, day 88 files are in `courses/social-studies-grade-3/u04-5/`, the importance record is in `courses/social-studies-grade-3/u04-1/`, and `items.csv` is in `data/plans/social-studies-grade-3/`.

## Exposure before reveal

- **s04-Q7b, s04-Q7c, s04-Q7d, s04-Q7e, s04-Q7f, s04-Q8, s04-Q8b, s04-Q8c, s04-Q9, s04-Q9b.** The shared packet showed the adult's administration note before page 1, including the word limit, key check and prior-teaching condition. It appeared at run `packet.md:155`, from `packet-day88.md:10`, and again in the packet view. Lines 159 and 200 of the run packet also showed instructions to the person printing records A and C, from source lines 14 and 55.
- **Record D items s04-Q7b through s04-Q7f, s04-Q8 and s04-Q8b.** Run `packet.md:211`, from `packet-day88.md:66`, included the reader's direction ?Read aloud once. Before reading, say?. The definitions following that direction are words the child hears.
- **s04-Q9 and s04-Q9b.** Run `packet.md:228`, from `packet-day88.md:83`, showed the adult's instruction about returning the child's card. The child receives the completed card itself. None of these adult directions supplied a keyed response.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s04-Q7b | Primary. | Primary. | PASS | D quotes the agreement that the two parties made. |
| s04-Q7c | Those are words from the paper the two sides made in 1854. | Made for the agreement, at the time, by the people making it. | FAIL | My answer fits. The scoring steps can withhold credit from the key's own good sample for giving only one of two separately scored reasons. See `items.csv:616` and `key-day88.md:37`. |
| s04-Q7d | How many treaties does the tribe tell about from the 1800s? | A question about the treaty years, such as how many treaties the tribe made. | FAIL | D answers my question with seven. The key also accepts ?How many treaties did the tribe make?? D never says the seven described are the tribe's lifetime total. See `packet-day88.md:72` and `items.csv:617`. |
| s04-Q7e | Secondary. | Secondary. | PASS | The question specifies the 1854 agreement. The history page describes it from the present. |
| s04-Q7f | The tribe is telling the story today about agreements made long ago. | The tribe wrote a later account looking back at the treaties. | PASS | My answer explains the relationship between this account and the earlier event. |
| s04-Q8 | Native nations made agreements with other governments in the past and run programs for children in their communities today. | A claim that fits both places and addresses past and present, such as making agreements then and helping people today. | FAIL | My claim fits. The positive scoring sample says ?still shape this place by governing and sharing knowledge.? It leaves the past action implicit and treats the two places as one, even though the packet distinguishes the region from Wisconsin. See `items.csv:620` and `packet-day88.md:48`. |
| s04-Q8b | In 1854, the Menominee and the United States made a treaty at the Falls of Wolf River. | An accurate supporting detail from D, such as the treaty's place and year. | PASS | The passage identifies both parties, the year and the place. That evidence supports my claim about making agreements. |
| s04-Q8c | The Narragansett Education Department offers tutoring that children from other Native tribes can use too. | A different supporting detail from B, such as leadership by the Chief Sachem and Tribal Council. | FAIL | The source-credit question at `packet-day88.md:47` gives the answer away for a claim about helping children. It names three usable services. Also, `items.csv:622` scores any different accurate detail from B, even one unrelated to the child's claim. |
| s04-Q9 | People who write signs for historic places in our town. | A named group beyond the class. | FAIL | My example qualifies. As a fresh question, it gives the answer away. The group is already written on the returned card (`blank-day72-importance-record.md:12`, `packet-day88.md:83,85`). The teacher actually scores the card. |
| s04-Q9b | They need to tell visitors what Native nations did here long ago and what the nations still do here today. | A reason tied to the named group. | FAIL | My reason fits the sign writers' job. As a fresh question, it gives the answer away. The returned card already carries the child's reason (`blank-day72-importance-record.md:14`, `packet-day88.md:83,86`). A different valid answer on day 88 would go unscored under `d088.md:33`. |

## Blocking faults

1. **s04-Q7c.** At `items.csv:616`, the good sample is ?It was made for the agreement.? Under `key-day88.md:37` a teacher scores each look-for separately. That child can lose the time mark despite correctly identifying the paper's role. Replace the `steps` field with ?explains that these words come from the agreement itself or from the people making it at the time?. This keeps ?because it is old? insufficient.
2. **s04-Q7d.** At `items.csv:617`, replace the `answer` field with ?A question the description answers, such as how many treaties from the 1800s the tribe tells about on this page.? Replace the positive sample with ?How many treaties from the 1800s does the tribe tell about on this page?? At `key-day88.md:26`, replace the first sentence after the item label with the same answer wording. All three then use the count actually supported by `packet-day88.md:72`.
3. **s04-Q8.** At `items.csv:620`, replace the positive sample with ?Native nations made agreements with other governments long ago and help children learn in their communities today.? A teacher can trace each half to a different record. Children can still express another claim that both records support.
4. **s04-Q8c.** At `packet-day88.md:47`, replace the entire sibling prompt with ?Ask: Whose website supplied the information in Record B?? Use ?Whose website supplied the information in Record B?? for the same prompt printed at `d088.md:97` (`s04-Q5b`). This still asks for the source and leaves the child to choose evidence. At `items.csv:622`, replace `steps` with ?a different, accurate detail from Record B that supports the child's claim?. Replace the first sentence after the label at `key-day88.md:31` with ?Accept a different detail from B that supports this child's claim, such as who leads the tribe for a claim about government or whom tutoring serves for a claim about education.?
5. **s04-Q9 and s04-Q9b.** The revised card is the child's own assessed work (`key-day88.md:37`). Keep that evidence and make the two student directions match what is scored. At `items.csv:623` and `packet-day88.md:85`, use ?On your revised card, point to the group you named.? At `items.csv:624` and `packet-day88.md:86`, use ?On the same card, point to your reason. Turn in the card with your packet.? Retain the packet's ?Ask:? prefix on those two lines. At `d088.md:36`, replace the opening sentence with ?Children check their revised cards, then reread and finish their answer sheets.? These changes remove the request for a second set of answers while preserving the two scores.

## Small faults

In `packet-day88.md:76,79`, ?that kind? makes the child carry the previous question into the next one. ?What about the treaty passage helped you decide?? and ?What about the history page helped you decide?? would keep the references clear when read aloud.

## Refused by keyread

None.

## Held back

None listed in `reveal.md`.

## Not checked

No individual child's completed card was available. The Q9 pair uses an original example to test the key. I did not verify the external tribal websites or grade items outside the ten assigned.
