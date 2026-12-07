# Lab 06 · Route two scoring requests to the right context

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Context is a design choice](../lectures/06-design-context.html) | Task-specific scorer context manifest | A small context entry point, a reference-load trace, and an explicit missing-source response. |

**Project reference:** [assignments/04-scale-and-intelligence/pipeline/prompts/_archetypes.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/04-scale-and-intelligence/pipeline/prompts/_archetypes.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 5 checkpoint](workbench/05-statuses.md). Open the [Week 6 starter → worked checkpoint](workbench/06-context.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service. For the missing-reference variant, use the [local context files](workbench/context/README.md).

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Which source should the model open to distinguish Creator from Explorer?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison check-brand-voice` for a draft or critique, then make the edit yourself. Open the teaching context index. Try a two-archetype reading, then a missing-source case. Use Madison twice on the same Mixed sample: first with broad project notes, then with only the applicable rubric excerpts, exact-span rule and fixture. For the local trace, show which source files would load and why.
3. **Show the contrast (4–6 min).** Replay the missing-source request. Require a stop or unknown result rather than quietly substituting the whole guide. Compare actual model outputs only when you ran both; the manifest proves routing, not better scoring.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 06
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** The class reference is an adapted two-archetype slice, not the actual 12-archetype scorer.

## Give students their next step

Open the [one-week assignment](../assignments/06-design-context.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
