# Lab 11 · Explain actual server events without logging the copy

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Show what happened without exposing private work](../lectures/11-operational-constraints.html).

## Start with the original Jung AI evidence: Explain actual server events without logging the copy

**What was checked:** The re-run original HTTP path recorded status, kind, run ID, timing and HTTP result; the synthetic draft did not appear in the server log. A pre-score 422 is not the same as a model failure, and a successful Confused output is not an exception.

- [assignments/06a-wrap-your-tool/app/server.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/server.py)
- [assignments/06a-wrap-your-tool/runs/server-log.jsonl](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/server-log.jsonl)
- [assignments/06a-wrap-your-tool/app/engine.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/engine.py)

Open the [source evidence panel](workbench/original-evidence.html?week=11) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 11
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the field allowlist from the test and the matching saved responses. Ask Madison to write user-facing messages for refused input, unavailable scoring and genuine ambiguity; map each to the corresponding status/kind. Show which data was not captured on tested paths.

**Done when:** A pair of views: structured event fields and plain-language state, connected without exposing the draft.

**What the evidence does not establish:** Absence of raw copy in this tested server log does not prove privacy across crash paths, providers or all logs.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/11-trace.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/11-operational-constraints.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
