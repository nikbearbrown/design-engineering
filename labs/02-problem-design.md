# Lab 02 · Choose the first buyer and first job

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Frame for one audience](../lectures/02-problem-design.html) | Launch-scope brief and audience comparison | A one-page scope decision: audience, task, success criterion, excluded features and reversal condition. |

**Project reference:** [assignments/05-conductor-brief/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/05-conductor-brief/README.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 1 checkpoint](workbench/01-handoff.md). Open the [Week 2 starter → worked checkpoint](workbench/02-scope.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Which promise could a small copy tool support? What evidence is still missing?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison write-a-brief` for a draft or critique, then make the edit yourself. Give Madison the two starter audiences: brand-team editor about to release one caption, and job seeker revising a portfolio bio. Have it write two one-sentence briefs with a workaround and success criterion each. On-screen choose one to lead the first release, reject personality typing and cut batch collection from the scope.
3. **Show the contrast (4–6 min).** Compare the two options with the same evidence card. Ask which task can be demonstrated this term and why. Tag the rationale as a scope judgment, not market evidence.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 02
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** Neither fictional audience scenario is customer research. A market claim needs external evidence.

## Give students their next step

Open the [one-week assignment](../assignments/02-problem-design.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
