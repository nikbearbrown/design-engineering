# Lab 00 · Read a real input-to-result contract

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [An output is not a verdict](../lectures/00-start-here.html).

## Start with the original Jung AI evidence: Read a real input-to-result contract

**What was checked:** Original /api/config returned 12 archetypes, a 20-word minimum, 5,000-character maximum, and three default readings. The separate live smoke used one reading and no intended archetype: Sage 85, Rebel 55, Single, with a passing contract check and literal source quotes.

- [assignments/06a-wrap-your-tool/app/engine.py](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/engine.py)
- [assignments/06a-wrap-your-tool/app/index.html](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/index.html)

Open the [source evidence panel](workbench/original-evidence.html?week=00) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 00
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Start on the original copy-test form/API, not the teaching card. In Madison, rewrite ‘Sage 85’ as a sentence about this copy sample, then compare it with the saved single-reading status. Show the 12-field result comes from Jung AI, not Madison.

**Done when:** A truthful one-sentence introduction that distinguishes a reading, its evidence and its limits.

**What the evidence does not establish:** A single live result is not evidence of steadiness or classification accuracy.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/00-setup.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/00-start-here.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
