STATUS: PASS
Line: ss social-studies-grade-1 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/scope-and-sequence.md in full and every row of data/plans/social-studies-grade-1/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, all 20 grade 1 rows of data/progressions/social-studies.csv, social-studies-excluded.csv, the social studies lens, DEFAULTS.md, AGENTS.md read rules and the named MA 2018 and C3 codes. Units, spans, totals, weeks, codes, ladder and safety controls agree with the frame and the rows. The read found 6 FIRM, all places where the scope and days.csv contradicted each other (assessment windows, sensitivity day lists, the unit 7 opening retrieval). All 6 are fixed in the scope's home; verdict PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:17 / days.csv day 69 | FIRM | scope vs days.csv vs frame | Scope (and frame Days bullet) say every unit opens with a retrieval task inside its first day; unit 7 assumes ssk-talk-together but day 69's note has no retrieval (it sits on day 72) | days.csv day 69 note now opens "Retrieval task: kindergarten's talk rules and two points of view (ssk-talk-together), which the action cycle uses from day 70." |
| scope-and-sequence.md:70 | FIRM | scope vs days.csv (sensitivity) | Unit 3 sensitivity list (days 22, 24, 25) omits day 30, which days.csv flags for a sensitivity read (Hull House immigrant neighbors) | "days 22, 24, 25 and 30 (..., Hull House's immigrant neighbors)" |
| scope-and-sequence.md:119 | FIRM | scope vs days.csv (assessment) | Scope: unit 6 observation "over days 62 to 67"; days.csv day 67: "Days 62 to 66 are practice only. Score all six items from the fresh day 67 packet" | "observation task on day 67, with days 62 to 66 as practice, not scored" |
| scope-and-sequence.md:125 | FIRM | scope vs days.csv (sensitivity) | Unit 6 sensitivity list (56, 60) omits days 63 and 67, which days.csv flags (Ellis Island interviews, welcome and exclusion) | "days 56, 60, 63 and 67 (..., immigrants' welcome and exclusion)" |
| scope-and-sequence.md:138 | FIRM | scope vs days.csv (assessment) | Scope: day 79 "with day 77's comparisons noted"; days.csv day 79: "Day 77 comparisons are practice, not scored" | "day 77's comparisons are practice, not scored" |
| scope-and-sequence.md:154 | FIRM | scope vs days.csv (assessment) | Scope: unit 8 observation "over days 87 to 92"; days.csv day 92 scores revised records of item 1 on day 84 and item 2 on day 86 | "over days 84 to 92" |
| days.csv day 89 | SOFT | precision | "keeps money safe and pays a little for keeping it" reads as always paying; row says banks keep records and lend, and some accounts pay interest | Day layer may word it "keeps money safe, and some accounts pay a little"; not edited |
| days.csv day 69 | SOFT | precision | "born here, or became one later" leaves out citizenship at birth through a parent, which the row names; matches the frame wording, not false | none |
| scope-and-sequence.md:81 | SOFT | wording | "In these two cases the class elects a captain and takes a vote on an activity" does not match day 32's two cases (talk to agreement, a vote) | none |
| scope-and-sequence.md:4-5 | SOFT | wording | "95 lessons must sit in weeks 1 to 31" is muddled: all 96 sit in weeks 1 to 31 | none |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none

For the layers below:
- Frame "Models carried": timeline review in unit 3 (a leader's life in order) and unit 6 (dates of symbols) is not named in any days.csv note; unit plans s03/s06 should carry it.
- Day 30 names Hull House and Jane Addams as a withheld source (u03-3.md); the scope now names Hull House in the unit 3 sensitivity line, a teacher page only.
- Days.csv notes on days 8, 38, 39, 52, 53, 76 to 78, 88 to 92 carry day-layer scoring and revision mechanics; the day reads should confirm their minutes.

Checked:
- Units 8, names and order as frame; spans 10, 9, 12, 10, 12, 13, 12, 13 = 91; checks days 42, 94, 95; respond 43, 96; total 96 = frames.csv days; days 1..96 with no gaps.
- school_day weeks: 3 lessons a week, 4 in weeks 11, 21, 31 (31 x 3 + 3 = 96); check 1 school day 68 = week 14, check 2 school days 152 to 155 = week 31; unit week spans match calendar.csv; day 78 (school day 126) is six school days after day 74 (120).
- Every owned code of the 20 grade 1 rows placed and assessed in a unit observation; no code assessed before it is taught; extra codes only MA.1.T3.2a to c (lettered parts) and D4.1.K-2 (kindergarten review, named as such); MA.1.T4.1 to T4.3 excluded per social-studies-excluded.csv and absent.
- Code meanings checked in ma-hss-2018.txt and c3-indicators.txt (e.g. MA.1.T2.3 capital, MA.1.T3.2a to c, D2.Eco.9 banks, D2.His.1 time order).
- Facts: Tubman escaped 1849; Lincoln President 1861 to 1865; Huerta organizing from 1962 and her death on October 28, 2026 at 96 (confirmed by web search, e.g. OPB obituary 2026-10-28); Mankiller first woman Principal Chief 1985 to 1995; Statue of Liberty from France, dedicated 1886; Barnette 1943; Plyler v. Doe 1982; song lyric excerpts on day 65 correct.
- Safety controls (family structures, birthdays optional, no family photographs, made-up candidates, office holders by office, own-state method, Native nations present tense, beliefs not practiced, Pledge and singing optional, no status questions, class-chosen action through the school, money without shaming) carried to the days the frame places them.
- Every unit's first day carries a retrieval task (after the day 69 fix).
- Calendar stagger: ELA checks 16 and 32, math 19 and 30 as scope states.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv day 69 note: retrieval task for ssk-talk-together added at its start.
2. scope-and-sequence.md unit 3 sensitivity line: day 30 added.
3. scope-and-sequence.md unit 6 assessment: observation on day 67, days 62 to 66 practice.
4. scope-and-sequence.md unit 6 sensitivity line: days 63 and 67 added.
5. scope-and-sequence.md unit 7 assessment: day 77 comparisons practice, not scored.
6. scope-and-sequence.md unit 8 assessment: window days 84 to 92.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: social-studies-grade-1 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:social-studies-grade-1": {"docs/courses/social-studies-grade-1/scope-and-sequence.md": "7fc90c44968bd4a3", "data/plans/social-studies-grade-1/days.csv": "49383e3cf656bf9a"}} -->
