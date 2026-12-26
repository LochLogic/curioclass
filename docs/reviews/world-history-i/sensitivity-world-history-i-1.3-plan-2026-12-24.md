# Sensitivity read: World History I, section 1.3 plan (days 11 to 15) and the unit 1 check, 2026-12-24

Agent read by docs/pipeline/briefs/sensitivity-read.md. The reader had not seen the work written. Read: docs/courses/world-history-i/u01-3.md whole; s01.md fields 4, 5, 9
and 10 with "Cares for days 6 to 15"; the P11 to P15, X11 to X15b and A rows of items.csv; the source rows for these days; s02.md field 4 (the six readiness questions);
the Srivijaya sheet; parts of the earlier sensitivity reports. No day of 1.3 is written yet. Nothing but this report was edited.

One difference from the brief's order: the reader opened the plan first, and then studied before judging.

FIRM is a hard fault only (AGENTS.md, "What a read fails on"). Everything else is SOFT, however much it matters.

## Verdict

**Pass with fixes, before days 11 and 14 are written.** The cares for days 6 to 15 are kept: people who were sold are named as people with no voice here, nobody forced is counted as choosing,
the insults stay unprinted, and nobody is asked for a faith. Two points are FIRM: the Sarnath drawing does not match the statue, and one of Yijing's two passages is dated and placed in the wrong book.

## What I studied

Pages were opened with a reading tool that gives a summary, unless marked. The communities' own voices:

1. Knowing Buddha Organization, Thailand, https://www.knowingbuddha.org . Asks people not to use images of the Buddha as decoration or put them in low places. The page as read says nothing about broken or headless images.
2. Ven. K. Sri Dhammananda, a Theravada monk, https://budsas.net/ebud/whatbudbeliev/209.htm . Buddhists honor an image to remember the Buddha's qualities. They do not pray to the stone.
3. National Commission for the Preservation of Antiquities, Peiping, 1930, statement on Aurel Stein, signed by its chairman Chang Ch'i, Tsai Yuan-pei of Academia Sinica and others,
   https://edspace.american.edu/justinjacobs/wp-content/uploads/sites/986/2022/01/22-Statement-Regarding-Sir-Aurel-Steins-Archaeological-Expedition-in-Chinese-Turkestan.pdf (text read).
   It says that he got his passport "under false pretence", and bought manuscripts at Dunhuang from a man who did not own them. It welcomes foreign scholars who work openly.
4. Nurhadi Rangkuti, Berkala Arkeologi 37:2, https://ejournal.brin.go.id/berkalaarkeologi/article/view/4404 , abstract. The article proposes that Teluk Cengal was a trading port of Srivijaya's time. The title is a question.
5. History of Odisha, https://historyofodisha.in/the-13th-major-rock-edict-of-asoka . Ashoka's text is left out at Dhauli and Jaugada. It holds that his regret is the heart of the text. A second page of the site, seen in search results only, says that the source was written by the victor.
6. Odisha pages of India's tourism ministry, https://www.incredibleindia.gov.in/en/odisha/bhubaneswar/the-unexplored-ashokan-rock-edicts-odisha . Its death toll differs from Ashoka's, so nothing here rests on it.

Sources of the plan, opened again:

7. Cleveland Museum of Art, 1943.278, https://www.clevelandart.org/art/1943.278 . The photograph was looked at. "Sarnath remains an important pilgrimage site for Buddhists worldwide."
8. Takakusu 1896, https://archive.org/stream/recordofbuddhist00ichi/recordofbuddhist00ichi_djvu.txt , pages xxvii to xxxv and liv to lv, read in the text itself.
9. BabelStone, Mawangdui maps, https://babelstone.co.uk/China/MawangduiMaps.html . Gives the Chinese notes, with no English and no reason for the empty villages.
10. Archaeology, May/June 2019, on the silk maps. The army map shows a frontier with a neighboring kingdom. It says nothing about empty villages.
11. Stein, Serindia, image 173, https://dsr.nii.ac.jp/toyobunko/VIII-5-B2-9/V-2/page/0173.html.en . The tower's measures are right.
12. Hultzsch 1925, Kalsi XIII, https://indike.org/pramana/inp.epigraphy.asoka.re.re13%2Akalsi~en-hultzsch . The three numbers, the Yona king and Tulamaya are right.

Errors to watch for: the Buddha as an art object with no living followers; Indonesia as a stop on the way to India; a people known only by a victor's numbers; finds with no word on who took them.

## FIRM

**1. U4b: the drawing as planned does not match the statue. Leave it out and keep U4c.** The plan says that only the head is lost, and that the figure stands straight in a plain robe. The museum's
photograph shows that the feet are lost too, that the raised arm is damaged, and that the body is not straight: the hips lean. The robe clings so closely that the body shows through it. A simple line
drawing would look like an unclothed body with no head. That is no fair picture of the Buddha to put on a test, in front of a Buddhist student or anyone else.

A plain line at the break and a label are not enough. A broken statue is not itself disrespectful: museums and Buddhists honor them. I found no Buddhist rule on drawing one. The trouble is what our line drawing would show.
Drawing another whole Buddha does not solve it, since we would then have to draw the face. U4c is whole, carries its key in full, and its label already says that Buddhists still visit.
The standard asks for art or a building, so U4c is enough.

- items.csv, s01-A5b, stem. Old: `Then look at U4b or U4c: write one thing you see, and what it suggests.` New: `Then look at U4c: write one thing you see, and what it suggests.`
- items.csv, s01-A5b, answer. Old: `U4b: a carved figure standing straight in a plain robe suggests that Buddhists honored the Buddha there. U4c:` New: `U4c:` The rest of the U4c key stands.
- items.csv, s01-A5b, steps. Old: `U4b or U4c: a thing seen and what it suggests` New: `U4c: a thing seen and what it suggests`
- items.csv, s01-A5b, samples. The right sample praises a face that the statue does not have. Old: `The statue has a peaceful face, so Buddhists there honored the Buddha.`
  New: `There are gates and a path around the mound, so people came and walked around it.` Old: `It is a nice map and statue.` New: `It is a nice map and building.`
- wrongs.csv, s01-A5b. Old: `The statue shows what everyone believed.` New: `The building shows what everyone believed.` Then build the tables again.
- s01.md, field 5, delete: `**U4b.** A Curio Class drawing; label, "The Buddha, standing. Carved in sandstone at Sarnath, India, in the 400s. The head has been lost."`
- s01.md, field 10. Old: `Our drawing and a Cleveland Museum statue take their place.` New: `Our drawing takes their place.`
- u01-3.md, day 14. Old: `the three U4 drawings` New: `the two U4 drawings`. Old: `**The three pictures.**` New: `**The two pictures.**` Delete the whole U4b bullet.
- u01-3.md, day 14, set description. Delete: `U4b: "A figure stands straight, in a thin plain robe. The head is lost."`
- u01-3.md, day 14, U4c. Old: `It carries its key in full, and students choose between U4b and U4c.` New: `It carries its key in full.`
- u01-3.md, day 14, Sources: delete `14-U4b, `. Field 11: Old: `the A4 outlines and three drawings` New: `the A4 outlines and two drawings`. Retire sources.csv row 14-U4b.
- The item has changed, so it needs a new key read.

**2. Day 11: Yijing's second passage is not from the book the label dates.** The label says that he wrote "this" about 691 and sent it home in 692. That fits the first passage, from his Memoirs. The second, "In the
fortified city of Bhoga", is from his note to another work, the Mulasarvastivada-ekasatakarman (Takakusu, page xxxiii, note 7, and page xxxiv). Takakusu gives that note no year where he prints it. He does
show that Yijing was in Srivijaya: "I am now staying at Bhoga", and "stay here". This is the first source for the check called origin, so the label must be right.

- u01-3.md, day 11, Sheet, label. Old: `He sailed in 671. He wrote this about 691, while he was still in Srivijaya, and sent it home to China in 692. Translated in 1896.`
  New: `He sailed in 671. These lines come from two of his books. He sent the first home to China in 692. He wrote the second while he was living in Srivijaya. Translated in 1896.`
- u01-3.md, day 11, Teach. Old: `"A monk from China wrote this about 691, while he was still in Srivijaya."` New: `"A monk from China wrote this in the late 600s. He had lived in Srivijaya himself."`
- sources.csv, row 9I, note, add: `The passage on Bhoga's 1,000 monks is from Yijing's note to the Mulasarvastivada-ekasatakarman, pages xxxiii to xxxiv; no year is given there. The six months are from the Memoirs, page xxx.`

## SOFT, most useful first

**3. The cut in Yijing removes the line that shows Indonesia as a place of learning.** The sheet keeps "he had better stay here one or two years" and drops the reason: its monks studied all that was studied in India.
With the cut, Srivijaya can look like a waiting room.
- Old: `whose minds are bent on learning and good practices. ... If a Chinese priest` New: `whose minds are bent on learning and good practices. They investigate and study all the subjects that exist just as in the Middle Kingdom (... India) ... If a Chinese priest`
- Glosses, add: `the Middle Kingdom, here the middle part of India, and not China;`

**4. "Not returned" is our reading, and it may be wrong.** The Chinese is 不反. The page gives no meaning. The second word can mean "return" or "rebel", so the note might say "did not rebel". I found no page that settles it.
"Now no people" (今毋人) is plain. Use only that kind of note.
- u01-3.md, day 12, box 2. Old: `"57 households, not returned"` New: `"81 households, now no people"` (village 81 on the same page). The same change in the note of sources.csv row 12C.
- Same box. Old: `It counts the houses of each village` New: `It counts the households of each village`

**5. Name Stein, to students and to the teacher.** A sheet that asks "Who made it?" should not hide a maker behind "a book of 1921".
- Box 4. Old: `A book of 1921 says that it still stood about 15 feet high.` New: `Aurel Stein, who dug there, wrote in 1921 that it still stood about 15 feet high.`
- Teacher lines, day 12, add: `"Stein measured this tower. He carried what he found out of China. In 1930 a commission of Chinese scholars wrote that he had misled officials about his aims, and had bought old books from a man who did not own them. We use his measurements and say whose they are."`
- Add a source row for the statement of 1930 (number 3 above), paraphrase only.

**6. The Maurya card.** The numbers are right and are given as Ashoka's. "Fought a war in" is softer than his own word, and "Whose choice?" has no people beside it. Nothing says where Kalinga is today, or that he wrote of regret.
- Old: `King Ashoka fought a war in Kalinga, in eastern India.` New: `King Ashoka conquered Kalinga, now mostly the state of Odisha in eastern India.`
- Old: `Two others stand there in its place. Whose choice?` New: `Two others stand there in its place. He also wrote that he was sorry for this war. We do not have the words of the people of Kalinga. Whose choice was the war?`

**7. U3 on the paper.** Most students read it silently, so "Leave quiet after it is read" has no moment.
- Old: `Leave quiet after it is read.` New: `If you read it aloud, stop for a moment after the numbers. If a student is upset, let them stop and come back to it.`
- s01-A1, line e: the label itself says "conquest". Add to the answer: `"Ashoka calls it a conquest, but he sent ideas" is right for e.`

**8. Rangkuti's view is a little too small.** The article proposes a port, and does more than ask.
- Packet C. Old: `"He asks whether a harbor of Srivijaya stood there. It is not proved."` New: `"Rangkuti thinks that a trading port of Srivijaya's time stood there. It is not proved."`

**9. Packet B sets a person beside a camel load in one breath.**
- Old: `a tax of 22 denarii "for each person" brought in to be sold, about 3 for a camel load of dried goods; it was cut in stone`
  New: `a tax of 22 denarii for each person brought in to be sold. Goods had their own taxes: a camel load of dried goods paid about 3. The law was cut in stone`
- The quotation marks go, because the source row says paraphrase only.

**10. Packet E.** Old: `"We do not have Maniakh's own words."` New: `"This is a Roman's account. We do not have Maniakh's own words, or the ruler's."`

**11. The six traditions are living.** Old: `These ask what you remember about six traditions from earlier grades.` New: `These ask what you remember about six traditions from earlier grades. People still live by all six.`

**12. Sanskrit.** Old: `a language of India used in Buddhist books` New: `an old language of India, used in Hindu and Buddhist books`

## The nine questions

1. **U4b.** Leave it out and keep U4c. See FIRM 1 for the key.
2. **Stein.** Yes. Tell the teacher in a short note, and give students his name. See SOFT 5.
3. **Empty villages.** "Now no people" holds. "Not returned" is not settled, so drop it. The teacher's line ("We do not know. Do not guess for them.") is right: keep it word for word.
4. **Yijing.** Good as a first source once FIRM 2 is mended. The glosses for priests and the West are right. With SOFT 3, Indonesia is seen as a place with its own learning. The teacher's line that Buddhists live in Indonesia today is good.
5. **Kalinga.** The numbers are right in both places and are given as Ashoka's own. "Whose choice?" stays, with SOFT 6.
6. **Packet.** The tax and the garden stone are fair: "No source here gives their words" and "It takes owning people for granted" must stay. Rangkuti is shown with respect, by name and country; "not proved" is right (SOFT 8). Menander: SOFT 10.
7. **Lines c, f, g and A1b.** Fair. In c the people who were already there are in the line, and A1b makes them the answer. In g the herders act for a reason and are not a "flood". No real people is hinted at. No change.
8. **Readiness.** Right. "Nobody is asked which one is theirs, or whether they have one" also covers students with no faith. SOFT 11 is a small addition.
9. **Port guide.** Right as written. It tells the teacher that lines were cut, why, and not to read them aloud. No change.

## Could not settle

- **不反.** A reader of Chinese should check it if it is ever used.
- **Damaged images of the Buddha.** No Buddhist page that I opened speaks of drawing or showing one.
- **The words of people in Odisha.** The pages opened are a history site and a tourism page. No Odia scholar's own article was read.

Browser check (refused, 403): UNESCO's page for Muarajambi, https://whc.unesco.org/en/tentativelists/6827/ ; VOI on the Muarajambi museum, https://voi.id/en/news/587696 ;
the International Dunhuang Programme, https://idp.bl.uk/?p=6596 . After the refusal the reader also tried the UNESCO page once in the app's browser, and that was blocked. Not reached: the Indonesian ministry's book on
Srivijaya (address not found). Nothing here rests on these pages.
