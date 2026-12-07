# Lab 13 · Turn the wheel-to-cells critique into a test

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Critique the claim that matters](../lectures/13-final-reviews-group-one.html).

## Start with the original Jung AI evidence: Turn the wheel-to-cells critique into a test

**What was checked:** The source friction log reports that the earlier wheel looked like a spinner at 32 px and that the team had not tested the Twelve Cells redesign with a person. The before/after and three directions SVGs are in the repo; adoption is pending.

- [assignments/11-make-it-yours/friction-log.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/11-make-it-yours/friction-log.md)
- [assignments/11-make-it-yours/revised/before-and-after.svg](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/11-make-it-yours/revised/before-and-after.svg)
- [assignments/11-make-it-yours/directions/contrast.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/11-make-it-yours/directions/contrast.md)

Open the [source evidence panel](workbench/original-evidence.html?week=13) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 13
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the actual before/after SVG. Use Madison to write a 32 px identification task for wheel versus cells, with order and task held constant. Record the original visual concern as a source observation, run a cold check only if a person is present, and keep adoption pending unless an authorized person signs.

**Done when:** A real critique from the repo turned into a falsifiable usability prompt, with the distinction between proposed and measured feedback preserved.

**What the evidence does not establish:** The log explicitly says no person reviewed this revision. Do not claim class feedback that has not happened.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/13-critique.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/13-final-reviews-group-one.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
