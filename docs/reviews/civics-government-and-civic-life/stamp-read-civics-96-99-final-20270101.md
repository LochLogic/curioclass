STATUS: PASS
RIPPLE: none

# Final read: civics section 6.4 folder, days 96 to 99 (course-level check 2), 2027-01-01

**Verdict: PASS after fixes.** One cold reader read days 96 to 99, their private guide, their data rows, the section
and unit plans, and days 95 and 100. Every question was solved before its key was read. Three serious faults were found
and all three are fixed. Not stamped. Five items need a blind key read.

| Day | Verdict |
|---|---|
| 96 | PASS as written. Sums, minutes, returns and marking all agree. |
| 97 | PASS after one serious fix. |
| 98 | PASS after one serious fix and one small one. |
| 99 | PASS after one serious fix and three small ones. |

## Serious faults, all fixed

| File | What was wrong | The fix |
|---|---|---|
| `d097.md`, side 1, and `d099.md` | sC-E97-2 asks students to apply the 22nd Amendment's service rule to 31 and 21 months, and sC-P99-6 to 35 months. The rule was printed nowhere on days 97 or 99. It was last taught on days 53 to 63. `sources.csv` row C97S2 lists the text for printing on day 97, and it had been left off. | The powers sheet now prints section 1 in our words. Day 99 sends students back to it in the Change directions and in On your own. Both credits name it. |
| `d098.md`, kite case and At home | sC-X98 (a) asks how a sponsor's interest and an objection affect a claim about "everyone". Only the small Messages group met the speaker's purpose that day, and nobody was taught that one exception defeats the claim. | The teacher now asks the whole class who gains if voters believe the headline, and says that one real exception defeats a claim about everyone. The home repair says the same. |
| `key-course-2.md` and `items.csv`, sC-P99-8 | The sample replaced an eight-year service cap with an election limit, then gave North's single election as the reason. That detail does not show the cap is wrong. | The reason is now Lake: 21 months, then two wins, which is more than eight years. |

## Small faults, fixed

- sC-P99-1: the sample never answered "how credible" and turned a survey into one visitor. It now judges the claim and uses the survey.
- sC-P99-8: the stem said "the second paper". It now says "your powers sheet".
- Day 98: students are told to take the kite page out of the folder before it is used.

## Small faults, left

- Day 99's exit gives 15 seconds a desk for 30 slips, walking included. Time it in a trial.
- Day 99's tie ticket allows three minutes to read and write two links. Time it too.
- Candidate Vale on day 96 shares a name with the invented Judge Vale on day 92.
- sC-P98-5 says "registered members" where "registered voters" would be plainer.
- Teacher pages of days 98 and 99 are 858 and 919 words without At home. "The day" alone stays under 750 on all four days, and each whole page is under 1,200.

## Facts and sources

- The National Constitution Center account supports the custom, four elections from 1932 to 1944, the wartime reason, 1947 and 1951. Its amendment page supports the two limits.
- Article I, section 8 supports the weights, coinage and necessary and proper summary.
- The McCulloch quotation matches the opinion at Cornell word for word. Wikisource's page marks place it on page 421.
- Fairness: the towns, residents and future Presidents are invented and named as such. Nobody is asked about politics, status or family.

**Browser checks owed:** none.

## Questions that need a blind key read

- sC-E97-2: stem and key unchanged, but the sheet now prints the rule it applies.
- sC-P99-6: unchanged, but students now have the printed rule.
- sC-P99-1: key and sample changed.
- sC-P99-8: stem, key and sample changed.
- sC-X98: unchanged, but the teaching before it changed.

## Owed notes

- The note that day 96 returns s06-X95 and the marked attempt is met. Day 98 repairs its misses in the warm-up.
- Nothing new is owed to another section. Day 100 picks up day 99's correction move and stores the timeline and chart.

## Checks

- `lesson_course.py civics-government-and-civic-life 96 99`: 0 failures in 4 days.
- `plan.py check civics-government-and-civic-life`: exit 0, no failures.
- `rows.py check`: 32,873 files, 0 problems. (`lesson.py rows` is not a command. It prints help.)
- `kit21.py check`: 0 failures. Reading alone on days 96 to 99: 302, 358, 222 and 208 words, limit 400.

Not checked: a class trial and large print. Days 90 to 95 and their sheets were read for handoffs and early leaks, not
given a second final read. No text or case held for days 96 to 99 appears in them.

<!-- read-kind days -->
<!-- read-hashes {"day:civics-government-and-civic-life:96": {"courses/civics-government-and-civic-life/u06-4/d096.md": "bcf168347a604580"}, "day:civics-government-and-civic-life:97": {"courses/civics-government-and-civic-life/u06-4/d097.md": "ca39df7c7afd609b"}, "day:civics-government-and-civic-life:98": {"courses/civics-government-and-civic-life/u06-4/d098.md": "71a08b6183540aad"}, "day:civics-government-and-civic-life:99": {"courses/civics-government-and-civic-life/u06-4/d099.md": "ce8e5b1b994a067b"}} -->
