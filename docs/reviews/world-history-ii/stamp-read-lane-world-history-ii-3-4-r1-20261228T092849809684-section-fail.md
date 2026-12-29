STATUS: FAIL
Line: section world-history-ii 3.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, opener, both source sheets and both evidence slips against the unit plan, course timing rules, relevant ledger rows and day pages. The section has one substantial gap in the work available to students outside the day 34 repair group. The gap survives the shorter schedule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-4.md:86, sources-34.md:20, d034.md:58-60 | FIRM | one-adult | The teacher spends 300 seconds with the E33 group. The two art histories and movement note together contain only 43 words. Allow 15 seconds to open the panel, 45 to read, 30 to underline the two interests and 60 to compare the movement note. That is 150 seconds, leaving 150 seconds without assigned work for a student outside the group who finishes at that pace. The drawing and paragraph are expressly reserved for the following ten minutes. This breaks the two-minute limit on idle time and lessons.txt 25 and 59. Dropping Partners leaves the same gap. | In the plan and day, give the other students two minutes to read and mark the panel and three minutes to write two evidence notes in their notebooks, one for each artist, distinguishing each artist's interest from the broader movement claim. Have early finishers check each note against the caption. Read the movement note aloud when the group returns. Keep the following ten minutes for the original arrangement and maker paragraph. |

Counts: 1 FIRM, 0 SOFT.

Data fixes for the lead: none for the section finding.

For the layer above: none.

For the layers below: Both day pages underestimate the opening scan. Day 35 also undercounts the two marks checked during Together. See the days report.

Checked / not checked:

- Walked the 50-minute and 45-minute schedules for 30 students with one adult. The shorter year does not combine these days. The course has no once-a-week route.
- Checked the five-minute repairs, simultaneous pairs, private returns, separate supervised support, marking allowances and availability of the referenced paper pieces.
- Checked the course shape with `dayshape.py shape`. Mechanical reports, question quality, historical source verification and hand-off completeness belong to the other readers.
- Timing estimates are walkthrough estimates using the brief's rates and the supplied pages. No classroom trial or outside source was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan and the relevant course and data records. The questions address the intended historical ideas, but the exhibition supplies two relationships students are supposed to establish, both exit keys require details their prompts leave implicit, and the literary teaching sequence gives students the answers to the subsequent comparison. Two gallery claims also need correction or source support. The section needs another contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-4.md:31-37`, `e34.md:10` | FIRM | key | E34 pairs Japanese prints with the off-center impressionist scene and African sculpture with the cubist planes. The key awards precisely those two connections. Since arrow labels are accepted, students can reproduce both pairings without identifying either influence themselves. This breaks `lessons.txt` rules 1 and 55. | Keep both paintings and both artistic sources in the unfamiliar exhibition. Describe the two paintings together, then list the two possible sources separately in a different order. Ask students to match each influence and explain the relevant visual change. Preserve both required links. |
| `u03-4.md:33-35`, `items.csv:170` | FIRM | key | X34 asks for changes in home life, but its required steps demand **both** furniture and food. An explanation of the chair's effect on furnishing a room answers the domestic part as written and still fails that criterion. Unit plan `s03.md:99` requires both. | Change the stem to “Use E34. Write one exhibit label explaining how the chair and food changed home life, how studying and displaying the vessel shaped public understanding, and how each artistic source influenced a painting. Include a question about the vessel’s origin.” Retain the full key. |
| `u03-4.md:41-43`, `items.csv:171` | FIRM | key | X35(a) asks how each selection complicates imperial heroism. “Marlow describes conquest as brute force rather than bravery” answers that question from the extract. The required steps also demand the possible defense through an ideal. The prompt never requests both sides of Marlow's position. This breaks `lessons.txt` rule 41. | Change (a) to “Using both of Marlow’s statements, explain how his account complicates a story of imperial heroism. How does Tagore’s choice of focus complicate that story?” Keep (b) and the existing substantive requirements. |
| `u03-4.md:106-108`, `d035.md:39-49`, `sources-35.md:25-29` | FIRM | key | Before P35-b and P35-e, the teacher identifies departing leaders and the threat to confidence in permanent power, then identifies business organizations and explains the loss of concern for others. Those are the acceptable evidence and contrast in `items.csv:232,235`. Students can mark the named examples and repeat the two interpretations. The model also uses the very poem available for independent work. This breaks `lessons.txt` rules 29 and 46. | Model selection and changed emphasis using a short, explicitly invented account unrelated to either literary selection. Read the two attributed selections with neutral vocabulary help. Have students mark and compare independently before discussing possible interpretations. Reserve worked interpretations of these passages until after students have written their own accounts. |
| `sources-34.md:12`, `sources.csv:151` | FIRM | content | The gallery identifies customers as the people who sent the porcelain models. R39, [China Then and Now](https://www.unm.edu/~toh/china/export-pottery.html), establishes that models were sent to Chinese potters to make European forms. It does not identify the sender. The gallery states as fact something P34-b should invite students to infer about demand. | Replace the first sentence with “Chinese porcelain workshops received models for unfamiliar European forms such as soup tureens.” Keep the question about what the models suggest about demand. |
| `u03-4.md:85`, `sources-34.md:16`, `ledger.csv:441` | FIRM | content | The student sheet states that archaeologists use find locations to investigate exchange. The ledger names the topic, but none of the day 34 source rows R39-R48 documents that method. R47 supports the Paris museum example. The method is historically sound, but its required source record is missing. | Add a day 34 source row for [Digging into Archaeology, chapter 11, artifact distribution and exchange](https://asccc-oeri.org/wp-content/uploads/2020/06/OERI-Archaeology_Final_4_29.pdf#page=113). Retain the original general explanation. Attribute the background source without adapting its text or activities. |
| `sources-35.md:12-19` | SOFT | content | The heading presents stanza two, but the last line removes the repeated warning and uses `[.]`, which does not clearly signal the omitted words. The repetition matters to a lesson about authors' choices. The [Kipling Society text](https://www.kiplingsociety.co.uk/poem/poems_recess.htm) confirms the repeated ending. | Restore the repeated words with appropriate punctuation, or label the passage an excerpt from stanza two and use an ellipsis for the omission. |
| `u03-4.md:107` | SOFT | content | The description compresses Tagore's everyday business example and his extension to whole peoples pursuing wealth and power into one statement. The [original paragraph](https://www.tagoreweb.in/Essays/nationalism-216/nationalism-in-india-2626) distinguishes those scales. The student sheet already makes the distinction. | Use “Read Tagore’s example of everyday organizations and his extension of the warning to whole peoples pursuing wealth and power.” |

Counts: 6 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s03-X34`, replace `stem` with the wording above and raise `version` from 1 to 2.
- `items.csv`, `s03-X35`, replace part (a) as above, retain part (b), and raise `version` from 2 to 3.
- `sources.csv`, add `s03-R74`, kind `document`, title `Digging into Archaeology`, authors `Amanda Wolcott Paskey and AnnMarie Beasley Cisneros`, date `2020`, citation `Digging into Archaeology, artifact distribution maps and exchange, p. 113`, URL as linked above, rights `paraphrase only. CC BY-NC 4.0 reference. No wording or exercise adapted.`, difficulty `Teacher background`, why `Find locations and exchange`, days `34`, use `background`, status `checked: 2026-12-28`, note `Distribution of finds compared with material sources can support investigation of exchange.`

For the layer above:

- `s03.md:99-100` carries the same under-specified exit questions. Clarify the domestic requirement and the requirement to use both of Marlow's statements there as well. Preserve the unit's full intended evidence. Retain the two artistic comparisons in G34 while withholding the matches students must establish.

For the layers below:

- Apply the X34, X35 and literary-model fixes to the corresponding day materials. Additional day-specific findings are recorded below.

Checked / not checked:

- Read `u03-4.md`, `s03.md`, both days, the opener, both source sheets, both exit evidence sheets, the relevant teacher guide, course requirements, ledger and assessment records.
- Verified export and food details against [R39](https://www.unm.edu/~toh/china/export-pottery.html), [R40](https://www.vam.ac.uk/articles/east-asian-lacquer-influence), [R41](https://www.vam.ac.uk/blog/fabric-of-india/guest-post-indian-chintz-a-legacy-of-luxury), [R43](https://www.nps.gov/articles/latinothemefood.htm) and the alternate [European maize history](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2021.683399/full).
- Checked the artistic and museum history against [R44](https://www.polamuseum.or.jp/en/exhibition/20230715c02/), [R46 and R47](https://webpages.cs.luc.edu/~dennis/106/15-Cubism-Abstraction.pdf), [R48](https://teachersinstitute.yale.edu/curriculum/units/1982/4/82.04.03.x.html), [African Influences in Modern Art](https://www.metmuseum.org/essays/african-influences-in-modern-art) and [Historical Origins of the Collections](https://www.quaibranly.fr/en/node/6826).
- Checked the literary selections against [Kipling](https://www.kiplingsociety.co.uk/poem/poems_recess.htm), [Tagore](https://www.tagoreweb.in/Essays/nationalism-216/nationalism-in-india-2626) and [Conrad, printed page 7](https://assets.cambridge.org/97811084/28897/excerpt/9781108428897_excerpt.pdf#page=7).
- Browser check remains for the original [R42](https://comptes-rendus.academie-sciences.fr/biologies/articles/en/10.1016/j.crvi.2010.12.015/), [R45](https://wheatoncollege.edu/news/matisses-sculpture/) and [R49](https://www.poetryfoundation.org/poems/46780/recessional) links. The alternate sources above supported the relevant facts.
- No historical finding rests on memory. Anticipated student errors are the plan's own predictions.
- No preprinted drawings or figure code occur in these pieces. The gallery provides drawing space.
- Mechanical checks, timing and handoff review were excluded by the assigned reader role.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages through day 37. The section preserves the two principal learning goals and the separation between practice and later assessment. Three FIRM findings remain in the promises about source selection, repair allocation and the gallery organizer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `s03.md:216`, `u03-4.md:84,124,134`, `sources-34.md:12` | FIRM | lost | The unit explicitly assigns Chinese export ewer 61.196 to day 34. The section retains its gloss and calls for the jug account, but its timed plan and actual gallery substitute soup tureens. The ewer remains an undelivered planned case in `ledger.csv:429,439`. The [museum account](https://www.metmuseum.org/essays/east-and-west-chinese-export-porcelain) identifies the ewer and separately explains the use of European models. | Restore the ewer to the orders panel and the eight-minute Teach part. Identify it as a Chinese porcelain pouring jug bearing Portuguese arms. Keep the general explanation of supplied models separate from the evidence about this particular jug. Carry the example and gloss into day 34 and record their use. |
| `u03-4.md:49,83,105,108`, `UNIT-PLAN.md:114`, `handbacks.csv:54-56` | FIRM | handoff | The general repair instruction uses a fixed threshold of ten misses and sends smaller needs to independent work. The binding threshold is more than a third of the class. The handback rows and opener require five minutes of private correction in the opening, with a group coached when fewer miss. For twelve students, five misses require a class model under the rule and receive the other treatment under line 49. | Replace line 49 with a five-minute opening correction for everyone, modeling one leading repair when more than a third miss and coaching the affected group otherwise. Put additional written contrasts and the targeted follow-up in the first five independent minutes. Retain the separate supervised retry. |
| `u03-4.md:61,85`, `ledger.csv:445`, `sources-34.md:18,26` | FIRM | lost | The plan promises a blank route through which a missing transfer can remain visibly open. The written ledger records a maker-to-custody-to-audience model. The gallery supplies a missing-step blank and separate maker, new use, evidence and question fields. There is no custody position in that route for students to leave open between the known endpoints. | Replace the organizer with linked fields for maker or origin, transfer or custody, and new user or audience. Keep evidence and question fields. Direct students to leave an undocumented transfer open and record what would establish it. Use this organizer in Together and preserve it in the accessible version. |
| `materials.csv:97`, `d037.md:16,49` | SOFT | handoff | The gallery row lists `used_days` as `34` but its note mentions using marked selections on day 37. The receiving page correctly names other materials and excludes this gallery. The note can suggest a second use that the day's list does not authorize. | Keep `used_days` as `34`. Replace the note with “sources-34.md. Keep by student number as unscored practice. Use fresh cultural records on day 37.” |
| `errors.csv:41`, `u03-4.md:57`, `d036.md:35` | SOFT | handoff | Error I's register records the earlier cartoon and source repairs on days 27 and 33, but omits the literary completeness repair promised for day 36. The receiving page actually supplies it, so the student has a repair. | Append the day 36 literary example and independent-claim check to the existing error I row's `example` and `if_many` cells. Preserve the earlier entries. |

Counts: 3 FIRM, 2 SOFT.

**Data fixes for the lead**

- `ledger.csv:429,439` — record day `34` and stage `written` when the ewer and its gloss are restored. Preserve the existing tureen row if the tureen remains in use.
- `sources.csv` — add a day 34 teaching row for [East and West: Chinese Export Porcelain](https://www.metmuseum.org/essays/east-and-west-chinese-export-porcelain), Jeffrey H. Munger and Alice Cooney Frelinghuysen, October 2003, covering ewer 61.196 and the general discussion of supplied models. Use `paraphrase only`, `teach` and `checked: 2026-12-28`.
- `materials.csv:97` — replace the note as specified above.
- `errors.csv:41` — append “Day 36. A literary voice settles the history. / Its claims need testing.” to `example` and “Day 36. Identify a claim and an independent record that could test it.” to `if_many`.

**For the layer above:** none. The named ewer is documented and can be restored without changing the unit goal.

**For the layers below:** Restore the buyer's decision on day 34, the specified incoming repairs, the day 35 purpose question and sentence frame, and the missing home and alternative-room handoffs identified below. Carry the corrected gallery organizer and source selection into day 34.

**Checked / not checked**

- Checked all section promises against the unit, relevant course rules, pieces, day pages, item records, errors, materials, handbacks and source records.
- Confirmed that the invented secular buckle is an available fallback under `u03-4.md:134`. The assessment's cultural records and literary exit selections remain separate from the teaching cases.
- Both verbose day-shape reports returned no finding for section 3.4 or its days. Eight plan findings concern other sections.
- The full filtered lesson check stopped because the sandbox provided no writable temporary directory. `frame.py check world-history-ii` returned zero failures. The scoped lesson check with printing disabled returned zero failures for both days and all five pieces.
- Checked the named ewer against the linked museum account. No other outside historical verification was needed for this promise read. No finding rests on memory.
- Did not judge question quality, independently time classroom activities, or inspect rendered pages. Those checks are outside this reader's assignment or unavailable in the sandbox.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:3.4": {"courses/world-history-ii/u03-4/e34.md": "1ad71a3b764e134a", "courses/world-history-ii/u03-4/e35.md": "5979f3b88d903451", "courses/world-history-ii/u03-4/opener.md": "d0b851b766742dd7", "courses/world-history-ii/u03-4/sources-34.md": "d8913a9fe3b54cad", "courses/world-history-ii/u03-4/sources-35.md": "1ca634f84d51d719", "docs/courses/world-history-ii/u03-4.md": "9f862ea721312b39"}} -->
