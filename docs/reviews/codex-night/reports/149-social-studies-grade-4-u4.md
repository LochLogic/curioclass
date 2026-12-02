STATUS: DENIED
Run: social-studies-grade-4-u04-20261201-1
Course: social-studies-grade-4  Unit: 4

The system denied access during a browser command I chose to inspect the seven student pictures together. The browser exited with code 2147483651 before it produced the screenshot. I stopped before recording answers or running reveal.

Exact command launched by Python, from the run folder:

```text
"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --disable-background-networking --disable-component-update --disable-extensions --disable-breakpad --disable-crash-reporter --no-first-run --no-default-browser-check --user-data-dir=S:\CurioClass\_scratch\keyread\social-studies-grade-4-u04-20261201-1\render\profile --window-size=1360,1090 --screenshot=S:\CurioClass\_scratch\keyread\social-studies-grade-4-u04-20261201-1\picture-review.png file:///S:/CurioClass/_scratch/keyread/social-studies-grade-4-u04-20261201-1/picture-review.html
```

Exact access and termination messages:

```text
[40396:26556:1201/070743.450:ERROR:services\device\public\cpp\geolocation\system_geolocation_source_win.cc:124] Failed to create IAppCapability: Access is denied. (0x80070005)
[40396:13660:1201/070743.466:ERROR:content\browser\gpu\gpu_process_host.cc:1042] GPU process exited unexpectedly: exit_code=-1073741790
[40396:13660:1201/070743.466:FATAL:content\browser\gpu\gpu_data_manager_impl_private.cc:385] GPU process isn't usable. Goodbye.
```

Opened before reveal, in order. Run-relative paths below start in `_scratch/keyread/social-studies-grade-4-u04-20261201-1/`. The nine `view` paths start in `courses/social-studies-grade-4/`.

1. `packet.md` in the run folder. Its embedded pages appeared in this order: `u04-1/exit-60.md`, `u04-1/exit-61.md`, `u04-1/exit-62.md`, `u04-1/exit-63.md`, `u04-2/d065.md` (student page), `u04-2/d066.md` (student page), `u04-2/exit-64.md`, `u04-2/exit-65.md`, `u04-2/exit-66.md`, `u04-2/exit-67.md`, `u04-3/exit-68.md`, `u04-3/exit-69.md`, `u04-3/exit-70.md`, `u04-4/exit-71.md`, `u04-4/exit-72.md`, `u04-4/exit-73.md`, `u04-4/exit-74.md`.
2. `view u04-1/exit-63-images.svg --for s04-X63-1`.
3. `view u04-2/exit-64-plan.svg --for s04-X64-1,s04-X64-2`.
4. `view u04-2/exit-66-inset.svg --for s04-X66-1`.
5. `view u04-3/exit-69-inset.svg --for s04-X69-1`.
6. `view u04-4/exit-71-inset.svg --for s04-X71-1,s04-X71-2`.
7. `view u04-4/exit-72-inset.svg --for s04-X72-1`.
8. `view u04-4/exit-74-grid.svg --for s04-X74-1,s04-X74-2`.
9. `view u04-2/practice-65.md --for s04-P65-8`.
10. `view u04-2/practice-66.md --for s04-P66-6`.
11. `pictures/d63a76ef4fb269ca.html` in the run folder.
12. `answers.csv` in the run folder, read while all 28 rows were blank.
13. The picture-rendering command read these seven run-folder files in order: `pictures/d63a76ef4fb269ca.html`, `pictures/df68835b8978c718.html`, `pictures/0ad0acd9afba638a.html`, `pictures/910186306af6e50c.html`, `pictures/07b34bf088c709a0.html`, `pictures/31d9f9c3562b0263.html`, `pictures/a0de57e771894b5b.html`.
14. `picture-review.html` in the run folder was passed to the browser. No rendered picture was returned.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| All 28 requested items | Unrecorded | Unopened | Unrated | The system error occurred before reveal. |

Blocking faults: Not assessed.

Small faults: Not assessed.

Refused by keyread: None. All nine views succeeded.

Held back: Pack reported zero held-back pages.

Not checked: The rendered picture sheet, the 28 answer comparisons, and reveal.md. No item received a verdict.

