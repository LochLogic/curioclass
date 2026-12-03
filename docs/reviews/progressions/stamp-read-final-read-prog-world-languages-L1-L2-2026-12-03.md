STATUS: FAIL
Line: prog world-languages L1,L2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/spanish.csv, the L1 and L2 rows, with the L3 rows that receive them; the WRS and SPA standards each row owns; docs/courses/world-languages/STANDARD.md (world languages are shelved, so this is pre-work); `progression.py check spanish` (0 failures); the latest Codex read v87 and its fix run x89, which applied none of the 12 edits because each needed an owner decision; PR 409 from the cross-grade read.

Verdict: Both levels have 13 rows, full code coverage and handoffs both ways. The -mente and -ly example is already fixed (a separate column of suffixes that do the same job). Two hard faults remain in the rows, both safety: the L1 greeting row names a handshake and a cheek kiss right before a peer and adult greeting role play and gives no rule on touch, and the L2 early-years companion puts loose play coins and toy money in young children's hands, a choking risk with no size or substitute named.

Earlier findings: v87 listed 6 FIRM and 8 SOFT. The two safety FIRMs stand. One content FIRM (-mente and -ly) is fixed. Three are SOFT under this rubric: the L2 spelling-from-sound task (the row states no false rule; the ambiguity sits in a dictation key) and the two standards findings (a named part of WRS.Connections.3.2 and WRS.Cultures.2.2 not yet delivered). Of the v87 SOFT, all eight still apply to the rows; the four that matter most are listed below and the rest are in v87.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/spanish.csv:5 | l1-cult-practices | FIRM | safety | names a handshake and a cheek kiss, then has learners greet a peer and an adult in a role play, with no rule on touch | append to notes: "Teacher note: contact greetings are shown in pictures or video; in the role play learners greet with words and a wave or nod, and no one touches." | L1 culture unit |
| data/progressions/spanish.csv:19, 15 | l2-cult-products, l2-interpersonal | FIRM | safety | the early-years companion hands young children play coins and toy money with no size or substitute; small coins are a choking risk | l2-cult-products: "handling play coins" becomes "matching large printed pictures of coins"; l2-interpersonal: "store play with toy money" becomes "store play with paper notes and large card coins" | L2 early-years companion |
| data/progressions/spanish.csv:26 | l2-sounds-r-spelling | SOFT | content | "spells unseen words from the map" fails where the sound does not fix the spelling (gente and jefe; casa and caza where s and z sound the same) | "spells unseen words whose sound fixes the spelling, and checks g and j, s, c and z words against a word list" | L2 dictation key |
| data/progressions/spanish.csv:8 | l1-conn-info | SOFT | standards | the "view the learner did not expect" examples (seasons reversed, two school shifts) are facts, not a speaker's viewpoint | add one short authentic text where a speaker states a view, at Novice depth | L1 connections unit |
| data/progressions/spanish.csv:6, 19 | l1-cult-products, l2-cult-products | SOFT | standards | WRS.Cultures.2.2 asks what products mean to people; the tasks can be done with facts about the product alone | add "and one thing a maker or user says it means to them" to each task | L1 and L2 culture units |
| data/progressions/spanish.csv:5 | l1-cult-practices | SOFT | content | tú with a friend and usted with an adult is the common pattern, but a role-play key on age alone could mark a locally fitting form wrong | "usted with an adult in most places; learners say why they chose the form" | L1 role-play key |

For the lower layers: none written yet. World languages are shelved; there are no course pages.

For the owner: approve the two FIRM row fixes as written (touch rule, coin substitute). With them, this slice passes. The x89 fix run held every edit for an owner decision; this read narrows that to these two.

Counts: FIRM 2. SOFT 4 listed (8 in v87 still apply). Lower-layer items 0.

<!-- read-hashes {"prog:world-languages:L1": {"data/progressions/spanish.csv#L1": "df0ba7d5d9553fea"}, "prog:world-languages:L2": {"data/progressions/spanish.csv#L2": "830b7dbd7f61557b"}} -->
