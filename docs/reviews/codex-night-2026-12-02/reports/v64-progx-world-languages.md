STATUS: FAIL
Line: progx world-languages

Read:

- `docs/agents/lenses/world-languages.md` sets the tests for growth in communicative tasks, authentic input, fading support, and respect for home varieties.
- `docs/ADOPTION-BAR-SUBJECTS.md`, part 6, requires a level target, harder work across levels, and a linked task across the three communication modes.
- `data/progressions/spanish-edges.md` keeps all prerequisites inside Spanish and makes the ten cross-subject references optional teacher pointers.
- `data/progressions/spanish-excluded.csv` gives a valid scale-label reason for each of the eleven excluded proficiency IDs.
- `data/standards/spanish-strands.txt` defines eleven local sound and spelling skills, including both hearing and copying linked words in SPA.Sounds.10.
- `data/standards/actfl-wrs.txt` lists eleven World-Readiness standards and eleven proficiency labels, with no chronological grade assignments.
- `docs/courses/world-languages/STANDARD.md` assigns first ownership by language level and sets the early-years literacy boundary and the separate upper-level writing aims.
- `data/progressions/spanish.csv` accounts for all 51 rows and has a complete handoff graph, with five hard faults in what particular rows teach.
- `data/plans/course-list.csv` has a shelved `spanish-all-levels` entry with a blank `rows` field and no course selecting the Spanish progression.
- `docs/courses/world-languages/APPROACH.md` supplies the literacy, register, disclosure, classroom exchange, and support rules used to check the ladder.
- `docs/sources/BASE-TEXTS.md` locates the source copies outside the repository and contains no Spanish chapter sequence to verify locally.

Verdict: L1 owns all eleven World-Readiness IDs once, and L2 through L4 carry each one. The eleven local sound and spelling IDs also have one owner apiece, but two L1 tasks miss the perspective in the standard and L3 teaches only the listening half of linked speech. L2 adds two incorrect language models. All 40 handoffs are reciprocal and advance exactly one level.

`python -X utf8 scripts/progression.py check spanish` printed:

```text
progression spanish: 51 rows, 0 failure(s)
  note rows by level: L1 13, L2 13, L3 13, L4 12
```

All finding locations refer to `data/progressions/spanish.csv`.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix (row, column, new value) | ripple |
|---|---|---|---|---|---|---|
| spanish.csv:26 | L2 `l2-sounds-r-spelling` | FIRM | wrong model | The row asks learners to spell unseen words from a sound map. In the default variety, hearing /kasa/ cannot decide between *casa* and *caza*. Even before the same vowel, the first sound in *gente* and *jefe* permits two spellings. A dictation key can mark a defensible answer wrong. | In `notes`, replace “sorts dictated words, and spells unseen words from the map.” with “uses ca, que, qui, co, cu to complete words with the /k/ sound, and sorts printed words by spelling. For a sound with more than one spelling, the teacher gives the meaning and a bank of previously seen written words. The learner selects the word and checks its spelling.” | none |
| spanish.csv:40 | L3 `l3-sounds-varieties` to L4 `l4-sounds-linking` | FIRM | standard mismatch | SPA.Sounds.10 includes hearing **and copying** joined words. L3 owns it but only asks learners to listen and locate a feature. The first explicit spoken linking task is the L4 paragraph, where the code is marked as carried. | In L3 `notes`, after the sentence naming SPA.Sounds.10, insert “The learner listens to a short phrase, marks the boundary where two words join, and echoes the phrase with that link, first with the clip and then alone.” Keep L4's independent paragraph as the next step. | none |
| spanish.csv:8 | L1 `l1-conn-info` to L2 `l2-conn-info` | FIRM | standard mismatch | The two L1 examples of a new viewpoint are a season and a school schedule. Both are facts. Being surprised by a timetable gives no evidence of the perspective WRS.Connections.3.2 claims here. L2 already expects a comparison of views. | In L1 `notes`, replace the text from “and notice a view” through “shares one surprise.” with “and identify what one speaker thinks about a fact. With a school timetable and a short authentic pupil comment, the learner marks the session time and matches a picture or phrase to the reason this pupil likes or dislikes that time. The early-years group can point to both answers.” | none |
| spanish.csv:6 | L1 `l1-cult-products` to L2 `l2-cult-products` and L3 `l3-cult-products` | FIRM | standard mismatch | WRS.Cultures.2.2 relates a product to a perspective. Learning a game and locating a city teach the product and its origin. The row names meaning in its opening but supplies no perspective to learn from the people who play. L2 describes its starting point as naming products. L3 explicitly asks what a product means to people. | In L1 `notes`, after the map task, insert “Use a short authentic comment from a player about what they value in the game. The learner matches the game to that player's reason using a picture or a familiar Spanish phrase. A young learner may point while the teacher repeats the player's words.” | none |
| spanish.csv:22 | L2 `l2-comp-language` to L3 `l3-comp-language` | FIRM | wrong model | The row calls Spanish *-mente* and English *-ly* cognate word parts. They perform a similar job in adverbs and have different origins. L3 then relies on the chart to identify shared roots. | In L2 `notes`, replace “cognate word parts (-ción and -tion, -dad and -ty, -mente and -ly) on a word-parts chart.” with “related suffixes (-ción and -tion, -dad and -ty) on a word-parts chart. A separate column shows suffixes that do the same job: rápidamente and quickly illustrate -mente and -ly.” | none |
| spanish.csv:15 | L2 `l2-interpersonal`, following L1 `l1-interpersonal` | SOFT | early-years boundary | L1 explicitly makes the companion exchange oral. L2 says that every pair repeats it in text messages. Its store-play example leaves open whether a child who can only copy or label must also compose the messages. | In L2 `notes`, replace “then does it again in text messages.” with “then repeats the exchange in short written messages. In the early-years companion, partners repeat it aloud with new cards. A child may copy or label a time or place at their current literacy level.” | none |
| spanish.csv:4, 9, 15, 17 | L1 `l1-presentational`, `l1-comp-language`; L2 `l2-interpersonal`, `l2-presentational`; L3 `l3-sounds-accents` | SOFT | prerequisite clarity | The L1 and L2 heritage paths ask for accent editing before L2 teaches stress and L3 teaches the accent rule. A learner can qualify for the heritage path through speaking alone. The rows leave the source of the correct spellings unclear. | In the four L1 and L2 `notes` cells, append to the heritage-path sentence “For accent marks, compare familiar words with a printed model and restore the marks you see.” L3 keeps independent application to new words. | none |
| spanish.csv:28, 41, 44, 45, 47 | L3 `l3-interpersonal`; L4 `l4-interpersonal`, `l4-cult-practices`, `l4-cult-products`, `l4-conn-info` | SOFT | writing boundary | The separate writing aims are explicit in `l3-presentational` and `l4-presentational`. Written exchanges have only the higher general aim in their own rows. Three L4 tasks call for a paragraph although the presentation row describes a first paragraph attempt. This could give the same writing different pass thresholds. | Append to L3 interpersonal `notes` “For a written exchange, accept short recombined messages on the taught topic (Novice High aim).” Append to L4 interpersonal `notes` “For a written exchange, accept simple sentences of the learner's own on the taught topic (Intermediate Low aim).” Append to each of the three L4 content rows' `notes` “For written work, accept simple sentences that convey the required idea and evidence. A first attempt to organize them as a paragraph is sufficient.” | none |
| spanish.csv:34 | L3 `l3-conn-info`, between L2 `l2-conn-info` and L4 `l4-conn-info` | SOFT | source evidence | The learner reads two Spanish texts, then has to say what an English source would not show. The task provides no English source against which to check that claim. | In L3 `notes`, replace “and one on what the learner learned that an English source would not show” with “and one naming a detail or viewpoint that the first source includes and the second leaves out, with a word or phrase from the first source as evidence”. | none |
| spanish.csv:5, 48 | L1 `l1-cult-practices`; L3 `l3-cult-practices`; L4 `l4-comp-language` | SOFT | regional usage | L1 assigns *tú* to a friend and *usted* to an adult. L3 introduces regional *voseo*, but L4 calls *tú, usted, vos* “registers.” A learner could take *vos* for a third degree of formality. | In L1 `notes`, replace “tú with a friend and usted with an adult” with “how speakers in each example address a friend or an adult, and how this can vary with place and relationship”. In L4 `notes`, replace “registers (tú, usted, vos)” with “forms of address (tú, usted, vos) and what each signals about the relationship in two speakers' settings”. | none |
| spanish.csv:40 | L3 `l3-sounds-varieties` to L4 `l4-sounds-linking` | SOFT | regional usage | The prose places the same sound in several regions, but the map task asks for “its region.” A learner could be marked wrong for recognizing a shared feature in a second location. | In L3 `notes`, replace “matches each feature to its region on a map.” with “marks each clip's stated location on a map and groups clips where the same feature can be heard. One feature may appear in several places.” | none |
| spanish.csv:48, 52 | L4 `l4-comp-language`, `l4-sounds-linking`, and `l4-interpersonal` | SOFT | grammar boundary | Interpersonal work introduces future, conditional, and subjunctive forms as taught chunks. Comparing a “whole system” and editing accents in unspecified forms could invite a test on unfamiliar conjugations. | In `l4-comp-language.notes`, after the grammar comparison, insert “Compare the meanings of the taught examples: use era and fui in context, and contrast espero que with a familiar expression of hope in English.” In `l4-sounds-linking.notes`, replace “keeps written accents right in future, conditional and subjunctive forms” with “checks the accents in previously taught expressions such as iré and me gustaría against their written models”. | none |
| spanish.csv:31 | L3 `l3-cult-practices`, following L2 `l2-cult-practices` | SOFT | depth of carry | L3 announces a move from description to explanation. L2 already asks why each practice fits its setting. The L3 material contains a genuine next step that its opening obscures. | Replace the opening sentence in L3 `notes` with “Harder than Level 2: use a speaker's stated reason to choose a fitting expression in a new everyday exchange, then explain that choice in Spanish.” | none |
| spanish.csv:9, 30 | L1 `l1-comp-language` and `l1-sounds-letters`; L3 `l3-presentational` and `l3-interpretive` | SOFT | model order | The L1 comparison uses the sound-spelling map first built in another L1 row. The L3 presentation similarly takes in the story map first modeled in L3 interpretation. Both handoffs can work, but a future unit planner has no within-level order in these cells. | Append to L1 `l1-comp-language.notes` “Use the sound-spelling map after the class builds it in l1-sounds-letters.” Append to L3 `l3-presentational.notes` “First fill a story map with the class from the text in l3-interpretive, then reuse it to plan the retelling.” | none |
| spanish.csv:9 | L1 `l1-comp-language` to L2 `l2-comp-language` and L3 `l3-comp-language` | SOFT | terminology | The vocabulary list introduces *el amigo falso*, which can describe an insincere friend. The conventional language-comparison term makes the category easier to follow into later texts. | In L1 `words`, replace “el amigo falso” with “el falso amigo”. | none |

### Vertical story by strand

| Strand | Level | What grows |
|---|---|---|
| Communication | L1 | Recognize familiar words with pictures, fill a partner's information gap with rehearsed phrases, and introduce a character from a model. Exit aim is Novice Mid. |
| Communication | L2 | Follow short practical messages, negotiate a time or place, and recombine phrases into a short invitation or sequenced talk. Exit aim is Novice High. |
| Communication | L3 | Follow a short narrative, complete and repair a transaction, and retell a familiar event using taught past forms. Exit aim is Intermediate Low, with Novice High writing. |
| Communication | L4 | Infer from context, distinguish fact from opinion, handle a changed plan, and give a connected account or proposal. Exit aim is Intermediate Mid, with Intermediate Low writing. |
| Cultures | L1 | Recognize greetings, calendars, games, and songs from named places. The product row needs a concrete link to what a participant values. |
| Cultures | L2 | Describe daily practices and why they fit a setting, then identify makers, uses, and settings for products. |
| Cultures | L3 | Use a speaker's account to explain a practice and a maker's or listener's account to explain what a product means. |
| Cultures | L4 | Relate practices to shared values and interpret a work in its time and place, drawing on community voices. |
| Connections | L1 | Use Spanish to count, read a weather chart, or locate a city, and extract illustrated facts. The information row needs a speaker's perspective. |
| Connections | L2 | Work out a fare, price, or travel time and compare what two short informational sources show. |
| Connections | L3 | Compare climates, graph survey results, and explain differences between two accounts on one topic. |
| Connections | L4 | Pose a question, investigate a science or history example, and cite and compare two or three Spanish-language sources. |
| Comparisons | L1 | Sort look-alike words, notice noun phrases and punctuation, and compare a single cultural feature across settings. |
| Comparisons | L2 | Compare endings and agreement, then compare whole routines and give a reason. The suffix chart needs the distinction in the findings. |
| Comparisons | L3 | Compare past forms, pronoun placement, and shared roots, then explain perspectives and identify an unfair generalization. |
| Comparisons | L4 | Compare meanings across familiar grammar, address forms, and idioms, then revisit an assumption using evidence about a public issue. |
| Communities | L1 | Make labels or signs for a school audience, choose a song, and set one personal goal. |
| Communities | L2 | Make a short message for a school event or younger class and compare progress at the start and end of a unit. |
| Communities | L3 | Make a guide an audience can use and select a learning strategy by mode. A school-arranged exchange is optional. |
| Communities | L4 | Carry out a school project and build a plan for continuing Spanish after the course. The same optional contact boundary holds. |
| Sounds and spelling | L1 | Map vowels and letter patterns, read new words aloud, and hear question intonation. L1 comparison also owns opening punctuation, ñ, and ü. |
| Sounds and spelling | L2 | Contrast tap and trill, learn context-dependent spellings, and locate syllable stress before written accent rules. |
| Sounds and spelling | L3 | Apply written accents, hear regional variation, and notice linking in phrases. The owner row needs the short spoken imitation before L4. |
| Sounds and spelling | L4 | Follow connected speech across varieties and read a paragraph aloud with linking and stress, carrying L3 accent work. |

### Load by level and strand

| Level | Communication | Cultures | Connections | Comparisons | Communities | Sounds and spelling | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| L1 | 3 | 2 | 2 | 2 | 2 | 2 | 13 |
| L2 | 3 | 2 | 2 | 2 | 2 | 2 | 13 |
| L3 | 3 | 2 | 2 | 2 | 2 | 2 | 13 |
| L4 | 3 | 2 | 2 | 2 | 2 | 1 | 12 |
| Total | 12 | 8 | 8 | 8 | 8 | 7 | 51 |

No level is far above or below its neighbor. L4 combines the two L3 sound rows in one receiving row. Counts use the CSV's strand column, so the L1 row owning SPA.Sounds.8 is counted once under Comparisons.

### Handoffs, stance, and downstream placement

L1 first owns SPA.Sounds.1, 2, 3, 8, and 9. L2 first owns 4, 5, and 6. L3 first owns 7, 10, and 11. L4 carries prior codes. All six strands run through all four levels. Every named prerequisite is in the preceding level, all 40 `hands_on` entries return through `assumes`, and there is no cycle or abandoned handoff. The eight named models also have a producer by the level of first use. L1 establishes the sentence frame, information-gap card, comparison chart, goal plan, and sound-spelling map. L2 adds the word-parts chart, and L3 adds the story map and paragraph frame. L4 consumes earlier models and ends the ladder.

The rows allow invented family and travel details, keep migration and household finances out of required exchanges, and use school or public material for cultural comparisons. Heritage learners have a literacy path, and the class never assigns them to translate for others. L1 and L2 use school audiences. L3 and L4 permit optional school-arranged contact, while the required tasks still take place inside the school. The regional wording issues above are the two places where an answer key could undercut the stated respect for varieties.

There is no `docs/courses/spanish-all-levels/` folder, no Spanish level or early-years course folder, and no matching course safety file. The shared `docs/courses/world-languages/` folder contains the standard and approach only. No frame, scope and sequence, defaults, or unit plan places a Spanish row, so there is no duplicate downstream assignment or existing course-file ripple. The planned early-years companions reuse L1 and L2 ownership.

For the owner: Four fixes affect what a learner is asked to do at the owning level. L1 `l1-conn-info` would identify an expressed viewpoint, L1 `l1-cult-products` would relate a game to a player's stated reason for valuing it, and L3 `l3-sounds-varieties` would add oral imitation. L2 `l2-sounds-r-spelling` would also narrow the spelling demand to choices a learner can justify. All four keep the current standard IDs and level placements.

Counts: 5 FIRM (standard mismatch 3, wrong model 2). 10 SOFT (early-years boundary 1, prerequisite clarity 1, writing boundary 1, source evidence 1, regional usage 2, grammar boundary 1, depth of carry 1, model order 1, terminology 1).

Not checked: The two college reference books' own chapter order could not be independently checked from the permitted files. The local strand list says its writers did not reopen the books. Course implementation, classroom timing, and attainment of the proficiency estimates have no built Spanish course to test. Earlier progression reviews were not consulted, so repeat status is unverified.
<!-- context-hashes {"prog:world-languages": {"data/progressions/spanish.csv": "71841d1b76a4991b"}} -->
