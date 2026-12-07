# Lab 13 · Prioritize a defect from a replayable critique

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Critique the claim that matters](../lectures/13-final-reviews-group-one.html) | Reproducible critique → issue → retest | One actionable issue with before/after pointers and a reproducible retest card. |

**Project reference:** [assignments/06a-wrap-your-tool/test-kit/observation-sheet.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/test-kit/observation-sheet.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 12 checkpoint](workbench/12-portfolio.md). Open the [Week 13 starter → worked checkpoint](workbench/13-critique.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Which finding, if fixed, would make the biggest difference to a first-time user?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison plan-a-demo` for a draft or critique, then make the edit yourself. Give a learner the cold task to find the evidence from the result card. Use Madison to turn the observed or labeled simulated issue into a ticket: original behavior, effect, change, owner and retest. Compare the same input before and after a visible change; do not present the planted critique as user research.
3. **Show the contrast (4–6 min).** Choose the fix that most affects the writer’s next action. Reopen the task without hints, record what actually happened or mark retest pending, and show how you prioritized it over surface polish.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 13
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** A pre-written critique is a teaching stimulus. Only a real person’s observed behavior counts as user evidence.

## Give students their next step

Open the [one-week assignment](../assignments/13-final-reviews-group-one.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
