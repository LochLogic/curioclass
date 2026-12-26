STATUS: FAIL

# Sensitivity and source read: World History I, section 2.4's plan (days 26 to 30, with the unit check), 2026-12-24

One fresh reader (Opus), by docs/pipeline/briefs/sensitivity-read.md. This report is the only file written. No stamp was filed. This is an agent's read: no member of these communities has seen the words.

## Verdict

**Fail, on seven hard faults. The design holds, and the care in it is real.** The largest: the plan says that no page tells what the Kushans' subjects suffered, and one of its own pages does (F1). The Byzantine packet has two false lines about its own law book (F2, F3). One key calls Justinian's law "the same for all" (F4). All seven are mended in a few words. No stem and no minute changes.

"Plan" is docs/courses/world-history-i/u02-4.md. CSV files are in data/plans/world-history-i/. The exits block of the plan is made from items.csv: change the CSV, then run `plan.py tables`.

## What I studied

Pages were read through a tool that reports a page and does not show it. Check any new quotation against the page before it is printed.

| Page | Whose | What it taught |
|---|---|---|
| [Israelite Samaritans, history](https://www.israelite-samaritans.com/history/) | The Samaritan community | A living people of about 760, on Mount Gerizim and in Holon. They call themselves Israelite Samaritans. They speak of forced conversion and slaughter in their past. The page does not name Justinian |
| [Jewish Encyclopedia, Justinian](https://www.jewishencyclopedia.com/articles/9097-justinian) | Jewish | Limits on new synagogues, on witness in court, and on Passover. Samaritan synagogues were ordered destroyed. After the revolt many Samaritans were killed or sold into slavery |
| [Muslim Heritage, House of Wisdom](https://muslimheritage.com/house-of-wisdom/) | Muslim heritage group | People of many faiths worked in Baghdad, and the scholars added new work: they did not only keep old books |
| [Access to Insight, SN 56.11](https://www.accesstoinsight.org/tipitaka/sn/sn56/sn56.011.than.html) | Buddhist | The Buddha is "staying at Varanasi" when he first teaches five monks |
| Patriarch Bartholomew and the Turkish president on Hagia Sophia, 2020 | Orthodox; Turkish | Seen in search results only, not opened. The Patriarch: it belongs to all humanity. The president: its doors are open to everyone |
| [Royal Museum for Central Africa, religion](https://expotsimba.africamuseum.be/en/exhibition/highlights/religion) | Museum in Belgium | In older Kongo religion there is one creator God, and ancestors matter as much. Kongo crucifixes join the older religion and the new |
| [UN News, 10 July 2020](https://news.un.org/en/story/2020/07/1068151) | United Nations | Hagia Sophia: a museum in 1934, a mosque again in 2020 |

- **Errors to avoid:** learning "saved for Europe"; art as a gift from Greece; Samaritans as a people of the past; Hagia Sophia told as only a loss or only a gain; Kongo Christians as people who only received.
- **Where people disagree:** on Hagia Sophia's use; on who led the Muslim community; on whether the cross had an older meaning in Kongo.

## Findings: FIRM

### F1. The plan's own Chinese history tells of harm under the Kushans (26D)
Section 15 of the page, on India, says that the Kushans "killed their kings and installed Generals to govern them". Section 13 says that they then "became extremely rich". Section 21 says that people in Kashgar dreaded them. So "No page we opened tells" is false, and it makes the Kushans look the mildest of the three. It is honest to say that no page tells of taxes or of farmers' thoughts.
- Plan, Three empires, Kushan box, old: `people whose lands were taken in war. No page that we opened tells what taxes they paid."`
  new: `people whose lands were taken in war. The Chinese history says that Kushans killed kings in India. No page that we opened tells what taxes people paid."`
- Plan, day 26, Must stay, old: `"No page we opened tells what the Kushans' own subjects suffered. That is a gap in our pages. It is not proof that they were content."`
  new: `"A Chinese history says that the Kushans killed kings in India and put generals in their place. No page we opened tells of taxes, or of what farmers thought. That is a gap in our pages. It is not proof that they were content."`
- Plan, Kushan packet, page 4, old: `In war, people got rulers whom they had not chosen.`
  new: `A Chinese history says that the Kushans killed kings in India, put generals in their place, and grew very rich.`
- items.csv s02-P26-4, answer, old: `people whose lands were taken in war, and taxes are not told`
  new: `people whose lands were taken in war, or the kings who were killed, and taxes are not told`
- sources.csv 26D, why: add `; kings in India killed and generals set over their lands (section 15)`.

### F2. "Enslaved people did not gain" is false by the packet's own book (27A)
Book I, title 5 makes all freed people full citizens. Title 7 ends a limit on how many people an owner could free by will, as "an obstacle to freedom". The book still keeps slavery, and that is the harm to tell.
- Plan, Byzantine packet, page 4, old: `Enslaved people did not gain. The law book says that slavery is 'against nature', and keeps it.`
  new: `The law book says that slavery is 'against nature', and keeps it. It made it easier to free people, and gave those who were freed full citizenship. Everyone else who was enslaved stayed so.`

### F3. A quotation is given to daughters, and it is about other kin (27A)
"Whether they be males or females" (III.2) speaks of relatives through the father's line, not of sons and daughters. And mothers had a right to inherit before Justinian, from Claudius and Hadrian: he made it full (III.3).
- Plan, Byzantine packet, page 3, old: `It says that daughters inherit as sons do, 'whether they be males or females', and it gave mothers the right to inherit from their children."`
  new: `It says that relatives on the father's side inherit alike, 'whether they be males or females', and it gave mothers a fuller right to inherit from their children."`
- sources.csv 27A, why, old: `daughters and mothers may inherit` new: `women among the father's kin inherit as men do; a fuller right for mothers`.

### F4. A key says that the law was the same for all
It was not: the same section teaches that people who kept the old gods could not inherit, that Jews lived under limits, and that slavery was kept.
- items.csv s02-X26b, answer, old: `so his rule was tied to God, or the law was the same for all.`
  new: `so his rule was tied to God, or the old laws no longer disagreed. "The law was the same for everyone" is partly right: ask, "Who lost rights by it?"`
- The exits block of the plan repeats it: regenerate.

### F5. The Kushan wall card says that no page gives the people's words
Paper 4K prints the words of one, the monk Bala, on day 29. The next day the card says that there are none.
- Plan, day 30, wall cards, old: `No page we opened gives the words of the people they ruled."`
  new: `A Chinese history says that they killed kings in India. No page we opened tells what farmers thought."`

### F6. The Kongo card never says which practice is older, and its first tick asks for that
A4b asks "what the older practice was". Card 1 says "prior to the introduction of Islam". Card 2 says only that Kongo Christians gave the cross a place in rites for ancestors and for burial. A careful student cannot tell that those rites came first, and the key itself says that the card cannot prove what people did before the 1700s. The card also shows no Kongo choice. **The lead has the museum page: hold these words against it.** The Belgian museum's page above supports ancestors as part of the older religion. It does not speak of burial.
- Plan, Card 2, old: `Some people there were Christians.`
  new: `Kongo people live there today. Honoring ancestors was part of their religion before Christianity came. Later, some became Christians.`
- items.csv s02-A4b, answer, old: `Kongo: rites for ancestors and for burial.`
  new: `Kongo: honoring ancestors, or rites for ancestors and for burial.`
- Add a sources.csv row for the Belgian museum's page, reserved for day 29.

### F7. A2's key can refuse a true answer by a follower
N marks "All Jews" or "all Hindus" doing the same thing. A Muslim student who writes "All Muslims believe in one God, so ..." states the teaching that defines the faith. Our own History lines sheet says "Jews worship one God" and "Muslims worship one God", with no "many".
- items.csv s02-A2, answer, old: `"All Jews" or "all Hindus" do the same thing is N.`
  new: `"All Jews" or "all Hindus" do the same thing is N. A teaching that defines the faith is not N, even with "all" or with no "many": "Muslims believe in one God", "All Buddhists honor the Buddha".`

## Findings: SOFT, in order of weight

### S1. Samaritans: leaving them off days 26 to 28 is right, but some students then never meet them
The reserve is sound, because Card C needs new facts. But students of the Byzantine packet sit Paper 4K, so the ones who study Justinian most never learn his worst act. And Card C says "crushed", names no dead, and does not say that the people live today. 26A reports 100,000 dead or enslaved. The Jewish Encyclopedia says killed or sold into slavery.
- Plan, Card C, old: `His army had crushed a revolt by the Samaritans, a people with their own faith."`
  new: `In 529 the Samaritans, a people with their own faith, had revolted. His army killed or enslaved great numbers of them. Samaritans still live in the region today."`
- Teacher line to add, day 27: `"One harm is kept back for the check: what Justinian's army did to the Samaritans. Readers of the Byzantine packet get Card C on day 34, with their papers."`
- Notes, For unit 3: add Card C for those students to day 34's hand-backs. s02.md's account of Card C should follow the card.

### S2. Hagia Sophia: the fair line is one that may be cut
A Turkish or Muslim student will see their mosque drawn "with no towers of later times" and hear nothing of today. A Greek or Orthodox student may carry a loss.
- Plan, day 26: move the line on Hagia Sophia from "If there is room" to "Must stay", and add to it: `"It is dear to many Christians and to many Muslims, and people disagree about its use. We take no side."`
- Plan, Byzantine packet, page 3, old: `The dome fell in 558, and was built again.`
  new: `The dome fell in 558, and was built again. The building is a mosque today.`

### S3. The Buddha is folded
Day 16's page says: do not fold, cut or throw the drawing. Here the packet is folded, and the equal task folds the picture under.
- Plan, equal task, old: `The same page serves with the picture folded under, and the description in words beside it.`
  new: `The same page serves with a slip of paper clipped over the picture, and the description in words beside it.`
- Plan, for the maker: the packet's folds must miss the drawing on page 3.
- Teacher line, day 29: `"Do not write or draw on the statue. Write beside it."`

### S4. The survey boxes are not level on Jews, on slavery or on Christians
The Byzantine box says "Jews lived under limits". The Abbasid box says that Jews "could keep their faith". Both are true of both. Slavery is on neither box, so a Kushan reader first meets it on a wall card. No box says that Christians had themselves been persecuted, or that Constantine let them worship freely in 313 (19K).
- Byzantine box, old: `Jews lived under limits."` new: `Jews could keep their faith, but lived under limits. Slavery went on."`
- Byzantine box, old: `**Belief:** in 380 one form of Christianity became the state religion.`
  new: `**Belief:** in 313 Constantine let Christians, who had been persecuted, worship freely. In 380 one form of Christianity became the state religion.`
- Abbasid box, old: `paid a special tax, and lived under limits."` new: `paid a special tax, and lived under limits. Near Basra, enslaved Africans were forced to dig salty land."` The same words end a sentence in the packet: change only the box.

### S5. "Many translators were Christians" goes past its page (24D)
The page says that they were often native speakers of Greek and Syriac, and generally not Muslim.
- Abbasid box, old: `Many translators were Christians.` new: `Many translators were not Muslims. One, Hunayn, was a Christian.`
- items.csv s02-P26-4, sample, old: `translators, many of them Christian` new: `translators, many of them not Muslims`

### S6. Seventeen of 26 counts statues with writing, not all known givers (27I)
- Kushan packet, page 3, old: `At Mathura, by one count, 17 of 26 known givers were monks or nuns."`
  new: `At Mathura, by one count, monks or nuns gave 17 of 26 statues that have writing on them."`

### S7. Kanishka's own belief
The plan claims nothing from the coin, which is right. "Backed Buddhism" rests on 26B. 26C says that Buddhist books portray him as a patron, and does not say what he believed. One line makes this safe.
- Kushan packet, page 4, old: `A coin shows what a king chose to show."` new: `A coin shows what a king chose to show. We do not know what Kanishka himself believed."`
- items.csv s02-P26-5, sample, old: `Many people were already Buddhist, so Kanishka backed their faith.` new: `Many people were already Buddhist, so Kanishka may have backed their faith to please them.` 26D says that people in India already followed "the Buddhist Way". The sheet does not say so: add it if there is room, because it is good evidence for "belief first".

### S8. The gloss for caliph
Shia Muslims did not accept the Abbasid claim, and most rulers' claims were disputed.
- Old: `Caliph: a ruler who led the Muslim community.` new: `Caliph: the title of a ruler who claimed to lead the Muslim community.`

### S9. India is missing from Baghdad
A5c's key accepts "Indian writers", and no page tells students of them. 26G says that al-Khwarizmi wrote on the numerals of India.
- Abbasid packet, page 3, old: `Al-Khwarizmi, a Muslim, wrote algebra for trade, land, canals, lawsuits and inheritance.`
  new: `Al-Khwarizmi, a Muslim, wrote algebra for trade, land, canals, lawsuits and inheritance. He also wrote on the numerals of India.`

### S10. A scholar could lose as well as gain (27F)
- Abbasid packet, page 4, old: `Scholars of several faiths gained pay and fame.` new: `Scholars of several faiths gained pay and fame. Hunayn was also jailed for a time, and his books were taken.`

### S11. Khotan (28A)
The page puts the guest rooms in the monasteries, not with the families. The "tower" is a stupa. The queen and her ladies took part too.
- Khotan box, old: `Each family had a small tower before its door, and there were rooms for traveling monks.`
  new: `Each family had a small tower, a stupa, before its door. The monasteries had rooms for traveling monks.`
- Khotan box, old: `with flowers and incense.` new: `with flowers and incense. The queen and her ladies scattered flowers from above.`
- items.csv s02-P28-2, answer, old: `kept a small tower before each house, followed Buddhism, made rooms for traveling monks.` new: `kept a small tower before each house, or followed Buddhism. The monks kept rooms for travelers.`

### S12. A3 and A2: true answers to add
- items.csv s02-A3, answer, old: `the Qur'an speaks of Moses and of Jesus.` new: `the Qur'an speaks of Moses and of Jesus. Any other true link counts, such as Jerusalem, holy to all three.`
- items.csv s02-A3, answer, old: `or it does not turn on many gods.` new: `or it does not turn on many gods. "It honors ancestors and Heaven" is right too.`
- items.csv s02-A2, answer, old: `Islam: western Arabia, Mecca;` new: `Islam: western Arabia, Mecca or Medina;`
- items.csv s02-A2, answer, old: `"Many Muslims say that their faith goes back to Adam".` new: `"Many Muslims say that their faith goes back to Adam". The same holds for the place, such as Sinai for Judaism, and for a Confucian who says that Confucius passed on older ways.`

### S13. Paper 4K: "who paid" is a doubtful limit
The words call the statue Bala's gift, so a student may fairly say that they do tell who gave it.
- items.csv s02-A6kb, answer, old: `what people of the city thought, who paid, what the king knew,` new: `what people of the city thought, what the king knew,`
- items.csv s02-A6kb, sample, old: `They cannot tell who paid.` new: `They cannot tell what the king knew.`
- In the answer, add: `"Who paid" counts if the student says that a gift in Bala's name may have been paid for by others.`

### S14. The empire wall cards
Only the Byzantine card leaves out its best-known work.
- Old: `Lawyers put Roman law in order in Justinian's name.` new: `Architects built Hagia Sophia, and lawyers put Roman law in order in Justinian's name.`
- Only one of the six faith cards is written out. Write all six in the plan before the day is made, from the pages of days 17 to 19, each with one line on whose view it is.

### S15. The Mali card's list of what is left out
The page also tells of about a hundred enslaved women and girls who sang at the same feast. The lead should know that it was left out.
- Plan, old: `It leaves out the traveler's rude words and the poets' dress.` new: `It leaves out the traveler's rude words, the poets' dress, and the enslaved women who sang at the same feast.`

### S16. Smaller points
- **Exit 28:** the six translators have a faith, and the woman has none. items.csv s02-X28, stem, old: `and a woman copied the pages.` new: `and a woman, whose faith is not given, copied the pages.` Regenerate the block.
- **A6:** the address is dated 21 November 533, and its third sentence says that Africa is already won back. The sample's "he was sending an army" is a little late. items.csv s02-A6, sample, old: `and he was sending an army to win back Africa,` new: `and he had sent an army to win back Africa,`
- **Day 30, "Two teachings and a link":** "Rest every seventh day" and "All rowers sleep on the seventh day" read like the Sabbath made into a joke. Use `Rest after every long race` and `All rowers sleep after a race` in s02-P30-2 (stem and key), and change its row in the table of letters.
- **Case M and Card 2** both speak of burial. Teacher line, day 29: `"Two papers speak of graves. If a student has had a loss, let the student know before the day."`
- **Day 27, Sources:** the model's lines on Empress Wu and 845 rest on 23D. The list has 23F, which is on Korea and Japan. Replace 23F with 23D, and add 27 to 23D's days.

## The two facts that wanted a better page

- **Hagia Sophia, 1934 and 2020: found.** [UN News](https://news.un.org/en/story/2020/07/1068151) gives a museum in 1934 and a mosque again in July 2020. Use it for those two. It gives no date for 537 or 1453, so 27C stays for them.
- **Sarnath from Varanasi: found.** [The Uttar Pradesh government's page](https://nri.up.gov.in/en/article/sarnath) says about 13 km to the northeast, and that the Buddha gave his first sermon there. Search results for other pages say 7 to 10 km. So print no number: "found near Varanasi" holds. Sarnath itself is not on the Ganges, so on Paper 4K, old: `found near Varanasi on the Ganges.` new: `found near Varanasi, a city on the Ganges.`

## Lines beside pages: what held

- **Kushan:** the chiefs, Kabul, the son and the general (26D); capitals, faiths, texts, the peoples of Gandhara (26B); the title on the statue, the stupa, the 70,000, the gods on coins (26C); Mathura's folds (26E).
- **Byzantine:** 330, 380, temples, emperors and the church (19K); the dome's width, Latin, Italy, Persia (26F); architects, the earlier fire, inheritance, synagogues, persecuted Christians, taxes (26A); Tribonian (27B). 26F names neither the architects nor Tribonian: 26A and 27B do.
- **Abbasid:** the revolt, Baghdad, Persian ways, paper, the tax and limits (24D); the patron and the dedication (26G); Hunayn, Thabit, Masha'allah (27F, 27G, 27H); 833 and Ahmad ibn Hanbal (27D); Basra (27E); the Qur'an page, probably from Egypt (26H).
- **Papers:** the statue's label (29-A5); the Mali card, with the prayer, the judge, the preacher and the old custom (29-U1M); the address (29-U2); Bala and the two governors (29-UK). The page calls the statue a Bodhisattva: "stone statue" is true.
- "The Kushans left no history of their own that has lasted": 26C uses coins, stones and Chinese writers, and does not say this outright. Safer: `We have found no history written by the Kushans.`

## The points you asked me to weigh

- **Level?** In space and time, yes. In harm, no, until F1, F2 and S4. In praise, nearly: S14.
- **Subjects who paid or suffered?** Told well for the Byzantine and Abbasid empires. For the Kushan, "no page tells" is honest on taxes only.
- **Justinian?** Jews, people of the old gods and other Christians are told plainly and rightly. Samaritans: S1.
- **Abbasid scholars?** Strong: named, of four faiths, and not "saved for Europe". Those enslaved near Basra are told with care.
- **Gandharan art?** Told as the work of people there. Good.
- **Empires told as faiths?** No. The daily line is right, and no box slips.
- **Images?** S3. No picture of Muhammad, of Jesus or of the Qur'an's text: right.
- **U1:** Mali's poets are keepers and makers, and the outsider's words are marked as his. **The Kongo cross in rites for the dead can be printed in words.** A museum tells of it openly, no page I read asks for silence, and nobody is asked to draw a cross. The glosses for rite, recite and prior to are right.
- **A3's label and the "visitor":** each says that the words are wrong before they are read. Keep that order when it is read aloud.
- **A2 and A3 keys:** wide and kind. Refusals: F7. Additions: S12.
- **Sample answers and the written lines for unit 3:** none shames a student or a faith.
- **A student who shares a faith or a homeland:** the line "A follower may write more than our key holds" is the right one. Keep it in "must stay".
- **The equal task:** works, with S3.
- **Our own voice:** plain and fair.

## For the layer above

- s02.md, line 123 (Card C) says "crushed a revolt by the Samaritans". If S1 is taken, its words should follow.

## Could not settle

- Whether the museum page for the Kongo card says that the rites are older than Christianity. The lead has it (F6).
- Whether the cross had a meaning in Kongo before Christianity. Pages seen in search disagree or do not say. Print nothing on it.
- The Samaritans' own words on 529: their page names no emperor.
- Dates in 26D and Kanishka's years stay uncertain, as the plan says.

## Not opened, or refused

- No page refused me, and no file was saved.
- jewishencyclopedia.com/articles/9133 was my guess at an address, and is another article. I then used the address that a search gave.
- Metropolitan Museum pages were left alone, as told. A search listed its essay on Christianity in Kongo: I saw the search tool's summary and did not open the page.
- Not opened: 23D, 23H and 25C, used in the two worked models and read for earlier sections; the older entries of 26I other than Kushan.
- 26D, 27A, 28A and 29-U1M are long pages. I read the parts that the plan uses, and not the whole.
