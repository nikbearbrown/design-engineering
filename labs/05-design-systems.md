# Lab 05 · Use real first/second cues, not color alone

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Repeat meaning, not only color](../lectures/05-design-systems.html).

## Start with the original Jung AI evidence: Use real first/second cues, not color alone

**What was checked:** The source palette’s Deep Red #8C1D18 and Ink Blue #1F4E79 are only 1.05:1 against each other. The original contrast report says not to rely on hue alone. The proposed Twelve Cells revision uses a written 2ND and a dashed cap.

- [assignments/08-visual-identity-and-wireframes/style-guide/contrast-report.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/08-visual-identity-and-wireframes/style-guide/contrast-report.md)
- [assignments/11-make-it-yours/revised/result-card.svg](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/11-make-it-yours/revised/result-card.svg)
- [assignments/11-make-it-yours/friction-log.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/11-make-it-yours/friction-log.md)

Open the [source evidence panel](workbench/original-evidence.html?week=05) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 05
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the original contrast report and the revised result-card SVG. Use Madison to express the rule as a reusable component: visible 1ST/2ND plus distinct form, with color supplemental. Switch monochrome on in the teaching surface and inspect the same two roles in result and review views.

**Done when:** A shared role cue that survives removal of color and is traceable to the actual design rationale.

**What the evidence does not establish:** The pair ratio and monochrome check are specific evidence, not a claim of comprehensive accessibility compliance.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/05-statuses.md) shows the proposed change on a small synthetic case. The [adapted interactive surface](workbench/studio.html?week=05) is available if you want to wire the change in class. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/05-design-systems.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
