# Lab 08 · Defend the single-caption slice

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Defend a slice, not a roadmap](../lectures/08-midterm-defense.html) | Midterm demo evidence sheet, ordinary and boundary case | A midterm defense packet with two replayable cases, an owned decision, and a clear limit. |

**Project reference:** [assignments/06a-wrap-your-tool/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/README.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 7 checkpoint](workbench/07-handoff-loop.md). Open the [Week 8 starter → worked checkpoint](workbench/08-midterm.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *What does this demo show, and what does it not show?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison defend-a-design` for a draft or critique, then make the edit yourself. Use Madison to generate two tough reviewer questions from the scope brief, then close the chat. Demonstrate the single-caption flow and the short-input stop. Point to the Week 03 information-order decision and say why you chose it without asking AI to answer.
3. **Show the contrast (4–6 min).** Use the evidence sheet to distinguish the saved reference project's reported history, the classroom runner, and any live Madison run you just performed. Have a reviewer ask for one proof file and open it.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 08
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** A demo of the fixture path does not substantiate the reference project’s reported accuracy or production status.

## Give students their next step

Open the [one-week assignment](../assignments/08-midterm-defense.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
