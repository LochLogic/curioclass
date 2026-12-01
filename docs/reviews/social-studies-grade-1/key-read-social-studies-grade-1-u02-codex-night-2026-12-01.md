STATUS: EXPOSED
Run: social-studies-grade-1-u02-20261201-1
Course: social-studies-grade-1  Unit: 2

Opened before reveal:

1. Ran the requested pack command for the 17 named items.
2. Read `_scratch/keyread/social-studies-grade-1-u02-20261201-1/packet.md`.
3. Viewed `courses/social-studies-grade-1/u02-1/cards-exits-11-13.md` for s02-X11, s02-X12, s02-X12b and s02-X13.
4. Viewed `courses/social-studies-grade-1/u02-2/cards-exits-14-19.md` for s02-X14, s02-X15, s02-X15b, s02-X16, s02-X17, s02-X19a and s02-X19b.
5. Viewed `courses/social-studies-grade-1/u02-2/cards-day18-packet.md` for s02-E1, s02-E2, s02-E3, s02-E3b, s02-E4 and s02-E5.
6. Read the run's `answers.csv`, filled it, then reread it to verify 17 distinct items with a nonempty answer and method apiece. Reveal then locked the answers.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s02-X11 | Wind on November 4 and 11, one week apart. | Put wind on 4 and 11. It was noted both times. | PASS | The dates support two observations seven days apart. |
| s02-X12 | Tomorrow. | Tomorrow's square. | PASS | Of the two squares, tomorrow fits “will clap.” |
| s02-X12b | Yesterday the class sang. Today the class listens. Tomorrow the class will clap. | Sang yesterday, listens today, will clap tomorrow. | FAIL | The spoken prompt gives all three scored verb forms in answer order. |
| s02-X13 | February 12 weather chart, May 7 visit, August 19 boat. February comes first. | Same placements and month-order reason. | PASS | Following the month names gives this order even though May has the smallest day number. |
| s02-X14 | Map and story people tell. Both cards are made up. | Map and story people tell. Neither is a real record. | FAIL | The stem names the map. The directions announce the answer to the real-record question. |
| s02-X15 | Old photographs of the yard. | Old photographs of the yard. | FAIL | The paired spoken stem names the correct choice. It gives no direction to finish marking first. |
| s02-X15b | The photos show the earlier yard for comparison with today's yard. A particular change cannot be identified here. | The photos could show what the yard looked like earlier. | FAIL | The first question asks what changed. The card supplies no dated comparison that establishes a change. |
| s02-X16 | The teacher's table stayed. The hanging lamp became a ceiling light. | Same table, different lighting. | FAIL | “Both have a teacher's table” gives the mark before the child compares the pictures. |
| s02-X17 | Gate photo for appearance. The former pupil can describe lessons they remember. | Gate photo, then pupil's recording because it tells about lessons. | FAIL | “Telling about lessons” in the stem supplies the complete reason the key accepts. |
| s02-X19a | Book repairs on January 5 and 12, one week apart. | A repair on each date, once a week on the dates shown. | PASS | The two marks establish a seven-day interval. |
| s02-X19b | Letter. | Letter card. | PASS | A stamp and a name on folded paper distinguish the letter from the two other choices. |
| s02-E1 | Leaves on October 6, 13 and 20. Point to all three. The drawings are a week apart each time. | All three dates, a weekly pattern, and the dates as evidence. | PASS | Both gaps are seven days. |
| s02-E2 | Yesterday they drew leaves. Today they display them. Tomorrow they will label them. A possible real entry is “We read a poem together,” if it happened and is new to today's square. | The same three tenses and a real classroom experience on today's real square. | FAIL | The read-aloud models the present answer, the scoring step requires “will” for every future answer, and the card's paper instructions omit the option to tell. |
| s02-E3 | April 11 book swap, September 15 first assembly, December 8 music day. | April 11, September 15, December 8. | PASS | Ordering the months settles all three placements. |
| s02-E3b | The March 3 field trip. March comes before October. | The field trip, by month. | FAIL | “Which came first?” elicits the event alone. The scoring step also specifies the method, and both the reading order and the smaller day number give the same choice. |
| s02-E4 | Photograph and letter. Children sit in rows of wooden desks. Lee's letter is pretend. | Photograph, letter, a supported classroom detail, and an invented letter. | FAIL | The questions name both source kinds and the read-aloud identifies the card as made up. A child using the spoken description can name a correct detail while the scoring step requires pointing. |
| s02-E5 | The dated sign photo could show its shape and words. A former pupil's recorded story might tell what children learned. | Sign photo for appearance. A relevant second source and what it could tell about lessons. | PASS | Both reasons link a source from the right school to the requested information. |

**Exposure before reveal**

Here `packet.md` means the run packet in step 2. Card filenames refer to the exact paths in steps 3 to 5. Card line numbers refer to the source files.

- s02-X12b. `packet.md:24` and `cards-exits-11-13.md:22` give “sang, listens and will clap” in order immediately before asking for those three forms.
- s02-X14. `packet.md:38` calls the first source a “drawn map” and describes both inventions. `cards-exits-14-19.md:10` requires the teacher to say “These cards are made up” before the real-clue question on line 16.
- s02-X15. `packet.md:51`, the s02-X15b stem, calls old photographs “the more helpful source.” This exposes the choice for s02-X15 at line 45. The separate exit card uses the neutral follow-up “Why?” at `cards-exits-14-19.md:22`.
- s02-X16. `packet.md:58` says “Both have a teacher's table” immediately before asking which feature stayed the same.
- s02-X17. `packet.md:65` says the former pupil is “telling about lessons.” That supplies the keyed reason for choosing the recording for lessons.
- s02-E2. `packet.md:93` and `cards-day18-packet.md:22` supply “children display the leaves” under today. This exposes the present-tense part only.
- s02-E4. `packet.md:114` asks “What kind of source is each?” and then calls them “the photograph” and “the letter.” `cards-day18-packet.md:10` requires the teacher to announce that the practice card is made up. Line 14 supplies the caption and accessible description used for the classroom detail.

Blocking faults:

The CSV references below are to `data/plans/social-studies-grade-1/items.csv`. Each quotation is replacement wording for the identified field or passage.

1. **s02-E4, CSV line 44 and `cards-day18-packet.md:30`.** Keep the provenance label, caption and neutral description. In the CSV stem replace the three questions after “Ask” with “Look at the two sources. What kind is each? Tell or point to one thing the first source shows about the room. Lee says class began with a bell. Can Lee's practice card tell us for sure that this real class used a bell? How do you know?” For the last part of the key use “No. Someone made up Lee's message for practice.” Replace the two scoring steps about the detail and the letter with “tells or points to one classroom detail supported by the image or its description” and “explains that the made-up message cannot establish that the real class used a bell.” On card line 30 replace the final sentence with “For each source, circle a camera picture or an envelope picture. For the bell question, record the child's answer and reason.”
2. **s02-X15 and s02-X15b, CSV lines 34 and 35.** The follow-up gives away line 34's answer and poses a question the images cannot settle. Replace the stem on line 35 with “After the child marks a choice, ask: What could the source you chose show us about our school's yard long ago?” The pictured choices and line 34's key already support that sequence.
3. **s02-X16, CSV line 36.** Replace the stem with “These are two drawings of a pretend classroom. Look at the room long ago. Now look at the room today. Of the two marked choices, circle the thing that stayed the same. What changed?” For a spoken description, use the two separate room descriptions in `cards-exits-14-19.md:26`. A child can compare them without the teacher identifying the shared feature.
4. **s02-X14, CSV line 33 and `cards-exits-14-19.md:16`.** Replace the stem with “These cards were made for practice. One shows where a river, a bridge and houses are. In the other, a person tells what they remember. Circle each kind: map, photograph or story people tell. A child says, ‘This bridge was in a real town long ago.’ Can these cards tell us that for sure? Why?” Use that last pair of questions for the card's spoken part. Replace the final scoring step with “explains that the cards were made up, so they cannot show that a real town had this bridge.” The answer to the spoken part is “No. The town and the person in these practice cards were made up.”
5. **s02-X12b, CSV line 31 and `cards-exits-11-13.md:22`.** Replace the spoken prompt in both places with “After everyone marks the clapping square, give these clues: listen today, clap tomorrow, sing yesterday. Say: Start with yesterday. Tell the class's story in three sentences. Use yesterday, today and tomorrow.” Replace the last scoring step with “uses a future form for clapping with tomorrow, such as ‘will clap’ or ‘is going to clap.’” This asks the child to form the verbs and protects the earlier paper choice.
6. **s02-E2, CSV line 41 and `cards-day18-packet.md:22`.** Use these action cues in both read-aloud directions: “First picture: drawing leaves. Next picture: putting leaf pictures on the wall. Last picture: adding labels.” Replace the tense steps with “tells the drawing as past with yesterday | tells the display as happening today | tells the labeling as still to come tomorrow, using a future form such as ‘will label’ or ‘are going to label.’” Replace the last sentence on card line 22 with “On today's real calendar square, draw one thing you did in class today that is missing from the square, or tell it so your teacher can write it there.”
7. **s02-X17, CSV line 37.** Replace “a recording of a former Cedar pupil telling about lessons” with “a recording of someone who went to Cedar School long ago.” For the second sentence of the answer use “For lessons, choose the recording. Someone who went to Cedar could remember what the children learned or did in class.” Replace the good sample with “The recording. The person went to Cedar and might remember what they did in class.” The card on `cards-exits-14-19.md:32` already limits its label to the speaker's connection to Cedar.
8. **s02-E3b, CSV line 43 and `cards-day18-packet.md:26`.** Replace the spoken case in both places with “In the same year, a spelling bee was on October 3 and a field trip was on March 20. Which came first? Show or tell how you know.” Use “The field trip came first because March comes before October” for the keyed answer. A child can now show the month comparison by pointing, and choosing the first event read or the smallest number gives a different answer.

Small faults: In s02-X12, CSV line 30, “a pretend class, heard as The class will clap” is awkward to read aloud. Replace the introduction with “Say: This is a pretend class. The class will clap.”

Held back: None. The reveal listed zero pages.

Not checked: The original photograph, finished printed cards, a live classroom calendar, and an actual child's personal entry. I used the supplied photograph description and evaluated the personal entry as a teacher would. The review covered the 17 requested items and the three card views listed above.

## How the read was kept blind (filed by Claude)

Codex night runner v2 (queue line 17) ran keyread.py pack, view and reveal on the owner's checkout; course pages were opened only through `keyread.py view`. The exposures it lists are stems and card directions, triaged below. Passes recorded with `keyread.py accept` (owner's rule, DESK-ANSWERS 2026-12-01).

## Lead triage (Claude, 2026-12-01)

Real and fixed, all nine: X12b (spoken now gives bare clues, child forms the tenses), X14 (stem no longer names the map; spoken asks whether the made-up cards can prove a real bridge), X15 (X15b no longer names the answer), X16 (stem no longer names the shared table), X17 (stem no longer gives the reason), E2 (actions read without a tense; tell-or-draw option on the card), E3b (dates now set reading order and day number against the answer), E4 (detail may be told or pointed to; bell question replaces "is the letter real").
Accepted as read: X11, X12, X13, X19a, X19b, E1, E3, E5.
