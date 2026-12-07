# Lab 02 · Choose the first copy-test audience

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Frame for one audience](../lectures/02-problem-design.html).

## Start with the original Jung AI evidence: Choose the first copy-test audience

**What was checked:** The original endpoint accepts Me and My organization with distinct copy-type lists. Portfolio bio is valid in Me; organization mode includes website and ad. The original server rejected its wrong-mode fixture with HTTP 422 and zero model calls.

- [assignments/05-conductor-brief/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/05-conductor-brief/README.md)
- [assignments/06a-wrap-your-tool/runs/req-05-wrong-copy-type.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/req-05-wrong-copy-type.json)
- [assignments/07-brand-strategy-and-naming/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/07-brand-strategy-and-naming/README.md)

Open the [source evidence panel](workbench/original-evidence.html?week=02) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 02
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the two actual selector lists and the Conductor Brief's brand-manager use case. Use Madison to draft a personal-bio brief and a team-editor website-caption brief. Pick the editor for the class build based on the demonstrated input-to-output path, then state what observation would make you switch.

**Done when:** A one-page choice grounded in the app's actual modes and concrete use, not a made-up product scope.

**What the evidence does not establish:** The competing briefs are design options; the repo does not validate customer demand for either mode.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/02-scope.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/02-problem-design.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
