# Sensitivity read: World History II, mid-year course check and response (days 89 to 92), 2027-01-01

Agent read by docs/pipeline/briefs/sensitivity-read.md. This is an agent's reading, not a review by any community named here. To choose sources, the reader first saw the day titles, the source rows for these days and the earlier reports on 5.4, 6.2, 6.3 and 6.4 (6.2, 6.3 and 5.4 in part). The main web study came next, before the lesson pages were opened. Sources 3, 4 and 11 were opened after the pages, to test the points below. Read: days 89 to 92, the three keys, the section opener, and every item and wrong answer for these days. The day 92 slip has no sheet of its own; its question was read in the items file.

## Verdict

**Pass with fixes.** There is no role play, no ranking of suffering, no graphic material and no question that puts a student in a victim's or perpetrator's place. Three points must be fixed: a false accusation against Chinese troops is never corrected, Jews are not named as the target of Nazi teaching, and nobody says that pausing costs no marks or whom a student can go to.

## What I studied

"Opened" means I read the text itself, or the passage named. "Summary" means a tool read the page and reported on it. "Search" means I saw only search results.

**The communities' own voices**

1. Indian. [When People Rebel, 1857 and After](https://www.evidyarthi.in/wp-content/uploads/2020/09/book-class-8-history-chapter-5.pdf), India's national class 8 history textbook, on a third-party site. Opened, pages 52 to 59. Peasants resented high taxes and lost land. Many soldiers were peasants themselves. It names Begum Hazrat Mahal, Rani Lakshmibai and others as leaders, and calls the events a popular rebellion, not only a mutiny.
2. Chinese. [People's Daily on the 2025 commemorations](https://en.people.cn/n3/2025/0919/c90000-20367978.html). Summary. Japanese troops blew up the railway and blamed Chinese troops. September 18 is a day of mourning and of resistance. This is a state newspaper.
3. Chinese. [Global Times on the Tokyo verdict](https://www.globaltimes.cn/page/202605/1360503.shtml). Summary. The verdict matters in China because it rejects the sabotage story. Also a state newspaper.

**Records and scholarship**

4. [Tokyo tribunal judgment, chapter 5](https://www.ibiblio.org/hyperwar/PTO/IMTFE/IMTFE-5.html). Opened, the passage headed "The Mukden Incident Was Planned". Officers of the Japanese army's General Staff and the Kwantung Army, with others, planned it beforehand. Several admitted it. The aim was an excuse to occupy Manchuria.
5. [Lynch's despatch, September 20, 1931](https://history.state.gov/historicaldocuments/frus1931v03/d21), source A on day 90. Opened. Chinese troops were ordered to withdraw without resistance. Japanese troops were "reliably reported" to have killed guards who did not resist and twenty workmen at an arsenal.
6. [Instructions to Dawes, November 10, 1931](https://history.state.gov/historicaldocuments/frus1931-41v01/d34), source B. Opened.
7. [Simon in the Commons, November 11, 1931](https://api.parliament.uk/historic-hansard/commons/1931/nov/11/manchuria), source C. Summary.
8. [State Department, the Mukden Incident](https://history.state.gov/milestones/1921-1936/mukden-incident). Summary. It leaves the cause open. Source 4 is firmer and rests on admissions.
9. [National Army Museum, the Indian Rebellion](https://www.nam.ac.uk/explore/why-did-indian-mutiny-happen). Summary. Tax pressure on farmers, soldiers' grievances, and rulers and thousands of ordinary people who joined.
10. Holocaust museum: [Indoctrinating Youth](https://encyclopedia.ushmm.org/content/en/article/indoctrinating-youth). Summary, with the passage on textbooks and board games opened. New textbooks taught racism and antisemitism. Games spread racial and political propaganda.
11. Holocaust museum: [the annexation of Austria](https://encyclopedia.ushmm.org/content/en/article/nazi-territorial-aggression-the-anschluss). Summary. German troops came first. Jews and Roma were barred from the vote that followed.
12. Holocaust museum: [treaties after World War I](https://encyclopedia.ushmm.org/content/en/article/world-war-i-treaties-and-reparations). Summary.
13. [Library of Congress, Soviet archives](https://www.loc.gov/exhibits/archives/intn.html). Summary. Unions became tools for raising output. Forced collectivization brought deportation and famine, worst in Ukraine.
14. [Law of Suspects](https://revolution.chnm.org/d/417/). Summary.
15. The 1914 truce: [The Long, Long Trail](https://www.longlongtrail.co.uk/battles/battles-of-the-western-front-in-france-and-flanders/winter-operations-1914-15-western-front/legends-myths-and-realities-the-christmas-truce-1914), summary of the first half, and [the Tribune of India on Indian soldiers](https://www.tribuneindia.com/news/india/spice-tins-unearth-untold-story-of-indian-soldiers-role-in-1914-christmas-truce/amp), summary. Both sides buried their dead. Recent research finds that Indian soldiers took part.

**Teaching guidance**

16. [Holocaust museum teaching guidelines](https://www.ushmm.org/teach/fundamentals/guidelines-for-teaching-the-holocaust). Summary. No simulations, no comparing of pain, people before statistics.

**Search only:** the board game "Jews Out!", held by the Wiener Holocaust Library. No claim below rests on it.

## Must fix

Files are in `courses/world-history-ii/u06-4/` unless a path is given.

### 1. A false accusation against Chinese troops is printed and never corrected

Day 90 prints the Japanese vice consul's claim that Chinese troops damaged the railway and fired first. The sheet says only that Lynch had doubts about the speed of the advance. It leaves out what the same despatch reports: Chinese troops were ordered not to resist, and Japanese troops were said to have killed guards and workers. The key never tells the teacher that the accusation was false, and day 92 returns the papers without saying so. A student could finish the year believing that China may have started it. Nobody Chinese is shown as harmed.

- `d090.md` line 91. Now: "By early morning Japanese forces had surrounded the Chinese part of Mukden." Replace with: "By early morning Japanese forces had surrounded the Chinese part of Mukden. Chinese troops had orders to withdraw without resistance. Lynch passed on reports that Japanese troops killed guards who offered no resistance and twenty workers."
- `key-mid-90-91.md` line 14. Now: "Keep the accusation attributed." Replace with: "Keep the accusation attributed. It was false. In 1948 the Tokyo tribunal found that Japanese army officers had planned the incident as an excuse to occupy Manchuria. Accept this knowledge. Give no credit for the accusation stated as fact. Say nothing of this to students until their writing is complete."
- `data/plans/world-history-ii/items.csv`, sC-E90a, steps, at the end, add: "Accept knowledge that Japanese officers planned the incident. Give no credit for the accusation against Chinese troops stated as fact." Keep these directions out of the sample.
- `d092.md` line 45. Now: "For cause compare timing with reach, then". Replace with: "Before the argument round, tell completed writers that the accusation against Chinese troops was false. A postwar tribunal found that Japanese army officers planned the incident as an excuse to occupy Manchuria. For cause compare timing with reach, then". Students still owing a sitting must be out of hearing, as line 47 already asks.
- `d092.md` line 75 (at home). Now: "Take five minutes per paper." Replace with: "Take five minutes per paper. Say Japanese officers planned the Mukden incident and falsely blamed Chinese troops."
- Add a source row for the tribunal judgment. Extend the notes on CM90a to cover the order to withdraw and the killings.

The sheet still does not say who caused the blast, so the question keeps its work. The new facts are open to every writer and support more than one argument.

**Questions touched:** sC-E90a (key notes; answer and stem stand). Fresh key read.

### 2. Nazi teaching of hatred has no target

Side 2 of day 89 says that Nazi officials used games "to spread racial propaganda". The key calls this "shaping children's play". Neither says whom the hatred was aimed at, so the harm reads as a matter of toys. Sections 6.2 and 6.4 were corrected for the same silence.

- `d089.md` line 110. Now: "Nazi officials in Germany used children’s games to spread racial propaganda." Replace with: "Nazi officials in Germany used children’s games to spread racist propaganda. New schoolbooks taught hatred of Jews."
- `key-mid-89.md` line 28, and sC-E89e answer and first sample. Now: "Personal rule, shaping children’s play and directing unions". Replace with: "Personal rule, teaching children to hate Jews and directing unions".
- Widen the use note on source row CM89g to include the paragraph on textbooks.

**Questions touched:** sC-E89e (key; stem stands). Fresh key read.

### 3. Pausing is allowed, but nobody says it is free or whom to see

These are scored sittings. Students hear only that they may "pause and finish later". Day 71 and day 87 now say "for full credit". No page for these days names a person to go to, and the sheets print no warning. The spoken warnings also miss killing (day 90) and, once point 2 is made, hatred of Jews (day 89).

`d089.md`

- Line 34. Now: "Warn about detention, colonial coercion and dictatorship before distributing anything. Anyone may pause and finish writing later." Replace with: "Before distributing anything, warn about detention, colonial rule, dictatorship and hatred of Jews. Anyone may pause and finish later for full credit. Name a trusted adult students can see."
- Line 50. Now: "Give missed minutes under supervision before sharing feedback." Replace with: "Give missed or paused minutes under supervision, for full credit, before sharing feedback."
- Line 58. Now: "Warn of detention, coercion and dictatorship. Offer a break and time to finish later." Replace with: "Warn of detention, colonial rule, dictatorship and hatred of Jews. Offer a break and time to finish later for full credit."
- Above line 84, add: "**These records mention detention, colonial rule, dictatorship and hatred of Jews. You may pause and finish later for full credit.**"

Do not add "execution" to this warning. Question 1 asks students to recall what happened to Louis XVI, and the word would give it away.

`d090.md`

- Line 32. Now: "Take thirty seconds to warn about invasion and explain that anyone may pause and finish later." Replace with: "Take thirty seconds to warn about invasion and killing. Say that anyone may pause and finish later for full credit, and name a trusted adult students can see."
- Line 48. Now: "Allow supervised completion of missed minutes before feedback." Replace with: "Allow supervised completion of missed or paused minutes, for full credit, before feedback."
- Line 56. Now: "Warn about invasion. Allow pauses." Replace with: "Warn about invasion and killing. Allow pauses for full credit."
- Above line 85, add: "**These records describe invasion and killing. You may pause and finish later for full credit.**"

`d091.md`

- Line 32. Now: "Permit a pause and later completion." Replace with: "Permit a pause and later completion for full credit. Name a trusted adult students can see."
- Line 48. Now: "Supervise unfinished parts for the time missed before releasing feedback." Replace with: "Supervise missed or paused parts for their full time, for full credit, before releasing feedback."
- Line 56. Now: "Let the writer pause if needed and". Replace with: "Let the writer pause for full credit if needed and".
- Above line 85, add: "**These accounts come from soldiers at war. You may pause and finish later for full credit.**"

`d092.md`

- Line 33. Now: "allow pauses and say". Replace with: "allow pauses without penalty, name a trusted adult and say".

`opener.md`

- Line 16. Now: "Say again before days 86, 87 and 88 that". Replace with: "Say again before days 86 to 92 that". The reminder about the trusted adult and family ties then covers the check as well.

**Questions touched:** none.

## Length

All the page, key and opener wording above was tried in a scratch copy, in one case with the same words in a different order. The course checker gave 0 failures in 4 days.

| Day | Student words, now | With fixes | At home, now | With fixes |
| --- | --- | --- | --- | --- |
| 89 | 399 | 425 | 120 | 127 |
| 90 | 402 | 441 | 82 | 87 |
| 91 | 370 | 386 | 96 | 99 |
| 92 | 318 | 318 | 124 | 136 |

Every student sheet still prints on two sides. Teacher pages grow by 15 to 38 words. Day 90 has only nine words left. The changes to the items and sources files were not tried.

## Small points, not required

1. `key-mid-89.md` line 22. Rulers also joined in 1857, as day 31 teaches. Proposed: "Accept rulers such as Begum Hazrat Mahal and Rani Lakshmibai, religion or annexation as further reasons." Touches the notes for sC-E89c.
2. `key-mid-89.md` line 18. Day 16 teaches that people lost shared pasture. The key says only that no departure was certain. Proposed: "Accept that people who lost shared pasture had fewer ways to live." Touches the notes for sC-E89b.
3. `key-mid-89.md` line 34. One editor regrets that Austria could not vote to join Germany. Proposed: "If a student cites 1938, say German troops entered first and Jews were barred from the later vote." Touches the notes for sC-E89f.
4. `key-mid-89.md` line 30. Proposed: "Accept forced collectivization and famine as evidence of Soviet control." Touches the notes for sC-E89e.
5. `d090.md` line 77. All three writers are American or British. Proposed addition: "No Chinese record is included, so China’s position reaches us through others."
6. `d091.md` line 85. The page is nearly all about a game. Proposed after "pause in fighting": "Soldiers also used this one to bury their dead." It needs its own credit, or a check that Adams says it, because line 109 credits every passage to Adams.
7. Day 91 teacher page. If a student asks who was there, recent research finds that Indian soldiers of the British army also took part in the truce.
8. `d092.md` line 47. A student who paused sits apart while others get returns. Line 65 offers a private sitting before this lesson only when feedback would be audible. Making that the first choice for anyone who paused would avoid singling them out.

## Checked and right

- **Who acts.** Japan's forces and government, the French Convention, British tax demands and Nazi officials are named as acting. Day 90 tells teachers to separate military decisions from a population.
- **Agency.** Indian soldiers and civilians rebel for reasons of their own, and the question faults a history that tells only part of their story. China appeals to the League and offers outside settlement.
- **No ranking.** Question 5 compares political aims and not suffering. Its key says that the examples cannot measure total obedience.
- **Roles.** Question 1 asks about a person refused a certificate and does not ask students to be that person. The editors are invented and labeled. Day 91 forbids role play.
- **Simon's answer.** The sheet leaves out his hostile line about a Chinese crowd at Tientsin, and nothing in the questions depends on it.
- **Wrong answers.** "The timing proves an attack by China caused every move" is for the teacher's records and is marked as an error.
- **Day 92 cases.** Kites, kilns, bridges, lamps and theaters are neutral, so practice never leans on a real people's harm.
- **Terms.** "Uprising" and "rebellion" are used and not "mutiny". Day 90 places Manchuria in China. No slur appears.

## Could not settle

- Whether the two added sentences on day 90 change the difficulty of sC-E90a. They add evidence that the advance was not defensive. A key reader should judge.
- Whether the day 92 opening fits its thirty seconds with a trusted adult named. Time it in class.
- How Chinese, Indian, Jewish or Japanese families would receive these pages. Only people from those communities can say.

## Browser checks owed

These refused automated reading and were not tried another way.

- https://knowledge.lancashire.ac.uk/id/eprint/6916/1/6916_CLOK%20copy%20A%20Game%20for%20Christmas.pdf (bot wall). **All of day 91 rests on this one source, and this read could not check any of its wording.**
- https://www.parliament.uk/about/living-heritage/transformingsociety/towncountry/landscape/overview/enclosingland/ (403), for small point 2.
- https://wienerholocaustlibrary.org/?p=2304 (403), background only.

## Checks

`scripts/lesson_course.py world-history-ii 89 92` gave 0 failures in 4 days on the pages as they stand, and again on a scratch copy with the fixes in place. No lesson, plan or data file in the repository was changed. Not done: a key read, a print check by eye, a class trial.
