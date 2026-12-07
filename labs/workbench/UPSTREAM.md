# Original Jung AI verification record

Pinned source: [Jung AI at cf8cce2](https://github.com/nikbearbrown/jung-ai/tree/cf8cce2680730daed5ee540b20b320ee32a4e286). Audited December 7, 2026 UTC. No original repo edits were made.

| What ran | Outcome | Boundary |
| --- | --- | --- |
| Original Python pipeline’s supplied error suite | 12 of 12 expected cases; invented quote stopped after one stand-in extraction call | Built-in stand-in only; no live scoring accuracy claim |
| Original local HTTP app | Config exposed 12 archetypes, three default readings, 20 words and 5,000 characters. All three negative cases returned 422 with zero model calls. A three-reading stand-in success passed the contract and used seven stand-in calls including Coach. | Local app behavior, stand-in responses for accepted input. Checked synthetic copy was absent from that server log only. |
| Original engine, one live reading on fictional copy | Two calls, Extractor and Scorer. Sage 85 / Rebel 55, Single. Exact quoted phrases and contract check passed. | One reading, no intended archetype, no Coach call, not accuracy or reliability evidence |
| Original data-only recipe | 201 saved raw records, 179 verified, 22 rejected. Gates 1 and 2 flagged; stopped after Gate 2 with zero model calls. | Original script’s Gate 0 historical approval wording is not a new human approval. No network collection or publishing. |

The [evidence snapshot](upstream-evidence.json) records the independent checks and extracts limited fields from the source’s saved artifacts; it does not contain pasted client material or full model logs. The [browser panel](original-evidence.html) presents the same data. The older course workbench is a teaching adaptation, not proof of original behavior.

## Reproduce without model calls

- From the **course** root: `python3 labs/workbench/upstream.py 03` shows the actual saved IKEA example. Replace 03 with the lab number for another evidence slice.
- From a clean clone of the **original** repo at the pinned commit: `PYTHONDONTWRITEBYTECODE=1 python3 assignments/04-scale-and-intelligence/tests/run_error_tests.py` runs the supplied stand-in suite. From the course root, add `--repo /path/to/clean/jung-ai` to any evidence command to verify source extraction against that checkout.
- To reproduce the data-only path, use a **disposable original checkout**; from its `assignments/06b-build-the-recipe` folder run `python3 pipeline/run_recipe.py --data-only`. It writes derived files locally, stops before scoring, and is not an authorization to run the full recipe.
- To see the original local app rather than a teaching screen, use the instructions in [Wrap Your Tool](https://github.com/nikbearbrown/jung-ai/tree/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool). Do not trigger a live run unless intentional; their default is three readings, normally six model calls plus an optional Coach call. An upstream branch or current production state may differ.
