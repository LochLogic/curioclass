STATUS: FAIL
Line: section world-history-ii 5.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine non-day pieces, both day pages, the unit plan, the relevant course rules and the supporting data. For one adult and 30 students, the ordinary printed schedules have workable overall totals. The day 59 opening scan exceeds its allocation, and the route without a printer lacks the preparation time needed to supply private exit evidence. Both faults affect the shortened schedule too.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:80`, `d059.md:41,59` | FIRM | timing | The two-minute bakery review requires a circle and an underline. The day explicitly asks the teacher to scan both. At three seconds per mark, reading and marking take 30 seconds and checking takes 30 × 2 × 3 = 180 seconds. That is 210 seconds against 120. The Warm-up consequently needs 570 seconds against 480 on both schedules. Together also assigns 90 seconds to pages carrying two distinct marks. | Keep both student marks. In the bakery scan, inspect only the trigger underline for 90 seconds while everyone writes the reason and checks the condition against the chronology. In Together, specify that the teacher scans the underlined demand word only, then checks the selected demand through the class contrast. Make the single feature inspected explicit in both plan and day. |
| `u05-1.md:59–61,70,92`, `opener.md:14`, `d059.md:27,73,77`, `d060.md:27,67,71` | FIRM | timing | Without copies, the opener still requires separate private evidence for every writer. The only preparation provided is six minutes for copying and cutting and four for folders. The evidence panels alone contain 43 and 45 prose words respectively. Using the course's existing hand-copy allowance of 15 words per minute (`materials.csv:116–118`), 30 backs take 86 and 90 minutes. Including the question fronts raises this to 116 and 128 minutes, before dates, checking, cutting or filing. The six-minute allowance cannot produce either set. Dictating teaching selections does not supply the private tickets. | Add an advance no-printer preparation route to the opener and both days. Prepare reusable numbered evidence and question sets privately, with separate named answer slips. Allow 150 minutes per day for hand-copying up to 75 words per set, plus 15 minutes for checking, folding and filing. Retain the ten-minute daily setup once those sets exist. For the teaching sheets, identify short notebook labels to dictate and prepare the longer selections on a covered board in advance. |
| `u05-1.md:118`, `opener.md:14`, `d059.md:16,97`, `d060.md:16,91` | SOFT | other | The alternative rooms use a board, notebooks and tactile dates. The course's board row ends on day 49 and its notebook row ends on day 58. The timeline row supplies paper, pencils and a cover strip, with no tactile preparation specified. Ordinary paper work remains possible. | Extend the existing supply rows to both days. Specify how to prepare the tactile timeline before class and list it in the header when used. |

Counts: 2 FIRM, 1 SOFT

**Data fixes for the lead:** In `data/plans/world-history-ii/materials.csv`, append `59 60` to `used_days` for `Pencils and notebooks` (row 166) and `Board and writing implement` (row 171). Add the advance preparation instructions and allowances above to the notes for `E59` and `E60` (rows 181–182). Add the tactile version and its preparation instructions to the `Timeline and folder` row (210). Retain the ordinary printed preparation allowance.

**For the layer above:** none.

**For the layers below:** Both days need the no-printer preparation route. Day 59 needs the corrected scan instructions. The day-specific independent-work gaps are recorded below.

**Checked / not checked:**

- Checked all timed section blocks, materials, private returns, missed-ticket routes, pair exchanges, exits and shortened schedules.
- Checked the referenced E58 evidence and the previous day's timing for its completion. Confirmed that the E59 and E60 evidence pages and teacher keys exist.
- Ran `dayshape.py shape --course world-history-ii`. The independent-work floor is 13 minutes. Mechanical reports and lesson checks were left to the other readers as directed.
- No once-a-week route is specified. The approximately 154-day course route leaves days 59 and 60 intact.
- No safety fault found within this assignment. Historical verification, question quality and hand-off completeness were outside this reader's assignment. No outside sources or memory-derived factual claims were used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and both days for question alignment. The section’s two exit tickets use genuinely new evidence, and their keys allow supported alternative reasoning. The section is ready for Claude’s final read within my assigned scope. The day-level practice faults below need correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:84`, `sources-59.md:26-30` | SOFT | content | Partners compare how both authors treat continuing the war. The supplied Lenin selection addresses support for the government. It does not state his position on continuing the war. A student can correctly identify that silence, but the comparison gives no guidance about accepting it. | Ask what each account establishes about the war decision and what remains unknown. Explicitly accept that the supplied Lenin selection establishes opposition to the government without establishing his position on the war. Keep the existing selection. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Correct the independent causal question on day 59, the overly narrow practice keys on both days and the duplicated memorial question on day 60. See the days report.

Checked / not checked:

- Checked the section’s reserved evidence against [Evans’s chronology](https://novaonline.nvcc.edu/eli/evans/HIS242/Remarks/1917CTE.html), [Siegelbaum’s succession essay](https://seventeenmoments.web.illinois.edu/1924-2/lenins-succession/) and [Lenin’s April Theses](https://www.marxists.org/archive/lenin/works/1917/apr/07.htm).
- Checked the opening cards against the [Mussolini biography](https://encyclopedia.ushmm.org/content/en/article/benito-mussolini-1), [Bernanke’s monetary history](https://www.federalreserve.gov/newsevents/speech/bernanke20130325a.htm) and [German Historical Museum account](https://www.dhm.de/lemo/kapitel/ns-regime/etablierung-der-ns-herrschaft/ernennung-hitlers-zum-reichskanzler).
- Checked the economic and political material against [The Tax in Kind](https://www.marxists.org/archive/lenin/works/1921/apr/21.htm), the [union treaty account](https://blogs.loc.gov/law/2013/01/treaty-on-the-creation-of-the-soviet-union-signed-sealed-and-delivered/?loclr=bloglaw), the [party appointment notice](https://seventeenmoments.web.illinois.edu/1924-2/lenins-succession/lenins-succession-texts/appointment-of-stalin-as-general-secretary/) and the [Library of Congress Soviet archives exhibit](https://www.loc.gov/exhibits/archives/intn.html).
- Checked Popova’s design against [Theatrical Thunder](https://www.museen.koeln/en/discovery/entertainment/magazines/free-play/theatrical-thunder) and the memorial material against the [1924 chronicle](https://www.marxists.org/archive/lenin/works/lifework/worklife/1924.htm), its [edition credits](https://www.marxists.org/archive/lenin/works/lifework/worklife/index.htm) and [Carlile’s account](https://www.macalester.edu/russian-studies/about/resources/miscellany/leninsbody/).
- The [Rankin and Weise catalog record](https://dc.etsu.edu/etsu-oer/13/) confirmed authorship, year and license. The linked textbook PDF was inaccessible. I independently checked the historical sequence against [Revolution of 1905](https://encyclopedia.1914-1918-online.net/article/revolution-of-1905-russian-empire/?format=pdf) and [Russia: A Country Study](https://tile.loc.gov/storage-services/master/frd/frdcstdy/ru/russiacountrystu00curt/russiacountrystu00curt.pdf). Exact textbook adaptation fidelity remains unverified.
- No student drawings or figure code required inspection. No unsafe question found.
- The anticipated misconceptions are identified by the plan as predictions from memory. No historical finding here rests on memory alone.
- Mechanical gates, timing and handoffs were left to the other readers as instructed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the complete section plan, all eight supporting pieces, the unit plan and the relevant course rules and CSV rows. The section preserves the two daily goals, reserves the exit evidence, provides the promised teaching materials and specifies distinct repairs for the five relevant error letters. The remaining handoff faults arise on the day pages or their associated data. The section plan is ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:17,114 | SOFT | handoff | The plan still describes the day 58 paper and earlier course links as planned only. The actual E58, day 58 exit and Tomorrow instructions now exist. The detailed repair directions elsewhere in this plan do use them correctly. | Replace the stale description with a reference to the E58 port ticket and its two assigned contrasts. Retain the lost-paper fallback. |
| u05-1.md:35 | SOFT | content | The quoted E60 question omits the opening instruction “Use E60.” from `items.csv:430`. The evidence and requested reasoning otherwise agree. | Restore “Use E60.” at the start of the quoted question. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none at the section-plan layer.

For the layer above: `s05.md:31` still says no day file or Tomorrow line exists. Replace that sentence with the actual E58 handoff from `u04-5/d058.md:103-105`. This is a stale description and does not prevent the planned work.

For the layers below: Correct the day 59 port-repair error label, the home follow-ups on days 59 and 60, the missing day 60 timeline comparison and the receiving instructions for E60 on day 61. See the days report.

Checked / not checked:

- Checked the section's promises against `s05.md`, the applicable frame and scope lines, `DEFAULTS.md`, the engine and lesson rules, and the relevant course data.
- Checked the opener, family note, record, both reading sheets, both evidence sheets and both teacher keys. The record preserves the unit's component structure and 240-minute marking allocation.
- Checked the assessment reservations, dated source assignments, print counts, sheet titles, return days and repair routes.
- Both day-shape reports have no findings for section 5.1. The eight reported plan exceptions belong to later sections. The frame check returned zero failures.
- The repository-wide filtered lesson check did not finish and was stopped. The scoped `lesson_course.py world-history-ii 59 60` check returned zero failures across both days and their pieces, with browser print measurement disabled.
- The independent review was limited to promises and mechanical checks. Historical source verification, blind question solving and independent timing analysis belong to the other readers. No outside factual claims or memory-based judgments were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:5.1": {"courses/world-history-ii/u05-1/e59.md": "4177e74a12f1dc79", "courses/world-history-ii/u05-1/e60.md": "982ab04eded43f06", "courses/world-history-ii/u05-1/family.md": "593128ccb9ecea3b", "courses/world-history-ii/u05-1/key-59.md": "1e7b09639a878956", "courses/world-history-ii/u05-1/key-60.md": "3c794d69799264b9", "courses/world-history-ii/u05-1/opener.md": "75153cf378ae421a", "courses/world-history-ii/u05-1/record.md": "1f2f8ffa2ca1a8ce", "courses/world-history-ii/u05-1/sources-59.md": "07aad529c66fdd45", "courses/world-history-ii/u05-1/sources-60.md": "e2eadc6eb001740f", "docs/courses/world-history-ii/u05-1.md": "a77aa440bb2a1c5b"}} -->
