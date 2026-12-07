# Lab 09 · Separate automatic passage from new human approval

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Make approval an informed choice](../lectures/09-trust-human-intervention.html).

## Start with the original Jung AI evidence: Separate automatic passage from new human approval

**What was checked:** The original data-only recipe reran on saved captures: 201 raw, 179 verified, 22 rejected, zero model calls. Gates 1 and 2 were flagged, and their human decisions were still needed. Gate 0 contains a prefilled historical owner-approval string; code does not obtain new authorization from a person.

- [assignments/06b-build-the-recipe/pipeline/run_recipe.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/pipeline/run_recipe.py)
- [assignments/06b-build-the-recipe/logs/run-log-data-only.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/logs/run-log-data-only.md)
- [assignments/06b-build-the-recipe/brand_config.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/brand_config.json)

Open the [source evidence panel](workbench/original-evidence.html?week=09) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 09
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the actual Gate 0 checks and the data-only log. Use Madison to draft a new reviewer receipt with source scope, call budget and named owner. Replay only --data-only in a disposable checkout; compare automatic pass, flags and the receipt still pending before any scoring runs.

**Done when:** A verifiable plan for fresh authorization that does not treat a saved narrative or passing check as current approval.

**What the evidence does not establish:** The course review gate is proposed; the original recipe does not enforce a freshly signed approval.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/09-approval.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/09-trust-human-intervention.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
