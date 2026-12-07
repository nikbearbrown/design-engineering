# Lab 12 · Write the Jung AI proof page

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| [Make a portfolio claim easy to check](../lectures/12-delivery-professional-evidence.html) | Claim-to-proof technical case study | A small case study a reviewer can navigate, with source, limits and contribution boundaries. |

**Project reference:** [assignments/final-portfolio-presentation/README.md](https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/final-portfolio-presentation/README.md). The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from [Week 11 checkpoint](workbench/11-trace.md). Open the [Week 12 starter → worked checkpoint](workbench/12-portfolio.md). Load [Madison](https://github.com/nikbearbrown/madison) using an approved assistant. The local workbench does not call any model or external service.

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *Could a hiring manager or an agent find the proof in a minute?* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison check-claims` for a draft or critique, then make the edit yourself. Start with ‘Jung AI reliably detects brand archetypes.’ Use Madison to challenge the statement against the class artifacts. Replace it with two narrow claims: the interface rejects too-short inputs before scoring, and the quote checker catches a planted absent phrase. Link each claim to its independent local check and own the result-handling decision.
3. **Show the contrast (4–6 min).** Hand the proof path to a cold reader with no narration, or walk it yourself while explicitly labeling it a walkthrough. Verify every evidence link. Attribute Nina’s design work, the instructor’s teaching implementation, and Madison’s assistance separately.

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
python3 labs/workbench/run.py 12
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** Do not imply that a classroom adaptation is the original team’s work or that the under-test behavior validates archetypes.

## Give students their next step

Open the [one-week assignment](../assignments/12-delivery-professional-evidence.md). Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
