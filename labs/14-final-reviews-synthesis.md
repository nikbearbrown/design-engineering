# Lab 14 · Freeze the classroom release with a named sign-off

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Sign what you can stand behind](../lectures/14-final-reviews-synthesis.html) | Bounded release checklist and pending human authorization | A classroom release manifest with linked checks and explicit human sign-off fields. |

**Project reference:** [assignments/09-digital-presence/site/not-built-yet.html](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/09-digital-presence/site/not-built-yet.html). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 13 checkpoint](workbench/13-critique.md). Open the [Week 14 starter → worked checkpoint](workbench/14-release.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *What is the smallest claim you can responsibly ship today?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison review-before-launch` for a draft or critique, then make the edit yourself. Have Madison audit the package for missing evidence, not decide readiness. Run the local baseline: short input refuses, supported quote reaches review, fabricated quote stops, canceled review emits no receipt. Show the scope and known limits in the manifest.
3. **Show the contrast (4–6 min).** Keep the release receipt pending until a named instructor approves this version for classroom use. Do not approve public deployment or claim actual production reliability. If a check fails, leave the unresolved item visible.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 14
python3 labs/workbench/run.py --check all
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** The release is for the class only; no claim of production deployment or validated scoring.

## Give students their next step

Open the [one-week assignment](../assignments/14-final-reviews-synthesis.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
