# Lab 07 · Trace Extractor → Scorer → optional Coach

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Put judgment in the loop](../lectures/07-agentic-systems.html).

## Start with the original Jung AI evidence: Trace Extractor → Scorer → optional Coach

**What was checked:** The repo’s no-intent test re-ran the original pipeline with exactly two stand-in calls (extractor and scorer). With intent, the original local web fixture returned three good readings and the Coach comparison. A planted fabricated phrase stopped at extraction after one stand-in call.

- [assignments/04-scale-and-intelligence/pipeline/jung.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/jung.py)
- [assignments/06a-wrap-your-tool/runs/resp-06-browser-sample.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-06-browser-sample.json)
- [assignments/06b-build-the-recipe/recipe_jung-ai.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/recipe_jung-ai.md)

Open the [source evidence panel](workbench/original-evidence.html?week=07) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 07
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Draw the actual two paths from the source. In Madison, draft a handoff contract saying which downstream step must not run without exact evidence or intent. Replay the original fixtures and have a human decide whether a literally present quote supports the proposed reading.

**Done when:** A real workflow trace and a human review checkpoint proposed for the course, not an invented native release gate.

**What the evidence does not establish:** The stand-in proves control flow; live one-reading output proves the scorer ran, not that the interpretation was accurate.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/07-handoff-loop.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/07-agentic-systems.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
