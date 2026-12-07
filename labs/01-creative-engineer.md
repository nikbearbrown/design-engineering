# Lab 01 · Make the no-intent result actionable

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Design the handoff](../lectures/01-creative-engineer.html).

## Start with the original Jung AI evidence: Make the no-intent result actionable

**What was checked:** BrewDog’s saved local web result has no intended archetype, so coach.match is not_checked. Its aggregate is Confused, with Rebel 45 and Jester 32, and four kept source phrases. The three readings do not agree on the top label or archetype.

- [assignments/06a-wrap-your-tool/runs/resp-02-real-brand-no-intent.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-02-real-brand-no-intent.json)
- [assignments/06a-wrap-your-tool/app/index.html](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/index.html)
- [assignments/06a-wrap-your-tool/screenshots/02-completed-run.png](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/screenshots/02-completed-run.png)

Open the [source evidence panel](workbench/original-evidence.html?week=01) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 01
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the saved response and the original Paste/Analyzing/Result implementation. In Madison, propose a better next action for the no-intent branch: inspect a quoted phrase, rather than ‘fix your brand voice’. Wire that action to the course handoff and keep the source visible.

**Done when:** A result-card handoff grounded in an actual result, with ‘not checked’ kept separate from ‘does not match’.

**What the evidence does not establish:** This is one saved local result, not a statement about the whole BrewDog brand.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/01-handoff.md) shows the proposed change on a small synthetic case. The [adapted interactive surface](workbench/studio.html?week=01) is available if you want to wire the change in class. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/01-creative-engineer.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
