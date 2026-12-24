# Sensitivity read: US History I, section 5.4 (days 89 to 92), 2026-12-23

Agent read by docs/pipeline/briefs/sensitivity-read.md. The reader had not seen the work written. Read: docs/courses/us-history-i/u05-4.md,
every file in courses/us-history-i/u05-4, and the s05-E, P90, P91, K91, W91, P92, W92, X90, X91 and X92 rows of items.csv. For context:
the 5.3 report, the day 86 sources, the essay 2 packet, and the error register in s05.md. Nothing but this report was edited.

One difference from the brief's order: the reader opened the pages first, and then studied before judging.

## Verdict

**Pass with fixes.** Slavery is the cause in every stem and sample, Black people act and speak, Colfax is named as white supremacist
killing with no wound described, and no task asks for role play or family history. Six points are FIRM: two on the way out of item 7,
three in the key, and one wrong fact on the sources sheet.

## What I studied

Opened unless marked. Black voices and institutions:

1. James Henry Gooding, 1863, https://freedmen.umd.edu/gooding.htm . He asks for pay as a right already earned.
2. Susie King Taylor, 1902, https://docsouth.unc.edu/neh/taylorsu/taylorsu.html . Born enslaved in Georgia, she taught children and
   soldiers to read, and nursed them. She writes as a witness, with names and dates.
3. Annie Davis, 1864, https://freedmen.umd.edu/adavis.htm . A letter filed with no reply found.
4. Senator Blanche K. Bruce, March 31, 1876, https://blackpast.org/african-american-history/1876-senator-blanche-k-bruce-appointing-committee-investigate-election-practices-mississippi/ .
   He also refuses the idea that Black voters stayed home from cowardice.
5. Hiram Revels, 1876, in Senate Report 527, https://archive.org/details/mississippiin18701unit (pp. 1016 to 1020), and his life at
   https://www.blackpast.org/african-american-history/revels-hiram-rhoades-1827-1901/ . Black leaders did not all agree about 1875.
6. Equal Justice Initiative, Reconstruction in America, https://eji.org/report/reconstruction-in-america/ (contents and opening only).

Records and scholarship:

7. Senate Report 527, the committee's findings and Governor Ames's testimony (same address as 5). See FIRM 5 and SOFT 7 and 8.
8. Ballantyne and Lane, 2026, https://www.journalofthecivilwarera.org/2026/07/how-many-died-in-the-colfax-massacre/ .
9. Lincoln, September 22, 1862, https://www.presidency.ucsb.edu/documents/proclamation-93-declaring-the-objectives-the-war-including-emancipation-slaves-rebellious ,
   and the final Proclamation, https://www.archives.gov/exhibits/featured-documents/emancipation-proclamation/transcript.html .
10. Grant, October 12, 1871, https://www.presidency.ucsb.edu/documents/proclamation-200-law-and-order-the-state-south-carolina .
11. Hayes, 1877, https://millercenter.org/the-presidency/presidential-speeches/march-5-1877-inaugural-address ; Cruikshank, 1876,
    https://www.law.cornell.edu/supremecourt/text/92/542 ; the 1854 Appeal, https://teachingamericanhistory.org/document/appeal-of-the-independent-democrats/ .
12. Maryland State Archives, https://msa.maryland.gov/msa/speccol/sc2600/sc2685/html/conv1864.html . Slavery ended there November 1, 1864.
13. Search summary only: teaching guidance from Learning for Justice and Facing History. Their pages refused automated reading.

Errors to watch for: states' rights with slavery left out; freedom as Lincoln's gift; the war as only a loss for the South; "threats" with
nobody making them; one Black leader used as proof against others; the dead as a number contest.

## FIRM

**1. The way out of item 7 does not say what it is a way out of, and it ends the next day.** The opener says to tell students that the
items name the killings at Colfax. The words on day 89 do not, and the sheet with Colfax on it is already in their hands. A student who
takes the other item and gets letter R or W then goes to group 3, where step 1 is "Take out the day 86 sources," with Colfax again.

- d089.md, Set-up.
  - Old: `In two minutes, hand out the test and the sources sheet by row. In the last minute, students write their names on the student page and on Part B. Say these things.`
  - New: `Say the things below. In two minutes, hand out the test and the sources sheet by row. In the last minute, students write their names on the student page and on Part B.`
- d089.md, Set-up.
  - Old: `“Two items are about how Reconstruction ended. If you would like a different item 7, raise your hand. It is worth the same, and you do not need a reason.”`
  - New: `“Items 7 and 8 use Source R2, which names the killing of Black men at Colfax. Another item 7 uses votes and threats and names no killing. If you would like it, raise your hand at any time. It is worth the same, and you do not need a reason.”`
- part-b-89.md, item 7.
  - Old: `If you would like a different item 7, raise your hand. It is worth the same.`
  - New: `Source R2 names a mass killing. If you would like an item 7 that names no killing, raise your hand. It is worth the same.`
- item-7b.md.
  - Old: `For item 8, use Source M in place of Source R2.`
  - New: `For item 8, use Source M in place of Source R2. You do not need to read Source R2.`
- d090.md, after the group 3 bullet's last sentence, add:
  `A student who did the other item 7 uses Source M in place of the day 86 sources, and writes 1875 in place of 1876. Tell that student quietly.`

**2. The other item 7 is not quite equal.** Source R2 tells students that "Some troops stayed elsewhere in the South." Source M leaves
that out. Yet the key gives error W to a student who says that every soldier left. One student is told, and the other is not.

- item-7b.md, April 1877.
  - Old: `The Republican governments there fell.`
  - New: `The Republican governments there fell. Some troops stayed elsewhere in the South.`

**3. The item 2 key gives half credit to "states' rights, not slavery."** Such an answer can have all four events and good links. It
misses one look-for, so it earns 1, and with a total of 12 "nothing more" is repaired. The error register has states' rights under A. The key
does not name it: it gives only taxes and the election.

- key.md, item 2, Letters.
  - Old: `“A war about taxes, or an election as the whole cause” (error A);`
  - New: `“A war about taxes or states' rights, or an election as the whole cause” (error A). An answer that puts any of these in place of slavery is 0, even if its four events are linked;`
- items.csv, s05-E2, answer, and the same line in key.md.
  - Old: `slavery stayed central and the election was the trigger.`
  - New: `slavery stayed central and the election was the trigger. States' rights, taxes or the election given in place of slavery is 0.`

**4. The item 6 key marks a true answer wrong.** For the South it accepts only ruin and people moved. A student who writes "Black
families built churches, schools and towns, and many farmed on shares" is right about land and towns. The class key is read aloud and
students mark their own papers, so that student crosses it out. It also makes the end of slavery look like nothing but a loss.

- key.md, class key, item 6.
  - Old: `**South:** railroads, farms, homes or towns destroyed, or people moved.`
  - New: `**South:** railroads, farms, homes or towns destroyed, or people moved. Also right: Black families left plantations, farmed on shares, or built churches, schools and towns.`
- items.csv, s05-E6, answer, and the same line in key.md.
  - Old: `Damaged railways, farms and homes and displaced lives;`
  - New: `Damaged railways, farms and homes and displaced lives, or freedpeople's new farms, churches, schools and towns;`

**5. The key for second try 4 says more for Revels than the record does.** It says that Bruce and Revels "do not contradict each other," and
that some places "were calm." The committee that heard Revels found "outrages" in 22 named counties. Marshall, the county of Holly
Springs, is one of them (finding 14, the same report that our card cites). Four days after the election Revels had written to President Grant
to defend white citizens and blame some Republican leaders. The item asks about purpose, and the teacher is not told this. A student
who doubts Revels has a just answer, and the key does not allow it.

- key.md, Second try 4.
  - Old: `So they differ about place and about what each could know. They do not contradict each other.`
  - New: `So they differ about place and about what each could know. A calm day in one town does not answer Bruce. For you: the committee that heard Revels found violence and threats in 22 counties, and his own, Marshall, is one. Four days after the election he wrote to President Grant, blaming some Republican leaders and defending white citizens. Accept an answer that doubts Revels for a reason. Tell the group this after they write.`
  - Old: `Some places were calm and others were not. Many voters in Mississippi were threatened, but not in every town.`
  - New: `Many voters in Mississippi were threatened, even if one man saw a calm election day in his town.`

**6. Source W2 has the wrong time of day.** Taylor writes that the charge came at about four in the morning on July 2, and that the
wounded began to arrive while she waited at the landing that morning (pp. 33 and 34).

- sources-89.md, Source W2.
  - Old: `and a night in 1864 when hurt men were brought in.`
  - New: `and a morning in 1864 when wounded men were brought in.`

## SOFT

The first eight matter most.

**7. "Threats" with nobody making them.** Source M never says who threatened, and it was more than threats. The committee found armed
Democratic clubs across the state and "outrages" in Yazoo. This can be said without naming a killing. item-7b.md.
- Old: `Threats were keeping Black voters in Mississippi from taking part.`
- New: `Armed white Democrats used threats and violence to keep Black voters in Mississippi from taking part.`
- In the item, old: `Explain how threats against Black voters` New: `Explain how threats and violence against Black voters`

**8. The seven votes.** Ames said that he understood the seven to have been cast by Democrats, as a boast. item-7b.md.
- Old: `In Yazoo County, Republicans got 7 votes.` New: `In Yazoo County, only 7 Republican votes were counted.`
- key.md, old: `so only 7 votes were cast for Republicans.` New: `so only 7 Republican votes were counted.`

**9. Susie King Taylor is not introduced.** A student is never told that she was Black or had been enslaved. sources-89.md.
- Old: `She remembers a Black Union regiment,`
- New: `Taylor, a Black woman born into slavery in Georgia, remembers a Black Union regiment,`

**10. The group 3 second try never says who the Klan attacked.** group-3.md.
- Old: `*The people aforesaid*, the people named earlier, who were being kept from their rights.`
- New: `*The people aforesaid*, the people named earlier, who were being kept from their rights. Most were Black.`
- key.md, old: `The Klan wanted to scare people out of their rights.` New: `The Klan wanted to scare Black people out of their rights.`

**11. Lincoln's sentence on sending Black people away is cut, and students hear of it only if they ask.** Nobody can ask about a cut that
they cannot see. Source L stops in the middle of that sentence. The same proclamation also warned of freedom on January 1, so a
well-read student may say that his aims had already moved. key.md, item 3, For you.
- Old: `If a student asks, tell the whole class about both on day 90.`
- New: `Tell the whole class about both on day 90. Give full credit to a student who already knows that the September proclamation warned of freedom on January 1, 1863.`

**12. The family note is softer than the test.** family.md.
- Old: `Two questions are about how Reconstruction ended, so they mention violence against Black voters.`
- New: `Two questions are about how Reconstruction ended. They name the killing of Black men at Colfax, Louisiana, in 1873, and violence against Black voters.`
- Old: `may ask for one, and it is worth the same.` New: `may ask for one that names no killing, and it is worth the same.`

**13. Harmful claims in item 7 and the essays.** The guard about "unfit" lawmakers is on s05-W92 only, and the marks come from items 7 and 9 to 12. key.md.
- Item 7, add after Letters: `Do not accept Black voters or lawmakers being unfit as a cause, or Colfax as an even fight.`
- Items 9 to 12, add to the first paragraph: `An essay that puts states' rights in place of slavery, or says that Reconstruction ended because Black voters or lawmakers were unfit, does not meet item 12.`

**14. The high estimate.** Source R2 prints "about 150," but the key allows only 62 or 62 to 80. key.md, item 7.
- Old: `with at least 62 killed or the range of 62 to 80.`
- New: `with at least 62 killed or the range of 62 to 80. Accept “up to about 150” if the student calls it another estimate.` The same words go in items.csv, s05-E7.

**15. The letter is not private.** It is on the front of the test, helpers hand the tests out, and the board ties each letter to a table.
- d089.md, old: `and write it on the front.` New: `and write it inside, at the top of side 2.` (key.md has the same words.)
- d090.md, old: `helpers hand back day 89's assessment,` New: `you hand back day 89's assessment, folded, while helpers hand back`
- d090.md, old: `“A letter names one idea to work on. It is private.”` New: `“A letter names one idea to work on. Every group repairs or sharpens something. You do not have to show yours.”`

**16. Do not press a blank item 7.** d089.md.
- Old: `If an answer is blank, point to it and say, “You have time to try this one.”`
- New: `If an answer is blank, point to it and say, “You have time to try this one.” If it is item 7, put the other item 7 beside it instead.`

**17. The three-fifths rule.** Before the war, House seats also counted three-fifths of the enslaved people, which gave slave states more
seats. A student may say so. key.md, item 1, add: `Accept, and praise, a student who adds that slave states also got House seats for three-fifths of the people they enslaved.`

**18. "Racial violence" does not say whose.** items.csv, s05-E7, and part-b-89.md.
- Old: `Explain how racial violence and federal choices` New: `Explain how white supremacist violence and federal choices`
- Source R2, old: `In parts of the South, Black voters had been threatened.` New: `In parts of the South, white supremacists had threatened and attacked Black voters.`

**19. Slavery's growth with no people in it.** key.md, s05-P92-2 table.
- Old: `Slavery spread west.` New: `Enslavers forced many enslaved people west, away from their families.`

**20. At home has no other item.** d089.md, At home, add to the first line: `Item 7 names a mass killing. Offer the other item 7 first if you wish.`

**21. The Confederacy as "a country."** group-2.md, step 3.
- Old: `A country sells cotton and depends on enslaved workers.` New: `The Confederacy sells cotton and depends on enslaved workers.`

**22. "In every part of this check."** Items 1 and 4 have no Black person acting. opener.md.
- Old: `Black people act in every part of this check:` New: `Black people act throughout this check:`

## Checked and right

- **Cause.** Items 1 and 2, group 1, second try 1 and P92-1 keep slavery at the center. "The election only set off a conflict" is the model.
- **Actors.** Gooding, Taylor, Davis, Bruce, Revels and Rice are named. Item 3 scores what Black people did, and "Victory alone freed people" is an error.
- **Quotations.** Lincoln, Gooding, Taylor (two), Hayes, Cruikshank, Chase and Sumner, Davis, Grant (two), Bruce and Revels (two) match the sources opened.
- **Facts.** The Yazoo figures (2,427 and 7), Ames's request, 62 to 80, New Orleans as an exception and Maryland's date all match.
- **Colfax.** Named as killing by white supremacists, with a range and who counted. No wound, no picture, no "riot."
- **The bargain.** "One deal explains everything" is an error (R). No key tells a deal as fact.
- **No role play.** Group 2 asks what was true in law in four places. It does not ask a student to be the person.
- **Group names.** They name an idea, never a level. The sheets do not blame.
- **Raising a hand.** Students also raise a hand to have words read, so the signal does not mark anyone, if the paper is handed over quietly.
- **Two Black senators.** The opener says that neither speaks for all Black people. That is the right frame.
- **Family history.** No task asks for it, and the family note says so.
- **Homestead Act.** The model counterclaim names Native nations and their loss as fact.

## Could not settle

- **Four copies of the other item 7** may be too few once students know what it is for. Eight would be safer. No source settles it.
- **Not checked:** the Democratic win of the legislature at its cited page (it did not open), Davis's draft law, the Homestead facts and the Rice letter.
- **Refused, left alone, browser check:** Learning for Justice, Facing History and Mississippi Today.
- None of this needs Cory. It does not change what the grade teaches.
