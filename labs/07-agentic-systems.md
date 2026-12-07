# Lab 07 · Wire extract → interpret → human review

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Put judgment in the loop](../lectures/07-agentic-systems.html) | Bounded quote-evidence handoff | A small workflow with an explicit trust boundary and visible next step after a failed evidence check. |

**Project reference:** [assignments/06b-build-the-recipe/recipe_jung-ai.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06b-build-the-recipe/recipe_jung-ai.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 6 checkpoint](workbench/06-context.md). Open the [Week 7 starter → worked checkpoint](workbench/07-handoff-loop.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Who can change the public claim? Who should be able to stop it?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison plan-a-demo` for a draft or critique, then make the edit yourself. Give Madison a valid classroom input and request one proposed interpretation with exact source spans. Save the limited result as a handoff, not an authorization. Replay a known-good handoff and an absent-quote fixture through the local loop. Show that the first reaches human review and the second stops before that stage.
3. **Show the contrast (4–6 min).** Inspect the returned phrase yourself and choose revise, accept for review, or stop. A real Madison output, a saved response, and a planted fixture must be labeled separately when you show the trace.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 07
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** This teaches orchestration; it does not call n8n, Claude, Slack or any external endpoint automatically.

## Give students their next step

Open the [one-week assignment](../assignments/07-agentic-systems.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
