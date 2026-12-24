STATUS: FAIL

# Sensitivity and source read: World History I, section 2.3's days (23 to 25), 2026-12-24

One fresh reader (Opus), by docs/pipeline/briefs/sensitivity-read.md. All 17 files of courses/world-history-i/u02-3/ were read. The three sheets, three exits, map keys, family note and student pages were printed and looked at. No stamp was filed. This is an agent's read: no member of these communities has seen the words.

## Verdict

**Fail, on one map label: on the day 23 exit, the word "Korea" is printed over the coast of China, and not on or beside Korea.** Moving that one label mends it. The words are level, warm and true to their pages, and the points of both plan reads are kept. The SOFT points are offered; S1 to S4 matter most.

## What I studied

Pages were opened today through a fetch tool that answers questions about a page and quotes short parts. I did not see whole pages.

| Page | Whose | What it taught |
|---|---|---|
| [The Almohads](https://www.myjewishlearning.com/article/the-almohads/) (24H) | Jewish | Harmony first; Tunisia and Spain apart; Maimon's advice. The Almohads also put thousands of other people to death after a revolt over their teaching |
| [Roth, on Sefaria](https://voices.sefaria.org/sheets/493412) (24N); [Isidorus](https://jewishencyclopedia.com/articles/8261-isidorus-hispalensis) (24Q); [Sisebut](https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/sisebutdeg) (24G) | Jewish | 1391; Isidore against force, and still seeking converts; the order, and the return |
| [ING, history](https://ing.org/resources/answers-to-frequently-asked-questions-about-islam-and-muslims/history-diversity-and-interfaith-relations/) (24C); [ING, core beliefs](https://ing.org/resources/answers-to-frequently-asked-questions-about-islam-and-muslims/core-beliefs-of-islam/) (19I) | Muslim | Force rare, and against the Qur'an; a lower place owned; the Hajj, "a once-in-a-lifetime obligation" for those who are able |
| [Darb Zubayda](https://muslimheritage.com/darb-zubayda/) (25A) | Muslim heritage group | Wells, stations, guards, students on the way to scholars |
| [Orthodox Church in America](https://oca.org/orthodoxy/the-orthodox-faith/church-history/eleventh-century/the-great-schism) (24K); [the 1965 declaration](https://www.vatican.va/content/paul-vi/en/speeches/1965/documents/hf_p-vi_spe_19651207_common-declaration.html) (24J) | Orthodox; Catholic and Orthodox | Strain "for many years"; censures aimed at persons "and not the Churches" |
| [Perera](https://accesstoinsight.org/lib/authors/perera/wheel100.html) (23A); [Goonatilake](https://www.congress-on-buddhist-women.org/96.0-&L=0.html) (23B) | Sri Lankan Buddhist writer and scholar | Mahinda, Queen Anula, Sanghamitta; nuns who ordain nuns |
| [FEZANA](https://fezana.org/); [Parsis](https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/parsis) (24O) | Zoroastrian; encyclopedia | A living community, which calls its people Zarathushtis |

- **What to avoid:** Islam as the religion of the sword; Jews only as victims; Zoroastrians as a people of the past; Buddhism as the faith that never touched power; Korea and Japan as places that "received". The pages avoid all five.
- **Where members disagree:** the causes of 1054; whether to hide one's faith under pressure.

## FIRM

### F1. "Korea" is printed on China's coast (exit-23.md, the map)
At student size the label covers the bay and the Liaodong peninsula, west of Korea. The Korean peninsula stands bare to its right. A student is scored on an arrow that ends at Korea, and a Korean student sees the name on another land.
- exit-23.md, old: `<text x="509.6" y="74.7" text-anchor="end" font-weight="bold">Korea</text>`
- new: `<text x="549" y="58" text-anchor="start" font-weight="bold">Korea</text>`
- I printed this on a scratch copy. The word then stands in the open sea just east of the peninsula, touches no coast, and the ticket stays at two sides. No other file holds this map. If the map is drawn again by script, change the script too.

## SOFT

### S1. The arrow on day 25's map is not a teaching (two-pilgrim-roads.md, Side 1)
Every other arrow in this section shows a teaching. This one shows the way that pilgrims walked, and nothing says so. Read by the section's own rule, it says that Islam went from Kufa to Mecca, which is backward.
- old: `One arrow, L, runs by land from Kufa to Mecca.`
- new: `One arrow, L, runs by land from Kufa to Mecca. It shows the way that pilgrims went, and not where a teaching began.`
- Plan, field 6, "Marks on every map of this section", add at the end: `The one arrow of Map D1 shows the way that pilgrims went, and the sheet says so.`

### S2. The day 23 map: Japan's name is in the sea beside Korea, and Korea has no name
"Japan (today)" stands in the water between the two lands. India, Sri Lanka, Indonesia and Japan have signposts of today, and Korea has none, though the student page asks for an arrow "To Korea or Japan".
- how-buddhism-traveled.md, old: `<text x="671.4" y="58.8" text-anchor="end" font-size="11.9" fill="#56616d">Japan (today)</text>`
- new: `<text x="671.4" y="144.7" text-anchor="end" font-size="11.9" fill="#56616d">Japan (today)</text><text x="577" y="64" text-anchor="start" font-size="11.9" fill="#56616d">Korea (today)</text>`
- map-keys.md has the same old line. Use the same new line there, with y="162" for Japan, because "S, 538 or 552" stands at 144.7. I printed the sheet's version and it is clear. I did not print the key's.

### S3. A true arrow on exit 24 could be marked wrong (s02-X24)
The stem says "from the eastern Mediterranean", and the key says "start and direction right". The Nubia note says that the priest came from Constantinople. Alexandria is where many Coptic and Ethiopian Christians would start. The key names neither as a start.
- old: `Christianity: an arrow from the eastern Mediterranean to Egypt, Nubia or Aksum.`
- new: `Christianity: an arrow from the eastern Mediterranean to Egypt, Nubia or Aksum. Constantinople or Alexandria is a right start too.`
- Copies: items.csv s02-X24, answer; key.md; the plan's exits block (`plan.py tables`).

### S4. The pilgrimage has its own name (two-pilgrim-roads.md, Side 1; plan, day 25)
A Muslim student will look for the word. Row 19I gives it. Unit 3 uses it on two-historians.md. "Go" also reads as if every Muslim who is able has gone.
- old: `Muslims who are able go to Mecca once in their lives.`
- new: `Muslims who are able have a duty to go to Mecca once in their lives. This journey is called the hajj.`

### S5. The sheet's Islam half runs into the last lines (two-faiths-one-question.md, Side 2)
The paragraph on both faiths stands under the heading "Islam", and looks like part of Case F.
- old: `<p>Followers speak too. The same`
- new: `<p style="margin-top:.7em"><b>Followers speak too.</b> The same`
- The words do not change. Side 2 has room.

### S6. The day 24 credit leaves out the Jewish pages (d024.md)
Cases C and F rest on Jewish works, and the credit names only a Muslim group and church leaders.
- old: `Ours, from pages by historians, a Muslim group and two church leaders. Maps after Natural Earth.`
- new: `Ours, from pages by historians, and from Muslim, Jewish and church pages. Maps after Natural Earth.`
- It is one word longer, on a page of 798 by the writer's count.

### S7. No Zoroastrian speaks, and no page says so (key.md, day 24, More for the teacher)
The line on missing voices names a Jew in Spain, a Saxon and a Christian in Tunisia. Case E's largest group is not named. d024.md is full, so use the key.
- old: `- Some Zoroastrians left Iran after the conquest, and a community in India, the Parsis, comes from them.`
- new: `- Some Zoroastrians left Iran after the conquest, and a community in India, the Parsis, comes from them. No page we opened gives a Zoroastrian's own words from the 600s. Say so.`
- Plan, day 24, "If there is room": the same.

### S8. The Almohads harmed Muslims too (key.md, day 24, More for the teacher; plan, the same list)
24H says that thousands were put to death, "even followers" of the ruler, after a revolt over teaching. It helps a Muslim student, and a class that keeps score.
- Add: `- The Almohads also put to death thousands of people who rose against their rule, their own followers among them.`

### S9. An army written as a carrier (s02-P25-1)
From memory, some students will write "armies" beside Islam's arrow. The key has no word for it.
- old: `Any true part of a route counts.`
- new: `Any true part of a route counts. For an army written as a carrier, of any faith, ask who taught.`
- Copies: items.csv s02-P25-1, answer; key.md.

### S10. "Closed" and "destroyed" (s02-P23-6)
Box 5 says "ordered nearly all monasteries destroyed". The key says "close" and "closed monasteries". A student who copies the box is right.
- old: `Wuzong ordered nearly all the monasteries to close in 845`
- new: `Wuzong ordered nearly all the monasteries destroyed in 845 (closed is right too)`
- Copies: items.csv s02-P23-6, answer; key.md.

### S11. The family note names no one who was pressed (family.md)
A Jewish or Christian family would want to know before day 24.
- old: `Some cases on day 24 tell plainly of people who were made to convert or leave, and of people who were killed.`
- new: `Some cases on day 24 tell plainly of people, among them Jews, Christians and Saxons who kept an older faith, who were made to convert or leave, and of people who were killed.`

## 1. Is each box word for word what the read plan says?

**Yes.** I compared every sentence by script. All five boxes, the six cases, the box on 1054, both feet, the exit's two notes, the two roads, the glosses, the Say it lines and the Second try cases match the plan. So do all the "Must stay" lines. The differences:

| Page | Difference | Judged |
|---|---|---|
| Three sheets, exits | The maps told in words, written out in full; "You may write each arrow as a line" | Right, but for S1 |
| exit-25.md | A gloss: "Refugee: a person who has to leave home to be safe" | Kind and true. Keep |
| d023.md, Teach | "so I name the chronicles beside my arrow", for the plan's "so I write 'the chronicles say'" | Same meaning |
| d025.md, Teach | "I look at distance last" is said at the row on distance, and not at the last row; one line more: "People move a belief, and then the belief moves people" | Better than the plan: the distance row is not the last. The added line is in the plan's field 2 |
| opener.md, key.md | Lines moved there from "If there is room" | As the plan allows |

## 2. The pages behind the lines

| Row | Result |
|---|---|
| 23F | Holds. 538 or 552; the Soga for, two families against; Shinto beside it. It names the Jin for 372, and 23E the Former Qin, so "a king in northern China" is right |
| 23G | Holds: 588, 590, and twelve people guided after. It does not say how she traveled. The change from "sailed" to "went" is right |
| 23H, 23I | Hold: 645 and a "lavishly funded" project; "several Buddhist monastic communities" |
| 24A, 24E | Hold. Bertha was already Christian; the king kept his faith at first and let them preach; people were baptized, then the king, then more |
| 24F | Holds: clause 8, 775 to 790 |
| 24G | Holds: soon after he took the throne in 612; Isidore condemned it; the return under Suinthila |
| 24J | Holds: persons, and not the churches; regret on both sides |
| 23A to 23E, 23J | Hold: Mahinda, Anula and Sanghamitta; 433; the ship and the invitation; Wu Zetian, control, 845 and the decline; Silla in 529 after Ich'adon's death, politics "probably"; Srivijaya, Angkor, Aceh |
| 24B, 24C, 24D | Hold: agreements, the tax, the lower place, Ishoyahb, slow change, the rule on marriage |
| 24H, 24I, 24K, 24M to 24R | Hold. 24M gives 33 and 32 years, so "more than thirty" is right |
| 25A, 25B, 25C, 25H | Hold. The hospital now has its own row. 25A and 25C were not read to their ends |

Rows 24L and 26B were not opened by me.

## 3. The maps

- **Arrows.** On days 23 and 24 each arrow is a teaching, and the key says so in plain words, with "there is none here" for armies. Day 25's arrow needs S1.
- **Hatching.** One land for each faith, Saxony and Persian lands, "taken by war". That is level. Tunisia is not hatched, though Case F says that a ruler took it. Leave it so: the plan has it that way.
- **Borders and names.** No borders. Names of today are gray and marked, but for S2. No label names a disputed sea. The dots for the three Korean kingdoms are kingdoms' towns, and the sheet says so.
- **Nobody is pictured,** and nothing sacred is drawn.

## 4. Do Christianity and Islam stand level as a student sees them?

**Yes.** Both headings are the same size on one side. Each has three cases of the same shape: one led by teachers, one with a war, one where Jews were pressed.
- **Space:** 182 words for Christianity and 225 for Islam, headings counted. The extra words are the agreements, a Christian who says that nobody was forced, the years of peace, and Maimon's advice. They do not add harm.
- **Order:** Christianity comes first on day 24, and Islam on day 25. Half the class starts at Case D.
- **Words:** "Christian king" and "Arab Muslim armies" are both plain. "Strict" for the Almohads is milder than the page's "fanatical".
- **The exit's two notes** are 55 and 58 words, in boxes of the same size. Each has pressure, a choice, and something that lasted. The answer side gives each faith the same lines and the same words.
- **Is Buddhism asked the same question?** Yes, aloud on day 24, with Silla: by what means, by force or choice, who was killed, and what the box does not say. Box 5 shows rulers who wanted control.

## 5. The dead, the pressed and the taxed

- Saxons: the war, the deaths, the ten thousand moved, and the law of death. The sheet says that no words of theirs were found.
- Jews: named as Jews in both cases, with Maimon's advice, a family that left, and a scholar who came after. The teacher reads his advice aloud. 1391 and 1492 are on d024.md.
- Christians in Persian lands: Ishoyahb speaks. The key says that he blames his own people.
- Ich'adon, the nuns and monks of 845, and Zenshin-ni are people who chose.
- Zoroastrians: "It is a living faith today, in Iran, India and other lands." S7 fills the one gap.
- **1054:** nobody's fault, on the sheet, in the key and in the teacher line. "The two are still apart today" is kept.
- **The lines that must stay** are all there: harm, "Six cases are not a count of all history", 1391 and 1492, the sword, refugees, and nobody asked about faith.

## 6. Is a true answer from any of these communities marked wrong?

I worked each key, step, sample and wrong answer. **None is refused outright. S3, S9 and S10 close three gaps.**
- Coptic, Jewish or Zoroastrian: "force" for Egypt or Case E, with the tax, the marriage rule or the lower place, is taken.
- Muslim: "choice" for the faith, with "force" for the land, is taken. "No compulsion", with no case, gets a question.
- Christian: "It began with Jesus and his first followers" is taken, and so is a church's own telling of 1054.
- Buddhist: land, sea, Sri Lanka or Southeast Asia are all taken. A sacred telling of Mahinda's coming has a respectful line.
- The very wrong samples have "everyone changed", or no case. That is right for any faith.
- The sample answer for X24 now gives "both" to both faiths.

## 7. A refugee student on day 25

The care is good. The ticket says that the case is invented. The teacher may say "travelers", may let a student do it later or tell it alone, and links it to nobody. A lived answer, such as "people hide you" or "children can rest", fits "any sensible help" in the key. The gloss gives no reason to feel shame.

## 8. The equal task, the family note, and the sheets at home

- **The equal task** works. The boxes are history in our words, and no one prays, plays a part or draws a sacred thing.
- **The family note** warns of day 24, names all three faiths, and asks for no reason. S11 makes it plainer.
- **At home,** a Muslim child carries a sheet with a hard case, a peaceful one, and the Qur'an's line. A Christian child carries two hard cases, and a bishop who spoke against force. A Jewish child carries two hard cases, and a faith kept. A Buddhist child carries five boxes with nuns, a girl and an empress. A Zoroastrian child finds the faith named as living, in the smallest type on the sheet. None carries a page that shames them.

## For the layer above

Nothing but the one line on Map D1 in S1.

## Could not settle

- The words of a Saxon, a Zoroastrian of the 600s, or a Christian of Tunisia.
- A person's name for Case D. The teacher line says so.
- Large print: I looked at day 24's student page only. It splits some writing lines onto a new side, which is dull but does no harm.

## Pages refused

None today, and no file was saved.
