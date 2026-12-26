STATUS: FAIL

# Sensitivity read: World History I, section 2.2's plan (days 21 and 22), 2026-12-24

One fresh reader (Opus), by docs/pipeline/briefs/sensitivity-read.md. This report is the only file written. No stamp was filed. This is an agent's read: no member of these communities has seen the words.

## Verdict

**Fail, on eight faults of wording. The design holds.** The three African traditions get the same table, the same four questions and a warm voice, and followers are treated as authorities. But six boxes or lines say more than their pages, or leave out what the page says; one key refuses true Yoruba answers; and one drawing breaks the plan's own rule. All can be mended in a few lines, with no change to a stem, a minute or a goal.

"Plan" below is docs/courses/world-history-i/u02-2.md. CSV files are in data/plans/world-history-i/. After the fixes, run `plan.py tables`.

## What I studied

Pages were read through a fetch tool that answers questions about a page and quotes short parts. I did not see whole pages. Where a finding rests on a sentence, I asked for it a second time.

**The communities' own voices**
- Yoruba: Chief Awódélé Ifáyẹmí (21E, 21F, 21G). Orisa are "divine intermediaries"; "pantheon" and "gods" do not quite fit; "ancestor worship" is the wrong term; not all the dead become ancestors; women initiated in Ifa are Iyanifa; training belongs with elders.
- Yoruba: Wande Abimbola in Daily Trust (21A). Memory is a full way to keep knowledge, and Ifa is not folklore.
- Akan: theakan.com with Okomfo Ama Boakyewaa (21B); Kwame Gyekye (21H).
- Vodun: two voices in Reuters (21C), and [Africanews, 11 January 2026](https://www.africanews.com/2026/01/11/thousands-gather-to-mark-benins-vodun-days-showcasing-local-culture/), where the head of a Vodun religious school says that Vodun does good.
- Ethiopian Orthodox: the church's history page (22B); Getatchew Haile (22E); [a page on Mary from an Ethiopian Orthodox monastery](https://ninesaintsethiopianorthodoxmonastery.org/docs/doctrine/st-mary/), which honors her as the Mother of God, from the Gospel of Luke.
- West African Muslim: no page by a West African Muslim community was opened. Search results described Ousmane Kane's Beyond Timbuktu, on the depth of Muslim learning there; I read no page of it. **This is the thinnest part of my study.**

**Scholars**
- [Jacob Olupona, Harvard Gazette, 2015](https://news.harvard.edu/gazette/story/2015/10/the-spirituality-of-africa): African religions are plural; many professed Christians and Muslims also take part in older rites; the trade in enslaved people carried these religions, Haitian Vodou among them.
- Pemberton (21I), Gilbert (21D), Shack (22A), Chande (22C), Hill (22D), OpenStax 15.2 (22F).

**Common errors to avoid:** one "African religion"; dolls and spells; a rank of higher and lower faiths; belief kept in memory as weaker than writing; African Christianity and Islam as mixed or lesser. I found no style guide that settles the word choices.

## FIRM

### F1. The key refuses true Yoruba answers (E21, P22-1)
Row 21I's page says that Oduduwa is the first king and founder of the Yoruba people, and that some myths make him the creator god. A Yoruba student may truly write, "Oduduwa, our ancestor, made the earth." The key accepts Obatala only, and wrongs.csv prints "The Yoruba say that ancestors made the world" as a wrong answer. The same page calls the high god Olorun as well as Olodumare, and Gilbert's page gives Onyankopon as well as Nyame. P22-1 takes two Akan names and one Yoruba name.
- items.csv s02-X21, answer, old: `"Olodumare gave Obatala the work of making the earth", or "our traditions have much in common".`
  new: `"Olodumare gave Obatala the work of making the earth", "in some Yoruba accounts Oduduwa, the founder of our people, made the earth", or "our traditions have much in common".`
- same cell, old: `Yoruba followers name Olodumare, and Akan followers Onyame.`
  new: `Yoruba followers name Olodumare, also called Olorun, and Akan followers Onyame, also called Nyame or Onyankopon.`
- same row, steps, old: `the creator is not the ancestors`
  new: `the creator is named, or ancestors are given their own role; a Yoruba account of Oduduwa meets this too`
- wrongs.csv s02-X21, old: `The Yoruba say that ancestors made the world.`
  new: `Akan followers say that the ancestors are the creator.` (note unchanged)
- items.csv s02-P22-1, answer, old: `Olodumare, and the orisa or ancestors. Onyame or Nyame, and the abosom or ancestors.`
  new: `Olodumare or Olorun, and the orisa or ancestors. Onyame, Nyame or Onyankopon, and the abosom or ancestors.`
- Plan, day 21 teacher line, old: `"Some Yoruba accounts say that Olodumare gave Obatala the work of making the earth. That is a true answer."`
  new: `"Some Yoruba accounts say that Olodumare gave Obatala the work of making the earth. In others Oduduwa, the founder of the Yoruba people, made it. Both are true answers about what followers teach."`

### F2. "The Yoruba" are given one faith (plan, day 21 history lines)
"Scholars write that they honor a high god, Olodumare, and many orisa" is said of the whole people. Many Yoruba people are Christian or Muslim. The Akan lines say this of the Akan, and the Yoruba lines do not. A Yoruba Muslim or Christian child is told what their people believe, in the lesson that teaches "many", and not "all".
- old: `Scholars write that they honor a high god, Olodumare, and many orisa.`
  new: `Scholars write that followers of Yoruba religion honor a high god, Olodumare, and many orisa. Many Yoruba people are Christian or Muslim, and some of them keep older ways too.`
- The first new sentence needs no new source. For the second, add a row for the Olupona page. The writer should reopen it first: it speaks of many professed Christians and Muslims, and Olupona's own life is the Yoruba example. If the row cannot carry the words, print only the first sentence and find a page for the second.

### F3. Gyekye's words on African societies are given to the Akan (21H)
The maxim that Onyame created every human being good is Akan on the page. The lines on ancestors' care for the community, and on proverbs and folktales, speak of African societies in general. The box puts them under Akan, which quietly makes error E ourselves. Gyekye also died in April 2019, so "is a philosopher" is wrong.
- Plan, Side 2, box 2, old: `"Kwame Gyekye is a philosopher whose first language is Akan. An Akan saying is that God, called Onyame, created every human being good. The ancestors care about the good of the whole community. Proverbs and folktales teach young people how to live."`
  new: `"Kwame Gyekye was a philosopher from Ghana whose first language was Akan. Gyekye writes that in an Akan saying, God, called Onyame, created every human being good. Writing of many African societies, and not only the Akan, Gyekye says that ancestors care about the good of the community. Proverbs and folktales teach young people how to live."`
- Plan, section 1 table, old: `Ifa learned by heart; Akan proverbs and folktales`
  new: `Ifa learned by heart; an Akan proverb on ancestors; proverbs and folktales in many African societies`
  and in the same row, old: `the professor; Kwame Gyekye` new: `the professor; the Akan website (21B); Kwame Gyekye`
- Plan, section 1 table, ancestors row, old: `the chief; Okomfo Ama Boakyewaa; Kwame Gyekye`
  new: `the chief; Okomfo Ama Boakyewaa; Kwame Gyekye, on many African societies`
- Plan, section 2, old: `Day 21 says that Akan elders teach with proverbs and folktales. That is teaching inside an African tradition,`
  new: `Day 21 says that proverbs and folktales teach young people in many African societies. That is teaching inside African traditions,`
- Plan, section 5 table, old: `Kwame Gyekye, a philosopher whose first language is Akan (21H)`
  new: `Kwame Gyekye, a philosopher whose first language was Akan (21H)`
- sources.csv 21H, why, old: `a philosopher whose first language is Akan: God created every human being good; ancestors care for the community; proverbs and folktales teach`
  new: `a philosopher whose first language was Akan. Of the Akan: God created every human being good. Of African societies in general: ancestors care for the community; proverbs and folktales teach`
- The keys of P21-5 and X21 can stay: a student who takes these from the box is right.

### F4. The Ifa numbers go past the page (21A)
The box says, "Ifa has 256 books, and each has 800 stories. Priests keep them in memory." That is 204,800 stories in each priest's memory. The page says that a learner must know sixteen stories in each book by heart. An impossible claim makes a follower easy to doubt, on the day about trust.
- Plan, Side 1, box 2, old: `Ifa has 256 books, and each has 800 stories. Priests keep them in memory.`
  new: `The professor says that Ifa has 256 books, and each has 800 stories. A learner must know sixteen stories from each book by heart.`
- The page totals the sixteen as "five thousand". Do not print a total.

### F5. The pillar case gives one people's practice to another, and may tell Muslims where their mihrab came from (22C)
The page calls the ancestral pillar "the Voltaic tradition", and says that the Mande built the mosques. The box says only "people", then has the Mande "keep" the shape. P22-4's sample says, "They kept the tall shape because it was theirs." No page says so. "It became the mihrab" also reads as if the mihrab itself came from an ancestor pillar. Mosques in many lands have one; the local thing is the shape.
- Plan, Case A, old: `"In parts of West Africa, people honored their ancestors at a tall pillar of earth. When Mande builders took up Islam, they made mosques of earth. A historian, Labelle Prussin, says that they kept the tall shape and turned it toward Mecca. It became the mihrab, the niche that shows the way to pray, and also a tower. The page gives no date, and speaks of some mosques, not all."`
  new: `"In parts of West Africa, people honored their ancestors at a tall pillar of earth. The page links it to the Voltaic peoples. Mosques in many lands have a mihrab, a niche that shows the way to pray. When Mande Muslims built mosques of earth, says a historian, Labelle Prussin, the tall local shape was turned toward Mecca. In these mosques it was used for the mihrab, and also as a tower. The page gives no date. It does not say how the shape passed from one people to the other."`
- Plan gloss, add: `Voltaic peoples: peoples who live near the Volta rivers of West Africa.` (the writer checks this gloss against a page)
- items.csv s02-P22-4, answer, old: `Changed: Mande builders turned it toward Mecca, so it now showed the way to pray, and was a tower.`
  new: `Changed: Mande Muslim builders turned it toward Mecca, so it now showed the way to pray, and was a tower. A student may say that the mihrab itself comes from Islam: that is right, and the local part is the shape.`
- same cell, old: `who did the building;` new: `how the shape passed from one people to another; the names of the builders;`
- same row, samples, old: `They kept the tall shape because it was theirs, and turned it to Mecca so that it showed the way to pray.`
  new: `They kept the tall local shape, and turned it to Mecca so that it showed the way to pray.`
- s02.md, Day 22's evidence, old: `builders took the tall earth pillar that had honored ancestors,`
  new: `Mande builders took the tall earth pillar that had honored ancestors, which the page calls Voltaic,`

### F6. The temple at Yeha is shown as local practice, and its page says otherwise (22B)
This temple is the main "kept" case for older African practice in Ethiopia. The church's page calls Yeha a "Sabaean center", says that the temple was dedicated to Almouqah, and says that Sabaean migrants crossed the Red Sea and settled. The box says only "people of this region". A student would take it as proof of an Indigenous African holy place, which the source does not support.
- Plan, "The older practice", old: `A great temple stood at Yeha."`
  new: `A great temple stood at Yeha. The church's page links it to the Sabaeans, who had come from across the Red Sea and settled there."`
- Plan, "What this case cannot show", old: `One church cannot speak for every town."`
  new: `One church cannot speak for every town. Yeha's temple does not tell us what the Agaw did."`
- s02.md, Day 22's evidence, old: `says that the old temple at Yeha was made into a church,`
  new: `says that the old temple at Yeha, which it links to Sabaean settlers from across the Red Sea, was made into a church,`
- sources.csv 22B, note, old: `Shows a place and a royal sign, not worship.`
  new: `Shows a place and a royal sign, not worship. It calls Yeha a Sabaean center: say so.`
- Shack's lines on the Agaw, and on springs and groves, then carry the Indigenous part. They are rightly worded as "may have shaped".

### F7. Every ruler of Songhai is said to have kept local ways (22D)
The box says, "Rulers of Songhai, from the 1430s to 1591, did so too." On the page those are the dates of the empire, and "many rulers" combined local practices with Islam. The page also says that the state supported Islamic institutions, mosques and libraries, which the box leaves out. As it stands, a century and a half of Muslim rulers is made to look half Muslim.
- Plan, Case B, old: `Rulers of Songhai, from the 1430s to 1591, did so too.`
  new: `The Songhai empire lasted from the 1430s to 1591. Many of its rulers did so too, and the state supported mosques and libraries.`
- items.csv s02-P22-5, answer, old: `Rulers of Hausa cities and of Songhai took up Islam and kept some local ways.`
  new: `Rulers of the Hausa cities and of Songhai were Muslim, and many of them kept some local ways.`
- same row, samples, old: `The rulers became Muslim and kept some local ways.`
  new: `The rulers were Muslim, and many kept some local ways.`

### F8. The plan orders a drawing that its own rule forbids
Section 5 says, "No picture of an object of worship, a shrine". The same line orders a drawing of the earth pillar at which people honored their ancestors. Row 22C's page speaks of the local altar-shrine. No source opened says that such a picture is welcome.
- Plan, section 5, old: `one plain line drawing of ours on day 22: an earth pillar, and the same shape beside a wall that faces Mecca.`
  new: `one plain line drawing of ours on day 22: the outside wall of an earth mosque, with its tall tower on the side that faces Mecca. The ancestors' pillar is not drawn, and the teacher says why.`
- materials.csv, Kept and changed, note, old: `and our line drawing of an earth pillar and the same shape in a mosque wall`
  new: `and our line drawing of the outside wall of an earth mosque, with its tall tower. The ancestors' pillar is not drawn`
- hard-to-see.csv day 22, note, old: `Our drawing sets the earth pillar beside the same shape in a wall that faces Mecca.`
  new: `Our drawing shows the tall shape on a mosque wall that faces Mecca. The words, and not a picture, tell what it was before.`
- Plan, section 11, old: `the pillar drawing` new: `the drawing of the mosque wall`

## SOFT

**S1. Vodun: say what it is before what it is not.** The two quotes are fair as a stopgap, and "we do not guess" is honest. But both are cut down to denials (dolls, harm), and the best words on the page are left out. Those words, and one more voice, make it fair without any file.
- Plan, Vodun today, old: `In 2025 followers there spoke to reporters. Modeste Zinsou manages a temple, and said that Vodun is spirituality, and is not about dolls. Gbogossi Tolete, a priestess, said that it is sweet to anyone who practices it with faith, and is not for harming people. These are two short voices. They do not tell us what Vodun teaches about a creator or ancestors, so we do not guess.`
  new: `In 2025 two people spoke to reporters there. Modeste Zinsou manages a temple, and said that Vodun is spirituality, and is water, air, fire and earth. Gbogossi Tolete, a priestess, said that it is sweet to anyone who practices it with faith. In 2026 Dah Allotinou Hounon, who heads a Vodun religious school, said that it does good. These are three short voices. Vodun has teachings that they do not speak of here, so we do not guess.`
- Add a sources row for the Africanews page. Section 5's table and "What the Vodun words cover" then say three voices. Keep dolls and spells in the teacher's line only.

**S2. Vodun crossed the Atlantic too, and the forcing needs a doer.** Unit 3 teaches students to put people first and name the force.
- Plan, history lines, old: `"The trade in enslaved people carried many Yoruba people across the Atlantic. They had no choice.`
  new: `"Slave traders forced many Yoruba people across the Atlantic. The people taken had no choice.`
- After `in Cuba.` add: `Vodou in Haiti also grew among people taken in that trade.` (Olupona's page)

**S3. Name the Ethiopian church, and give its own reason for loving Mary.** The box gives only an outside scholar's idea, so an Orthodox child hears their devotion explained as older spirits.
- old: `The church there is one of the oldest in the world, and it is alive today.`
  new: `The Ethiopian Orthodox Tewahedo Church is one of the oldest in the world, and it is alive today.`
- old: `Many Ethiopian Christians also have a deep love of Mary, and many believe`
  new: `Many Ethiopian Christians also have a deep love of Mary. They honor her as the Mother of God, from the Gospel. Many believe`
- Add a sources row for the monastery's page, and a teacher line: `"The church also tells of an Ethiopian official baptized in the time of the apostles. Haile writes that Christians were there before the king. Both are good answers."`

**S4. West African Islam needs the same opening as Ethiopia.** Case B is mostly quarrel and cruelty, with one line on scholars.
- Case B, old first words: `"By the 1300s`
  new: `"Muslims have lived in West Africa for more than a thousand years, and Islam is a living faith there today. By the 1300s` (22D: presence from the eighth century; 22C: the ninth)
- old: `West African Muslims were teachers and scholars.`
  new: `West African Muslims were teachers and scholars, and Timbuktu drew scholars from many Muslim lands.` If Timbuktu is held for later days, leave this out.
- Unit 3 spells the ruler `Sunni Ali`. Use one spelling, and say that it is a title and not the Sunni branch of Islam.

**S5. Do not keep the dating question for a priest of Africa.** The bishops' page and the ferry captain are good models, and the lines on memory are strong. But the only scored case comes after an African lesson and says "a priest", which students will hear as an African priest.
- items.csv s02-X21b, stem, old: `A priest gives an interview this year about a practice of today.`
  new: `A leader of a faith, and it could be any faith, gives an interview this year about a practice of today.`
- answer and samples: change `The priest` to `The leader`, `the priest` to `the leader`, and `"Priests cannot be trusted"` to `"Leaders of a faith cannot be trusted"`. wrongs.csv s02-X21b: `Yes, the leader says that it has always been done.`
- Ferry captain, old: `she would like us to come aboard.` new: `she wants to tell people about her crossing.` The old words make the purpose a sale, and students carry that to the followers.

**S6. One Yoruba branch, one site.** The chief is a fit main voice: a holder of a title in Nigeria, plain about what is private. But both Yoruba voices are Ifa priests, and the box leaves out that the site gives an address in the United States. s02.md asks that each speaker be named with who they are.
- Side 1, box 1, old: `holds a title in Ilobu, Nigeria.`
  new: `holds a title in Ilobu, Nigeria. The chief's website gives an address in the United States.`
- Foot of Side 1, add: `Both speakers are priests of Ifa. Women trained in Ifa are called iyanifa. Priests and priestesses of an orisa may tell it differently.` (21E, 21G)

**S7. Akan and Guan.** The page speaks of "Akan and Guan peoples" together.
- Side 2, box 1, old: `shares the words of Okomfo Ama Boakyewaa.`
  new: `shares the words of Okomfo Ama Boakyewaa, who writes about Akan and Guan priests.`

**S8. Who becomes an ancestor.** The chief's page says those who lived with honor and had the proper rites, and not all the dead.
- Side 1, box 1, old: `Ancestors have died and are still family, and families honor them.`
  new: `Ancestors are people who lived with honor, have died, and are still family. Families honor them.`

**S9. "Followers do not call them lesser" speaks for every follower.** The replacement, orisa and abosom, is right.
- old: `Followers do not call them lesser.` new: `The followers' pages we read do not call them lesser.`

**S10. A student who condemns.** There is a line for a student whose faith was mocked, and none for the student who says that these faiths are evil. Expect it on day 21. Add to its teacher lines: `"If a student says that these faiths are evil, or that their own faith forbids them, do not argue and do not ask more. Say, 'People may believe differently. Here we describe what followers teach, with respect, as we did for the six faiths.' Remind the class that nobody is asked to agree. Offer the equal task quietly."`

**S11. No family note.** Section 2.1 sent one that names six faiths. Families who follow these religions, and families who fear them, should hear first. Section 11, "To make", add: `a short family note, sent on day 20: living traditions of the Yoruba, the Akan and Benin; we describe and do not rank, practice or ask about belief; how to ask for the equal task`.

**S12. Overstated in the teacher's voice.** Day 22 Teach, old: `Older peoples of that region do.` new: `For Ethiopia, we look to the older peoples of that region.`

**S13. Who took the captives.** Foot of Side 2, old: `When old Ghana was strong, thousands of captives a year were taken north across the Sahara. The page on the mosques does not name the builders, or say if enslaved people did the work.`
new: `When old Ghana was strong, raiders and armies took captives, and thousands of people a year were forced north across the Sahara to be sold. The page on the mosques says that the builders were Mande. It does not give their names, or say if enslaved people did the work.`

**S14. "African Traditional Religion."** Some followers and scholars use this one name. E21's key, after `"our traditions have much in common"`, add: `A student who uses the name African Traditional Religion is not E, if two peoples are told apart.`

## The points you asked me to weigh

- **Level with the six?** Yes in table, questions, voices and tense. Yoruba and Akan have two pages each, as the six had. The boxes run 42 to 79 words, a little shorter than last week's. Vodun is not level, and the page says so.
- **Africa by people, place and time?** Mostly. F2, F3, F5 and F6 are the four slips.
- **Words in our own voice:** no insulting word is used, and the line on what to say if one comes up is good.
- **Gyekye for the Akan creator:** fair, since the sheet says "a philosopher". Gilbert's page agrees on the creator.
- **Does the dating question lower followers?** Not in the teaching. In the exit, a little: S5.
- **"Never mixed or lesser":** said well to the teacher. F7, S3 and S4 bring the sheets up to it.
- **Private knowledge:** no rite, tool, offering or training is described. Hold to that.
- **E21's caption:** its three mistakes are plain errors and not insults, and it is framed before and after. A follower's child would not be shamed by the sheet. F1 is the harm to fix.
- **Other true answers:** Obatala, orisa who were once ancestors, a babalawo who heals, drums in scripture, and any other African community are all accepted.
- **The equal task:** works. History lines carry the exit, everyone has them, and nothing is announced. It needs F2, since those lines are what this student learns from.

## Could not settle

- Boxes were checked through a fetch tool. The day writer should reopen each page, above all 21H, 22B and 22C, before printing.
- Whether Professor Abimbola is living. The box says "is".
- How far Yeha's builders were settlers or local people. I give the church page's view only.
- No West African Muslim community's page was found for Case A or B. It would be the best single addition.
- days.csv, day 21's goal, says "lesser spirits". It is the plan's copy of the standard; check that no public page shows it to students.

## Pages refused, one try each, and not used

- 403: the-journal.com/?p=153261; courthousenews.com, on Vodun in Benin; malaymail.com, on the 2024 festival; open.maricopa.edu, on a Yoruba creation account.
- Bot wall: lagazettefrance.fr, on Daagbo Hounon.
- No answer: npr.org, 2004, on Vodun.
- A search for Vodun voices also listed the government file that waits for its owner, and the search tool's summary repeated a few lines of it. I did not open it, look for a copy or use those lines.
