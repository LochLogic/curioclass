STATUS: PASS
Line: prog world-languages L3,L4
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/spanish.csv, the L3 and L4 rows, with the L2 rows they build on; the WRS and SPA standards each row owns (data/standards/spanish-strands.txt); docs/courses/world-languages/STANDARD.md (world languages are shelved, so this is pre-work); `progression.py check spanish` (0 failures); the latest Codex read v88 and its fix run x90 (PR 433), which applied three edits and held three for an owner decision.

Verdict: All 11 World-Readiness and all 11 Spanish sound and spelling standards have owners. PR 433 fixed two of the v88 row faults: the L3 exchange and presentation rows now use Intermediate-range expectations for speaking and Novice-range for writing, so a written response has one target; and the L4 products list names a story by a writer or a song by a musician, not the person. No row states something false or unsafe. Two v88 FIRMs held for the owner are SOFT under this rubric, and are the first two lines below: they are a named part of a standard not yet delivered and a task that asks for a claim the evidence cannot carry, not a false row. Eleven SOFT items remain.

Earlier findings: v88 listed 4 FIRM and 9 SOFT. Two FIRM were fixed by PR 433; two are SOFT here. All nine v88 SOFT still apply to the rows.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/spanish.csv:40 | l3-sounds-varieties | SOFT | standards | the row is the sole owner of SPA.Sounds.10 (hear and copy linked words) but teaches only hearing; L4 line 52 builds on saying linked phrases | add "and echoes short linked phrases at natural speed (la_amiga, es_un)" | L4 paragraph reading |
| data/progressions/spanish.csv:34 | l3-conn-info | SOFT | evidence | the learner writes what an English source would not show after reading only two Spanish texts; nothing in the task supports that claim | "and one on a detail one Spanish source gives that the other does not, and why that source might include it" | L3 connections unit |
| data/progressions/spanish.csv:40 | l3-sounds-varieties | SOFT | content | "matches each feature to its region" invites one place per feature, though the row places each in several | "matches each feature to the places where it is heard" | none |
| data/progressions/spanish.csv:35 | l3-comp-language | SOFT | content | "object pronouns placed before the verb" leaves out that they attach to an affirmative command and may attach to an infinitive | add "(before a conjugated verb; attached to an affirmative command)" | L3 grammar unit |
| data/progressions/spanish.csv:39 | l3-sounds-accents | SOFT | content | names the stress positions but not when the mark is written (café and reloj are both stressed last) | add the rule: last-syllable stress takes a mark when the word ends in a vowel, n or s | L3 accents unit |
| data/progressions/spanish.csv:28 | l3-interpersonal | SOFT | boundary | the word bank has ¿qué hiciste?, an irregular preterite outside the forms learners produce | mark it "recognized as a chunk" | none |
| data/progressions/spanish.csv:31 | l3-cult-practices | SOFT | ladder | says L2 stops at description, but L2 line 18 already asks why a routine fits its setting | "L3 adds a speaker's own account to explain the perspective" | none |
| data/progressions/spanish.csv:48 | l4-comp-language | SOFT | content | no Spanish-English subjunctive example; "registers (tú, usted, vos)" can make vos sound like a third degree of formality | add one example pair, and "vos, used for tú in some countries" | L4 grammar unit |
| data/progressions/spanish.csv:44 | l4-cult-practices | SOFT | content | the last example of languages side by side names Afro-descendant communities but not the languages or the place | name the place and the languages, as the other examples do | none |
| data/progressions/spanish.csv:41, 43 | l4-interpersonal, l4-presentational | SOFT | boundary | proposal frames end at que, inviting the subjunctive the level reserves for later | end the frames with an infinitive ("recomiendo visitar") | L4 units |
| data/progressions/spanish.csv:37, 50 | l3-commu-school, l4-commu-school | SOFT | sensitive ground | the optional school exchange does not say who receives the note when a learner is 18 or older | "the note goes to the learner when 18 or older" | none |

For the lower layers: none written yet. World languages are shelved; there are no course pages.

For the owner: the first two SOFT lines are the decisions x90 held. Neither blocks this slice; both are worth taking when world languages leave the shelf.

Counts: FIRM 0. SOFT 11. Lower-layer items 0.

<!-- read-hashes {"prog:world-languages:L3": {"data/progressions/spanish.csv#L3": "ca2b2c74b4c84630"}, "prog:world-languages:L4": {"data/progressions/spanish.csv#L4": "02f8cac4fef9cc20"}} -->
