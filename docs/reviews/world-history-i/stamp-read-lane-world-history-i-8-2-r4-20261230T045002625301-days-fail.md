STATUS: FAIL
Line: days world-history-i 113-116

## Reader: clock (its own verdict: fail)

I read days 113 through 116 in full and traced each classroom part, shortened schedule, repair branch, no-copier route and home lesson. The ordinary schedules total 50 minutes each and the stated cuts produce 45 minutes. Day 115's mission repair overruns its five-minute allocation on either schedule. The other three days have no demonstrated hard timing or supervision fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-i/u08-2/d115.md:34-36,54,78` | FIRM | timing | The mission repair gives two minutes for P115-2(b), two minutes to revise the returned mission paper, then directs the teacher to check both pieces in the final minute while a writer explains. Section plan line 107 requires both checks. Even with only ten students needing repair, 10 × 2 written answers × 5 seconds = 100 seconds. The repair therefore needs at least 120 + 120 + 100 = 340 seconds against 300, before allowing separate attention to the explanation. In Warm-up this makes 60 + 30 + 90 + 340 = 520 seconds against 480. In Partners it makes 340 against 300. The 45-minute route retains the same overrun. | Within the existing five minutes, use minute 1 to answer (b), minute 2 to check those answers while students verify them against the order, minute 3 to revise the cued point, minute 4 to check revisions while students verify the evidence, and minute 5 for the explanation and corrections. Each ten-student scan takes 50 seconds. For a whole-class repair, give everyone the two explicit self-check criteria and use the individual scans for the ten priority papers. Apply this sequence in either repair slot. |
| `courses/world-history-i/u08-2/d113.md:15,26` and corresponding materials and preparation lines on days 114-116 | SOFT | other | All four pages name the board, marker, copier, stack cutter and private daily key. The relevant `materials.csv` rows cover student supplies, record sheets and slips, but omit these room supplies and the daily key. The equipment is named on the pages and the key is generated, so this does not prevent teaching. | Add one shared room-supplies row covering days 113-116 and name it in each materials header. Include the board, marker, copier, stack cutter and generated private daily key. |
| `courses/world-history-i/u08-2/d116.md:59` | SOFT | timing | The no-copier exit gives exactly 60 seconds to copy the network labels and symbols, 300 seconds to annotate and 60 seconds to collect. That consumes all 420 seconds. Copying the continental headings, geographic labels, symbols and connections from the board leaves little margin for a slower writer. | During the opening grid preparation, add the three neutral column headings. At the exit, keep the key visible and require students to copy only the four place names, symbols and connections before annotating. Preserve the five annotation minutes and collection minute. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 113 | 0 | 1 |
| 114 | 0 | 0 |
| 115 | 1 | 0 |
| 116 | 0 | 1 |

The shared materials finding is counted once on day 113. The day 114 marking observation is counted in the section report.

Data fixes for the lead: Add the following row to `data/plans/world-history-i/materials.csv` and add `Unit 8 room supplies` to the four corresponding materials headers.

```csv
Unit 8 room supplies,113,113 114 115 116,teacher,room,"Board, marker, copier, stack cutter and generated private daily key. Use covered board views without copies."
```

For the layer above: none. The section plan's five-minute repair permits the revised sequence.

Checked / not checked:
- **Day 113.** The full schedule is 10 + 8 + 7 + 14 + 5 + 6 = 50 minutes. With both repairs, 10 + 5 + 5 + 14 + 5 + 6 = 45. The exhibit scan takes 150 of 180 seconds. The shortened Together sequence takes 120 + 90 + 60 + 30 = 300 seconds. Both repair orders were checked.
- **Day 114.** The full schedule is 8 + 9 + 7 + 16 + 5 + 5 = 50 minutes. Dropping Partners gives 45. The attendance scan takes 150 of 180 revision seconds, and collection retains its own minute. The opening notebook sequence occupies students outside the shortened day's repair.
- **Day 115.** The full schedule is 8 + 10 + 7 + 14 + 5 + 6 = 50 minutes. With both repairs, 8 + 5 + 7 + 14 + 5 + 6 = 45. With one or no repair, omitting Partners also gives 45. The mission check fails within either slot as detailed above. The population repair, timeline practice and parallel partner work otherwise fit.
- **Day 116.** The full schedule is 10 + 10 + 18 + 5 + 7 = 50 minutes. Dropping Partners gives 45. Together takes 240 + 60 + 120 + 90 + 60 + 30 = 600 seconds. The smaller repair moves into the opening practice period.
- Home schedules total 37, 36, 35 and 40 minutes respectively. The day 115 home repair has one student, so its individual checks fit.
- Checked numbered folders, earlier papers, source sheets, matching two-up inserts, writing supplies and return procedures. The timing estimates assume the stated advance filing and simultaneous row collection. Actual classroom and copier performance were not measured.
- No unsafe student handling, required personal disclosure or prohibited simulation found. Mechanical checks and the other readers' substantive assignments were excluded as directed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 113 through 116 in order and independently solved the 26 relevant item rows, including the repeated readiness question, alongside the oral, partner, extension and home prompts. I compared the answers with the keys, scoring requirements, wrong-answer records, earlier instruction and everything students could see before answering. Two day 114 prompts disclose the judgments they are meant to elicit. The four exit tickets otherwise require students to apply what they learned to fresh evidence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| items.csv:915; d114.md:33,102 | FIRM | key | **s08-P114-1.** The entire required response can be copied from “Reed alone may change the amount.” The key requires Reed and sole authority over the amount. That single sentence supplies both. The student need not establish the relationship between the payment and the ruler’s power. This breaks lessons.txt 1 and 55. | Replace the agreement with “Under an invented agreement, Vale sends grain to Reed each harvest. Only the keeper of the seal may change the amount. Reed keeps the seal. Which ruler controls the tribute? What details show that power?” Require the connection between the seal holder and the authority to set payment. Retain the reversal in P114-5. |
| items.csv:917; d114.md:48-50,76,110 | FIRM | key | **s08-P114-3.** Before the student judges whether taking turns gave communities a choice, part (a) directs the student to identify who **compelled** whom in the Andes. Part (b) then asks what stayed **compulsory**. Both instructions settle the very yes-or-no judgment the teacher scans at line 50. Section plan line 91 requires asking whether rotation meant choice before explaining compulsion. This breaks lessons.txt 29 and 55. | Replace the stem with “(a) Mark who made each demand and who had to respond in Jamaica and the Andes. (b) Did taking turns give Andean communities a choice about sending workers? Use the source to explain what taking turns changed and what it left unchanged.” Keep both relationships, the rotation and the judgment about refusal in the key. |
| items.csv:881; d115.md:58,74 | SOFT | key | **s08-X115.** The Meets answer says the confederation chooses land uses today. The prompt asks students to describe the particular decision. The sample omits both the acquisition and its purpose, although the insert contains them. The scoring requirement itself is sound. This falls short of lessons.txt 6. | In both the answer and the positive sample, replace the generic sentence with “In 2025 the Taíno confederation announced that it had acquired land in Mayagüez for a planned community center.” Keep the dated Pueblo action, political consequence and revised claim. |

Counts: 2 FIRM, 1 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 113 | 0 | 0 |
| 114 | 2 | 0 |
| 115 | 0 | 1 |
| 116 | 0 | 0 |

Data fixes for the lead:

- `items.csv`, `s08-P114-1`, row 915. Replace `stem` as specified above. Set `answer` and the positive half of `samples` to “Reed controls the tribute because Reed holds the seal, and only its keeper can change the amount.” Set `steps` to `Needed for has it: Reed | connects possession of the seal to sole authority over the amount`.
- `wrongs.csv`, `s08-P114-1`, row 870. Change `note` to `Reed | connects possession of the seal to sole authority over the amount`.
- `items.csv`, `s08-P114-3`, row 917. Replace `stem` as specified above. Retain the existing answer, steps and samples.
- `items.csv`, `s08-X115`, row 881. Replace the generic Taíno sentence in `answer` and the positive half of `samples` as specified above.

For the layer above: none

Checked / not checked:

- **Day 113.** Checked R3, P113-1 through P113-5, X113 and the corresponding oral and home work. The earlier map and source work is established on d110.md:32-53, expedition reasoning on d112.md:41-51, land-use reasoning on d113.md:40-50 and market reasoning on d070.md:38. The fourth-grade `exit-68.md:21` explicitly identifies smallpox as a disease. The maize map supplies movements while leaving the field decision, market effect and evidentiary limit for the student.
- **Day 114.** Checked P114-1 through P114-5, the separate P114 mission inference, X114 and the corresponding oral and home work. Tribute is taught in `gold-salt-people.md:27` and d058.md:34-38. Source independence is taught on d078.md:43. Consent under orders is established on d111.md:41-49. The illness and labor interaction is developed on d114.md:42-50. The exit requires a new connection between two separate records.
- **Day 115.** Checked P115-1 through P115-5, both repair paths, X115 and the corresponding oral and home work. The maker’s position and limits are taught on d021.md:38, the difference between witnessing and reporting on d111.md:85, and the political consequence of coordinated resistance on d115.md:40. The language projects and reserved decision accounts support the requested comparisons.
- **Day 116.** Checked P116-1 through P116-5, X116 and the corresponding oral and home work. The route-evidence distinction appears on d038.md:46-55 and d112.md:32. Intermediaries are taught on d110.md:43. Compulsory rotation, provisioning and the trade network are developed on d114.md:50 and d116.md:41-47. The exit map requires the student to supply the labor, land-use and commercial mechanisms.
- Reviewed titles, spoken directions, source attributions, reverse sides, diagram labels, retained materials, examples, answer samples and scoring requirements. The source verification and access limitations are recorded in the section report. No additional factual or safety fault was established.
- Mechanical checks, timing and handoffs were left to the other readers as assigned. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read days 113 through 116 in full and in order, including their teacher, student, home, other-room and shorter-day instructions. Traced the incoming readiness and expedition work, every collected response, the next-day repairs, and the later response opportunities through day 125. The ordinary private returns and the separate day 114 papers agree with the handback ledger. Three day 116 promises remain unfulfilled.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d116.md:83`, `d117.md:35-37`, `d125.md:37-44` | FIRM | handoff | Day 116 sends E, L and P to day 117, then directs the teacher to log unresolved location and market errors separately. Day 117 provides the first repair. Day 125 has a field-mechanism repair for P, but no later day gives E or L another attempt. The error descriptions in the section 8.4 opener supply no working minutes. This breaks `lessons.txt:26`, which requires a named second try with its own minutes. | Add a second map task on a named later day. For example, reserve two minutes inside day 118's 21-minute independent block, one to distinguish the two Potosí locations on a fresh locator and one to restore the Pacific market connection on a separate sketch. Keep five minutes for the letter details and fourteen for the judgment. Name the retry in day 116 Tomorrow, day 117's follow-up, the receiving plan and day, and the item ledger. Preserve the existing P repair. |
| `d115.md:62,86`, `d116.md:15,36,59,63-67`, `materials.csv:276` | FIRM | handoff | The promised K correction requires yesterday's present-day decision. In the printed classroom the returned slip carries **Decisions** on its reverse. Without copies, day 115 collects only numbered answers. A student who omitted or denied the present decision can receive an answer containing no such evidence. Day 116 supplies no replacement account. At home the only named repair is the invented council case, which does not recover the Taíno decision. This loses the specific repair promised in `u08-2.md:45` and `d115.md:86`. | Name **Decisions** as a retained day 116 repair source. For K, reopen or redisplay the dated confederation announcement after the initial answer, identify its maker and correct the disappearance claim. Give the same instruction at home. Keep the council case for G. Add the retained insert to the day 116 materials and dependency lines. |
| `d116.md:79,105-109`, `LESSON-DAY.md:207-208` | FIRM | lost | Words and supports offers “The evidence connects these markets because ___.” The student page prints only the section's general source frame. The lesson-day rule explicitly requires the teacher's sentence frame on the student page too. | Print “The evidence connects these markets because ___.” immediately below `s08-P116-4`, retaining the general source frame. |

Counts: 3 FIRM, 0 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 113 | 0 | 0 |
| 114 | 0 | 0 |
| 115 | 0 | 0 |
| 116 | 3 | 0 |

Data fixes for the lead:

- `materials.csv:276`, `Unit 8 insert-115`, change `used_days` from `115` to `115 116`. State that the returned **Decisions** account is available for the day 116 K repair.
- Add the new second-attempt map practice to `items.csv` and corresponding E and L examples to `wrongs.csv` once its receiving day is settled. Give the two distinctions separate response space and criteria.
- `handbacks.csv:304` records the five-minute R4 Warm-up route but describes the alternate Partners route only in its note. Add the matching conditional Partners row for `109,117,s08-R4,Partners,5`, applicable at or below one third, with E116 taking Warm-up. Retain the existing complementary E116 rows at lines 290 and 314.

For the layer above: none beyond the unit-plan and goal-trace corrections in the section report.

Checked / not checked:

- Day 113 receives E112 and independently reopens R3 before the community account. The two five-minute repair routes agree with `handbacks.csv:285,303,310-311`.
- Day 114 receives E113 and retains the separate mission paper. Day 115 receives both day 114 papers, with distinct D and J repair opportunities, including the shorter route.
- Day 116 receives E115. Day 117 receives E116 and retains the separate hiring review. The missing subsequent E and L attempt is recorded above.
- Checked all four exit and home item references, source-sheet titles, practice references, collection instructions, supporting material rows and `drop_first` choices.
- Both day-shape reports were clear for these days. The scoped non-rendering lesson check reported zero failures in four days. The standard print check could not run in the read-only sandbox. The fallback frame check passed.
- Independent timing, blind question solving, historical source verification and rendered print inspection were outside this assigned handoff read. No findings rest on memory. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:113": {"courses/world-history-i/u08-2/d113.md": "e18021615c2e2203"}, "day:world-history-i:114": {"courses/world-history-i/u08-2/d114.md": "e982e0d228161f24"}, "day:world-history-i:115": {"courses/world-history-i/u08-2/d115.md": "f0e9f2a2f02a37fd"}, "day:world-history-i:116": {"courses/world-history-i/u08-2/d116.md": "895340a1ec9d5960"}} -->
