STATUS: FAIL

# Sensitivity and source read: World History I, section 2.3's plan (days 23 to 25), 2026-12-24

One fresh reader (Opus), by docs/pipeline/briefs/sensitivity-read.md. This report is the only file written. No stamp was filed. This is an agent's read: no member of these communities has seen the words.

## Verdict

**Fail, on three hard faults. The design holds.** Case F joins two places, the model case for Buddhism leaves out a killing that its own page tells, and two keys do not say what to do with a true answer that a student from a pressed community may give. All three are mended in a few lines, with no change to a stem or a minute. The SOFT points are omissions and loose wording; S1 to S5 matter most.

"Plan" is docs/courses/world-history-i/u02-3.md. CSV files are in data/plans/world-history-i/. The exits block in the plan is made from items.csv and wrongs.csv: change the CSV, then run `plan.py tables`.

## What I studied

| Page | Whose | What it taught |
|---|---|---|
| [The Almohads](https://www.myjewishlearning.com/article/the-almohads/) (24H) | Jewish | Peace came first, then force. Tunisia and Spain are two events. Jewish teachers disagreed: Maimon urged people to keep what they could in secret, and Ibn 'Aknin honored those who died |
| [Roth, A History of the Marranos, pp. 12-13](https://voices.sefaria.org/sheets/493412) | Jewish historian, on a Jewish library's site | In 1391 mobs attacked Jews across Spain. Many were killed, and many were baptized to save their lives |
| [Isidorus Hispalensis](https://jewishencyclopedia.com/articles/8261-isidorus-hispalensis) | Jewish | Isidore opposed forced conversion, and also wrote a book against Judaism |
| [Islamic Networks Group](https://ing.org/resources/answers-to-frequently-asked-questions-about-islam-and-muslims/history-diversity-and-interfaith-relations/) (24C) | Muslim | Rule spread fast by conquest, the faith slowly. It owns that people of other faiths ranked lower by today's standards |
| [Darb Zubayda](https://muslimheritage.com/darb-zubayda/) (25A) | Muslim heritage group | Wells, ponds, Lady Zubayda's works, guards, scholars who met on hajj |
| [Orthodox Church in America](https://oca.org/orthodoxy/the-orthodox-faith/church-history/eleventh-century/the-great-schism) (24K); [the 1965 joint declaration](https://www.vatican.va/content/paul-vi/en/speeches/1965/documents/hf_p-vi_spe_19651207_common-declaration.html) (24J) | Orthodox; Catholic and Orthodox | 1054 is one stage. The OCA page also gives 1204 as a deep wound. The declaration does not end the split |
| Perera (23A) and Goonatilake (23B), at the addresses in sources.csv | Sri Lankan Buddhist writer and scholar | The chronicles' story; Mahinda before Sanghamitta; nuns as ordainers |
| [FEZANA](https://fezana.org/), the North American Zoroastrian federation, and zoroastrians.net | Zoroastrian | A living faith from Zarathushtra's teaching. "Zarathushti" is a name many use |
| [Parsis](https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/parsis) | Encyclopedia | Many small migrations from Iran after the conquest. In Gujarat, much later, the tax and low standing led some to convert |

- **What communities ask of outsiders:** do not call Islam a religion of the sword; do not treat Jews only as victims; do not speak of Zoroastrians as a people of the past; do not say that Korea or Japan "received" Buddhism. The plan does well on the first, second and fourth.
- **Stereotypes to avoid:** Buddhism as the peaceful one that never touched power; the tax as either kindness or terror; one Church as the one that left.
- **Where members disagree:** on 1054's causes; on whether hiding one's faith is right; among Parsis, on who may join.

## Findings: FIRM

### F1. Case F gives Spain's events to Tunisia (24H)
The page tells the order to convert or die in Tunisia, 1151. "Many Jews were fleeing", Maimon's letter and the family's flight are about Spain, from about 1160. The box puts "Many people fled" in Tunisia.
- Plan, Case F, old: `Many people fled. Rabbi Maimon's family left Spain, where Almohads ruled too. He wrote to Jews who were pressed, and urged them to keep as many of the commandments as they could. His son Maimonides became a great Jewish scholar.`
  new: `The Almohads ruled in Spain too. There, by 1160, Jews were pressed to convert, and many fled. Rabbi Maimon of Cordoba wrote to them, and urged them to keep as many of the commandments as they could. His family left. His son Maimonides became a great Jewish scholar.`
- Plan, teacher line, old: `"No page we opened gives the words of a Jew in Spain in 612, or of a Saxon. Say so."`
  new: `"No page we opened gives the words of a Jew in Spain in 612, of a Saxon, or of a Christian in Tunisia. Say so."`
- No other copy: the keys say "a ruler's order; force", which stays right.

### F2. The model, Silla in 529, leaves out a killing (23E)
The teacher models "choice, by the court", with monks as the means. The page says that the court took up Buddhism only after Ich'adon was killed for it, and that politics was probably the cause. It does not name monks as the means at Silla. The writer's own note in sources.csv, row 23E, has both facts. So Buddhism, used as the neutral case, escapes the question put to the other two.
- Plan, day 24 Teach, old: `"Silla, 529. Means: monks, and then a decision of the court. For the court it was a choice. For everyone else, the box does not say. I write: choice, by the court."`
  new: `"Silla, 529. Means: a decision of the court, probably for reasons of rule. Before it, a man named Ich'adon was killed for this faith. For the court it was a choice. For everyone else, the box does not say. I write: choice, by the court, and I add what I do not know."`
- Plan, Box 4, old: `Silla did not take up Buddhism until 529.`
  new: `Silla's court did not take up Buddhism until 529, after a follower, Ich'adon, was killed for the faith.`
- No page read gives a way to say Ich'adon. Add the name to the "none was found" list in section 9.

### F3. Two keys do not take a pressed community's true answer
A Zoroastrian, Coptic or Jewish student may write "force" for the faith in Case E or Egypt, because of the tax and the lower place. With that reason it is a fair reading. P24-4 lists only "choice or both", and X24 allows "force" for the land alone.
- items.csv s02-P24-4, answer, old: `For the faith, choice or both, with a reason such as the tax.`
  new: `For the faith, choice or both, with a reason such as the tax. Force counts too, if the student names the tax or the lower place as pressure, and does not say that all were made to convert.`
- items.csv s02-X24, answer, old: `Force is right for the taking of the land, if the student says that it was the land.`
  new: `Force is right for the taking of the land, if the student says that it was the land. Force for the faith counts too, if the student names the tax as pressure, and does not say that all were made to convert.`
- The exits block in the plan repeats X24: regenerate it. D and the very wrong example stay as they are.

## Findings: SOFT

### S1. Exit 24's two notes are not level
Christianity's note is a mission and good ties. Islam's is an army and a tax. Both are true, but a student who has only the notes will write "Christianity choice, Islam force", the plan's own very wrong answer. The Nubia page (24I) also tells of a ruler's hand.
- Plan, exit notes, old: `Some people kept older customs until the 600s.`
  new: `In the same century an emperor closed the old temples at Philae, where peoples to the south had worshiped. Some people kept older customs until the 600s.`
- items.csv s02-X24, answer, old: `Both is right if the student says that we do not hear from ordinary people.`
  new: `Both is right if the student names the closed temples, or says that we do not hear from ordinary people.`

### S2. Case E: the tax is true, but softened, and a Christian voice is unused (24B, 24C)
The box does not say that those who paid ranked lower. The Muslim group's own page does. Nor does it say that many found the new rule easier than the old, which 24B does. Both belong. 24B also prints a letter by Ishoyahb III, head of the Church of the East, 649 to 659.
- Plan, Case E, old: `People could keep their religion if they paid a special tax.`
  new: `Christians, Jews and Zoroastrians could keep their religion if they paid a special tax. They were protected, but ranked below Muslims. A Christian leader, Ishoyahb, wrote that the Arabs honored his churches and forced nobody to leave the faith, but that some people left it to save half of what they owned.`
- Teacher line to add: `"Ishoyahb blames his own people here. It is one leader's view, and not theirs."`

### S3. Case B leaves out the Saxon war and its dead
775 to 790 is the date of the law. The box never says that people died. Einhard, Charlemagne's own courtier, tells of 33 years of war, of ten thousand people moved with their families, and of peace on the terms that Saxons give up their old worship. Page: https://sourcebooks.web.fordham.edu/basis/einhard.asp, chapters 7 and 8. It calls Saxon worship devil worship: do not print that.
- Plan, Case B, old: `"Charlemagne, a Christian king, fought to rule the Saxons. His law said`
  new: `"Charlemagne, a Christian king, fought the Saxons for more than thirty years. Many people died, and he moved ten thousand Saxons from their homes. His law, from between 775 and 790, said`
- Plan, heading, old: `Saxony, in today's Germany, 775 to 790.` new: `Saxony, in today's Germany, 772 to 804.`
- Add a sources.csv row for Einhard. Leave out the killing at Verden in 782: the page I opened says that historians argue over it.

### S4. The story of the Jews of Spain stops too kindly
Case C ends with the return to Judaism, and "to about 1400" ends the unit just after the worst year. In 1391 mobs attacked Jews across Spain, and many were baptized to save their lives. A Jewish reader will miss it. A Muslim reader will miss that Spain's Muslims were later forced too. Section 8.1, day 111, teaches 1492 and after, so a teacher line is enough.
- Teacher line to add, day 24: `"Case C is not the end of the story. In 1391, crowds in Spain attacked Jews, and many were baptized to save their lives. In 1492 Spain ordered its Jews to convert or leave, and later forced its Muslims to convert. Unit 8 tells this."`
- Sources: Roth for 1391 (table above); section 8.1's own rows for the rest.
- Isidore spoke against force, and also wrote against Judaism. Teacher line to add: `"Isidore wanted Jews to become Christian, but not by force."` The box can stay.

### S5. Buddhism's ties to rulers
Box 5 shows two emperors, but the sheet never says why a ruler would pay. 23D says that Tang support usually came with control. It also calls 845 the most devastating persecution, and gives a long decline as many scholars' view. "Soon recovered" is true, and half of that sentence.
- Plan, Box 5, old: `Buddhism soon recovered."`
  new: `It was the most destructive attack on Buddhism in China. Buddhism recovered quickly, but many scholars see a long decline after it. Emperors who gave money often wanted control too."`
- items.csv s02-P23-6, answer, `it recovered soon after 845` can stay.
- Empress Wu Zetian was among its greatest patrons (23D). She would be a good addition, as a woman who ruled.

### S6. Case F has no line of peace, and Case C has two
Case C has a bishop who objects and a king who undoes the order. 24H says that Muslims and Jews had mostly lived in harmony before, and that the Almohads killed thousands of other Muslims.
- Plan, Case F, old: `"A ruler of the Almohads took this land.`
  new: `"Muslims and Jews had mostly lived in peace here. Then a ruler of the Almohads, a strict Muslim group, took this land.`

### S7. Six cases are not a count
Christianity has two cases of force, and Islam has one and a conquest. That is fair for these cases, but a class may keep score.
- Teacher line to add: `"Six cases are not a count of all history. Do not add up which faith has more."`

### S8. Zoroastrians are given only a past
- Plan, glosses, old: `Zoroastrian: a follower of a faith that began in Persia.`
  new: `Zoroastrian: a follower of a faith that began in ancient Persia, from the teaching of Zarathushtra. It is a living faith today, in Iran, India and other lands.`
- Teacher line to add: `"Some Zoroastrians left Iran after the conquest, and a community in India, the Parsis, comes from them."`

### S9. Box 1 leaves out the monk who came first (23A)
The worked arrow says "It began here", with Sanghamitta as carrier. In the chronicles Mahinda came first, and the king and his people then asked for her.
- Plan, Box 1, old: `In about 250 BCE the king took up Buddhism. A nun named Sanghamitta, Ashoka's daughter, sailed`
  new: `In about 250 BCE a monk, Mahinda, Ashoka's son, taught the king, who took up Buddhism. Queen Anula and other women wished to become nuns. So a nun named Sanghamitta, Ashoka's daughter, sailed`
- Plan, day 23 Teach, old: `"It began here. It went by sea,` new: `"This trip began here. It went by sea,`
- 23A tells all of this, with the queen by name (its section 10).

### S10. Box 3 joins two accounts, and hides whose temple Angkor was
23B, the scholar, gives 433 and the 300 nuns. The ship and the invitation are from the newspaper (23C), which gives 426. And 23J says that Angkor Wat was built for the Hindu god Vishnu: a Hindu reader will miss it.
- Plan, Box 3, old: `Earlier, in 433, nuns from Sri Lanka led by Devasara came to Nanjing by ship, by one scholar's account. They ordained more than 300 Chinese nuns. By the end of the 1100s the great temple of Angkor, in today's Cambodia, was a Buddhist center."`
  new: `Earlier, nuns from Sri Lanka led by Devasara came to Nanjing. A newspaper there tells of their ship, and that they were invited. By one scholar's account they ordained more than 300 Chinese nuns in 433. The great temple of Angkor, in today's Cambodia, was built for the Hindu god Vishnu. By the end of the 1100s it was a Buddhist center."`
- "There" means Sri Lanka: print `A Sri Lankan newspaper tells` if clearer.
- items.csv s02-P25-3, stem, `In 433 nuns from Sri Lanka reached Nanjing by ship` can stay.

### S11. Jaca's settlers were not mostly from France (25B)
The page names people from nearby towns, and Franks, whom it places in France, Germany, Belgium and the Netherlands.
- Plan, Side 2, old: `Settlers came, many of them traders and craftspeople from France.`
  new: `Settlers came from towns nearby, and many traders and craftspeople came from France and the lands near it.`
- Teacher line on Aragon's wars: the page names only the taking of Huesca, 1096. Old: `The kings of Aragon were also at war with Muslim rulers to their south.` new: `The page names one conquest by the kings of Aragon, the city of Huesca in 1096. Find a page before saying more of their wars.`

### S12. 1054: the two are still apart
- Plan, 1054 box, old: `and that these had been aimed at persons, and not at the churches."`
  new: `and that these had been aimed at persons, and not at the churches. They are still two churches today."`
- Teacher line to add: `"Each church tells this in its own way. Orthodox writers often give 1204, when western crusaders sacked Constantinople, as a deeper wound."` This names a Crusade, which section 11 says the plan does not do: the lead may refuse it.

### S13. Case D has no person
Kent has a queen, a king and a monk by name. Sumatra has groups only. My pages gave no name. The day writer should look for one, and otherwise say in the teacher line that no page gave one.

### S14. E25 and a student who is a refugee
The care line is good. Add: `"You may say 'travelers' for 'refugees' to a student. The case and the key stay the same."`

### S15. The family note
Section 11, old: `how three faiths spread, by choice and by force;`
new: `how three faiths spread, by choice and by force, with cases on day 24 of people who were made to convert or leave;`

### S16. Together, day 23
The class "finds Luoyang and Dunhuang" while Box 5 is read. Box 5 names neither, and Luoyang is in no box. Old: `Then the teacher reads Box 5 aloud and the class finds Luoyang and Dunhuang, three minutes.` New: `Then the teacher reads Box 5 aloud, and the class finds Dunhuang, from Box 2, and Luoyang, from the map's words, three minutes.`

## The six glosses and "Say it" lines

| Line | Page | Result |
|---|---|---|
| Zoroastrian | FEZANA home page; Parsis, on Encyclopedia.com | Keep, with S8's words |
| Patriarch | 24B, 24J, 24K | Too narrow as printed. Old: `Patriarch: a leader of an Orthodox church.` New: `Patriarch: the title of the head of some Christian churches, mostly in the east.` |
| Baptize | [US Catholic bishops](https://www.usccb.org/prayer-and-worship/sacraments-and-sacramentals/baptism) | Keep. It says that people join the Church by baptism, and speaks of the waters |
| Bodhi tree | 23A | Keep: the tree under which the Buddha was enlightened. "The kind of tree" is right |
| Sufi | 24C and 23J name Sufis, but not this meaning | **No page opened carries "closeness to God, often with a teacher".** pluralism.org refused. Use what 23J carries, or have the lead open that page. Fallback: `Sufi: a Muslim who follows Sufism, a tradition within Islam.` |
| Qur'an (koo-RAHN) | [Dictionary.com](https://www.dictionary.com/browse/quran) | Keep. It gives koo-rahn first. Add a source row |

## Lines beside pages: what held

- **Day 23:** Box 2 (23D, 23I); Sundo, Maranant'a, Wonhyo, King Seong, the Soga (23E, 23F); Zenshin-ni's dates (23G); Xuanzang and Taizong (23H). 23E says that Maranant'a "is reputed" to have come by sea: add "it is said" if there is room.
- **Day 24:** Kent (24A, 24E); the law in Saxony (24F, clause 8); Sisebut's order, Isidore, and the return (24G); Aceh, merchants, Sufis (23J, 24C); agreements, the tax, slow change (24B, 24D); the foot of Side 2 (24C); 1054 and 1965 (24J, 24K); Nubia (24I).
- **Day 25:** the Kufa road holds in all seven rows (25A). The Somport, the charter, monasteries, roads and bridges hold (25B, 25C), but for S11.

## The points you asked me to weigh

- **Level on day 24?** In shape, time and questions, yes. In the exit notes, no: S1. In warmth, nearly: S6, S13.
- **Conquest apart from conversion?** Yes, for both, on the sheet and in the keys.
- **Pressed people named, with their own words?** Jews, yes, through Maimon. Saxons, no, and it says so. Christians: Ishoyahb is on a page already cited (S2).
- **The tax?** Neither false nor cruel, but softened: S2.
- **1054?** Nobody's fault, and well done.
- **Buddhism?** Chosen, taught and changed, with nuns and women: strong. Held apart from power: F2, S5.
- **Ashoka's children?** Told as the chronicles'. Good.
- **A follower's true answer?** Refused only as in F3. Accept a student who tells 1054 as their own church does.
- **A family forced to convert or leave?** The care line is right, and nobody is asked. S14 and S15 help.
- **The equal task?** It works, since every box is history.
- **Our own voice?** Yes. No insulting word is used.

## For the layer above

- s02.md, line 94, says that E25's case is "printed on the student page". The plan says "It is printed on the ticket only". The plan's way is better, since it keeps the case unseen. The lead should change s02.md.

## Could not settle

- What happened to Spain's Jews in the councils after 633. No page opened tells it fully.
- A Zoroastrian's own words from the 600s, or a Saxon's.
- FEZANA's home page and zoroastrians.net are news pages. A fuller community page on the faith would be better.
- OpenStax pages (23J, 24B) carry a notice against use in training or loading into AI models without permission. The lead may wish to know.

## Pages refused or missing, no second try, not used

- **403, britannica.com:** Zoroastrianism; patriarch; Sufism; bo tree; baptism; Charlemagne. Browser check.
- **403, pluralism.org:** Zoroastrianism; Zoroastrians in India and Iran; Sufism: Seeking God; Baptism and Communion. Browser check.
- **403, chabad.org/112389,** on Hasdai Crescas and 1391. Browser check: it would add a Jewish voice from 1391.
- **404, my guesses at an address:** encyclopedia.com on Isidore; fezana.org/about-zoroastrianism; myjewishlearning.com on 1492; oca.org on baptism; Fordham on Crescas.
- **The writer's own refusals stand:** UNESCO 6577; the National Library of Israel's blog; sogdians.si.edu on Xuanzang.
