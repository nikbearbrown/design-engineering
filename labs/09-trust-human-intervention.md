# Lab 09 · Gate a report without actually publishing it

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Make approval an informed choice](../lectures/09-trust-human-intervention.html) | Permission boundary and named review receipt | A local bounded approval flow, with refusal and scope enforced by the sample contract. |

**Project reference:** [assignments/06b-build-the-recipe/brand_config.json](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/brand_config.json). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 8 checkpoint](workbench/08-midterm.md). Open the [Week 9 starter → worked checkpoint](workbench/09-approval.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Can the reviewer see exactly what they are authorizing?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison review-before-launch` for a draft or critique, then make the edit yourself. Ask Madison to draft a review-use permission scope. Open the Stage 09 approval demo and attempt a local internal-review export as an unauthorized role, as an authorized role choosing decline, then as an authorized role agreeing to the named draft. Compare responses and how many local receipts exist.
3. **Show the contrast (4–6 min).** Check that a planted inaccurate quote cannot advance even if the role is authorized. Show scope alongside the receipt. Nothing is sent to Slack, a website or an email inbox.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 09
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** The simulation demonstrates the boundary; it is not production access control or proof of external delivery.

## Give students their next step

Open the [one-week assignment](../assignments/09-trust-human-intervention.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
