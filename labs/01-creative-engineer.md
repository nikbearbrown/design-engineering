# Lab 01 · Build Paste → Result → next edit

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Design the handoff](../lectures/01-creative-engineer.html) | Paste-to-result interface | A minimal paste-to-result prototype with one visible action and source evidence. |

**Project reference:** [assignments/06a-wrap-your-tool/app/index.html](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/app/index.html). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 0 checkpoint](workbench/00-setup.md). Open the [Week 1 starter → worked checkpoint](workbench/01-handoff.md). Open the [interactive Week 1 surface](workbench/studio.html?week=01) before class. Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *If you hid the score, what useful task could still be done?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison plan-a-page` for a draft or critique, then make the edit yourself. Open the Workbench at Week 01. Paste the normal sample and use the prepared handoff. Ask Madison to propose a clearer result card for a brand editor who has 30 seconds. Change the local card’s next action from a generic accept control to ‘Review a phrase to revise’, then try the same task from the paste field.
3. **Show the contrast (4–6 min).** Show that the button opens the relevant source excerpt, rather than merely showing a higher score. Ask a person to point to where they would edit; if nobody tests live, label it a walkthrough.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 01
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** The runner serves prepared data. The interface does not establish that a model produced the result.

## Give students their next step

Open the [one-week assignment](../assignments/01-creative-engineer.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
