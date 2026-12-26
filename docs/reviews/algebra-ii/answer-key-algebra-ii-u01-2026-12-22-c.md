# Blind key read: Algebra II unit 1, changed items (2026-12-22, c)

Run: algebra-ii-u01-20261222-3. Items: 2 (s01-E2, s01-E3). Both solved cold, both match the key. The tool listed no other item and no context line.

**Exposure:** none. Project files opened before reveal: CLAUDE.md files (loaded by the session), the job file, docs/pipeline/briefs/key-read.md, packet.md and answers.csv.

## Comparison

- **s01-E2: agrees.** (a) a(1) = 19, a(n) = a(n-1) - 4, a(4) = 7. (b) g(n) = 28(0.5)^n, g(3) = 3.5. (c) start 7, add 4, recurrence for n at least 2, explicit rule 7 + 4(n-1) for n at least 1, 23 places. The item now asks for both sets of integers in (c), which is where the steps score them. "Stage 1" fixes the starting index.
- **s01-E3: agrees.** Doubling rule, 72, 63, 12 below, revised rule adding 24, 84. The item asks for each scored part: quantities, a reason for the rule, both forms, domain, total with steps, comparison, whether the rule holds, revision, stage 4 and a limit. The assumption fits the 60 given (36 + 24), and nothing in Part 1 shows it. A second sound limit earns credit.

## Blocking faults

None.

## Small faults (stage: data, the item rows)

1. **s01-E2, domains in (a) and (b).** The answer prints domains there, but only (c) asks for them and the steps score them only in (c). Add to the answer: "The domains in (a) and (b) are not asked for and not scored."
2. **s01-E2, equal forms.** The answer names only 4n + 3. The section plan's look-fors already accept equivalent rules, so this cannot fairly cost a student. Add: "a(n+1) = a(n) - 4 for n at least 1, a(n) = 23 - 4n written beside the recurrence, 28/2^n, and t(n+1) = t(n) + 4 for n at least 1 are also right."
3. **s01-E3, a sound limit.** "Another sound limit" has no example of one that is too vague. Add: "'It might be wrong' alone is not a limit; it must name something about this display or its data."
4. **s01-E3, equal forms of the revised rule.** Add: "R(n) = 36 + 24(n-2) for n at least 2, or the rule in clear words, is right."

## Not checked

The day 13 page is not written, so the printed layout and the separate Part 2 sheet were not seen; only the words were judged. The unit-wide checks for a full read were not done. After reveal I opened AGENTS.md and docs/courses/algebra-ii/s01.md.

**Rule slip:** after reveal I used one file-name search and one text search in docs/courses/algebra-ii to find the section plan, and shell commands to print the two briefs. No answer was seen before reveal.
