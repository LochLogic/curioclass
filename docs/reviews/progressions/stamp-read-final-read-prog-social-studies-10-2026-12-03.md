STATUS: FAIL
Line: prog social-studies 10
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 43 grade 10 (World History II) rows in full, with the grade 9 rows they build on and the grade 11 and 12 rows that receive them; the C3 9-12 indicators and the Massachusetts World History II codes (data/standards/ma-hss-2018.txt); `progression.py check social-studies` (0 failures); the latest Codex read v54. This slice never had a fix pass after v54.

Verdict: All 43 skills have one teaching unit, and the year is well built from the Atlantic revolutions to a sourced argument on a modern global problem. One row fails on its own text: wh2-decolonization owns MA.WHII.T5.5, which asks for a movement and leader that achieved independence after 1950, and its first depth example is India (1947). Unit 8 already scores Ghana. The fix changes meaning and waits for the owner's OK. Thirteen rows leave out a named part of a code they own or describe a chronology loosely; those are SOFT, and most are already taught and scored in the units.

Earlier findings: v54 listed 21 FIRM. One is the FIRM row fault. Fifteen are row omissions or loose wording and are SOFT below (the Mussolini date and the wwi-causes handoff are already fixed). Four are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:275 | wh2-decolonization | FIRM | standards | MA.WHII.T5.5 asks for one movement and leader that won independence after 1950; the depth list opens with India (1947) | "...studied in depth (for example Ghana with Nkrumah, 1957; Kenya, including the British camps of the Mau Mau years; Algeria; Vietnam). India's independence and the partition of 1947 come first as background, not as the depth case." | frame.md:133, scope-and-sequence.md:109, s08.md:211, day 109 |
| data/progressions/social-studies.csv:263 | wh2-russian-revolutions | SOFT | standards | MA.WHII.T4.6 names Lenin's personality cult; the row goes from his death to the power struggle | "...Lenin's death and the cult of his personality, and the struggle that put Stalin in power" | s05.md:25, :69 |
| data/progressions/social-studies.csv:266 | wh2-road-to-war | SOFT | standards | MA.WHII.T4.10c names the Manchukuo state; the row lists the invasion only | "Japan occupied Manchuria and set up the dependent state of Manchukuo (1932)..." | s05.md:80, :100 |
| data/progressions/social-studies.csv:272 | wh2-cold-war-europe | SOFT | standards | the row claims MA.WHII.T5.3c but leaves out Khrushchev's rule | "Soviet life under Khrushchev after Stalin, a partial thaw, then Hungary in 1956 and Czechoslovakia in 1968" | s07.md:63, :79 |
| data/progressions/social-studies.csv:280 | wh2-science-20th-century | SOFT | standards | the depth menu omits Teller (T5.11d), the Human Genome Project (T5.11g) and the related medical advances with Salk (T5.11f) | add each to its case | s09.md:60, :62, :63 |
| data/progressions/social-studies.csv:260 | wh2-total-war | SOFT | standards | T4.2b also asks what U.S. participation changed | "why the United States entered and how its troops and supplies changed the fighting" | s04.md:75 |
| data/progressions/social-studies.csv:261 | wh2-postwar-world | SOFT | standards, chronology | "What followed the First World War" puts the fall of the Russian monarchy (1917) after the war; MA.WHII.T4.4 negotiations and D2.Civ.3 domestic mechanisms are not asked | "Trace what changed during and after the war: the Russian monarchy's fall in 1917, then the Ottoman and Austrian empires..."; add: "evaluate the Versailles negotiations (who bargained, who was left out) and one country's ratification fight" | s04.md:80, :86, :123 |
| data/progressions/social-studies.csv:255 | wh2-industrial-ideas-reform | SOFT | content | "New philosophies the Industrial Revolution produced" makes early feminism an effect of industry; it had earlier roots (grade 9 line 241) | "New philosophies and movements in the industrial age..." | s02.md:21 |
| data/progressions/social-studies.csv:277 | wh2-israel-palestine | SOFT | standards | MA.WHII.T5.7d asks how Israeli military action caused Palestinian land loss and refugeehood; "fled or were expelled" does not name the agent | "...in which about 700,000 Palestinians fled or were expelled by Israeli forces and lost their land (T5.7d)" | s08.md:62 already teaches it |
| data/progressions/social-studies.csv:248 | wh2-states-and-absolutism | SOFT | prerequisite | Louis XIV and Versailles are called recall of grade 9, which used Louis as an example of absolutism but did not teach his policies or the court system | "Louis XIV as grade 9's example of absolutism is recalled; his policies and Versailles's hold on the nobles are taught here" | none |
| data/progressions/social-studies.csv:270 | wh2-wwii-consequences | SOFT | standards | the sole owner of D2.Civ.10.9-12 asks how interests affect human rights, not how they should, and leaves out civic virtues and constitutional rights | add: "judge how interests should weigh against human rights, civic virtues and constitutional rights" | s06.md:26, :70 |
| data/progressions/social-studies.csv:256 | wh2-imperialism-causes | SOFT | standards | D2.Geo.3.9-12 compares cultural and environmental patterns; T3.2b asks how traders profited | add both to the map task | s03.md:58, :93 |
| data/progressions/social-studies.csv:282 | wh2-globalization | SOFT | standards | D2.Geo.11.9-12 is claimed in full, but cooperation and conflict are taken only between countries | "...at global, national and local scales" | s09.md:27, :73 |
| data/progressions/social-studies.csv:285 | wh2-global-problems | SOFT | standards | as sole owner of D4.6 and D4.7 the row asks for evidence and an action, not contexts, obstacles, opportunities and individual versus collective strategies | add those steps | s11.md:64 |
| data/progressions/social-studies.csv:289 | wh2-research-argument | SOFT | standards, bookkeeping | D4.3.9-12 is marked owned while the outside audience waits for grade 12; D4.5 and WHST.9-10.7 (generating and narrowing a question) are not asked | mark D4.3 as begun here; add: "test the order and supporting details of the explanation; write the question and narrow or broaden it as sources come in" | s11.md:34, :66, :102, :236 |

For the lower layers:
- docs/courses/world-history-ii/frame.md:130 | Mussolini was appointed in 1922 and consolidated dictatorship in 1925.
- docs/courses/world-history-ii/frame.md:8, :25, scope-and-sequence.md:113, s08.md:38 | the row lists both civil-rights prerequisites and schedules readiness at the end of day 107.
- docs/courses/world-history-ii/s09.md:56, :166, :192 | the research-records recommendation is scored separately; no row owns it.
- docs/courses/world-history-ii/s04.md:50 | the unit retrieves the cause chain on day 43; the row now matches.

For the owner: approve the decolonization fix as written (it keeps the skill, standards and unit). With it, this slice passes.

Counts: FIRM 1. SOFT 14. Lower-layer items 4.

<!-- read-hashes {"prog:social-studies:10": {"data/progressions/social-studies.csv#10": "1309b31ce3db8261"}} -->
