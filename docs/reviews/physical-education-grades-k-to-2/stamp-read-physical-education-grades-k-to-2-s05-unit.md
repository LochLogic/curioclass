STATUS: FAIL
Line: unit physical-education-grades-k-to-2 5

Unit 5 arrived as a starter skeleton. Its 14 day rows matched the ledger exactly, but its teaching sequence, check items, response plan and access provisions were unwritten. Five hard faults could be fixed in the plan. One remains in the layers above: the listed low-equipment materials cannot produce the rebound required on day 50 and again on days 57 and 58. Line references in the table identify the text as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:51, days.csv:58, frame.md:92 | FIRM | Equipment and assessment | A child can carry, toss or strike a rolled sock. It will not bounce back for repeated hand bounces. A class using only the listed substitutes cannot collect either the first-try observation or the check on the taught task. | Add access to one shared soft ball that rebounds to the low-equipment path. Preserve the real bounce for baseline and check. Exact upper-layer edits are below. |
| s05.md:10, s05.md:21, s05.md:32 | FIRM | Teaching and retrieval | No first-try sequence, fade day, limits, handoffs or retrieval prompt tells a teacher how to get from familiar equipment handling to independent paddle and choice stations. | Restore the frame's title and question, model and watch each first try, withdraw the cards on day 56 and specify the day 46 prompt and repair. Name the later owners and check days. |
| s05.md:41, s05.md:58 | FIRM | End-of-unit assessment | Both groups' item cells are blank. The teacher has no way to score the two striking tasks, three growth samples, safety knowledge or conduct. | Supply one common item guide, new station conditions, keys, look-fors and two sample performances per item. Carry the self-drop from day 56 and conduct from practice. |
| s05.md:60 | FIRM | Evidence before the check | The eleven teaching days have no exit tasks. Nothing specifies when the teacher sees a child attempt the cue independently before it is assessed. | Give each day an exit matched to its goal, a distinct practice task and observable examples. |
| s05.md:66, s05.md:74 | FIRM | Timing and response | The error and response fields give no way to observe five tee tries and three early skills per child in the prescribed visits, or to route the resulting marks to day 59. | Stage one protected tee lane beside the three early-skill stations. Use five timed turns per group. Key each error to its own practice move on day 59. |
| s05.md:78, s05.md:82, s05.md:86 | FIRM | Safe delivery and access | The day notes contain some safety rules, but the plan gives no executable wet-room or restricted-movement version, equipment flow or family guidance. | Specify who swings and collects, balloon and surface checks, safe alternatives, private marks and accessible roles. Include the English and Spanish family note and identify the safety sources still to check. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: In the frame's “Required access” paragraph and unit 5 supply cell, and in the scope's unit 5 equipment paragraph, add “For bouncing, reuse or borrow one soft ball that rebounds. Rotate children through it.” Add this to the days.csv equipment notes for days 50, 54, 56, 57 and 58, and wherever a choice or response station offers the bounce. Retain rolled socks for strikes and tosses. This preserves the dated bounce baseline, practice and check without prescribing a purchase.

For the layers below: none.

Checked:

- Read s05.md in full and with plan_facts.py. Compared the title, days 46 to 59, section 5.1, school days, weeks, day kinds, goals, codes and notes with the frame, scope and CSV. Verified all 14 day-list rows word for word before and after editing.
- Checked the three K progression skills, the two retrieval skills, the five grade 1 handoffs, the later owner units, the named indicator entries and the kindergarten year-end check on days 68 and 69. The mid-year response on day 45 carries no unit 5 readiness check.
- Checked the PE standard, lens, approach and shared unit fields. No course DEFAULTS.md is present. Checked the cue sequence, private growth marks, adapted evidence, dry-land setting, water and shade, soft floor, clear paddle space, covered balloons and allergy precautions.
- Walked the proposed check on paper. Three groups of five per day cover 30 children in two days. Five turns of 30 seconds with 6 seconds per change use 180 seconds per group. Three visits use 9 of 18 station minutes. The knowledge demonstration precedes the swing, individual growth samples occur during reloads, and conduct and the self-drop are already recorded. Timing has not been trialed with children.
- The initial unitplan.py output for s05.md flagged TODOs at rendered lines 28, 29, 30, 31, 34 and 35 (24 more), the missing Spanish note at 119, and the missing goal map. The final output was `PASS docs/courses/physical-education-grades-k-to-2/s05.md`. Neither run reported a unit 5 section-file failure.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 to 4 now take children from the day 46 retrieval and teacher-watched first tries to day 56 independent work and identify where the skills return.
2. Field 5 now assigns each assessment item to section 5.1, with a prompt or observation, look-for, examples and an access route.
3. Field 5 now maps every teaching goal to a distinct practice and exit, with examples for judging the exit.
4. Fields 5 to 7 now specify the timed group visits, marking, errors and day 59 practice.
5. Fields 8 to 10 now give space, equipment, access, family and source guidance. Field 8 also protects the bounce mark when a ball is unavailable. The upper-layer equipment conflict remains open.

unitplan.py check: 0 failures on s05.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:5": {"docs/courses/physical-education-grades-k-to-2/s05.md": "c85e5ef78f9fa506"}} -->
