STATUS: FAIL
Line: days world-history-ii 77-80

## Reader: clock (its own verdict: pass)

I read all four days, the section plan and pieces, the unit plan, the relevant course rules and the supporting data. I walked the full and shortened schedules for one teacher and 30 students, including the repair branches, independent work, paper handling and marking. Both schedules fit under the brief's counting rules. Four timing and preparation concerns remain, but none establishes a hard failure.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d077.md:67, e77.md:10-19 | SOFT | timing | The first exit minute includes closing work, covering displays, distributing slips and reading approximately 97 words including provenance. Allowing 5 seconds to cover displays and 15 to distribute leaves 40 seconds, requiring about 146 words per minute. That is possible but tight for names, dates and separate quotations. The 45-minute path keeps the same constraint. | Specify that the teacher reads the three excerpts, the gloss and the warnings aloud while students retain the printed provenance. Keep the three independent writing minutes intact. |
| d077.md:16-17,27; d078.md:16-17,27; d079.md:16-17,27; d080.md:16-17,27 | SOFT | other | The generated exit master prints two half slips per sheet. Each evidence file supplies one separate student page. The six-minute copying allowance works if the teacher has a reverse master with two matching evidence panels. Simply backing 15 exit sheets with 15 ordinary evidence pages leaves only 15 intact evidence copies for 30 students. The board and stack-cutting equipment also lack corresponding Unit 6 supply rows. | Specify a two-copy evidence master aligned with the two slip positions. Check one duplex sheet before copying the other 14 and stack-cutting. List the classroom board and teacher-operated paper cutter in the materials ledger and name the cutter on each preparation line. |
| d079.md:59 | SOFT | timing | The paragraph block uses all 420 seconds. Drafting takes 120 seconds and reading 30 contrasts takes 30 × 9 = 270 seconds. At the page's own movement rate, 14 table changes leave 16 seconds of the remaining 30 for the common correction. That permits one concise correction with little room to revisit separate examples. | Give each underlined contrast eight seconds. Reserve 14 seconds for movement and 46 seconds for the common correction. Keep both contrasts and the seven-minute paragraph block. |
| d080.md:33 | SOFT | one-adult | Checking each written correction is feasible for ten misses. Ten × 5 seconds plus 14 seconds of movement leaves 56 seconds of the two-minute repair for writing. The line gives no alternate checking procedure if substantially more students need corrections. | For up to a third missing, read corrections individually while secure readers distinguish conduct from identity. Above a third, give a common scope check and have everyone revise against it. Keep the five-minute guided retry in On your own. |

**Counts:** 0 FIRM, 4 SOFT. The shared preparation finding is counted once, on day 77.

| Day | FIRM | SOFT |
|---|---:|---:|
| 77 | 0 | 2 |
| 78 | 0 | 0 |
| 79 | 0 | 1 |
| 80 | 0 | 1 |

**Data fixes for the lead:** Add these two rows to `data/plans/world-history-ii/materials.csv`.

```csv
Unit 6 classroom board,77,77 78 79 80,classroom,room,Coverable board and matching writing implement. Cover before exit tickets.,no
Unit 6 paper cutter,77,77 78 79 80,teacher preparation area,room,Teacher-operated cutter for fifteen duplex sheets of paired half slips. Cut before class.,no
```

**For the layer above:** none

**Checked / not checked:**

- All four full schedules total 3,000 seconds. All four short schedules total 2,700 seconds. Day 80 retains its two-minute individual source check after dropping Partners.
- Each Together scan costs 30 × 3 + 14 = 104 seconds. The individual correction route costs up to 10 × 4 + 14 = 54 of the available 61 seconds. The common correction route fits.
- Checked repairs B/I, T/C, J and K, including work for students outside the group. The five-minute guidance leaves 13 minutes of independent work on days 77 through 79 and 18 on day 80.
- Checked simultaneous partner turns, private writing, numbered-folder returns, exit collection, the 36/36/36/38-minute home routes and the stated extensions. The course has no once-a-week route.
- Checked the ten-minute preparation and marking allocations. Thirty slips at twenty seconds each consume all ten marking minutes. Actual copying speed, handwriting speed and marking speed remain untested classroom assumptions.
- Verified the named source pages, evidence pages, teacher key, record, conference chart, item rows and applicable material and handback rows. Inspected the print-generation logic without building pages.
- Ran `dayshape.py shape --course world-history-ii`. Mechanical reports, independent question solving, historical source verification and cross-page promise review were outside this reader's assigned scope. No outside factual claims or memory-derived findings were used.
- No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all four days in order, the section plan and its ten supporting pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching referenced by the questions. I independently answered all 33 items, including the alternative retries, and checked the additional spoken and home questions. The four exit tickets use fresh evidence and require interpretation. Six FIRM findings remain in practice, source support and the home route. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d077.md:41–59`, `sources-77.md:20–30`, `items.csv:662` | FIRM | key | **P77b.** The teacher gives the three classifications, P77a establishes the first, and the reading supplies the three keyed explanations in order immediately above the three matching blanks. A student can reproduce the entire independent sort without distinguishing the claims. This breaks kit lessons 4 and 46. | Retain the historical explanation. Give three new, individually labeled, invented summaries of arguments in a different order for the independent sort. Require a classification and a reason about what each argument treats as changeable or fixed. Use the new statements on both routes. |
| `sources-77.md:24–26`, `d077.md:41`, `items.csv:662` | FIRM | content | **P77b and its teaching text.** U6S12 documents imagined hereditary traits, purported threats to nations and antisemitic electoral politics. It does not establish the more specific claim that exclusionary nationalists used heredity to deny Jews membership in the nation. That claim is required by the key. The museum documents it separately in [Antisemitism, Nationalist Antisemitism](https://encyclopedia.ushmm.org/content/en/article/antisemitism). This breaks kit lesson 13. | Retain the distinction the goal requires. Add the museum's general antisemitism article to the source ledger and credit its nationalist antisemitism section alongside U6S12 on the reading. |
| `sources-78.md:11–15`, `d078.md:41`, `sources.csv:466` | FIRM | content | **The dehumanization evidence used in P78b–c.** U6S108, printed pages 175–176, describes the propaganda system and antisemitic laws. It does not describe propaganda depicting Jews as less than human. U6S54 identifies antisemitic propaganda and racial ideology, but the credited textbook passage does not support the specific portrayal attributed to it. The museum explicitly documents this in [Domestic Propaganda in Wartime](https://www.ushmm.org/information/exhibitions/online-exhibitions/propaganda/domestic-propaganda-in-wartime). Kit lesson 13 requires support for the claim as printed. | Add the museum passage as a source for the dehumanization sentence. Credit it separately from the textbook adaptation. Keep the nongraphic wording and the distinction between propaganda and officials' decisions. |
| `items.csv:666`, `d078.md:57` | SOFT | content | **P78r.** The sample calls the family's business activity life “before persecution.” [Rothschild's interview](https://germanhistorydocs.org/en/weimar-germany-1918-1933/jewish-life-in-the-weimar-republic-oral-history-interview-with-jeanette-rothschild-excerpt-1997) recalls earlier antisemitism too. The example risks confusing the prewar period with an absence of persecution, especially after teaching centuries of hostility. The required look-for itself is sound. | End the sample with “This shows Jewish family and economic life beyond the history of persecution.” |
| `items.csv:671`, `d078.md:63` | SOFT | key | **P78d.** The prompt requires wording that supports overlap. The successful sample states the conclusion without giving either time phrase. The evidence is available in `sources-78.md:17,22`, so students can do the task. | Add the two time references to the sample and look-for. Accept accurate paraphrases showing that new ghettos were established from summer 1941 into 1942 while mass shootings were underway in 1941. |
| `d079.md:39,111`, `sources-79.md:10–16`, `items.csv:674` | FIRM | key | **P79a.** “Identify what the archive adds” permits the answer that Banetla was in Berlin. That information appears only in the archive note, and [RomArchive's commentary](https://www.romarchive.eu/en/collection/grosse-krankheit-elend-und-mord/) confirms it. The required look-for accepts the sister's identification or the estimated date. It excludes the correct location answer. | Accept any accurate addition from the archive note, including Berlin, the family relationship, the identification of Banetla or the estimated date. Keep the requirement for a separate relationship detail from the letter. |
| `d079.md:45,80–81,113`, `sources-79.md:30`, `items.csv:675` | FIRM | key | **P79b.** The reading states the exact conduct the statute criminalized. The teacher reads that complete answer aloud immediately before asking students to mark it. The home route then asks the same question again after the mark. The entire key is the phrase just supplied. Kit lessons 1, 29 and 50 apply. | Keep the statutory history available. Ask students to mark which part of a new, invented description goes beyond the statute, then explain the distinction between official classification of conduct and a person's identity. At home ask why the correction matters instead of repeating the same question. |
| `d080.md:69–79,87,117–121`, `sources-80.md:44`, `items.csv:684–685` | FIRM | ladder | **P80d–e, home route.** The student must sort actions by role and defend a role. The four roles and their meanings appear only in the classroom teacher's Words and supports. The reading supplies a blank Role field. The home directions never introduce the categories, and the student page never names them. The home reader has no teaching step for the distinction between a bystander, a rescuer and a perpetrator. Section plan lines 154 and 170 require that distinction. | Give the home reader the same brief role definitions before the sort. Put them in a practice-only reference on the student page or reading, with permission to leave roles uncertain and assign more than one supported role. Close it before E80. |
| `items.csv:686`, `sources-80.md:10–18` | SOFT | key | **P80f.** The sample revision asks which responses the radio report omitted. Students hold a summary of a letter mentioning the broadcast, without the broadcast itself. The [letter selection, page 173](https://echoesandreflections.org/wp-content/uploads/2014/04/EchoesAndReflections_Lesson_Six_PrimarySource-PersonalTestimonies.pdf) does not establish the broadcast's complete contents. The open-ended look-for allows a sound revision. | Use “Which forms of resistance does the museum describe that our letter excerpt does not mention?” Accept a question asking what additional evidence would establish the broadcast's contents. |

**Counts: 6 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 77 | 2 | 0 |
| 78 | 1 | 2 |
| 79 | 2 | 0 |
| 80 | 1 | 1 |

**Data fixes for the lead:**

- `items.csv`, `s06-P77b` — Replace `stem` with “Sort these invented summaries of historical arguments under belief, ancestry and national belonging. A. A movement denies neighbors a place in the nation because of descent. B. Officials demand that people adopt another faith. C. A theorist falsely claims that children inherit an unchangeable character. Explain what each argument assumes can or cannot change.” Set `steps` to “Needed for has it: A concerns membership in the nation denied through descent. B assumes religious affiliation can change. C falsely treats inherited character as fixed. Explain each match.” Update `answer` and the successful sample accordingly. Raise version to 2.
- `sources.csv`, add `U6S113`, document, [Antisemitism](https://encyclopedia.ushmm.org/content/en/article/antisemitism), United States Holocaust Memorial Museum, 2025-01-10, section “Nationalist Antisemitism,” especially the paragraph on late nineteenth-century ethno-nationalism. Rights `paraphrase only. Copyright. English summary.` Days `77 78 87 88`, use `teach`, status `checked: 2027-01-01`. Record that the passage supports exclusion from national membership through heredity.
- `sources.csv`, add `U6S114`, document, [Domestic Propaganda in Wartime](https://www.ushmm.org/information/exhibitions/online-exhibitions/propaganda/domestic-propaganda-in-wartime), United States Holocaust Memorial Museum, date unstated, passage on dehumanizing depictions of European Jews and justification of segregation. Rights `paraphrase only. Copyright. English summary.` Days `78 79 87`, use `teach`, status `checked: 2027-01-01`. Record that it supports the dehumanization sentence.
- `source-map.csv`, section 6.2 source inventory — Append `U6S113 U6S114` to the existing `ours` row's source list.
- `items.csv`, `s06-P78r` — Replace the final sentence of `answer` and the successful `samples` entry with the wording in the finding. Raise version to 3.
- `items.csv`, `s06-P78d` — Add the dated evidence in the finding to `answer`, `steps` and the successful sample. Raise version to 2.
- `items.csv`, `s06-P79a` — Replace `steps` with “Needed for has it: Mark a relationship detail in the letter. Identify one addition from the archive, such as Banetla's name, her relationship to the writer, her location in Berlin or the estimated date.” Update `answer` and the successful sample to accept all four. Raise version to 3.
- `items.csv`, `s06-P79b` — Use the invented claim “An arrest under Paragraph 175 proves how the arrested person identified.” Ask students to mark the unsupported inference and explain what authorities classified. Require the distinction between alleged conduct classified as between men and an individual's identity. Update `answer`, `steps`, `samples` and the matching `wrongs.csv` entry. Raise version to 2.
- `items.csv`, `s06-P80f` — Replace the sample's broadcast-omission question in `answer`, `steps` and `samples` with the supported revision in the finding. Raise version to 2.
- Raise the corresponding day drafts when changing their items. Preserve the existing IDs.

**For the layer above:**

- `docs/courses/world-history-ii/s06.md:60` and `items.csv:621`, `s06-E2`, successful sample — Replace “It did not cover women” with “It did not criminalize sexual relations between women. Authorities sometimes applied their own classification to people who identified as women.” The existing blanket statement conflicts with section plan line 133 and the museum's [Paragraph 175 history, section on arrests of people who identified as women](https://encyclopedia.ushmm.org/content/en/article/paragraph-175-and-the-nazi-campaign-against-homosexuality). The day 79 reading already makes the distinction correctly. Preserve that distinction in the higher key. This is outside the day finding counts.

**Checked / not checked:**

- Checked all 33 item rows, their required look-fors, successful and unsuccessful samples, wrong-answer rows, printed evidence, teacher models, spoken questions, alternative retries and home routes. Checked the earlier teaching on days 44, 47, 54, 65 and 76. No question in this section has a figure or drawing.
- Checked E77 against the [Fontheim interview](https://germanhistorydocs.org/en/weimar-germany-1918-1933/jewish-life-in-weimar-germany-oral-history-interview-with-ernest-fontheim-excerpt-1997), [early Church history](https://encyclopedia.ushmm.org/content/en/article/antisemitism-in-history-from-the-early-church-to-1400) and [racial antisemitism history](https://encyclopedia.ushmm.org/content/en/article/antisemitism-in-history-racial-antisemitism-18751945). The reserved excerpts support the required interpretation. The day teaches the distinctions through different details.
- Checked the conference retries against [Yalta](https://avalon.law.yale.edu/wwii/yalta.asp), [the founding of the United Nations](https://history.state.gov/milestones/1937-1945/un), [the presidential succession](https://www.trumanlibrary.gov/education/presidential-inquiries/decision-drop-atomic-bomb) and [Potsdam](https://history.state.gov/milestones/1937-1945/potsdam-conf).
- Checked day 78 against the local textbook's printed pages 175–176, :codex-file-citation{path="S:/CurioClass-sources/etsu-world-history-1500/World History Since 1500.pdf" purpose="source"}, and the museum histories of [ghettos](https://encyclopedia.ushmm.org/content/en/article/ghettos), [the Holocaust](https://encyclopedia.ushmm.org/content/en/article/introduction-to-the-holocaust), [Wannsee](https://encyclopedia.ushmm.org/content/en/article/wannsee-conference-and-the-final-solution) and [the Łódź deportations](https://encyclopedia.ushmm.org/content/en/timeline-event/holocaust/1942-1945/deportations-from-lodz-to-chelmno). E78's evidence gives the local event. Students must explain the additional decision and the limit on inferring a continental total.
- Checked day 79 against [Warsaw](https://encyclopedia.ushmm.org/content/en/article/warsaw), [the genocide of European Roma](https://encyclopedia.ushmm.org/content/en/article/genocide-of-european-roma-gypsies-1939-1945), [the T4 program](https://encyclopedia.ushmm.org/content/en/article/euthanasia-program), [targeted groups](https://encyclopedia.ushmm.org/content/en/article/what-groups-of-people-did-the-nazis-target), [lesbian communities](https://encyclopedia.ushmm.org/content/en/article/lesbians-under-the-nazi-regime), [Marhoefer's lecture abstract](https://history.washington.edu/news/2019/05/07/lecture-transgender-identities-and-police-nazi-germany-dr-laurie-marhoefer) and the Pauly profile in the Paragraph 175 history. E79 requires applying the statute and limiting the inference.
- Checked day 80 against [the Warsaw uprising](https://encyclopedia.ushmm.org/content/en/article/warsaw-ghetto-uprising), [Meed's interview and archive introduction](https://encyclopedia.ushmm.org/content/en/oral-history/vladka-fagele-peltel-meed-describes-reactions-after-the-warsaw-ghetto-uprising), [Frank's biography](https://www.annefrank.org/en/anne-frank/main-characters/otto-frank/), [Rajzman's testimony](https://avalon.law.yale.edu/imt/02-27-46.asp) and [Etons's testimony](https://encyclopedia.ushmm.org/content/en/oral-history/sarah-sheila-peretz-etons-describes-her-experiences-as-a-child-in-hiding). E80 leaves the causal explanation and question about others for the student.
- The two museum oral-history catalog destinations were inaccessible through the web tool. Their archive links confirmed the printed identifiers, and the museum's interview pages supplied the relevant biographies and transcripts.
- No historical finding rests on memory. The anticipated student errors remain hypotheses, as identified in the unit plan.
- Mechanical checks, timing and handoffs were left to the other readers under the narrowed brief. No unsafe question was found. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all four days, the section plan and its pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs from day 76 through day 81. The initial ticket returns and lettered repairs are accounted for. The days are not ready for final read because the repair sequence lacks a defined response to another miss, the collection directions disagree with the materials ledger, and several promised supports and source comparisons do not reach the teaching pages.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d077.md:55`, `d078.md:57`, `d079.md:55`, `d080.md:49`, `u06-3/d081.md:55` | FIRM | handoff | `docs/pipeline/kit/lessons.txt:40` requires a second place with named minutes for a student who misses the repair too. The guided retries for B/I, T/C, J, K and D end with checking answers. None says what a student who still misses does next. The following day's group moves to a different exit. Day 88 responds to scored assessment gaps and does not receive these daily misses. | In each existing five-minute guidance block, reserve two minutes for the contrast, two for the fresh written retry and one for checking and correcting a remaining miss. Name the correction for each letter, have the student revise the failed inference against its evidence and record unresolved difficulty under Follow-up on the individual record. Carry the same instruction through day 81 for D. Keep one priority and one fresh retry per student. |
| `d077.md:67`, `d078.md:67`, `d079.md:67`, `d080.md:63` | FIRM | handoff | `materials.csv:230-233` directs teachers to collect each current reading before independent checks. All four pages direct students to close readings and folders, then distribute tickets. None collects the readings before the check. A teacher following the ledger physically takes the sheets, while one following the pages leaves them with students. This also affects the retained readings for days 78, 79 and 86. | Have students put their duplex readings inside numbered folders and pass the closed folders to the row ends before issuing tickets. Specify that the teacher collects the folders there, retains the identified readings and returns them with the next day's materials. Preserve this step on the shorter path. |
| `d079.md:39,71,80` | FIRM | lost | `u06-2.md:174` requires the adult at the table to cover the archive note until the student has marked the speaker. The day says to keep the letter and research labels visible. The home version says to read the letter summary first, but gives no covering instruction. The adjacent archive note identifies the relationship that students are supposed to distinguish from the speaker's own words. | In Other rooms and At home, direct the adult to cover the archive note on *Different policies*, let the student mark the speaker and a relationship detail in the letter summary, then uncover the note to identify what the archive adds. |
| `d079.md:91,119-125` | FIRM | lost | The teacher offers the sentence frame “The history documents ___, but it leaves ___ uncertain.” It is absent from the student page. `LESSON-DAY.md:207-213` explicitly requires a frame offered under Words and supports to appear on the student page under its question. | Print the exact frame beneath `[[s06-P79d]]` on Side 1. Keep it with practice and close it before E79. |
| `d080.md:59,125` | FIRM | lost | `u06-2.md:155` promises a check of which source **independently** confirms a detail. `items.csv:686` asks students to check a detail against another record and revise their question. The page directs them to check labels and revise the question. Neither requires distinguishing agreement from independent confirmation. `wrongs.csv:871` identifies precisely that mistaken inference. | Have partners identify the shared detail, trace how each record obtained it and state whether independence is established or remains uncertain. Then revise the supporting question. Add the same requirement to P80f and its look-fors. Accept an explicit uncertainty when the records do not establish independence. |
| `d077.md:45,109-117` | SOFT | lost | P77a appears in Together but is missing from the student page between the opening and the sort. The teacher can supply it orally, and the reading supports the mark, but the paper directions do not say how students receive that question. | Print `[[s06-P77a]]` before the independent-work directions or explicitly tell the teacher to read it aloud while students mark *Life in Berlin*. |
| `d078.md:47-59` | SOFT | content | `u06-2.md:111` distinguishes the two historical accounts from independent eyewitness testimony. Their credits identify their origins, but the teaching page never states that distinction when students combine the records. | Before the timeline, say that both records are historians' accounts and that neither provides independent eyewitness testimony. |
| `d078.md:75-83`, `d080.md:71-79` | SOFT | handoff | The home instructions keep “the slip” out of sight until the last step, then begin by correcting “the slip” or “your slip.” The pages rely on the family inferring which is yesterday's returned paper and which is today's sealed evidence. | Name the returned E77 and new E78 slips on day 78, and the returned E79 and new E80 slips on day 80. Keep only the new ticket and its reverse hidden. |
| `d080.md:63,79`, `items.csv:611` | SOFT | other | The E80 wording differs from `u06-2.md:45`. The plan asks two questions, while the row uses two imperative sentences. Both require sustained aid and an unanswered question about others, so the difference does not change what earns credit. | Restore the plan's two questions in `s06-X80`, retaining the evidence identifier and existing criteria. |

**Counts: 5 FIRM, 4 SOFT.** Repeated patterns count once overall. The following counts show every finding affecting each day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 77 | 2 | 1 |
| 78 | 2 | 2 |
| 79 | 4 | 0 |
| 80 | 3 | 2 |

**Data fixes for the lead:**

- `items.csv:686`, `s06-P80f`, version 1 to 2. Change the stem to “Check one detail against a second record. How did each source obtain its information? Can you establish that the second independently confirms the detail? Revise your supporting question in light of the comparison.” Require a shared detail, a supported judgment about independence or its uncertainty, and a relevant revision in `answer`, `steps` and `samples`. Retain the existing wrong example in `wrongs.csv:871`.
- `items.csv:611`, `s06-X80`, version 2 to 3. For wording consistency, use “Use E80. How did a repeated act help sustain hiding? What question about other people remains unanswered?” Keep the existing answer and look-fors.
- No change to `handbacks.csv` minutes or destinations. The proposed follow-up uses the existing guidance time.

**For the layer above:** none. The section and unit plans provide enough direction to repair these faults on the days and in their item rows.

**Checked / not checked:**

- Checked the section's day blocks, student goals, source reservations, practice rows, contrasts, sentence frames, exit goals, shorter versions, home versions and other-room directions against the four pages.
- Traced E76 through E80, the conference comparison, retained readings, error letters B, I, T, C, J, K and D, and the receiving pages. The five-minute Warm-up returns and additional five-minute guidance slots agree with `handbacks.csv:106-110,118`.
- Checked the day 86 handoff against `u06-4.md:230`, `sources-86.md:13-17` and `materials.csv:233`. The day 86 lesson file does not yet exist, so actual receipt there remains unverified.
- Both `dayshape.py report` checks found no fault in section 6.2 or days 77-80. Eight plan findings belonged to other sections. `frame.py check world-history-ii` returned zero failures.
- The full filtered `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. The scoped `lesson_course.py world-history-ii 77 80` rerun with browser printing disabled returned zero failures across the four days and their pieces. Printed fit remains unchecked.
- This was the promises and mechanical checks read. Independent timing and question-quality judgments belong to the other readers. No outside historical claim was needed to establish these findings. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:world-history-ii:77": {"courses/world-history-ii/u06-2/d077.md": "dd5b490595725a59"}, "day:world-history-ii:78": {"courses/world-history-ii/u06-2/d078.md": "ca5c591244acf8fe"}, "day:world-history-ii:79": {"courses/world-history-ii/u06-2/d079.md": "4d0622b496749d10"}, "day:world-history-ii:80": {"courses/world-history-ii/u06-2/d080.md": "6ecd94996415fef2"}} -->
