STATUS: FAIL

# Sensitivity read: World History I, section 2.1's plan (days 16 to 20), 2026-12-24

One fresh reader (Opus), by docs/pipeline/briefs/sensitivity-read.md. Timing and course craft were left to the other reader. Only this report was written. No stamp was filed.

## Verdict

**Fail, on seven points. Each is a change of a few words.** The section is respectful overall: present tense, two named pages for each faith, no image of Muhammad, no student asked about a faith, no winner among the three faiths that honor Abraham. The faults are two exit keys that mark a believer's true answer wrong, three box lines that do not match their page or the people they name, one model answer that repeats the use of dharma the same sheet warns about, and no direction for a student who speaks of caste from their own life.

"Plan" below is docs/courses/world-history-i/u02-1.md. After a change in items.csv or wrongs.csv, the generated exits in the plan need `plan.py tables`.

## FIRM

### F1. E16 marks a Muslim student's own belief wrong (items.csv s02-X16; plan E16; s02.md line 85)

The visitor's caption "puts Islam before Christianity", and the key marks that order C. Many Muslims do hold that their faith is older than Muhammad's time. The plan's own source 16I (OpenStax 11.1) says that Muslims do not see it as a new faith of the seventh century, and it counts Adam, Noah, Abraham and Jesus among its prophets. The unit plan has the clause that accepts a follower's view. In items.csv the clause sits only on X16b, the Hindu half.

- Stem. Old: `On a fresh timeline inset, fix the order and mark where each began.`
  New: `Use the dates that historians can trace. On a fresh timeline inset, fix the order and mark where each began.`
- Answer. Old: `Reversed eras are C.`
  New: `Reversed eras are C. "Many Muslims believe that their faith goes back to Abraham, or to Adam" is a true account of a belief, and is not C. If the inset has no historians' dates beside it, ask for them, with no letter.`
- s02.md line 85: make the same change to the stem.

### F2. The Trinity is given to all Christians, and some Christian answers are marked wrong (plan, day 19, Side 1 box 2; items.csv s02-X19, s02-P19-4; s02.md E19)

The teacher line says "Say 'most Christians' for the Trinity, and not 'all'". The student box says "Christians call this the Trinity". Some Christians do not teach it. Latter-day Saints teach that Father, Son and Holy Ghost are three separate beings, one in purpose (https://www.churchofjesuschrist.org/study/manual/gospel-topics/godhead?lang=eng ; read in search results, not opened). The key's look-for is "one God, the Trinity", so a student who writes "Christians believe in one God" can lose the point. The wrong answer "three gods who work together" is also close to a line a Latter-day Saint student could write in good faith.

- Box. Old: `Christians call this the Trinity: one God, and not three.`
  New: `Most Christians call this the Trinity: one God, and not three.`
- X19 answer. Old: `Three unrelated gods is V.`
  New: `"One God", with no word on the Trinity, is enough. Some Christians, such as Latter-day Saints, teach that the three are separate and one in purpose. Accept that if the student says whose view it is. Three unrelated gods is V.`
- X19 steps. Old: `Christians: one God, the Trinity` New: `Christians: one God`
- wrongs.csv s02-X19. Old: `Christians have three gods who work together.` New: `Christians have three gods, and each has a different religion.`
- s02.md E19: add the same acceptance.

### F3. "Many Dalits and other Hindus" says that Dalits are Hindus (plan, foot of Side 1, day 17; s02.md line 161)

Many Dalits are Buddhist or Christian, and some reject the name Hindu. Source 17D says that Dalits turned to Buddhism, Christianity and Islam because of how they were treated. Source 17B reports Ambedkar's argument that Dalits were not Hindus. A Dalit student who is Buddhist or Christian would be misnamed by our sheet.

- Old: `Many Dalits and other Hindus have fought it.`
  New: `Many Dalits have fought it, and so have many Hindus.`

### F4. The Shin Buddhist box says what its page does not (plan, day 17, Side 2 box 2)

The word "gift" is on the page once, and it is life that is called a rare gift. The page says that enlightenment is not something to achieve or attain, and its theme is to receive and not to attain.

- Old: `Awakening comes to them as a gift, and is not earned.`
  New: `The page says that awakening is not a prize to win. People open their hearts and receive the teaching.`

### F5. The dharma line changes its page, and one model answer brings back the harm (plan, day 17, Side 1 box 2; items.csv s02-X17b)

The page of Hindus for Human Rights describes dharma as moral duties that depend on a person's position in society and stage of life. Our box says "how a person should live and treat others". I did not find that on the page. Leaving out the part about position hides the link to the caste lines below it. Meanwhile the model answer praises "doing what is right in your place in life". That is not on the sheet, and it is close to the use of dharma that source 17B says was used to keep caste in order.

- Box. Old: `Its page says that dharma is right duty: how a person should live and treat others.`
  New: `Its page says that dharma means moral duties. They can differ with a person's role in society and stage of life. The page also teaches not to harm living things.`
- X17b sample. Old: `Many Hindus believe in dharma, which means doing what is right in your place in life.`
  New: `Many Hindus believe in dharma, which means living by your moral duties.`

### F6. No direction for a student who speaks of caste from their own life (plan, section 6 and day 17)

The only rule that applies is "If someone offers, thank them and go on". For a student who says "this happened to my family", or who is being treated badly over caste now, that is a brush-off. Day 18 has a line for harm at home, and day 17 has none.

- Add to day 17's teacher lines: `If a student speaks of caste from their own life, stop and listen. Say, "Thank you for telling us. That treatment is wrong." Do not ask for more in front of the class, do not ask what caste anyone is, and let nobody argue with the student. Talk with the student in private the same day. If a student is being treated badly over caste now, follow your school's bullying and reporting rules. If a Hindu student feels blamed, say, "No one here is to blame, and many Hindus work to end caste."`

### F7. Line 6 of day 20 credits both Hindu pages with what one page says, and leaves out Hindus who honor many gods (plan, day 20; items.csv s02-X20, s02-P20-5)

"Hindu pages speak of one Divine in many forms" fits the Hindu American Foundation only. The reading tool found nothing about one God or many on the page of Hindus for Human Rights. Source 20B says that neither label fits well, that there are many deities, and that some Hindus insist on being called monotheists. A Hindu student who writes "my tradition honors many gods and goddesses" is telling the truth, and nothing in the key protects that answer from letter I.

- Line 6. Old: `Hindu pages speak of one Divine in many forms. Some Hindus call themselves monotheists. Others use neither word.`
  New: `One of our Hindu pages speaks of one Divine in many forms. Hindus honor many gods and goddesses, and many see them as forms of one. Some Hindus call themselves monotheists. Others use neither word.`
- X20 answer. Old: `Several gods for every other tradition is I.`
  New: `Several gods for every other tradition is I. "Some Hindus honor many gods" is true, and is not I.`
- P20-5 answer. Old: `Any tradition that is not one God given as many gods is I.`
  New: `"Every tradition without one God has many gods" is I. "Some Hindus honor many gods" is not.`

## SOFT

The first five matter most.

| # | Where | What, and the words |
|---|---|---|
| S1 | plan, day 19, Side 2 box 1; source 19D | Islam is the only faith whose first page has no named speaker, though the first question on the sheet is "Who is speaking?" **A better page is open:** ING, https://ing.org/resources/answers-to-frequently-asked-questions-about-islam-and-muslims/core-beliefs-of-islam/ . It opened. It covers one God, prophets, the Qur'an, the Five Pillars, and pilgrimage for those with the health and money for it. It says when a view is that of most Sunni Muslims. Old: the whole box. New: `ING is a group in the United States that teaches about Muslims. Its page says that God is one, the same God whom Abraham, Moses and Jesus worshiped. Muslims believe that the Qur'an is the word of God. The page names five duties: to declare the faith, pray each day, give to people in need, fast in Ramadan, and make the pilgrimage to Mecca once, if a person is able.` Then change "Who" in P19-5, the voice table and the source row. ING's opening page calls it Intercultural Networks Group, and search results say Islamic Networks Group: copy the name from the page. |
| S2 | same box, if 19D stays | Old: `Make the pilgrimage to Mecca once in a lifetime.` New: `Make the pilgrimage to Mecca once in a lifetime. Other Muslim pages add: if a person is able.` The Shia page (19A) says so. |
| S3 | plan, day 18, Side 2 box 2 | Bin Song's article names three roots that are honored: Heaven (Tian), teachers and ancestors. We print two and leave out the first, so the tradition looks like family rules only. Old: `Ceremonies give thanks to ancestors and teachers.` New: `Ceremonies give thanks to Heaven, the source of all things, and to teachers and ancestors. For Bin Song, Heaven is not a god.` |
| S4 | plan, day 20, line 2; items.csv s02-X20, s02-P20-4 | The closest shared history is missing: the Jewish scriptures are also the Old Testament of the Christian Bible (source 16D). `each has its own scripture` reads as if nothing is shared. Add to line 2: `Christians also keep the Jewish scriptures, as the first part of their Bible.` Add to both answers: `"Christians keep the Jewish scriptures too, and add more" is right.` |
| S5 | plan, equal task; section 11 | Students who use it on days 17 to 19 are promised "history lines about that tradition". No material row and no "to make" line has them. Add to section 11: `history lines on each of the six traditions, two or three lines each, for days 17 to 19`. Print them on the back of a sheet that everyone gets, so that no student is seen with a different paper. |
| S6 | plan, day 17 teacher lines | Caste is not found only among Hindus. Source 17D says that untouchability is practiced across all faiths in India. Add: `Caste treatment is also found among people of other faiths in South Asia.` |
| S7 | plan, day 16 table; s02-P16-6 | Judaism's older view is in the key, and Islam's is not. Add to the P16-6 answer: `Many Muslims say that their faith goes back to Abraham and to earlier prophets.` |
| S8 | plan, section 3; E20 | E16 to E19 say that a visitor wrote the line. E20 has no owner. Old: `Evaluate: "Because` New: `A visitor wrote this. Which parts are right, and which are wrong? "Because`. Then the spoken frame for day 20 should be `A visitor wrote this. Your job is to judge it.` |
| S9 | items.csv s02-X17, s02-X18, s02-X19 | A student who is read to, or who comes late, may miss the spoken frame. Put it on paper too. Old: `Correct both.` New: `Both are wrong. Correct them.` |
| S10 | items.csv s02-P18-5 | Some people do pray at temples of Confucius. Add: `"Some people honor Confucius in temples" is true, and is not N.` |
| S11 | plan, day 18, Side 1 box 1 | This box is 42 words, and the Confucian boxes are 63 and 72. It is the coolest of the twelve. Add, from its own page: `Love of God moves people to keep them.` |
| S12 | plan, day 19, Side 1 box 1 | This is the shortest box, 40 words. Add, from its own page: `The first act of faith is to see Jesus as the Christ.` |
| S13 | plan, day 18, Side 2 box 2 | The line on harm is Bin Song's own view for today, and not an old teaching. Old: `Harm to a child must be reported and stopped.` New: `Bin Song adds that harm to a child must be reported and stopped.` |
| S14 | plan, day 19 teacher lines | "One that is not there" will most often be jihad, which the Shia page lists. "Do not guess" leaves the teacher alone with it. Add: `One of the ten is jihad. The page describes it as struggle for God's cause, often understood as war. Muslims explain it in more than one way. Say so, and find a Muslim page before saying more.` |
| S15 | plan, day 16 Teach | The two drawings ask what rulers and belief gain. A believer could hear that faith is only a tool. Add: `We ask what rulers did with belief. We do not ask if a belief is true or sincere.` |
| S16 | plan, day 16 labels | Add for the teacher: `Keep the drawing of the Buddha off the floor, and do not fold, cut or throw it.` |
| S17 | items.csv s02-P19-6 | `cares for all` is on neither Muslim page. Old: `Muslims believe that God is just and cares for all, so they give to people in need.` New: `many Muslims believe that God asks people to give, so they share their wealth with people in need.` |

## The nine questions, answered

1. **Fair boxes.** Mostly yes, and each faith has two branches or groups. The two boxes together run from 97 words (Christianity) to 135 (Confucianism). The gap is small, and S11 and S12 narrow it. Warmth is lowest for Judaism's first box and Islam's first. No faith is explained through another. "The Messiah promised to Israel" is told as the Orthodox page's words. Faults: F2, F4, F5, S1, S3.
2. **Speakers.** Bin Song is real and named truly. The article calls its writer a philosopher and a Ruist (Confucian) practitioner, and the lecture page names Washington College. The words we use are there, apart from S3 and S13. One voice beside the Analects is fair, because the sheet says that each page is one voice. For the Muslim page, yes: a better one opened (S1).
3. **Caste.** The passage is true and belongs on day 17. The foot of the Hindu side is a fair place, with the teacher line that it is no summary of Hindu belief. It is not yet fair to Dalits (F3) or fully fair to Hindus (S6). If a student speaks: F6.
4. **Exits.** A false label can sting a follower. The visitor frame before and after, no reading aloud alone and the correcting task are enough once the frame is also on paper (S8, S9) and F1 and F2 are mended.
5. **Day 20.** Rome as the example is right, and so is keeping living communities out of it. Buddhist and Confucian traditions are placed fairly. Hindu traditions need F7. The shared history has no winner, no replacement and no blame. S4 adds what is missing.
6. **Dates and lands.** Fair. The followers' view stands beside each date, and "a soft edge does not mean less true" is good. Ancient Israel and Judaea stay off today's borders. The exit must keep the same promise (F1, S7).
7. **Coin and statue.** Drawing the Buddha is respectful as planned: a plain drawing, named as honored today, never called an idol. Beside a ruler's coin it is fair with S15.
8. **Equal task.** Private, no reason asked, same seat, same question. It singles out only by a different paper (S5).
9. **Keys.** True or devout answers at risk: F1, F2, F7, S4, S10. The rest hold. The caste clause in E17 is right, and so is accepting a Sunni or a Shia account in E19.

## What I studied

Pages were read through a tool that reports a page and does not show it. Copy any quotation from the page itself.

- **The communities' own pages, opened:** Hindu American Foundation (first 100,000 characters: no single founder, one truth with many names, four paths to moksha); Hindus for Human Rights (dharma by position and stage of life; a Hinduism free of caste; the tool's copy was cut short); Access to Insight, two pages (the eightfold path; dukkha has no single English word); Buddhist Churches of America (receive, not attain; Amida is not a deity); Rabbi Dubov on Chabad.org; Union for Reform Judaism ("the people Israel", covenant, repairing the world); Rabbi Greenberg on covenant; My Jewish Learning on Jesus; Bin Song's lecture and article; Orthodox Church in America; the Catholic bishops; the Lutheran page; islam.org.uk; al-Shia (twelve Imams, ten branches); ING, two pages.
- **Scholars and reports:** Rambachan (karma and dharma used to defend caste, and why that is wrong); Thorat; Human Rights Watch 2007 (caste across faiths; part of a long page); RE:ONLINE on Hindu labels; OpenStax 4.4, 7.4 and 11.1.
- A search for published classroom guidance on caste found research and no usable guide. F6 is my own wording, from that research and the plan's rules.

## Not checked, and could not settle

- Not opened: the Analects (a text file, so I left it, and its three quotations rest on the plan's own check); the two museum pages, which refused earlier; 16C, 16E, 16F, 16H, 17A, 17C, 17E, 19E, 19H and 20A.
- The parts of the two Hindu pages that the tool cut off. The lead should look at the dharma sentence, and at any words on God, on the page of Hindus for Human Rights before F5 and F7 are written.
- No page refused me, and no file was saved.
- A reader from each tradition would still be better than this read.
