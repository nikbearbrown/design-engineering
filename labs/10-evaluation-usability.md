# Lab 10 · Break the real quote contract

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [A test has to be able to disagree](../lectures/10-evaluation-usability.html).

## Start with the original Jung AI evidence: Break the real quote contract

**What was checked:** All 12 upstream error tests passed with the built-in stand-in. The invented-phrase example stopped at the extractor after one call; no scorer followed. The independent check_handoff.py also checks quote presence word for word.

- [assignments/04-scale-and-intelligence/tests/run_error_tests.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/tests/run_error_tests.py)
- [assignments/04-scale-and-intelligence/pipeline/check_handoff.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/check_handoff.py)
- [assignments/04-scale-and-intelligence/tests/error-tests-output.txt](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/tests/error-tests-output.txt)

Open the [source evidence panel](workbench/original-evidence.html?week=10) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 10
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Pin the repo and rerun the supplied suite. In Madison, write one new qualitative criterion for whether an exact quote actually supports an interpretation, then contrast that with the independent code checker’s literal test. Run the teaching weak checker as an expected failure, not as an upstream result.

**Done when:** A regression test with a real negative and an explicit human criterion for claims the code cannot establish.

**What the evidence does not establish:** The upstream stand-in suite tests behavior around the model. It does not validate the semantic accuracy of the model.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/10-falsifiability.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/10-evaluation-usability.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
