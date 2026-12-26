# Sensitivity read: US History I, section 5.1 (days 72 to 77), 2026-12-23

Agent read by docs/pipeline/briefs/sensitivity-read.md. The reader had not seen the work written. Read: docs/courses/us-history-i/u05-1.md,
every file in courses/us-history-i/u05-1, and the s05-R1 to R4 and day 72 to 77 rows of items.csv. For context: the section's rows of
sources.csv, the 5.4 report, and the lines of days 81 and 84 that use the packet. Nothing but this report was edited.

One difference from the brief's order: the reader opened the pages first, and then studied before judging.

## Verdict

**Pass with fixes.** Slavery is the cause on every day, "states' rights" is always met with "Which right?", and no task asks for role play,
a defense of slavery, a verdict on killing or family history. Six points are FIRM: two wrong facts on the day 74 sheet, one exit key that
accepts a cause without slavery, two places where Black voices drop out, and a way out that is promised but never offered.

## What I studied

Opened unless marked. Black voices:

1. Frederick Douglass, Life and Times, 1892, p. 389, https://docsouth.unc.edu/neh/dougl92/dougl92.html . His own words to Brown. See FIRM 2.
2. Douglass, May 14, 1857, https://teachingamericanhistory.org/document/speech-on-the-dred-scott-decision-2/ , and December 1860,
   https://housedivided.dickinson.edu/sites/teagle/?p=331 . Slaveholders "were the President makers." See FIRM 4.
3. Osborne P. Anderson, A Voice from Harper's Ferry, 1861, https://gutenberg.org/cache/epub/73843/pg73843-images.html (searched, not
   read whole). Enslaved men they met on the road agreed at once to join. See SOFT 7.
4. John Copeland's letters, 1859, https://www2.oberlin.edu/external/EOG/Copeland/copeland_letters.htm . He sets the raid beside 1776.
5. Harriet Jacobs, 1861, pp. 285 to 287, https://docsouth.unc.edu/fpn/jacobs/jacobs.html , and William Wells Brown, 1847, pp. 27 and 28,
   https://docsouth.unc.edu/neh/brown47/brown47.html . Both write as witnesses who judge what they saw.
6. James Oliver Horton, https://www.nps.gov/articles/confronting-slavery-and-revealing-the-lost-cause.htm . States' rights meant the right to protect slavery.

Native nations:

7. Kaw Nation, history page, https://www.kawnation.gov/history/ . The Kanza people say that the United States forced them out of Kansas, and
   that other nations had been forced onto their land first.
8. Home pages only: the Osage Nation, https://www.osagenation-nsn.gov/ , and the Prairie Band Potawatomi Nation, https://www.pbpindiantribe.com/ .
   Both are governments today. Their history pages did not open at the addresses tried.

Records and scholarship:

9. The declarations of South Carolina, Mississippi, Texas and Georgia, the Fugitive Slave Act, the Kansas-Nebraska Act and Lincoln's first
   inaugural, all at https://avalon.law.yale.edu/ .
10. National Archives transcripts of the Missouri Compromise and Dred Scott, https://www.archives.gov/milestone-documents/ .
11. National Park Service: Harriet Robinson Scott, https://www.nps.gov/people/harriet-robinson-scott.htm ; the raid,
    https://www.nps.gov/articles/john-browns-raid.htm ; the raiders, https://www.nps.gov/articles/john-browns-raiders.htm ; the Osage,
    https://www.nps.gov/jeff/learn/historyculture/osage.htm ; the debates at Freeport and Charleston, https://www.nps.gov/liho/ .
12. Kansas Historical Society: the 1854 map, https://www.kansashistory.gov/kansapedia/kansas-territory-map/17368 , Bleeding Kansas (/15145) and
    American Indians in Kansas (/17881).
13. Stevens, Anthony Burns, 1856, https://docsouth.unc.edu/neh/stevens/stevens.html ; PBS on the Black raiders,
    https://www.pbs.org/wgbh/aia/part4/4p2941.html ; Meyers, https://www.essentialcivilwarcurriculum.com/the-election-of-1860.html .
14. Search summary only: Learning for Justice on slavery. Old words are the words of the time, and teachers should explain them.

Errors to watch for: states' rights with no right named; "power" or "sections" with slavery left out; freedom as something done for Black
people; empty land in the West; Lincoln as a believer in equality; John Brown as the only actor at Harpers Ferry.

## FIRM

**1. The sheet has the wrong enslaver for Harriet Scott.** It says that an army doctor held both Scotts and took them to Fort Snelling. The Park
Service page says that Lawrence Taliaferro brought Harriet Robinson there, and passed her to the doctor, John Emerson, after she married. Eliza was
born on a steamboat, and Lizzie some years later, so "there" is wrong for them too. Her own road to freedom is the point of naming her first.

- sources-74.md, Side 1.
  - Old: `An army doctor held them in slavery and took them to Fort Snelling, where slavery was barred by the line of 1820. They married there and had two daughters, Eliza and Lizzie.`
  - New: `Two different enslavers brought Harriet Robinson and Dred Scott to Fort Snelling, where slavery was barred by the line of 1820. They married there, and an army doctor then held them both. Later they had two daughters, Eliza and Lizzie.`

**2. Words in quotation marks that Douglass did not write.** In Life and Times he reports his words this way: "that he was going into a perfect
steel-trap, and that once in he would never get out alive." The sheet prints a "You're walking into" sentence as a quotation. The key's shorter
quotation, "a perfect steel-trap," is right and can stay.

- sources-74.md, last paragraph.
  - Old: `An attack on a federal armory could not work, he told Brown. "You're walking into a perfect steel-trap, and you will never get out alive."`
  - New: `An attack on a federal armory could not work, he told Brown. Douglass wrote later that he had warned him "that he was going into a perfect steel-trap, and that once in he would never get out alive."`
- sources.csv, 74D, last cell.
  - Old: `Douglass's words to Brown from PBS, Africans in America, part 4`
  - New: `Douglass's words to Brown from his Life and Times (1892), p. 389, Documenting the American South`

**3. The day 72 exit key takes a cause without slavery.** The look-for accepts "the quarrel over slavery in new land, or over power," and the
sorting line on the day page never mentions slavery. A student who writes "The North and the South both wanted more power" as the long-term cause
is marked as having it. The model answer is right, so only the look-for and the sorting line need to change.

- items.csv, s05-X72, steps, and the same words in key.md.
  - Old: `a long-term cause: the quarrel over slavery in new land, or over power`
  - New: `a long-term cause: the quarrel over slavery in new land (power alone, with no slavery, is not enough)`
- key.md, s05-X72.
  - Old: `Only the place, or only the request, is not a long-term cause (error A).`
  - New: `Only the place, only the request, or only “power” is not a long-term cause (error A). Ask, “Power to decide what?”`
- d072.md, Exit ticket.
  - Old: `**Has it** has a map detail joined to votes in the Senate, a long-term cause and the trigger.`
  - New: `**Has it** has a map detail joined to votes in the Senate, slavery's spread as the long-term cause, and the trigger.`

**4. The essay packet has no Black voice from the time.** Its two records are Mississippi's convention and Lincoln. Professor Horton is a historian of
our own day. On day 81 students may use "only the packet's sources," so an essay on why a war over slavery came can cite no Black person who lived it.
It is also the only sheet read aloud on day 76, a day on which no Black person acts. Douglass's December 1860 article has a line that day 75 does not use.

- essay-1-packet.md, Side 1, after Source K's glosses, add:
  `**O. Frederick Douglass, “The Late Election,” December 1860.** Douglass had escaped from slavery and ran his own newspaper. “They” are the enslavers.`
  `> They were the President makers of the Republic, and no aspirant dared to hope for success against their frown.`
  `*Aspirant*, a person who wants an office. He wrote that Lincoln's election had broken that power.`
- d076.md, Together.
  - Old: `Read Sources J, K, M and N aloud, in four minutes,`
  - New: `Read Sources J, K, O, M and N aloud, in four minutes,`
- sources.csv: add a row P1-DOU for it, with the link and rights of 75B. In u05-1.md, day 77 Sources, old: `P1-LI, P1-MAP,` new: `P1-LI, P1-DOU, P1-MAP,`.
- Check that Side 1 still fits on one page. The question, "at least two records," does not change.

**5. On day 72 the only Black voice is never read.** William Wells Brown is on Side 2, but no step reads Source B and no question asks for it. He
appears again only in the question for students who finish. So the day shows enslaved people only as the ones who grew cotton.

- d072.md, Teach, step 2.
  - Old: `In three minutes, read Source A aloud. Students put a finger on the line. Say, “The Osage and the Kaw lived on this land. Congress drew a line through it and did not ask them.”`
  - New: `In four minutes, read Source A aloud. Students put a finger on the line. Say, “The Osage and the Kaw lived on this land. Congress drew a line through it and did not ask them.” Then read Source B aloud. Say, “William Wells Brown lived in slavery in Missouri, escaped, and told the world what a slave state was. Congress did not ask him either.”`
- d072.md, Teach, step 3. Old: `In five minutes, open with 1914` New: `In four minutes, open with 1914`
- d072.md, At home. Old: `Count the squares, read Source A, and then` New: `Count the squares, read Sources A and B, and then`

**6. The way out on day 74 is promised and never offered.** The family note says that a student "may step out or talk with the teacher at any time."
The opener tells the teacher to say so. The day page has no such words, no moment for them, and no word on the exit for a student who takes it.
Say it to everyone, before the ruling that calls people property.

- d074.md, Teach, step 1.
  - Old: `In three minutes, tell the Scotts’ story from the sheet. Say,`
  - New: `In three minutes, first say to everyone, “Today a court calls people property, and people are killed in a raid. Anyone may skip a part, or step out, and nobody has to say why.” Then tell the Scotts’ story from the sheet. Say,`
- d074.md, Exit ticket, after the sentence on error AC, add:
  `If a student stepped away from the raid, mark only the other two events, and do not count the raid as missing.`
- d074.md, At home, Teach. Old: `Read the sheet together, with Source A read silently.` New: `Tell your child that any part may be skipped. Read the sheet together, with Source A read silently.`

## SOFT

The first eight matter most.

**7. Enslaved people did join the raid.** The sheet says only that the raiders "hoped" for it, so students may think that nobody came. The Park
Service names two enslaved men, Jim and Ben, who took part, and Anderson says that many gathered. sources-74.md.
- Old: `They hoped that enslaved people would join them. People on both sides were killed, townspeople among them,`
- New: `They hoped that enslaved people would join them, and some did, such as two men named Jim and Ben. People on both sides were killed. The first was Heyward Shepherd, a free Black railroad worker. Townspeople died too,`

**8. The care note has words for one family and not the other.** It covers the student whose ancestor was an enslaver. It has nothing for the
student whose ancestors were enslaved. opener.md, Family.
- Old: `say, "You are not to blame for what he did." Ask nothing more.`
- New: `say, "You are not to blame for what they did." If a student says that ancestors were enslaved, say, "Thank you for telling us." Ask nothing more of either student, and do not look to a Black student when you read these sources.`

**9. Lincoln appears only at his best.** Students read that he called slavery wrong. In the same debates, at Charleston on September 18, 1858, he said
that he was not in favor of the social and political equality of the races. Douglas used racist appeals at Freeport. Neither is told. opener.md, Lincoln.
- Old: `He wanted to stop its spread. Keep the two apart.`
- New: `He wanted to stop its spread. Keep the two apart. He called slavery wrong, but in the 1858 debates he also said that he did not favor equal rights for Black Americans. Douglas used racist appeals to win votes. Tell students both facts plainly on day 74, and do not read the passages.`

**10. A partner may have to read "a slave" aloud in the enslavers' voice.** The opener tells the teacher what to say, but not the students. d075.md, Partners, step 1.
- Old: `In four minutes, partner A reads Source C aloud,`
- New: `In four minutes, you or partner A reads Source C aloud, and says “an enslaved person” for “a slave.” Nobody has to read it aloud. Partner B`
- Then old: `and partner B stops at each hard word` New: `stops at each hard word`

**11. Mississippi's racist passage is cut and nobody is told.** The day 75 sheet says so for Texas. essay-1-packet.md, after Source J's glosses, add:
`The paper also says racist things about Black people, and we leave them out. The enslaved people of Mississippi had no vote for these delegates.`

**12. Who moved the nations?** The sheet has nobody doing it, and it makes the 1854 treaties sound free. sources-73.md, Source D.
- Old: `and other nations had been moved to Kansas and promised that they would not be moved again.`
- New: `and other nations had been moved to Kansas by the United States, which promised that they would not be moved again.`
- Old: `From March to June 1854 other nations signed away nearly 13 million acres.`
- New: `From March to June 1854, under that pressure, other nations signed away nearly 13 million acres.`

**13. Empty land.** Westland has farmers and enslavers and no one living there. repair-72.md.
- Old: `Free farmers want the land for themselves.` New: `Free farmers want the land for themselves. Native nations live there, and nobody has asked them.`
- exit-72.md, old: `in a war that ended in 1848.` New: `in a war that ended in 1848. Many Native nations lived there.`
- s05-P72-2, old: `(4) Britain tried to keep settlers off land in the West.` New: `(4) Britain tried to keep settlers off Native nations' land in the West.`

**14. The group that was not asked.** The key for s05-P72-4 names three. key.md and items.csv.
- Old: `or enslaved people such as William Wells Brown were not asked.`
- New: `or enslaved people such as William Wells Brown were not asked. Accept any other Native nation of that land, or free Black people.`

**15. Harriet Newby has a name.** The Park Service quotes her letter to her husband.
- sources-74.md, old: `hoped to free his wife, who was still enslaved.` New: `hoped to free his wife, Harriet Newby, who was still enslaved.`
- d074.md, Side 2, old: `because his wife was still enslaved.` New: `because his wife, Harriet Newby, was still enslaved.`
- sources-74.md, old: `**Shields Green** and` New: `**Shields Green,** who had escaped from slavery in South Carolina, and`

**16. "A new owner."** sources-74.md.
- Old: `The Scotts were freed that May, when a new owner signed the papers.` New: `The Scotts were freed that May, when a new enslaver signed the papers.`
- opener.md, old: `and a new owner freed them that May.` New: `and a new enslaver freed them that May.`

**17. The raid on the exit.** The key looks only for fear and blame. A student may write, with a detail from Source F, that it gave some people hope or
made Brown a hero to some in the North, which angered slaveholders. key.md, s05-X74, add: `Accept hope or admiration for the raiders, if the student says how that sharpened the conflict.`

**18. "Avowed" is Georgia's word, and it was not so.** The slip explains it as "stated openly." Lincoln said the opposite (Source K). key.md, s05-X75, add:
`Tell the class the next day that “avowed” is Georgia's claim. Lincoln said that he had no purpose to touch slavery where it was.`

**19. Slavery is missing from two look-for lines.** The answers have it.
- s05-X77, items.csv, steps: old `claim |` New: `claim, with slavery at its center |`. key.md, old: `Look for: claim;` New: `Look for: a claim with slavery at its center;`
- s05-W76, items.csv and key.md, old: `three events in order, each joined to the next by a reason` New: `three events in the quarrel over slavery, in order, each joined to the next by a reason`

**20. A counterclaim about states' rights.** Day 77 asks for the strongest one, so some students will pick it. key.md, s05-P77-2, add:
`If a student picks “states' rights,” accept it only when the student says which right, and ask how the draft will answer it.`

**21. Kansas as an even race.** The model has "people on both sides" hurry settlers in. The Historical Society says that Missourians poured across the
border. The first killing on its list is of an African American whose name was not recorded. opener.md, Kansas, after `Other counts differ.` add:
`The first person on the Society's list is an African American whose name was not recorded. Say so when you read the day 76 model.`

**22. Anthony Burns after the ship.** He is only marched and bought. exit-73.md.
- Old: `later raised money and bought his freedom.` New: `later raised money and bought his freedom. Burns then studied at Oberlin and became a minister.`

**23. The note on old words** is on the day sheets, and not on the day 74 exit slip, where Lincoln says "your slaves." exit-74.md, add under the title:
`Old sources use words that we do not use. We print them as they were written.`

**24. The family note.** It says that old words are printed as written, but two sheets leave racist passages out. It also leaves out Native nations. family.md.
- Old: `We print old words as they were written.`
- New: `We print old words as they were written, and we leave out some racist passages and say so. We also read what Potawatomi leaders said when the government wanted their land in Kansas.`

## Checked and right

- **Cause.** "Slavery caused the war" is in the opener and "The answer in the records is slavery" in the family note. No page balances it.
- **Which right.** Days 73 and 75 show leaders of slave states using federal power against free states, from the law and the papers themselves.
- **The election.** It is the trigger in every key. The election alone, taxes or an unnamed right is error A in the essay.
- **Quotations.** Every quoted source line on the four day sheets, the exit slips and the packet matches a source opened, except FIRM 2.
- **Facts.** The ten and five dollar fees, the thousand dollar fine, the first vote for free white men, 13 million acres, 11 nations, four reservations,
  about 56 killed, the five Black raiders and their fates, and South Carolina's words on New York all match.
- **Native land.** The Osage, Kaw and Potawatomi are named, quoted or both, and are said to be living nations.
- **Taney.** The claim is called the Court's, is called wrong, and is read silently. His worst sentence is not printed, and it is not needed.
- **Georgia.** "Our property" is explained as enslaved people on the student's own slip.
- **The raid.** No verdict is asked for. "Write what each man wanted, and what he thought would work" is the right turn.
- **No role play.** Second try 73 has an invented enslaved woman, marked as made up. Students say who was left out, and do not speak for her.
- **Whom a paper speaks for.** The day 75 sheet says that enslaved people, free Black people and women had no vote for the delegates.
- **Horton and Meyers.** Both paraphrases are fair to the essays.

## Could not settle

- **When the Potawatomi leaders spoke.** The Kansas page gives no date. "In the early 1850s" fits, and "about 1853" in sources.csv has no source there.
- **How many enslaved people joined the raid.** Anderson says many, and other accounts say few. "Some did" is safe.
- **Not checked:** the vote counts of 1860 on Table 1. Meyers prints slightly different totals (1,865,908 for Lincoln).
- **Did not open (server error):** two Park Service pages, on Heyward Shepherd and on enslaved people at Harpers Ferry. The raid page covers both.
- **Burns as a minister** (SOFT 22): Stevens has him studying at Oberlin to preach. Check the later ministry before printing it.
- None of this needs Cory. It does not change what the grade teaches.
