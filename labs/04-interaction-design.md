# Lab 04 · Reject too-short copy and get back to Paste

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Make failure navigable](../lectures/04-interaction-design.html) | Input validation and recovery | A working refusal and retry path, separate from a long-enough sample whose evidence remains uncertain. |

**Project reference:** [assignments/06a-wrap-your-tool/runs/resp-01-too-short.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/runs/resp-01-too-short.json). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 3 checkpoint](workbench/03-hierarchy.md). Open the [Week 4 starter → worked checkpoint](workbench/04-recovery.md). Open the [interactive Week 4 surface](workbench/studio.html?week=04) before class. Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Where would a first-time writer go after the ambiguous result?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison critique-a-design` for a draft or critique, then make the edit yourself. Try the four-word sample in the Workbench. Show the input rejection before any scorer step, with the course-adapted upstream minimum of 20 words and maximum of 5,000 characters. Give Madison the old error text, then use it to draft a clearer message that says what happened and what to do next. Preserve the text on recovery and paste the longer sample.
3. **Show the contrast (4–6 min).** Run the two contrasting inputs and show the local check that the rejected input calls no scorer. If a real peer tries it, distinguish their action from your explanation.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 04
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** Input length controls workflow eligibility, not model confidence or archetype validity.

## Give students their next step

Open the [one-week assignment](../assignments/04-interaction-design.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
