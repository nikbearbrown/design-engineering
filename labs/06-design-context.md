# Lab 06 · Index the actual scorer and quote rules

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** [Context is a design choice](../lectures/06-design-context.html).

## Start with the original Jung AI evidence: Index the actual scorer and quote rules

**What was checked:** The actual Python pipeline loads three roles: Pattern Extractor, Archetype Scorer and Voice Coach, with the archetype rubric shared. The scorer expects all 12 scores; shortening the anchor list would change the comparison set.

- [assignments/04-scale-and-intelligence/pipeline/prompts/_archetypes.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/prompts/_archetypes.md)
- [assignments/04-scale-and-intelligence/pipeline/prompts/extractor.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/prompts/extractor.md)
- [assignments/04-scale-and-intelligence/pipeline/prompts/scorer.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/prompts/scorer.md)
- [assignments/04-scale-and-intelligence/pipeline/prompts/coach.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/prompts/coach.md)

Open the [source evidence panel](workbench/original-evidence.html?week=06) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py 06
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

Open the three original prompts. Ask Madison to draft a context index that routes an exact-quote question to extractor/source rules and a scoring question to scorer plus all 12 anchors. Compare one broad vs targeted prompt on checking an existing quote, not on replacing the 12-way scorer. Keep a missing-source stop.

**Done when:** A context manifest that reduces irrelevant context for the inspection task without silently changing what Jung AI scores.

**What the evidence does not establish:** The course’s narrow context replay is a proposal for review tasks, not how the production scorer loads only two anchors.

## If you need a no-account teaching fallback

[Optional teaching checkpoint](workbench/06-context.md) shows the proposed change on a small synthetic case. It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the [one-week assignment](../assignments/06-design-context.md). Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
