# Sensitivity read: US History I, section 5.3 (days 83 to 88), 2026-12-23

Agent read by docs/pipeline/briefs/sensitivity-read.md. The reader had not seen the work written. Read: docs/courses/us-history-i/u05-3.md,
every file in courses/us-history-i/u05-3, the item, error, wrong-answer and source rows of those days, and the lines
of s05.md that the section's first draft changed. Nothing but this report was edited.

One difference from the brief's order: the reader opened the pages first, and then studied before judging.

## Verdict

**Pass with fixes.** Slavery is named as the cause, Black people act and speak throughout, Klan terror and Colfax are
called white supremacist violence, the orders of 1877 stay apart from the bargain, and Dunning is never offered as a
view to weigh. Three points are FIRM: the day 87 key can give full marks to an answer that keeps Rhodes's racist
judgment, day 87 has students read aloud a word that the opener says they read silently, and one number on the Klan
cases does not match its source.

## What I studied

"Search only" means that I saw a search summary and did not open the page.

Black voices and institutions:

1. Equal Justice Initiative, Reconstruction in America, https://eji.org/report/reconstruction-in-america/ (introduction).
   Nearly 2,000 documented lynchings from 1865 to 1876; attackers were often celebrated and not held to account.
2. Testimony of Elias Hill and Hampton Hicklin, 1871, https://archive.org/details/reportofjointsel05unit . Both men named
   what the Klan wanted. Hicklin kept reporting to the sheriff, and was whipped for it. His wife was whipped too.
3. Convention of the colored people of Virginia, 1865, https://omeka.coloredconventions.org/items/show/272 .
4. Garrison Frazier, https://freedmen.umd.edu/savmtg.htm ; Jane Kamper, https://freedmen.umd.edu/Kamper.html ; the Edisto
   Island petitions, https://freedmen.umd.edu/Edisto%20petitions.htm .
5. W. E. B. Du Bois, 1910, https://archive.org/details/jstor-1836959 . Grants real faults and answers from the record.
6. Alrutheus A. Taylor, 1924, https://archive.org/details/negroinsouthcaro00tayl . Says that the older histories were
   written to prove Black people unfit for government and to justify the intimidation used against them.
7. The Colfax memorial, with the Rev. Avery Hamilton, a descendant,
   https://heartoflouisiana.com/colfax-massacre-memorial/ and
   https://www.nbcnews.com/news/nbcblk/colfax-massacre-monument-150th-anniversary-ceremony-rcna79151 . The names matter to
   descendants. The old sign came down in 2021. The 2023 memorial lists 57 of the dead.

Scholarship, records and teaching guides:

8. Ballantyne and Lane, 2026, https://www.journalofthecivilwarera.org/2026/07/how-many-died-in-the-colfax-massacre/ , and its
   list of names. 62 to 80 killed. The article sets out to name the dead. It says that white supremacist nostalgia
   helped to spread the larger numbers.
9. Barber and Crawford, 2021, on the removal of the sign (May 15, 2021),
   http://journalofthecivilwarera.org/2021/07/removing-the-white-supremacy-marker-at-colfax-louisiana-a-2021-success-story/ .
10. Downs and Masur, National Park Service, 2017 (the theme study the section uses): Colfax, convict leasing, the
    Bureau's 900 agents, 2,000 local officeholders, and the Dunning school.
11. Grant's message of January 13, 1875, https://www.presidency.ucsb.edu/node/204094 .
12. Federal Judicial Center on the Klan trials,
    https://www.fjc.gov/history/spotlight-judicial-history/ku-klux-klan-trials-1871-1872 .
13. Hayes Library on 1876, https://www.rbhayes.org/hayes/frequently-asked-questions-on-the-1876-election/ .
14. Dunning, 1907, and Rhodes, 1906, at the addresses in sources.csv, read around each quotation.
15. Zinn Education Project, https://www.zinnedproject.org/campaigns/teach-reconstruction . Teach it from the bottom up, and
    go past "success or failure" to who ended it.
16. Search only: a historical marker and other pages on Elias Hill's move to Liberia.

Errors to watch for: "riot" and "race war"; Reconstruction as something done for Black people; the dead as a number only;
"corrupt" or "ignorant" lawmakers taken from the old books; the 13th Amendment with no exception; "all the troops left."

Where people disagree: the number killed at Colfax; how far a bargain mattered in 1877; whether "failed" is a fair word.

## FIRM

**1. The day 87 key gives full marks to a student who keeps Rhodes's racist judgment.**
The exit asks whether the student's judgment of Rhodes's account "changes or holds." The key wants only "a judgment with a
reason," and tells the teacher to accept that Miller was defending his own side. So this answer earns all four ticks:
"Rhodes used Pike and Taylor used journals. Were the lawmakers able? Miller lists schools, but he was one of them, so I
still think that they were ignorant." Keep the question. Change the key.

- File: data/plans/us-history-i/items.csv, s05-X87, answer (then key.md, s05-X87, and the E87 line that is generated in u05-3.md).
  - Old: `Accept that Miller was defending his own side, if the answer still uses what he says.`
  - New: `Accept that Miller was defending his own side, if the answer still uses what he says. "Holds" is right only for a student who already doubted Rhodes. Do not accept an answer that says these lawmakers were ignorant or unfit, or that calls Pike's insult and Miller's list two equal views.`
- Same row, steps, and "Look for" in key.md.
  - Old: `a judgment of Rhodes's account, with a reason`
  - New: `a judgment that doubts Rhodes's account, with a reason from the sources`
- File: d087.md, after class.
  - Old: `and gives a judgment with a reason.`
  - New: `and gives a reason to doubt Rhodes's account. An answer that calls the lawmakers ignorant or unfit is **Not yet**. Talk with that student alone.`

**2. Day 87 has students read aloud a word that the opener says they read silently.**
opener.md says of "colored" and "negro," "Students read those words silently." On day 87 partners read the packet aloud, and
Source Q begins, "The colored people of Virginia." Nobody tells the students what to say.

- File: d087.md, Partners.
  - Old: `Read Source S to the class yourself.`
  - New: `Before they start, say, “Source Q uses an old word for Black people. Say ‘Black’ when you read it aloud.” Read Source S to the class yourself.`

**3. The number of Klan cases left waiting does not match its source.** The Federal Judicial Center, the source that
sources.csv gives for these trials, says that 1,188 cases remained after November 1872.

- File: sources-86.md, "What the federal government did."
  - Old: `But the effort soon stopped, and more than 1,200 cases were still waiting at the end of 1872.`
  - New: `But the effort soon stopped, and 1,188 cases were still waiting late in 1872.`

## SOFT

The first six matter most.

**4. No one who died at Colfax is named.** The opener says that the dead are people, but the sheet gives only numbers. Its own
source for the numbers was written to name them. I would do this one with the FIRM points. sources-86.md, the Colfax paragraph.
- Old: `That night they killed prisoners. At most three white men died.`
- New: `That night they killed prisoners. Among the dead were Alexander Tillman, 30, Mack Brown, 63, and Shadrick Johnson, 17. At most three white men died.`
- Why: all three are on the list that Ballantyne and Lane give with high confidence. If room is short, cut elsewhere.

**5. The sheet leaves the 1951 sign standing.** sources-86.md, under Table 1.
- Old: `Other writers still give numbers up to about 150.`
- New: `Other writers still give numbers up to about 150. The sign came down in 2021. In 2023 the town got a memorial that names 57 of the dead.`

**6. A student who steps out on day 86 has no way to finish.** The exit scores Klan terror and Colfax. d086.md, Exit ticket. Add after `then you collect the tickets.`:
`A student who passed or stepped out may answer only the parts on Hayes's order and the deal, today or later, with no loss.`

**7. Day 87 has no warning of its own.** It prints a racist claim and an insult to Black lawmakers. opener.md, Care for students. Add:
`**Say before day 87** that two of the historians wrote racist things about Black people, and that we read them to see how a false story spread. On the exit slip, read Pike's words flatly and say, "That is an insult, not a finding."`

**8. The teacher gets no help with the exception clause.** Some students have family in prison. opener.md, Amendments.
- Old: `The 13th (1865) ended slavery "except as a punishment for crime."`
- New: `The 13th (1865) ended slavery "except as a punishment for crime." Those words are still in the Constitution. Some students may have family in prison. Teach the clause as law and history, and ask no one about it.`

**9. "Forced work" sounds milder than it was.** sources-85.md, "What came of the exception."
- Old: `Police and courts were used to press Black people into this work.`
- New: `Police and courts were used to press Black people into this work. Most leased prisoners were Black, and they lived in inhumane conditions.`
- Why: the theme study says both, in the pages already used.

**10. An enslaver's loss of "property" is paired with Frazier's words as if the two were alike.** d083.md, If you have time.
- Old: `The man who spoke about Vicksburg and Garrison Frazier both talk about property and loss. How does each one use the idea?`
- New: `The man who spoke about Vicksburg called people property. How does Garrison Frazier's answer show that he was wrong?`

**11. The teacher needs exact words for one line of Source A.** "Say Black" does not fit "property in the negro." d083.md, Teach, step 1.
- Old: `Say “Black” where the source uses an older word.`
- New: `Read the older word as “Black people,” so the line is “your property in Black people.”`

**12. Students are never told why the old words are there.** sources-83.md, under the title. Add:
`Old sources say "negro" and "colored." We print the words as they were written. We say "Black."`

**13. Dunning is quoted unevenly.** He also warned readers about the three white women's memoirs. A list that shows only his doubt of the Black writer is the fault this day teaches. sources-87.md.
- Old: `memoirs by white Southerners, three of them women from slaveholding families`
- New: `memoirs by white Southerners, three of them women from slaveholding families; he warned readers not to take these three "too seriously"`

**14. A student may say that the men at Colfax were armed.** opener.md, after "The dead at Colfax are people." Add:
`Some of the defenders had guns, and they had dug a trench. Say so if asked. It does not change what was done to men who ran and to prisoners.`

**15. Nobody is shown removing Robert Elliott from office.** exit-85.md.
- Old: `and was forced from office in May 1877.`
- New: `and the new Democratic state government forced him out in May 1877.`

**16. "Failed" hides who took the land back.** items.csv, s05-P88-2, first sample, and key.md.
- Old: `most freedpeople never got land.`
- New: `most freedpeople never got land, because President Johnson ordered it given back.`

**17. The essay 2 key does not name the harmful answer.** s05.md does (error G). items.csv, s05-W88, answer, and key.md. Add at the end:
`Do not accept a claim that Reconstruction ended because Black voters or lawmakers were unfit. Faults in a government may be used, with evidence.`

**18. Elias Hill's story stops too soon.** sources-86.md.
- Old: `He made plans to move to Liberia, in Africa.`
- New: `Later in 1871 he left for Liberia, in Africa, with many of his neighbors.`
- Why: search only. Open a source before printing. Counts of the group differ, so give none.

**19. Party names, and a student with a painful family link.** opener.md, Care for students. Add:
`**Parties.** The Republicans and Democrats of the 1870s are not today's parties. Say so once. **Family.** If a student says that an ancestor was an enslaver or a Klansman, say, "You are not to blame for what he did. We study what happened." Ask nothing more.`

**20. The family note.** family.md.
- Old: `Your student finishes one essay, on why the war came,` New: `Your student finishes one essay, on why the war came, with slavery at the center,`
- Old: `If your family has its own stories of this time, your student is welcome to share them, and just as welcome not to.` New: `No student will be asked to share family history.`
- Add after `at any time.`: `That lesson is day 86. On day 87 we read two old histories that said racist things, and we study why they were wrong.`
- Why: the invitation is kind, but it can put a child on the spot. No task asks for family history.

## Checked and right

- **Cause.** The opener, day 84's key and Second try 83 all keep slavery at the center. "Lincoln's election caused the war" and "states' rights" are marked down.
- **Main actors.** Frazier, Kamper, Bram, Moultrie, Sampson, Moore, Turner, Hill, Hicklin, Miller, Du Bois, Taylor and the Virginia delegates are named or quoted. The key asks who built, who paid and who taught.
- **Names on the student's page.** "Had been enslaved" is used of people. "They never were" answers "property" on the sheet itself.
- **Quotations.** Frazier, Kamper, Edisto and Howard's answer, Schurz (three), Moore, Turner, Graham, the Florida and Maryland
  school lines, burned schoolhouses, Hill, Hicklin, Hayes (two orders), Woods, Grant, Dunning (two), Rhodes's Pike line, Taylor, Du Bois (three),
  Miller, the Virginia convention, and Downs and Masur on the Dunning school all match the sources I opened. The cuts are fair.
- **Colfax.** About 140 attackers, former Confederate officers, prisoners shot after dark, three convictions thrown out in
  1876, and all five counts match. No wound is described. "Colfax was a fair fight" is an error in the key.
- **Klan.** Hill's six attackers, Hicklin's seven visits, more than 600 held and the mostly Black grand jury match. Hicklin
  was beaten himself, so the sample answer is true.
- **1877.** "Troops left two statehouses for camps nearby" is what the orders say. Woodward and Peskin are given as argument.
- **Dunning.** Named as racist and false before any work begins. "Two views, so both are right" is marked wrong.
- **No role play.** No task asks a student to play, defend or imagine an enslaver, a Klansman or a victim. The care note says not to look at Black students or ask how it feels.
- **s05.md.** The new Colfax range, the bargain kept apart from the order, and Du Bois in place of an unread book are all sound.

## Could not settle

- **Black women after day 83.** Kamper is the only Black woman quoted, and every officeholder is a man. A Black woman teacher from a Bureau report would mend this. I did not find one to propose.
- **Not checked:** the census figures, the debt table, the railroad report, noon on April 10, Miller as one of six delegates, the table of officeholders apart from Gibbs.
- **Refused, left alone, browser check:** the Southern Poverty Law Center's pages (its teaching framework and its Colfax story), Smithsonian Magazine, and the Historical Marker Database page on Hill.
- None of this needs Cory. It does not change what the grade teaches.
