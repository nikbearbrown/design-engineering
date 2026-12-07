# Lab 04 · Fix the short-copy recovery

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Make failure navigable](../lectures/04-interaction-design.html).

## Start with the original Jung AI evidence: Fix the short-copy recovery

**What was checked:** The original local HTTP app returned 422, too_short, four words, zero model calls. Its 5,279-character fixture and wrong-mode fixture also returned 422 with zero calls.

- [assignments/06a-wrap-your-tool/runs/resp-01-too-short.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-01-too-short.json)
- [assignments/06a-wrap-your-tool/runs/req-01-too-short.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/req-01-too-short.json)
- [assignments/06a-wrap-your-tool/runs/resp-04-too-long.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-04-too-long.json)
- [assignments/06a-wrap-your-tool/app/index.html](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/index.html)

Open the [source evidence panel](workbench/original-evidence.html?week=04) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 04
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Start with the original request and message. Use Madison to offer two recovery messages, choose one that says why no reading exists, and rehearse the retry using the same input box and a longer approved sample. Contrast too_short with a genuine model failure instead of calling both ‘Confused’.

**Done when:** A reachable recovery design tied to the actual input contract, with evidence the short case never enters scoring.

**What the evidence does not establish:** The course retry surface is a teaching adaptation; the original endpoint’s refusal was independently re-run.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/04-recovery.md) shows the proposed change on a small synthetic case. The [adapted interactive surface](workbench/studio.html?week=04) is available if you want to wire the change in class. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/04-interaction-design.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
