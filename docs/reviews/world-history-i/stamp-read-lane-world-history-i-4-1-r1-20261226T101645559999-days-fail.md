STATUS: FAIL  
Line: days world-history-i 50-52

I read days 50, 51 and 52 in order, including teacher, student and home instructions, all 24 associated practice and exit items, their wrong-answer records, source sheets, evidence cards and relevant incoming and outgoing handoffs. All three have the intended `sources` engine and genuine guided checks. Two additional FIRM findings remain at the day layer. The section-origin defects above are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d052.md:49–57 | FIRM | timing | The full day allocates five minutes for repair and thirteen for independent reading and writing, consuming all 18 minutes. The teacher must additionally introduce Zen, review calligraphy and explain the limitation of devotional evidence. Partners likewise allocates 1 + 1 + 2 = 4 minutes before allowing anything for the opening authority question. Even 30 seconds for each introduction gives 50 + 0.5 + 0.5 = 51 minutes. Taking the first half-minute from solo writing leaves 12.5, below the 13-minute floor. | Move the Zen and calligraphy explanation and P52e into Teach. Allocate four minutes to government and the invasions including P52e, four to Todai-ji and two to the arts and attribution. Keep the full 5 + 13 independent block and the four-minute partner exchange. |
| days.csv:53; items.csv:394–395 | FIRM | lost | The `shows` field assigns the entire goal, including restoration, sculpture and Zen writing, to X52a. X52a asks only about political roles and invasion outcomes. The arts evidence is X52b. `data/plans/README.md:76` makes each mapping a claim that the named item actually asks for that goal. | Split `shows` at the restoration clause and use the corresponding A2c, A2d and A2e items for the second clause, as specified below. Retain X52b as the judged detachable exit box under the established storage convention. |
| d050.md:11,85 | SOFT | timing | The header identifies the entire seven-minute research and comparison part as the first cut. The body protects both repairs. The section plan names only the comparison. | Set `drop_first` to `Together: extra comparison`. State the actual shortened schedule once the unit allocation is settled. |
| d050.md:58 | SOFT | engine | The four, four and five minutes of individual work leave no explicit allowance for reading the additional armor detail or gathering research sheets. | Give the detail at the end of the guided caption work or print it beside P50h. Have students submit the sheet as they receive the exit slip. |
| d050.md:93; d051.md:31 | SOFT | handoff | The return addresses examination access and permits a payment comparison, but gives no clear response to an E50a-only miss when the whole class is repairing D. The student still has a repair slot. | Add a parallel prompt asking which payment would weigh less on a long trip. Have students with that flag mark and explain the difference during the same five-minute return. |
| d051.md:33,102 | SOFT | engine | P51a is a real retrieval question, but the day does not explicitly require a visible response before recapping filial piety. The section at u04-1.md:86 says everyone shows it. | Require a private one- or two-word jot from everyone, scan it, then review the term. |
| d051.md:88 | SOFT | handoff | Tomorrow mentions O and J but omits T, even though wrongs.csv:213 and the next day's warm-up provide a repair for decorative-only readings. | Add the sign “Both marks were just decoration” and direct those students to identify a reader's purpose on day 52. |
| d052.md:125–127; sources-52.md:16 | SOFT | content | The independent audience task supplies both the audience and general purpose in the description. A student can extract most of the response before reasoning about a feature. This is guided-to-independent practice with a further evidence requirement. | Describe a sermon alongside rules for shared daily conduct. Let students infer who would use them and cite the relevant feature. |
| d052.md:90 | SOFT | handoff | Tomorrow omits the explicit R contrast. Day 53 does provide it, so the repair has a receiving slot. | Add “If a student calls every statue Zen, distinguish the named Zen writer from the unattributed statue.” |

Counts: 2 FIRM, 7 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 50 | 0 | 3 |
| 51 | 0 | 2 |
| 52 | 2 | 2 |

**Data fixes for the lead**

- In `days.csv`, day `52`, replace `shows` with `Explain Kamakura Japan: shogun and samurai, the failed Mongol invasions of 1274 and 1281 = s04-X52a s04-A2a s04-A2b; rebuilding temples destroyed in war (Todai-ji), Buddhist sculpture and Zen-influenced calligraphy and art = s04-A2c s04-A2d s04-A2e`.
- Keep `items.csv:s04-X52b` as `practice`, `judged=teacher`, blank `path`. The exit-box convention in `data/plans/README.md:30–32` specifically requires this. Its printed task and return remain intact.
- Retain handbacks.csv:126–136,146. Their named return slots exist.

**For the layer above**

The section's E50 exposure, J repair, source attribution and short-path findings affect these days. No additional change to a course goal or standard is needed.

**Checked / not checked**

- `dayshape.py shape` confirms the default `sources` engine, a 13-minute individual floor and a Together check. Neither verbose shape report named an in-scope fault.
- The requested `lesson.py check` stopped because no writable temporary directory was available. `frame.py check world-history-i` returned zero failures. The individual nonprinting lesson and piece checks returned no failures or notes for all 13 files. The full repository-wide nonprinting retry was still running at the last check. Printed page and slip fit remain unverified.
- All 24 day-specific item IDs appear in their lessons. I checked the incoming day 49 instructions, day 53's receiving repair and day 56's reuse of the East Asian sources.
- Day 50 retrieves source checks and earlier contrasts at lines 32–38, scans and corrects payment marks at 46–48, assigns independent source decisions at 56–58 and collects E50 at 62. Day 49's developing groups are explicitly prioritized.
- Day 51 retrieves preparation and filial piety at 31–33, checks both credits at 45–47, protects thirteen minutes of individual argument at 51 and collects E51 at 59. Day 52 receives it.
- Day 52 retrieves conquest and rule at 31–33, checks every chronology mark at 45–47 and collects both E52 components at 61. Day 53:31,51 returns the two pieces and provides repair time.
- No dangerous student activity, religious enactment or required personal disclosure found. The adult handles the paper cuts. No factual picture contradiction found.

**Timing arithmetic**

| Day | Classroom allocation | Short path | One-adult and home checks |
|---|---|---|---|
| 50 | 10 + 9 + 6 + 7 + 13 + 5 = 50. The two readiness repairs receive 5 + 1 + 4 and 6 + 4. | Both needed leaves 50. Section finding above. | Thirty one-mark household checks in 60 seconds allow two seconds each. Scanning simultaneous marks is feasible. Research and exit marking are 30 × 20 seconds × 2 = 20 minutes. Prep 5 + 3 = 8. Home 9 + 7 + 6 + 13 + 5 = 40. |
| 51 | 6 + 9 + 7 + 18 + 5 + 5 = 50. The independent block contains 5 group + 13 solo. | Dropping Partners gives 45. | Two minutes of the seven-minute guided block would allow four seconds per student's pair of credit marks. Partner turns run concurrently. Marking 30 × 20 seconds = 10 minutes. Prep 5 + 3 = 8. Home 5 + 9 + 6 + 13 + 5 = 38. |
| 52 | 6 + 10 + 7 + 18 + 4 + 5 = 50 before the extra instructions identified above. | Dropping Partners gives 46 before the additional teaching. | Two minutes permit four seconds per student's two chronology marks. The other students have named annotation work during repair. Marking 30 × 20 seconds = 10 minutes. Prep 6 + 3 = 9. Home 5 + 10 + 6 + 13 + 5 = 39. |

The exits use simultaneous written responses. Even allowing 30 seconds each to distribute and collect leaves four minutes for short phrases. No individual oral round is required. These are feasibility calculations, not classroom measurements.

**Exit-by-exit teaching and answer check**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| X50a | d050.md:40–48,121–123 | The market reading, spoken payment model, source sheet and E50 card. The merchant's journey is new. Students must infer the transport advantage. Pass. |
| X50b | d050.md:40,121 | The study explanation, market and office reading, and card-50.md:10. The card supplies the cost barrier accepted by the look-for. FIRM counted in the section report. |
| X51a | d051.md:37,43–51,104–106 | The two practice works, model, source sheet and E51 card. The reserved landscape and later writer appear only on the card. Students must distinguish their dates and interpret their different contributions. Pass, subject to the catalog correction above. |
| X51b | d051.md:39,108 | The debate note, spoken explanation, practice materials and E51 card. The reading is closed. The ticket supplies no answer about borrowing or disagreement. The general explanation is taught, although the planned J repair needs a specific contrast. |
| X52a | d052.md:37,113–115 | Court and invasion accounts, chronology, supporting question and E52 card. Students must connect the invented headquarters and court clues to the roles and interpret the two withdrawals. Pass. |
| X52b | d052.md:39,53,117–125 | Temple accounts, Zen description, independent task, card and detachable box. The new donations and counsel clues require students to connect rebuilding to worship and artistic work and distinguish the arts' functions. The box is withheld until the exit. Pass. |

The relevant practice questions draw on day 1:34–38, day 11:39–53, day 18:38, day 23:37–38, day 35:37 and day 37:46–47, alongside the current teaching lines above. I found no further untaught exit requirement or key that rejects a supported answer. The historical checks and source limitations are recorded in the section report. No additional factual judgment rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:50": {"courses/world-history-i/u04-1/d050.md": "dbe86ba47716bc53"}, "day:world-history-i:51": {"courses/world-history-i/u04-1/d051.md": "17311a242ca530aa"}, "day:world-history-i:52": {"courses/world-history-i/u04-1/d052.md": "87e0b6c952a7195d"}} -->
