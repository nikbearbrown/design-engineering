# Lab 05 · Create a reusable result-status component

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Repeat meaning, not only color](../lectures/05-design-systems.html) | Token-driven status component shared in two views | A named status component with reusable semantic names, labels and symbols in two views. |

**Project reference:** [assignments/08-visual-identity-and-wireframes/style-guide/contrast-report.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/08-visual-identity-and-wireframes/style-guide/contrast-report.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 4 checkpoint](workbench/04-recovery.md). Open the [Week 5 starter → worked checkpoint](workbench/05-statuses.md). Open the [interactive Week 5 surface](workbench/studio.html?week=05) before class. Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *How would a person identify the state with color removed?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison build-a-brand-guide` for a draft or critique, then make the edit yourself. Open the status demo with its Result and Review surfaces. Ask Madison to turn the product states into a semantic token table with readable labels and non-color cues. Change one label in the shared token definition, then show what updates in both surfaces. Use a Figma component only if you have an editable teaching copy.
3. **Show the contrast (4–6 min).** Turn colors off using the Workbench control and still identify both statuses. Try Mixed and Unknown; verify they are distinct. Do not claim contrast conformance from a palette alone.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 05
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** The toggle demonstrates non-color cues, not a full accessibility audit.

## Give students their next step

Open the [one-week assignment](../assignments/05-design-systems.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
