# Lab 08 · Defend the tool with both steady and unstable evidence

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Defend a slice, not a roadmap](../lectures/08-midterm-defense.html).

## Start with the original Jung AI evidence: Defend the tool with both steady and unstable evidence

**What was checked:** The saved personal illustrative example had Sage lead all three times (88, 90, 88), was Single, and matched intended Sage; Caregiver still moved 24 points. Across the 12 texts × three readings in the saved analysis, only four kept both top archetype and label.

- [assignments/midterm-pitch-deck/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/midterm-pitch-deck/README.md)
- [assignments/06a-wrap-your-tool/runs/resp-03-personal-illustrative-with-intent.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-03-personal-illustrative-with-intent.json)
- [assignments/04-scale-and-intelligence/runs/analysis.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/runs/analysis.json)

Open the [source evidence panel](workbench/original-evidence.html?week=08) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 08
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the source midterm deck's Result and Steadiness screens, then show the saved personal example against BrewDog or IKEA. Ask Madison for hard reviewer questions, close it, and defend why the app reports spread instead of saying it eliminated instability.

**Done when:** A midterm defense that shows a real success, a real limit and exactly what the classifier numbers are evidence of.

**What the evidence does not establish:** The reported 15/37 agreement is with one strategist’s brand-level labels, not accuracy or calibrated confidence.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/08-midterm.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/08-midterm-defense.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
