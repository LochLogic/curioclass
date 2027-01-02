# Sensitivity read: US History I, section 9.1 (days 140 to 143), 2027-01-01

Agent read by docs/pipeline/briefs/sensitivity-read.md. The reader had not written or read these lessons before. Read: docs/courses/us-history-i/u09-1.md, all 19 files in courses/us-history-i/u09-1, this section's rows in items.csv (wrongs.csv has no rows for it), the unit plan's background lines, and the nine 9.2 folios to see what comes later.

Order, stated plainly: two rounds of searches and source pages came before the lessons were opened. More sources were fetched afterwards to check facts. The first lines of the 9.2 report (its source list and first two fixes) were opened for the form after the findings were settled but before this file was written.

## Verdict

**Pass with fixes.** The section omits slurs, calls racial rankings false, names opponents' racism, labels invented cases, never asks a student to speak for a people, and holds no role play. Six points must be fixed. They share one cause: the student sheets use soft or passive words exactly where someone was harmed or resisted, so Alaska Native, CHamoru, Cuban, Black West Indian and Panamanian people nearly vanish from the page students hold.

## What I studied

"Passage" means original words were seen. "Summary" means seen only through a reading tool or search result.

Community voices:

1. Sealaska Heritage Institute, Treaty of Cession, grade 7, https://sealaskaheritage.org/wp-content/uploads/2024/04/SHI-Alaska-Education-Social-Studies-Grade-7-Unit-2_Treaty-of-Cession.pdf (passage). Tlingit clan leaders complained to the US Treasury in 1869 that Alaska was sold without their consent. The US Army bombarded Tlingit villages that year.
2. Sealaska Heritage Institute, grade 8 appendices, https://sealaskaheritage.org/wp-content/uploads/2024/04/SHI-Alaska-Education-Social-Studies-Grade-8_Appendices.pdf (passage). Article III kept "uncivilized native tribes" out of the promised citizenship rights. Who counted was unclear, so "many" is safer than "all".
3. Alutiiq Museum, https://alutiiqmuseum.org/alutiiq-people/history/ (summary). Alutiiq/Sugpiaq people have lived around Kodiak for over 7,800 years and do today.
4. Noenoe K. Silva, The 1897 Petitions Protesting Annexation, https://libweb.hawaii.edu/digicoll/annexation/petition/pet-intro.php (summary). Over 21,000 signatures from a Native population under 40,000. Support in the Senate fell from 58 to 46, and the treaty failed. She writes Kanaka Maoli.
5. University of Hawaiʻi at Mānoa Library, Kūʻē petitions, https://guides.library.manoa.hawaii.edu/kuepetitions (summary). Names the organizing groups and leaders, and calls the annexation illegal. Not every source uses that word.
6. ʻIolani Palace, https://www.iolanipalace.org/history/ (summary). Names the Committee of Safety and the American minister. It does not mention troops.
7. Guampedia, https://www.guampedia.com/spanish-american-war/, https://www.guampedia.com/1901-petition and https://www.guampedia.com/about-guampedia/, and Guam Museum Foundation, https://www.guammuseumfoundation.org/1901-petition-permanent-government-for-the-island-of-guam/ (summaries). CHamorus were not consulted in 1898. Thirty-two leaders petitioned Congress against military rule in December 1901. Guampedia calls itself a community project on CHamoru history. Both "CHamoru" and "Chamorro" appear.
8. National Historical Commission of the Philippines, https://memory.nhcp.gov.ph/articles/1899-manifesto-asserting-independence-a-document-that-hinted-a-brewing-conflict/ (summary). Independence was "recently won", and the manifesto protested US intrusion.
9. Ambeth Ocampo on the war's names, reported by Vera Files, https://verafiles.org/articles/ambeth-ocampos-appreciation-for-useless-information-and-the-philippine-american-war (search summary). "War" means nations fighting. "Insurrection" denies that.
10. Enciclopedia PR, https://enciclopediapr.org/content/tratado-de-paris-entre-estados-unidos-y-espana/ (summary). No one from the invaded territories took part in the treaty. Requests for a vote were ignored.
11. Central University of Las Villas, Cuba, journal Islas, https://islas.uclv.edu.cu/index.php/islas/article/download/675/622/1224 (passage, in part). Juan Gualberto Gómez and others opposed the Platt Amendment, and some opponents of his mocked him with racist words.
12. Marixa Lasso, Panamanian historian, in La Estrella de Panamá, http://www.laestrella.com.pa/articulo/LE1831 (summary), and a review of her book, https://www.redalyc.org/journal/1271/127164235018/127164235018.pdf (passage, in part). The canal authorities emptied the zone's towns between 1912 and 1915. Lasso calls this a political choice that building the canal did not require.
13. An Island Luminous, Haiti 1915 to 1934, https://islandluminous.fiu.edu/8.html (summary). Forced road labor, Charlemagne Péralte's army and the Union Patriotique.
14. Mexican government history of April 21, 1914, https://www.gob.mx/cms/uploads/attachment/file/818547/Rese_a_hist_rica_del_21_de_abril.pdf (passage). Names the cadets and officers who died defending Veracruz.

Federal records and guides:

15. Public Law 103-150, https://www.congress.gov/103/statute/STATUTE-107/STATUTE-107-Pg1510.pdf (passage). The US minister "conspired" with non-Hawaiian residents, and US naval forces landed to intimidate Queen Liliʻuokalani.
16. National Archives: the petition lesson, https://www.archives.gov/education/lessons/hawaii-petition, the canal payrolls, https://www.archives.gov/publications/prologue/1997/summer/panama-canal, and the Platt Amendment, https://www.archives.gov/milestone-documents/platt-amendment (summaries).
17. State Department historians on the Philippine war, https://history.state.gov/milestones/1899-1913/war (summary), and US House history of Puerto Rico, https://history.house.gov/exhibitions-and-publications/haic/historical-essays/foreign-domestic/puerto-rico/ (summary).
18. Library of Congress on Veracruz, https://www.loc.gov/exhibits/mexican-revolution-and-the-united-states/wilson-to-veracruz.html, and on the pursuit of Villa (summaries).
19. National Association of Hispanic Journalists handbook, 2026, https://nahj.org/wp-content/uploads/2026/05/NAHJ_CulturalCompetenceHandbook2026.pdf (passage, searched). People born in Puerto Rico are US citizens at birth. I found no advice on "territory" or "colony".

Common errors these sources warn about: a sale or treaty told as if nobody lived there; the overthrow told with no US role; "insurrection" as a neutral word; Guam as a coal stop; the canal as an empty jungle conquered by US engineers.

## Must fix

Word changes use `words()` in scripts/lesson.py, which skips numerals.

### 1. Day 140: the overthrow hides who was overthrown and who did it

- survey.md now: "In 1893 the Committee of Safety overthrew the monarchy with support from the American minister."
- **Replace with:** "In 1893 non-Native businessmen overthrew Queen Liliʻuokalani with support from the US minister and Marines." (0 words)
- d140.md, Together, now: "In 1893 the Committee of Safety overthrew the monarchy with the American minister’s support."
- **Replace with:** "In 1893 non-Native businessmen overthrew Queen Liliʻuokalani with US diplomatic and Marine support." (1 fewer)
- items.csv s09-P140-3, in answer, steps and samples: "the monarchy was overthrown in 1893" becomes "non-Native businessmen overthrew Queen Liliʻuokalani in 1893".

Why: no page in the section names the Queen. "Committee of Safety" sounds like a local public body, and no page says US Marines landed. The National Archives and Public Law 103-150 state both plainly.

### 2. Day 140: the petition has no size and no effect

- survey.md now: "In 1897 Native Hawaiians organized a petition asking officials to reject annexation."
- **Replace with:** "In 1897 more than 21,000 Native Hawaiians signed a petition asking officials to reject annexation." (2 more)
- d140.md, Together, now: "Noenoe Silva describes the 1897 organizing. Congress acted in 1898."
- **Replace with:** "Noenoe Silva credits the 1897 organizing with defeating a treaty. Congress acted in 1898." (4 more)
- To pay for it, d140.md, Together: "Do not name who acted or order the steps yet." becomes "Do not name actors or order steps yet." (2 fewer)

Why: over half the Native Hawaiian population signed. Without the number, the exit answer "rules out unanimous consent" reads as if a few people objected.

### 3. Day 140: Article III is softened and no Alaska Native person objects

- survey.md now: "Article III treated residents differently under the new rule."
- **Replace with:** "Article III denied citizenship rights to many Alaska Native peoples. In 1869 Tlingit leaders protested the sale." (7 more)

Why: "treated residents differently" hides who was shut out. Hawaiʻi has organizers, while Alaska has only people living there. Tlingit leaders are on the day 143 menu, but only students who choose Alaska meet them. The source is already in the ledger (U9-seal). The questions and keys still work.

### 4. Day 141: Guam has coal and no CHamoru people

- islands.md now: "Guampedia’s CHamoru history project describes naval orders letting a captain use any coal found at Guam."
- **Replace with:** "US naval orders let a captain use coal found at Guam (Guampedia). In 1901 CHamoru leaders petitioned against military rule." (3 more)
- items.csv s09-P141-4, in answer, steps and samples: "naval officers deciding about coal" becomes "CHamoru leaders petitioning against military rule". Keep the old answer as also accepted.
- d142.md, Warm-up: "check for Muñoz Rivera and Filipino forces" becomes "check for CHamoru leaders, Muñoz Rivera and Filipino forces". (2 more)
- sources.csv: add the Guam Museum Foundation page on the 1901 petition.

Why: the table asks whose choices mattered, and the key answers for Guam with US officers.

### 5. Day 141: the scale of Filipino civilian deaths is missing

- islands.md now: "Combatants died. Violence, famine and disease killed civilians."
- **Replace with:** "Combatants died. Violence, famine and disease killed as many as 200,000 Filipino civilians." (4 more)

Why: the cited State Department page gives this figure, and the plan asks for the deaths to be named. Only students who choose the Philippines see it later.

**Room on islands.md for fixes 4 and 5** (7 more, 8 fewer):

- "West-to-east strips, placed by modern capitals for orientation only." becomes "Strips run west to east." (4 fewer)
- "Article V of their treaty required" becomes "Their treaty’s Article V required" (1 fewer)
- "feared the loss of home rule" becomes "feared losing home rule" (2 fewer)
- Delete the opening word "Summaries." (1 fewer)

### 6. Day 142: Cuba and the canal hide force, race and removal

- policies.md now: "Platt conditions allowed intervention and sites for naval bases."
- **Replace with:** "To end it, Cuba had to accept Platt conditions allowing US intervention and naval bases." (6 more)
- policies.md now: "The 1904 to 1914 project affected existing communities. Workers from several countries faced separate pay rolls and unequal housing."
- **Replace with:** "The 1904 to 1914 project relied on Black West Indian workers. A separate payroll gave them less pay and worse housing. From 1912 US officials forced thousands of residents out (Marixa Lasso)." (12 more)
- d142.md, Together: "Identify residents and builders from several countries." becomes "Name the West Indian builders and the residents forced out." (3 more)
- key.md, row 3: "Residents also had interests in land use." becomes "Residents were forced from their towns."
- items.csv s09-P142-3: "Underline the workers on different payrolls." becomes "Underline the Black West Indian workers."
- items.csv s09-P142-5: "Include workers from several countries and their unequal conditions. Acknowledge existing communities where relevant." becomes "Include the West Indian workers, their unequal pay and housing, and the residents forced out."
- sources.csv: add Lasso, Erased, 2019.

Why: the payrolls were a color line, and "affected existing communities" stands in for emptying whole towns. Congress made Cuba's acceptance the price of ending the occupation.

### Length after the must-fixes

| Sheet or page | Now | After |
|---|---|---|
| survey.md, day 140 | 188 | 197 |
| islands.md, day 141 | 243 | 242 |
| policies.md, day 142 | 248 | 266 |
| d140.md teacher page | one spare | 1 more word, fits |
| d141.md teacher page | one spare | unchanged |

Counting everything, including the displayed student page, day 140 goes from 409 to about 418 and day 142 from 409 to about 427. Day 141 was already counted at 465 that way and falls by one. What its students read alone stays near 300.

## Should fix

1. **islands.md, China.** "Its hostility cannot represent all Chinese people." becomes "It cannot speak for all Chinese people." (0 words). The only Chinese voice on the sheet is labeled hostile, with no cause given.
2. **islands.md, Cuba.** "Spain gave up Cuba, and the US occupied it." becomes "Cubans had fought for independence. Spain gave up Cuba, and the US occupied it." (5 more). The key expects "Cubans seeking independence", but only the teacher says it.
3. **policies.md, Veracruz.** "invaded and occupied Veracruz." becomes "invaded and occupied Veracruz, killing over 150 Mexicans." (3 more). Folio 9 already gives this figure. The Library of Congress page quotes a newspaper's 150.
4. **policies.md, Mexico.** "Defend a Mexican leader’s own aim with a detail." becomes "Explain a Mexican leader’s own aim with a detail." (0 words). Change "Defend" in s09-P142-4 too. Huerta took power in a coup and Villa raided a town, so no student should have to defend them.
5. **items.csv s09-X140.** "but organized opposition rules out unanimous consent" becomes "but the petition shows wide organized opposition, not consent". Match the plan's E140 line. This changes a key, so it needs a key check.
6. **d140.md and opener.md.** "Native Hawaiian councils work in Hawaiʻi today." becomes "Native Hawaiians still organize in Hawaiʻi today." (0 words). The source is a set of university councils, and the line sounds like a government.
7. **d142.md, Teach.** After "Dominican officials still negotiated who would make appointments." add "US forces later occupied Haiti from 1915 to 1934, and Haitians resisted." (10 more). See the first open point below.

## Facts checked and sound

- Alaska 1867; the 1898 joint resolution; the 1993 apology.
- Article IX leaving political status to Congress, and the three cessions kept apart from Cuba.
- Muñoz Rivera's home rule concern, and Iglesias as interpreter for US forces.
- The Kawit proclamation and the January 5, 1899 manifesto, kept apart and in order.
- Platt dates and the 1906 to 1909 occupation.
- Veracruz 1914 called an invasion, and Carranza's two aims in 1916.
- Philippine independence "recognized", not "granted". CHamoru, Hawaiʻi and Liliʻuokalani are spelled as their communities spell them.

## Could not settle

- **Haiti appears nowhere in 9.1.** The state standard lines for this section do not name it, so this is a gap and not an error. The lead decides whether should-fix 7 goes in.
- **How many people were removed from the canal zone.** Publisher and press summaries say about 40,000. I could not open a page that shows it, so the fix says "thousands".
- **Nicaragua.** I did not find a Nicaraguan community source, and the State Department page I read does not mention US troops there. Folio 8 credits the troops to Taft's December 1912 message, which I did not open.

## Browser checks

- https://opinion.inquirer.net/141215/the-many-names-for-war (refused, 403)
- https://1898exhibition.si.edu/node/175 (refused, 403), and node/217 on the same site, which day 141 relies on (not tried)
- https://www.prensa.com/impresa/panorama/historia-contada-Canal-Panama_0_5280221992.html (refused, 403)
- https://www.hup.harvard.edu/books/9780674984448 (came back empty)

No worktree file was changed, no git was run and no other agent was started.
