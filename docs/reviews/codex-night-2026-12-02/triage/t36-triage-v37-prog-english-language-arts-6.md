STATUS: DONE
Source: _scratch\codex-night\reports\v37-prog-english-language-arts-6.md
Counts: align 8, owner 1, stale 0, disagree 0.

### 1. data/progressions/ela.csv:203 e6-text-response-writing, e6-cite-evidence | align | standards

Why: Grade 6 already asks for two details explaining one change and one detail from each text supporting a comparison (docs/courses/english-language-arts-grade-6/s05.md:164, docs/courses/english-language-arts-grade-6/s05.md:166). The grade 7 standards require several pieces across an analysis and leave the number for an individual point open (data/standards/ccss-ela-standards-full.txt:67, :76, :172, :182).

Edit: data/progressions/ela.csv [skill_id=e6-text-response-writing, notes] | Limit: one piece of evidence per point; several pieces per point are grade 7. | Support each inference or explicit point with sufficient textual evidence and explain the connection. One well-chosen detail can support a short answer. Use further details when the claim or comparison needs them. Grade 7 requires several pieces across an analysis.

Edit: data/progressions/ela.csv [skill_id=e6-cite-evidence, notes] | One piece of well-chosen evidence per point is the grade 6 bar (several pieces is grade 7). | Support each inference or explicit point with sufficient textual evidence and explain the connection. One well-chosen detail can support a short answer. Use further details when the claim or comparison needs them. Grade 7 requires several pieces across an analysis.

Edit: data/progressions/ela.csv [skill_id=e7-text-response-writing, notes] | Grade 6 applied grade 6 reading standards with one piece per point; grade 7 applies grade 7 standards with several. | Grade 6 used enough evidence for the claim or comparison. Grade 7 applies its reading standards with several pieces across an analysis.

Ripple: data/progressions/ela.csv:231, data/progressions/parts/ela-68.csv:2, data/progressions/parts/ela-68.csv:25, data/progressions/parts/ela-68.csv:53, docs/courses/english-language-arts-grade-6/frame.md:116, docs/courses/english-language-arts-grade-7/frame.md:85, docs/courses/english-language-arts-grade-7/frame.md:127, docs/courses/english-language-arts-grade-7/frame.md:147, data/plans/english-language-arts-grade-7/ledger.csv:65. The grade 7 retrieval wording is also quoted in docs/reviews/frame-library-and-research-skills-grades-6-to-8-codex-2026-11-25.md.log:4666, docs/reviews/frame-media-arts-grades-6-to-8-codex-2026-11-25.md.log:5897 and docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:5324 (dated records). The grade 7 assessment also uses “several pieces for each point” for a specific two-point item at docs/courses/english-language-arts-grade-7/s01.md:110.

### 2. data/progressions/ela.csv:172 e5-narrative, e6-narrative-writing | align | ladder

Why: The grade 5 handoff assigns point of view a year early. The grade 6 and 7 rows already put the introduction of a narrator in grade 6 and deliberate establishment of viewpoint in grade 7, matching W.6.3a/c/d and W.7.3a (data/progressions/ela.csv:199, data/progressions/ela.csv:227, data/standards/ccss-ela-standards-full.txt:398, :400, :401, :426).

Edit: data/progressions/ela.csv [skill_id=e5-narrative, notes] | Limit: grade 6 adds point of view and relevant descriptive detail across a whole narrative. | Grade 6 adds transitions that signal shifts in time or setting and uses relevant descriptive details. Grade 7 explicitly establishes a point of view.

Ripple: data/progressions/parts/ela-35.csv:82.

### 3. data/progressions/ela.csv:206 e6-pronouns | align | standards

Why: L.6.1c targets inappropriate shifts, and the unit key changes the pronoun only when it identifies the wrong person or the wrong owners (data/standards/ccss-ela-standards-full.txt:787, docs/courses/english-language-arts-grade-6/s01.md:147).

Edit: data/progressions/ela.csv [skill_id=e6-pronouns, notes] | no shifts in pronoun number and person (c) | recognizing and correcting inappropriate shifts in pronoun number and person while preserving intended changes of referent (c)

Ripple: data/progressions/parts/ela-68.csv:28.

### 4. data/progressions/ela.csv:191 e6-technical-words | align | standards

Why: RI.6.4 asks for meaning in context, while L.6.6 also requires accurate use (data/standards/ccss-ela-standards-full.txt:175, :805). Day 45 already requires students to use an academic word and a domain word in new sentences and speak one sentence (docs/courses/english-language-arts-grade-6/s02.md:70).

Edit: data/progressions/ela.csv [skill_id=e6-technical-words, notes] | Limit: meaning in context; analysing the impact of a word choice on tone in nonfiction is grade 7. | For RI.6.4, determine figurative, connotative and technical meanings in context. For L.6.6, gather vocabulary knowledge and accurately use grade-appropriate academic and domain-specific words and phrases in speaking and writing. Grade 7 adds analysis of word choice's impact on meaning and tone in nonfiction.

Ripple: data/progressions/parts/ela-68.csv:13.

### 5. data/plans/english-language-arts-grade-6/days.csv:4 e6-cite-evidence, e6-reading-range, e6-text-response-writing | align | downstream agreement

Why: Day 2's chapter map and the editorials, radar sources and profile on days 39, 64 and 88 use a single text type (docs/courses/english-language-arts-grade-6/u01-1.md:101, docs/courses/english-language-arts-grade-6/s02.md:281, docs/courses/english-language-arts-grade-6/s03.md:195, docs/courses/english-language-arts-grade-6/s04.md:193). Keep the edition notes and log work on days 1 and 3, the Yu source-note work on days 4 and 5, the mixed readings on days 71 and 95, and the explicitly retained records, including day 7's informational log and the portfolio codes in units 5 and 6 (docs/courses/english-language-arts-grade-6/u01-1.md:88, :91, :114, docs/courses/english-language-arts-grade-6/u01-2.md:119, :132, :156, docs/courses/english-language-arts-grade-6/s03.md:263, docs/courses/english-language-arts-grade-6/s04.md:263, docs/courses/english-language-arts-grade-6/s05.md:31, docs/courses/english-language-arts-grade-6/s06.md:30).

Edit: data/plans/english-language-arts-grade-6/days.csv [day=2, codes] | RL.6.3; RL.6.2; RL.6.10; RI.6.10 | RL.6.3; RL.6.2; RL.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=7, codes] | RL.6.2; RL.6.1; RI.6.1; RL.6.10; RI.6.10 | RL.6.2; RL.6.1; RL.6.10; RI.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=28, codes] | RL.6.3; RL.6.2; RL.6.10; RI.6.10 | RL.6.3; RL.6.2; RL.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=34, codes] | RI.6.2; RL.6.1; RI.6.1; W.6.9; W.6.9a; W.6.9b; W.6.10 | RI.6.2; RI.6.1; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=36, codes] | RI.6.2; W.6.9; W.6.9a; W.6.9b; W.6.10; RI.6.4; L.6.6 | RI.6.2; W.6.9; W.6.9b; W.6.10; RI.6.4; L.6.6

Edit: data/plans/english-language-arts-grade-6/days.csv [day=37, codes] | RI.6.6; RL.6.1; RI.6.1 | RI.6.6; RI.6.1

Edit: data/plans/english-language-arts-grade-6/days.csv [day=39, codes] | RI.6.8; SL.6.3; W.6.9; W.6.9a; W.6.9b; W.6.10; RI.6.4 | RI.6.8; SL.6.3; W.6.9; W.6.9b; W.6.10; RI.6.4

Edit: data/plans/english-language-arts-grade-6/days.csv [day=41, codes] | RI.6.8; SL.6.3; RI.6.6; W.6.9; W.6.9a; W.6.9b; W.6.10 | RI.6.8; SL.6.3; RI.6.6; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=42, codes] | W.6.1; W.6.1a; W.6.1b; W.6.1c; W.6.1d; W.6.1e; W.6.9; W.6.9a; W.6.9b; W.6.10 | W.6.1; W.6.1a; W.6.1b; W.6.1c; W.6.1d; W.6.1e; W.6.9; W.6.9a; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=47, codes] | RI.6.4; L.6.6; RI.6.6; RL.6.1; RI.6.1 | RI.6.4; L.6.6; RI.6.6; RI.6.1

Edit: data/plans/english-language-arts-grade-6/days.csv [day=49, codes] | W.6.1; W.6.1a; W.6.1b; W.6.1c; W.6.1d; W.6.1e; W.6.9; W.6.9a; W.6.9b; W.6.10 | W.6.1; W.6.1a; W.6.1b; W.6.1c; W.6.1d; W.6.1e; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=63, codes] | W.6.7; W.6.8; RI.6.4; L.6.6; RL.6.10; RI.6.10 | W.6.7; W.6.8; RI.6.4; L.6.6; RI.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=64, codes] | W.6.7; W.6.8; RL.6.1; RI.6.1; W.6.9; W.6.9a; W.6.9b; W.6.10; L.6.4b | W.6.7; W.6.8; RI.6.1; W.6.9; W.6.9b; W.6.10; L.6.4b

Edit: data/plans/english-language-arts-grade-6/days.csv [day=66, codes] | W.6.7; W.6.8; W.6.9; W.6.9a; W.6.9b; W.6.10 | W.6.7; W.6.8; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=69, codes] | W.6.7; W.6.8; W.6.9; W.6.9a; W.6.9b; W.6.10 | W.6.7; W.6.8; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=70, codes] | W.6.7; W.6.8; W.6.9; W.6.9a; W.6.9b; W.6.10 | W.6.7; W.6.8; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=87, codes] | RI.6.3; RL.6.1; RI.6.1; RL.6.10; RI.6.10 | RI.6.3; RI.6.1; RI.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=88, codes] | RI.6.3; W.6.9; W.6.9a; W.6.9b; W.6.10 | RI.6.3; W.6.9; W.6.9b; W.6.10

Edit: data/plans/english-language-arts-grade-6/days.csv [day=93, codes] | RI.6.5; W.6.9; W.6.9a; W.6.9b; W.6.10; L.6.4; L.6.4a; L.6.4b; L.6.4c; L.6.4d; L.6.5b | RI.6.5; W.6.9; W.6.9b; W.6.10; L.6.4; L.6.4a; L.6.4b; L.6.4c; L.6.4d; L.6.5b

Edit: data/plans/english-language-arts-grade-6/days.csv [day=94, codes] | RI.6.3; L.6.4; L.6.4a; L.6.4b; L.6.4c; L.6.4d; L.6.5b; W.6.9; W.6.9a; W.6.9b; W.6.10 | RI.6.3; L.6.4; L.6.4a; L.6.4b; L.6.4c; L.6.4d; L.6.5b; W.6.9; W.6.9b; W.6.10

Ripple: docs/courses/english-language-arts-grade-6/s01.md:287, docs/courses/english-language-arts-grade-6/s01.md:292, docs/courses/english-language-arts-grade-6/s01.md:313, docs/courses/english-language-arts-grade-6/s02.md:276, docs/courses/english-language-arts-grade-6/s02.md:278, docs/courses/english-language-arts-grade-6/s02.md:279, docs/courses/english-language-arts-grade-6/s02.md:281, docs/courses/english-language-arts-grade-6/s02.md:283, docs/courses/english-language-arts-grade-6/s02.md:284, docs/courses/english-language-arts-grade-6/s02.md:289, docs/courses/english-language-arts-grade-6/s02.md:291, docs/courses/english-language-arts-grade-6/s03.md:194, docs/courses/english-language-arts-grade-6/s03.md:195, docs/courses/english-language-arts-grade-6/s03.md:197, docs/courses/english-language-arts-grade-6/s03.md:200, docs/courses/english-language-arts-grade-6/s03.md:201, docs/courses/english-language-arts-grade-6/s04.md:192, docs/courses/english-language-arts-grade-6/s04.md:193, docs/courses/english-language-arts-grade-6/s04.md:198, docs/courses/english-language-arts-grade-6/s04.md:199. Refresh these generated day tables from days.csv. Finding 6 gives the combined day 123 replacement.

### 6. docs/courses/english-language-arts-grade-6/s05.md:300 e6-compare-genres, day 123, E123 | align | standards

Why: E123 asks how three poems use human actions to convey wind, and its key accepts sound and movement without requiring a difference in form or genre. Days 122 and 134 already ask how a story and a poem approach the same topic, as RL.6.9 requires, and the unit carries its earlier nonfiction component separately (docs/courses/english-language-arts-grade-6/s05.md:299, :165, :152, data/standards/ccss-ela-standards-full.txt:74).

Edit: data/plans/english-language-arts-grade-6/days.csv [day=123, skills] | e6-word-meaning-lit; e6-compare-genres; e6-text-response-writing | e6-word-meaning-lit; e6-text-response-writing

Edit: data/plans/english-language-arts-grade-6/days.csv [day=123, codes] | RL.6.4; L.6.5; L.6.5a; L.6.5c; RL.6.9; W.6.9; W.6.9a; W.6.9b; W.6.10 | RL.6.4; L.6.5; L.6.5a; L.6.5c; W.6.9; W.6.9a; W.6.10

Edit: docs/courses/english-language-arts-grade-6/s05.md | E123, RL.6.4; L.6.5a; RL.6.9; W.6.9a | E123, RL.6.4; L.6.5a; W.6.9a

Ripple: docs/courses/english-language-arts-grade-6/s05.md:268 (generated day table).

### 7. data/progressions/ela.csv:188 e6-reading-range | align | downstream agreement

Why: The frame and scope explicitly reuse unflagged spring records, allow day 11 for remaining private checks and keep weekly untimed rereading for everyone (docs/courses/english-language-arts-grade-6/frame.md:70, docs/courses/english-language-arts-grade-6/scope-and-sequence.md:54, docs/courses/english-language-arts-grade-6/s01.md:72). The earlier course correction already settled who gets a fresh sample (docs/reviews/sequence-english-language-arts-grade-6-fixes-2026-11-15.md:18).

Edit: data/progressions/ela.csv [skill_id=e6-reading-range, notes] | Fluency is kept up, not retaught: once a week partners reread a short passage of the anchor aloud, and in the first two weeks a one-minute oral reading check (the teacher holds the watch) flags any student below about 112 words correct a minute for a closer look (the fall 25th percentile for grade 6 in Hasbrouck and Tindal, 2017; the cut is ours, untested). | Reuse grade 5 spring oral-reading records. On days 7 to 10, take a private one-minute sample only for pupils with missing or flagged records, with day 11 for any remainder. On a fresh grade 6 fall sample, a rate below about 112 correct words per minute prompts a closer look. This is the grade 6 fall 25th percentile in Hasbrouck and Tindal, 2017. The local cutoff is untested. Keep weekly untimed partner rereading of a short anchor passage for everyone.

Ripple: docs/APPROACH-ELA.md:140 (first-two-weeks wording), docs/reviews/ela-6-spine-2026-11-11.md:86, docs/reviews/ela-6-spine-2026-11-11.md:130, docs/reviews/progression-ela-reconcile-2026-11-13.md:24, docs/reviews/baseline-1-ela-2026-11-14.md:226, docs/reviews/sequence-english-language-arts-grade-6-2026-11-15.md:110 (dated records).

### 8. data/progressions/ela.csv:194 e6-media-integrate | owner | downstream agreement

Why: The progression requires a recording in every unit, while unit 4 uses an engraving and offers audio with print for access (docs/courses/english-language-arts-grade-6/s04.md:176, :180, :288). SL.6.2 specifies what students explain about a source and leaves the frequency open, so removing the six-unit requirement is a choice about practice time (data/standards/ccss-ela-standards-full.txt:585, docs/courses/english-language-arts-grade-6/s03.md:229, docs/courses/english-language-arts-grade-6/s06.md:248, :276).

Edit: data/progressions/ela.csv [skill_id=e6-media-integrate, notes] | and on one short recorded clip per unit | and on the unit 3 forecasting recording as a supported listening application. In unit 6, integrate the warning text, a display and a recorded explanation, explaining what the recording contributes

Ripple: data/progressions/parts/ela-68.csv:16.

Options: Keep one short recording with a media-analysis task in each unit and schedule the missing tasks, or require this practice in the existing forecasting and warning work.

Recommend: Use the forecasting and warning work because students already explain what the recording adds in each.

### 9. data/progressions/ela.csv:200 e6-produce-publish | align | downstream agreement

Why: The frame retrieves grade 5’s two pages in unit 1, and the scope protects three-page sittings on days 78 and 149 (docs/courses/english-language-arts-grade-6/frame.md:61, docs/courses/english-language-arts-grade-6/scope-and-sequence.md:56, docs/courses/english-language-arts-grade-6/s01.md:75, docs/courses/english-language-arts-grade-6/s03.md:91, docs/courses/english-language-arts-grade-6/s06.md:256). The earlier course decision explicitly settled this schedule (docs/reviews/sequence-english-language-arts-grade-6-reconcile-2026-11-15.md:59).

Edit: data/progressions/ela.csv [skill_id=e6-produce-publish, notes] | Typing climbs across the year (about one typed page early in the year, two by midyear, three in one sitting by spring) so that the three pages are reachable. | Retrieve grade 5's two-page keyboarding in unit 1. Type three ordinary pages in one sitting in unit 3 on day 78 and apply the same demand in unit 6 on day 149.

Ripple: docs/reviews/ela-6-spine-2026-11-11.md:101, docs/reviews/progression-ela-reconcile-2026-11-13.md:29, docs/reviews/baseline-1-ela-2026-11-14.md:73, docs/reviews/baseline-1-ela-2026-11-14.md:74, docs/reviews/baseline-1-ela-2026-11-14.md:83, docs/reviews/sequence-english-language-arts-grade-6-reconcile-2026-11-15.md:59 (dated records of the earlier schedule).

Owner list:

8. Should every unit include a recording that students analyze, or should the course require that work in forecasting and warnings? Use the two planned units.
