# The scale of Curio Class

Facts for later marketing and funding pieces: how large the project is and what it took to keep it in order. Every
number has a date and how it was counted. Numbers are added at milestones, never edited after the fact.

## Before the consolidation (2026-11-24)

Counted from the repository on main (`git ls-files`, `git rev-list --count HEAD`) and the consolidation census.

| What | Count |
|---|---|
| Files tracked in the repository | 35,364 |
| Commits | 1,358 |
| Files under courses/ | 4,865 |
| Course folders with work started | 19 |
| Day files written | 918 |
| Courses planned | 120 (118 active) |
| Tool folders | 821 (564 at Spec) |
| Topic modules in the older catalog | 815 |
| Standard-to-tool coverage rows | 2,400 |
| Python scripts that build and check the work | 115 |
| AI platforms that had worked on it | 3 (Claude, Codex, Antigravity), across hundreds of sessions |
| Files the Codex working folder (S:\CurioClass-codex) wrote or changed after 2026-11-01, outside git | 1,188,961 (scratch work, run logs and installed Python packages; `find -newer`, a few locked folders not counted) |

The consolidation (docs/CONSOLIDATION-PLAN.md) brings every platform's work back into one folder, one curriculum
model and permanent ids, built for the tens of thousands of files the finished curriculum will hold.

## Milestone: funding goes aggressive (2026-11-27)

Counted from the repository on main (`git ls-files`, `git rev-list --count HEAD`) and from the AI session logs still on
disk.

| What | Count |
|---|---|
| Files tracked in the repository | 38,453 |
| Commits | 1,978 (first commit 2026-10-22) |
| Day files written (lesson days) | 2,115 |
| Courses planned | 120 (118 active), every active course with a full-year scope and sequence |
| Courses finished and signed off | Kindergarten to grade 3 science (2026-11-23) |
| Interactive tools live | 92 |
| Tool folders | 823 |
| AI tokens processed, counted from logs still on disk | more than 4.2 billion (Codex 4.04 billion across 555 Curio Class sessions, 2026-11-20 to 2026-11-27; Claude Code 0.2 billion, 2026-11-27 only). Older logs were cleared by the tools, so the true total since 2026-10-22 is higher. Counts include cached input, the way the vendors bill and report usage. Script: the session scratch tok.py (sums `total_token_usage` per Codex session and `usage` per Claude message). |
| Development time | Five weeks of near-daily build since 2026-10-22, with AI runs going overnight |

## Outreach

One row per send, added when Cory reports it (an unreported draft is not sent). Plan and queue: OUTREACH-PLAN.md.

| Date | To | What | Reference | Status |
|---|---|---|---|---|
| 2026-11-27 | U.S. Department of Education (regulations.gov, docket ED-2026-OS-3169-0001) | Public comment | Comment Tracking Number mwz-y2ap-8ofp | Posted by Cory |
| 2026-11-27 | Colorado Nonprofit Development Center | Fiscal sponsorship inquiry (formsite) | Reached CNDC's "Application Submitted" page; CNDC says it replies within one week | Submitted by Cory. Replied 2026-11-30 with three questions and its terms. Our reply is in Gmail Sent (seen 2026-11-30, from Cory's Gmail address). Replied 2026-12-04 offering the Exploratory Partnership instead of Model A |
| 2026-11-27 | GitHub Secure Open Source Fund | Application (Microsoft Form) | none shown | Submitted by Cory |
| 2026-11-27 | Anthropic, Claude for Open Source | Application (6 months of Claude Max/Ultra), text in applications/claude-for-oss.txt | Thank-you page shown: "If approved, you'll get a link to activate Claude Max" | Submitted (page went to thank-you right after Claude pressed "Use this repository" in Cory's session) |
| 2026-11-27 | CU Boulder iSAT (Tamara Sumner, AI Institute inbox) | IES Seedlings to Scale partner note | Gmail Sent | Sent by Cory (from his Gmail address). One digit of the phone number is wrong; Cory confirmed the right one 2026-11-30. Correction drafted, not sent; declined by Cory 2026-12-01 |
| 2026-11-27 | DU (Peter Organisciak) | IES Seedlings to Scale partner note | Gmail Sent | Sent by Cory (from his Gmail address). Replied 2026-12-02: not applying, no capacity for new work |
| 2026-11-27 | CU Boulder Research & Innovation Office | NSF TechAccess Colorado hub partner note | Gmail Sent | Sent by Cory (from his Gmail address). Replied 2026-11-30 (Leif Anders): passed to the team that ran the spring internal competition; they or Leif will get back to us. Bobby Schnabel, the statewide proposal's PI, replied 2026-12-01: next round delayed, will keep the offer in mind |
| 2026-11-27 | Kiwix | NLnet Restack partner idea | Gmail Sent | Sent by Cory (from cory@curioclass.org) |
| 2026-11-27 | Colorado Department of Education OER (Mallorie Klemm, OERColorado) | Open-library fit questions | Gmail Sent | Sent by Cory (from cory@curioclass.org). Replied 2026-11-30: asks about Colorado standards; ISKME asked to share the process. Our reply is in Gmail Sent (seen 2026-11-30, from cory@curioclass.org). Second reply the same day: Colorado alignment isn't required; Lea DeForest (ISKME) is next |
| 2026-11-27 | Oak National Academy (England) | Peer call request on AI quality checks | Gmail Sent | Sent by Cory (from cory@curioclass.org) |
| 2026-11-27 | Gates Family Foundation (Russell Ramsey, Ana Soler; info@ cc) | 20-minute introduction request | Gmail Sent | Sent by Cory (from his Gmail address) |
| 2026-11-27 | The Denver Foundation (cgp@) | Meeting before Community Grants Cycle 1 (opens 2027-01-15) | Gmail Sent | Sent by Cory. Replied 2026-11-30: office hours start 2027-01-15 |
| 2026-11-27 | Rose Community Foundation (for VJ Brown, via info@) | Fit introduction | Gmail Sent | Sent by Cory |
| 2026-11-27 | Colorado Education Initiative (info@) | District partner introduction | Gmail Sent | Sent by Cory (from his Gmail address) |
| 2026-11-27 | New America (An-Me Chung) | US answer to her Oak piece | Gmail Sent | Sent by Cory |
| 2026-11-29 | California Department of Education (Michael Kryshak) | Who curates CaET and how to offer resources | Gmail Sent | Sent by Cory (from his Gmail address) |
| 2026-11-29 | Global Book Alliance (admin@) | Global Digital Library submissions (2020 address, may bounce) | none | Sent by Cory |
| 2026-11-29 | El Pomar Foundation (grants@) | Focus-area fit questions | none | Sent by Cory. Replied 2026-11-30: not a strong fit, even with a sponsor. Our thank-you is in Gmail Sent (seen 2026-11-30, from Cory's Gmail address). Second reply the same day: no other funders or groups to suggest; best wishes |
| 2026-11-29 | Lemelson Foundation (grantsmanagement@) | Brief introduction | none | Sent by Cory |
| 2026-11-29 | UNESCO OER Dynamic Coalition (info@) | How to contribute (joining is a separate form) | none | Sent by Cory |
| 2026-11-29 | Siemens Stiftung Media Portal (info@ cc) | Open STEM peer questions | none | Sent by Cory |
| 2026-11-29 | Colorado School of Mines (Christine Liebe) | View on CS tools and plans | Gmail Sent | Sent by Cory (from his Gmail address) |
| 2026-11-29 | UNC MAST Institute | View on K-3 science | none | Sent by Cory |
| 2026-11-29 | Learning Equality (Kolibri) | Contact form: Kolibri channel questions | none | Submitted by Cory. Automatic receipt. Replied 2026-12-02 with packaging and Community Library steps |
| 2026-11-29 | Singapore MOE, Student Learning Space | Contact form: Whitelisting free tools | Response ID 6b0d13abf9f345b389dbe93e | Submitted by Cory. Automatic receipt: allow at least two weeks. Replied 2026-12-02: submit the whitelisting request form; it can review the whole site or named tools |
| 2026-11-29 | Open Development & Education | Contact form: Request for a view on open material and evidence | none | Submitted by Cory |
| 2026-11-29 | Denver Public Schools Foundation | Contact form: K-3 teacher review of a science unit | none | Submitted by Cory. Automatic receipt |
| 2026-11-29 | IVMF, Syracuse | Contact form: Which program fits | none | Submitted by Cory |
| 2026-11-29 | OECS Commission (oecs@, for Lisa Sargusingh-Terrance) | Open K-3 science, request for a view | Gmail Sent | Sent by Cory (in Gmail Sent, read at Cory's request 2026-11-30). Replied 2026-11-30: passed to Lisa |
| 2026-11-30 | Creative Commons (info@) | Listing request for its open-education list | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). Automatic receipt the same day: a very small team, can't answer individual license questions; suggests its newsletter and Community Office Hours |
| 2026-11-30 | African Storybook (Saide) | Peer questions on translating and adapting | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). |
| 2026-11-30 | Washington OSPI (Barbara Soots) | Washington OER Hub and 2027 funding questions | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). |
| 2026-11-30 | Oregon Department of Education, instructional materials | How open materials join its reviews | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). |
| 2026-11-30 | Colorado Rural Schools Alliance | What would help rural schools most | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). |
| 2026-11-30 | Colorado Association of Science Teachers (CAST) | Elementary teachers' view; offers a K-3 science unit | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). |
| 2026-11-30 | Colorado Department of Education science (Samantha Agoos; Shelly Ramos cc) | Matching K-3 science to the state standards | Gmail Sent | In Gmail Sent, seen 2026-11-30 in the mail check Cory asked for (from cory@curioclass.org). |

## After the consolidation

Filled at step 6 with the same counts, plus what moved, what was archived and what the new index links.
