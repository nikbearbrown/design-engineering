# Lab 11 · Make a refusal trace safe and understandable

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Show what happened without exposing private work](../lectures/11-operational-constraints.html) | Minimal event trace and status from same fields | A redacted trace plus a human-readable result, with three distinguishable states. |

**Project reference:** [assignments/06a-wrap-your-tool/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool/README.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 10 checkpoint](workbench/10-falsifiability.md). Open the [Week 11 starter → worked checkpoint](workbench/11-trace.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *What can a reviewer understand from the trace without seeing private copy?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison write-a-results-report` for a draft or critique, then make the edit yourself. Replay an invalid input, an actual processing failure fixture, and an eligible input with insufficient interpretive evidence. Ask Madison for plain-language statuses using only the safe fields. Compare the human messages to the matching machine record. Check the raw-copy sentinel does not appear in the trace.
3. **Show the contrast (4–6 min).** Explain the difference between ‘not scored’, ‘scoring unavailable’ and ‘no clear lead’. Copy a trace using the local script and inspect it before storing it; no draft text or identities in the trace.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 11
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** This verifies the teaching trace; broader privacy or security claims need separate checks.

## Give students their next step

Open the [one-week assignment](../assignments/11-operational-constraints.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
