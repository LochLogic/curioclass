STATUS: FAIL
Line: unit physical-education-grades-k-to-2 17

I read the full unit 17 plan and its generated facts against the grade 2 frame, scope, ten ledger rows, named standards and progression handoffs. As found, the day list matched, but the starter gave the teacher no usable check, skill sequence or response. Seven findings could be fixed in the plan. The no-equipment path still promises two tasks that need a rebound, and the generated facts still reverse the ownership of seven indicators. Locations below refer to the starter unless marked otherwise.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:73 | FIRM | Safety and access | The supplies field gave no way to place 30 children around a live striking station, fetch safely, or adapt the activity to the room, weather or an injury. | Place striking beside the teacher, mark a full swing boundary, ground paddles before fetching, and specify the indoor, warm-weather and accessible roles. Name the safety guidance and checks still needed. |
| days.csv:182, s17.md:88 | FIRM | Equipment | Day 181 requires a bounce to a partner and a catch from that bounce. The prescribed substitute is rolled socks. With only socks, neither station can produce the rebound. A child assigned either cue would also lack valid evidence on day 189. | Require access to a shared ball that rebounds on the available surface for those two tasks. Use socks for the other stations. Field 8 now gives that fallback and keeps missing observations open. The ledger and parent equipment language still need correction. |
| s17.md:45, s17.md:49, generated field 2 | FIRM | Indicator ownership | The assessment rows say earlier motor skills begin here. The generated facts also say all seven marked indicators are owned later, contradicting the progression and frame unit 17 row. | State the earlier owners in field 2 and remove the incorrect labels from the local assessment rows. Correct the generated annotations to distinguish reuse after ownership from preparation before ownership. The latter fault remains in the generated view. |
| s17.md:10 | FIRM | Skill progression | The hook, individual baseline, modeled cues, changing conditions and withdrawal of the cards were all writer prompts. The teacher could reach the check without teaching the performance or the five steps. | Supply the frame question, five station activities and watched baseline on 181, the puppet model on 183, the group routine on 185 and card-free closing performance on 188. |
| s17.md:21, s17.md:35 | FIRM | Retrieval and handoffs | The plan named retrieval days but supplied no prompts, repair or explanation of which earlier skills support the new tasks. | Connect the grade 1 rows and unit 16 routine to 181. Give the movement retrieval on 181 and teammate retrieval on 183 a prompt and a retry. Place later uses on 201 and 202 and in unit 19 on 207. |
| s17.md:45, s17.md:53 | FIRM | Assessment | All seven check items were blank. There was no individual performance to observe, five-step knowledge case, or conduct criterion the teacher could mark. | Give six alternative motor items, one per baseline cue, one fresh pictured problem and a separate practice conduct observation. Supply the look-fors, contrasting examples, accommodations and three-minute group procedure. |
| s17.md:55 | FIRM | Daily evidence | No teaching day had an exit. A teacher could not check whether children could use a cue or work through a new station problem. | Add eight produce exits, one per day 181 to 188, each with its practice context, fresh prompt and observable response. |
| s17.md:61, s17.md:69 | FIRM | Marking and response | The teacher had no defined errors, marking allocation or action for a child who missed a cue. | Define errors A to H, mark within the 18-minute rotation on 189, and use the 18-minute focus on 190 for cue groups, puppet repairs and a fresh try. |
| s17.md:77 | FIRM | Required family activity | The family note was a placeholder. Neither language carried the active break required by the frame and PE approach. | Supply the same shoe-gate activity and turn-taking prompt in English and Spanish. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: In frame unit 17, the scope's equipment paragraph and the unit 17 days.csv notes, specify “Use rolled socks for footwork and gentle strikes. For bouncing and catching from a bounce, share a borrowed ball that rebounds on the available surface.” For the generated unit facts, use “used here in a new setting” for S1.2.6 and S1.2.12 (grade 1 unit 11), S1.2.8 (K unit 3), S1.2.10 and S1.2.11 (K unit 4), S1.2.13 (K unit 5), and S3.2.3 (K unit 1). The progression already records those owners.

For the layers below: none.

Checked:

- All ten day-list rows match the six displayed days.csv columns word for word. Section 17.1 owns days 181 to 190. Day 189 is the only assessed day and 190 is the response.
- Checked both owned progression rows, their incoming and outgoing one-hop rows, the eight named indicator paraphrases, the short path, the health and SEL timing, and the grade 2 mid-year check.
- Checked PE standard, lens, approach and unit-plan fields. There is no course DEFAULTS.md. The five team-talk steps retain their order and conditional adult help. Trying the agreed fix is an action.
- For 30 children, six visits of five at three minutes take 18 minutes. Five individual performances and quiet answers at 30 seconds each leave 30 seconds per visit for transition. Setup, instant activity, warm-up, cool-down and closure take the other 12 minutes. Conduct comes from practice.
- Checked the retrieved unit facts again after editing. All seven incorrect ownership annotations persisted. The final course checker printed `PASS docs/courses/physical-education-grades-k-to-2/s17.md` and no unit 17 section-file findings.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 and 10 now give the striking layout, access alternatives, supplies and safety sources.
2. Field 2 now gives the named unit, baseline cue, taught progression, team-talk model and withdrawal day.
3. Fields 3 and 4 now give incoming and outgoing handoffs and both retrieval tasks with their repairs.
4. Field 5 now supplies check items, conduct evidence, marking criteria, samples and individual timing.
5. Field 5 now maps all eight teaching days to fresh exits and distinct practice.
6. Fields 6 and 7 now connect each error to a response and allocate marking and response separately.
7. Field 9 now gives the active break in English and Spanish.

unitplan.py check: 0 failures on s17.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:17": {"docs/courses/physical-education-grades-k-to-2/s17.md": "bcdbef5d43d1b8b8"}} -->
