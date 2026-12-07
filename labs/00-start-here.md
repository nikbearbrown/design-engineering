# Lab 00 · Set up Madison, audit a brand-copy claim

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [An output is not a verdict](../lectures/00-start-here.html) | Synthetic input and exact-quote control | A verified first run or a documented access blocker, plus one example the paste UI can display. |

**Project reference:** [assignments/01-foundation-setup/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/01-foundation-setup/README.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from no prior course artifact. Open the [Week 0 starter → worked checkpoint](workbench/00-setup.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Which card helps a writer revise? Which claim should neither card make?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison tutorial check-brand-voice` for a draft or critique, then make the edit yourself. Open the starter note. In a chat with Madison, open the prepared voice tutorial, then use its method on the teaching input included below. Ask for one exact phrase, one interpretation and one limitation. Save only the relevant lines.
3. **Show the contrast (4–6 min).** Run the exact-quote control. Demonstrate an unsupported alternative using the planted phrase, then correct the claim in front of the class. If the model returns a defensible answer, say so; the planted label was not a model error.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 00
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** You have not validated an archetype; you have checked whether this phrase is present.

## Give students their next step

Open the [one-week assignment](../assignments/00-start-here.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
