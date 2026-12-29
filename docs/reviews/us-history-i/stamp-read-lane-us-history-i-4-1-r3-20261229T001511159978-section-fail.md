STATUS: FAIL  
Line: section us-history-i 4.1

I read the complete section plan, all twelve non-day pieces, the unit plan, the relevant course rules and data rows, and the four lessons against those materials. The historical sequence and source choices support the section's goals. Two FIRM findings remain. The section quotes an exit question that differs from the scored question, and required student responses on the source sheets lack matching assessment rows. The section needs correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/us-history-i/u04-1.md:25` | FIRM | content | E51 asks for a likely change at the junction. `items.csv:519` specifically requires a service that might grow there. A student could explain population growth and satisfy the quoted plan without answering the printed question. This breaks the word-for-word agreement requirement and kit 21 rule 10. | Replace the quoted question with “Use ticket 51. Explain how the potter could reach both markets and what service might grow at the junction as a result.” Retain the four modes and accept any supported service. |
| `sources-51.md:40`, `sources-52.md:26`, `sources-53.md:24` | FIRM | lost | The seller continuity-change organizer, the selection of the gin's task and the comparison by mill position require answers beyond the existing item stems. `LESSON-DAY.md:54–56,289–294,446` requires every student question and completed social studies organizer to have a practice row. P51-4 asks about merchant clustering, P52-4 tests the second farm, and P53-6 asks about wage authority and resistance. None supplies the complete missing task. | Register the three prompts and their look-fors in the data as specified below. Reference those rows where the work occurs. Keep the evidence and blank organizers on the source sheets without duplicating the directions. |
| `u04-1.md:15` | SOFT | handoff | “Day 50 follows section 3.2 and the course-level check” obscures the fact that day 50 is itself the course-level respond day and carries the readiness check. The operational hand-off is otherwise present. | Write “Day 50, the response to course-level check 1, supplied the four readiness answers. Use answers 1 and 2 here.” |
| `sources-53.md:20` | SOFT | content | The February account stops at a proposed wage reduction. The [National Park Service strike history](https://www.nps.gov/articles/000/early-strikes-in-lowell.htm) says the reduction was implemented. That distinction would sharpen the comparison of management power and worker action. | Say that management cut wages in February 1834 and women walked out to recover the lost pay. Keep the unsuccessful outcome and the separate October boarding-cost dispute. |
| `u04-1.md:175` | SOFT | other | The remaining-work paragraph still describes completed pieces and verified sources as outstanding. The source register now contains checked entries for the assigned readings. | Replace the obsolete production list with the remaining verification work, including print fit and any outstanding sensitivity review. Preserve the statement that anticipated errors are from memory. |

**Counts:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:**

Add the following practice rows to `data/plans/us-history-i/items.csv`, with `stretch=4`, `unit=4.1`, `check=practice`, `part=whole`, `judged=teacher` and `skill=us1-market-revolution`. The proposed IDs are unused in the section's current rows.

| item_id | day | n | code | stem | Needed for has it |
|---|---:|---:|---|---|---|
| `s04-P51-7` | 51 | 7 | MA.USI.T3.1 | For one seller, record what changed between the planned and operating canal, what stayed the same and what evidence would establish actual trade. | The proposed connection did not establish operating access. The open canal provided a possible route. Buyers were still needed. A transaction or traffic record establishes actual use. Accept equivalent supported comparisons. |
| `s04-P52-11` | 52 | 11 | MA.USI.T3.2b | Which task did the cotton gin perform, planting, picking or removing seeds? | Identify seed removal. |
| `s04-P53-9` | 53 | 9 | MA.USI.T3.2e | Compare owners and wage earners before and after the February walkout. What did each group control, what changed and what remained unresolved? | Management controlled pay. Workers collectively challenged the reduction. The walkout did not restore the lost wages. Accept other supported distinctions between action and outcome. |

Supply matching sample pairs and `wrongs.csv` rows using A for guaranteed trade, L for mechanical picking and W for denying collective action. Preserve the existing exit rows.

**For the layer above:** `s04.md:71` assigns assessment item 1 to section 4.5, whereas `u04-1.md:19` claims ownership and `u04-5.md:19` distinguishes administering item 1 from owning it. Clarify the unit plan's owner cell as “section 4.1, administered in section 4.5” if instructional ownership is intended. No reduction in assessment coverage is needed.

**For the layers below:** Resolve the shared no-printer preparation problem and the missing day 51 charter-revision prompt identified in the days report. Carry the registered practice prompts into their corresponding day pages.

**Checked / not checked:**

- Read `lessons.txt` first, then the complete section and pieces, unit plan, relevant frame and scope lines, defaults, engine rules, lesson-day rules, section-plan rules and applicable ledger rows.
- Both required `dayshape.py` reports identified eight unrelated unit 5 departures and none in section 4.1.
- The browser-backed lesson check stopped because the sandbox supplied no writable temporary directory. The frame check returned zero failures. Direct read-only lesson checks returned zero failures for all twelve pieces. The repository-wide text-only rerun had not finished at reporting time.
- Verified the canal chronology against [Erie Canal history](https://www.nps.gov/wori/learn/historyculture/the-erie-canal.htm) and transportation mechanisms against [US History 9.3](https://openstax.org/books/us-history/pages/9-3-on-the-move-the-transportation-revolution).
- Verified industrial relationships against [US History 9.1](https://openstax.org/books/us-history/pages/9-1-early-industrialization-in-the-northeast), [National Archives cotton gin history](https://www.archives.gov/education/lessons/cotton-gin-patent), [Southern Ties](https://www.nps.gov/lowe/learn/historyculture/southern-ties-northern-gospels.htm) and [Lowell Talks, episode 7](https://www.nps.gov/podcasts/lowell-talks-a-community-conversation.htm). The New Orleans, Boston and Lowell route is supported.
- Checked the quotations against the [Bagley transcription](https://pdcrodas.webs.ull.es/anglo/LowelMill.pdf#page=1), and editorial criticism, organizing and the 2,139 petition signatures against the [National Park Service biography](https://www.nps.gov/people/sarah-bagley.htm).
- Checked immigration and exclusion against [The Acre](https://www.nps.gov/lowe/learn/historyculture/the-acre.htm), [German migration history](https://www.cem.va.gov/history/Bloedner-Monument.asp), [Who Built America?](https://www.whobuiltamerica.org/book/wba/part-ii-free-labor-and-slavery-1790-1850/immigration-urban-life-and-social-reform-in-the-free-labor-north-1838-1860/), [Illinois History and Lincoln Collections](https://publish.illinois.edu/ihlc-blog/2018/08/06/immigration-politics-know-nothing-party/) and [Western Kentucky University Libraries](https://library.blog.wku.edu/2017/02/i-know-nothing/).
- The timing judgments are calculated estimates, untested in a classroom. Anticipated misconceptions are identified as memory-based in the unit plan. No historical finding here depends solely on memory.
- No rendered print inspection, separate sensitivity review or blind key-read pass was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:4.1": {"courses/us-history-i/u04-1/family.md": "8f25119f3ad8bfd1", "courses/us-history-i/u04-1/key.md": "372491a38e2332d0", "courses/us-history-i/u04-1/opener.md": "9f7a26688f2807cc", "courses/us-history-i/u04-1/record.md": "cc34d72d4a97cc64", "courses/us-history-i/u04-1/sources-51.md": "dfdf618ea161a950", "courses/us-history-i/u04-1/sources-52.md": "822c1b8e217932b9", "courses/us-history-i/u04-1/sources-53.md": "44d53437ef9c033d", "courses/us-history-i/u04-1/sources-54.md": "b0ce6d24f5013b4e", "courses/us-history-i/u04-1/ticket-51.md": "dea6e4059bd86e86", "courses/us-history-i/u04-1/ticket-52.md": "05582738e77f2fe7", "courses/us-history-i/u04-1/ticket-53.md": "0d828357c092d0cf", "courses/us-history-i/u04-1/ticket-54.md": "605753e0078d3e37", "docs/courses/us-history-i/u04-1.md": "cebb27fb62398154"}} -->
