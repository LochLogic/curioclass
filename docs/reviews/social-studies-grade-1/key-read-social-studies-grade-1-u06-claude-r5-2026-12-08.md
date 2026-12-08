# Key read: social-studies-grade-1, unit 6, recheck (Claude, r5, 2026-12-08)

- Run: social-studies-grade-1-u06-20261208-5
- Items: 4 (s06-E1, s06-E2, s06-E14, s06-E15). Solved cold: 4. Unsolved: 0.
- Directions file: none. Open points given: none.
- Reader: a new reader who did not write, read, review or fix any part of this unit.

## Exposure

None. Files opened before reveal: the job file (/tmp/ss-sec/g1-keyN-u6.md), packet.md, answers.csv, and
courses/social-studies-grade-1/u06-4/packet-day-67.md through `keyread.py view ... --for s06-E1,s06-E2,s06-E14,s06-E15`.
After reveal: reveal.md, AGENTS.md, courses/social-studies-grade-1/u06-4/d067.md (to check what each child marks on).
No helper files were made.

## Results by item

- **s06-E1:** matches the key on the main answer (cleared path or coats in A, walkway roof in B, both sign lines).
  My answer also listed piled snow in A and rain in B as right; the key's wrong I rejects the snow and I agree. That
  was my error. See faults B1, B2 and S3.
- **s06-E2:** matches the key exactly (A's lunch line; "the picture does not tell" for B).
- **s06-E14:** matches the key (Constitution and roads line, or "They all mark national events"). See B2, B3, S2.
- **s06-E15:** matches the key (languages, born here or moved, beliefs, or "Each family marks them in its own way").
  See B2, B3.

## Faults

### Blocking

**B1. s06-E1: a right answer for B is missing from the key (stage: data, items.csv key).** Source B shows people in
light clothes. A does not show light clothes, and the key already credits the warm coats in A as a thing people use.
So boxing the light clothes in B meets the task, but the key's answer names only the walkway roof for B. A teacher
scoring from the answer line could mark a right child wrong. Change the answer to: "...and on the roof over the
walkway or the people in light clothes in B." Add the light clothes to the first step's "such as" list too.

**B2. s06-E1, s06-E2, s06-E14, s06-E15: no child has their own copy to mark (stage: page, d067.md).** All four items
are "scored from paper": each child boxes, joins and circles on sources A and B and on the Willow Town record. But
d067's print line gives per child only the student page (the four E16 cards), and the packet with the sources and
item sheets is per class. A child has nothing of their own to mark, and no evidence is kept for scoring. Change the
print line to: "Per child: student page; the item sheets from the assessment packet (sources A and B with the
language and lunch cards, the Willow Town record). Per class: assessment packet, unit 6; record sheet, unit 6." If
the item sheets are already meant per child, say so in the packet and the materials line.

**B3. s06-E14, s06-E15: the Willow Town record is one paragraph (stage: page, packet-day-67.md; data, key).** The
unity line "They all mark national events." and the difference line "Each family marks them in its own way." sit side
by side. A grade 1 child circling in a paragraph can easily loop both, and the key does not say what that earns.
Change: print each sentence of the record on its own line, with space between, and add to both keys: "A circle
around both lines about national events earns neither item."

### Small

**S1. s06-E1: a wrongs row has no letter (stage: data, wrongs.csv).** "Joins both signs to the same language card"
shows as "wrong answer :" with a blank letter. Give it a letter. Also d067's after-class line groups item 1 under
error A only and puts I under item 2, while E1's wrong is I; check the letters match.

**S2. s06-E14: the key leans on a passage nothing asks for (stage: data, key).** The answer reads "...is circled,
with the new passage showing one government for the whole country", which sounds like a required part, but the child
only circles. Change to: "The line that they live under the United States Constitution is circled." The executive
Power line read in the stem is not used by E14 or E15; it adds listening load for grade 1. Check that E16 uses it, or
drop it.

**S3. s06-E1: the cleared path and the piled snow touch in the drawing (stage: page).** A box around the path may
take in the snow beside it. Add to wrong I: "Boxes only the snow pile, not the path or the people clearing it."

## My errors, what I did not check, rules

- My error: E1 listed piled snow and rain as right; both are natural features, not things people do or use.
- Not checked: this is a recheck of named items, so step 6 (rule 4 reuse, source rows, held passages) was not run.
  I did not open the key page key-packet-day-67.md, the record sheet or sources 56C, 56D, 59A and 67A; the facts in
  the captions were judged, not checked against source rows.
- Pictures: the packet describes the drawings in words; no PNG was named, so I solved from the descriptions.
- Rules broken: none. I edited nothing in courses/, data/ or scripts/.
